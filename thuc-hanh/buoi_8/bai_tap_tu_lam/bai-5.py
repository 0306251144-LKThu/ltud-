
def thong_ke_chu_so(n):
    dem = 0
    tong = 0

    if n == 0:
        return 1, 0

    while n > 0:
        chu_so = n % 10

        if chu_so % 2 == 0:
            dem += 1

        tong += chu_so
        n = n // 10

    return dem, tong


n = int(input("Nhap n: "))

dem, tong = thong_ke_chu_so(n)

print(dem)
print(tong)
