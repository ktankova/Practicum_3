from math import acos
from math import degrees
a=int(input())
b=int(input())
c=int(input())

a1=((b**2+c**2-a**2)/(2*b*c))
a1=acos(a1)

b1=(a**2+c**2-b**2)/(2*a*c)
b1=acos(b1)

c1=((a**2+b**2-c**2)/(2*a*b))
c1=acos(c1)

print(degrees(a1),degrees(b1),degrees(c1))