import re

Sum = 0

with open("Input.txt", "r") as InputFile:
    for line in InputFile:
        RedAmount = 0
        GreenAmount = 0
        BlueAmount = 0
        game = re.split("; ", re.split(": ", line)[1])
        for roll in game:
            for amount in re.split(", ", roll):
                if "red" in amount and int(re.split(" ", amount)[0]) > RedAmount:
                    RedAmount = int(re.split(" ", amount)[0])
                if "green" in amount and int(re.split(" ", amount)[0]) > GreenAmount:
                    GreenAmount = int(re.split(" ", amount)[0])
                if "blue" in amount and int(re.split(" ", amount)[0]) > BlueAmount:
                    BlueAmount = int(re.split(" ", amount)[0])

        Sum += RedAmount * GreenAmount * BlueAmount


        
print(Sum)
