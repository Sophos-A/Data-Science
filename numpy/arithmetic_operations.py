import numpy as np

a = np.array([1,2,3])
b = np.array([5,6,7])

#print(f"The sum (a+b) = {a+b}\n") #addition operation

#print(f"The difference (b-a) = {b-a}\n") #subtraction operation

#print(f"The product (a*b) = {a*b}\n")   #multiplication operation

#print(f"The division (a/b) = {a/b}\n") #division operation. can give floats

#print(f"The exponentiation (a**2) = {a**2}\n") #exponentiation operation. can give floats

#print(f"The modulus (a%2) = {a%2}\n") #modulus operation. gives the remainder of the division of a by 2

#print(f"The integer division (a//2) = {a//2}\n") #Integer division operation. 


#Universal Funtions

c = np.array([1,6,9,16])
d = np.array([9, 82, 256, 225])


#square root of an array
root = np.sqrt(c)
#print(root)

#exponential
#print(np.exp([1,2]))  #e exponent 1 and e eexponent 2

#Sine function => np.sign

angles = np.array([0, np.pi, np.pi/2, np.pi/2])

print(np.sin(angles))