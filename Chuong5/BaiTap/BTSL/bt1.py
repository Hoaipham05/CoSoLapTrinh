def nhap():
    L=[]
    n=int(input())
    x=int(input())
    L=L+[n]
    for i in range(1,n+1):
        print(i)
    return n,L,x
def Thaythe(L):
    for a in range(len(L)):
        if L[a]%6==0:
            L[a]=x
        print(L[a],end=', ')
    print()
    return L