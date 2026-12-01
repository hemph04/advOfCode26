freqDict = dict()
with open("day1input.txt", mode="r") as f:
    for line in f.readlines():
        value = int(line)
        if value in freqDict:
            freqDict[value][0] += 1
        else:
            freqDict[value] = [1, value]

part1 = False

topList = sorted(freqDict.values(), key=lambda x: x[0], reverse=part1)[:3]


print(topList)

print(topList[0][1] * topList[1][1] * topList[2][1])