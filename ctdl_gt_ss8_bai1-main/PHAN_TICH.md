# Phân tích lỗi: tính năng "Phát ngay"

## 1. Vì sao số bài thành 5 sau lần gọi đầu? Thiếu dòng lệnh nào?

Trong mã nguồn ban đầu của `play_now(playlist, "ZM003")`, hàm tìm được node `ZM003` và gỡ node đó khỏi chuỗi liên kết bằng `prev.next = prev.next.next`, nhưng **không giảm `playlist.size`**. Sau đó hàm lại gọi `playlist.add_first("ZM003")` để tạo một node mới chèn vào đầu danh sách, khiến `playlist.size` tăng thêm `1` (từ `4` lên `5` dù thực tế danh sách chỉ có `4` node).

- Nếu giữ cách `add_first(code)`: thiếu dòng `playlist.size -= 1` khi gỡ node cũ.
- Tốt hơn (như bản đã sửa): không tạo node mới qua `add_first`, mà nối lại trực tiếp chính `target` đã gỡ lên đầu (`target.next = playlist.head; playlist.head = target`), khi đó tổng số node không đổi nên `size` giữ nguyên là `4`.

## 2. Lần gọi thứ hai: tail trỏ tới node nào sau khi gỡ? Lệnh cần thêm

Ở lần gọi thứ hai `play_now(playlist, "ZM004")`, `ZM004` đang nằm ở cuối danh sách nên `playlist.tail` trỏ tới node `ZM004` này. Khi câu lệnh `prev.next = prev.next.next` (với `prev` là `ZM002`) thực hiện xong, node `ZM004` bị tách khỏi chuỗi chính (`ZM002.next = None`), nhưng **`playlist.tail` vẫn trỏ tới node `ZM004` cũ vừa bị gỡ**.

Lệnh cần thêm khi node bị gỡ là node cuối (`target is playlist.tail`):
```python
if target is playlist.tail:
    playlist.tail = prev
```

## 3. Lần gọi thứ ba: vì sao có hai bài ZM004?

Sau lần gọi thứ hai, `ZM004` đã nằm ngay ở đầu danh sách (`playlist.head`). Ở lần gọi thứ ba `play_now(playlist, "ZM004")`, vòng lặp `while` khởi tạo `prev = playlist.head` và chỉ kiểm tra từ `prev.next` trở đi (`if prev.next.value == code`), nên **bỏ qua phần tử đầu `head`**. Vì không tìm thấy ở phần đuôi nên không có node nào bị gỡ, rồi hàm vẫn chạy xuống `playlist.add_first("ZM004")`, chèn thêm một node `ZM004` thứ hai lên đầu.

## 4. Lần gọi với ZM999: vì sao bài vẫn được thêm và hàm trả True?

Khi gọi `play_now(playlist, "ZM999")`, `"ZM999"` không tồn tại trong danh sách nên vòng `while` duyệt đến hết mà không gặp `break`. Tuy nhiên hàm **không có biến cờ hay nhánh kiểm tra kết quả tìm kiếm**, nên sau vòng lặp vẫn thực hiện vô điều kiện `playlist.add_first("ZM999")` và `return True` (lẽ ra phải giữ nguyên danh sách và `return False`).

## 5. Vì sao ZM005 không xuất hiện?

Do ở lần gọi thứ hai `playlist.tail` vẫn còn trỏ tới node `ZM004` cũ đã bị tách khỏi danh sách chính (trong khi chuỗi chính kết thúc ở `ZM002` với `ZM002.next = None`), lệnh `playlist.add_last("ZM005")` gắn `ZM005` vào sau node `ZM004` mồ côi đó (`ZM004_cũ.next = ZM005`, `tail = ZM005`). Phương thức `to_text()` duyệt từ `playlist.head` đến `ZM002` thì gặp `None` và dừng lại, nên `ZM005` không xuất hiện trong `to_text()`.

## 6. Vì sao danh sách rỗng báo AttributeError?

Khi `playlist` mới tạo chưa có bài nào, `playlist.head` bằng `None`. Dòng `prev = playlist.head` gán `prev = None`, sau đó điều kiện vòng lặp `while prev.next is not None:` truy cập `.next` trên `None`, gây lỗi `AttributeError: 'NoneType' object has no attribute 'next'`.

## 7. Các trường hợp play_now phải kiểm tra và giá trị trả về

| Trường hợp | Việc cần làm | Trả về |
| --- | --- | --- |
| Danh sách rỗng | Kiểm tra `playlist.head is None`, không sửa gì | `False` |
| Bài đã ở đầu | Kiểm tra `playlist.head.value == code`, giữ nguyên danh sách | `True` |
| Bài ở giữa | Gỡ `target = prev.next` bằng `prev.next = target.next`, đưa `target` lên `head` (`target.next = playlist.head; playlist.head = target`), không đổi `size` và `tail` | `True` |
| Bài ở cuối | Gỡ `target` ở cuối, cập nhật `playlist.tail = prev`, rồi đưa `target` lên `head`, giữ nguyên `size` | `True` |
| Không có bài | Duyệt hết `prev.next` không thấy `code`, không sửa danh sách | `False` |

## 8. Big-O thời gian của play_now và lý do

- **Thời gian:** $O(n)$ (với $n$ là số bài trong `playlist`), vì trong trường hợp xấu nhất (bài cần phát nằm ở cuối danh sách hoặc không có trong danh sách), hàm phải duyệt tuần tự từ `head` qua tối đa $n - 1$ liên kết `next` để tìm `prev` đứng ngay trước bài đó; trường hợp tốt nhất (danh sách rỗng hoặc bài đã ở `head`) là $O(1)$.
- **Bộ nhớ phụ:** $O(1)$ vì chỉ dùng một vài con trỏ tạm (`prev`, `target`) và chuyển chính node có sẵn lên đầu.
