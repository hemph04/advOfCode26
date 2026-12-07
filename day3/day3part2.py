treeMap = dict()
inputName = "day3input.txt"
#inputName = "exInput.txt"
with open(inputName, mode='r') as f:
    for y, line in enumerate(f.readlines()):
        for x, char in enumerate(line):
            if char == '.': treeMap[(x,  y)] = 0
            elif char == '#': treeMap[(x, y)] = 1



squareCount = 0

# first check 2x2, then 3x3 etc. up until 141x141.
for ss in range(2, 142):

    def squareCoords(tlx, tly):
        possibleCoords = []
        for offset in range(0, ss - 1):
            possibleCoords.append([
                (tlx + offset, tly), (tlx + ss - 1, tly + offset),
                (tlx, tly - offset + ss - 1), (tlx + ss - 1 - offset, tly + ss - 1)                   
                                   ])
        return possibleCoords
    
    for y in range(0, 142 - ss):
        
        for x in range(0, 142 - ss):
            
            possibleCoords = squareCoords(x, y)
            
            for coords in possibleCoords:

                cc = 0
                for coord in coords:
                
                    val = treeMap.get(coord)
                
                    if val == 0: break
                    elif val == 1: cc += 1
                    
                if cc == 4:
                    squareCount += 1
                
print(squareCount)


    

            
        

        
