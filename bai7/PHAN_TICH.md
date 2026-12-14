# PHÂN TÍCH VÀ THIẾT KẾ: CÁP TREO VINPEARL

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem hàng chờ | Không có | Danh sách mã vé và `Đang chờ k/s khách` | Nếu đầy, thêm `(đầy)` sau thông báo số khách. Nếu trống, hiển thị hàng chờ rỗng và `Đang chờ 0/sức chứa khách`. |
| 2. Khách xếp hàng | Số khách (int, từ 1 đến 10) | Thêm các mã vé mới vào cuối hàng, giữ nguyên thứ tự khách trước đó. | Số khách không thuộc 1–10: `Lỗi: Số khách phải từ 1 đến 10`. Nhóm khách vượt quá số chỗ còn lại: `Lỗi: Hàng chờ chỉ còn X chỗ`. |
| 3. Cabin rời ga | Không có | Lấy tối đa 6 khách đầu hàng và hiển thị danh sách khách lên cabin. | Hàng chờ trống: `Lỗi: Hàng chờ đang trống`. Nếu còn dưới 6 khách, cabin chỉ lấy số khách hiện có. |
| 4. Chọn giải pháp hàng chờ | Lựa chọn 1 hoặc 2 (int) | Chuyển sang QueueV1 hoặc QueueV2, giữ nguyên khách và thứ tự. | Lựa chọn không hợp lệ: `Lỗi: Lựa chọn không hợp lệ`. Không làm mất dữ liệu hàng chờ. |
| 5. Đo so sánh hai giải pháp | Không có; sử dụng n = 20.000, 40.000, 80.000 | In bảng thời gian thực hiện của hai giải pháp theo mili giây (ms). | Nếu xảy ra lỗi đo, thông báo lỗi nhưng không làm dừng chương trình chính. |
| 6. Thoát | Không có | In thông báo kết thúc chương trình. | Không có. |
| Menu chính | Lựa chọn 1–6 (int) | Thực hiện chức năng tương ứng. | Nhập chữ, số ngoài phạm vi hoặc dữ liệu không hợp lệ: thông báo lỗi và quay lại menu chính. |
| Menu phụ | Lựa chọn 1 hoặc 2 (int) | Chọn giải pháp tương ứng. | Nhập sai: thông báo lỗi và quay lại menu chính, không thay đổi giải pháp đang sử dụng. |

## 2. Luồng chương trình

1. Khởi tạo ga bằng `make_station()`, sức chứa 12 khách, có sẵn 8 khách.
2. Hiển thị menu chính gồm 6 chức năng.
3. Nhận lựa chọn từ người dùng.
4. Sử dụng cấu trúc `match-case` để xử lý:
   - Case 1: Hiển thị danh sách khách và số lượng đang chờ.
   - Case 2: Nhập số khách, kiểm tra giới hạn 1–10 và sức chứa còn lại. Nếu hợp lệ, tạo mã vé và thêm cả nhóm vào hàng đợi.
   - Case 3: Kiểm tra hàng đợi, lấy tối đa 6 khách đầu hàng.
   - Case 4: Hiển thị menu phụ, chuyển đổi giữa QueueV1 và QueueV2 bằng cách sao chép các khách theo đúng thứ tự.
   - Case 5: Chạy benchmark với ba kích thước dữ liệu 20.000, 40.000 và 80.000.
   - Case 6: Kết thúc chương trình.
5. Nếu nhập sai, hiển thị thông báo lỗi và tiếp tục vòng lặp.
6. Sau mỗi chức năng, quay lại menu chính, trừ khi người dùng chọn thoát.

**Mã giả tổng quát:**

