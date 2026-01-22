import random
import string

def generate_password(length):
    # Define possible characters
    characters = string.ascii_letters + string.digits + string.punctuation
    
    # Generate a random password
    password = ''.join(random.choice(characters) for _ in range(length))
    return password

# Ask user for desired password length
try:
    length = int(input("Enter the desired password length: "))
    if length <= 0:
        print("Length must be greater than 0.")
    else:
        password = generate_password(length)
        print("Generated Password:", password)
except ValueError:
    print("Please enter a valid number.")



# 2nd method to making random password genarator

# import random
# import string

# # Get password length from user
# length = input("Enter desired password length: ")

# # Check if input is a valid number
# if length.isdigit() and int(length) > 0:
#     length = int(length)
#     characters = string.ascii_letters + string.digits + string.punctuation
#     password = ''.join(random.choice(characters) for _ in range(length))
#     print("Generated Password:", password)
# else:
#     print("Please enter a valid positive number.")
