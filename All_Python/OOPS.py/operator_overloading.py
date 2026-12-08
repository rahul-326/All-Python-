#Operator overloading using a class
class student: #Creates a Student class.
    def __init__(self,marks):#Constructor to initialize marks
        self.marks=marks#Stores marks in the object.
    
    def __add__(self,other):#Special method that overloads the + operator.
        return self.marks+ other.marks #Adds the marks of both objects.
    
s1=student(90)#Creates the first object.
s2=student(80)

print(s1+s2)#Calls __add__() internally.


#Overloading subtraction (-)
class Number:
    def __init__(self, value):
        self.value=value

    def __sub__(self, other):
        return self.value-other.value

n1 = Number(50)
n2 = Number(20)
print(n1-n2)

#Overloading equality (==)
class Student:
    def __init__(self, marks):
        self.marks = marks

    def __eq__(self, other):
        return self.marks == other.marks


s1 = Student(90)
s2 = Student(90)

print(s1 == s2)