```text
station = make_station()

WHILE chương trình chưa kết thúc:
    Hiển thị menu chính
    Nhập lựa chọn

    MATCH lựa chọn:
        CASE 1:
            Hiển thị hàng chờ

        CASE 2:
            Nhập số khách
            Kiểm tra số khách từ 1 đến 10
            Kiểm tra sức chứa còn lại
            Nếu hợp lệ:
                Tạo mã vé và enqueue từng khách

        CASE 3:
            Nếu hàng chờ trống:
                Thông báo lỗi
            Ngược lại:
                Lấy tối đa 6 khách bằng dequeue

        CASE 4:
            Hiển thị menu phụ
            Nhập giải pháp
            Nếu hợp lệ:
                Lấy danh sách khách hiện tại
                Tạo hàng đợi mới
                Thêm lại khách theo thứ tự cũ

        CASE 5:
            Chạy benchmark với n = 20000, 40000, 80000
            In bảng kết quả

        CASE 6:
            Kết thúc chương trình

        DEFAULT:
            Thông báo lựa chọn không hợp lệ
```

## 3. Hai giải pháp

### Giải pháp 1: Sử dụng Python List

**Ý tưởng:**

Sử dụng kiểu dữ liệu `list` có sẵn trong Python để lưu trữ danh sách khách.

- `enqueue`: Sử dụng `append()` để thêm khách vào cuối danh sách.
- `dequeue`: Sử dụng `pop(0)` để lấy khách đầu danh sách.
- `peek`: Truy cập phần tử ở vị trí 0.
- `size`: Sử dụng `len()`.
- `is_full`: So sánh số khách hiện tại với sức chứa.
- `items`: Trả về bản sao danh sách khách.

**Mã giả:**

```text
ENQUEUE(value):
    Nếu hàng đợi đầy:
        Báo lỗi
    Ngược lại:
        Thêm value vào cuối list

DEQUEUE():
    Nếu hàng đợi rỗng:
        Báo lỗi
    Ngược lại:
        Lấy và xóa phần tử đầu list bằng pop(0)
        Trả về phần tử vừa lấy
```

**Độ phức tạp:**

| Thao tác | Độ phức tạp |
|---|---|
| enqueue | O(1) trung bình |
| dequeue | O(n) |
| peek | O(1) |
| size | O(1) |
| is_full | O(1) |
| items | O(n) |

**Nhược điểm:**

Khi sử dụng `pop(0)`, Python phải dịch chuyển các phần tử còn lại sang trái để lấp vị trí trống. Khi số lượng khách tăng lên hàng chục nghìn, thao tác này gây tốn thời gian.

### Giải pháp 2: Sử dụng Circular Queue (Hàng đợi vòng)

**Ý tưởng:**

Sử dụng một mảng có kích thước cố định được khởi tạo một lần bằng `[None] * capacity`.

Quản lý hàng đợi bằng ba biến:

- `front`: Vị trí khách đầu hàng.
- `rear`: Vị trí trống tiếp theo để thêm khách.
- `_size`: Số lượng khách hiện tại.

Khi thêm hoặc lấy khách, sử dụng phép chia lấy dư `% capacity` để di chuyển vị trí trong mảng theo dạng vòng tròn.

**Công thức:**

```python
rear = (rear + 1) % capacity
front = (front + 1) % capacity
```

**Mã giả:**

```text
ENQUEUE(value):
    Nếu hàng đợi đầy:
        Báo lỗi
    Ngược lại:
        data[rear] = value
        rear = (rear + 1) % capacity
        size = size + 1

DEQUEUE():
    Nếu hàng đợi rỗng:
        Báo lỗi
    Ngược lại:
        value = data[front]
        data[front] = None
        front = (front + 1) % capacity
        size = size - 1
        Trả về value
```

**Minh họa Bẫy 1: Sức chứa bằng 3**

Ban đầu, thêm lần lượt a, b, c:

| Vị trí | 0 | 1 | 2 |
|---|---|---|---|
| Dữ liệu | a | b | c |

`front = 0`, `rear = 0`, `_size = 3`.

**Bước 1: Lấy a**

| Vị trí | 0 | 1 | 2 |
|---|---|---|---|
| Dữ liệu | None | b | c |

`front = 1`, `rear = 0`, `_size = 2`.

**Bước 2: Thêm d**

| Vị trí | 0 | 1 | 2 |
|---|---|---|---|
| Dữ liệu | d | b | c |

`front = 1`, `rear = 1`, `_size = 3`.

Thứ tự thực tế khi duyệt từ `front`: **b → c → d**.

