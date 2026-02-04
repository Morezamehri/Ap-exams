# جزوه خلاصه: کار با فایل در پایتون
# 1. باز کردن فایل
f = open("file.txt", "r")   # "r" برای خواندن (read)
f = open("file.txt", "w")   # "w" برای نوشتن (write, پاک می‌کنه و از اول می‌نویسه)
f = open("file.txt", "a")   # "a" برای اضافه کردن (append)


# بهتره همیشه از with استفاده کنیم چون خودش بعد کار فایل رو می‌بنده:

with open("file.txt", "r") as f:
    data = f.read()

# 2. خواندن فایل

# همهٔ محتوا یک‌جا

with open("file.txt", "r") as f:
    text = f.read()
print(text)


# خط به خط در لیست

with open("file.txt", "r") as f:
    lines = f.readlines()   # هر خط به صورت یک string در لیست
print(lines)


# حذف newline از آخر هر خط

with open("file.txt", "r") as f:
    lines = [line.strip() for line in f]
print(lines)

# 3. نوشتن در فایل

# نوشتن کل متن

with open("file.txt", "w") as f:
    f.write("سلام دنیا\n")


# نوشتن چند خط با لیست

lines = ["Ali\n", "Sara\n", "Reza\n"]
with open("file.txt", "w") as f:
    f.writelines(lines)


# اضافه کردن به آخر فایل

with open("file.txt", "a") as f:
    f.write("خط جدید\n")

# 4. مثال کامل: ذخیره و خواندن لیست
names = ["Ali", "Sara", "Reza"]

# نوشتن در فایل
with open("names.txt", "w") as f:
    for name in names:
        f.write(name + "\n")

# خواندن خط به خط در لیست
with open("names.txt", "r") as f:
    loaded_names = [line.strip() for line in f]

print(loaded_names)  # ['Ali', 'Sara', 'Reza']
