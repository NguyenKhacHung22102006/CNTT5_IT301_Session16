# Phân tích và thiết kế: bảng giá Bách Hóa Xanh

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| Xem bảng giá | Không nhập; duyệt trên bản chép | Dòng `n. tên - giá đ/kg` theo giá tăng dần | Không có |
| Thêm mặt hàng | Tên chuỗi; giá chuỗi | `Đã thêm <tên đã bỏ khoảng trắng>` | Tên rỗng; trùng tên không phân biệt hoa thường; giá không hợp lệ |
| Đổi giá | Tên chuỗi; giá chuỗi | `Đã đổi giá <tên>: <giá cũ> -> <giá mới>` | Không thấy tên; giá không hợp lệ |
| Xem k món rẻ nhất | Chuỗi k | Tối đa k dòng, theo thứ tự tăng dần | k không phải số hoặc ngoài `1..n` |
| Thoát | Chọn 5 | `Đang có n mặt hàng. Tạm biệt!` | Lựa chọn khác ngoài 1-5 |

## 2. Luồng chương trình

1. Tạo dữ liệu mẫu và in menu.
2. Đọc lựa chọn. Với lựa chọn 1, tạo bản chép và gọi Selection sort.
3. Với lựa chọn 2, bỏ khoảng trắng tên, kiểm tra trùng, kiểm tra giá rồi thêm cuối danh sách.
4. Với lựa chọn 3, tìm tên không phân biệt hoa thường, kiểm tra giá rồi cập nhật giá.
5. Với lựa chọn 4, kiểm tra k rồi in k mặt hàng đầu từ bản chép đã xếp.
6. Với lỗi dữ liệu, bắt `ValueError` và in `Lỗi: <thông báo>`; không thoát khỏi vòng lặp.

## 3. Selection sort trên bản chép: giải thuật, lưu đồ, chạy tay

Với bản chép `r`, từ vị trí `i=0` đến `n-1`, tìm vị trí nhỏ nhất trong đoạn `i..n-1` theo khóa `(giá, tên không phân biệt hoa thường)`, đổi chỗ phần tử `i` với phần tử nhỏ nhất.

Lưu đồ:

```text
i=0 -> i<n?
  tim j=i+1..n-1; key(j) < key(nho_nhat)?
  doi cho i, nho_nhat
  i=i+1
  lap lai
```

Chạy tay trên 5 món mẫu:

- Ban đầu: Cải ngọt(18000), Cà chua(25000), Hành lá(8000), Khoai tây(32000), Cà rốt(22000)
- Sau lượt 0: Hành lá(8000), Cà chua(25000), Cải ngọt(18000), Khoai tây(32000), Cà rốt(22000)
- Sau lượt 1: Hành lá, Cải ngọt(18000), Cà chua(25000), Khoai tây(32000), Cà rốt(22000)
- Sau lượt 2: Hành lá, Cải ngọt, Cà rốt(22000), Khoai tây(32000), Cà chua(25000)
- Sau lượt 3: Hành lá, Cải ngọt, Cà rốt, Cà chua(25000), Khoai tây(32000)
- Sau lượt 4: Hành lá, Cải ngọt, Cà rốt, Cà chua, Khoai tây

## 4. Số phép so sánh

Với n phần tử: `(n-1)+(n-2)+...+1=n(n-1)/2`, là `O(n^2)`. Selection sort vẫn quét toàn bộ đoạn còn lại ở mỗi lượt nên lượng so sánh không phụ thuộc dữ liệu đã gần xếp hay không.

## 5. Chép từng cặp

Phải chép từng cặp `[tên, giá]` để thay đổi thứ tự trong bản chép không làm đổi thứ tự nhập hàng gốc. Chép chỉ danh sách ngoài vẫn để các phần tử cùng tham chiếu dữ liệu gốc, nên đổi giá hoặc hoán vị trên bản chép có thể làm thay đổi nội dung gốc.
