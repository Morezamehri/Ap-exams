# test_q1.py
import os
import re
import inspect
import sqlite3
import types
import pytest


class QueryRecorder:
    """
    Records SQL statements executed through the proxied connection/cursor
    so we can assert parameterized INSERT/UPDATE and column selection in SELECT.
    """
    def __init__(self):
        self.records = []

    def clear(self):
        self.records.clear()

    def _norm_sql(self, sql: str) -> str:
        # Normalize whitespace and lowercase for robust matching
        return re.sub(r"\s+", " ", sql).strip().lower()

    def record(self, sql: str, params):
        norm = self._norm_sql(sql)
        op = norm.split(" ", 1)[0] if norm else ""
        self.records.append({"op": op, "sql": sql, "norm": norm, "params": params})

    def assert_parametrized_for_writes(self):
        """
        Ensure all INSERT/UPDATE statements against the albums table are parameterized
        using '?' placeholders and pass parameters (tuple/list/dict), per the spec.
        """
        bad = []
        for r in self.records:
            if r["op"] in ("insert", "update"):
                table_pattern = re.compile(r"\b(?:\w+\.)?(?:\"albums\"|'albums'|albums)\b", re.I)
                if not table_pattern.search(r["norm"]):
                    continue

                sql_has_qmark = "?" in r["sql"]
                params_ok = r["params"] is not None and isinstance(
                    r["params"], (tuple, list, dict)
                )
                if not (sql_has_qmark and params_ok):
                    bad.append(r)
        if bad:
            detail = "\n".join(
                f"- SQL: {b['sql']!r} | params: {b['params']!r}" for b in bad
            )
            raise AssertionError(
                "INSERT/UPDATE must use '?' placeholders with parameters; violations:\n"
                + detail
            )

    def assert_select_only_title_year(self):
        """
        Ensure that at least one SELECT from albums selects only the columns
        'title' and 'year' (order does not matter), as required for the print step.
        """
        selects = [r for r in self.records if r["op"] == "select"]
        if not selects:
            raise AssertionError("No SELECT was executed during the print step.")

        ok_found = False
        bad_found = []
        for r in selects:
            norm = r["norm"]
            if " from albums" not in norm:
                # Ignore unrelated SELECTs (pragma, other tables, etc.)
                continue

            # Extract the column list between SELECT and FROM
            m = re.search(
                            r"select\s+(.*?)\s+from\s+(?:\w+\.)?(?:\"albums\"|'albums'|albums)",
                            norm,
                            flags=re.I | re.S
                        )

            if not m:
                bad_found.append(r)
                continue
            cols_raw = m.group(1)

            # Strip whitespace and quotes/brackets
            cols = [c.strip().strip("`\"[]") for c in cols_raw.split(",")]
            cols_set = set(cols)

            if cols_set == {"title", "year"}:
                ok_found = True
            else:
                bad_found.append(r)

        if not ok_found or bad_found:
            detail_bad = "\n".join(f"- Observed SELECT: {b['sql']!r}" for b in bad_found)
            raise AssertionError(
                "During the print step, only columns 'title' and 'year' must be selected.\n"
                + ("No valid SELECT was found.\n" if not ok_found else "")
                + (("Invalid SELECT(s):\n" + detail_bad) if bad_found else "")
            )


class ProxyCursor:
    """
    Cursor proxy that records SQL and forwards calls to the real cursor.
    """
    def __init__(self, real_cursor, recorder: QueryRecorder):
        self._real = real_cursor
        self._rec = recorder

    def execute(self, sql, params=None):
        self._rec.record(sql, params)
        if params is None:
            return self._real.execute(sql)
        return self._real.execute(sql, params)

    def executemany(self, sql, seq_of_params):
        self._rec.record(sql, seq_of_params)
        return self._real.executemany(sql, seq_of_params)

    def fetchone(self):
        return self._real.fetchone()

    def fetchall(self):
        return self._real.fetchall()

    def __iter__(self):
        return iter(self._real)

    @property
    def rowcount(self):
        return self._real.rowcount

    @property
    def description(self):
        return self._real.description


class ProxyConnection:
    """
    Connection proxy that returns a ProxyCursor and records SQL statements.
    """
    def __init__(self, real_conn: sqlite3.Connection, recorder: QueryRecorder):
        self._real = real_conn
        self._rec = recorder

    @property
    def row_factory(self):
        return self._real.row_factory

    @row_factory.setter
    def row_factory(self, value):
        self._real.row_factory = value

    def cursor(self):
        return ProxyCursor(self._real.cursor(), self._rec)

    def execute(self, sql, params=None):
        cur = self.cursor()
        return cur.execute(sql, params)

    def executemany(self, sql, seq_of_params):
        cur = self.cursor()
        return cur.executemany(sql, seq_of_params)

    def commit(self):
        return self._real.commit()

    def close(self):
        return self._real.close()

    def _raw(self) -> sqlite3.Connection:
        return self._real


