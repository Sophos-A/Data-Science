import numpy as np 
import pandas as pd



data = {
    "Name": ["Alice", "Bob", "Charlie", "David", "Eve", "Alice"],
    "Age": [25, 30, 35, np.nan, 29, 25],
    "Department": ["HR", "IT", "Finance", "IT", "HR", "HR"],
    "Salary": [50000, 60000, 70000, 62000, np.nan, 50000]

}

df = pd.DataFrame(data)  #converts dictionary into dataframe dataset
#print(df)

#print(df.head(2)) #can be use to print a selected nuber of rows to display but is  by default

#print(df.iloc[2:4]) #prints a range of rows specified#

#print(df.loc[1:3, ["Age", "Department"]]) #prints a specified number of rows and columns

#print(df.iloc[1:3, 2:3]) #can also use iloc in ths way[rows, columns]
#print(df[["Age", "Department"]]) # prints the specified columns

df1 = df.drop("Age", axis = 1) #drops the column age but does not change the original dataframe until assigned again
#axis 0 s for rows and axis 1 is for columns
#print(df1)

#df.drop("Department", axis = 1, inplace=True) #drops the row with index age and changes the original dataframe no need to reassign
#Inplace keyword makes the change affect the actual dataframe
#print(df)


#print(df.shape)    #prints shape of dataframe

#print(df.info())   #prints basic info of the dataframe such as number of rows and columns, datatypes of columns and memory usage

print(df.describe()) #prints statistical summary of the dataframe such as count, mean, std, min, 25%, 50%, 75% and max values of the numerical columns