import pandas as pd
df = pd.read_csv("grades.csv")
# print(df)
stu_avreage = df.groupby(["StudentID", "Name"])["Grade"].mean().reset_index()
# print(stu_avreage)
subject_avreage = df.groupby(["Subject"])["Grade"].mean().reset_index()
# print(subject_avreage)
top_students = stu_avreage[stu_avreage["Grade"] > 17]
# print(top_students)
# print(df)
top_3_sub = subject_avreage.sort_values(by="Grade", ascending=False).head(3)
print(top_3_sub)
with pd.ExcelWriter("grades_analysis.xlsx") as writer:
    df.to_excel(writer, sheet_name="Original Data", index=False)
    stu_avreage.to_excel(writer, sheet_name="Student Avg", index=False)
    subject_avreage.to_excel(writer, sheet_name="Subject Avg", index=False)
    top_students.to_excel(writer, sheet_name="Top Students", index=False)
    top_3_sub.to_excel(writer, sheet_name="Top Subjects", index=False)