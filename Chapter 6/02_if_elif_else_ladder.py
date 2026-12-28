a = int(input("Enter your age: "))

# If elif else Ladder

if(a>=18):
    print("You are above the age of the consent.")
    print("Good for you.")

elif(a<0):
    print("You have entered an invalid negative age.")

elif(a==0):
    print("You have entered 0 which is not a valid age.")

else:
    print("You are below the age of the consent.")

print("End of Program.")  