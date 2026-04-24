import re, CardHand
from CardHand import *

with open("Input.txt", "r") as InputFile:
    AllHands = [Hand(re.split(" ", line.strip())[0], int(re.split(" ", line.strip())[1]), False) for line in InputFile]

result = 0

AllHands.sort()
for i in range(0, len(AllHands)):
    result += AllHands[i].Value * (i + 1)

print(result)
    
