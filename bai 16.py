n = int(input("nhap so nguyen duong n: "))
so = n
dem_chan = 0 
dem_le = 0
while so > 0:
   chu_so_cuoi = so % 10
   if chu_so_cuoi % 2 == 0:
      dem_chan = dem_chan + 1
   else:
      dem_le = dem_le + 1
   so = so // 10
print(f"so so chan trong so nguyen duong n la: {dem_chan}")
print(f"so so le trong so nguyen duong n la: {dem_le}")