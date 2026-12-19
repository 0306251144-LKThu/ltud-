import tien_in

so_trang = int(input())
don_gia = int(input())
tien, tong = tien_in.tinh_thanh_toan(so_trang, don_gia)
print(tien)
print(tong)

import tien_in as ti

tien, tong = ti.tinh_thanh_toan(20, 500)
print(tien)
print(tong)