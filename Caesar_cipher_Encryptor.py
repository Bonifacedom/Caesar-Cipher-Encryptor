import time

# Define alphabets
UPPER = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
LOWER = "abcdefghijklmnopqrstuvwxyz"

def encrypt(text, key):
    """Encrypts a string using Caesar Cipher with a given key, preserving case."""
    key = int(key)
    encrypted = ""

    for letter in text:
        if letter in UPPER:
            index = UPPER.find(letter)
            index = (index + key) % len(UPPER)
            encrypted += UPPER[index]
        elif letter in LOWER:
            index = LOWER.find(letter)
            index = (index + key) % len(LOWER)
            encrypted += LOWER[index]
        else:
            encrypted += letter  # Leave non-alphabet characters unchanged
    return encrypted

def decrypt(text, key):
    """Decrypts a string using Caesar Cipher with a given key, preserving case."""
    key = int(key)
    decrypted = ""

    for letter in text:
        if letter in UPPER:
            index = UPPER.find(letter)
            index = (index - key) % len(UPPER)
            decrypted += UPPER[index]
        elif letter in LOWER:
            index = LOWER.find(letter)
            index = (index - key) % len(LOWER)
            decrypted += LOWER[index]
        else:
            decrypted += letter
    return decrypted

# Main program loop
print("Caesar Cipher, by Group 5 (Cohort 3)")
while True:
    time.sleep(1)
    while True:
        response = input("What would you like me to do, (e)ncrypt or (d)ecrypt?\n> ").lower()
        if response.startswith("e"):
            mode = "encrypt"
            break
        elif response.startswith("d"):
            mode = "decrypt"
            break
        else:
            print("Invalid input! Please type either 'e' to encrypt or 'd' to decrypt.")

    text = input(f"Enter the text you want me to {mode}:\n> ")

    while True:
        key = input("Enter number of shift/key (Valid numbers are from 0 to 25):\n> ")
        try:
            key = int(key)
            if 0 <= key <= 25:
                break
            else:
                print("Key must be between 0 and 25.")
        except ValueError:
            print("Please input a valid number.")

    if mode == "encrypt":
        print("\nEncrypted text:")
        print(encrypt(text, key))
    else:
        print("\nDecrypted text:")
        print(decrypt(text, key))

    time.sleep(1)
    again = input("Anything else? Type 'y' for yes or 'n' for no:\n> ").lower()
    if not again.startswith("y"):
        print("Goodbye!")
        break