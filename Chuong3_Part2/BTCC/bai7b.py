while True:
    n=int(input())
    if n<0:
        break
    if n==0:
        print(1)
    if n>0:
        kq=1
        for i in range(1,n+1):
            kq=kq*i
        print(kq)