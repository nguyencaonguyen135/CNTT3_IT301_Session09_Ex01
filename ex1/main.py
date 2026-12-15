"""Chương trình menu dòng lệnh hàng chờ bưu cục Viettel Post. Chạy: python main.py"""
from hang_cho import make_line, take_ticket, call_next, position, leave


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== VIETTEL POST - HÀNG CHỜ NHẬN HÀNG =====")
    print("1. Xem hàng chờ")
    print("2. Lấy số")
    print("3. Gọi khách tiếp theo")
    print("4. Tra vị trí")
    print("5. Khách bỏ về")
    print("6. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-6; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    line = make_line()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-6): ").strip()
        if choice == "1":
            print(line.to_text())
            print(f"Đang chờ: {line.count()} khách")
        elif choice == "2":
            ticket = take_ticket(line)
            print(f"Đã cấp số {ticket}. Phía trước có {line.count() - 1} khách.")
        elif choice == "3":
            try:
                ticket = call_next(line)
                print(f"Mời khách số {ticket} đến quầy.")
            except IndexError:
                print("Không còn khách trong hàng chờ.")
        elif choice == "4":
            text = input("Số thứ tự: ")
            try:
                ticket = text.strip().upper()
                place = position(line, text)
                print(
                    f"{ticket} đang ở vị trí {place}, còn {place - 1} khách phía trước."
                )
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "5":
            text = input("Số thứ tự: ")
            try:
                ticket = leave(line, text)
                print(f"Khách số {ticket} đã rời hàng chờ.")
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "6":
            print("Bưu cục đóng cửa. Hẹn gặp lại!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.")


if __name__ == "__main__":
    main()
