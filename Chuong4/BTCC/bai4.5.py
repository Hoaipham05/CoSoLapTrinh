def LaSoNguyenTo(x):
    if x<2:
        return False
    else:
        for i in range(2,x):
            if x%i==0:
                return False
        return True
def SoHopLe(x):
    if x<=1:
        return True
    else:
        return False
def NhapvaDem():
    SNT=0
    print('Nhap day so:')
    while True:
        x=int(input())
        if SoHopLe(x):
            break
        elif LaSoNguyenTo(x):
            SNT=SNT+1
    return SNT
def InKQ(kq):
    print('Co',kq,'so nguyen to')   
x=NhapvaDem()
InKQ(x)
    