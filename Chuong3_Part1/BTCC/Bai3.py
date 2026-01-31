x=float(input('x='))
y=float(input('y='))
ch=input('Phep toan:')
if ch=='+':
    kq=x+y
elif ch=='-':
    kq=x-y
elif ch=='*':
    kq=x*y
elif ch=='/':
    if y!=0:
        kq=x/y
    else:
        print('Khong hop le')
else:
    print('Khong hop le')
print(x,ch,y,"=",round(kq,1),sep="")