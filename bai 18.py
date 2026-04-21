n = int(input("Nhap so nguyen duong n: "))
so_tam = n
k = 0
la_ket_qua = False
while 3**k <= so_tam:
    if so_tam == 3**k:
        la_ket_qua = True
        break
    k = k + 1
if la_ket_qua == True:
   print(f"{n} la so duoc tao tu 3**{k}")
else:
   print(f"{n} khong la so duoc tao tu 3**k")
    
