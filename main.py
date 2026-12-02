"""Chương trình menu thẻ thành viên Highlands Coffee."""

from  tich_diem import make_bills, money, total_points, count_big, largest, add_bill, tier


def show_menu():
    print()
    print("===== HIGHLANDS COFFEE - THẺ THÀNH VIÊN =====")
    print("1. Xem lịch sử và điểm")
    print("2. Thêm hóa đơn")
    print("3. Đếm hóa đơn lớn")
    print("4. Hóa đơn lớn nhất")
    print("5. Thoát")


def show_history(bills):
    if len(bills) == 0:
        print("Chưa có hóa đơn nào.")
        return

    for i in range(len(bills)):
        print(f"{i + 1}. {money(bills[i])}")

    points = total_points(bills)
    print(f"Điểm: {points} - Hạng: {tier(points)}")


def count_menu(bills):
    try:
        threshold = int(input("Ngưỡng (đồng): "))

        if threshold <= 0:
            raise ValueError

    except ValueError:
        print("Lỗi: Ngưỡng phải là số nguyên dương")
        return

    count = count_big(bills, threshold)

    print(f"Có {count} hóa đơn từ {money(threshold)} trở lên.")


def main():
    bills = make_bills()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        match choice:
            case "1":
                show_history(bills)

            case "2":
                amount_text = input("Số tiền hóa đơn (đồng): ")

                try:
                    amount = add_bill(bills, amount_text)
                    points = total_points(bills)

                    print(f"Đã thêm hóa đơn {money(amount)}. Điểm mới: {points}.")

                except ValueError as error:
                    print(f"Lỗi: {error}")

            case "3":
                count_menu(bills)

            case "4":
                result = largest(bills)

                if result is None:
                    print("Chưa có hóa đơn nào.")
                else:
                    print(f"Hóa đơn lớn nhất: {money(result)}")

            case "5":
                print("Cảm ơn quý khách. Hẹn gặp lại!")
                break

            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()