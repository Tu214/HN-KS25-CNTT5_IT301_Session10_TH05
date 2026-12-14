## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 (`_view_queue_menu`) | Không tham số (đọc `queue.requests`) | Từng dòng `<mã> \| <sđt> \| <tiền>` và `Đang chờ: <n> yêu cầu` | Hàng trống: `Đang chờ: 0 yêu cầu` |
| 2 (`submit`) | `phone_text` (`str`), `amount_text` (`str`) | Thêm cuối hàng đợi, trả về `(mã, sđt, tiền)` và in `Đã nhận <mã>: <tiền>.` | SĐT sai: `Lỗi: Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0`<br>Số tiền sai: `Lỗi: Số tiền phải là số nguyên từ 1.000 đến 50.000.000` |
| 3 (`process`) | `k_text` (`str`) | Lấy từ đầu bằng `popleft`, trả về list yêu cầu và in `Đã xử lý <mã>: <tiền>` | `k` không nguyên dương: `Lỗi: Số yêu cầu phải là số nguyên dương`<br>Hàng trống: `Lỗi: Không có yêu cầu đang chờ`<br>`k` lớn hơn số lượng: xử lý hết số đang có |
| 4 (`bench_drain`, `memory_report`) | `SIZES = (20000, 40000, 80000)` | Bảng thời gian (ms) của 3 cách và kích thước byte `list` vs `deque` | Dựng sẵn cấu trúc ngoài phần tính giờ; đo trực tiếp trên máy chạy |
| 5 / Menu chính | Lựa chọn `1-5` (`str`) | Chọn `5` in `MoMo cảm ơn bạn!` và thoát | Menu sai: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

1. Khởi tạo `queue = make_queue()` (4 yêu cầu mẫu `YC00001`..`YC00004`), lặp in menu chính và nhận lựa chọn `1-5`.
2. Chọn `1`: in danh sách yêu cầu đang chờ và số lượng (`Đang chờ: <n> yêu cầu`).
3. Chọn `2`: gọi `submit(queue, phone_text, amount_text)`; nếu hợp lệ cấp mã `YC` + 5 chữ số tăng dần, thêm vào cuối `deque` và in xác nhận; nếu lỗi in `Lỗi: <thông báo>`.
4. Chọn `3`: gọi `process(queue, k_text)`; kiểm tra `k` nguyên dương và hàng đợi không rỗng, lấy `min(k, len)` phần tử đầu bằng `popleft()` và in từng yêu cầu đã xử lý.
5. Chọn `4`: chạy `bench_drain(SIZES)` và `memory_report(80000)`, in bảng thời gian và số byte.
6. Chọn `5`: in `MoMo cảm ơn bạn!` và thoát; chọn sai in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.`.

## 3. Thời gian

| Cách | Lấy một phần tử (Big-O) | Lấy hết n phần tử (Big-O) |
|---|---|---|
| `list.pop(0)` | $O(n)$ (dời phần tử phía sau sang trái) | $O(n^2)$ |
| `LinkedQueue` (`dequeue`) | $O(1)$ (cập nhật con trỏ `head`) | $O(n)$ |
| `deque.popleft` | $O(1)$ (dời con trỏ vòng/khối ở đầu `deque`) | $O(n)$ |

Phiên bản Python, máy đo: *(điền phiên bản Python và cấu hình máy đo của bạn)*

| n | list.pop(0) (ms) | LinkedQueue (ms) | deque (ms) |
|---|---|---|---|
| 20.000 | *(điền số đo)* | *(điền số đo)* | *(điền số đo)* |
| 40.000 | *(điền số đo)* | *(điền số đo)* | *(điền số đo)* |
| 80.000 | *(điền số đo)* | *(điền số đo)* | *(điền số đo)* |

- Khi `n` gấp đôi: `list.pop(0)` tăng khoảng `~4x` (do bậc $O(n^2)$), trong khi `LinkedQueue` và `deque.popleft` tăng khoảng `~2x` (tuyến tính $O(n)$).

## 4. Bộ nhớ

- `sys.getsizeof(list(range(n)))` đo kích thước mảng con trỏ của `list`, còn `sys.getsizeof(deque(range(n)))` đo cấu trúc khối (block map và các block) của `deque` (cả hai đều không cộng dồn kích thước các đối tượng `int` riêng lẻ bên trong).
- `deque` thường tốn nhỉnh hơn một chút so với `list` thuần cho cùng `n` phần tử do cơ chế quản lý nhiều khối (mỗi khối mặc định tối đa 64 phần tử) và con trỏ đầu/cuối, đổi lại thao tác hai đầu đều $O(1)$ thực sự.
- So với `LinkedQueue` tự cài: `LinkedQueue` tốn thêm bộ nhớ cho từng đối tượng `Node` (`value`, `next` và object header) và chậm hơn `deque` do cài thuần Python và cấp phát từng node riêng lẻ, trong khi `deque` cài bằng C trong chuẩn thư viện nên nhanh hơn và ít công bảo trì hơn.

## 5. Kết luận

Với hàng đợi thanh toán của ví MoMo có lượng yêu cầu lớn và cần xử lý FIFO liên tục, **`collections.deque`** là lựa chọn phù hợp nhất: thao tác `append` và `popleft` đều đạt $O(1)$ thực thi nhanh bằng C, an toàn bộ nhớ, ít mã tự quản lý hơn `LinkedQueue` và tránh được độ trễ $O(n^2)$ của `list.pop(0)`.
```[cite: 41, 42, 43, 44]