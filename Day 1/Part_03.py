# ************************    Loops in Python     ***************************************************************

#Loops are used to execute a block of code repeatedly until a certain condition is met.
#  In Python, there are two main types of loops: for loops and while loops.

# *******************    For loop in Python     *************************

# For loops are used to iterate over a sequence (such as a list, tuple, or string) or other iterable objects.
#  The syntax for a for loop is as follows:
#  for variable in sequence:         
#     # code block to be executed

#Example of a for loop:

fruits = ["apple", "banana", "cherry"]
for fruit in fruits:
    print(fruit)


# *******************     While loop in Python     ***********************

#While loops are used to execute a block of code as long as a certain condition is true. The syntax for a while loop is as follows:
# while condition:
#     # code block to be executed

#Example of a while loop:

count = 0
while count < 5:
    print(count)
    count += 1



# ******************     Break statement in Python   ****************************

# The break statement is used to exit a loop prematurely when a certain condition is met. 
# When the break statement is encountered, the loop is immediately terminated, and the program continues with the next statement after the loop.
#  For example:    

while True:
    user_input = input("Enter 'exit' to stop the loop: ")
    if user_input.lower() == 'exit':
        break
    else:
        print("You entered: " + user_input)




# *******************   Loop for iterating in a range of numbers:    ************************** 
  
for i in range(1, 11):
    print(i)

# The range() function generates a sequence of numbers. In this example, it generates numbers from 1 to 10 (the end value is exclusive). 
# The for loop iterates over this sequence and prints each number. Parameters of range() function:
    # 1. start: The starting value of the sequence (inclusive). If not specified, it defaults to 0.
    # 2. stop: The end value of the sequence (exclusive). This parameter is required. 
    # 3. step: The increment value between each number in the sequence. If not specified, it defaults to 1. For example, range(1, 11, 2) will generate the sequence 1, 3, 5, 7, 9.




# *******************    Strings in Python      *****************************

# In Python, a string is a sequence of characters used to store and manipulate text.
# It is one of the most common data types and is created by enclosing characters inside single quotes ('...'), double quotes ("..."), or triple quotes ('''...''' or """...""") for multi-line text.
# strings are also iterable, so you can use a for loop to iterate over each character in a string. For example:


# Single or Double quotes
name = "Nikhil"
tool = 'AWS CLI'

# Multi-line strings (Triple quotes)
description = """This script automates
the listing of S3 buckets."""

# Accessing characters (Indexing)
print(name[0])  # Output: N


# ***************    Why it matters for DevOps    ******************

# In your Python for DevOps journey, you will use strings to:

        # ----Parse log files (searching for "ERROR" or "ConnectionResetError").
        # ----Build dynamic AWS Resource Names (ARNs).
        # ----Handle JSON responses from boto3 (which are often converted from strings).




        
# ************************   Key Characteristics of Python Strings ******************

        # ----Immutable:- Once a string is created, you cannot change its individual characters. If you modify it, Python actually creates a new string in memory.
        # ----Ordered Sequence:- Each character in a string has a specific position called an index, starting from 0.
        # ----Iterable:- You can loop through a string character by character using a for loop.




# ***************   String Iteration    **********************

for char in message:
    print(char)

# This will print each character of the string "Hello, World!" on a new line.






#**************    String Concatenation      ***********************

# String concatenation is the process of combining two or more strings into one. 
# In Python, you can concatenate strings using the + operator. For example:

first_name = "John"
last_name = "Doe"
full_name = first_name + " " + last_name
print(full_name)

#This will output "John Doe".
#  The + operator is used to concatenate the first_name and last_name variables, with a space in between.





# ***************    String Formatting         *****************************

# String formatting is a way to insert values into a string. 
# In Python, you can use the f-string syntax (introduced in Python 3.6) to format strings. For example:

first_name = "John"
last_name = "Doe"
full_name = f"{first_name} and {last_name}"
print(full_name)

# This will output "John and Doe". The f-string syntax allows you to embed expressions inside string literals using curly braces {}.
#  The expressions are evaluated at runtime and their values are inserted into the string.



