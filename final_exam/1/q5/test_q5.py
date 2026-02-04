# -*- coding: utf-8 -*-
import textwrap
import pytest

# فرض: شما این تابع را در q5.py پیاده‌سازی کرده‌اید:
# def process_file(path):  # روی همان فایل، in-place، اعمال تغییرات
from q5 import process_file


INPUT_TEXT = textwrap.dedent("""\
سلام mن علی هستم.
sلام من علی هستم.
سلaم من علی هستم.
سلام من علی هسtم.
سلام من علی hستم.
اینجانب, علی.
شما علی?.
اگه فاصله افتاده          اگه من با خودم قهرم         تو کاری با دلم کردی       که فکرشم نمیکردم.
عجب رسمیه رسم زمونه
""")

EXPECTED_ALL_LINES = [
    "سلام من علی هستم.",
    "سلام من علی هستم.",
    "سلام من علی هستم.",
    "سلام من علی هستم.",
    "سلام من علی هستم.",
    "اینجانب، علی.",
    "شما علی؟.",
    "اگه فاصله افتاده اگه من با خودم قهرم تو کاری با دلم کردی که فکرشم نمیکردم.",
    "عجب رسمیه رسم زمونه.",
]


@pytest.fixture()
def input_file(tmp_path):
    p = tmp_path / "input.txt"
    p.write_text(INPUT_TEXT, encoding="utf-8")
    return p


def _run_and_read_lines(path):
    # اجرای تابع کاربر روی همان فایل
    process_file(str(path))
    # خواندن خروجی نهایی همان فایل
    out_text = path.read_text(encoding="utf-8")
    # نرمال‌سازی پایان‌خط‌ها و حذف \r احتمالی
    lines = out_text.replace("\r\n", "\n").replace("\r", "\n").split("\n")
    # اگر فایل با \n تمام شده باشد، split("\n") یک رشته خالی آخر می‌سازد—آن را حذف می‌کنیم
    if lines and lines[-1] == "":
        lines.pop()
    return lines


def test_rule1_english_letters_replacement(input_file):
    lines = _run_and_read_lines(input_file)
    # باید تعداد خطوط ثابت بماند
    assert len(lines) == 9
    # خطوط 1 تا 5 (ایندکس 0..4) باید همگی تصحیح‌شده باشند
    expected_first_five = EXPECTED_ALL_LINES[0:5]
    assert lines[0:5] == expected_first_five


def test_rule2_punctuation_conversion(input_file):
    lines = _run_and_read_lines(input_file)
    # خطوط 6 و 7 (ایندکس 5 و 6) بررسی علائم نگارشی
    assert lines[5] == "اینجانب، علی."
    assert lines[6] == "شما علی؟."


def test_rule3_space_collapse(input_file):
    lines = _run_and_read_lines(input_file)
    # خط 8 (ایندکس 7) فشرده‌سازی فاصله‌ها
    assert lines[7] == "اگه فاصله افتاده اگه من با خودم قهرم تو کاری با دلم کردی که فکرشم نمیکردم."


def test_rule4_sentence_period(input_file):
    lines = _run_and_read_lines(input_file)
    # خط آخر باید نقطه بگیرد
    assert lines[8] == "عجب رسمیه رسم زمونه."


