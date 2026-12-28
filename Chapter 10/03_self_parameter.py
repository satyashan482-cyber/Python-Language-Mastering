class Employee:
    language = "Python" # This is a class Attribute
    salary = 1200000 # This is a class Attribute

    def getInfo(self):
        print(f"The language is {self.language}. The salary is {self.salary}")

    @staticmethod
    def greet():
        print("Good morning")


harry = Employee()
harry.language = "JavaScript" # This is a Object / Instance Attribute
print(harry.language , harry.salary)
harry.greet()
harry.getInfo()
# Employee.getInfo(harry)