import re

def GetDiff(seq):
    out = []
    for i in range(0, len(seq) - 1):
        out.append(seq[i+1] - seq[i])

    return out

def Extrapolate(seqs, IsTest = False):
    if IsTest:
        for i in range(len(seqs)-1, 0, -1):
            seqs[i-1].insert(0, seqs[i-1][-1] - seqs[i][-1])
        return seqs[0]
    else:
        tmp = [seq[0] for seq in seqs]
        return sum(tmp[::2]) - sum(tmp[1::2])

def main():
    with open("TestInput.txt") as file:
        Seqs = [[int(val) for val in re.split(" ", line.strip())] for line in file]

    ExtVals = []

    for seq in Seqs:
        TmpSeqs = [seq]
        while not all(val == 0 for val in TmpSeqs[-1]):
            TmpSeqs.append(GetDiff(TmpSeqs[-1]))
        ExtVals.append(Extrapolate(TmpSeqs))

    print(sum(ExtVals))

'''
    for seq in Seqs:
        TmpSeqs = [seq]
        while not all(val == 0 for val in TmpSeqs[-1]):
            TmpSeqs.append(GetDiff(TmpSeqs[-1]))
        ExtVals.append(Extrapolate(TmpSeqs)[-1])

    print(sum(ExtVals))
'''

if __name__ == "__main__":
    main()
