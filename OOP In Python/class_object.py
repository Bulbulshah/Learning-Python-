class Student:
    college_name = " Punjab Group Of Colleges " # Class Attribute 

    def __init__(self , Fullname , age , Marks):
        self.Fullname = Fullname  #Object Attribute
        self.age = age
        self.Marks = Marks
    print(" Adding Students : ")

S1 =Student("Bulbul Shah" , 21 , 95)
S2 = Student(" Mudasir Ali ", 18 , 85)
print(" Student Full Name is: " ,S1.Fullname)
print("Student Mark is:" ,S1.Marks)
print("Student Age  is:", S1.age)
print("College Name is: " , S1.college_name)

print(" Student Full Name is: " ,S2.Fullname)
print("Student Mark is:" ,S2.Marks)
print("Student Age  is:", S2.age)
print("College Name is: " , S2.college_name)