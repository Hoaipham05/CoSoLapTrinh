def Nhap():
    n=int(input('n='))
    if n>0:
        L=[]
        for a in range(1,n+1):
            a=int(input())
            L=L+[a]
    return L
def Search(L):
    max = L[0]
    min = L[0]
    for i in range(len(L)):
        if max < L[i]:
            max = L[i]
        if min > L[i]:
            min = L[i]
    return max,min
def Inkq(max,min):
    print(max,min)
L=Nhap()
max,min=Search(L)
Inkq(max,min)