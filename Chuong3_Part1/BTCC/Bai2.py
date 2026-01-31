M1=int(input('M1='))
M2=int(input('M2='))
M3=int(input('M3='))
S=int(input('S='))
if 1<=S<=100:
    phaitra=M1*S
elif S<=150:
    phaitra=M1*100+(S-100)*M2
else:
    phaitra=M1*100+M2*50+(S-150)*M3
print('Phai tra=',phaitra,sep='')
    