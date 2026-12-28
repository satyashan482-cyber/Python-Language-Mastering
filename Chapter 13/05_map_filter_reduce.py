from functools import reduce

# Map Example

l = [1, 2, 3, 4, 5]

square = lambda x: x * x

sqlist = map(square, l)
print(list(sqlist))  # Output: [1, 4, 9, 16, 25]

# Filter Example

def even(x):
    if x % 2 == 0:
        return True
    return False

even_numbers = filter(even, l)
print(list(even_numbers))  # Output: [2, 4]

# Reduce Example

def sum(a, b):
    return a + b

print(reduce(sum, l))  # Output: 15