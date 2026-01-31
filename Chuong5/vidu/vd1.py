def nhap():
    n=int(input('n='))
    L=[]
    for i in range(1,n+1):
        a=int(input())
        L=L+[a]
    return L
def KTra(L):
    SND=0
    sum=0
    SC=0
    for i in range(len(L)):
        if L[i]>0:
            SND+=1
        if L[i]%2:
            TBC=0
        if L[i]%2==0:
            SC+=1
            sum=sum+L[i]
            TBC=sum/SC
    return SND,TBC
def inkq(SND,TBC):
    print('SND=',SND,sep='')
    print('TBC=',TBC,sep='')
L=nhap()
SND,TBC=KTra(L)
inkq(SND,TBC)
    