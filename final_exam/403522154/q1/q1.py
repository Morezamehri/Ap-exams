import sqlite3

# TODO (1): ساخت یا اتصال به دیتابیس
# ورودی: نام دیتابیس ("music_gallery.db")
# خروجی: شیء اتصال (Connection)
def get_connection(db_name="music_gallery.db"):
    conn = sqlite3.connect(db_name)
    # راهنمایی: اینجا باید row_factory رو تنظیم کنی
    conn.row_factory = sqlite3.Row
    return conn


# TODO (2): ساخت جدول albums
# ورودی: اتصال دیتابیس
# خروجی: ندارد
def create_albums_table(conn
        ):
    ddl = """
        CREATE TABLE IF NOT EXISTS albums (
            id INTEGER PRIMARY KEY,
            title TEXT UNIQUE,
            artist TEXT,
            year INTEGER
        )
    """
    conn.execute(ddl)
    conn.commit()
    pass

# TODO (3): لیست 4 آلبوم خارجی (title, artist, year)
_SAMPLE_ALBUMS = [
    ("Random Access Memories", "Daft Punk", 2013),
    ("21", "Adele", 2015),  
    ("Thriller", "Michael Jackson", 1982),
    ("The Dark Side of the Moon", "Pink Floyd", 1973),
]

# TODO (3-b): لیست 4 آلبوم ایرانی (title, artist, year)
_IRANIAN_ALBUMS = [
    ("بیداد", "محمدرضا شجریان", 1985),
    ("شب، سکوت، کویر", "محمدرضا شجریان", 1990),
    ("شهر خاموش", "کیهان کلهر", 2008),
    ("حریق خزان", "همایون شجریان", 2012),
]

# TODO: تابع کمکی برای INSERT
# ورودی: اتصال دیتابیس + لیست آلبوم‌ها
# خروجی: ندارد
def _insert_many(conn, rows):
    # راهنمایی: از executemany استفاده کن و علامت ؟ برای جایگزینی
    sql = "INSERT INTO albums (title, artist, year) VALUES (?, ?, ?)"
    conn.executemany(sql, rows)
    conn.commit()
    pass


def insert_sample_albums(conn):
    a = "INSERT INTO albums (title, artist, year) VALUES (?, ?, ?)"
    conn.executemany(a, _SAMPLE_ALBUMS)
    conn.commit()
    pass

# TODO (3-b): درج آلبوم‌های ایرانی
def insert_iranian_albums(conn):
    a = "INSERT INTO albums (title, artist, year) VALUES (?, ?, ?)"
    conn.executemany(a, _IRANIAN_ALBUMS)
    conn.commit()
    pass

# TODO (4): آپدیت سال آلبوم
# ورودی: اتصال دیتابیس + عنوان آلبوم + سال جدید
def update_album_year(conn, title, year):
    # راهنمایی: از UPDATE با WHERE title = ? استفاده کن
    sql = "UPDATE albums SET year = ? WHERE title = ?"
    conn.execute(sql, (year, title))
    conn.commit()
    pass
    
# TODO (5): چاپ فقط year و title
# ورودی: اتصال دیتابیس
# خروجی: ندارد (فقط چاپ می‌کند)
def print_albums_title_year(conn):
    # راهنمایی: فقط ستون‌های title و year را انتخاب کن
    sql = "SELECT title, year FROM albums"
    cur = conn.execute(sql)
    for row in cur:
        print(f"{row['year']} - {row['title']}")
    pass


