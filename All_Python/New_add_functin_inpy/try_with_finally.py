#ishme main function ka kam hot ahai hai ..
#other code app return kar dete hai hai to code aage ka information nhi padta hai 
#but in try_with finally mai return ke badd bhi finally kam karge 


def main():
    try:
        a=int(input("hey ,enter a number :"))
        print(a)
        return 
    except Exception as e:
        print(e)
        return
    
    finally:
        print("hey,I am inside of finally")
        
main() 