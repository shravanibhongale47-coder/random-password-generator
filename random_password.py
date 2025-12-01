import random
import string

# Ask user for password length
try:
    length = int(input("Enter password length: "))
    if length <= 0:
        print("❌ Password length must be a positive number!")
        exit()
except ValueError:
    print("❌ Invalid input! Please enter a number.")
    exit()

# Ask user what to include
print("\nInclude the following character types? (y/n)")

include_letters = input("Letters (A-Z, a-z)? ").lower() == 'y'
include_numbers = input("Numbers (0-9)? ").lower() == 'y'
include_symbols = input("Symbols (!@#$...) ? ").lower() == 'y'

# Build character set
characters = ""

if include_letters:
    characters += string.ascii_letters
if include_numbers:
    characters += string.digits
if include_symbols:
    characters += string.punctuation

# Validate character selection
if not characters:
    print("❌ No character types selected! Cannot generate password.")
    exit()

# Generate password
password = "".join(random.choice(characters) for _ in range(length))

# Display result
print("\nGenerated Password:")
print("👉 " + password)
