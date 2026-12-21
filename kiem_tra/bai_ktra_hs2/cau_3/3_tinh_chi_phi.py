from hinh_hoc import la_tam_giac, tinh_tam_giac, tinh_chi_phi, giam_gia
a = float(input())
b = float(input())
c = float(input())
if la_tam_giac(a, b, c):
    chu_vi, dien_tich = tinh_tam_giac(a, b, c)
    tien_rao, tien_co, tong_chi_phi = tinh_chi_phi(chu_vi, dien_tich)
    thanh_toan = giam_gia(tong_chi_phi)
    print(f"{chu_vi:.2f}")
    print(f"{dien_tich:.2f}")
    print(tong_chi_phi)
    print(thanh_toan)
else:
    print("Không hợp lệ")


