# Phân tích và thiết kế: tốc độ bốc dỡ Gemadept

## 1. Input / Output

| Chức năng | Dữ liệu nhập | Kết quả khi hợp lệ | Trường hợp lỗi |
|---|---|---|---|
| 1. Xem hàng chờ | Không có | In từng mã tàu và số container theo thứ tự cập bến | Không có hàng chờ trong dữ liệu hiện tại |
| 2. Thêm tàu | Mã tàu và số container dạng văn bản | Chuẩn hóa mã thành chữ hoa, thêm cuối hàng chờ, in `Đã thêm <mã>` | Mã sai mẫu, mã trùng, hoặc số container không phải số nguyên từ 1 đến 5000 |
| 3. Chọn giải pháp | `1` hoặc `2` | Đổi thuật toán đang dùng; ban đầu là giải pháp 2 | Báo `Giải pháp phải là 1 hoặc 2`; giữ nguyên giải pháp trước đó |
| 4. Tìm tốc độ | Số giờ cho phép từ 1 đến 10000 | In giờ cần cho từng tàu, tốc độ nhỏ nhất, tổng giờ và số lần kiểm tra | Sai định dạng giờ; ít giờ hơn số tàu; hoặc hàng chờ rỗng |
| 5. Đo | Không có; cỡ dữ liệu 100, 200, 400 | In thời gian hai thuật toán và số lần kiểm tra | Không có đầu vào do người dùng cần xác thực |
| 6. Thoát | Không có | In `Tạm biệt!` và kết thúc | — |

Các bẫy dữ liệu được xử lý ở đúng nơi nhận dữ liệu: tốc độ tìm được phải là nhỏ nhất (tốc độ đó kịp nhưng tốc độ thấp hơn không kịp); nếu số giờ bằng số tàu thì tốc độ cần bằng số container lớn nhất; nếu số giờ ít hơn số tàu hoặc không có tàu thì báo lỗi ngay. Hai thuật toán được so sánh trên hàng ngẫu nhiên để bảo đảm cùng kết quả. Với 100.000 tàu, tìm nhị phân chỉ cần tối đa 13 lần kiểm tra vì tốc độ lớn nhất không vượt quá 5.000.

## 2. Luồng chương trình

1. Tạo hàng chờ mẫu và chọn giải pháp 2.
2. In menu chính, đọc lựa chọn và xử lý đúng một chức năng.
3. Chức năng 2 xác thực mã và số container trước khi thêm tàu, tránh để lại dữ liệu dở dang.
4. Chức năng 4 xác thực số giờ, gọi giải pháp đang chọn, rồi in giờ từng tàu và tổng giờ.
5. Chức năng 3 chỉ đổi giải pháp sau khi đầu vào hợp lệ. Lỗi dữ liệu được in với tiền tố `Lỗi: ` và vòng lặp menu tiếp tục.
6. Chức năng 5 tạo dữ liệu giả có seed cố định, đo cả hai giải pháp và in bảng.
7. Chức năng 6 in lời chào tạm biệt rồi dừng vòng lặp.

## 3. Hai giải pháp: ý tưởng, tính đơn điệu, mã giả

Với một tốc độ `s`, số giờ cần là tổng `ceil(container / s)` của từng tàu. Khi tốc độ tăng, từng số hạng không tăng, nên tổng giờ cũng không tăng. Do đó trạng thái “kịp trong T giờ” có dạng: một đoạn đầu chưa kịp, sau đó là một đoạn kịp.

| Tốc độ (container/giờ) | 1 | 89 | 90 | 91 | 100 | 200 | 610 |
|---:|---:|---:|---:|---:|---:|---:|---:|
| Tổng giờ cần | 1620 | 21 | 20 | 19 | 19 | 11 | 5 |

Với dữ liệu mẫu và 20 giờ, tốc độ 90 vừa kịp còn 89 cần 21 giờ. Đoạn tìm kiếm là `[1, M]`, trong đó `M` là số container lớn nhất trên một tàu: tốc độ không thể nhỏ hơn 1; tốc độ `M` xử lý mỗi tàu trong đúng một giờ nên luôn khả thi khi `T >= số tàu`. Tốc độ lớn hơn `M` không thể giảm tổng thời gian dưới một giờ mỗi tàu.

**Giải pháp 1 — thử lần lượt:** sau khi kiểm tra tính khả thi, tăng tốc độ từ 1 đến `M`; với mỗi tốc độ, gọi `hours_needed` một lần và trả về tốc độ đầu tiên có tổng giờ không vượt `T`. Cách này dễ đọc, nhưng có thể gọi hàm `M` lần.

