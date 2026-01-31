# def NgayDacBiet(ngay, thang, nam):
#     if ngay * thang == int(str(nam)[-2:]):
#         return True
# for nam in range(1900, 2000):
#     for thang in range(1, 13):
#         if thang in [4, 6, 9, 11]:
#             SoNgay = 30
#         elif thang == 2:
#             if (nam % 4 == 0 and nam % 100 != 0) or nam % 400 == 0:
#                 SoNgay = 29
#             else:
#                 SoNgay = 28
#         else:
#             SoNgay = 31
#         for ngay in range(1,SoNgay+1):
#             if NgayDacBiet(ngay,thang,nam):
#                 print('ngay dac biet la',ngay,'/',thang,'/',nam)

# def nhap():
#     n=int(input('Nhap so nguyen n:'))
#     return n
# def LaSoNguyenTo(x):
#     if x<=1:
#         return False
#     for i in range(2,x,1):
#         if x%i==0:
#             return False 
#         else:
#             continue
#     return True
# def nextPrime(n):
#     x = n + 1
#     while True:
#         if LaSoNguyenTo(x):
#             return x
#         x += 1
# n=nhap()
# x=nextPrime(n)
# print("So nguyen to lon hon", n, "la", nextPrime(n))

# def LaSNT(x):
#    if x<2: return False
#    for i in range(2,x):
#       if x%i==0:
#          return False   # x khong la SNT
#    return True
# def Nhap():
#    return int(input("n="))
# def InDaySNT(n):
#    dem=0 #So luong SNT da tim thay
#    k=2
#    while dem<n:
#       if LaSNT(k):
#          print(k,end=", ")
#          dem+=1
#       k+=1
# n=Nhap()
# InDaySNT(n)
d=0
a=0
while True:
    n=int(input())
    if n==0:
        break
    elif n>0:
        d=d+1
    elif n<0:
        a=a+1
print(d,'so duong')
print(a,'so am')