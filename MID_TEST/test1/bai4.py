# n=int(input())
# a=0
# for i in range(1,n+1):
#     if i%6==0:
#         a=a+1
# print(a)
def nhap():
    n=int(input())
    return n
def Ktra(n):
    dem=0
    for i in range(1,n+1):
        if i%6==0:
           dem+=1
    return dem
def inkq(dem):
    print(dem)
n=nhap()
dem=Ktra(n)
inkq(dem)