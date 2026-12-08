class student:       #class 
    language="py"    #this is class attribute 
    total_number=1200000
    def getinfo(self):
        print(f"this language is {self.language}. the salary is {self.total_number}")
   
student1=student()  #object 1
student1.name="Rahul" # this is object attribute 
student1.getinfo()
print(student1.name,student1.language,student1.total_number)


#Dunder method 
class student:       #class 
    language="py"    #this is class attribute 
    total_number=1200000
    #dunder mean ->it's automatically call 
    #__init__->dunder method 
    def __init__(self):
        print("I am a good boy ")
       
    def getinfo(self):
        print(f"this language is {self.language}. the salary is {self.total_number}")
   
student1=student()  #object 1
student1.name="Rahul" # this is object attribute 
student1.getinfo()
print(student1.name,student1.language,student1.total_number)

