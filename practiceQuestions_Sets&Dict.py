#Question 1: Create a dictionary with the following key-value pairs:
WordMeanings = {
    "Apple" : "A fruit",
    "Book" : "A written work",
    "Car" : "A vehicle" ,
    "Table" :["A piece of furniture",  "A seat for one person"]
}
print(WordMeanings["Table"])

#Question 2: Count the classrooms needed for the subjects below (one
#classroom per subject). 

Subjects = { "python" , "java" , "c++" , "javascript" , "html" , "css" , "css" , 
            "python" , "java" , "c++" , "javascript" , "html" , "css" }
print(Subjects)
print(len(Subjects))


#Question 3: 
print(" This is Question 3 Solution ")
Marks= {}

Details = int(input(" Enter Your Physics Number: "))
Marks.update({" Phy " : Details})

Details = int(input(" Enter Your Maths Number: "))
Marks.update({" Math " : Details})

Details = int(input(" Enter Your Chemistery Number: "))
Marks.update({" CHEM " : Details})

print(Marks)

#Question Number 4 

Num = { 9, 9.5}
print(len(Num))
