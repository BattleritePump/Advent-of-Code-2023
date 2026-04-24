import re

result = 0
cards = []
YourNums = []
WinNums = []

with open("Input.txt", "r") as InputFile:
    InputArray = [line.strip() for line in InputFile]

for i in range(0, len(InputArray)):
    nums = re.split(r"\|", re.split(":", InputArray[i])[1])
    pts = 0

    WinNums = re.split(" ", nums[0])
    for i in range(len(WinNums) - 1, -1, -1):
        if not WinNums[i]:
            WinNums.pop(i)

    YourNums = re.split(" ", nums[1])
    for i in range(len(YourNums) - 1, -1, -1):
        if not YourNums[i]:
            YourNums.pop(i)
    
    cards.append({"YourNums": YourNums, "WinNums": WinNums, "Value": 0, "Amount": 1})

for card in cards:
    for val in card["YourNums"]:
        if val in card["WinNums"]:
            card["Value"] += 1

for i in range(0, len(cards)):
    for j in range(0, cards[i]["Amount"]):
        for k in range(i + 1, i + cards[i]["Value"] + 1):
            cards[k]["Amount"] += 1

for card in cards:
    result += card["Amount"]

print(result)
