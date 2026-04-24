import pprint
import decimal

class EquationsNotCompatible(Exception):
    pass

class NotEnoughEquations(Exception):
    pass

class SystemNotSolvable(Exception):
    pass

class Equation():
    AllowedMultiplyClasses = set([int, float, decimal.Decimal])

    def __init__(self, Coefficients):
        self.Coefficients = Coefficients

    def IsCompatible(self, other):
        return len(self.Coefficients) == len(other.Coefficients)

    def __add__(self, other):
        if self.IsCompatible(other):
            return Equation([self.Coefficients[i] + other.Coefficients[i] for i in range(len(self.Coefficients))])

    def __sub__(self, other):
        if self.IsCompatible(other):
            return Equation([self.Coefficients[i] - other.Coefficients[i] for i in range(len(self.Coefficients))])

    def __mul__(self, other):
        if type(other) in self.AllowedMultiplyClasses:
            return Equation([self.Coefficients[i]*other for i in range(len(self.Coefficients))])

    def __rmul__(self, other):
        return self*other

    def __truediv__(self, other):
        if type(other) in self.AllowedMultiplyClasses:
            return Equation([self.Coefficients[i] / other for i in range(len(self.Coefficients))])

    def __str__(self):
        string = ""
        for i in range(len(self.Coefficients)-1):
            string += f"{self.Coefficients[i]} " 

        string += f"| {self.Coefficients[-1]}"

        return string

    def __repr__(self):
        return str(self)

    def __eq__(self, other):
        return self.Coefficients == other.Coefficients

    def __ne__(self, other):
        return not(self==other)

def SanitizeSystem(System):
    if not all(len(eq) == len(System[0]) for eq in System):
        raise EquationsNotCompatible

    EquationCount = len(System)
    VariableCount = len(System[0]) - 1
    if EquationCount < VariableCount:
        raise NotEnoughEquations

    EquationsPerVariable = [(i, []) for i in range(VariableCount)]
    for i in range(VariableCount):
        for eq in System:
            if eq[i] != 0:
                EquationsPerVariable[i][1].append(eq)

    Equations = []
    for i in range(VariableCount):
        EquationsPerVariable.sort(key=lambda x: len(x[1]))
        pair = EquationsPerVariable[0]

        if len(pair[1]) == 0:
            raise SystemNotSolvable
        ChosenEquation = pair[1][0]
        Equations.insert(pair[0], Equation(ChosenEquation))
        EquationsPerVariable.pop(0)
        for i in range(len(EquationsPerVariable)):
            if ChosenEquation in EquationsPerVariable[i][1]:
                EquationsPerVariable[i][1].remove(ChosenEquation)
        
    return Equations

def Rearrange(System):
    """
    Rearranges equations in the system so that the 
    coefficients of the variables on the diagonal
    of the matrix are always non-zero.
    """

    OutSystem = []
    VariableCount = len(System[0].Coefficients) - 1

    EquationsPerVariable = [(i, []) for i in range(VariableCount)]
    for i in range(VariableCount):
        for eq in System:
            if eq.Coefficients[i] != 0:
                EquationsPerVariable[i][1].append(eq)

    for i in range(VariableCount):
        EquationsPerVariable.sort(key=lambda x: len(x[1]))
        pair = EquationsPerVariable[0]

        if len(pair[1]) == 0:
            raise SystemNotSolvable
        ChosenEquation = pair[1][0]
        OutSystem.insert(pair[0], ChosenEquation)
        EquationsPerVariable.pop(0)
        for i in range(len(EquationsPerVariable)):
            if ChosenEquation in EquationsPerVariable[i][1]:
                EquationsPerVariable[i][1].remove(ChosenEquation)
        
    return OutSystem

def PrintSystem(System):
    for eq in System:
        print(eq)

def GaussianElimination(System):
    decimal.getcontext().prec = 100
    System = [[decimal.Decimal(x) for x in eq] for eq in System]

    Equations = [Equation(x) for x in System]

    for i in range(len(System)):
        Equations = Rearrange(Equations)
        PrintSystem(Equations)

        Divisor = Equations[i].Coefficients[i]
        #if Divisor == 0:
        #    print(Equations[i])
        #    raise SystemNotSolvable
        Equations[i] /= Divisor
        for j in range(i+1, len(Equations)):
            Equations[j] -= Equations[i]*Equations[j].Coefficients[i]

    Answers = [0]*len(Equations)
    for i in range(len(Equations)):
        for j in range(i):
            Equations[-i-1].Coefficients[-1] -= Equations[-i-1].Coefficients[-j-2]*Answers[-j-1]
            Equations[-i-1].Coefficients[-j-2] = 0
        Answers[-i-1] = Equations[-i-1].Coefficients[-1]

    return Answers

if __name__ == "__main__":
    System = [[1,2,3,4],
              [1,2,8,15],
              [1,3,4,28]]

    print(GaussianElimination(System))
