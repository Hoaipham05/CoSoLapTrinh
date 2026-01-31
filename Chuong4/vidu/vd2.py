# def nhap():
#     n=int(input('n='))
#     m=int(input('m='))
#     return n,m
# def kiemtra(n,m):
#     if m>=n:
#         return False   #hoac la khong can, lam thang luon cung duoc
#     if m<=n:
#         for i in range(m,n+1):
#             print('Dong',i)
#         return True
# n,m=nhap()
# kiemtra(n,m)
n=int(input('n='))
for i in range(2,n+1,2):
    print(i,end=' ')