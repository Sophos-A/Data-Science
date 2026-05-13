"""
Data strutures are collections of data types that provide
the best way of organising items in terms of memory usage


there are three main data structures in pandas:
1. Series - Can have only one column of data but many rows.
            It is a Homogeneus array is an array ie only one dataset can be used
            and it is sizeimmutable thus you cant change the size of the array once it is created
2. DataFrame - Can have many columns of data and many rows.
               It is a Heterogeneous array is an array ie more than one dataset can be used
               and it is sizemutable thus you can change the size of the array once it is created

"""
import numpy as np
import pandas as pd

#creaing a series
d1 = pd.Series([13,2,5,7,8,])
print(d1)

#print(d1.values) #prints an array containing the values of the dataset

#print(d1.dtype)  #prints datatype of columns

#print(d1.size) #prints the size of the dataset

#print(d1.index) #labels the rows of the dataset or series

d1.name = "numbers"  #assigning the column a name called names
#print(d1.name)

#Indexing

#basically the same as numpy slicing
#print(d1[2])
#print(d1[2:4])

#iloc is another wasy of slicing in numpy

#print(d1.iloc[2])    
#print(d1.iloc[1:4])


#Assigning names or valus to indexes.

names = ["Joel", "Francis", "obrng", "Kwame", "Jah"]
d1.index = names   #assigning the indexes with string values
#print(d1)

#print(d1.loc["grapes"]) #location based indexing using names strings
#print(d1["Joel":"Kwame"])
