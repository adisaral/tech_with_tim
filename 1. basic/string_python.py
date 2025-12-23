
hello = "hellO"
print(type(hello))  # Output: <class 'str'>
#! Everything is object in Python, including strings

# methods of string - with dot operator
print(hello.upper())  # Output: "HELLO "
print(hello.lower())  # Output: "hello "
print(hello.capitalize())  # Output: "Hello "
print(hello.count("l"))  # Output: 2
print(hello.strip())  # Output: "Hello"
print(hello.replace("H", "J"))  # Output: "Jello "
print(hello.split("e"))  # Output: ['H', 'llo ']
print("length", len(hello))  # Output: 6

# string concatenation
print("*"*20, "String Concatenation", "*"*20)
first_name = "John"
last_name = "Doe"
full_name = first_name + " " + last_name
print(full_name)  # Output: "John Doe"

# string formatting
print("*"*20, "String Formatting", "*"*20)
age = 30
greeting = "My name is {} and I am {} years old.".format(full_name, age)
print(greeting)  # Output: "My name is John Doe and I am 30 years old."
print(f"My name is {full_name} and I am {age} years old.")

# string multiplication
repeat_hello = "Hello!" * 3
print(repeat_hello)  # Output: "Hello! Hello! Hello! "


# String Equality and Methods
print("*"*20, "String Equality", "*"*20)
str1 = "Hello"
str2 = "hello"
print("Are the strings equal?", str1 == str2)  # Output: False
print("a" > "b")  # Output: False (based on ASCII values)
print("ord(a)", ord("a"))  # Output: 97
print("apple" < "aanana")  # Output: True (lexicographical comparison)
