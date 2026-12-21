import math

def la_so_chinh_phuong(n):
    if n < 0:
        return False
    can_bac_hai = math.sqrt(n)
    return can_bac_hai * can_bac_hai == n
def la_so_nguyen_to(n):
    if n < 2 or n > 100:
        return False
    if n == 2 or n == 3 or n == 5 or n == 7:
        return False
    return True
n = int(input())
print(la_so_chinh_phuong(n))
print(la_so_nguyen_to(n))