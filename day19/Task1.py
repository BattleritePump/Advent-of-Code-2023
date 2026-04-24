class TestDefinition():
    def __init__(self, RatingToTest, TestType, Value, Destination):
        self.RatingToTest = RatingToTest
        self.TestType = TestType
        self.Value = Value
        self.Destination = Destination

    def __str__(self):
        return f"{self.RatingToTest}{self.TestType}{self.Value}:{self.Destination}"

    def __repr__(self):
        return str(self)

    def PerformTest(self, part):
        if self.RatingToTest == "":
            return True

        return part[self.RatingToTest] < self.Value if self.TestType == "<" else part[self.RatingToTest] > self.Value

def PerformWorkflow(part, workflow):
    for test in workflow:
        if test.PerformTest(part):
            return test.Destination

def main():
    with open("Input.txt", "r") as file:
        Input = [line.strip() for line in file]

    Workflows = {}
    Parts = []
    FinishedParsingWorkflows = False
    for line in Input:
        if line == "":
            FinishedParsingWorkflows = True
            continue

        if not FinishedParsingWorkflows:
            tmp = line.split("{")
            Name = tmp[0]
            tests = tmp[1].replace("}", "").split(",")
            ElseDirection = tests.pop(-1)
            TestsDefinitions = []
            for test in tests:
                RatingToTest = test[0]
                TestType = test[1]
                Value, Direction = test[2:].split(":")
                TestsDefinitions.append(TestDefinition(RatingToTest, TestType, int(Value), Direction))
            TestsDefinitions.append(TestDefinition("", "", "", ElseDirection))
            Workflows[Name] = TestsDefinitions
        else:
            ratings = line.replace("{", "").replace("}", "").split(",")
            Parts.append({rating.split("=")[0]:int(rating.split("=")[1]) for rating in ratings})

    print(Workflows)
    print()
    print(Parts)

    Result = 0

    for part in Parts:
        CurrentWorkflow = "in"
        while True:
            Destination = PerformWorkflow(part, Workflows[CurrentWorkflow])
            if Destination == "A":
                Result += sum(value for _, value in part.items())
                break
            elif Destination == "R":
                break

            else:
                CurrentWorkflow = Destination
                continue

    print(Result)

if __name__ == "__main__":
    main()
