# Phân tích và thiết kế: đối chiếu lời giải ở kho J&T Express

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Chạy thử một lô | Chuỗi khối lượng, các số nguyên từ 1 đến 1000, tối đa 30 kiện | In danh sách lô và kết quả của `second_brute`, `second_fast`, `second_new` | Để trống trả về `[]`; nhập chữ hoặc số ngoài phạm vi báo lỗi khối lượng; nhập hơn 30 kiện báo `Một lô có tối đa 30 kiện` |
| 2. Đối chiếu bản nhanh | Hạt giống từ 0 đến 9999, số lô từ 1 đến 5000 | In số lô sai và lô sai đầu tiên, hoặc thông báo khớp cả số lô | Hạt giống sai: `Hạt giống phải là số nguyên từ 0 đến 9999`; số lô sai: `Số lô phải là số nguyên từ 1 đến 5000` |
| 3. Đối chiếu bản viết lại | Hạt giống từ 0 đến 9999, số lô từ 1 đến 5000 | In số lô sai và lô sai đầu tiên, hoặc thông báo khớp cả số lô | Hạt giống sai: `Hạt giống phải là số nguyên từ 0 đến 9999`; số lô sai: `Số lô phải là số nguyên từ 1 đến 5000` |
| 4. Đổi khối lượng lớn nhất | Số nguyên từ 1 đến 1000 | In `Các lô sinh ra có khối lượng từ 1 đến <m>` | Nhập sai báo `Khối lượng lớn nhất phải là số nguyên từ 1 đến 1000` |
| 5. Thoát | Số 5 | In `Tạm biệt!` và kết thúc chương trình | Không có |

## 2. Luồng chương trình

1. Khởi tạo khối lượng lớn nhất `max_value = 3` và số kiện tối đa `MAX_SIZE = 6`.
2. Hiển thị menu và yêu cầu người dùng chọn chức năng từ 1 đến 5.
3. Kiểm tra lựa chọn bằng hàm `parse_number`.
4. Thực hiện chức năng tương ứng:
   - Chức năng 1: Đọc danh sách khối lượng, sau đó gọi ba hàm tìm khối lượng lớn thứ hai và in kết quả.
   - Chức năng 2: Gọi `show_compare` để đối chiếu `second_fast` với `second_brute`.
   - Chức năng 3: Gọi `show_compare` để đối chiếu `second_new` với `second_brute`.
   - Chức năng 4: Nhập khối lượng lớn nhất mới và cập nhật `max_value`.
   - Chức năng 5: In lời chào tạm biệt và kết thúc vòng lặp.
5. Nếu dữ liệu nhập không hợp lệ, chương trình bắt `ValueError`, in thông báo bắt đầu bằng `Lỗi:` rồi quay lại menu.
6. Tiếp tục lặp cho đến khi người dùng chọn chức năng 5.

### Mã giả của hàm compare

```text
Tạo bộ sinh ngẫu nhiên random.Random(seed)
Khởi tạo số lô sai = 0
Khởi tạo thông tin lô sai đầu tiên = None

Lặp từ 1 đến rounds:
    Sinh một lô bằng random_case
    Tạo bản sao của lô cho hàm cần kiểm tra
    Tạo bản sao của lô cho hàm vét cạn
    Gọi hai hàm và lấy kết quả
    Nếu hai kết quả khác nhau:
        Tăng số lô sai
        Nếu đây là lô sai đầu tiên:
            Lưu số thứ tự và lô gốc

Trả về số lô sai, số thứ tự lô sai đầu tiên và lô sai đầu tiên
```

## 3. Chạy tay second_fast trên lô 5 5 3

Code của `second_fast` khởi tạo:

```python
first, second = weights[0], None
```

Với lô `[5, 5, 3]`, ban đầu `first = 5`, `second = None`.

| Kiện | first | second | Nhánh đã chạy |
|---|---:|---:|---|
| Khởi tạo | 5 | None | Lấy kiện đầu tiên làm first |
| 5 | 5 | None | `value > first` sai; `value > second` đúng do second là None; nhưng `value != first` sai nên không cập nhật |
| 3 | 5 | None | `value > first` sai; `value > second` đúng nhưng `value != first` đúng; cập nhật second = 3 |

Kết quả của `second_fast` là 3, trong khi kết quả đúng phải là 5.

**Dòng mã làm sai:**

```python
if value != first:
```

