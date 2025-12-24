#This program is the starter code for the Programming Caesar's Cipher Project. 
# This code is inspired by Cracking Codes with Python: An Introduction to Building and Breaking Ciphers by Al Sweigart https://www.nostarch.com/crackingcodes (BSD Licensed)

# Global variables
possibleCharacters = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
initialposition = 0
shiftedposition = 0
shiftedMessage = ""

# Run code

# Introduction
print("Welcome! This program will encrypt or decrypt your secret message using the Caesar cipher. \n\nWhen creating your message, you may only choose from the following characters: " + possibleCharacters + "\n\nLet's get started!\n")

# Receive user input
initialMessage = input("What is your message? ")
key = input("What is your key? Choose a number between 0 and 25. ")
mode = input("Would you like to encrypt or decrypt your message? ")

# Encrypt or decrypt the message
for character in initialMessage:
    if character in possibleCharacters:
        initialposition = possibleCharacters.find(character)
    
        if mode.lower() == "encrypt":
            shiftedposition = initialposition + int(key)
        elif mode.lower() == "decrypt":
            shiftedposition = initialposition - int(key)

        if shiftedposition >= len(possibleCharacters):
            shiftedposition = shiftedposition - len(possibleCharacters)
        elif shiftedposition < 0:
            shiftedposition = shiftedposition + len(possibleCharacters)

        shiftedMessage += (possibleCharacters[shiftedposition])

    else:
        shiftedMessage += character

# Print the shifted message
print("Your " + mode + "ed message is: " + shiftedMessage)
