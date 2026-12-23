# Phân tích và thiết kế: thứ tự lên máy bay Vietjet

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| Xem thứ tự | Không nhập | Dòng `n. mã | nhóm | ghế` theo thứ tự lên máy bay; hoặc `Không còn khách chờ` | Không có |
| Check-in | Mã vé; nhóm; ghế | `Đã check-in <mã chuẩn>` | Mã vé sai; trùng mã; nhóm sai; ghế sai; trùng ghế |
| Mời k khách | Chuỗi k | `Mời lên máy bay: <mã 1>, <mã 2>, ...` và xóa khỏi danh sách | k không hợp lệ |
| Thoát | Chọn 4 | Số khách còn lại và lời chào | Lựa chọn ngoài 1-4 |

## 2. Luồng chương trình

1. Tạo dữ liệu mẫu và in menu.
2. Lựa chọn 1: chép danh sách, Insertion sort theo khóa ưu tiên, rồi in.
3. Lựa chọn 2: chuẩn hóa mã vé và ghế, kiểm tra nhóm, trùng mã và trùng ghế rồi thêm cuối danh sách.
4. Lựa chọn 3: kiểm tra k từ 1 đến số hành khách hiện có, lấy thứ tự đầu rồi xóa từng hành khách khỏi danh sách gốc.
5. Lựa chọn 4: in số khách còn lại và kết thúc.
6. Bắt `ValueError` tại thao tác và in `Lỗi: <thông báo>`; tiếp tục vòng lặp.

## 3. Khóa so sánh ba tiêu chí

Khóa mỗi khách là `(rankNhóm, -hàng, chữGhế)`.

- Rank nhóm tăng theo `Hỗ trợ đặc biệt=0`, `SkyBoss=1`, `Thường=2`.
- Hàng ghế cần giảm dần, nên dùng giá trị âm `-hàng` với phép so sánh tăng dần.
- Chữ ghế A-F tăng dần bằng thứ tự ký tự.

## 4. Insertion sort: giải thuật, lưu đồ, chạy tay

Trên bản chép, xét từng phần tử từ vị trí 1; giữ phần tử hiện tại, dịch các phần tử đứng trước có khóa lớn hơn sang phải; chèn phần tử vào vị trí trống.

Lưu đồ:

```text
i=1 -> i<n?
  x=passengers[i]; j=i-1
  j>=0 va priority(j) > priority(x)?
    passengers[j+1]=passengers[j]; j=j-1
  passengers[j+1]=x
  i=i+1
```

Chạy tay trên 6 khách mẫu:

- Ban đầu: VJ1001(Thường,12C), VJ1002(SkyBoss,2A), VJ1003(Thường,31F), VJ1004(Hỗ trợ,18B), VJ1005(Thường,31A), VJ1006(SkyBoss,1C)
- Sau i=1: VJ1002, VJ1001, VJ1003, VJ1004, VJ1005, VJ1006
- Sau i=2: VJ1002, VJ1001, VJ1003, VJ1004, VJ1005, VJ1006
- Sau i=3: VJ1004, VJ1002, VJ1001, VJ1003, VJ1005, VJ1006
- Sau i=4: VJ1004, VJ1002, VJ1001, VJ1003, VJ1005, VJ1006
- Sau i=5: VJ1004, VJ1002, VJ1006, VJ1005, VJ1003, VJ1001
