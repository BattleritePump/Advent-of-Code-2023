import re

PossNumStr = ["zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine"]

NumStrToInt = {"zero": "0", "one": "1", "two": "2", "three": "3", "four": "4", "five": "5", "six": "6", "seven": "7", "eight": "8", "nine": "9"}

Sum = 0
first = []

def CheckIsNum(string):
    for value in PossNumStr:
        if string == value or string == value[::-1]:
            return True

    return False

def GetStrNumValue(string):
    if(string in NumStrToInt):
        return NumStrToInt[string]
    if(string[::-1] in NumStrToInt):
        return NumStrToInt[string[::-1]]

def CheckLine(line):
    global first

    tmp = line

    for letter in line:
        if letter.isnumeric():
            first.append(letter)
            return letter

        else:
            for NumStr in PossNumStr:
                if tmp.startswith(NumStr) or tmp.startswith(NumStr[::-1]):
                    first.append(NumStr)
                    return GetStrNumValue(NumStr)

        tmp = tmp.replace(tmp[0], "", 1)

def main():
    global Sum
    global first

    with open("Input.txt") as inputfile:
        for line in inputfile:
            first = []
            value = ""
            value += CheckLine(line)
            value += CheckLine(line[::-1])

            Sum += int(value)

    print(Sum)
    return

if __name__ == "__main__":
    main()
