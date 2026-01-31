# A=0
# D=0
# while True:
#     n=int(input())
#     if n==0:
#         break
#     if n<0:
#         A=A+1
#     if n>0:
#         D=D+1
# print(D,'so duong')
# print(A,'so am')
a=0
d=0
while True:
    n=int(input())
    if n==0:
        break
    if n>0:
        d=d+1
    if n<0:
        a=a-1
print(d,'so duong')
print(a,'so am')