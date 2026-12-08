def student(name, age=21):
    print("Name:", name)
    print("Age:", age)

student("Rahul")
student("Amit", 22)

#*args
def add(*numbers):
    sum = 0
    for i in numbers:
        sum += i
    print("Sum =", sum)

add(10, 20)
add(10, 20, 30)
add(10, 20, 30, 40)