a=float(input("a="))
b=float(input("b="))
c=float(input("c="))
S=(a+b+c)/2
DT=float(S*(S-a)*(S-b)*(S-c))
import math
n=math.sqrt(DT)
print("Dien tich=",n,sep='')