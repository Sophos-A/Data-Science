import pandas as pd
import numpy as np



data = {
    "Name": ["Alice", "Bob", "Charlie", "David", "Eve", "Alice"],
    "Age": [25, 30, 35, np.nan, 29, 25],
    "Department": ["HR", "IT", "Finance", "IT", "HR", "HR"],
    "Salary": [50000, 60000, 70000, 62000, np.nan, 50000]

}

df = pd.DataFrame(data)
#print(df["Age"].dtype) #prints datatype of age column

# 1. Cleaning Data By Deleting 

#print(df.isnull().sum()) 
#Prints total nnumber of null cells in dataset


#Deleting Rows that have Nul Values

#print(df.dropna())
#Deletes all rows that have nll values

#print(df.dropna(how = "any"))
#any row that has any null value drop that row

#print(df.dropna(how = "all"))
#Drops a row that hass all null alues

#print(df.dropna(axis=1, how="any"))
#Drops a column that has any value as null




# 2. Cleaning Data by Replacing or Filling them up

#print(df.fillna(0))
#This replaces all null values with 0

#print(df["Age"].fillna(df["Age"].mean))
#This relaces all null values in the Age column with the mean age

#print(df["Age"].fillna(df["Age"].median()))
#This relaces all null values in the Age column with the median age

print(df["Age"].fillna(method = "ffill"))
#   Repaces null values with  value right above it but first value remains null

print(df["Age"].fillna(method = "bfill"))
#   Repaces null values with  value right below it but last value remains null



