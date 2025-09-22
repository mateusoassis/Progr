from datetime import date

print("Today's date is: " + str(date.today()))

import sys

print(sys.argv)
print(sys.argv[0])
print(sys.argv[1])

print ("Welcome to your greeter program!")
name = input("Enter your name: ")
print("Greetings " + name + ".")

print("This is a calculator program.")
first_number = input("First number: ")
second_number = input("Second number: ")
print(int(first_number) + int(second_number))

parsecs_input = input("Select how many parsecs you want to convert to lightyears: ")
parsecs = int(parsecs_input)
lightyears = parsecs * 3.26
print(str(parsecs) + " parsecs is " + str(lightyears) + " lightyears.")