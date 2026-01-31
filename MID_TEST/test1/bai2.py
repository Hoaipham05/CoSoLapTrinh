# def Tinh(n):
#     T=0
#     for i in range(1,n+1):
#         if i%2!=0:
#             T=T+i
#     return T
# n=int(input())
# print(Tinh(n))

def nhap():
    n=int(input())
    return n
def tinh(n):
    s=0
    for i in range(1,n+1,2):
        s=s+i
    return s
def inkq(s):
    print(s)
n=nhap()
s=tinh(n)
inkq(s)