Như vậy, dù vị trí vật lý của các phần tử không còn theo thứ tự từ trái sang phải, hàng đợi vẫn đảm bảo nguyên tắc FIFO (First In, First Out).

**Độ phức tạp:**

| Thao tác | Độ phức tạp |
|---|---|
| enqueue | O(1) |
| dequeue | O(1) |
| peek | O(1) |
| size | O(1) |
| is_full | O(1) |
| items | O(n) |

**Ưu điểm:**

- Không cần dịch chuyển phần tử khi thêm hoặc lấy khách.
- Tốc độ ổn định khi số lượng khách lớn.
- Sử dụng một vùng nhớ cố định, không phải cấp phát lại mảng trong quá trình hoạt động.
- Phù hợp với hệ thống hàng đợi có sức chứa lớn và thao tác liên tục.

**Số phần tử bị dời khi lấy một khách:**

- QueueV1: Tối đa n - 1 phần tử.
- QueueV2: 0 phần tử.

## 4. So sánh

| Tiêu chí | Giải pháp 1: List | Giải pháp 2: Circular Queue |
|---|---|---|
| Tốc độ (Big-O, số đo) | `enqueue` O(1) trung bình, `dequeue` O(n). Chậm dần khi số lượng khách tăng. | `enqueue`, `dequeue` đều O(1). Tốc độ ổn định hơn với dữ liệu lớn. |
| Bộ nhớ | Kích thước linh hoạt, tự động tăng giảm theo số phần tử. | Cấp phát trước một mảng cố định, có thể lãng phí chỗ trống nhưng quản lý bộ nhớ ổn định. |
| Độ dễ đọc | Dễ đọc, code ngắn, tận dụng các hàm có sẵn của Python. | Phức tạp hơn vì phải quản lý `front`, `rear` và `_size`. |
| Dễ bảo trì | Dễ triển khai và sửa đổi, ít biến quản lý. | Cần kiểm soát cẩn thận chỉ số vòng và các trường hợp đầy, rỗng. |
| Phù hợp ngày lễ | Không phù hợp khi số lượng khách lớn do `pop(0)` có độ phức tạp O(n). | Phù hợp với hàng chờ lớn, nhiều lượt thêm và lấy khách liên tục. |

### Kết quả đo thực nghiệm

**Phiên bản Python:** [Điền phiên bản Python]

**Máy đo:** [Điền CPU, RAM và hệ điều hành]

| n | Giải pháp 1 (ms) | Giải pháp 2 (ms) |
|---|---:|---:|
| 20.000 | [Điền kết quả] | [Điền kết quả] |
| 40.000 | [Điền kết quả] | [Điền kết quả] |
| 80.000 | [Điền kết quả] | [Điền kết quả] |

**Nhận xét kết quả:**

Khi số lượng phần tử tăng từ 20.000 lên 80.000, thời gian thực hiện của QueueV1 tăng nhanh do mỗi lần `pop(0)` phải dịch chuyển các phần tử còn lại.

Ngược lại, QueueV2 sử dụng chỉ số vòng nên mỗi lần thêm hoặc lấy khách chỉ cần cập nhật vị trí và số lượng phần tử. Vì vậy, thời gian xử lý tăng chậm hơn đáng kể khi kích thước dữ liệu tăng.

### Lựa chọn và lý do

Em lựa chọn **Giải pháp 2 – Circular Queue** để triển khai hệ thống hàng đợi cáp treo Vinpearl.

Mặc dù QueueV1 có cách triển khai đơn giản và dễ hiểu, nhưng thao tác `pop(0)` có độ phức tạp O(n), không phù hợp với hệ thống có hàng chục nghìn hoặc hàng trăm nghìn khách.

QueueV2 sử dụng mảng cố định kết hợp với `front`, `rear` và `_size`, giúp các thao tác thêm và lấy khách đều đạt O(1). Đặc biệt, giải pháp này không phải dịch chuyển phần tử, xử lý tốt trường hợp lấy khách rồi tiếp tục thêm khách khi hàng đợi gần đầy.

Do đó, Circular Queue phù hợp hơn với yêu cầu sức chứa 100.000 khách và lưu lượng khách lớn trong những ngày lễ tại Vinpearl.