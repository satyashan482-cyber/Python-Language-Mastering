a = 89

def myFunc():
    global a
    a = 90
    print(a)

print(a)
myFunc()