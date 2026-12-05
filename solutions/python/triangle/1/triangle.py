def equilateral(sides):
    a = sides.pop()
    b = sides.pop()
    c = sides.pop()
    if a+b<c or a+c<b or b+c<a or a*b*c==0:
        return False
    if a==b and a==c and b==c:
        return True
    else:
        return False


def isosceles(sides):
    a = sides.pop()
    b = sides.pop()
    c = sides.pop()
    if a+b<c or a+c<b or b+c<a or a*b*c==0:
        return False
    if a!=b and a!=c and b!=c:
        return False
    else:
        return True


def scalene(sides):
    a = sides.pop()
    b = sides.pop()
    c = sides.pop()
    if a+b<c or a+c<b or b+c<a or a*b*c==0:
        return False
    if a!=b and a!=c and b!=c:
        return True
    else:
        return False
        
