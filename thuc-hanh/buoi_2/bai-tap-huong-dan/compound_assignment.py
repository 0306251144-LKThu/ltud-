so_sach = 24
so_sach += 6
print(so_sach)
so_sach -= 3
print(so_sach)
so_sach *= 2
print(so_sach)
sach_le = so_sach
sach_le %= 5
so_sach //= 5
print(so_sach, sach_le)
diem = 100
diem += 20
print(diem)
diem -= 15
print(diem)
diem *= 2
print(diem)
diem /= 3
print(diem)
diem //= 2
print(diem)
diem %= 5
print(diem)
day = float(input("Đáy: "))
chieu_cao = float(input("Chiều cao: "))

dien_tich = day * chieu_cao / 2

print("Diện tích:", dien_tich)

tong_phut = int(input("Tổng số phút: "))

gio = tong_phut // 60
phut_le = tong_phut % 60

print("Giờ:", gio)
print("Phút:", phut_le)

