class Employee:
    def __init__(self):
        print("Constructer of Employee.")
    
    a = "a b c d e f g h i "

class Programmer(Employee):
    def __init__(self):
        print("Constructer of Programmer.")
    
    b = "j k m n o p q r s "

class ProgrammerManager(Programmer):
    def __init__(self):
        super().__init__ ()   
        print("Constructer of ProgrammerManager.")
    
    c = "t u v w x y z 1 2 "

papa = Employee()
print(f"Employee papa ne kaha {papa.a}") # Prints a attribute

beta = Programmer()
print(f"Programmer ke beta ne kaha {beta.a}") # Prints a attribute
print(f"{beta.b}") # Prints b attribute

beta_ke_beta = ProgrammerManager()
print(f"Programmer Manager ke beta ke beta ne kaha {beta_ke_beta.a}") # Prints a attribute
print(f"{beta_ke_beta.b}") # Prints b attribute
print(f"{beta_ke_beta.c}") # Prints c attribute