# 2. شروع کار (ساخت یا اتصال به دیتابیس)
import sqlite3

# اتصال به دیتابیس (اگر وجود نداشته باشه ساخته میشه)
conn = sqlite3.connect("mydb.db")

# ساخت cursor برای اجرای دستورات SQL
cur = conn.cursor()

# 3. ساخت جدول
cur.execute("""
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    grade REAL
)
""")


# 🔑 اینجا:

# id کلید اصلی (auto increment).

# name متن (TEXT).

# grade عدد اعشاری (REAL).

# 4. اضافه کردن داده
cur.execute("INSERT INTO students (name, grade) VALUES (?, ?)", ("Ali", 18.5))
cur.execute("INSERT INTO students (name, grade) VALUES (?, ?)", ("Sara", 19.2))

conn.commit()   # ذخیره تغییرات


# ? برای جلوگیری از SQL Injection استفاده میشه.

# 5. خواندن داده
cur.execute("SELECT * FROM students")
rows = cur.fetchall()   # همه رکوردها
for row in rows:
    print(row)

# 6. فیلتر کردن (WHERE)
cur.execute("SELECT * FROM students WHERE grade > 18")
rows = cur.fetchall()
print(rows)

# 7. بروزرسانی داده
cur.execute("UPDATE students SET grade = ? WHERE name = ?", (20, "Ali"))
conn.commit()

# 8. حذف داده
cur.execute("DELETE FROM students WHERE name = ?", ("Sara",))
conn.commit()

# 9. بستن اتصال
conn.close()