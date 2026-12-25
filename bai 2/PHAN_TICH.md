# Phân tích và thiết kế — Viettel Post Manifest CLI

## Dữ liệu và luồng

Mỗi bưu cục là list đã tăng theo giờ; mỗi phần tử `(HH:MM, mã)`. Mã được chuẩn hóa chữ hoa. Menu lặp tới khi thoát; hàm nghiệp vụ không đọc/in dữ liệu, chỉ trả kết quả hoặc ném `ValueError` với nội dung theo đề.

| Chức năng | Input | Output / trường hợp lỗi |
|---|---|---|
| 1. Xem bưu cục | Không có | Tên từng bưu cục và số bưu phẩm, kể cả số 0. |
| 2. Nhận bưu phẩm | Số bưu cục, mã, giờ | Thêm vào cuối bưu cục nếu hợp lệ; kiểm tra bưu cục trước, rồi mã, trùng mã, giờ, thứ tự giờ. |
| 3. Bảng kê | Không có | Trộn chung theo giờ, in từng dòng và `Tổng <n> bưu phẩm, <c> phép so sánh`. |
| 4. Khung giờ | Giờ bắt đầu/kết thúc | Lọc đóng hai đầu; khung ngược báo lỗi, không có kết quả in đúng thông điệp đề. |
| 5. Thoát | Không có | Dừng vòng lặp. |

## `merge_all` và lưu đồ dạng bước

```text
merged = [] ; comparisons = 0
với từng office theo thứ tự ban đầu:
    merged, count = merge_two(merged, office)
    comparisons += count
trả merged, comparisons
```

```text
[Bắt đầu] -> [merged rỗng, count 0] -> <còn bưu cục?>
                                   Có -> [merge_two] -> [cộng phép so sánh] --+
                                   Không -------------------------------+-> [Trả kết quả]
```

Chạy tay trên mẫu trong code:

1. Sau Cầu Giấy: 3 bưu phẩm, `[]` trộn với list đầu nên **0** so sánh.
2. Sau Hà Đông: 5 bưu phẩm, so sánh theo thứ tự 07:10=07:10, 08:40>07:10, 08:40<09:15, 10:20>09:15: **4** lần; tổng lũy kế 4.
3. Sau Long Biên: **7** lần; tổng lũy kế **11**. Kết quả cuối: `07:10 VP1001, 07:10 VP1002, 08:00 VP1006, 08:40 VP1003, 09:15 VP1004, 10:00 VP1007, 12:30 VP1005, 11:30 VP1008`.

`merge_two` dùng `<=`: nếu giờ bằng nhau, lấy phần tử ở list trái trước. Vì `merge_all` trộn các bưu cục tuần tự theo thứ tự danh sách, bưu cục đứng trước giữ ưu tiên khi bằng giờ; thứ tự bên trong mỗi bưu cục cũng được giữ. Hàm tạo list đầu ra mới nên dữ liệu từng bưu cục không đổi. Một bưu cục cũng tạo list mới; không có bưu phẩm thì kết quả rỗng và 0 phép so sánh.

## Chi phí

Với `k` bưu cục, mỗi bưu cục `m` bưu phẩm, cách trộn tuần tự chép cỡ `m(2 + 3 + ... + k) = Θ(k²m)` phần tử trong trường hợp tương đương kích thước. Cách ít tốn hơn là trộn theo cặp ở từng tầng (balanced pairwise merge), đưa tổng công việc về khoảng `Θ(km log k)` khi kích thước các bưu cục tương đương.

## Các bẫy

- Giờ bằng nhau ở nhiều bưu cục: list Cầu Giấy được ưu tiên trước Hà Đông, nên VP1001 đứng trước VP1002.
- Bưu cục sai được báo trước cả khi mã/giờ sai; trùng mã được so không phân biệt hoa thường.
- Giờ mới không được nhỏ hơn giờ phần tử cuối của bưu cục đích.
- Khung giờ tính cả hai đầu; khung ngược báo `Giờ bắt đầu không được muộn hơn giờ kết thúc`.
- Bảng kê không sửa list nguồn; trường hợp mọi list rỗng có 0 so sánh.
- 20 bưu cục và 40.000 bưu phẩm dùng merge tự viết, không gọi `sort`/`sorted`.

