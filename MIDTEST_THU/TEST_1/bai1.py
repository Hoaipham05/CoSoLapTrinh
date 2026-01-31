a=int(input())
b=int(input())
if a<=b:
    s=0
    for i in range(a+1,b+1):
        s=s+i
    print(s)