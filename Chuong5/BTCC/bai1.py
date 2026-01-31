def Input():
    n=int(input('n='))
    if n>0:
        L=[]
        for i in range (1,n+1):
            a=int(input())
            L=L+[a]
    x=int(input('x='))
    return L,x
def FirstAndLast(L):
    spam=[L[0],L[-1]]
    print(spam)
def Search(L,x):
    if x not in L:
        return False
    else:
        return True
L,x = Input()
FirstAndLast(L)
kq=Search(L,x)
print(kq)