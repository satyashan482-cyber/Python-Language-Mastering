class Employee:
    name = "str"
    language = "Py" # This is a class Attribute
    salary = 1200000


harry = Employee()
harry.name = "Harry" # This is a Object / Instance Attribute
print(harry.name, harry.language, harry.salary)

rohan = Employee()
rohan.name = "Rohan Roro Robinson" # This is a Object / Instance Attribute
print(rohan.name, rohan.salary, rohan.language)

# Here name is object / Instance attribute and salary and language are class attributes as they directly belong to the class