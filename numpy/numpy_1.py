"""0D (scalar) → just a single number
Example: 5
1D (1 dimension) → a list (one direction)
Example: [1, 2, 3]
→ shape: (3,)
2D (2 dimensions) → a table (rows and columns)
→ shape: (2, 3) → 2 rows, 3 columns
3D (3 dimensions) → a stack of tables
Example: multiple 2D arrays stacked together
→ shape: (layers, rows, columns)
"""
import numpy as np

a = np.arange(0,20,3)  #create a 1D array in the order(start, stop, interval)
#print(a) 

b = np.linspace(4.6, 50, 9)  #creates a 1D array in the order(start, stop, number of entries) the intervals between them are the same
#print(b)

c = np.logspace(1, 3, 5) #creates a 1D array in (start, stop, number of entries) in logarithms
#print(c)

zero = np.zeros(10) #Creates a 1D array of zeros
#print(zero)
zeros = np.zeros([3,5])#creates a 2d array of zeros
#print(zeros)


one = np.ones(255) #Creaes a 1D array of ones
ones = np.ones([4,4])   #creates a 1D array of ones      
#print(one)
#print(ones)

sing_choice = np.full(4, 7) #Creates a 1D array in the form (number of columns, value of entries)
choice = np.full([2,4], 7)  ##Creates a 2D array in the form [number of rows,number of columns], (value of entries)
#print(sing_choice)
#print(choice)


empty = np.empty([2,3]) #Creates an empty 2D array
#print(empty)

random = np.random.rand(2,3)  #Creates a 2D array in the form [number of rows,number of columns] of random numbers between 1 and 0
#print(random)


normal_distribution = np.random.randn(2,3)  
#print(normal_distribution)

integerr = np.random.randint(4,20) #a random number between the two points
#print(integerr)
rand_int = np.random.randint(1,50,4)  #A 1D array made of numbers between 1 and 50 with 4 entries
#print(rand_int)
rand_int = np.random.randint(1,50,(4, 2)) #A 2D array made of numbers between 1 and 50 in the form [number of rows,number of columns]
#print(rand_int)