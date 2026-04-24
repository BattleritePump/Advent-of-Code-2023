import os

Sum = 0
i = 0
first = ""
second = ""
value = ""

with open("Input.txt") as file:
    Input = [line.strip() for line in file]

for line in Input:
    value = ""
    for char in line:
        if char.isnumeric():
            value += char
            break
    tmp = line[::-1]
    for char in tmp:
        if char.isnumeric():
            value += char
            break
    Sum += int(value)
print(Sum)
