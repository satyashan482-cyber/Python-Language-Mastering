class Employee:
    name ="str"
    language = "Python" # This is a class Attribute
    salary = 1200000 # This is a class Attribute

    def __init__(self , name , salary , language): # Dunder method which is automatically called.
        print("I am creating an object.")
        self.name = name
        self.salary = salary
        self.language = language
    
    def getInfo(self):
        print(f"The language is {self.language}. The salary is {self.salary}")

    @staticmethod
    def greet():
        print("Good morning")

harry = Employee("Harry" , 1300000 , "JavaScript")
# harry.name = "Harry"
print(harry.name , harry.salary , harry.language)

rohan = Employee("Rohan" , 1200000 , "TypeScript")
print(rohan.name , rohan.salary , rohan.language)