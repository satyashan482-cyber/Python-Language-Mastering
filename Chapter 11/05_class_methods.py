class Employee:
    a = 1
    
    @classmethod
    def show(cls):
        print(f"The value of a is {cls.a}")

emp = Employee()
emp.a = 45
emp.show()