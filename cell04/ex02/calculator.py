#!/usr/bin/env python3
first = int(input("Give me the first number: "))
second = int(input("Give me the second number: "))
print("Thank you!")
print(first, "+", second, "=", first + second)
print(first, "-", second, "=", first - second)
if second == 0:
    print(first, "/", second, "= Error: division by zero")
elif first % second == 0:
    print(first, "/", second, "=", first // second)
else:
    print(first, "/", second, "=", first / second)
print(first, "*", second, "=", first * second)
