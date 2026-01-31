# def nhap():
#     n=int(input())
#     return n
# def SNT(a):
#     for i in range(2,a):
#         if a%i==0:
#             return False
#     return True
# def max(n):
#     a=2
#     for i in range(2,n+1):
#         while a<n:
#             if SNT(a):
#                 max=a
#             a=a+1
#     return max
# def inkq(max):
#     print(max)
# # n=int(input())
# # max(n)
# # print(max(n))
# n=nhap()
# m=max(n)
# inkq(m)

def nhap():
    n=int(input())
    return n
def SNT(n):
    for i in range(2,n):
        if n%i==0:
            return False
        else:
            return True
def max(n):
    a=2
    for i in range(2,n+1):
        while a<n:
            if SNT(a):
                max=a
            a=a+1
    return max
def inkq(max):
    print(max)
n=nhap()
m=max(n)
inkq(m)
