import os, re

result = 0

with open("Input.txt", "r") as InputFile:
    InputArray = [line.strip() for line in InputFile]

for card in InputArray:
    nums = re.split(r"\|", re.split(":", card)[1])
    pts = 0

    WinNums = re.split(" ", nums[0])
    for i in range(len(WinNums) - 1, -1, -1):
        if not WinNums[i]:
            WinNums.pop(i)

    YourNums = re.split(" ", nums[1])
    for i in range(len(YourNums) - 1, -1, -1):
        if not YourNums[i]:
            YourNums.pop(i)
    
    for val in YourNums:
        if(val in WinNums):
            if pts == 0:
                pts = 1
            else:
                pts *= 2

    result += pts

print(result)
