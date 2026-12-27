# Phân tích và thiết kế: lịch suất chiếu CGV

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| `check_criterion(text)` | `text` (`str`) | Chuỗi `"1"`, `"2"` hoặc `"3"` đã bỏ khoảng trắng | `ValueError("Tiêu chí phải là 1, 2 hoặc 3")` |
| `sort_shows(shows, criterion)` | `shows` (`list`), `criterion` (`str`) | List MỚI đã xếp bằng `sorted` với khóa tuple; không sửa `shows` | Sai tiêu chí -> `ValueError("Tiêu chí phải là 1, 2 hoặc 3")`; không dùng `reverse` hay `sort()` |
| `find_show(shows, code)` | `shows` (`list`), `code` (`str`) | Phần tử suất `[mã, phim, giờ, phòng, ghế]` | `ValueError("Không có suất <mã>")` |
| `book(shows, code, seats_text)` | `shows` (`list`), `code` (`str`), `seats_text` (`str`) | Tuple `(mã, ghế_còn_lại)` và trừ ghế trên `shows` | Không có suất -> `Không có suất <mã>`; hết vé -> `Suất <mã> đã hết vé`; sai số vé -> `Số vé phải từ 1 đến <ghế trống>` |
| `still_open(shows)` | `shows` (`list`) | List MỚI các suất có `ghế > 0`, xếp theo tiêu chí `"1"` | Suất về `0` ghế bị loại khỏi danh sách |
| `main()` | Lựa chọn menu `1`–`4`, tiêu chí `1`–`3`, mã suất, số vé | In danh sách suất, `Đã đặt vé suất <mã>, còn <n> ghế`, `Tạm biệt!` | Lỗi nghiệp vụ in `Lỗi: <thông báo>`; menu sai in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.` |

## 2. Luồng chương trình

1. Khởi tạo `shows = make_shows()`.
2. Vòng lặp menu: gọi `show_menu()`, đọc `choice`.
3. `choice == "1"`: in menu phụ (1–3), đọc `criterion`, gọi `sort_shows(shows, criterion)` và `show_rows(rows)`; bắt `ValueError` in `Lỗi: <msg>`.
4. `choice == "2"`: đọc `code`, `seats_text`, gọi `book(shows, code, seats_text)` và in `Đã đặt vé suất <mã>, còn <n> ghế`; bắt `ValueError` in `Lỗi: <msg>`.
5. `choice == "3"`: gọi `still_open(shows)` và `show_rows(rows)`.
6. `choice == "4"`: in `Tạm biệt!` và thoát.
7. Khác: in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.`.

## 3. Khóa tuple của ba tiêu chí, chạy tay tiêu chí 2

Python so sánh hai tuple theo thứ tự từ điển (từ trái sang phải): so phần tử đầu trước, nếu bằng nhau mới so tiếp phần tử sau.

- Tiêu chí `"1"`: `(s[2], s[3])` — giờ tăng, cùng giờ phòng tăng.
- Tiêu chí `"2"`: `(-s[4], s[2], s[3])` — ghế giảm (đổi dấu `-s[4]`), cùng ghế giờ tăng, rồi phòng tăng.
- Tiêu chí `"3"`: `(s[1], s[2])` — tên phim A-Z, cùng phim giờ tăng.

Chạy tay tiêu chí `"2"` trên 6 suất mẫu:

| Suất | Khóa `(-ghế, giờ, phòng)` |
|---|---|
| `S02` | `(-120, "09:15", 1)` |
| `S05` | `(-80, "14:00", 2)` |
| `S03` | `(-42, "09:15", 2)` |
| `S06` | `(-42, "19:30", 1)` |
| `S01` | `(-42, "19:30", 3)` |
| `S04` | `(0, "21:50", 1)` |

Thứ tự kết quả: `S02`, `S05`, `S03`, `S06`, `S01`, `S04`.

## 4. Vì sao reverse=True sai

Khóa `(ghế trống, giờ, phòng)` kèm `reverse=True` đảo chiều **toàn bộ** các thành phần của tuple. Ở nhóm cùng `42` ghế (`S03` 09:15 P2, `S06` 19:30 P1, `S01` 19:30 P3), giờ bị đảo thành giảm dần (`19:30` trước `09:15`) và phòng cũng bị đảo (`P3` trước `P1`), cho kết quả sai: `S02, S05, S01, S06, S03, S04`.

## 5. Big-O, sorted và list.sort()

- `sort_shows`: thời gian $O(n \log n)$ (Timsort của `sorted`), bộ nhớ phụ $O(n)$ cho danh sách kết quả mới.
- `sorted(iterable, key=...)` trả về một `list` mới và không sửa `iterable` gốc; `list.sort()` sắp xếp tại chỗ (in-place) và trả về `None` để nhấn mạnh đối tượng bị sửa trực tiếp.
