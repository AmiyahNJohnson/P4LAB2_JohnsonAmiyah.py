# CTI-110
# P4LAB2 - Multiplication Table
# Amiyah Johnson
# Date: 10/29/2025

# This program displays the multiplication table for a positive integer
# and handles negative input properly. It uses both a while loop and a for loop.

run_program = "yes"

while run_program.lower() == "yes":
number = int(input("Enter an integer: "))

if number < 0:
print("This program does not handle negative numbers.")
else:
# for loop to display multiplication table from 1 to 12
for i in range(1, 13):
print(f"{number} * {i} = {number * i}")

print() # blank line for spacing
run_program = input("Would you like to run the program again? ")

print("\nExiting program...")
