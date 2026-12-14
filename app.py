PHI_DONG_GOI = 6000  # Thay bằng 1000 * (chữ số cuối MSSV + 1)

mon = [
    {"ma": "M01", "ten": "Bánh mì", "gia": 15000, "con_lai": 10},
    {"ma": "M02", "ten": "Cơm gà", "gia": 35000, "con_lai": 5},
    {"ma": "M03", "ten": "Trà đá", "gia": 5000, "con_lai": 20},
]

gio_hang = {}  # mã món -> số lượng trong giỏ



def them_vao_gio(ma_mon, so_luong):
    if not isinstance(so_luong, int) or isinstance(so_luong, bool) or so_luong <= 0:
        return False

    for item in mon:
        if item["ma"] == ma_mon:
            so_luong_hien_tai = gio_hang.get(ma_mon, 0)
            if so_luong_hien_tai + so_luong > item["con_lai"]:
                return False
            gio_hang[ma_mon] = so_luong_hien_tai + so_luong
            return True

    return False




def xem_gio_hang():
    if not gio_hang:
        return 0

    tong_tien = 0
    for ma_mon, so_luong in gio_hang.items():
        for item in mon:
            if item["ma"] == ma_mon:
                thanh_tien = item["gia"] * so_luong
                tong_tien += thanh_tien
                print(f"{item['ten']} - Số lượng: {so_luong} - Thành tiền: {thanh_tien}")
                break
    return tong_tien




def thanh_toan(tien_khach_dua):
    if not gio_hang:
        return None

    tong_tien_hang = 0
    for ma_mon, so_luong in gio_hang.items():
        for item in mon:
            if item["ma"] == ma_mon:
                tong_tien_hang += item["gia"] * so_luong
                break

    tong_thanh_toan = tong_tien_hang + PHI_DONG_GOI
    if tien_khach_dua < tong_thanh_toan:
        return None

    for ma_mon, so_luong in gio_hang.items():
        for item in mon:
            if item["ma"] == ma_mon:
                item["con_lai"] -= so_luong
                break

    gio_hang.clear()
    return tien_khach_dua - tong_thanh_toan




if __name__ == "__main__":
    print("Đặt món căng tin")

