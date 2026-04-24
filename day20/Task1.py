class Module():
    def __init__(self, Destinations):
        self.Destinations = Destinations

    def ReceiveSignal(self, Type, Sender):
        pass

    def Broadcast(self, Type):
        for dest in self.Destinations:
            dest.ReceiveSignal(Type)

class FlipFlop(Module):
    def __init__(self, Destinations):
        super().__init__(Destinations)

        IsOn = False

    def ReceiveSignal(Type, Sender):
        super().ReceiveSignal(Type, Sender)

        if not Type:
            self.IsOn = not self.IsOn
            self.Broadcast(IsOn)

class Conjunction(Module):
    def __init__(self, Destinations):
        super().__init__(Destinations)

def main():
    with open("TestInput.txt", "r") as InFile:
        Entries = [line.strip() for line in InFile]

    for entry in Entries:
        name, destinations = entry.split(" -> ")

if __name__ == "__main__":
    main()
