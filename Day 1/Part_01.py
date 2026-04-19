# ***********************      What is Python ?      **********************

# Python is a high-level, interpreted, object-oriented programming language that is designed to be simple, readable, and easy to learn.
# It was created by Guido van Rossum and first released in 1991.
# Python is widely used for: Web development ,Data science ,Artificial intelligence, Machine learning ,Game development,Automation and scripting.



# ************************   Features of Python       *********************

# 1. Easy to Learn and Use

#     Python has simple and readable syntax similar to English.
#     This makes it beginner-friendly and easy to understand.

# 2. Interpreted Language

#     Python executes code line by line without compilation.
#     This helps in easy debugging and quick testing.

# 3. High-Level Language

#     Python hides complex details like memory management.
#     Developers can focus on logic instead of low-level operations.

# 4. Object-Oriented

#     Python supports classes, objects, inheritance, and polymorphism.
#     It helps in organizing code and promoting reusability.

# 5. Dynamically Typed

#     No need to declare variable data types explicitly.
#     The type is decided automatically at runtime.

# 6. Portable

#     Python programs can run on different operating systems.
#     No need to change code for platforms like Windows or Linux.

# 7. Large Standard Library

#     Python provides many built-in modules and functions.
#     This reduces the need to write code from scratch.

# 8. Open Source

#     Python is free to use and distribute.
#     It has a large community for support and development.

# 9. Extensible

#     Python can be combined with languages like C and C++.
#     This allows performance optimization for critical parts.

# 10. Versatile

#     Python is used in web development, AI, data science, and automation.
#     It supports multiple programming paradigms.







# **********************   Why Python is Used in DevOps   ********************************

# Python is one of the most popular languages in DevOps because it helps automate tasks, manage infrastructure, and build efficient workflows.

# 1. Automation of Repetitive Tasks

#     DevOps involves many repetitive tasks like deployments, backups, and monitoring.
#     Python scripts can automate these tasks, saving time and reducing human errors.

# 2. Easy Integration with Tools

#     Python integrates well with DevOps tools like Docker, Kubernetes, and Jenkins.
#     It allows engineers to control and customize workflows easily.

# 3. Infrastructure as Code (IaC)

#     Python is used to manage cloud infrastructure programmatically.
#     Libraries like Boto3 help automate AWS services.

# 4. Strong Scripting Capabilities

#     Python is excellent for writing small scripts for system tasks.
#     It can handle file operations, logs, processes, and networking easily.

# 5. Large Ecosystem and Libraries

#     Python has many libraries for DevOps like paramiko, requests, and fabric.
#     These libraries simplify tasks like SSH access, API calls, and automation.

# 6. Readable and Maintainable Code

#     Python’s clean syntax makes scripts easy to read and maintain.
#     This is important when multiple DevOps engineers work together.

# 7. Cross-Platform Support

#     Python works on Linux, Windows, and Mac.
#     DevOps engineers can write one script and run it anywhere.

# 8. Fast Development Speed

#     Python allows rapid development of tools and scripts.
#     This helps teams deliver features and fixes quickly.

# 9. Used in CI/CD Pipelines

#     Python is often used to write scripts in CI/CD pipelines.
#     It helps automate build, test, and deployment processes.

# 10. Strong Community Support

#     Python has a huge community and documentation.
#     DevOps engineers can easily find solutions and resources.







# **********************************  Environments in Software Development (DevOps) ******************************

# In DevOps, applications go through multiple environments before reaching users. Each environment has a specific purpose to ensure quality and stability.
# Python can fetch metrics and applies logic on them for system health checks in DevOps.

# 1. Development Environment (Dev)

#     The development environment is where developers write and test code locally.
#     It is mainly used for building features, fixing bugs, and experimenting.

#         ---Developers run code on their own machines
#         ---Frequent changes and updates happen here
#         ---Errors are common and acceptable during development


# 2. Testing Environment (Test)

#     The testing environment is used to check whether the application works correctly.
#     QA engineers and automated tests validate features and find bugs.

#         ---Includes unit testing, integration testing, system testing
#         ---Ensures code quality and functionality
#         ---Bugs are identified and reported here


# 3. Staging Environment (Pre-Production)

#     The staging environment is a replica of the production environment.
#     It is used to test the application in real-world conditions before release.

#         ---Same configuration as production (servers, database, etc.)
#         ---Used for final testing and user acceptance testing (UAT)
#         ---Helps catch issues before going live


# 4. Production Environment (Prod)
#     The production environment is the live environment used by real users.
#     This is where the final, stable version of the application runs.

#         ---Must be stable, secure, and highly available
#         ---Real users interact with the system
#         ---Any failure here directly affects users and business

# 🔁 Simple Flow

# Development → Testing → Staging → Production

# In medium to big companies, fresher are not allow to touch production environments and freshers can touch only development
#   and staging environment, but in some startups freshers have access to Production environments.






#Hello dosto, this is a comment and not printed

# Script : set of instructions to be executed by the computer

#Output : The output of a program is the result or information produced by the execution of the program. It can be displayed on the screen, saved to a file, or sent to another device. Output can take various forms, such as text, numbers, images, or even sounds.
# In Python, you can produce output using the print() function. For example:
print("Hello, World!")




#Variables : A variable is a container for storing data values. It is a way to label and store information in a program. 
# Variables can hold different types of data, such as numbers, text, or more complex data structures.
#  They allow programmers to manipulate and work with data in a flexible and dynamic way.

# In Python, you can create a variable by assigning a value to it using the equals sign (=). For example:
name = "Alice"
age = 30




#Constants : A constant is a value that cannot be changed once it has been assigned.
#  It is a fixed value that remains the same throughout the program.
#  Constants are often used to represent values that should not be modified, such as mathematical constants (e.g., pi) or configuration settings.
#  In Python, there is no built-in way to create true constants, but by convention, variables that are meant to be constants are typically written in uppercase letters.
 
PI = 3.14159
MAX_CONNECTIONS = 100




#operators : Operators are symbols or special characters that perform specific operations on one or more operands (values). 
# They are used to manipulate data and perform calculations in programming languages.
#  Operators can be categorized into different types, such as arithmetic operators, comparison operators, logical operators, and assignment operators.

# Types of operators in python :
# 1. Arithmetic Operators: +, -, *, /, %, **, //  
# 2. Comparison Operators: ==, !=, >, <, >=, <=
# 3. Logical Operators: and, or, not
# 4. Assignment Operators: =, +=, -=, *=, /=, %=, **=, //=




# Types of data in python :
# 1. Numeric Types: int, float, complex
# 2. Sequence Types: list, tuple, range
# 3. Text Type: str
# 4. Mapping Type: dict
# 5. Set Types: set, frozenset



# typeof(VARIABLE_NAME (For example PI)) : This is a built-in function in Python that returns the type of the specified object. 
# In this case, it will return the type of the constant PI, which is a float.
x = 10
print(type(x))   # <class 'int'>



# type python -v in terminal to launch the python interpreter and check the version of python installed on your system.
#  Native REPL (Read-Eval-Print Loop) is an interactive programming environment that allows you to enter and execute Python code line by line.
#  It provides immediate feedback and is useful for testing and experimenting with code snippets.

# For example, you can open the terminal and type:
# python -v
# For exiting the REPL, you can use the exit() function or press Ctrl + D (on Unix/Linux) or Ctrl + Z followed by Enter (on Windows).



