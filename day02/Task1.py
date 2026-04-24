import re

RedAmount = 12
GreenAmount = 13
BlueAmount = 14

Sum = 0

def CheckRollValid(roll):
    amounts = re.split(", ", roll)
    for amount in amounts:
        if "red" in amount and int(re.split(" ", amount)[0]) > RedAmount:
            return False

        elif "green" in amount and int(re.split(" ", amount)[0]) > GreenAmount:
            return False

        elif "blue" in amount and int(re.split(" ", amount)[0]) > BlueAmount:
            return False

    return True

def CheckGameValid(game):
    for roll in game:
        if not CheckRollValid(roll):
            return False

    return True


with open("Input.txt", "r") as InputFile:
    for line in InputFile:
        GameID = int(re.split(" ", re.split(": ", line)[0])[1])

        if CheckGameValid(re.split("; ", re.split(": ", line)[1])):
            Sum += GameID

        
print(Sum)
