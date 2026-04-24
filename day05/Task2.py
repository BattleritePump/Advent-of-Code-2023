import re, Sets
from Sets import *

def Convert(SeedSetAr, pattern):
    conved = []
    localArray = SeedSetAr

    while len(localArray) > 0:
        if localArray[0].IsEmpty():
            continue

        found = False

        for conv in AllMapSets[pattern]:
            ar = localArray[0]**conv[0]
            if not ar[1].IsEmpty():
                if not ar[0].IsEmpty():
                    localArray.append(ar[0])
                if not ar[2].IsEmpty():
                    localArray.append(ar[2])

                ar[1].start += conv[1].start - conv[0].start
                ar[1].end += conv[1].start - conv[0].start
                conved.append(ar[1])
                found = True
                break
        if not found:
            conved.append(localArray[0])
        localArray.pop(0)
        
    return conved



patterns = ["seed-to-soil map",
            "soil-to-fertilizer map",
            "fertilizer-to-water map",
            "water-to-light map",
            "light-to-temperature map",
            "temperature-to-humidity map",
            "humidity-to-location map"]
InputArray = []

SeedSets = []

AllMaps = {}

AllMapSets = {}

def GetMapValues():
    AllConvertions = []
    for pattern in patterns:
        for i in range(0, len(InputArray)):
            if pattern in InputArray[i]:
                AllConvertions = []
                j = i + 1
                while j < len(InputArray) and InputArray[j]:
                    split = re.split(" ", InputArray[j])
                    AllConvertions.append(tuple((Set(int(split[1]), int(split[1]) + int(split[2]) - 1), Set(int(split[0]), int(split[0]) + int(split[2]) - 1))))
                    j += 1

                AllMapSets[pattern] = AllConvertions



with open("Input.txt", "r") as InputFile:
    InputArray = [line.strip() for line in InputFile]

GetMapValues()

seeds = [int(val) for val in re.split(" ", re.split("seeds: ", InputArray[0])[1])]

for i in range(0, len(seeds), 2):
    SeedSets.append(Set(seeds[i], seeds[i] + seeds[i + 1] - 1))

result = SeedSets
for pattern in patterns:
    result = Convert(result, pattern)

minLoc = ""
for val in result:
    if not isinstance(minLoc, int):
        minLoc = val.start
    else:
        if val.start < minLoc:
            minLoc = val.start

print(minLoc)
