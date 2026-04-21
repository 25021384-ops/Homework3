n = int(input("nhap so nguyen duong n: "))
S = 0
k = 0
while S + (k + 1) < n:
    k = k + 1
    S = S + k
print(f"so k lon nhat la: {k}")
print(f"vay tong S({k}) = {S}")