import numpy as np

#np.nan is used to de,onsrate a missing value in an arry
#print(np.array([1,4,6,np.nan,7]))

#np.inan
#np.isinf
#np.isfinite
#these functions are used to check for an empty slot, an infinite value and a finite value


arr = np.array([1,4,7,np.nan,5])

#print(np.isnan(arr))
#print(np.isinf(arr))
#print(np.isfinite(arr))

arr1 = np.nan_to_num(arr)  #change missing valu=es to default zero
arr2 = np.nan_to_num(arr, nan = 23 ) #change mising values  to set 23
print(arr1)
print(arr2)
