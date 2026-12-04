# Phân tích và thiết kế: mã vận đơn J&T

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 (2 mục phụ) | - Cách chọn: `str` (`"1"` hoặc `"2"`)<br>- Mục `1`: mã vận đơn `str` (có thể thường, có dấu cách/gạch ngang)<br>- Mục `2`: 9 chữ số đầu `str` | - Mục `1`: `Mã <MÃ> hợp lệ.` hoặc `Mã <MÃ> sai chữ số kiểm tra.`<br>- Mục `2`: `Mã đầy đủ: JT<10 chữ số>` | - Mã sai dạng: `Lỗi: Mã vận đơn phải gồm JT và 10 chữ số`<br>- Phần thân không đủ/không đúng 9 chữ số: `Lỗi: Cần đúng 9 chữ số`<br>- Menu phụ sai: `Lựa chọn không hợp lệ.` |
| 2 (Nhận đơn) | - Mã vận đơn: `str`<br>- Người nhận: `str` | Thêm vào cuối danh sách và in `Đã nhận <MÃ> cho <tên>. Có <n> đơn.` | - Sai dạng: `Lỗi: Mã vận đơn phải gồm JT và 10 chữ số`<br>- Sai Luhn: `Lỗi: Mã vận đơn sai chữ số kiểm tra`<br>- Trùng mã: `Lỗi: Mã <MÃ> đã được nhận`<br>- Tên trống: `Lỗi: Người nhận không được để trống`<br>*(Danh sách giữ nguyên khi có lỗi)* |
| 3 (Lô mã) | Chuỗi các mã cách nhau bởi dấu phẩy (`str`) | `Hợp lệ <a>/<n> mã.` và dòng `Mã sai: ...` (giữ đúng thứ tự) nếu có mã sai | - Lô rỗng: `Hợp lệ 0/0 mã.` (không in dòng `Mã sai`)<br>- Lô không có mã sai: chỉ in `Hợp lệ <n>/<n> mã.`, không in dòng `Mã sai` |
| 4 (Xem đơn) | Không cần nhập thêm | In từng đơn đánh số từ 1: `<i>. <MÃ> \| <Người nhận>` | Danh sách rỗng thì không in dòng nào, không lỗi |
| 5 & Menu chính | Lựa chọn: `str` (`"1"`..`"5"`) | Chọn `5`: in `Đã đóng ca nhận hàng. Tạm biệt!` và thoát | Menu chính sai: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

```text
1. Khởi tạo parcels = make_parcels() (bản sao 3 đơn mẫu).
2. Lặp vô hạn:
   a. Gọi show_menu() in menu chính (1..5).
   b. Đọc lựa chọn choice.
   c. Nếu choice == "1": gọi check_menu():
        - Chọn 1: đọc mã, gọi normalize (lỗi in "Lỗi: ..."), kiểm tra is_valid và in kết quả.
        - Chọn 2: đọc 9 chữ số đầu, gọi check_digit (lỗi in "Lỗi: ..."), in "Mã đầy đủ: JT<body+digit>".
        - Khác: in "Lựa chọn không hợp lệ."
   d. Nếu choice == "2": đọc mã và tên người nhận; gọi receive(parcels, code, name) trong try/except ValueError.
        - Hợp lệ: in "Đã nhận <MÃ> cho <tên>. Có <n> đơn."
        - Lỗi: in "Lỗi: <thông báo>", danh sách giữ nguyên.
   e. Nếu choice == "3": đọc chuỗi lô mã, tách theo dấu phẩy (rỗng -> list rỗng), gọi invalid_codes(batch), in "Hợp lệ <a>/<n> mã."; nếu có mã sai thì in thêm "Mã sai: ...".
   f. Nếu choice == "4": duyệt parcels đánh số từ 1 và in "<i>. <MÃ> | <Người nhận>".
   g. Nếu choice == "5": in "Đã đóng ca nhận hàng. Tạm biệt!" và thoát vòng lặp.
   h. Ngược lại: in "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."
```

## 3. Ba hàm đệ quy

