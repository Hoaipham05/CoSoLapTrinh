def Tinh(n):
    T=0
    for i in range(1,n+1):
        if i%2==0:
            T=T+i
    return T
n=int(input())
print(Tinh(n))