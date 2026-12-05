# PROG1700 - Problem Set 4
# Didi Ezurike 
# December 5th, 2026

# This program reads the text from a provided text file into a list,
# displays the text on-screen, makes some alterations to the text and
#  outputs the changed text to the screen, then saves the altered text
#  as a new file. 

import random

# Function to read text file into a list
def read_file(filename):
    with open(filename, "r") as original_file:
        original_lines = original_file.readlines()

    return original_lines

# Function to print original text
def print_original(original_lines):
    print("-"*30)
    print("Original Text")
    print("-"*30)

    for line in original_lines:
        print(line, end="")

# Main Program
# Read original file
original_lines = read_file("ateam_Original.txt")

# Print original text
print_original(original_lines)