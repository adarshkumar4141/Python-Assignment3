# Python Assignment3:

# THEORY AND CONCEPTS:
# Q1.(A).Ans:Mutable and Immutable Objects
# Mutable objects are those whose values can be changed after they are created.
# Eg:list and dictionary.

# Immutable objects are those whose values cannot be changed after creation.
# Eg:string and tuple.

# A string is immutable because its individual characters cannot be changed
# after it is created. Any modification creates a new string.
#
# Q1.(B).Ans:List and Tuple
# List:
# - A list is mutable.
# - It uses square brackets[].
# - Eg:[10, 20, 30]
#
# Tuple:
# - A tuple is immutable.
# - It uses parentheses: ().
# - Eg:(10, 20, 30)
#
# List and NumPy Array
# List:
# - A list can store different data types.
# - It is a built-in Python data structure.
#
# NumPy Array:
# - A NumPy array generally stores elements of the same data type.
# - It is provided by the NumPy library.

# Q1.(C).Ans:Stack Frames:
# Stack frames store information about function calls, local variables,
# and function execution.
#
# Heap Objects:
# Heap memory stores objects such as lists, dictionaries, strings, and
# other data created during program execution.
#
# Reference Counting:
# Reference counting counts how many references point to an object.
# When the reference count becomes zero, the object can be removed from memory.
#
# Garbage Collection:
# Garbage collection automatically identifies and removes unused objects
# from memory, including certain reference cycles.


# PRACTICAL PYTHON PROGRAMMING:
# Q2(A)Ans:: Stack using a List

# stack = []
# stack.append(10)
# stack.append(20)

# print("Stack:", stack)  # Output: [10, 20]

# stack.pop()
# print("Stack after removal:", stack)  # Output: [10]

# Queue using deque
# from collections import deque

# queue = deque()
# queue.append(10)
# queue.append(20)

# print("Queue:", queue)  # Output: deque([10, 20])

# queue.popleft()
# print("Queue after removal:", queue)  # Output: deque([20])


# Q2(B.Ans): Create and update a dictionary

# student = {
#     "Aman": 85,
#     "Adarsh": 90,
#     "Sonal": 95
# }

# print(student)

# Adding a new student
# student["Saurabh"] = 92

# Update marks
# student["Aman"] = 100

# Display marks using get()
# print("Aman's Marks:", student.get("Aman"))
# print("Student Details:", student)


# Remove duplicates using a set

# numbers = [10, 20,40,30,40, 30]
# unique_numbers = list(set(numbers))

# print("After Removing Duplicates:", unique_numbers)


# Q2(C.Ans): Division with exception handling

# try:
#     num1 = float(input("Enter first number: "))
#     num2 = float(input("Enter second number: "))

#     if num2 < 0:
#         raise ValueError("Divisor cannot be negative")

#     result = num1 / num2
#     print("Result:", result)

# except ZeroDivisionError:
#     print("Error: Cannot divide by zero")

# except ValueError as e:
#     print("Error:", e)

# finally:
#     print("Program Completed")


# OUTPUT ANALYSIS:

# Q3(A.Ans): String operations

# s = "python"
# t = s.upper()

# print(s)                 # Output: python
# print(t)                 # Output: PYTHON
# print(s[1:4])            # Output: yth
# print(s.replace("y", "Y"))  # Output: pYthon
# print(s)                 # Output: python


# Q3(B.Ans): List aliasing and tuple immutability

# a = [1, 2, 3]
# b = a
# b.append(4)

# print(a)       # Output: [1, 2, 3, 4]
# print(a is b)  # Output: True

# x = (1, 2)

# try:
#     x[0] = 9
# except TypeError:
#     print("No change")

# finally:
#     print("Done")

# The list a is mutable, so its elements can be changed.
# The tuple x is immutable, so its elements cannot be changed after creation.


# Q3(C.Ans): Dictionary and set operations

# d={"a": 1, "b": 2}
# d["c"] = 3
# d["a"] = 10

# print(d)             # Output: {'a': 10, 'b': 2, 'c': 3}
# print(d.get("z", 0)) # Output: 0

# s={1, 2, 2, 3}

# print(len(s))  # Output: 3
# print(2 in s)  # Output: True
