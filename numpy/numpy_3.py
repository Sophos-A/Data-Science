import numpy as np

#A view is a new array that refers to the same data as the original array.

arr = np.array([1,2,3,4,5,3])
arr_1 = np.array([7,9,8])
#view = arr[1:3]
#print(arr)
#print(view)
#view[0] = 200 #changing the view changes the original array
#print(f"original:{arr} ,  view:{view}")

#View manually creates a view but slicig i an automatic view

#A copy is a completely new and independent array.
#copy =  arr[1:3].copy()
#print(copy)

#np.transpose transposes the matrix or array
arr2 = np.array([[1,2,3], [5,6,5]])

#print(arr2.transpose())
#print(np.concatenate((arr,arr_1))) #combine or concatenate arrays horizontal stack

arr_2 = np.array([[1,4,5], [4,2,3]])

#print(np.vstack((arr2, arr_2)))
#print(np.hstack((arr2,arr_2)))
combine = np.concatenate(((arr2, arr_2)))
print(combine)

print(np.split(combine,3)) #splits array into parts in the syntax(array,number of daughters)





