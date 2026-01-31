a=int(input('Tieu thu='))
dg1=550
dg2=750
dg3=950
dg4=1350
if 1<=a<=100:
    p=550*a
elif a<=150:
    p=100*550+750*(a-100)
elif a<=200:
    p=100*550+50*750+950*(a-150)
else:
    p=100*550+50*750+50*950+1350*(a-200)
phaitra=p+0.1*p
print(f"Phai tra={phaitra}")