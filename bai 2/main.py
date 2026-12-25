"""CLI bảng kê bưu phẩm Viettel Post."""
from bang_ke import OFFICE_NAMES, make_offices, merge_all, receive_package, filter_by_time, check_time


def main():
    offices = make_offices()
    while True:
        print("===== VIETTEL POST - BẢNG KÊ BƯU PHẨM =====")
        print("1. Xem các bưu cục\n2. Nhận bưu phẩm\n3. Xem bảng kê chung\n4. Xem bưu phẩm trong khung giờ\n5. Thoát")
        choice = input("Chọn chức năng (1-5): ").strip()
        if choice == "1":
            for index, office in enumerate(offices, 1):
                name = OFFICE_NAMES[index - 1] if index <= len(OFFICE_NAMES) else f"Bưu cục {index}"
                print(f"{index}. {name}: {len(office)} bưu phẩm")
        elif choice == "2":
            try:
                office_number = int(input("Bưu cục số: ").strip())
            except ValueError:
                office_number = 0
            package_id = input("Mã bưu phẩm: ").strip()
            time = input("Giờ nhận (HH:MM): ").strip()
            try:
                office_name = receive_package(offices, office_number, package_id, time)
                print(f"Đã nhận {package_id.upper()} tại bưu cục {office_name}")
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "3":
            manifest, comparisons = merge_all(offices)
            for index, (time, package_id) in enumerate(manifest, 1):
                print(f"{index}. {time} | {package_id}")
            print(f"Tổng {len(manifest)} bưu phẩm, {comparisons} phép so sánh")
        elif choice == "4":
            start = input("Giờ bắt đầu (HH:MM): ").strip()
            end = input("Giờ kết thúc (HH:MM): ").strip()
            if not check_time(start):
                print("Lỗi: Giờ phải có dạng HH:MM từ 06:00 đến 21:00")
            elif not check_time(end):
                print("Lỗi: Giờ phải có dạng HH:MM từ 06:00 đến 21:00")
            elif start > end:
                print("Lỗi: Giờ bắt đầu không được muộn hơn giờ kết thúc")
            else:
                manifest, _ = merge_all(offices)
                results = filter_by_time(manifest, start, end)
                if not results:
                    print("Không có bưu phẩm trong khung giờ này")
                else:
                    for index, (time, package_id) in enumerate(results, 1):
                        print(f"{index}. {time} | {package_id}")
        elif choice == "5":
            break
        else:
            print("Lỗi: Chức năng phải là 1, 2, 3, 4 hoặc 5")
        print()


if __name__ == "__main__":
    main()
