from random import randint

class train:
    def __init__(self,trainNo):
        self.trainNo=trainNo
    def book(self,fro,to):
        print(f"ticket is booked in train number :{self.trainNo} from{fro}to{to}")
        
    def getstatus(self):
        print(f"train fare in train number:{self.trainNo} is running on time")
    
    def getfare(self,fro,to):
        print(f"ticket fare in tarin number : {self.trainNo} from{fro} to {to} is {randint(222,555)}")   
        
t=train(12399)
t.book("vns","delhi") 
        