import numpy as np
import pandas as pd

students = {"Students":["John", "Fred", "Joseph", "Frank", "Susan"],
            "Maths" : [89, 66, 70, 78, 90],
            "English" : [59, 65, 77, 78, 87],
            "Science": [89, 68, 84, 65, 87],
           
            
}

dt = pd.DataFrame(students)

#print(dt)


rep = {
    "Tendency" : ["Average Score", "Highest Score", "Lowest Score"],
    "Maths" : [dt["Maths"].mean(), np.max(dt["Maths"]), np.min(dt["Maths"])],
    "English" : [dt["English"].mean(), np.max(dt["English"]), np.min(dt["English"])],
    "Science" : [dt["Science"].mean(), np.max(dt["Science"]), np.min(dt["Science"])],
    
    
}

report = pd.DataFrame(rep)
print("\t=====Subject Report=====\n")
print(report)

grade_book = {
    "A":(80,100), 
    "B" :(70,79), 
    "C" :(60,69),
    "D" :(50,59), 
    "E" :(0,49) 
}

def grade_assign(score):
    for grade, (low, high) in grade_book.items():
        if score >= low and score <= high:
            return grade
        
       
    return "invalid score"



dt["Total(out of 300)"] =  dt[["Maths", "English", "Science"]].sum(axis = 1)
dt["Average"] = dt[["Maths", "English", "Science"]].mean(axis=1).round(2)
dt["Status"] = np.where(dt["Average"] >+ 50, "Pass", "Fail")
dt["Grade"] =  dt["Average"].apply(grade_assign)
dt["Rank"] = dt["Average"].rank(ascending = False).astype(int)

print("\n\n")
print("\t=======Grade Book======\n")

ranked_students = dt.sort_values(by = "Rank", ascending=True)
print(ranked_students)