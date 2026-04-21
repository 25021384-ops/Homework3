n = int(input("nhap so nguyen duong n: "))
so_tam = n
dem = 0
while so_tam > 0:
     so_tam = so_tam // 10
     dem = dem + 1
print(f"tong chu so cua {n}: {dem}")
   
        