| Hàm | Trường hợp cơ sở | Bước đệ quy | Vì sao dừng |
|---|---|---|---|
| `clean` | `text == ""` -> trả về `""`. | Xét `text[0]`: nếu là dấu cách `' '` hoặc gạch ngang `'-'` thì bỏ qua và trả về `clean(text[1:])`; ngược lại trả về `text[0].upper() + clean(text[1:])`. | Mỗi lời gọi cắt bớt 1 ký tự đầu nên độ dài chuỗi giảm đúng 1 mỗi bước và chắc chắn về 0. |
| `luhn_sum` | `digits == ""` -> trả về `0`. | Lấy chữ số cuối `d = int(digits[-1])`; nếu `double` đúng thì nhân đôi (lớn hơn 9 thì trừ 9), ngược lại giữ nguyên `d`; cộng với `luhn_sum(digits[:-1], not double)`. | Mỗi lời gọi cắt bớt 1 chữ số cuối nên độ dài `digits` giảm đúng 1 mỗi bước và chắc chắn về 0. |
| `invalid_codes` | `codes == []` -> trả về `[]`. | Xét phần tử đầu `codes[0].strip()`, gọi đệ quy `rest = invalid_codes(codes[1:])`; nếu phần tử đầu sai dạng hoặc sai Luhn thì trả về `[first_raw] + rest`, ngược lại trả về `rest`. | Mỗi lời gọi cắt bớt 1 phần tử đầu nên số phần tử của `codes` giảm đúng 1 mỗi bước và chắc chắn về 0. |

**Chạy tay `luhn_sum("8402193752", False)`:**

| Tầng | Chữ số | Gấp đôi? | Giá trị cộng |
|---|---|---|---|
| 1 | `2` | Không (`False`) | `2` |
| 2 | `5` | Có (`True`) | `5 * 2 = 10 > 9` -> `10 - 9 = 1` |
| 3 | `7` | Không (`False`) | `7` |
| 4 | `3` | Có (`True`) | `3 * 2 = 6` |
| 5 | `9` | Không (`False`) | `9` |
| 6 | `1` | Có (`True`) | `1 * 2 = 2` |
| 7 | `2` | Không (`False`) | `2` |
| 8 | `0` | Có (`True`) | `0 * 2 = 0` |
| 9 | `4` | Không (`False`) | `4` |
| 10 | `8` | Có (`True`) | `8 * 2 = 16 > 9` -> `16 - 9 = 7` |
| 11 | `""` (cơ sở) | Không (`False`) | `0` |

Tổng Luhn = `2 + 1 + 7 + 6 + 9 + 2 + 2 + 0 + 4 + 7 + 0 = 40`. Vì `40 % 10 == 0`, mã `JT8402193752` hợp lệ.

## 4. Chi phí chép chuỗi khi cắt `text[1:]`

- Chuỗi trong Python là bất biến (immutable), nên mỗi lần cắt `text[1:]` đều tạo một chuỗi mới và sao chép toàn bộ ký tự còn lại.
- Khi `clean` một chuỗi dài `n` ký tự:
  - Lời gọi thứ 1 cắt `text[1:]` chép `n - 1` ký tự.
  - Lời gọi thứ 2 chép `n - 2` ký tự.
  - ...
  - Lời gọi thứ `n` chép `0` ký tự.
- **Tổng số ký tự phải chép cho thao tác cắt:**
  $$(n - 1) + (n - 2) + \dots + 1 + 0 = \frac{n(n - 1)}{2}$$
  *(Ngoài ra, phép nối chuỗi `first_char.upper() + rest_cleaned` khi quay lên cũng chép thêm tối đa cỡ $\frac{n(n+1)}{2}$ ký tự.)*
- **Độ phức tạp:** Thời gian **$O(n^2)$**, bộ nhớ phụ **$O(n)$** (hoặc $O(n^2)$ tổng bộ nhớ cấp phát trung gian qua các tầng stack). Với mã vận đơn ngắn (~12–20 ký tự) chi phí này rất nhỏ, nhưng với chuỗi dài hàng nghìn ký tự sẽ chậm và tốn bộ nhớ.
