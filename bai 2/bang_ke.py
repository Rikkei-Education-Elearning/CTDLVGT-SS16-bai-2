"""Nghiệp vụ lập bảng kê Viettel Post bằng phép trộn các danh sách đã xếp."""
import re

OFFICE_NAMES = ["Cầu Giấy", "Hà Đông", "Long Biên"]


def make_offices():
    """Tạo ba bưu cục mẫu, mỗi bưu phẩm là (giờ nhận, mã)."""
    return [
        [("07:10", "VP1001"), ("08:40", "VP1003"), ("12:30", "VP1005")],
        [("07:10", "VP1002"), ("09:15", "VP1004")],
        [("08:00", "VP1006"), ("10:00", "VP1007"), ("11:30", "VP1008")],
    ]


def check_time(value):
    """Kiểm tra định dạng và khoảng giờ hợp lệ theo đề."""
    if not re.fullmatch(r"(?:0[6-9]|1[0-9]|20|21):[0-5][0-9]", value or ""):
        return False
    return True


def merge_two(left, right):
    """Trộn hai danh sách đã xếp; trả (danh sách mới, số so sánh)."""
    merged = []
    i = j = comparisons = 0
    while i < len(left) and j < len(right):
        comparisons += 1
        # Chọn phần tử trái khi giờ bằng nhau để giữ ưu tiên bưu cục trước.
        if left[i][0] <= right[j][0]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1
    merged.extend(left[i:])
    merged.extend(right[j:])
    return merged, comparisons


def merge_all(offices):
    """Trộn tuần tự từng bưu cục; trả (bảng kê mới, tổng phép so sánh)."""
    merged = []
    total_comparisons = 0
    for office in offices:
        merged, comparisons = merge_two(merged, office)
        total_comparisons += comparisons
    return merged, total_comparisons


def receive_package(offices, office_number, package_id, time):
    """Thêm bưu phẩm, kiểm tra theo thứ tự yêu cầu; trả tên bưu cục."""
    if not isinstance(office_number, int) or not 1 <= office_number <= len(offices):
        raise ValueError(f"Bưu cục phải từ 1 đến {len(offices)}")
    normalized_id = package_id.upper()
    if not re.fullmatch(r"VP\d{4}", normalized_id):
        raise ValueError("Mã bưu phẩm phải có dạng VP và 4 chữ số")
    if any(code.casefold() == normalized_id.casefold() for office in offices for _, code in office):
        raise ValueError(f"Mã bưu phẩm đã có: {normalized_id}")
    if not check_time(time):
        raise ValueError("Giờ phải có dạng HH:MM từ 06:00 đến 21:00")
    office = offices[office_number - 1]
    if office and time < office[-1][0]:
        raise ValueError(f"Giờ nhận không được sớm hơn bưu phẩm cuối của bưu cục ({office[-1][0]})")
    office.append((time, normalized_id))
    return OFFICE_NAMES[office_number - 1] if office_number <= len(OFFICE_NAMES) else f"Bưu cục {office_number}"


def filter_by_time(manifest, start, end):
    """Lọc bảng kê theo khung giờ đóng hai đầu."""
    if start > end:
        raise ValueError("Giờ bắt đầu không được muộn hơn giờ kết thúc")
    return [package for package in manifest if start <= package[0] <= end]

