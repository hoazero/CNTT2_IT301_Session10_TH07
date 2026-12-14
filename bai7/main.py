
"""Chương trình menu dòng lệnh hàng chờ cáp treo Vinpearl. Chạy: python main.py"""
from cap_treo import QueueV1, QueueV2, make_station, join, board, switch, benchmark

SIZES = (20000, 40000, 80000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== VINPEARL - CÁP TREO =====")
    print("1. Xem hàng chờ")
    print("2. Khách xếp hàng")
    print("3. Cabin rời ga")
    print("4. Chọn giải pháp hàng chờ")
    print("5. Đo so sánh hai giải pháp")
    print("6. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-6; lỗi dữ liệu in Lỗi: <thông báo>."""

    station = make_station()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-6): ").strip()

        match choice:
            case "1":
                items = station.queue.items()

                if items:
                    print(", ".join(items))
                else:
                    print("Hàng chờ trống")

                count = station.queue.size()
                capacity = station.queue.capacity

                message = "Đang chờ %d/%d khách" % (count, capacity)

                if station.queue.is_full():
                    message += " (đầy)"

                print(message)

            case "2":
                n_text = input("Số khách: ")

                try:
                    tickets = join(station, n_text)
                    print("Đã cấp vé %s đến %s." % (
                        tickets[0], tickets[-1]
                    ))
                except ValueError as error:
                    print("Lỗi: " + str(error))

            case "3":
                try:
                    tickets = board(station)
                    print("Cabin chở: " + ", ".join(tickets))
                except ValueError as error:
                    print("Lỗi: " + str(error))

            case "4":
                print("1. Giải pháp 1")
                print("2. Giải pháp 2")

                option = input("Chọn giải pháp: ").strip()

                match option:
                    case "1":
                        switch(station, QueueV1)
                        print(
                            "Đang dùng giải pháp 1, giữ %d khách."
                            % station.queue.size()
                        )

                    case "2":
                        switch(station, QueueV2)
                        print(
                            "Đang dùng giải pháp 2, giữ %d khách."
                            % station.queue.size()
                        )

                    case _:
                        print("Lựa chọn không hợp lệ.")

            case "5":
                print("n | Giải pháp 1 (ms) | Giải pháp 2 (ms)")

                results = benchmark(SIZES)

                for n, time_v1, time_v2 in results:
                    print(
                        "%d | %.3f | %.3f"
                        % (n, time_v1, time_v2)
                    )

            case "6":
                print("Cáp treo dừng hoạt động. Tạm biệt!")
                break

            case _:
                print(
                    "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6."
                )


if __name__ == "__main__":
    main()
