import re

InputArray = []

seeds = []

SeedToSoil = []
SoilToFert = []
FertToWater = []
WaterToLight = []
LightToTemp = []
TempToHumid = []
HumidToLoc = []

AllMaps = []

locs = []

index = 0

def GetMapValues(Pattern, MapToFill):
    for i in range(0, len(InputArray)):
        if Pattern in InputArray[i]:
            j = i + 1
            while j < len(InputArray) and InputArray[j]:
                split = re.split(" ", InputArray[j])
                MapToFill.append(tuple((int(split[0]), int(split[1]), int(split[2]))))
                j += 1
    AllMaps.append(MapToFill)

def IsConvertable(value, convertion):
    return value in range(convertion[1], convertion[1] + convertion[2])

def ConvertToValue(value, convertion):
        return convertion[0] + (value - convertion[1])

def TryConvert(value, Map):
    for convertion in Map:
        if IsConvertable(value, convertion):
            OutVal = ConvertToValue(value, convertion)
#            print(f"converted {value} to {OutVal}")
#            print("")
            return OutVal

#    print(f"did not convert {value}")
#    print("")
    return value
    


with open("Input.txt", "r") as InputFile:
    InputArray = [line.strip() for line in InputFile]

seeds = [int(val) for val in re.split(" ", re.split("seeds: ", InputArray[0])[1])]

GetMapValues("seed-to-soil map", SeedToSoil)

GetMapValues("soil-to-fertilizer map", SoilToFert)

GetMapValues("fertilizer-to-water map", FertToWater)

GetMapValues("water-to-light map", WaterToLight)

GetMapValues("light-to-temperature map", LightToTemp)

GetMapValues("temperature-to-humidity map", TempToHumid)

GetMapValues("humidity-to-location map", HumidToLoc)

for seed in seeds:
    value = seed
    for Map in AllMaps:
        value = TryConvert(value, Map)
    locs.append(value)

#print(locs)
print(min(locs))

