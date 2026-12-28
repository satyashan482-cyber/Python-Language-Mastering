def inch_to_cms(inch):
    return inch * 2.54

inch = float(input("Enter the length in inches: "))
print(f"The length in centimeters is: {inch_to_cms(inch)}")