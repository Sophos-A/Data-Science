import pandas as pd
import numpy as np



data = {
    "Name": ["Alice", "Bob", "Charlie", "David", "Eve", "Alice"],
    "Age": [25, 30, 35, np.nan, 29, 25],
    "Department": ["HR", "IT", "Finance", "IT", "HR", "HR"],
    "Salary": [50000, 60000, 70000, 62000, np.nan, 50000]

}


df = pd.DataFrame(data)

#Broadcasting in Dataframes

df["Salary"] = df["Salary"] + 300 
#adds 300 to all the values or rows under the Salary column
lists = ["BR", "CS", "Registry", "Greant", "Econs", "Language"]
df["Department"] = lists
#print(df)


#Renaming Columns

df.rename(columns = {"Department" : "Dept"}, inplace = True)
# Renaming column Departent to dept using inplace to affect the change
#print(df)

df["Salary"].unique()
#prints unique vaues in column

df["Salary"].value_counts()
#This prints the number of values in each column
#print(df)

