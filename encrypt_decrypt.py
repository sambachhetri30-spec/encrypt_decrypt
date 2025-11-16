#!/bin/python3 
#simple project 

# Color Codes
RED = "\033[31m"
GREEN = "\033[32m"
YELLOW = "\033[33m"
CYAN = "\033[36m"
RESET = "\033[0m"

def encrypt(text, shift):
    result = ""
    for ch in text:
        if ch.isalpha():
            base = ord('A') if ch.isupper() else ord('a')
            result += chr((ord(ch) - base + shift) % 26 + base)
        else:
            result += ch
    return result

def decrypt(text, shift):
    return encrypt(text, -shift)


while True:
    print(CYAN + "\n------- Caesar Cipher ------" + RESET)
    print(YELLOW + "1. Encrypt" + RESET)
    print(YELLOW + "2. Decrypt" + RESET)
    print(YELLOW + "3. Exit" + RESET)

    choice = input(CYAN + "Choose option (1, 2, or 3): " + RESET)

    if choice == "1":
        text = input(CYAN + "Enter text to encrypt: " + RESET)
        shift = int(input(CYAN + "Enter shift value: " + RESET))
        print(GREEN + "Encrypted: " + encrypt(text, shift) + RESET)

    elif choice == "2":
        text = input(CYAN + "Enter text to decrypt: " + RESET)
        shift = int(input(CYAN + "Enter shift value: " + RESET))
        print(GREEN + "Decrypted: " + decrypt(text, shift) + RESET)

    elif choice == "3":
        print(GREEN + "Exiting program. Goodbye!" + RESET)
        break

    else:
        print(RED + "Invalid choice! Try again." + RESET)
