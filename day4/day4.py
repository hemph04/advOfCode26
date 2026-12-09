inputName = "exInput.txt"
lines = []
totOp = 0
with open(inputName, mode="r") as f:
    for line in f.readlines():
        lines.append(line[:-1])

for line in lines:

    # get longest sequence.
    longestSeq = ""
    lenOfLongestSeq = 0
    seq = ""
    lenOfSeq = 0
    for char in line:
        if char == '?':
            if lenOfSeq >= lenOfLongestSeq:
                longestSeq = seq
                lenOfLongestSeq = lenOfSeq
            seq = ""
            lenOfSeq = 0
        else:
            seq = seq + char
            lenOfSeq += 1
    if lenOfSeq >= lenOfLongestSeq:
        longestSeq = seq
        lenOfLongestSeq = lenOfSeq

    
    
