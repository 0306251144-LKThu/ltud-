tong = 0
dem = 0
while True:
    diem = float(input())
    if diem == -1:
        break
    if diem >= 0 and diem <= 10:
        tong = tong + diem
        dem = dem + 1
print(dem)
if dem > 0:
    trung_binh = tong / dem
    print(f"{trung_binh:.2f}")
else:
    print("Khong co")
