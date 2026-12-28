class Employee:
    language = "Python" # This is a class Attribute
    salary = 1200000 # This is a class Attribute


harry = Employee()
harry.language = "JavaScript" # This is a Object / Instance Attribute
print(harry.language, harry.salary)