Điều kiện này loại bỏ kiện có khối lượng bằng `first`, khiến trường hợp hai kiện cùng nặng nhất không được ghi nhận là khối lượng lớn thứ hai.

## 4. Thiết kế second_new

### Ý tưởng

Dùng hai biến để lưu hai khối lượng lớn nhất:

- `first`: Khối lượng lớn nhất.
- `second`: Khối lượng lớn thứ hai.

Không cần sắp xếp danh sách, chỉ duyệt qua từng kiện một lần.

### Khởi tạo

```python
first = float("-inf")
second = float("-inf")
```

Dùng giá trị âm vô cùng để bảo đảm mọi khối lượng hợp lệ đều lớn hơn giá trị ban đầu.

### Các nhánh so sánh

Với mỗi `value` trong danh sách:

**Nhánh 1:**

```python
if value >= first:
    second = first
    first = value
```

Nếu kiện hiện tại lớn hơn hoặc bằng khối lượng lớn nhất, đưa `first` cũ xuống `second`, sau đó cập nhật `first`.

**Nhánh 2:**

```python
elif value > second:
    second = value
```

Nếu kiện hiện tại không lớn hơn hoặc bằng `first`, nhưng lớn hơn `second`, cập nhật `second`.

**Trường hợp hai kiện bằng khối lượng lớn nhất:**

Sử dụng `>=` nên kiện thứ hai có khối lượng bằng `first` vẫn đi vào nhánh 1. Khi đó `second` nhận giá trị `first` cũ.

### Code hoàn chỉnh

```python
def second_new(weights):
    if len(weights) < 2:
        return None

    first = float("-inf")
    second = float("-inf")

    for value in weights:
        if value >= first:
            second = first
            first = value
        elif value > second:
            second = value

    return second
```

Độ phức tạp:

- Thời gian: O(n), vì chỉ duyệt danh sách một lần.
- Bộ nhớ phụ: O(1), vì chỉ sử dụng hai biến.

Thuật toán không sắp xếp và không làm thay đổi danh sách ban đầu.

## 5. Hạt giống và phạm vi giá trị

### Vì sao cần hạt giống?

Hạt giống (`seed`) giúp bộ sinh số ngẫu nhiên tạo ra cùng một chuỗi dữ liệu ở những lần chạy khác nhau.

Nhờ vậy, khi phát hiện lỗi, có thể chạy lại đúng lô dữ liệu gây lỗi để kiểm tra và sửa thuật toán.

Trong chương trình sử dụng:

```python
rng = random.Random(seed)
```

Không sử dụng `random.randint()` trực tiếp từ module vì cần quản lý một bộ sinh ngẫu nhiên riêng cho mỗi lần đối chiếu.

### Vì sao phạm vi 1 đến 3 bắt lỗi tốt hơn 1 đến 1000?

Khi khối lượng chỉ nằm trong khoảng 1 đến 3, khả năng nhiều kiện có cùng khối lượng lớn nhất cao hơn.

Điều này giúp dễ phát hiện lỗi của `second_fast`, đặc biệt là trường hợp hai kiện cùng nặng nhất.

Nếu phạm vi tăng lên 1 đến 1000, khả năng trùng khối lượng giảm nên lỗi ít xuất hiện hơn. Tuy nhiên, bản nhanh vẫn có thể sai, chỉ là khó phát hiện hơn.

### Kết quả đối chiếu

| Hạt giống | Số lô | Phạm vi | Bản nhanh sai mấy lô | Lô sai đầu tiên |
|---|---:|---|---:|---|
| 7 | 200 | 1 đến 3 | 63 | Lô 9: `[3, 1, 3, 3, 2]` |
| 42 | 200 | 1 đến 3 | Cần chạy thực tế | Cần chạy thực tế |

Với hạt giống 7, bản viết lại `second_new` khớp cả 200 lô khi đối chiếu với `second_brute`.

Khi đổi phạm vi lên 1 đến 1000, bản nhanh có thể khớp cả 200 lô do ít xuất hiện trường hợp trùng khối lượng lớn nhất. Điều này không chứng minh thuật toán đã đúng.

### Kết luận

Qua bài thực hành, em hiểu cách sử dụng thuật toán vét cạn làm kết quả chuẩn để kiểm thử một thuật toán nhanh hơn.

Việc sử dụng dữ liệu ngẫu nhiên có hạt giống giúp kiểm thử có thể tái lập. Bản `second_new` xử lý đúng trường hợp trùng khối lượng lớn nhất, duyệt một lần và không cần sắp xếp danh sách.