
# Phản biện mã do AI viết: gộp danh sách khách của hai đại lý

## 1. Bộ dữ liệu thử

Quy ước: `Gộp = danh sách khách`; `Chung = số khách xuất hiện ở cả hai đại lý`.

| STT | Dữ liệu (`first`; `second`) | Kết quả đúng (dự đoán trước) | Kết quả mã AI | Lỗi nào lộ ra | Sau khi sửa |
|---|---|---|---|---|---|
| 1 | `["KH07","KH11","KH20","KH07"]`; `["KH11","KH35","KH20"]` | Gộp `["KH07","KH11","KH20","KH35"]`; chung `2` | Gộp `["KH07","KH11","KH20","KH35"]`; chung `2` | Không lộ lỗi, kiểm tra cơ bản | Đúng |
| 2 | `[" kh11"]`; `["KH11"]` | Gộp `["KH11"]`; chung `1` | Gộp `[" kh11","KH11"]`; chung `0` | Lỗi 1: không chuẩn hóa | Đúng |
| 3 | `["KH11","KH11"]`; `["KH11"]` | Gộp `["KH11"]`; chung `1` | Gộp `["KH11"]`; chung `2` | Lỗi 2: đếm trùng khách | Đúng |
| 4 | `["KH01"]`; `["KH02","KH02"]` | Gộp `["KH01","KH02"]`; chung `0` | Gộp `["KH01","KH02"]`; chung `0` | Kiểm tra mã lặp ở đại lý 2 | Đúng |
| 5 | `["kh01 ","KH02"]`; `[" KH01","kh02 "]` | Gộp `["KH01","KH02"]`; chung `2` | Gộp `["kh01 ","KH02"," KH01","kh02 "]`; chung `0` | Lỗi 1: chữ thường và khoảng trắng | Đúng |
| 6 | `["KH03","KH03"]`; `["KH04","KH04"]` | Gộp `["KH03","KH04"]`; chung `0` | Gộp `["KH03","KH04"]`; chung `0` | Kiểm tra mã lặp nhưng không chung | Đúng |

**Nhận xét:**

- Bộ 2 là dữ liệu ngắn nhất làm lộ lỗi chuẩn hóa.
- Bộ 3 là dữ liệu ngắn nhất làm lộ lỗi đếm trùng.
- Bộ 5 kiểm tra đồng thời chữ thường và khoảng trắng.
- Bộ 1 là trường hợp cơ bản mà mã AI xử lý đúng.

## 2. Phân tích từng lỗi

### Lỗi 1 – Không chuẩn hóa mã khách

- **Dòng lệnh gây lỗi:** `if code not in result:` và `if code in second:`.
- **Nguyên nhân:** Python so sánh chuỗi chính xác. `" kh11"` khác `"KH11"` vì có khoảng trắng và khác kiểu chữ.
- **Dữ liệu ngắn nhất:**
  - `first = [" kh11"]`
  - `second = ["KH11"]`
- **Kết quả đúng:** gộp `["KH11"]`, khách chung `1`.
- **Kết quả AI:** gộp `[" kh11", "KH11"]`, khách chung `0`.
- **Cách sửa:** dùng `code.strip().upper()` trước khi so sánh và lưu mã.

### Lỗi 2 – Đếm một khách chung nhiều lần

- **Dòng lệnh gây lỗi:** `if code in second: count += 1`.
- **Nguyên nhân:** vòng lặp duyệt từng phần tử của `first` nhưng không ghi nhớ mã đã được đếm. Nếu mã xuất hiện nhiều lần trong `first` và có trong `second`, nó bị cộng nhiều lần.
- **Dữ liệu ngắn nhất:**
  - `first = ["A", "A"]`
  - `second = ["A"]`
- **Kết quả đúng:** `1`.
- **Kết quả AI:** `2`.
- **Cách sửa:** sử dụng tập `first_seen` để ghi nhớ mã đã đếm, mỗi mã chỉ được cộng một lần.

### Lỗi 3 – Hiệu năng của phép `in` trên list

- **Dòng lệnh gây lỗi:** `if code not in result:` và `if code in second:`.
- **Nguyên nhân:** tìm kiếm trong list có độ phức tạp O(n) vì có thể phải so sánh lần lượt các phần tử.
- Mỗi vòng lặp lại thực hiện một phép tìm kiếm O(n), do đó tổng thể có thể đạt O(n²).
- **Ví dụ:** nếu list có 10.000 mã, một lần tìm kiếm có thể phải kiểm tra 10.000 phần tử.
- **Cách sửa:** sử dụng `set` để tra cứu trung bình O(1). Nhờ vậy mỗi hàm có độ phức tạp trung bình O(n).

## 3. Số đo timeit

**Môi trường đo:**

- Python: 3.13.5.
- Nền tảng: Linux x86_64.
- Kernel: 6.18.64.
- glibc: 2.41.

**Cách đo:** sử dụng `timeit.repeat()` với `number=1`, `repeat=3`, lấy thời gian nhỏ nhất.

Dữ liệu gồm hai danh sách không có mã trùng nhau để làm lộ rõ chi phí tìm kiếm trên list.

