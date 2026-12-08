# Calculator class
class Calculator:

    def __init__(self, n):
        self.n = n
    # Square
    def square(self):
        print(f"The square is {self.n * self.n}")

    # Cube
    def cube(self):
        print(f"The cube is {self.n * self.n * self.n}")

    # Square root
    def squareroot(self):
        print(f"The square root is {self.n ** 0.5}")

    # Static method
    @staticmethod
    def hello():
        print("Hello sir, I am Rahul")


# Creating object
a = Calculator(4)

# Calling methods
a.hello()
a.square()
a.squareroot()
a.cube()
