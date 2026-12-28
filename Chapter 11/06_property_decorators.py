class Employee:
    a = 1
    empname: str
    
    @classmethod
    def show(cls):
        print(f"The value of a is {cls.a}")

    @property
    def name(self):
        return f"{self.empfname} , {self.emplname}"
    
    @name.setter
    def name (self, value):
        self.empfname = value.split(" ")[0]
        self.emplname = value.split(" ")[1]

emp = Employee()
emp.a = 45

emp.name = "Akshat Singh"
print(emp.name)

emp.show()