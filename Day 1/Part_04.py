# *********************************     Functions in Python         ****************************

# Functions in Python are defined using the def keyword, followed by the function name and parentheses.
# The code block within every function starts with a colon (:) and is indented. The syntax for defining a function is as follows:

# def function_name(parameters):
#     # code block to be executed

# Example of a function that takes two parameters and returns their sum:

def add_numbers(a, b):  #Function definition with parameters a and b
    return a + b

# You can call this function by passing two numbers as arguments, and it will return their sum. For example:
result = add_numbers(5, 3)

print("The sum of 5 and 3 is: " + str(result))
# This will output "The sum of 5 and 3 is: 8". The add_numbers function takes two parameters, a and b, and returns their sum. The result is then printed to the console.

# Functions can also have default parameter values.
#  If a parameter is not provided when the function is called, it will use the default value. For example:

def greet(name="Guest"):
    return "Hello, " + name + "!"

print(greet())  # This will use the default value "Guest"
print(greet("Alice"))  # This will use the provided value "Alice"



#***********************   Why we use functions in programming:   *****************************

# 1. Reusability: Functions allow you to reuse code. Once a function is defined, you can call it multiple times with different arguments, which helps to avoid code duplication and makes your program more efficient.
# 2. Modularity: Functions help to break down a complex problem into smaller, more manageable pieces. This makes it easier to understand and maintain your code.
# 3. Readability: Functions can improve the readability of your code by giving meaningful names to blocks of code. This makes it easier for others (or yourself in the future) to understand what the code is doing.
# 4. Testing and Debugging: Functions allow you to test and debug specific parts of your code independently. You can isolate a function and test it with different inputs to ensure it works correctly, which can help to identify and fix bugs more efficiently. 
# 5. Abstraction: Functions provide a level of abstraction by hiding the implementation details. You can use a function without needing to understand how it works internally, which can simplify the development process and allow you to focus on higher-level logic.
# 6. Code Organization: Functions help to organize your code into logical sections. This can make it easier to navigate and maintain your codebase, especially as it grows in size and complexity. 
# 7. Performance: In some cases, using functions can improve the performance of your code by allowing you to optimize specific parts of your program. For example, you can use a function to perform a computationally intensive task and optimize it separately from the rest of your code.



#  How to get current CPU usage percentage in Python:
# You can use the psutil library to get the current CPU usage percentage in Python.
#  First, you need to install the psutil library if you haven't already. You can do this using pip:  pip install psutil

#  psutil (python system and process utilities) is a cross-platform library for Python, useful for monitoring system resources (CPU, memory, disks, network, sensors) and managing running processes.
#  It supports Linux, Windows, macOS, and other systems, replacing command-line tools like top, ps, and netstat.
  
#   Then, you can use the following code to get the current CPU usage percentage:


import psutil 

def check_cpu_threshold():
    usercpu= int(input("Enter the CPU usage threshold percentage: "))
    
    current_cpu_usage = psutil.cpu_percent(interval=1) 
    #In last 1 second, it will calculate the average CPU usage percentage and return it as a float value. The interval parameter specifies the time to wait before calculating the CPU usage percentage. If you set it to 0, it will return the current CPU usage percentage without waiting.

    if current_cpu_usage > usercpu:
        print("Current CPU usage percentage: " + str(current_cpu_usage) + "%")
        print("CPU usage is above the user-defined threshold. Consider optimizing your code or upgrading your hardware.")
        print("Email notification sent to the user regarding high CPU usage.....")
    else:   
        print("Current CPU usage percentage: " + str(current_cpu_usage) + "%")
        print("CPU usage is within the acceptable range.")  


check_cpu_threshold()



