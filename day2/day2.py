def getDist(pos, tar):
    posDict = {c:i for i, c in enumerate("roygbv")}
    posVal = posDict[pos]
    tarVal = posDict[tar]
    if posVal < tarVal: return tarVal - posVal
    elif posVal == tarVal: return 6
    elif posVal > tarVal: return 6 - posVal + tarVal

with open("day2input.txt", mode="r") as f:
    line = f.readline()
    #letters = line.split("")
    comb = []
    for c in "roygbv":
        for t in "roygbv":
            comb.append((c, t))
    distDict = {(pos, tar):getDist(pos, tar) for pos, tar in comb}

    part1 = False
    part2 = True
    if part1:
        totDist = 0
        prev = "r"
        for c in line:
            if c == '\n': break
            totDist += distDict[(prev, c)]
            prev = c
        print(totDist)

    if part2:
        totDist = 0
        freqDict = {c:0 for c in "roygbv"}
        for c in line:
            if c == '\n': break
            freqDict[c] += 1

        # start with r
        totDist += (freqDict["r"]) * 6 # dist from r to r is 6.
        prev = "r"
        for i, c in enumerate("vbgyo"):
            if freqDict[c] > 0:
                totDist += distDict[(prev, c)]
                totDist += (freqDict[c] - 1) * 6
                prev = c
        print(totDist)
