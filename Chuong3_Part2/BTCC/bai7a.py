while True:
    n=int(input())
    if n<0:
        break
    else:
        kq=1
        while n>0:    
            kq=kq*n
            n-=1
        print(kq)
            