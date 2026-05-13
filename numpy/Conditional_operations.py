import numpy as np 

arr = np.array([1,2,3,4,1,2])
arr_1 = np.array([[1,4], [4,6], [4,3]])
arr_2 = arr_1.reshape(2,3)
arr_3 = np.split(arr, 2)
array = np.array([7, 5, 59, 69, 40, 34, 266, 25, 75, 185])
#for value, split in enumerate(arr_3):
 #   print(f'{value}, {split}') 
#print(arr_3)
#print(arr_1)
#print(arr_2)

size_differentiation = np.where(arr <5, "low", "high") #define values based on specifications
#print(size_differentiation)

#print(np.argwhere(array>20)) #prints indexes of values greater than the set one
#print(np.argwhere(array>40))
#print(np.argwhere(arr_1 > 2))
#print(f"\n{arr_1}")

satisfy = np.logical_and(array>15, array<124)  #uses true or false to differentiate between values in array that satisfy range
#print(satisfy)


satisfy_2 = np.logical_and(arr > 3, arr < 6)
#print(satisfy_2)

satisfy_3 = np.logical_or(arr > 4,arr < 4)
#print(satisfy_3)


#print(np.nonzero(array))

