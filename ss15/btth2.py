so_du_atm = 50000000
so_du_tai_khoan = 10000000


def hien_thi_so_du():
    print("--- SỐ DƯ TÀI KHOẢN ---")
    print(f"Tài khoản của bạn: {so_du_tai_khoan}")
    print(f"(Debug) Tiền mặt trong ATM: {so_du_atm}")


def nap_tien(so_tien):
    global so_du_tai_khoan, so_du_atm

    if so_tien <= 0:
        print("Số tiền không hợp lệ")
        return

    so_du_tai_khoan += so_tien
    so_du_atm += so_tien

    print(f"Giao dịch thành công! Số dư tài khoản hiện tại: {so_du_tai_khoan: }")


def kiem_tra_rut_tien(so_tien):
    phi = 1100
    tong_tru = so_tien + phi

    if so_tien <= 0:
        return "INVALID_AMOUNT"

    if so_tien % 50000 != 0:
        return "INVALID_MULTIPLE"

    if tong_tru > so_du_tai_khoan:
        return "INSUFFICIENT_FUNDS", tong_tru

    if so_tien > so_du_atm:
        return "ATM_OUT_OF_CASH", tong_tru

    return "OK", tong_tru


def thuc_hien_rut_tien(tong_tru, so_tien):
    global so_du_tai_khoan, so_du_atm

    phi = tong_tru - so_tien

    so_du_tai_khoan -= tong_tru
    so_du_atm -= so_tien

    print("Giao dịch đang xử lý")
    print(f"Phí giao dịch: {phi} ")
    print(f"Bạn đã rút thành công {so_tien}")
    print(f"Số dư tài khoản còn lại: {so_du_tai_khoan}")


def rut_tien(so_tien):
    trang_thai, tong_tru = kiem_tra_rut_tien(so_tien)

    match trang_thai:
        case "INVALID_AMOUNT":
            print("Số tiền không hợp lệ")

        case "INVALID_MULTIPLE":
            print("Số tiền rút phải là bội số của 50,000")

        case "INSUFFICIENT_FUNDS":
            print("Giao dịch thất bại: Tài khoản không đủ số dư")

        case "ATM_OUT_OF_CASH":
            print("Giao dịch thất bại: ATM không đủ tiền mặt")

        case "OK":
            thuc_hien_rut_tien(tong_tru, so_tien)

while True:
    choice = input("""
============= SMART ATM =============
1. Xem số dư
2. Nạp tiền
3. Rút tiền
4. Kết thúc giao dịch
=====================================
Vui lòng chọn giao dịch (1-4): 
""")

    match choice:
        case "1":
            hien_thi_so_du()

        case "2":
            print("--- NẠP TIỀN ---")
            so_tien = int(input("Nhập số tiền muốn nạp: "))
            nap_tien(so_tien)

        case "3":
            print("--- RÚT TIỀN ---")
            so_tien = int(input("Nhập số tiền cần rút: "))
            rut_tien(so_tien)

        case "4":
            print("Cảm ơn quý khách đã sử dụng dịch vụ!")
            break

        case _:
            print("Lựa chọn không hợp lệ.")