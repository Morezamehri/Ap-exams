import pandas as pd  # Importing pandas for data analysis and Excel export

# This function reads a CSV file containing grades and returns a DataFrame
def read_grades_csv(filepath):
    # TODO:
    # Use pd.read_csv to read the CSV file from the given filepath
    # Example: return pd.read_csv(filepath)
    return #TODO

# This function calculates average grade per student
def compute_student_averages(df):
    # TODO:
    # Make a copy of the input DataFrame to avoid modifying the original
    # Convert the 'Name' column to lowercase to unify student name entries
    # Use groupby on ['StudentID', 'Name'] to group by student
    # Calculate mean of 'Grade' for each group
    # Use reset_index to convert groupby result into a regular DataFrame
    # Rename the column to 'AverageGrade'
    return #TODO

# This function calculates the average grade per subject
def compute_subject_averages(df):
    # TODO:
    # Group the DataFrame by the 'Subject' column
    # Compute the mean of the 'Grade' column per subject
    # Reset the index and name the new column 'AverageGrade'
    return #TODO

# This function returns students with average grade above a threshold
def get_top_students(df, threshold=17):
    # TODO:
    # First compute the student averages using the function above
    # Then filter the result to keep only rows with 'AverageGrade' > threshold
    return #TODO

# This function returns the top N subjects with the highest average grades
def get_top_subjects(df, top_n=3):
    # TODO:
    # First compute subject averages
    # Then sort the DataFrame by 'AverageGrade' in descending order
    # Use .head(top_n) to get top N subjects
    return #TODO

# This function exports multiple DataFrames to separate sheets in an Excel file
def export_to_excel(df_dict, path='file.xlsx'):
    # TODO:
    # Use pd.ExcelWriter to create a writer context for the Excel file
    # Loop over each key-value pair in the dictionary
    # For each sheet_name and corresponding DataFrame, write to Excel
    # Use 'index=False' to avoid writing the index column
    pass  # Replace this with the actual implementation inside the writer block
