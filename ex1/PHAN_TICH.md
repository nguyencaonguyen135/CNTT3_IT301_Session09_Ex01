# Phân tích và thiết kế: hàng chờ Viettel Post

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 — Xem hàng chờ | Không có | In chuỗi liên kết từ đầu đến cuối và số khách hiện chờ. | Hàng trống hiển thị None và 0 khách. |
| 2 — Lấy số | Không có | Tăng bộ đếm issued, cấp VP + 3 chữ số và thêm khách vào cuối; báo số khách đứng trước. | Số đã cấp không giảm khi khách được gọi hoặc bỏ về, nên không cấp lại số cũ. |
| 3 — Gọi khách tiếp theo | Không có | Lấy khách ở head và mời tới quầy. | Hàng trống: Không còn khách trong hàng chờ. Phương thức nghiệp vụ phát IndexError với thông báo quy định. |
| 4 — Tra vị trí | Mã số thứ tự | In vị trí tính từ 1 và số khách phía trước. | Chuẩn hóa chữ hoa/khoảng trắng; mã sai dạng báo Số thứ tự phải có dạng VP và 3 chữ số; mã hợp lệ nhưng không có báo Không có số <mã> trong hàng chờ. |
| 5 — Khách bỏ về | Mã số thứ tự | Xóa khách khỏi hàng và báo số đã rời hàng. | Mã sai dạng hoặc không có trong hàng báo lỗi tương ứng; xóa tail phải lùi tail về node trước. |
| 6 — Thoát | Không có | Đóng vòng lặp và in lời chào. | Lựa chọn khác 1–6 báo Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6. |

## 2. Luồng chương trình

1. Tạo hàng mẫu bằng cách cấp liên tiếp VP001 đến VP004; issued bằng 4.
2. Lặp menu đến khi chọn 6. Xem hàng in chuỗi và count.
3. Lấy số tăng issued trước, định dạng mã mới, nối node vào tail; số khách phía trước bằng count trừ 1.
4. Gọi khách lấy node head; nếu hàng rỗng thì bắt IndexError, in thông báo và tiếp tục.
5. Tra vị trí/khách bỏ về: chuẩn hóa mã, tìm hoặc xóa node; lỗi dữ liệu và không tìm thấy được báo, không làm dừng menu.

## 3. Sơ đồ head, tail sau từng thao tác

Ban đầu:

```text
VP001 -> VP002 -> VP003 -> VP004 -> None
issued = 4
```

Sau khi gọi VP001:

```text
VP002 -> VP003 -> VP004 -> None
issued = 4
```

Sau đó lấy số mới VP005:

```text
VP002 -> VP003 -> VP004 -> VP005 -> None
issued = 5
```

Khách cuối VP005 bỏ về: nối VP004.next tới None rồi dời tail về VP004. issued vẫn là 5:

```text
VP002 -> VP003 -> VP004 -> None
issued = 5
```

## 4. Trường hợp biên

| Phương thức | Trường hợp | Trước | Sau / kết quả |
|---|---|---|---|
| remove_first | Rỗng | head=None, tail=None | Ném IndexError(EMPTY_MESSAGE), không đổi hàng. |
| remove_first | Một node | head và tail cùng node A | Trả A; head=None, tail=None. |
| remove_first | Nhiều node | A -> B -> None | Trả A; head=B, tail không đổi. |
| remove | Rỗng | head=None, tail=None | Trả False, không đổi hàng. |
| remove | Một node, khớp | head=tail=A | Trả True; head=None, tail=None. |
| remove | Trúng head | A -> B -> C | Trả True; head=B, tail=C. |
| remove | Trúng tail | A -> B -> C | Trả True; B.next=None, tail=B. |
| remove | Trúng giữa | A -> B -> C | Trả True; A.next=C, head/tail giữ đúng. |
| remove | Không có | A -> B | Trả False, không đổi hàng. |

## 5. Big-O

| Phương thức | Big-O | Lý do |
|---|---|---|
| add_last | O(1) | Chỉ nối node qua tail và cập nhật tail. |
| remove_first | O(1) | Chỉ đọc head và dịch con trỏ head; có thể cập nhật tail khi rỗng. |
| count | O(n) | Duyệt toàn bộ n node. |
| find | O(n) | Tìm tuần tự; trường hợp xấu nhất thăm n node. |
| remove | O(n) | Có thể phải duyệt đến cuối để tìm node và node đứng trước tail. |
| take_ticket | O(1) | Tăng bộ đếm, định dạng mã cố định 3 chữ số và gọi add_last. |
| call_next | O(1) | Gọi remove_first. |
| position | O(n) | Chuẩn hóa mã rồi tìm tuần tự. |
| leave | O(n) | Chuẩn hóa mã rồi tìm/xóa node. |
