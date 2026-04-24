import re

def DebugPrint():
    for key in Boxes:
        if Boxes[key]:
            print(f"{key}: {Boxes[key]}")

def Hash(val):
    out = 0
    for char in val:
        out = ((out + ord(char))*17)%256
    return out

with open("Input.txt", "r") as file:
    ValsToHash = [val for line in file for val in re.split(",", line.strip())]

Boxes = {str(key):{} for key in range(0, 256)}
for val in ValsToHash:
    if "=" in val:
        tmp = re.split("=", val)
        Boxes[str(Hash(tmp[0]))][tmp[0]] = tmp[1]
    if "-" in val:
        label = re.split("-", val)[0]
        Boxes[str(Hash(label))].pop(label, None)

Sum = 0
for BoxNum in Boxes:
    for i in range(len(Boxes[BoxNum].keys())):
        Sum += (int(BoxNum) + 1) * (i + 1) * int(Boxes[BoxNum][list(Boxes[BoxNum].keys())[i]])

print(Sum)
