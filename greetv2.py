# user needs to enter name
# the name shouldn't be empty
# the spaces need to be striped if any
# if it is a single letter need to print it as 1 character if not it need to print it as x characters

import sys  # you need to import this sys module for the sys.exit() to work
name = input("enter your name:").strip().lower()
# name = name.strip()
if not name:
    print("Name can't be empty")
#    exit() --- it works better in scripts but in core python we use sys.exit
    sys.exit(1)  # here we use 1 in the exit because 0 is success and others are error.
#else: --- we no need this else part because if the name is not empty we directly can geert and find the length.
# this is caled guard clause.where removing the unnecessary else parts.

print(f"welcome to python learning! {name}")  

if len(name) == 1:
    print(f"your name has {len(name)} character")
else:
    print(f"your name has {len(name)} characters")
