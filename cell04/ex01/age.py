#!/usr/bin/env python3
age = int(input("Please tell me your age: "))
print("You are currently " + str(age) + " years old.")
years = 10
while years <= 30:
    print("In " + str(years) + " years, you'll be " + str(age + years) + " years old.")
    years = years + 10
