
"""Chương trình menu dòng lệnh đối chiếu hai lời giải ở kho J&T Express. Chạy: python main.py"""
from doi_chieu_lo import second_brute, second_fast, second_new, parse_weights, parse_number, compare

MAX_SIZE = 6


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== J&T EXPRESS - ĐỐI CHIẾU LỜI GIẢI =====")
    print("1. Chạy thử một lô")
    print("2. Đối chiếu bản nhanh với bản vét cạn")
    print("3. Đối chiếu bản viết lại với bản vét cạn")
    print("4. Đổi khối lượng lớn nhất khi sinh lô")
    print("5. Thoát")


def show_compare(name, func, max_value):
    """Có sẵn. Hỏi hạt giống và số lô, chạy compare, in kết quả."""
    seed = parse_number(input("Hạt giống: "), 0, 9999, "Hạt giống")
    rounds = parse_number(input("Số lô: "), 1, 5000, "Số lô")
    wrong, index, case = compare(func, second_brute, seed, rounds, MAX_SIZE, max_value)
    head = "Hạt giống %d, %d lô, khối lượng 1 đến %d" % (seed, rounds, max_value)
    if wrong == 0:
        print("%s: %s khớp cả %d lô" % (head, name, rounds))
    else:
        print("%s: %s sai %d lô, lô sai đầu tiên là lô %d: %s" % (head, name, wrong, index, case))


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in Lỗi."""
    max_value = 3

    while True:
        show_menu()

        try:
            choice = parse_number(input("Chọn chức năng (1-5): "), 1, 5, "Chức năng")

            # Chức năng 1: Chạy thử một lô
            if choice == 1:
                weights = parse_weights(input("Khối lượng các kiện (kg): "))

                brute_result = second_brute(weights)
                fast_result = second_fast(weights)
                new_result = second_new(weights)

                print(
                    "Lô %s: vét cạn %s | bản nhanh %s | bản viết lại %s"
                    % (weights, brute_result, fast_result, new_result)
                )

            # Chức năng 2: Đối chiếu bản nhanh
            elif choice == 2:
                show_compare("bản nhanh", second_fast, max_value)

            # Chức năng 3: Đối chiếu bản viết lại
            elif choice == 3:
                show_compare("bản viết lại", second_new, max_value)

            # Chức năng 4: Thay đổi khối lượng lớn nhất
            elif choice == 4:
                max_value = parse_number(
                    input("Khối lượng lớn nhất: "),
                    1,
                    1000,
                    "Khối lượng lớn nhất"
                )

                print(
                    "Các lô sinh ra có khối lượng từ 1 đến %d"
                    % max_value
                )

            # Chức năng 5: Thoát
            elif choice == 5:
                print("Tạm biệt!")
                break

        except ValueError as error:
            print("Lỗi: " + str(error))


if __name__ == "__main__":
    main()
