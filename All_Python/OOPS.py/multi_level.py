#parent class
class Employee:
     a=1
#chile1 class     
class programmer(Employee):
    b=2
#chile2 class 
class manager(programmer):
    c=3
    
o=Employee()
print(o.a)#print the a attribute 

o=programmer()
print(o.a,o.b)

o=manager()
print(o.a,o.b,o.c)