"""Chương trình menu dòng lệnh hàng đợi thanh toán MoMo. Chạy: python main.py"""
from thanh_toan import make_queue, money, submit, process, bench_drain, memory_report

SIZES = (20000, 40000, 80000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== MOMO - HÀNG ĐỢI THANH TOÁN =====")
    print("1. Xem hàng đợi")
    print("2. Gửi yêu cầu")
    print("3. Xử lý yêu cầu")
    print("4. Đo ba cách cài hàng đợi")
    print("5. Thoát")


def _view_queue_menu(queue):
    """Chức năng 1: hiển thị các yêu cầu đang chờ và tổng số lượng."""
    if not queue.requests:
        print("Đang chờ: 0 yêu cầu")
        return
    for code, phone, amount in queue.requests:
        print(f"{code} | {phone} | {money(amount)}")
    print(f"Đang chờ: {len(queue.requests)} yêu cầu")


def _submit_menu(queue):
    """Chức năng 2: gửi yêu cầu thanh toán mới."""
    phone_text = input("Số điện thoại: ")
    amount_text = input("Số tiền: ")
    try:
        record = submit(queue, phone_text, amount_text)
    except ValueError as err:
        print(f"Lỗi: {err}")
    else:
        code, _, amount = record
        print(f"Đã nhận {code}: {money(amount)}.")


def _process_menu(queue):
    """Chức năng 3: xử lý k yêu cầu đầu hàng."""
    k_text = input("Số yêu cầu cần xử lý: ")
    try:
        done_list = process(queue, k_text)
    except ValueError as err:
        print(f"Lỗi: {err}")
    else:
        for code, _, amount in done_list:
            print(f"Đã xử lý {code}: {money(amount)}")


def _bench_menu():
    """Chức năng 4: đo thời gian lấy hết n phần tử và bộ nhớ list vs deque."""
    rows = bench_drain(SIZES)
    print("n | list.pop(0) (ms) | LinkedQueue (ms) | deque (ms)")
    for n, list_ms, linked_ms, deque_ms in rows:
        print(f"{n} | {list_ms:.1f} | {linked_ms:.1f} | {deque_ms:.1f}")
    last_n = SIZES[-1]
    list_bytes, deque_bytes = memory_report(last_n)
    print(f"{last_n} phần tử: list {list_bytes} byte, deque {deque_bytes} byte")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    queue = make_queue()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            _view_queue_menu(queue)
        elif choice == "2":
            _submit_menu(queue)
        elif choice == "3":
            _process_menu(queue)
        elif choice == "4":
            _bench_menu()
        elif choice == "5":
            print("MoMo cảm ơn bạn!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()