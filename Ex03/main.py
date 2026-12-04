"""Chương trình menu dòng lệnh kiểm tra mã vận đơn J&T Express. Chạy: python main.py"""

from van_don import (
    _is_all_digits_rec,
    check_digit,
    invalid_codes,
    is_valid,
    make_parcels,
    normalize,
    receive,
)


def _split_csv_rec(text, current="", index=0):
    """Tách chuỗi theo dấu phẩy bằng đệ quy, không dùng vòng lặp."""
    if index >= len(text):
        return [current]
    if text[index] == ",":
        return [current] + _split_csv_rec(text, "", index + 1)
    return _split_csv_rec(text, current + text[index], index + 1)


def _count_invalid_rec(items, invalid_set, index=0):
    """Đếm đệ quy số phần tử nằm trong danh sách mã sai, không dùng vòng lặp."""
    if index >= len(items):
        return 0
    item_trimmed = items[index].strip()
    add_one = 1 if item_trimmed in invalid_set else 0
    return add_one + _count_invalid_rec(items, invalid_set, index + 1)


def _join_str_rec(items, index=0):
    """Nối danh sách chuỗi bằng dấu phẩy và khoảng trắng bằng đệ quy."""
    if not items or index >= len(items):
        return ""
    if index == len(items) - 1:
        return items[index]
    return f"{items[index]}, {_join_str_rec(items, index + 1)}"


def _print_parcels_rec(parcels, index=0):
    """In danh sách đơn đã nhận bằng đệ quy."""
    if index >= len(parcels):
        return
    code, receiver = parcels[index]
    print(f"{index + 1}. {code} - {receiver}")
    _print_parcels_rec(parcels, index + 1)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== J&T EXPRESS - BƯU CỤC THỦ ĐỨC =====")
    print("1. Kiểm tra mã vận đơn")
    print("2. Nhận đơn")
    print("3. Kiểm tra lô mã của đối tác")
    print("4. Xem đơn đã nhận")
    print("5. Thoát")


def check_menu():
    """Chức năng 1, menu phụ: 1 kiểm tra một mã; 2 tính chữ số kiểm tra cho 9 chữ số đầu."""
    print("1. Kiểm tra một mã  2. Tính chữ số kiểm tra")
    sub_choice = input("Chọn: ").strip()

    if sub_choice == "1":
        raw_code = input("Mã vận đơn: ")
        normalized = normalize(raw_code)
        if is_valid(normalized):
            print(f"Mã {normalized} hợp lệ.")
        else:
            print(f"Mã {normalized} sai chữ số kiểm tra.")
    elif sub_choice == "2":
        body = input("9 chữ số đầu: ").strip()
        if len(body) != 9 or not _is_all_digits_rec(body):
            raise ValueError("Phải nhập đúng 9 chữ số đầu")
        digit = check_digit(body)
        print(f"Mã đầy đủ: JT{body}{digit}")
    else:
        print("Lựa chọn không hợp lệ.")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    parcels = make_parcels()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "5":
            break

        try:
            if choice == "1":
                check_menu()
            elif choice == "2":
                code_text = input("Mã vận đơn: ")
                receiver_name = input("Người nhận: ")
                received = receive(parcels, code_text, receiver_name)
                print(f"Đã nhận đơn {received[0]} cho {received[1]}.")
            elif choice == "3":
                batch_text = input("Danh sách mã (cách nhau bởi dấu phẩy): ")
                if batch_text.strip() == "":
                    print("Hợp lệ 0/0 mã.")
                else:
                    raw_items = _split_csv_rec(batch_text)
                    bad_list = invalid_codes(raw_items)
                    total_count = len(raw_items)
                    invalid_count = _count_invalid_rec(raw_items, set(bad_list))
                    valid_count = total_count - invalid_count
                    print(f"Hợp lệ {valid_count}/{total_count} mã.")
                    if bad_list:
                        print(f"Mã sai: {_join_str_rec(bad_list)}")
            elif choice == "4":
                if not parcels:
                    print("Chưa có đơn nào được nhận.")
                else:
                    _print_parcels_rec(parcels)
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
        except ValueError as err:
            print(f"Lỗi: {err}")


if __name__ == "__main__":
    main()