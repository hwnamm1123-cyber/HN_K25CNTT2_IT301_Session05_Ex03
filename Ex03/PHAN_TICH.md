# Phân tích và thiết kế: mã vận đơn J&T

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
| :--- | :--- | :--- | :--- |
| Chức năng 1a — Kiểm tra 1 mã | Lựa chọn phụ `1` (`str`), mã vận đơn (`str`) | `Mã <mã> hợp lệ.` hoặc `Mã <mã> sai chữ số kiểm tra.` | - Mã thường/thừa dấu cách/gạch ngang: làm sạch rồi kiểm tra bình thường.<br>- Sai dạng: `Lỗi: Mã vận đơn phải gồm JT và 10 chữ số`<br>- Đúng dạng nhưng sai chữ số cuối: `Mã <mã> sai chữ số kiểm tra.`<br>- Menu phụ sai: `Lựa chọn không hợp lệ.` |
| Chức năng 1b — Tính chữ số kiểm tra | Lựa chọn phụ `2` (`str`), 9 chữ số đầu (`str`) | `Mã đầy đủ: JT<10 chữ số>` | - Chuỗi 9 chữ số không hợp lệ (không đủ 9 chữ số hoặc chứa ký tự không phải số): `Lỗi: Phải nhập đúng 9 chữ số đầu`<br>- Menu phụ sai: `Lựa chọn không hợp lệ.` |
| Chức năng 2 — Nhận đơn | Mã vận đơn (`str`), tên người nhận (`str`) | `Đã nhận đơn <MÃ> cho <tên>.` | - Sai dạng: `Lỗi: Mã vận đơn phải gồm JT và 10 chữ số`<br>- Sai chữ số kiểm tra: `Lỗi: Mã vận đơn sai chữ số kiểm tra`<br>- Mã trùng: `Lỗi: Mã <MÃ> đã được nhận`<br>- Người nhận trống: `Lỗi: Người nhận không được để trống` |
| Chức năng 3 — Kiểm tra lô mã đối tác | Chuỗi các mã cách nhau bởi dấu phẩy (`str`) | `Hợp lệ <a>/<n> mã.` (và `Mã sai: ...` nếu có mã sai) | - Lô rỗng: `Hợp lệ 0/0 mã.` (không in `Mã sai:`)<br>- Không có mã sai: chỉ in `Hợp lệ <n>/<n> mã.`, không in dòng `Mã sai:` |
| Chức năng 4 — Xem đơn đã nhận | Không nhập thêm (`str` từ menu) | Danh sách các đơn đã nhận (mã và người nhận) | - Danh sách rỗng: thông báo chưa có đơn nào được nhận |
| Chức năng 5 — Thoát | Lựa chọn `5` (`str`) | Dừng vòng lặp menu và thoát chương trình | - Chọn sai menu chính: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

1. Khởi tạo danh sách đơn đã nhận từ `make_parcels()`.
2. Vào vòng lặp menu chính (`main()`):
   - In menu và đọc lựa chọn.
   - Nếu chọn `5`: thoát chương trình.
   - Nếu chọn `1`: vào `check_menu()`, đọc lựa chọn phụ (`1` hoặc `2`). Nếu không phải `1` hoặc `2` thì in `Lựa chọn không hợp lệ.`; chọn `1` thì nhập mã, chuẩn hóa/kiểm tra và in kết quả; chọn `2` thì nhập 9 chữ số đầu, tính chữ số kiểm tra và in `Mã đầy đủ: JT...`.
   - Nếu chọn `2`: nhập mã và tên người nhận, gọi `receive(...)`, nếu thành công thì in thông báo nhận đơn, nếu gặp lỗi `ValueError` thì in `Lỗi: <thông báo>` và giữ nguyên danh sách.
   - Nếu chọn `3`: nhập chuỗi mã cách nhau bởi dấu phẩy, tách thành list các mã (đệ quy, không vòng lặp), gọi `invalid_codes(...)` để lọc mã sai giữ nguyên thứ tự và đếm số mã hợp lệ, in `Hợp lệ <a>/<n> mã.` và (nếu có mã sai) in `Mã sai: <ds>`.
   - Nếu chọn `4`: duyệt đệ quy qua danh sách đơn đã nhận để in từng đơn.
   - Nếu lựa chọn chính không hợp lệ: in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.`.

## 3. Ba hàm đệ quy

| Hàm | Trường hợp cơ sở | Bước đệ quy | Vì sao dừng |
| :--- | :--- | :--- | :--- |
| `clean` | Chuỗi rỗng `""`: trả về `""`. | Xét ký tự đầu `ch = text[0]`: bỏ qua nếu là `" "` hoặc `"-"`, đổi hoa nếu là chữ cái, rồi ghép với `clean(text[1:])`. | Mỗi lần gọi cắt bỏ `1` ký tự đầu (`text[1:]`), độ dài chuỗi giảm dần về `0` sau hữu hạn bước. |
| `luhn_sum` | Chuỗi rỗng `""`: trả về `0`. | Xét ký tự cuối `last = int(digits[-1])` và phần đầu `rest = digits[:-1]`; nếu `double` đúng thì nhân đôi (trừ `9` nếu `> 9`), cộng với `luhn_sum(rest, not double)`. | Mỗi lần gọi bỏ bớt `1` ký tự cuối (`digits[:-1]`), độ dài chuỗi giảm dần về `0`. |
| `invalid_codes` | Danh sách rỗng `[]`: trả về `[]`. | Lấy phần tử đầu `head = codes[0].strip()`; kiểm tra xem `head` có hợp lệ không, nếu sai thì giữ lại ở đầu kết quả ghép với `invalid_codes(codes[1:])`, ngược lại lấy `invalid_codes(codes[1:])`. | Mỗi lần gọi cắt bỏ `1` phần tử đầu (`codes[1:]`), kích thước list giảm dần về `0`. |

Chạy tay `luhn_sum("8402193752", False)`:

| Tầng | Chữ số | Gấp đôi? | Giá trị cộng |
| :--- | :--- | :--- | :--- |
| 1 | `'2'` | `False` | `2` |
| 2 | `'5'` | `True` | `5 * 2 = 10 -> 10 - 9 = 1` |
| 3 | `'7'` | `False` | `7` |
| 4 | `'3'` | `True` | `3 * 2 = 6` |
| 5 | `'9'` | `False` | `9` |
| 6 | `'1'` | `True` | `1 * 2 = 2` |
| 7 | `'2'` | `False` | `2` |
| 8 | `'0'` | `True` | `0 * 2 = 0` |
| 9 | `'4'` | `False` | `4` |
| 10 | `'8'` | `True` | `8 * 2 = 16 -> 16 - 9 = 7` |
| Cơ sở (`""`) | — | — | `0` |

Tổng cộng: `2 + 1 + 7 + 6 + 9 + 2 + 2 + 0 + 4 + 7 = 40` (chia hết cho `10`).

## 4. Chi phí chép chuỗi khi cắt text[1:]

- Với chuỗi có độ dài $n$, mỗi lần gọi `text[1:]` tạo một chuỗi mới gồm $n - 1, n - 2, \dots, 1$ ký tự.
- Tổng số ký tự phải sao chép là:
  $$1 + 2 + \dots + (n - 1) = \frac{n(n - 1)}{2}$$
- Độ phức tạp thời gian/sao chép theo $n$ là $O(n^2)$ (cụ thể $\Theta(n^2)$).