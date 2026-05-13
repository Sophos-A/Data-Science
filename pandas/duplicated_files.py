import pandas as pd
import numpy as np

data = {
    "Name": ["Alice", "Bob", "Charlie", "David", "Eve", "Alice"],
    "Age": [25, 30, 35, np.nan, 29, 25],
    "Department": ["HR", "IT", "Finance", "IT", "HR", "HR"],
    "Salary": [50000, 60000, 70000, 62000, np.nan, 50000]

}

df = pd.DataFrame(data)


#df["Name"] = df["Name"].replace("Charlie", "rose")
#   Replaces old name with new secified name
#print(df)


# Dealing With Duplicate Values

#print(df[df.duplicated()])
#Prints Duplicate rows in dataset


#print(df.duplicated(subset=["Name"]))
#This checks for duplicates in the name column and returns true for the second Alice

print(df.drop_duplicates(inplace=True))
#drops duplicate rows but does not change the original dataframe until assigned again