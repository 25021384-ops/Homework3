h = int(input("nhap chieu cao h: "))
i = 1
while i <= h:
    if i == 1:
        khoang_cach_ngoai = " " * (h - 1)
        print(khoang_cach_ngoai + "*" )
    elif i == h:
        so_sao = "*" * (2 * h - 1)
        print(so_sao)
    else:
        khoang_cach_ngoai = " " * (h - i)
        khoang_cach_trong = " " * (2 * i - 3)
        print(khoang_cach_ngoai + "*" + khoang_cach_trong + "*")
    i = i + 1
   
  