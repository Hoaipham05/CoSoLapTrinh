toan=float(input())
ly=float(input())
hoa=float(input())
dtb=(toan*2+ly*3+hoa)/6
if dtb < 3:
    xeploai="Kem"
elif 3<=dtb<5:
    xeploai="Yeu"
elif 5<=dtb<6:
    xeploai='Trung binh'
elif 6<=dtb<7:
    xeploai='Trung binh Kha'
elif 7<=dtb<8:
    xeploai='Kha'
elif 8<=dtb<9:
    xeploai="Gioi"
elif 9<=dtb<10:
    xeploai="Xuat sac"
print(xeploai)