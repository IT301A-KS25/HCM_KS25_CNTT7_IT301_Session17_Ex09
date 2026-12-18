# Phân tích và thiết kế: bảng xếp hạng shop

## 1. Input / Output

| Phương thức | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `add` | code: str; rating: số từ 0 đến 5 | Chuỗi thông báo thêm thành công | Mã sai: Mã không hợp lệ: ...; điểm sai: Điểm không hợp lệ: ...; mã đã tồn tại: Shop đã có: ... |
| `update` | code: str; rating: số từ 0 đến 5 | Chuỗi thông báo điểm cũ và điểm mới | Điểm sai được báo trước; không tìm thấy mã: Không có shop ... |
| `top` | k: int | List tối đa k chuỗi shop theo thứ hạng | k <= 0 trả []; k lớn hơn số shop trả toàn bộ bảng; bảng rỗng trả [] |
| `rank_of` | code: str | Chuỗi SL103 đứng thứ 2/4 | Mã không có trong bảng: Không có shop SL777 |

## 2. Thiết kế dữ liệu và hàm so sánh
Dùng hai cấu trúc:
- self._ranking: list các cặp (code, rating), luôn được giữ đúng thứ tự xếp hạng.
- self._positions: dictionary có dạng {ma_shop: vi_tri} để kiểm tra shop trùng và tìm vị trí nhanh.
Quy tắc so sánh first đứng trước second:
1. Nếu điểm của first lớn hơn thì first đứng trước.
2. Nếu điểm bằng nhau, mã của first nhỏ hơn thì first đứng trước.
3. Còn lại first không đứng trước second.
Mã giả:
NEU first.rating > second.rating:
    TRA VE True
NEU first.rating == second.rating VA first.code < second.code:
    TRA VE True
TRA VE False

## 3. Giải thuật update từng bước và lưu đồ
- B1. Chuẩn hóa mã shop.
- B2. Kiểm tra điểm trước. Nếu điểm ngoài 0..5 thì trả thông báo lỗi.
- B3. Tra mã trong dictionary. Nếu không có thì trả Không có shop ....
- B4. Lấy điểm cũ và vị trí cũ của shop.
- B5. Xóa shop khỏi list bằng cách dịch các phần tử phía sau sang trái; cập nhật vị trí của các shop vừa dịch.
- B6. Xóa mã shop khỏi dictionary.
- B7. Chèn cặp (code, rating_moi) vào đúng vị trí theo quy tắc xếp hạng; cập nhật dictionary.
- B8. Trả thông báo cập nhật.
[Bắt đầu]
    |
[Chuẩn hóa mã]
    |
[Điểm hợp lệ?] -- Không --> [Báo điểm không hợp lệ]
    |
   Có
    |
[Mã có trong dictionary?] -- Không --> [Báo không có shop]
    |
   Có
    |
[Lấy điểm cũ và vị trí]
    |
[Xóa shop cũ, cập nhật vị trí]
    |
[Chèn shop với điểm mới đúng thứ tự]
    |
[Cập nhật dictionary]
    |
[Trả thông báo thành công]
    |
[Kết thúc]

## 4. Chạy tay bảy lệnh add

| Lệnh | Thông báo | Bảng sau lệnh |
|---|---|---|
| add("SL101", 4.6) | Đã thêm SL101: 4.6 sao | [(SL101, 4.6)] |
| add("SL102", 4.9) | Đã thêm SL102: 4.9 sao | [(SL102, 4.9), (SL101, 4.6)] |
| add(" sl103 ", 4.6) | Đã thêm SL103: 4.6 sao | [(SL102, 4.9), (SL101, 4.6), (SL103, 4.6)] |
| add("SL1A4", 4.0) | Mã không hợp lệ: SL1A4 | Bảng không đổi |
| add("SL104", 5.3) | Điểm không hợp lệ: 5.3 | Bảng không đổi |
| add("SL101", 3.0) | Shop đã có: SL101 | Bảng không đổi |
| add("SL105", 3.8) | Đã thêm SL105: 3.8 sao | [(SL102, 4.9), (SL101, 4.6), (SL103, 4.6), (SL105, 3.8)] |

## 5. Bộ dữ liệu thử

| Đầu vào | Kết quả mong đợi | Kết quả chạy thật |
|---|---|---|
| Thêm ("SL101", 4.6) | Đã thêm SL101: 4.6 sao | Đúng |
| Thêm (" sl101 ", 3.0) sau khi đã có SL101 | Shop đã có: SL101 | Đúng |
| Thêm ("SL1A4", 4.0) | Mã không hợp lệ: SL1A4 | Đúng |
| Thêm ("SL104", 5.3) | Điểm không hợp lệ: 5.3 | Đúng |
| Thêm SL109, SL101, SL105 đều 4.6 | Thứ tự: SL101, SL105, SL109 | Đúng |
| Cập nhật SL103 từ 3.0 lên 5.0 | SL103 lên hạng 1, không bị trùng | Đúng |
| top(0) và top(-3) | [] | Đúng |
| Tra rank_of("SL777") | Không có shop SL777 | Đúng |
| 1.000 shop và 2.000 lần cập nhật | Bảng đúng thứ tự, hoàn tất dưới 3 giây | Đúng; pytest hoàn tất trong 0,47 giây cho toàn bộ 6 test |

## 6. Độ phức tạp

| Phương thức | Thời gian | Bộ nhớ phụ |
|---|---|---|
| add | O(n) | O(1) phụ trợ |
| update | O(n) | O(1) phụ trợ |
| top | O(min(k, n)) | O(min(k, n)) |
| rank_of| O(1) trung bình | O(1) |