# ------------------------------
# Test fixtures data
# ------------------------------

SAMPLE_ALBUMS = [
    ("Random Access Memories", "Daft Punk", 2013),
    ("21", "Adele", 2015),  # intentionally incorrect for the initial dataset
    ("Thriller", "Michael Jackson", 1982),
    ("The Dark Side of the Moon", "Pink Floyd", 1973),
]

IRANIAN_ALBUMS = [
    ("بیداد", "محمدرضا شجریان", 1985),
    ("شب، سکوت، کویر", "محمدرضا شجریان", 1990),
    ("شهر خاموش", "کیهان کلهر", 2008),
    ("حریق خزان", "همایون شجریان", 2012),
]


# ------------------------------
# Pytest fixtures
# ------------------------------

@pytest.fixture
def tmp_cwd(tmp_path, monkeypatch):
    """
    Run each test in a clean temporary working directory.
    """
    monkeypatch.chdir(tmp_path)
    return tmp_path


@pytest.fixture
def recorder():
    return QueryRecorder()


@pytest.fixture
def q1_module(monkeypatch):
    """
    Import the student's module q1.py and ensure required functions exist.
    """
    import importlib
    try:
        mod = importlib.import_module("q1")
    except Exception as e:
        raise AssertionError(
            "Module 'q1.py' was not found/imported. It must be at the project root."
        ) from e

    required = [
        "get_connection",
        "create_albums_table",
        "insert_sample_albums",
        "insert_iranian_albums",
        "update_album_year",
        "print_albums_title_year",
    ]
    missing = [name for name in required if not hasattr(mod, name)]
    if missing:
        raise AssertionError(
            "Required functions not found in q1.py: " + ", ".join(missing)
        )
    return mod


@pytest.fixture
def patched_connect(recorder, q1_module, monkeypatch):
    """
    Patch sqlite3.connect inside the student's module to return our ProxyConnection
    so every execute/executemany is recorded for assertions.
    """
    original_connect = sqlite3.connect

    def proxy_connect(db_name):
        real = original_connect(db_name)
        return ProxyConnection(real, recorder)

    # Patch only inside q1 module (not globally)
    monkeypatch.setattr(q1_module.sqlite3, "connect", proxy_connect)
    return original_connect


# ------------------------------
# Tests
# ------------------------------

# test_case_1
def test_create_db_and_set_row_factory(tmp_cwd, q1_module, patched_connect):
    db = "music_gallery.db"
    conn = q1_module.get_connection(db)
    try:
        assert os.path.exists(db), "Database file should be created."
        assert conn.row_factory is sqlite3.Row, "row_factory must be sqlite3.Row."
    finally:
        conn.close()

# test_case_2
def test_create_albums_table(tmp_cwd, q1_module, patched_connect):
    conn = q1_module.get_connection("music_gallery.db")
    try:
        # Create the table and ensure idempotency (calling twice should not fail)
        q1_module.create_albums_table(conn)
        q1_module.create_albums_table(conn)  # should not raise an error

        # Check table structure
        cols = list(conn.execute("PRAGMA table_info('albums')"))
        # Column names and order
        assert [c["name"] for c in cols] == ["id", "title", "artist", "year"]
        # Column data types
        assert [c["type"] for c in cols] == ["INTEGER", "TEXT", "TEXT", "INTEGER"]
        # Check that 'id' is the primary key
        id_col = next(c for c in cols if c["name"] == "id")
        assert id_col["pk"] == 1, "'id' column must be PRIMARY KEY."

        # Check that 'title' is unique by inserting a duplicate
        conn.execute("INSERT INTO albums (title, artist, year) VALUES (?, ?, ?)", ("A", "X", 2000))
        with pytest.raises(sqlite3.IntegrityError):
            conn.execute("INSERT INTO albums (title, artist, year) VALUES (?, ?, ?)", ("A", "Y", 2001))

    finally:
        conn.close()

