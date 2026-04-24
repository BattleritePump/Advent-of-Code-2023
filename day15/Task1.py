import re

def Hash(val):
    out = 0
    for char in list(val):
        out = ((out + ord(char))*17)%256
    return out

with open("TestInput.txt", "r") as file:
    ValsToHash = [val for line in file for val in re.split(",", line.strip())]

Sum = 0
for val in ValsToHash:
    Sum += Hash(val)

print(Sum)
