user_input = input("Enter something: ")
if user_input.isdigit():
    print("You entered a number.")
elif user_input.isalpha():
    print("You entered alphabetic characters.")
elif user_input.isalnum():
    print("You entered alphanumeric characters.")
else:
    print("You entered special characters or whitespace.")
