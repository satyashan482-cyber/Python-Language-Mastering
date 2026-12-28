'''
from random import randint
nemtn = randint(1 , )
ran = randint(1 , 2)
time = {
    1 : "am",
    2 : "pm"
}
tm = time[ran]

class Train:
    
    def __init__(self , trainNo ,fro , to):
        self.trainNo = trainNo
        self.fro = fro
        self.to = to
        while trainNo == nemtn:
            print("This Train number is already taken; please enter another train number.")
            trainNo = int(input("Enter your Train No. : "))
        self.trainNo = trainNo
        while fro and to == str:
            print("This location is Invalid.")
            input("Enter your place you are from : ") 
            input("Enter the place where you want to go : ")
        self.fro = fro
        self.to = to
    
    def book(self):
        print(f"Ticket is booked in train no: {self.trainNo} from {self.fro} to {self.to} on {randint(1 , 12)}.{randint(0 , 59)}.{tm}")
    
    def getStatus(self):
        print(f"Train no: {self.trainNo} is running successfully on time.")
    
    def getFare(self):
        print(f"Train fare in train no: {self.trainNo} from {self.fro} to {self.to} is {randint(222 , 5555)}.")

print("--------------------------------------------------------")
print("                   TRAIN REGISTRATION          ")
print("--------------------------------------------------------")

train_registration = Train(int(input("Enter your Train No. : ")) , input("Enter your place you are from : ") , input("Enter the place where you want to go : "))

train_registration.book()
'''
for i in range(1, 25000):
    print(i , end = "")
    print(" or " , end = "")