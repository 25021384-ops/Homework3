a = int(input("nhap a: "))
la_so_chinh_phuong = False
i = 1
while i * i <= a:
   if i * i == a:
    la_so_chinh_phuong = True
    break
   i = i + 1
if la_so_chinh_phuong == True:
   print(f"{a} la so chinh phuong")
else:
   print(f"{a} khong la so chinh phuong")
    