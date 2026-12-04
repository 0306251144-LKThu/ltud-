#bai-1
so_thung = int(input("Số thùng: "))
so_le = int(input("Số lẻ: "))

print(so_thung + so_le)
#bai-2
diem = 10
diem += 3
diem /= 2
diem //= 2
#bai-3
so_quyen_vo = int(input("Nhập số quyển vở: "))
suc_chua_moi_thung = int(input("Nhập sức chứa mỗi thùng: "))

so_thung_day = so_quyen_vo // suc_chua_moi_thung
so_vo_le = so_quyen_vo % suc_chua_moi_thung
can_them_thung = so_vo_le > 0

print("Số thùng đầy:", so_thung_day)
print("Số vở lẻ:", so_vo_le)
print("Cần thêm thùng:", can_them_thung)
#bai-4
so_trang = int(input("Nhập số trang: "))
don_gia_nghin_dong = float(input("Nhập đơn giá (nghìn đồng/trang): "))

tong_tien = so_trang * don_gia_nghin_dong

print("Tổng tiền:", tong_tien, "nghìn đồng")