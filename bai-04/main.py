"""Chương trình menu dòng lệnh thứ tự lên máy bay Vietjet Air. Chạy: python main.py"""
from len_may_bay import make_passengers, check_in, boarding_order, board


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== VIETJET AIR - THỨ TỰ LÊN MÁY BAY =====")
    print("1. Xem thứ tự lên máy bay")
    print("2. Check-in hành khách")
    print("3. Mời khách lên máy bay")
    print("4. Thoát")


def main():
    """Vòng lặp menu; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    passengers = make_passengers()
    show_menu()
    while True:
        choice = input("Chọn chức năng (1-4): ").strip()
        if choice == "1":
            order = boarding_order(passengers)
            if not order:
                print("Không còn khách chờ")
            else:
                for index, (ticket, group, seat) in enumerate(order, 1):
                    print("%d. %s | %s | ghế %s" % (index, ticket, group, seat))
        elif choice == "2":
            ticket = input("Mã vé: ")
            group = input("Nhóm (Hỗ trợ đặc biệt / SkyBoss / Thường): ")
            seat = input("Ghế: ")
            try:
                clean_ticket = check_in(passengers, ticket, group, seat)
                print("Đã check-in " + clean_ticket)
            except ValueError as error:
                print("Lỗi: " + str(error))
        elif choice == "3":
            k_text = input("Số khách: ")
            try:
                tickets = board(passengers, k_text)
                print("Mời lên máy bay: " + ", ".join(tickets))
            except ValueError as error:
                print("Lỗi: " + str(error))
        elif choice == "4":
            if passengers:
                print("Còn %d khách chờ. Tạm biệt!" % len(passengers))
            else:
                print("Đang có 0 khách chờ. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.")
        show_menu()


if __name__ == "__main__":
    main()
