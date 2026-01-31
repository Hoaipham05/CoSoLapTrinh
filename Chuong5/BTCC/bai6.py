A=[]
for i in range(10):
    n=int(input())
    A=A+[n]
B=[0] * 10
for i in range(0,9,2):
    B[i]=A[i+1]
    B[i+1]=A[i]
for i in B:
    print(i,end=' ')
# A=[]
# for i in range(1,11):
#     n=int(input())
#     A=A+[n]
# B = [0] * 10
# for i in range(0, 9, 2):
#     B[i] = A[i+1]
#     B[i+1] = A[i]
# for i in B:
#     print(i,end=' ')