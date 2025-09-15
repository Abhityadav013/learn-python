# Strings is a primitive data type in python which uses character or group of character to make a word

first_name = 'Abhit'

last_name = "Yadav"

message = '''This is used for writing long multi line string and help to use
             pre in built methods for string'''

program = "Python Programing"

white_space = "  Python Course For Beginer     "

# ============================================================================================
# Method used with strings

# length -> len()
print("Length of the string:", len(first_name))  # length is 5 here

# elemnt by index
# python support 0 based indexing
# give element at index 0
print("First element of the string:", first_name[0])
# give element at index length - 1 i.e last element
print("Last element of the string:", first_name[-1])

# slice the string
# used to fetch certain letter from a string i.e. break the string and get the element
# syntax:
#       string[start_index:end_index+1]
# string: A b h i t
# index:  0 1 2 3 4
print(first_name[0:2])               # give Ab
print(program[0:])                   # give Python Programing
print(program[:4])                   # give Pyth
print(program[:])                    # give Python Programing
print(f"{first_name} {last_name}")   # format the string

# strip the string
# used for removing spaced ffrom string
# lstrip() for removing from left of string
# rstrip() for removing from right of string
print(white_space.strip())
