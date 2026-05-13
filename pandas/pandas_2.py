import pandas as pd


fruit = {
    "Avocados": 2.0,
    "Bananas": 1.1,
    "Oranges": 2.4,
    "grapes": 3.7,
    "Strawberries": 4.0,
}


fruit_1 = pd.Series(fruit, name = "calories") #assigns dictionarry to datafrae and titles the column calories
#print(fruit_1)

#Condiional Selection

#print(fruit_1>15) #prints whole dataframe with true or false valuation to the condition

#print(fruit_1[fruit_1 < 3]) #this will print only sections of the dataframe that satisfy the condition


#LOGICAL OPERATORS

print(fruit_1[(fruit_1 > 2) & (fruit_1 < 4)]) #Print membes of fruit one that are greater than 2 but less hat 4

print(fruit_1[(fruit_1 < 3) | (fruit_1 > 2)]) #Use of or operator

print(fruit_1[~fruit_1 > 2]) #Print members of fruit that are not satisfying the condition
