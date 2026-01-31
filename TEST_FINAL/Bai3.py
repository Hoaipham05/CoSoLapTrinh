#CAU3: Xoá bỏ ký tự lặp và đếm

L=list(map(int,input().split()))
D=[]
for i in L:
    if i not in D:
        D.append(i)
print(len(D))