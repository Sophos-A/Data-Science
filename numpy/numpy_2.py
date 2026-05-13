import numpy as np

arr = np.array([[1,2,3],[4, 5, 6]]) #manually create a 2D array with listlike entries
#print(arr)

arr_1 = np.array([1,2,3,4,5,3]) #create a 1x1 matrix
#print(arr_1)

arr_2 = arr_1.reshape(3,2) #change an array's shape from one to another
#print(arr_2)


#Ravel converts any dimensioned matrix to 1d

arr_3 = arr_2.ravel()
#print(arr_3)

#flatten also converts to 1D array
arr_4 = arr_3.flatten()
print(arr_4)


#Use flatten() when:
#You don’t want to risk modifying the original array

#Use ravel() when:
#You want better performance
#You’re okay with changes affecting the original