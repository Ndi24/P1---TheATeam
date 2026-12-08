# PROG1700 - Problem Set 4
# Didi Ezurike 
# December 5th, 2026

# This program reads the text from a provided text file into a list,
# displays the text on-screen, makes some alterations to the text and
#  outputs the changed text to the screen, then saves the altered text
#  as a new file. 

import random

# Function to read text file and puts it into a list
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

# Function to alter text
def alter_text(lines):
    altered_lines = []
    # Removing a random line
    removed_line = random.randrange(len(lines))

    # Making sure altered list doesnt have removed line
    for index in range(len(lines)):
        if index == removed_line:
            altered_lines.append("")
        else:
            line = lines[index].rstrip("\n")

            # Finding out length of line to decide if to make uppercase
            # or lowercase
            if len(line) > 20:
                altered_line = line.lower()
            else:
                altered_line = line.upper()

            # Numbering each line and adding to list
            numbered_line = f"{index + 1}: {altered_line}"
            altered_lines.append(numbered_line)

    return altered_lines

# Function to print altered text
def print_altered(altered_lines):
    print("\n" + "-"*30)
    print("Altered Text")
    print("-"*30)

    for line in altered_lines:
            print(line)

# Function to save altered lined to a new text file
def save_file(filename, altered_lines):
    with open(filename, "w") as file:
        for line in altered_lines:
            file.write(line + "\n")

# Main Program
# Read original file
def main():
    original_lines = read_file("ateam_Original.txt")

    # Print original text
    print_original(original_lines)

    # Alter text and store in a new list
    altered_lines = alter_text(original_lines)

    # Print altered text
    print_altered(altered_lines)

    # Save altered text to a new file
    save_file("ateam_Altered.txt", altered_lines)

main()