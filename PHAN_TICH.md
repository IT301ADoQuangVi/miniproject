# PHÂN TÍCH CẤU TRÚC DỮ LIỆU VÀ ĐỘ PHỨC TẠP

## LinkedQueue
Queue dùng danh sách liên kết đơn với `head`, `tail` và `_size`. Enqueue, dequeue, peek và size đều O(1). Xóa một giá trị bất kỳ phải duyệt danh sách nên O(n).

## LinkedStack
Stack dùng `head` làm đỉnh. Push, pop, peek, size và clear đều O(1).

## Lịch sạc Undo/Redo
Danh sách lịch giữ thứ tự hiển thị. Hai LinkedStack lưu thao tác đã làm và thao tác có thể làm lại. Thao tác push/pop lịch sử O(1); tìm, chèn hoặc xóa biển số trong list O(n).

## Hàng đợi trạm sạc
Hai LinkedQueue tách xe ưu tiên và xe thường. Gọi xe O(1), kiểm tra biển số trùng O(n). Sau tối đa ba xe ưu tiên liên tiếp, một xe thường được gọi nếu hàng thường không rỗng.

## Tính tiền điện
Hàm đệ quy xử lý từng bậc giá, không dùng vòng lặp. Với k bậc giá, thời gian O(k), độ sâu đệ quy O(k).

## Benchmark
List pop(0) cần dịch chuyển các phần tử còn lại nên O(n). LinkedQueue dequeue và deque popleft O(1). Benchmark tạo sẵn cấu trúc trước khi đo thao tác lấy đầu.

## Lọc phiên hoàn tất
`bo_phien_xong` tạo danh sách mới, giữ thứ tự và không sửa dữ liệu đầu vào. Thời gian O(n), bộ nhớ phụ O(n).
