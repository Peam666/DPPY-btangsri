#!/usr/bin/env python3
import sys

if len(sys.argv) > 1:
    print("none")
else:
    table = 0
    while table <= 10:
        print("Table de " + str(table) + ":", end="")
        i = 0
        while i <= 10:
            print(" " + str(table * i), end="")
            i = i + 1
        print()
        table = table + 1
