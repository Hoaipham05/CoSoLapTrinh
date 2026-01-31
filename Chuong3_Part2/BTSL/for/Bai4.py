a=float(input('a='))
b=float(input('b='))
ch=input('Toan tu:')
while True:
    if ch=='+':
        kq=a+b
    elif ch=='-':
        kq=a-b
    elif ch=='*':
        kq=a*b
    elif ch=='/':
        if b==0:
            print('Khong hop le')
        else:
            kq=a/b
    print(a,ch,b,'=',kq,sep='')
    n=input('Tiep tuc:')
    if n=='T' or n=='t':
        break