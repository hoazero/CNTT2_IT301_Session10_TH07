
"""Nghiệp vụ hàng chờ lên cáp treo Vinpearl có sức chứa giới hạn.

Khu chờ chứa tối đa capacity khách; khách đến trước lên cabin trước,
mỗi cabin chở CABIN khách.
Hai cách cài cùng giao diện: QueueV1, QueueV2.
Không dùng collections.deque.
"""
import timeit

CABIN = 6
FULL_MESSAGE = "Hàng chờ đã đầy"


class QueueV1:
    """Giải pháp 1: sử dụng list."""

    def __init__(self, capacity):
        self.capacity = capacity
        self.data = []

    def enqueue(self, value):
        if self.is_full():
            raise ValueError(FULL_MESSAGE)
        self.data.append(value)

    def dequeue(self):
        if self.size() == 0:
            raise IndexError("hàng đợi rỗng")
        return self.data.pop(0)

    def peek(self):
        if self.size() == 0:
            raise IndexError("hàng đợi rỗng")
        return self.data[0]

    def size(self):
        return len(self.data)

    def is_full(self):
        return self.size() >= self.capacity

    def items(self):
        return self.data.copy()



class QueueV2:
    """Giải pháp 2: sử dụng mảng vòng."""

    def __init__(self, capacity):
        self.capacity = capacity
        self.data = [None] * capacity
        self.front = 0
        self.rear = 0
        self._size = 0

    def enqueue(self, value):
        if self.is_full():
            raise ValueError(FULL_MESSAGE)

        self.data[self.rear] = value
        self.rear = (self.rear + 1) % self.capacity
        self._size += 1

    def take(self):
        if self._size == 0:
            raise IndexError("hàng đợi rỗng")

        value = self.data[self.front]
        self.data[self.front] = None
        self.front = (self.front + 1) % self.capacity
        self._size -= 1
        return value

    def peek(self):
        if self._size == 0:
            raise IndexError("hàng đợi rỗng")
        return self.data[self.front]

    def size(self):
        return self._size

    def is_full(self):
        return self._size >= self.capacity

    def items(self):
        return [
            self.data[(self.front + i) % self.capacity]
            for i in range(self._size)
        ]


# Gán phương thức lấy phần tử sau khi lớp đã được định nghĩa.
setattr(QueueV2, "dequeue", QueueV2.take)



class Station:
    """Ga cáp treo: hàng chờ và số vé đã cấp."""

    def __init__(self, queue):
        self.queue = queue
        self.issued = 0


def join(station, n_text):
    """Cho một nhóm khách cùng xếp hàng."""

    try:
        n = int(n_text.strip())
    except (ValueError, AttributeError):
        raise ValueError("Số khách phải từ 1 đến 10")

    if n < 1 or n > 10:
        raise ValueError("Số khách phải từ 1 đến 10")

    remaining = station.queue.capacity - station.queue.size()

    if n > remaining:
        raise ValueError("Hàng chờ chỉ còn %d chỗ" % remaining)

    tickets = []

    for _ in range(n):
        station.issued += 1
        ticket = "CT%04d" % station.issued

        station.queue.enqueue(ticket)
        tickets.append(ticket)

    return tickets


def board(station):
    """Một cabin rời ga, lấy tối đa 6 khách."""

    if station.queue.size() == 0:
        raise ValueError("Không có khách đang chờ")

    tickets = []
    amount = min(CABIN, station.queue.size())

    for _ in range(amount):
        tickets.append(station.queue.dequeue())

    return tickets


def switch(station, cls):
    """Chuyển sang cách cài đặt hàng đợi mới."""

    old_items = station.queue.items()
    new_queue = cls(station.queue.capacity)

    for ticket in old_items:
        new_queue.enqueue(ticket)

    station.queue = new_queue

    return new_queue


def make_station(cls=QueueV1):
    """Ga mẫu: sức chứa 12, đã có 8 khách."""

    station = Station(cls(12))
    join(station, "5")
    join(station, "3")

    return station


def workload(cls, n):
    """Thêm đầy, lấy hết, thực hiện hai vòng."""

    queue = cls(n)

    for _ in range(2):
        for k in range(n):
            queue.enqueue(k)

        while queue.size() > 0:
            queue.dequeue()


def benchmark(sizes):
    """Đo thời gian thực thi của hai giải pháp."""

    results = []

    for n in sizes:
        time_v1 = timeit.timeit(
            lambda: workload(QueueV1, n),
            number=1
        ) * 1000

        time_v2 = timeit.timeit(
            lambda: workload(QueueV2, n),
            number=1
        ) * 1000

        results.append((n, time_v1, time_v2))

    return results
