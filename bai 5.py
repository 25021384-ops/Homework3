n = int(input("nhap vao so nguyen n: "))
S = 0
so_hien_tai = 1
while so_hien_tai <= n:
    S = S + so_hien_tai
    so_hien_tai = so_hien_tai + 1
print(f"tong: {S}")