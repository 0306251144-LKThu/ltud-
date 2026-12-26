n = int(input("Nhap n: "))

ds = list(map(lambda c: c * 9 / 5 + 32, range(0, n * 5, 5)))

for stt, f in enumerate(ds, 1):
    print(stt, f"{f:.1f}")