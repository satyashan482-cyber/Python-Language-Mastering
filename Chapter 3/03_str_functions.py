name = "Harry"

# A string variable used for many examples
text = "hello world"


# capitalize() - Converts the first character to uppercase
# and the remaining characters to lowercase.
print(text.capitalize())


# casefold() - Converts the string to lowercase.
# It is more aggressive than lower() and useful for comparisons.
print(text.casefold())


# center() - Returns a centered string within a specified width.
print(text.center(20))


# count() - Returns the number of times a specified value occurs.
print(text.count("l"))


# encode() - Converts the string into bytes.
print(text.encode())


# endswith() - Returns True if the string ends with
# the specified value; otherwise returns False.
print(text.endswith("world"))


# expandtabs() - Replaces tab characters (\t)
# with a specified number of spaces.
text_with_tab = "hello\tworld"
print(text_with_tab.expandtabs(10))


# find() - Searches for a specified value and returns
# its position. Returns -1 if the value is not found.
print(text.find("world"))


# format() - Formats specified values inside a string.
text_format = "Hello, {}!"
print(text_format.format("Akshat"))


# format_map() - Formats a string using values
# from a dictionary or mapping.
text_map = "Hello, {name}!"
data = {"name": "Akshat"}
print(text_map.format_map(data))


# index() - Searches for a specified value and returns
# its position. Gives an error if the value is not found.
print(text.index("world"))


# isalnum() - Returns True if all characters are
# letters or numbers.
text_alnum = "Hello123"
print(text_alnum.isalnum())


# isalpha() - Returns True if all characters
# are alphabetic letters.
text_alpha = "Hello"
print(text_alpha.isalpha())


# isascii() - Returns True if all characters
# are ASCII characters.
print(text.isascii())


# isdecimal() - Returns True if all characters
# are decimal characters.
text_decimal = "123"
print(text_decimal.isdecimal())


# isdigit() - Returns True if all characters
# are digits.
text_digit = "123"
print(text_digit.isdigit())


# isidentifier() - Returns True if the string
# is a valid Python identifier (variable name).
text_identifier = "hello_world"
print(text_identifier.isidentifier())


# islower() - Returns True if all alphabetic
# characters are lowercase.
print(text.islower())


# isnumeric() - Returns True if all characters
# represent numeric values.
text_numeric = "123"
print(text_numeric.isnumeric())


# isprintable() - Returns True if all characters
# in the string are printable.
print(text.isprintable())


# isspace() - Returns True if all characters
# are whitespace characters.
text_space = "   "
print(text_space.isspace())


# istitle() - Returns True if the string follows
# title case rules.
text_title = "Hello World"
print(text_title.istitle())


# isupper() - Returns True if all alphabetic
# characters are uppercase.
text_upper = "HELLO WORLD"
print(text_upper.isupper())


# join() - Joins elements of an iterable
# using the string as a separator.
separator = " "
words = ["Hello", "World", "Python"]
print(separator.join(words))


# ljust() - Aligns the string to the left
# within a specified width.
print(text.ljust(20))


# lower() - Converts all alphabetic characters
# in the string to lowercase.
print(text.lower())


# lstrip() - Removes whitespace or specified
# characters from the left side of the string.
text_spaces = "   hello world   "
print(text_spaces.lstrip())


# maketrans() - Creates a translation table
# that can be used with translate().
translation_table = str.maketrans("ae", "12")
print(translation_table)


# partition() - Splits the string into three parts
# at the first occurrence of a separator.
print(text.partition(" "))


# removeprefix() - Removes the specified prefix
# from the beginning of the string if it exists.
text_prefix = "HelloWorld"
print(text_prefix.removeprefix("Hello"))


# removesuffix() - Removes the specified suffix
# from the end of the string if it exists.
text_suffix = "HelloWorld"
print(text_suffix.removesuffix("World"))


# replace() - Replaces specified text with
# another specified text.
print(text.replace("world", "Python"))


# rfind() - Searches for a specified value starting
# from the right and returns its position.
# Returns -1 if not found.
print(text.rfind("o"))


# rindex() - Searches from the right and returns
# the position of a specified value.
# Gives an error if the value is not found.
print(text.rindex("o"))


# rjust() - Aligns the string to the right
# within a specified width.
print(text.rjust(20))


# rpartition() - Splits the string into three parts
# at the last occurrence of a separator.
print(text.rpartition(" "))


# rsplit() - Splits the string starting
# from the right side.
print(text.rsplit(" "))


# rstrip() - Removes whitespace or specified
# characters from the right side of the string.
print(text_spaces.rstrip())


# split() - Splits a string into a list
# using a specified separator.
print(text.split(" "))


# splitlines() - Splits a string into a list
# at line breaks.
text_lines = "Hello\nWorld\nPython"
print(text_lines.splitlines())


# startswith() - Returns True if the string starts
# with the specified value.
print(text.startswith("hello"))


# strip() - Removes whitespace or specified characters
# from both the beginning and end of the string.
print(text_spaces.strip())


# swapcase() - Changes uppercase letters to lowercase
# and lowercase letters to uppercase.
print(text.swapcase())


# title() - Converts the first character of
# every word to uppercase.
print(text.title())


# translate() - Replaces characters according
# to a translation table.
translation_table = str.maketrans("ae", "12")
print(text.translate(translation_table))


# upper() - Converts all alphabetic characters
# in the string to uppercase.
print(text.upper())


# zfill() - Adds zeros (0) at the beginning
# of the string until it reaches a specified length.
text_number = "42"
print(text_number.zfill(5))