| Số mã mỗi danh sách | Mã AI (ms) | Tỉ lệ so với dòng trên | Sau khi sửa (ms) | Tỉ lệ so với dòng trên |
|---|---:|---:|---:|---:|
| 2.000 | Merge: 57,279; Count: 28,718 | - | Merge: 0,495; Count: 0,331 | - |
| 4.000 | Merge: 249,208; Count: 116,202 | Merge: 4,35x; Count: 4,05x | Merge: 1,024; Count: 0,720 | Merge: 2,07x; Count: 2,18x |
| 8.000 | Merge: 985,175; Count: 478,751 | Merge: 3,95x; Count: 4,12x | Merge: 1,927; Count: 1,449 | Merge: 1,88x; Count: 2,01x |
| 60.000 | Ước lượng: Merge 55.416,1; Count 26.929,8 | 56,25x | Đo trực tiếp: Merge 19,527; Count 12,807 | Merge: 10,13x; Count: 8,84x |

**Cách tính ước lượng AI tại 60.000:**

Dựa trên xu hướng O(n²) từ mốc 8.000:

`Thời gian ước lượng = Thời gian tại 8.000 × (60.000 / 8.000)²`

Hệ số tăng là 56,25 lần.

**Nhận xét:**

- Khi số mã tăng gấp đôi, thời gian mã AI tăng gần 4 lần.
- Điều này phù hợp với độ phức tạp O(n²), không phải O(n).
- Sau khi sửa, thời gian tăng gần tuyến tính.
- Với 60.000 mã mỗi danh sách, cả hai hàm sau sửa đều chạy dưới 2 giây trong môi trường đo.

*Lưu ý: Thời gian có thể thay đổi tùy cấu hình máy tính và phiên bản Python.*

## 4. Đánh giá lời giải thích của AI

### Nhận định 1

"Toán tử `in` của Python được tối ưu sẵn nên tra rất nhanh."

**Đánh giá: Sai hoặc thiếu điều kiện.**

Phép `in` trên list vẫn phải tìm kiếm tuần tự, có độ phức tạp O(n). Phép `in` trên set mới có thời gian trung bình O(1).

### Nhận định 2

"Mỗi hàm chỉ có một vòng lặp, vì vậy độ phức tạp là O(n)."

**Đánh giá: Sai.**

Bên trong vòng lặp có phép tìm kiếm trên list, mỗi lần có thể tốn O(n). Vì vậy tổng thể có thể là O(n²).

Không thể chỉ nhìn số vòng lặp để kết luận độ phức tạp.

### Nhận định 3

"Mã khách do hệ thống sinh nên luôn đúng định dạng, không cần xử lý thêm."

**Đánh giá: Sai với bối cảnh đề bài.**

Dữ liệu được sao chép từ Excel nên có thể chứa khoảng trắng và chữ thường. Cần chuẩn hóa mã trước khi so sánh.

### Vì sao ba test ban đầu đều xanh?

Ba test ban đầu chỉ kiểm tra:

- Gộp danh sách cơ bản.
- Đếm khách chung cơ bản.
- Danh sách rỗng.

Chúng không có mã khác kiểu chữ hoặc khoảng trắng, không có mã chung bị lặp trong danh sách thứ nhất và dữ liệu quá nhỏ để phát hiện lỗi hiệu năng.

Do đó, ba test xanh chỉ chứng minh mã đúng với các trường hợp đã kiểm tra, không chứng minh mã đúng với mọi dữ liệu thực tế.

## 5. Nhật ký giữ – sửa – loại bỏ

| Phần mã | Giữ / Sửa / Bỏ | Lý do |
|---|---|---|
| Tên hàm `merge_guests(first, second)` | Giữ | Đảm bảo tương thích với chương trình gọi hàm và test. |
| Tên hàm `count_shared(first, second)` | Giữ | Không thay đổi giao diện hàm. |
| Hàm `summary` và chuỗi kết quả | Giữ nguyên | Đề yêu cầu không thay đổi chuỗi của summary. |
| List `result` | Giữ | Giúp lưu kết quả theo đúng thứ tự xuất hiện đầu tiên. |
| Biểu thức `first + second` | Bỏ | Không cần tạo list trung gian, có thể duyệt lần lượt hai list. |
| `code not in result` | Sửa | Thay bằng `normalized not in seen`, set tra cứu trung bình O(1). |
| `code in second` | Sửa | Thay bằng `normalized in second_seen`, tránh tìm kiếm tuần tự trên list. |
| Biến `count` | Giữ | Vẫn cần để trả về số khách chung. |
| Hàm phụ `_normalize` | Thêm | Chuẩn hóa khoảng trắng và chữ hoa/thường thống nhất. |
| Tập `seen` | Thêm | Ghi nhớ mã đã xuất hiện, giúp loại bỏ mã trùng nhanh. |
| Tập `second_seen` | Thêm | Lưu mã duy nhất của đại lý thứ hai để tra cứu nhanh. |
| Tập `first_seen` | Thêm | Ngăn việc đếm một khách chung nhiều lần. |

## Kết luận

Mã AI ban đầu có hai lỗi kết quả và một lỗi hiệu năng:

1. Không chuẩn hóa mã khách.
2. Đếm một khách chung nhiều lần.
3. Sử dụng phép tìm kiếm trên list trong vòng lặp, dẫn đến độ phức tạp O(n²).

Sau khi sửa bằng cách chuẩn hóa mã và sử dụng set, hai hàm giữ đúng thứ tự gộp, đếm mỗi khách chung một lần, không thay đổi list đầu vào và đạt yêu cầu dưới 2 giây với 60.000 mã mỗi danh sách trong môi trường đo.

Ba test ban đầu của AI vẫn cần được giữ để đảm bảo không làm hỏng chức năng cơ bản.
