# ***************  Get the environment as input from user and print it on the screen  ************************

env = input("Enter the environment you want to work on (test/staging/production/dev): ")
print("You have selected the " + env + " environment.")




# User inut is always in string format, so we need to convert it to integer before performing any arithmetic operations

#  Typecasting is the process of converting a variable from one type to another.
#  In this case, we are converting the string input to an integer using the int() function before performing arithmetic operations.


a = input("Enter the first number: ")
b = input("Enter the second number: ")

print("The sum of " + a + " and " + b + " is: " + str(int(a) + int(b)))
print("The difference of " + a + " and " + b + " is: " + str(int(a) - int(b)))
print("The product of " + a + " and " + b + " is: " + str(int(a) * int(b)))
print("The quotient of " + a + " and " + b + " is: " + str(int(a) / int(b)))
print ("The modulus of " + a + " and " + b + " is: " + str(int(a) % int(b)))
print("The exponent of " + a + " and " + b + " is: " + str(int(a) ** int(b)))
print("The floor division of " + a + " and " + b + " is: " + str(int(a) // int(b)))
print("The type of a is: " + str(type(a)))
print("The type of b is: " + str(type(b)))

# Enter the first number: 50
# Enter the second number: 3
# The sum of 50 and 3 is: 53
# The difference of 50 and 3 is: 47
# The product of 50 and 3 is: 150
# The quotient of 50 and 3 is: 16.666666666666668
# The modulus of 50 and 3 is: 2
# The exponent of 50 and 3 is: 125000
# The floor division of 50 and 3 is: 16
# The type of a is: <class 'str'>
# The type of b is: <class 'str'>




# ****************  If-else statement    ******************************

# An if-else statement is a conditional control structure used to execute different blocks of code based on whether a specific condition evaluates to True or False.
# If the if condition is met, its indented code block runs; otherwise, the else block provides an alternative action to ensure the program handles both outcomes. 
# It is the fundamental way to build decision-making logic into Python scripts and automation tools.



age = int(input("Enter your age: "))    # It can only accept integer as input
if(age >=18):
    print("You are an adult.")
else:
    print("You are a minor.")





# *******************     If-elif-else statement     *****************

#If-elif-else statement is used to execute a block of code based on a condition.
#  It allows you to check multiple conditions and execute different code blocks accordingly.
#  The if statement checks the first condition, and if it is true, it executes the corresponding code block. 
#  If the first condition is false, it moves on to the next condition in the elif statement, and so on.
#  If none of the conditions are true, it executes the code block in the else statement.

#Multiple conditions can be checked using if-elif-else statements. In this case, we are checking the value of the environment variable and printing a message accordingly.


if(env == "test"):
    print("You are working on the test environment.")
elif(env == "staging"):
    print("You are working on the staging environment.")
elif(env == "production"):
    print("You are working on the production environment.")
elif(env == "dev"):
    print("You are working on the dev environment.")
else:
    print("Invalid environment selected. Please select from test, staging, production, or dev.")




# ****************************      Identation in Python   ****************************

# Four spaces are used for indentation in Python. Indentation is crucial in Python as it defines the scope of loops, functions, and other code blocks. 
# It is important to maintain consistent indentation to avoid syntax errors and ensure that the code executes correctly.

# For identation press tab key from keyboard or select the code block and press tab key to indent and shift + tab to unindent. 


