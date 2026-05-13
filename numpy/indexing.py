import numpy as np


a1 = np.array([1,3,5,7])
a2 = np.array([3,4,7,3,6,5])

#Indexing is the process of accessing a single element from an array using its position (index)

#the counting of the elements starts from zero

#the counting in the egative direction starts from -1

#print(a1[1]) #prints 2nd element in array
#print(a1[-1]) #prints the last element in the array
#print(a1[0]) #prints the first element in the array
#print(a2[3]) #prints the 4th element in the array
#print(a2[-2]) #prints the 2nd last element in the array

#Slicing is the process of accessing a range or subset of elements from an array using a start, stop, and step.

#print(a1[1:3]) #prints elements from index 1 to 2 (3 is not included)
#print(a1[:3]) #prints elements from the beginning to index 2 (3 is not included)
#print(a1[1:4:2]) #prints elements from index 1 to 3 (4 is not included) with a step of 2
#print(a2[2:]) #prints elements from index 2 to the end of the array
#print(a2[::2]) #prints every 2nd element in the array starting from the beginning
#print(a2[1::3]) #prints every 3rd element in the array starting from index 1


#Multi-Dimensional slicing

matrix_1 = np.array([[1,2,3],
                     [5,6,7],
                     [7,2,9]])

matrix_2 = np.array([1,2,3,4,5,6,7,8,9])
n_matrix_2 = matrix_2.reshape(3,3)
#print(n_matrix_2)


#print(matrix_1[0:2, :3]) #print the first 2 rows and first 3 columns of matrix_1

#print(matrix_1[:, 2:])  #slice matrix_1 to  all rows and the columns after the third column



#np.take => in built function that performs indexing and slicing


matrix_2 = np.array([1,2,3,4,5,6,7,8,9])
indexes = [4,5,7]

#print(np.take(matrix_2, indexes))  #will print values at positions in the indexes list


# np.nditer is used to iterate between arrays

arr = np.array([[1,2,3], [4,6,5]])
#print(arr.reshape(3,2))
count = 0

#np.nditer() is used to efficiently iterate over all elements of a NumPy array.
#for item in np.nditer(arr):
    #print(arr)
    #print("\n")
    #print(f"Count:{count}")
    #count+=1


#np.ndenumerate() => you will get both index and value
#np.nditer() is used to efficiently iterate over all elements of a NumPy array.  


#for index, position in np.ndenumerate(arr):
    #print(f"position{index} has value {position}")
    #print("\n")