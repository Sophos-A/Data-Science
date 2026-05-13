import numpy as np
import pandas as pd


students = {
    "ID": [1, 2, 3, 4, 5],
    "Name": ["John", "Mary", "Paul", "Anna", "Mike"],
    "Department": ["CS", "Econs", "Math", "CS", "Physics"]
}

scores = {
    "ID": [1, 2, 3, 6],  # notice: 6 does NOT exist in students
    "Score": [85, 90, 78, 88],
    "Grade": ["A", "A", "B", "A"]
}

df_students = pd.DataFrame(students)
df_scores = pd.DataFrame(scores)    
# Merging the two dataframes on the "ID" column
merged_df = pd.merge(df_students, df_scores, on="ID", how="inner")
# "inner" merge will only keep rows with matching IDs in both dataframes

merged_df_outer = pd.merge(df_students, df_scores, on="ID", how="outer")
# "outer" merge will keep all rows from both dataframes, filling in NaN for missing values

merged_df_left = pd.merge(df_students, df_scores, on="ID", how="left")
# "left" merge will keep all rows from the left dataframe (students) and fill in NaN for missing values from the right dataframe (scores)

merged_df_right = pd.merge(df_students, df_scores, on="ID", how="right")            
# "right" merge will keep all rows from the right dataframe (scores) and fill in NaN for missing values from the left dataframe (students)  

