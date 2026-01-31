#CAU4: Python
#      ypth     =>> TRUE

st1=input().lower()
st2=input().lower()
L1=[]
L2=[]
D=[]
for i in st1:
    L1.append(i)
for j in st2:
    if j not in L1:
        D.append(j)
if len(D) == len(L2):
    print('True')
else:
    print('False')