# test_case_3
def test_insert_four_albums_is_parametrized_and_correct(tmp_cwd, q1_module, recorder, patched_connect):
    conn = q1_module.get_connection("music_gallery.db")
    try:
        q1_module.create_albums_table(conn)
        recorder.clear()
        q1_module.insert_sample_albums(conn)

        # Requirement: INSERT must be parameterized with '?'
        recorder.assert_parametrized_for_writes()

        cnt = conn.execute("SELECT COUNT(*) AS c FROM albums").fetchone()["c"]
        assert cnt == 4, "Exactly 4 rows must be inserted."
        rows = conn.execute("SELECT title, artist, year FROM albums").fetchall()
        got = {(r["title"], r["artist"], r["year"]) for r in rows}
        assert got == set(SAMPLE_ALBUMS), "Inserted rows do not match the expected sample."
    finally:
        conn.close()


# test_case_3_b
def test_insert_four_iranian_albums_is_parametrized_and_correct(tmp_cwd, q1_module, recorder, patched_connect):
    conn = q1_module.get_connection("music_gallery.db")
    try:
        q1_module.create_albums_table(conn)
        recorder.clear()
        q1_module.insert_iranian_albums(conn)

        # Requirement: INSERT must be parameterized with '?'
        recorder.assert_parametrized_for_writes()

        cnt = conn.execute("SELECT COUNT(*) AS c FROM albums").fetchone()["c"]
        assert cnt == 4, "Exactly 4 rows must be inserted."
        rows = conn.execute("SELECT title, artist, year FROM albums").fetchall()
        got = {(r["title"], r["artist"], r["year"]) for r in rows}
        assert got == set(IRANIAN_ALBUMS), "Inserted rows do not match the expected Iranian set."
    finally:
        conn.close()

# test_case_4
def test_update_year_for_21_is_parametrized_and_idempotent(tmp_cwd, q1_module, recorder, patched_connect):
    conn = q1_module.get_connection("music_gallery.db")
    try:
        q1_module.create_albums_table(conn)
        q1_module.insert_sample_albums(conn)

        recorder.clear()
        q1_module.update_album_year(conn, "21", 2011)
        # Re-run the same UPDATE (idempotency)
        q1_module.update_album_year(conn, "21", 2011)

        # Requirement: UPDATE must be parameterized with '?'
        recorder.assert_parametrized_for_writes()

        row = conn.execute(
            "SELECT title, year FROM albums WHERE title = ?", ("21",)
        ).fetchone()
        assert row and row["year"] == 2011, "Final year for album '21' must be 2011."
    finally:
        conn.close()


@pytest.mark.parametrize("title,target_year", [
    ("21", 2011),                 # primary scenario per the prompt
    ("Thriller", 1983),           # different update
    ("Random Access Memories", 2013),  # idempotent (same value)
])
# test_case_4_b
def test_update_any_year_parametrized(tmp_cwd, q1_module, recorder, patched_connect, title, target_year):
    conn = q1_module.get_connection("music_gallery.db")
    try:
        q1_module.create_albums_table(conn)
        q1_module.insert_sample_albums(conn)

        recorder.clear()
        q1_module.update_album_year(conn, title, target_year)
        # Run again for idempotency
        q1_module.update_album_year(conn, title, target_year)

        recorder.assert_parametrized_for_writes()

        row = conn.execute(
            "SELECT year FROM albums WHERE title = ?", (title,)
        ).fetchone()
        assert row and row["year"] == target_year, "Final year does not match the expected value."
    finally:
        conn.close()


# test_case_5
def test_select_and_print_formatted_only_title_year(tmp_cwd, q1_module, recorder, patched_connect, capsys):
    conn = q1_module.get_connection("music_gallery.db")
    try:
        q1_module.create_albums_table(conn)
        q1_module.insert_sample_albums(conn)

        # Only columns title, year must be selected; print format must be "YEAR - TITLE"
        recorder.clear()
        q1_module.print_albums_title_year(conn)
        printed_lines = [
            ln.strip() for ln in capsys.readouterr().out.splitlines() if ln.strip()
        ]
        expected = {
            "2013 - Random Access Memories",
            "2015 - 21",  # not updated in this test
            "1982 - Thriller",
            "1973 - The Dark Side of the Moon",
        }
        assert set(printed_lines) == expected and len(printed_lines) == 4, \
            "Printed output (YEAR - TITLE) does not exactly match the expected set."

        # Ensure the SELECT only included 'title' and 'year'
        recorder.assert_select_only_title_year()
    finally:
        conn.close()


def test_source_contains_qmark_placeholders(q1_module):
    """
    Soft check: the code should contain at least one '?' placeholder in SQL text.
    Logical enforcement is covered by the proxy; this is an additional safeguard.
    """
    src = inspect.getsource(q1_module)
    assert "?" in src, "No '?' placeholder found in the module's SQL text."
