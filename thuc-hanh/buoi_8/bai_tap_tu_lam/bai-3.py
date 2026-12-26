m = int(input("Nhap m: "))
n = int(input("Nhap n: "))

ds = []

for i in range(n):
    x = int(input("Nhap so: "))
    ds.append(x)

gan_nhat = ds[0]

for x in ds:
    if abs(x - m) < abs(gan_nhat - m):
        gan_nhat = x

print(gan_nhat)
print(abs(gan_nhat - m))