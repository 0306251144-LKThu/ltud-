from hoc_tap.tinh_diem import tinh_trung_binh
from hoc_tap.xep_loai import xep_loai

diem1 = float(input())
diem2 = float(input())
diem3 = float(input())

diem_tb = tinh_trung_binh(diem1, diem2, diem3)

ket_qua = xep_loai(diem_tb)

print(f"{diem_tb:.2f}")
print(ket_qua)