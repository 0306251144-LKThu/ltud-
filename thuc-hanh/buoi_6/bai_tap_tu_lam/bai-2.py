so_phut_da_hoc = int(input())
so_phut_muc_tieu = int(input())

phan_tram = lambda da_hoc, muc_tieu: min(da_hoc / muc_tieu * 100, 100)

ket_qua = phan_tram(so_phut_da_hoc, so_phut_muc_tieu)

print(f"{ket_qua:.2f}%")