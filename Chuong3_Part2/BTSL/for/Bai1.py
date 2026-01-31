n=int(input('n='))
if n==0:
    print(n,'!=1',sep='')
else:
    kq=1
    for i in range(1,n+1):
        kq=kq*i
    print(n,'!=',kq,sep='')