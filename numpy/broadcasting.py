"""Broadcasting is a phenonmenon where NumPy automatically stretches smaller
 arrays to match bigger ones so operations can work.

 RULES
 If shapes are equal they are compatible
 if one array has a shape of one, it can be stretched to watch the other
 If shapes are different and not 1 or equal there will be an error
"""


import numpy as np

arr = np.array([1,4,7,9,5])
arr1 = np.array([[1,], #other column spaces fill with 1
                 [2], #other column spaces fill with 2
                 [5]])#other column spaces fill with 5
arr2 = np.array([[1,2,3], 
                 [2,5,6], 
                 [6,3,6]])
print(arr1 + arr2)



#VECTORIZATION
#np.vectorise converts a regular function to be applied on an array

