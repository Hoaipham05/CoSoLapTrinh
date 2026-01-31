def nhap():
    n=int(input('n='))
    return n
def kiemtra(n):
    if n<2:
        return False
    if n>=2:
        for i in range(2,n):
            if n%i==0:
                return False #x khong la SNT
        return True
def inkq(n,m):
    if m:
        print(n,'Khong la SNT')
    else:
        print(n,'la SNT')
n=nhap()
m=kiemtra(n)
inkq(n,m)