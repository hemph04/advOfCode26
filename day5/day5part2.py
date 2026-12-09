# I can't be bothered to do the same approach as last time, just do if statements now.
from day5 import buttons
import sys
sys.setrecursionlimit(10000)

# Start from 0, apply every button, if no change is made, cut off that branch,
# and add it to the seen set.
# Also check if the number has more than 4 digits, in that case cut off that branch
# in that case do not add it, just add the previous number.

def it(s, n, b):
    nn = b(n)
    
    # If nn in s, then we have already seen nn and we have already
    # explored every branching path from nn.
    if int(nn) in s:
        return s
    # Also if nn == n, then we have already seen / will see every
    # branching path from n.
    elif nn == n:
        return s

    # Should not be more than 4 digits.
    elif len(nn) > 4:
        return s
    
    else:
        s.add(int(nn))
        for bu in buttons:
            s = it(s, nn, bu)
        return s

while True:

    n = "0"
    seen = set([0])
    
    for button in buttons:
        seen = set.union(it(seen, n, button))

    break

print(sum(seen))
