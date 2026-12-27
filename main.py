"""Chương trình menu dòng lệnh tính tốc độ bốc dỡ Gemadept. Chạy: python main.py"""
from toc_do_boc_do import make_ships, hours_needed, check_hours, choose, add_ship, benchmark


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== GEMADEPT - TỐC ĐỘ BỐC DỠ NHỎ NHẤT =====")
    print("1. Xem hàng chờ cập bến")
    print("2. Thêm tàu")
    print("3. Chọn giải pháp")
    print("4. Tìm tốc độ nhỏ nhất")
    print("5. Đo so sánh hai giải pháp")
    print("6. Thoát")


def main():
    """Vòng lặp menu; bắt đầu với giải pháp 2; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    ships = make_ships()
    solution_number = "2"
    find_speed = choose(solution_number)

    while True:
        show_menu()
        selection = input("Chọn chức năng (1-6): ").strip()

        if selection == "1":
            for code, count in ships:
                print(f"{code} | {count} container")
        elif selection == "2":
            code = input("Mã tàu: ")
            count_text = input("Số container: ")
            try:
                ship_code = add_ship(ships, code, count_text)
                print(f"Đã thêm {ship_code}")
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif selection == "3":
            print("1. Thử lần lượt")
            print("2. Tìm nhị phân trên tốc độ")
            candidate = input("Chọn giải pháp (1-2): ").strip()
            try:
                candidate_function = choose(candidate)
                solution_number = candidate
                find_speed = candidate_function
                print(f"Đang dùng giải pháp {solution_number}")
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif selection == "4":
            try:
                hours = check_hours(input("Số giờ cho phép: "))
                speed, checks = find_speed(ships, hours)
                total_hours = hours_needed(ships, speed)
                for code, count in ships:
                    ship_hours = (count + speed - 1) // speed
                    print(f"{code} | {count} container | {ship_hours} giờ")
                print(
                    f"Tốc độ nhỏ nhất: {speed} container/giờ, "
                    f"tổng {total_hours}/{hours} giờ"
                )
                print(
                    f"Giải pháp {solution_number}: {checks} lần kiểm tra"
                )
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif selection == "5":
            print(
                "n | giải pháp 1 (ms) | giải pháp 2 (ms) "
                "| kiểm tra 1 | kiểm tra 2"
            )
            for size, time_v1, time_v2, checks_v1, checks_v2 in benchmark():
                print(
                    f"{size} | {time_v1:.1f} | {time_v2:.1f} "
                    f"| {checks_v1} | {checks_v2}"
                )
        elif selection == "6":
            print("Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.")

        print("\n[menu chính]")


if __name__ == "__main__":
    main()
