class Calculator :
    def __init__(self , number) :
        self.number = number

    def square(self):
        print (f"The square of number {self.number} is {self.number*self.number}")

    def cube(self):
        print(f"The cube of number {self.number} is {self.number*self.number*self.number}")

    def squareroot(self):
        print(f"The squareroot of number {self.number} is {self.number**1/2}")

    @staticmethod
    def greet():
        print("Hello you Fu*k!")

scsr = Calculator(int(input("Enter your number for calculation : ")))
scsr.greet()
scsr.square()
scsr.cube()
scsr.squareroot()