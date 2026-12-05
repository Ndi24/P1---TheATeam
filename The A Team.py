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
    with open(filename, "r") as file:
        lines = file.readlines()

    return lines

