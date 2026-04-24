import re

def GetDirectionIndex(Direction):
    return 0 if Direction == "L" else 1

def main():
    with open("Input.txt", "r") as File:
        Input = [line.strip() for line in File]

    Directions = Input[0]
    Map = {}
    for i in range(2, len(Input)):
        tmp = re.findall(r"[A-Z0-9]{3}", Input[i])
        Map[tmp[0]] = [tmp[1], tmp[2]]

    CurrentPoint = "AAA"
    CurrentDirectionIndex = 0
    StepsCount = 0
    while CurrentPoint != "ZZZ":
        CurrentPoint = Map[CurrentPoint][GetDirectionIndex(Directions[CurrentDirectionIndex])]
        StepsCount += 1
        CurrentDirectionIndex = (CurrentDirectionIndex + 1) % len(Directions)

    print(StepsCount)

if __name__ == "__main__":
    main()
