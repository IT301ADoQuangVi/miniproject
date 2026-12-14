# PHÂN TÍCH CẤU TRÚC DỮ LIỆU VÀ ĐỘ PHỨC TẠP

## 1. LinkedQueue

Queue dùng danh sách liên kết đơn với hai tham chiếu `head` và `tail`, cùng biến `_size`.

| Thao tác | Độ phức tạp | Giải thích |
|---|---:|---|
| enqueue | O(1) | Nối node mới tại tail |
| dequeue | O(1) | Bỏ node đầu |
| peek | O(1) | Đọc head |
| size | O(1) | Trả về biến _size |
| roi_hang | O(n) | Có thể phải duyệt toàn bộ danh sách |

## 2. LinkedStack

Stack dùng `head` làm đỉnh. Push và pop đều thao tác tại đầu danh sách nên O(1). Peek và size cũng O(1).

## 3. Lịch sạc Undo/Redo

Danh sách lịch dùng Python list để giữ thứ tự hiển thị. Hai LinkedStack lưu lịch sử thao tác và thao tác có thể làm lại. Push/pop lịch sử O(1); tìm vị trí biển số và xóa/chèn trong list O(n).

## 4. Hàng đợi trạm sạc

Hai LinkedQueue tách xe ưu tiên và xe thường. Gọi xe thông thường O(1), kiểm tra biển số trùng O(n). Bộ đếm lượt ưu tiên liên tiếp bảo đảm sau tối đa ba xe ưu tiên sẽ phục vụ một xe thường nếu hàng thường không rỗng.

## 5. Tính tiền điện

Hàm đệ quy xử lý từng bậc giá. Với bậc giá cố định k, thời gian O(k), độ sâu đệ quy O(k). Không dùng vòng lặp trong hàm tính tiền.

## 6. Benchmark

Benchmark đo thời gian một lần lấy phần tử đầu trên cấu trúc đã tạo sẵn. List pop(0) phải dịch chuyển các phần tử còn lại, O(n). LinkedQueue dequeue và deque popleft đều O(1). Kết quả thực tế phụ thuộc phần cứng và tải hệ thống.

## 7. Lọc phiên đã hoàn tất

`bo_phien_xong` tạo danh sách mới, giữ thứ tự các phiên chưa hoàn tất và không sửa danh sách đầu vào. Thời gian O(n), bộ nhớ phụ O(n).
