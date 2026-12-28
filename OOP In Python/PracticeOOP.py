# Q1. Create a Student class that takes name and marks of 3
# subjects as arguments in the constructor. Then create a
# method to print the average.

class Student:
    def __init__(self , Name , Marks):
        self.Name = Name
        self.Marks = Marks

    def Calcu_AVG(self):
        Sum = 0
        for value in self.Marks:
            Sum += value
        print("Hi", self.Name , " Your Averg Percentage is : ", Sum/3 , "%")

S1 = Student (" Bulbul Shah" , [85 , 89 , 98], )
S1.Calcu_AVG()
        