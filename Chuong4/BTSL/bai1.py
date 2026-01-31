def nhap():
    n=int(input('n='))
    return n
def kiemtra(n):
    if n<2:
        return False
    elif 2<=n<=100:
        for i in range(2,n):
            if n%i==0:
                return False
        return True
def inkq(n,m):
    if m:
        print(n,'la SNT')
    else:
        print(n,'khong la SNT')
n=nhap()
m=kiemtra(n)
inkq(n,m)