import pandas as pd
import pytest
from Q2 import (
    compute_student_averages,
    compute_subject_averages,
    get_top_students,
    get_top_subjects
)

def test_student_average_single_entry():
    df = pd.DataFrame([{'StudentID': 1, 'Name': 'Ali', 'Subject': 'Math', 'Grade': 18}])
    result = compute_student_averages(df)
    assert result.iloc[0]['AverageGrade'] == 18

def test_student_average_multiple_entries():
    df = pd.DataFrame([
        {'StudentID': 1, 'Name': 'Ali', 'Subject': 'Math', 'Grade': 18},
        {'StudentID': 1, 'Name': 'Ali', 'Subject': 'Physics', 'Grade': 16},
    ])
    result = compute_student_averages(df)
    assert result.iloc[0]['AverageGrade'] == 17

def test_subject_average_single_subject():
    df = pd.DataFrame([
        {'StudentID': 1, 'Name': 'Ali', 'Subject': 'Math', 'Grade': 18},
        {'StudentID': 2, 'Name': 'Sara', 'Subject': 'Math', 'Grade': 20}
    ])
    result = compute_subject_averages(df)
    assert result[result['Subject'] == 'Math'].iloc[0]['AverageGrade'] == 19

def test_get_top_students_basic():
    df = pd.DataFrame([
        {'StudentID': 1, 'Name': 'Ali', 'Subject': 'Math', 'Grade': 18},
        {'StudentID': 1, 'Name': 'Ali', 'Subject': 'Physics', 'Grade': 17},
        {'StudentID': 2, 'Name': 'Sara', 'Subject': 'Math', 'Grade': 14}
    ])
    result = get_top_students(df, threshold=17)
    assert len(result) == 1 and result.iloc[0]['Name'].lower() == 'ali'

def test_get_top_subjects_simple():
    df = pd.DataFrame([
        {'StudentID': 1, 'Name': 'Ali', 'Subject': 'Math', 'Grade': 20},
        {'StudentID': 2, 'Name': 'Sara', 'Subject': 'Math', 'Grade': 18},
        {'StudentID': 1, 'Name': 'Ali', 'Subject': 'Physics', 'Grade': 10},
        {'StudentID': 2, 'Name': 'Sara', 'Subject': 'Chemistry', 'Grade': 19}
    ])
    result = get_top_subjects(df, top_n=2)
    assert sorted(list(result['Subject'])) == sorted(['Math', 'Chemistry'])

def test_empty_dataframe():
    df = pd.DataFrame(columns=['StudentID', 'Name', 'Subject', 'Grade'])
    assert compute_student_averages(df).empty

def test_all_same_grades():
    df = pd.DataFrame([
        {'StudentID': 1, 'Name': 'Ali', 'Subject': 'Math', 'Grade': 10},
        {'StudentID': 1, 'Name': 'Ali', 'Subject': 'Physics', 'Grade': 10}
    ])
    avg = compute_student_averages(df)
    assert avg.iloc[0]['AverageGrade'] == 10

def test_duplicate_students_different_subjects():
    df = pd.DataFrame([
        {'StudentID': 1, 'Name': 'Ali', 'Subject': 'Math', 'Grade': 20},
        {'StudentID': 1, 'Name': 'Ali', 'Subject': 'Physics', 'Grade': 0},
    ])
    result = compute_student_averages(df)
    assert result.iloc[0]['AverageGrade'] == 10

def test_students_edge_threshold():
    df = pd.DataFrame([
        {'StudentID': 1, 'Name': 'Ali', 'Subject': 'Math', 'Grade': 17},
        {'StudentID': 1, 'Name': 'Ali', 'Subject': 'Physics', 'Grade': 17}
    ])
    top = get_top_students(df, threshold=17)
    assert top.empty

def test_top_subjects_less_than_n():
    df = pd.DataFrame([
        {'StudentID': 1, 'Name': 'Ali', 'Subject': 'Math', 'Grade': 19},
        {'StudentID': 1, 'Name': 'Ali', 'Subject': 'Physics', 'Grade': 20}
    ])
    top_subjects = get_top_subjects(df, top_n=5)
    assert len(top_subjects) == 2

def test_mixed_case_names():
    df = pd.DataFrame([
        {'StudentID': 1, 'Name': 'ali', 'Subject': 'Math', 'Grade': 15},
        {'StudentID': 1, 'Name': 'Ali', 'Subject': 'Physics', 'Grade': 17}
    ])
    result = compute_student_averages(df)
    assert len(result) == 1

def test_large_dataset_average():
    df = pd.DataFrame([
        {'StudentID': i//3, 'Name': f"Student{i//3}", 'Subject': f"Subject{i%3}", 'Grade': 10 + i % 10}
        for i in range(3000)
    ])
    result = compute_student_averages(df)
    assert len(result) == 1000

def test_grade_zero_and_twenty():
    df = pd.DataFrame([
        {'StudentID': 1, 'Name': 'Ali', 'Subject': 'Math', 'Grade': 0},
        {'StudentID': 1, 'Name': 'Ali', 'Subject': 'Physics', 'Grade': 20}
    ])
    avg = compute_student_averages(df)
    assert avg.iloc[0]['AverageGrade'] == 10

def test_subject_with_one_student():
    df = pd.DataFrame([
        {'StudentID': 1, 'Name': 'Ali', 'Subject': 'Music', 'Grade': 19}
    ])
    result = compute_subject_averages(df)
    assert result.iloc[0]['AverageGrade'] == 19

def test_ties_in_top_subjects():
    df = pd.DataFrame([
        {'StudentID': 1, 'Name': 'Ali', 'Subject': 'Math', 'Grade': 20},
        {'StudentID': 2, 'Name': 'Sara', 'Subject': 'Physics', 'Grade': 20},
        {'StudentID': 3, 'Name': 'Reza', 'Subject': 'Chemistry', 'Grade': 20}
    ])
    top = get_top_subjects(df)
    assert set(top['AverageGrade']) == {20}

def test_floating_point_grades():
    df = pd.DataFrame([
        {'StudentID': 1, 'Name': 'Ali', 'Subject': 'Math', 'Grade': 17.5},
        {'StudentID': 1, 'Name': 'Ali', 'Subject': 'Physics', 'Grade': 16.5}
    ])
    avg = compute_student_averages(df)
    assert round(avg.iloc[0]['AverageGrade'], 2) == 17.0

def test_missing_subject_column():
    df = pd.DataFrame([
        {'StudentID': 1, 'Name': 'Ali', 'Grade': 20}
    ])
    with pytest.raises(KeyError):
        compute_subject_averages(df)

def test_incorrect_grade_column_type():
    df = pd.DataFrame([
        {'StudentID': 1, 'Name': 'Ali', 'Subject': 'Math', 'Grade': 'A+'}
    ])
    with pytest.raises(TypeError):
        df['Grade'].mean()

def test_high_threshold():
    df = pd.DataFrame([
        {'StudentID': 1, 'Name': 'Ali', 'Subject': 'Math', 'Grade': 19},
        {'StudentID': 1, 'Name': 'Ali', 'Subject': 'Physics', 'Grade': 20}
    ])
    result = get_top_students(df, threshold=25)
    assert result.empty

def test_duplicate_subjects_for_one_student():
    df = pd.DataFrame([
        {'StudentID': 1, 'Name': 'Ali', 'Subject': 'Math', 'Grade': 19},
        {'StudentID': 1, 'Name': 'Ali', 'Subject': 'Math', 'Grade': 17}
    ])
    avg = compute_student_averages(df)
    assert avg.iloc[0]['AverageGrade'] == 18
