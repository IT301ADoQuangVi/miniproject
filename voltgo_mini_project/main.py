from lich_sac import LichSac
from tram_sac import TramSac
from tien_sac import tien_sac
from do_hieu_nang import do_hieu_nang
from ai_thong_ke import thong_ke_phien, bo_phien_xong


def hien_menu():
    print("\n========== VOLTGO STATION ==========")
    print("1. Đặt lịch sạc")
    print("2. Hủy lịch sạc")
    print("3. Hoàn tác")
    print("4. Làm lại")
    print("5. Xe đến trạm")
    print("6. Gọi xe tiếp theo")
    print("7. Xem số xe đang chờ")
    print("8. Rời hàng đợi")
    print("9. Tính tiền sạc")
    print("10. Thống kê phiên sạc")
    print("0. Thoát")


def main():
    lich = LichSac()
    tram = TramSac()
    ds_phien = []
    while True:
        hien_menu()
        try:
            chon = int(input("Chọn chức năng: "))
        except (ValueError, EOFError):
            print("Vui lòng nhập số từ 0 đến 10.")
            continue
        match chon:
            case 0:
                print("Đã thoát VOLTGO STATION.")
                break
            case 1:
                bien_so = input("Biển số xe: ")
                try:
                    lich.dat_lich(bien_so.strip().upper())
                    print("Đặt lịch thành công.")
                except ValueError as loi:
                    print(loi)
            case 2:
                bien_so = input("Biển số xe cần hủy: ")
                print("Đã hủy." if lich.huy_lich(bien_so.strip().upper()) else "Không tìm thấy lịch.")
            case 3:
                print("Đã hoàn tác: " + str(lich.hoan_tac()))
            case 4:
                print("Đã làm lại: " + str(lich.lam_lai()))
            case 5:
                bien_so = input("Biển số xe: ")
                try:
                    pin = int(input("Mức pin (0-100): "))
                    xe = tram.xe_den(bien_so, pin)
                    print(f"Đã nhận {xe.bien_so}, pin {xe.pin}%.")
                except ValueError as loi:
                    print(loi)
            case 6:
                xe = tram.goi_xe()
                print("Không có xe chờ." if xe is None else f"Mời xe {xe.bien_so} vào sạc.")
            case 7:
                print(f"Số xe đang chờ: {tram.so_xe_cho()}")
            case 8:
                bien_so = input("Biển số xe rời hàng: ")
                print("Đã xóa xe khỏi hàng." if tram.roi_hang(bien_so) else "Không tìm thấy xe.")
            case 9:
                try:
                    kwh = float(input("Số kWh: "))
                    print(f"Tiền sạc: {tien_sac(kwh):,.0f} VND")
                except ValueError as loi:
                    print(loi)
            case 10:
                print(thong_ke_phien(ds_phien))
                print(f"Phiên chưa xong: {len(bo_phien_xong(ds_phien))}")
            case _:
                print("Chức năng không hợp lệ.")


if __name__ == "__main__":
    main()
