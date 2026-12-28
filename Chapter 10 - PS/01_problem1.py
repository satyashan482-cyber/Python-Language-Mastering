class Programmer:
    company = "Microsoft"
    def __init__(self, name, salary, pincode):
        self.name = name
        self.salary = salary
        self.pincode = pincode

Programmer_information = Programmer (input("Enter your name : "),int(input("Enter your salary : ")),int(input("Enter your pincode : ")))

if (Programmer_information.salary > 1000000):
    Programmer_information.salary = (Programmer_information.salary - 1000000)

print(f"Your company is {Programmer_information.company}\nYour name is {Programmer_information.name}\nYour salary is {Programmer_information.salary}\nYour pincode is {Programmer_information.pincode}")