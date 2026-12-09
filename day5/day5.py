buttons = list()
with open("day5input.txt", mode='r') as f:
    buttons = f.readline().rstrip('\n').split(' ')

# Observe that we have to add 3 or 6 first or do 0->9 first.

def myOct(numStr):
    # Start by checking 8**5, should be enough...
    octNum = ""
    num = int(numStr)
    for n in [7, 6, 5, 4, 3, 2, 1, 0]:
        if num - 8**n >= 0:
            factor = 1
            while num - (factor + 1) * (8**n) >=  0:
                factor += 1
            
            octNum = octNum + str(factor)
            num -= 8**n * factor
        elif len(octNum) > 0:
            octNum = octNum + "0"
    if len(octNum) == 0: return  '0'
    else: return octNum

newButtons = []
for i, button in enumerate(buttons):
    if "oct" in button:
        newButtons.append(myOct)

    elif "->" in button:
        left, right = button.lstrip('[').rstrip(']').split('->')
        def create_foo(left, right):
            def first(x):
                return x.replace(left, right)
            return first
        newButtons.append(create_foo(left, right))
    
    elif '*' in button:
        factor = button[-2]
        def create_foo(factor):
            def second(x):
                return str(int(x)*int(factor))
            return second
        newButtons.append(create_foo(factor))

    elif '/' in button:
        num = button[-2]
        def create_foo(num):
            def third(x):
                return str(int(x)//int(num))
            return third
        newButtons.append(create_foo(num))

    elif 'bksp' in button:
        def create_foo():
            def fourth(x):
                if len(x) == 1: return '0'
                else: return x[:-1]
                
            return fourth
        newButtons.append(create_foo())

    else:
        def create_foo(num):
            def fifth(x):
                if x == '0': return num
                else: return x + num
            return fifth
        newButtons.append(create_foo(button[1]))

        
buttons = newButtons

if __name__ == "__main__":
    

    # Do 0->9 first.
    numStr1 = "9"
    # Then [3]
    numStr2 = "3"
    # Then [6]
    numStr3 = "6"

    unique = set()
    unique.add(int(numStr1))
    unique.add(int(numStr2))
    unique.add(int(numStr3))
    # Naively check all permutations.
    for button1 in buttons:
        b1NumStr1 = button1(numStr1)
        b1NumStr2 = button1(numStr2)
        b1NumStr3 = button1(numStr3)

        unique.add(int(b1NumStr1))
        unique.add(int(b1NumStr2))
        unique.add(int(b1NumStr3))
    
        for button2 in buttons:
            b2NumStr1 = button2(b1NumStr1)
            b2NumStr2 = button2(b1NumStr2)
            b2NumStr3 = button2(b1NumStr3)
        
            unique.add(int(b2NumStr1))
            unique.add(int(b2NumStr2))
            unique.add(int(b2NumStr3))

        
    print(sum(unique))
