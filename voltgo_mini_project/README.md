# VOLTGO STATION

Demo ôn tập IT301 Mini Project 01, viết bằng Python 3.10+.

## Chạy chương trình

Từ thư mục gốc repository:

```bash
cd voltgo_mini_project
python main.py
```

## Chạy kiểm thử

Cài pytest nếu máy chưa có:

```bash
python -m pip install pytest
python -m pytest -q
```

## Nội dung

- `ctdl.py`: hàng đợi và ngăn xếp danh sách liên kết đơn.
- `lich_sac.py`: lịch sạc, hoàn tác và làm lại.
- `tram_sac.py`: hàng đợi ưu tiên, FIFO và công bằng sau ba lượt ưu tiên.
- `tien_sac.py`: tính tiền điện lũy tiến bằng đệ quy.
- `do_hieu_nang.py`: so sánh list, LinkedQueue và deque.
- `ai_thong_ke.py`: thống kê và lọc phiên sạc.
- `test_cua_toi.py`: kiểm thử chức năng và trường hợp biên.

Đây là bản demo có AI hỗ trợ. FR-01 đến FR-04 của đề gốc yêu cầu không sử dụng AI, vì vậy cần tự triển khai lại các phần đó nếu mục tiêu là nộp bài đúng quy định.
