import pandas as pd

def read_grades_csv(filepath):
    return pd.read_csv(filepath)

def compute_student_averages(df):
    df['Name'] = df['Name'].str.lower()
    return df.groupby(['StudentID', 'Name'])['Grade'].mean().reset_index(name='AverageGrade')

def compute_subject_averages(df):
    return df.groupby('Subject')['Grade'].mean().reset_index(name='AverageGrade',)

def get_top_students(df, threshold=17):
    miangin_ha = compute_student_averages(df)
    return miangin_ha[miangin_ha['AverageGrade'] > threshold]

def get_top_subjects(df, top_n=3):
    miangin_dars = compute_subject_averages(df)
    miangin_dars_s = miangin_dars.sort_values(by='AverageGrade')
    return miangin_dars_s.head(top_n)

def export_to_excel(df, path='file.xlsx'):
        with pd.ExcelWriter(path) as writer:
            for sar_soton, df in df.items():
                df.to_excel(writer, sheet_name=sar_soton, index=False)
        df.to_excel()
