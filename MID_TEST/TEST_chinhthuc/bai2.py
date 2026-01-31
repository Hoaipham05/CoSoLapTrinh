while True:
    n=int(input())
    if n==0:
        break
    else:
        k=0
        while n>0:
            k=n%100
            n=n//100
        print(k)