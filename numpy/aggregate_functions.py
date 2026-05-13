import numpy as np 


#sum an array
arr = np.array([[1,2,3],[2,6,4]])
print(arr)
print(np.sum(arr))

#average of an array
#print(np.mean(arr)) #mean of the matrix
#print(np.std(arr)) #standard deviation of array
#print(np.var(arr)) #variance of array
#print(np.min(arr)) #minimum value i array
#print(np.max(arr)) #maximum value in array
#print(np.matrix(arr)) #print as a matrix




#An axis is a direction along which data is arranged or processed in an array.
#dwon is axis 0 and horizontal is axis 1

#print(np.sum(arr, axis = 0)) #print the sum of all the individual rows
#print(np.vstack(np.sum(arr, axis = 1)))#print sum of all individual columns

#print(np.cumsum(arr))#prints cummultive sum of an array
#print(np.cumprod(arr))#prints cummulative product of array