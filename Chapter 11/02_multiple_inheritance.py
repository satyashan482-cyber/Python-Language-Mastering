class Employee:
    company = "NASA"
    def __init__(self , name , salary):
        self.name = name
        self.salary = salary
    
    def show(self):
        print(f"The name is {self.name} and the salary is {self.salary}")

class Coder:
    language = "Python"
    def printLanguages (self):
        print(f"Out of all the languages here is your language:{self.language}")

class Programmer(Employee , Coder):
    company  = "Quantam"
    def __init__(self , name , salary , language):
        self.name = name
        self.salary = salary
        self.language = language

    def showLanguage(self):
            print(f"The name is {self.name} and he is good with {self.language} language")

Aku = Programmer("Akshat" , 1200000 , "C++")
Namu = Employee("Naman" , 10000000)

Aku.show()
Aku.showLanguage()
Aku.printLanguages()