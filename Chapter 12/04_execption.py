try:
    a = int (input("Enter a number: "))
    print(a)

except ValueError:
    print("Error: Please enter a valid integer.")

print("Program continues after exception handling.")