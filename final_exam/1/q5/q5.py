# q5.py
import re

def process_file(path):
    with open(path, 'r', encoding='utf-8') as f:
        text = f.read()

    lines = text.splitlines()

    # دیکشنری جایگزینی
    replacements = {
        # TODO
    }

    out_lines = []
    for line in lines:
        # 1) جایگزینی حروف انگلیسی کوچک
        # TODO

        # 2) تبدیل علائم نگارشی انگلیسی به فارسی
        # TODO

        # 3) فشرده‌سازی فاصله‌های متوالی
        # TODO

        # 4) افزودن نقطه اگر در انتها نقطه ندارد
        # TODO

        out_lines.append(line)

    # تعداد خطوط باید ثابت بماند
    out_text = # TODO
    with open(path, "w", encoding="utf-8") as f:
        f.write(out_text)
