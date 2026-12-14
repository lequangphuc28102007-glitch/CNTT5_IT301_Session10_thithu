# Nhật ký phản biện mã AI — IT301 Session 10

## 1. Bảng quyết định giữ – sửa – loại bỏ

| Hàm | Quyết định | Lỗi / rủi ro phát hiện | Cách xử lý |
|---|---|---|---|
| `note(room, text)` | Sửa (hoặc Giữ nếu bản gốc đã dùng `room.log.append(text)`) | Nhật ký đầy dễ bị đảo thứ tự cũ–mới hoặc mất `maxlen` nếu gán lại `room.log` | Dùng trực tiếp `room.log.append(text)` để giữ `deque(maxlen=log_size)` và thứ tự cũ (trái) -> mới (phải) |
| `peek_next(room)` | Sửa | Hàng chờ rỗng có thể lỗi `IndexError`, hoặc dùng `popleft()` làm mất người đứng đầu | Trả `None` khi `not room.waiting`, ngược lại đọc `room.waiting[0]` |
| `move_all_to_backup(room)` | Sửa | Khi `n` lớn, lấy đầu bằng `list.pop(0)` hoặc `remove` đẩy thời gian lên $O(n^2)$ | Rút lần lượt bằng `room.waiting.popleft()` để đạt tổng $O(n)$ |
| `waiting_position(room, code)` | Sửa / Giữ | Kiểm tra đếm từ `1` (không phải `0`) và trả `None` khi không tìm thấy | Duyệt `enumerate(room.waiting, start=1)` |

## 2. Số đo thời gian `move_all_to_backup` (`python test_ai_phong_thi.py`)

| `n` | Trước khi sửa (giây) | Sau khi sửa (giây) |
|---:|---:|---:|
| 25 000 | `<điền số đo>` | `<điền số đo>` |
| 50 000 | `<điền số đo>` | `<điền số đo>` |
| 100 000 | `<điền số đo>` | `<điền số đo>` |

Khi `n` tăng gấp đôi (25 000 -> 50 000 -> 100 000), thuật toán $O(n^2)$ thường tăng khoảng 4 lần mỗi bước, còn bản dùng `deque.popleft()` tăng gần tuyến tính khoảng 2 lần mỗi bước.

## 3. Ghi chép sử dụng AI (Phần C, AI-2)

- Câu lệnh đã gửi: nhờ gợi ý test biên cho hàng chờ rỗng, nhật ký đầy, hàng chờ dài và đoạn đo `timeit` gộp thẳng trong `test_ai_phong_thi.py` để không tạo thêm tệp.
- Chỗ không đồng ý và tự chỉnh: kiểm tra chặt thứ tự `list(room.log)` từ cũ đến mới thay vì chỉ kiểm tra phần tử có mặt, và đối chiếu trực tiếp tên khóa `ANSWERS` cùng thân hàm gốc trong `starter/`.