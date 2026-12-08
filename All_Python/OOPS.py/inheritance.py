class employee:
    company="ITC"
    def show(self):
        print(f"The name of the employee is {self.name} andd the salary is {self.salary}")
        
        
class programmer(employee):
    company="ITC Infotech"
    def showlanguage(self):
        print(f"The name is {self.name} and he is good with{self.language}language")
        
a=employee()
b=programmer()

print(a.company,b.company)