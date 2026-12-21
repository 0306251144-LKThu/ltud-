try:
    n = int(input())
    if n < 100 or n > 999:
        print("Dữ liệu không hợp lệ")
    else:
        tram = n // 100
        chuc = (n // 10) % 10
        don_vi = n % 10
        so_dao_nguoc = don_vi * 100 + chuc * 10 + tram
        print(so_dao_nguoc)
        tong = tram + chuc + don_vi
        print(tong)
        if n == so_dao_nguoc:
            print("True")
        else:
            print("False")
        Armstrong = tram ** 3 + chuc ** 3 + don_vi ** 3
        if n == Armstrong:
            print("True")
        else:
            print("False")
except ValueError:
    print("Dữ liệu không hợp lệ")