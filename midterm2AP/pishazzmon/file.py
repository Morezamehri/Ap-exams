lines = []
with open('myfile.txt', 'r', encoding='utf-8') as f:
    for line in f:
        lines.append(line.strip())

with open('output.txt', 'w', encoding='utf-8') as f:
    for item in lines:
        f.write(item + '\n')

import pandas as pd
data = {
    'name': ['Ali', 'Sara', 'Reza'],
    'age': [25, 30, 22],
    'job': ['engineer', 'doctor', 'teacher']
}

df = pd.DataFrame(data)
print(df)
# خواندن فایل CSV
df = pd.read_csv("students.csv")

# ذخیره به فایل
df.to_csv("output.csv", index=False)

df.drop("pass", axis=1, inplace=True)  # حذف ستون


#خطی
import pandas as pd
import matplotlib.pyplot as plt

df = pd.DataFrame({
    'day': ['شنبه', 'یک‌شنبه', 'دوشنبه', 'سه‌شنبه'],
    'sales': [100, 150, 120, 130]
})

plt.plot(df['day'], df['sales'])
plt.title('فروش روزانه')
plt.xlabel('روز')
plt.ylabel('مقدار فروش')
plt.show()

#میله 
df = pd.DataFrame({
    'city': ['تهران', 'اصفهان', 'شیراز'],
    'passengers': [2000, 1200, 1500]
})

plt.bar(df['city'], df['passengers'])
plt.title('تعداد مسافر در شهرها')
plt.xlabel('شهر')
plt.ylabel('تعداد مسافر')
plt.show()

#دایره ای
df = pd.DataFrame({
    'ticket_type': ['یک‌بار مصرف', 'کارت', 'تخفیفی'],
    'count': [400, 1200, 600]
})
mashroti_by_uni = df.groupby('university')['mashroti'].sum()

plt.pie(df['count'], labels=df['ticket_type'], autopct='%1.1f%%')
plt.title('سهم نوع بلیت‌ها')
plt.axis('equal')  # برای گرد شدن نمودار
plt.show()

#هیستوگرام
import numpy as np
ages = np.random.randint(18, 60, size=100)

plt.hist(ages, bins=10, color='skyblue')
plt.title('توزیع سنی کاربران')
plt.xlabel('سن')
plt.ylabel('تعداد')
plt.show()

import numpy as np
