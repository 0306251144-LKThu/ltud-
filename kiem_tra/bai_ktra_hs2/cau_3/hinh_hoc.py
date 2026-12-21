import math
def la_tam_giac(a, b, c):
    if a <= 0 or b <= 0 or c <= 0:
        return False
    if a + b > c and a + c > b and b + c > a:
        return True
    else:
        return False
def tinh_tam_giac(a, b, c):
    P = a + b + c
    p = P / 2
    S = math.sqrt(p * (p -a) * (p - b) * (p - c))
    return P, S
def tinh_chi_phi(chu_vi, dien_tich, gia_rao = 50000, gia_co = 80000):
    tien_rao = chu_vi * gia_rao
    tien_co = dien_tich * gia_co
    tong_chi_phi = tien_rao + tien_co
    return tien_rao, tien_co, tong_chi_phi
giam_gia = lambda tong_chi_phi: tong_chi_phi * 0.95