def nhap():
    n=int(input('n='))
    return n
def inkq(n):
    if n>=2:
        for i in range(2,n+1,2):
            print(i,end=' ')
        print()
while True:
    n=nhap()
    inkq(n)
    n=str(input('Tiep tuc khong?'))
    if n=='k' or n=='K':
        break