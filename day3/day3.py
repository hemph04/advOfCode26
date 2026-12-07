treeMap = dict()
with open("day3input.txt", mode='r') as f:
    for y, line in enumerate(f.readlines()):
        for x, char in enumerate(line):
            if char == '.': treeMap[(x,  y)] = 0
            elif char == '#': treeMap[(x, y)] = 1



squareCount = 0

# first check 2x2, then 3x3 etc. up until 141x141.
for ss in range(2, 142):

    def squareCoords(tlx, tly):
        return [(tlx, tly), (tlx + ss - 1, tly), (tlx, tly + ss - 1), (tlx + ss - 1, tly + ss - 1)]
    
    for y in range(0, 142 - ss):
        
        for x in range(0, 142 - ss):
            cc = 0
            coords = squareCoords(x, y)
            
            for coord in coords:
                
                val = treeMap.get(coord)
                
                if val == 0: break
                elif val == 1: cc += 1
                    
            if cc == 4:
                squareCount += 1
                
print(squareCount)


    

            
        

        
