def Nhap():
    n=int(input('n='))
    L=[]
    for a in range(1,n+1):
        a=int(input())
        L=L+[a]
    return L
def Search(L):
    SND=0
    sum=0
    SC=0
    for i in range(len(L)):
        if L[i]>0:
            SND+=1
        if L[i]%2==0:
            SC+=1
            sum=sum+L[i]
    if SC!=0:
        TBC=sum/SC
    else:
        print('TBC=0')
    return SND,TBC
def Inkq(SND,TBC):
    print('SND=',SND,sep='')
    print('TBC=',TBC,sep='')
L=Nhap()
SND,TBC=Search(L)
Inkq(SND,TBC)



def Input():
    n = int(input('n='))
    if n > 0:
        L = []
        for i in range(1, n+1):
            a = int(input())
            L = L + [a]
        return L
L=Input()
k=0
T=0
m=0
for i in range(len(L)):
    if L[i]>0:
        k+=1
    if L[i]%2==0:
        m+=1
        T=T+L[i]

print('SND=',k,sep='')
if m==0 and T==0:
    print('TBC=0')
else:
    print('TBC=',T/m,sep='')