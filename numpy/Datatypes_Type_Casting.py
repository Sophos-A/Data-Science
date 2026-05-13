"""Integer Types
int8 – very small integers (range: -128 to 127); uses very little memory (1 byte)
int16 – small integers (range: about -32,000 to 32,000); uses 2 bytes
int32 – standard integers; can store much larger values; uses 4 bytes
int64 – very large integers; used when numbers are huge; uses 8 bytes

Floating-Point Types
float16 – low precision decimals; saves memory but less accurate
float32 – medium precision; balance between accuracy and memory
float64 – high precision; very accurate and most commonly used

bool_ → True/False
str_ → text
complex → numbers with imaginary part

Object Type
object_ – can store mixed data types (like integers, strings, lists together); less efficient than other types"""


import numpy as np


arr_1 = np.array([1,2,3,4,5.67,7])  #Create a 1D array with the elements in the list
#print(arr_1)
lists = [1,2,3,4,5,6,3,4]   #Create a list of integers
#print(np.array(lists))
#print(lists)

arr_2 = np.array([1,2,4,6,4,3,3])
print(arr_2.dtype)
print(arr_2)

arr_3 = arr_2.astype(np.float64) #Using typecasting to convert from one datatype to another
print(arr_3.dtype)
print(arr_3)
