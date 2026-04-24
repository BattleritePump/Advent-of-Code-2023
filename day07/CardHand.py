AllCardTypes_Joker = ["J","2","3","4","5","6","7","8","9","T","Q","K","A"]

AllCardTypes = ["2","3","4","5","6","7","8","9","T","J","Q","K","A"]

AllHandTypes = ["hc", "onep", "twop",
            "threek", "fh", "fourk", "fivek"]

def GetAllCardsArray(UsingJokers):
    if UsingJokers:
        return AllCardTypes_Joker
    else:
        return AllCardTypes

class Hand():
    ShouldUseJokers = False
    Value = 0
    Cards = []
    GroupedCards = {}
    Type = ""
    def __init__(self, Cards, Value, ShouldUseJokers = False):
        self.Cards = Cards
        self.Value = Value
        self.ShouldUseJokers = ShouldUseJokers
        self.GroupedCards = {}
        for cardType in GetAllCardsArray(ShouldUseJokers):
            self.GroupedCards[cardType] = 0

        for card in self.Cards:
            self.GroupedCards[card] += 1

        if ShouldUseJokers:
            self.UpdateHandType_Joker()
        else:
            self.UpdateHandType()


    def __str__(self):
        out = ""
        for card in self.Cards:
            out += card
        return out

    def __repr__(self):
        return str(self)

    def __gt__(self, other):
        if self.Type == other.Type:
            for i in range(0, 5):
                if GetAllCardsArray(self.ShouldUseJokers).index(self.Cards[i]) < GetAllCardsArray(other.ShouldUseJokers).index(other.Cards[i]):
                    return False
                elif GetAllCardsArray(self.ShouldUseJokers).index(self.Cards[i]) > GetAllCardsArray(other.ShouldUseJokers).index(other.Cards[i]):
                    return True
                else:
                    continue
            return False
        elif AllHandTypes.index(self.Type) < AllHandTypes.index(other.Type):
            return False
        else:
            return True

    def __ge__(self, other):
        if self.Type == other.Type:
            for i in range(0, 5):
                if GetAllCardsArray(self.ShouldUseJokers).index(self.Cards[i]) < GetAllCardsArray(other.ShouldUseJokers).index(other.Cards[i]):
                    return False
                elif GetAllCardsArray(self.ShouldUseJokers).index(self.Cards[i]) > GetAllCardsArray(other.ShouldUseJokers).index(other.Cards[i]):
                    return True
                else:
                    continue
            return True
        elif AllHandTypes.index(self.Type) < AllHandTypes.index(other.Type):
            return False
        else:
            return True
    
    def __lt__(self, other):
        if self.Type == other.Type:
            for i in range(0, 5):
                if GetAllCardsArray(self.ShouldUseJokers).index(self.Cards[i]) < GetAllCardsArray(other.ShouldUseJokers).index(other.Cards[i]):
                    return True
                elif GetAllCardsArray(self.ShouldUseJokers).index(self.Cards[i]) > GetAllCardsArray(other.ShouldUseJokers).index(other.Cards[i]):
                    return False
                else:
                    continue
            return False
        elif AllHandTypes.index(self.Type) < AllHandTypes.index(other.Type):
            return True
        else:
            return False

    def __le__(self, other):
        if self.Type == other.Type:
            for i in range(0, 5):
                if GetAllCardsArray(self.ShouldUseJokers).index(self.Cards[i]) < GetAllCardsArray(other.ShouldUseJokers).index(other.Cards[i]):
                    return True
                elif GetAllCardsArray(self.ShouldUseJokers).index(self.Cards[i]) > GetAllCardsArray(other.ShouldUseJokers).index(other.Cards[i]):
                    return False
                else:
                    continue
            return True
        elif AllHandTypes.index(self.Type) < AllHandTypes.index(other.Type):
            return True
        else:
            return False

    def __eq__(self, other):
        if self.Cards == other.Cards:
            return True
        else:
            return False

    def __nq__(self, other):
        if self.Cards == other.Cards:
            return False
        else:
            return True

    def UpdateHandType(self):
        values = self.GroupedCards.values()
        if 5 in values:
            self.Type = "fivek"
        elif 4 in values:
            self.Type = "fourk"
        elif 2 in values and 3 in values:
            self.Type = "fh"
        elif 3 in values:
            self.Type = "threek"
        elif [val for val in values].count(2) == 2:
            self.Type = "twop"
        elif 2 in values:
            self.Type = "onep"
        else:
            self.Type = "hc"

    def UpdateHandType_Joker(self):
        values = self.GroupedCards.values()
        JAmount = self.GroupedCards["J"]
        if 5 in values:
            self.Type = "fivek"
        elif 4 in values:
            if JAmount == 1:
                self.Type = "fivek"
            elif JAmount == 4:
                self.Type = "fivek"
            else:
                self.Type = "fourk"
        elif 2 in values and 3 in values:
            if JAmount == 2 or JAmount == 3:
                self.Type = "fivek"
            else:
                self.Type = "fh"
        elif 3 in values:
            if JAmount == 1:
                self.Type = "fourk"
            elif JAmount == 3:
                self.Type = "fourk"
            else:
                self.Type = "threek"
        elif [val for val in values].count(2) == 2:
            if JAmount == 1:
                self.Type = "fh"
            elif JAmount == 2:
                self.Type = "fourk"
            else:
                self.Type = "twop"
        elif 2 in values:
            if JAmount == 1:
                self.Type = "threek"
            elif JAmount == 2:
                self.Type = "threek"
            else:
                self.Type = "onep"
        else:
            if JAmount == 1:
                self.Type = "onep"
            else:
                self.Type = "hc"

if __name__ == "__main__":
    a = Hand("QQJJK", 600, True)
    print(a)
    print(a.Type)
