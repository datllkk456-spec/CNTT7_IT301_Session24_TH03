
"""Đối chiếu hai lời giải "khối lượng lớn thứ hai trong lô" của J&T Express bằng các lô sinh ngẫu nhiên theo hạt giống."""
import random


def second_brute(weights):
    """Có sẵn. Bản vét cạn (đúng, chậm): xếp bản sao rồi lấy phần tử áp chót; lô dưới 2 kiện trả None."""
    if len(weights) < 2:
        return None
    return sorted(weights)[-2]


def second_fast(weights):
    """Có sẵn. Bản nhanh đang chạy ở kho: duyệt một lượt, giữ hai khối lượng lớn nhất."""
    if len(weights) < 2:
        return None
    first, second = weights[0], None
    for value in weights[1:]:
        if value > first:
            first, second = value, first
        elif second is None or value > second:
            if value != first:
                second = value
    return second if second is not None else first


def second_new(weights):
    """Bản viết lại: duyệt một lượt, không xếp và không sửa danh sách."""
    if len(weights) < 2:
        return None

    # Khởi tạo hai giá trị lớn nhất
    first = float("-inf")
    second = float("-inf")

    for value in weights:
        if value >= first:
            second = first
            first = value
        elif value > second:
            second = value

    return second


def parse_weights(text):
    """Đọc danh sách khối lượng, mỗi số từ 1 đến 1000, tối đa 30 kiện."""
    text = text.strip()

    # Để trống thì trả về lô rỗng
    if not text:
        return []

    parts = text.split()

    # Kiểm tra số lượng kiện
    if len(parts) > 30:
        raise ValueError("Một lô có tối đa 30 kiện")

    weights = []

    for part in parts:
        # Kiểm tra từng khối lượng
        if not part.isdigit() or not 1 <= int(part) <= 1000:
            raise ValueError(
                "Khối lượng phải là số nguyên từ 1 đến 1000: " + part
            )

        weights.append(int(part))

    return weights


def parse_number(text, low, high, name):
    """Có sẵn. Đọc số nguyên từ low đến high; sai thì báo "<name> phải là số nguyên từ <low> đến <high>"."""
    t = text.strip()
    if not t.isdigit() or not low <= int(t) <= high:
        raise ValueError("%s phải là số nguyên từ %d đến %d" % (name, low, high))
    return int(t)


def random_case(rng, max_size, max_value):
    """Sinh một lô ngẫu nhiên bằng đối tượng random được truyền vào."""
    # Sinh số lượng kiện
    size = rng.randint(0, max_size)

    # Sinh khối lượng cho từng kiện
    weights = []

    for _ in range(size):
        weights.append(rng.randint(1, max_value))

    return weights


def compare(fast, brute, seed, rounds, max_size, max_value):
    """So sánh hai hàm trên các lô ngẫu nhiên và trả về thông tin lô sai đầu tiên."""
    # Tạo bộ sinh ngẫu nhiên theo hạt giống
    rng = random.Random(seed)

    error_count = 0
    first_error_index = None
    first_error_case = None

    for index in range(1, rounds + 1):
        # Sinh lô dữ liệu
        weights = random_case(rng, max_size, max_value)

        # Truyền bản sao để tránh hàm làm thay đổi dữ liệu gốc
        fast_result = fast(weights.copy())
        brute_result = brute(weights.copy())

        # So sánh kết quả
        if fast_result != brute_result:
            error_count += 1

            # Lưu lô sai đầu tiên
            if first_error_index is None:
                first_error_index = index
                first_error_case = weights.copy()

    return error_count, first_error_index, first_error_case