```text
kiểm tra hàng chờ và T
cho speed từ 1 đến M:
    checks += 1
    nếu hours_needed(ships, speed) <= T: trả (speed, checks)
```

**Giải pháp 2 — tìm nhị phân:** dùng tính đơn điệu để bỏ nửa đoạn sau mỗi lần kiểm tra. Khi `mid` kịp, lưu `mid` vào `best` rồi tìm tiếp bên trái; khi `mid` không kịp, loại `mid` và toàn bộ bên trái.

```text
kiểm tra hàng chờ và T
low = 1, high = M, best = M
while low <= high:
    mid = floor((low + high) / 2)
    checks += 1
    nếu hours_needed(ships, mid) <= T:
        best = mid
        high = mid - 1
    ngược lại:
        low = mid + 1
trả (best, checks)
```

## 4. Giải pháp 2: bất biến, chạy tay 20 giờ

Bất biến: `best` luôn là một tốc độ khả thi đã tìm được; mọi tốc độ nhỏ hơn `low` đã được chứng minh là không khả thi; đáp án nhỏ nhất còn có thể là `best` hoặc nằm trong `[low, high]`. Ban đầu `best = M` khả thi. Nếu `mid` kịp, đặt `best = mid` và tiếp tục bên trái để tìm tốc độ nhỏ hơn. Nếu `mid` không kịp, do tính đơn điệu mọi tốc độ `<= mid` đều không kịp, nên chuyển `low` sang `mid + 1`. Khi `low > high`, `best` là tốc độ nhỏ nhất khả thi.

Chạy tay trên hàng mẫu với `T = 20` (cột giờ là kết quả `hours_needed`):

| Lần | `low` | `high` | `mid` | Giờ cần | Cập nhật |
|---:|---:|---:|---:|---:|---|
| 1 | 1 | 610 | 305 | 8 | Kịp: `best=305`, `high=304` |
| 2 | 1 | 304 | 152 | 13 | Kịp: `best=152`, `high=151` |
| 3 | 1 | 151 | 76 | 24 | Trễ: `low=77` |
| 4 | 77 | 151 | 114 | 16 | Kịp: `best=114`, `high=113` |
| 5 | 77 | 113 | 95 | 19 | Kịp: `best=95`, `high=94` |
| 6 | 77 | 94 | 85 | 22 | Trễ: `low=86` |
| 7 | 86 | 94 | 90 | 20 | Kịp: `best=90`, `high=89` |
| 8 | 86 | 89 | 87 | 22 | Trễ: `low=88` |
| 9 | 88 | 89 | 88 | 21 | Trễ: `low=89` |
| 10 | 89 | 89 | 89 | 21 | Trễ: `low=90`, dừng |

Kết quả là tốc độ 90, tổng đúng 20 giờ, sau 10 lần gọi `hours_needed`.

## 5. So sánh 5 tiêu chí và số đo

| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Tốc độ | `O(nM)`; tối đa M lần quét hàng chờ | `O(n log M)`; mỗi lần bỏ khoảng nửa đoạn tốc độ |
| Bộ nhớ phụ | `O(1)` | `O(1)` |
| Độ dễ đọc | Rất trực tiếp, gần với cách thử tay | Cần hiểu bất biến và cập nhật hai đầu |
| Dễ bảo trì | Ít nhánh, dễ kiểm tra | Vẫn gọn; cần giữ đúng quy tắc loại nửa đoạn |
| Phù hợp bối cảnh | Hữu ích làm lời giải đối chiếu, chậm khi M lớn | Phù hợp dữ liệu lớn và dùng làm lựa chọn mặc định |

Số đo được ghi nhận khi chạy chức năng 5 trên máy hiện tại; mỗi thời gian là một lần đo nên có thể dao động theo tải máy.

| n | Giải pháp 1 (ms) | Giải pháp 2 (ms) | Kiểm tra 1 | Kiểm tra 2 |
|---:|---:|---:|---:|---:|
| 100 | 11.7 | 0.2 | 894 | 13 |
| 200 | 21.9 | 0.4 | 876 | 13 |
| 400 | 46.9 | 0.6 | 941 | 12 |

Phiên bản đo: Python 3.12.4 trên Windows. Mỗi thời gian là một lần chạy của `timeit`; số đo phụ thuộc tải máy.

## 6. Lựa chọn

Chọn giải pháp 2 làm mặc định vì số lần kiểm tra giảm từ tối đa `M` xuống khoảng `ceil(log2(M + 1))`, trong khi cả hai trả cùng tốc độ nhỏ nhất. Giữ giải pháp 1 trong chương trình để đối chiếu tính đúng và đo mức chênh lệch thời gian.
