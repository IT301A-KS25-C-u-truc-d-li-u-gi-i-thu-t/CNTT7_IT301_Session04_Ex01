"""Nghiệp vụ thẻ thành viên Highlands Coffee."""

SAMPLE_BILLS = [45000, 120000, 59000, 35000, 210000, 65000]


def make_bills():
    """Có sẵn. Trả về bản sao lịch sử mẫu."""
    return SAMPLE_BILLS[:]


def money(amount):
    """Có sẵn. 120000 -> "120.000đ"."""
    return f"{amount:,}".replace(",", ".") + "đ"


def total_points(bills):
    # Điều kiện dừng
    if len(bills) == 0:
        return 0

    # Tính điểm hóa đơn đầu và các hóa đơn còn lại
    return bills[0] // 10000 + total_points(bills[1:])


def count_big(bills, threshold):
    # Điều kiện dừng
    if len(bills) == 0:
        return 0

    if bills[0] >= threshold:
        return 1 + count_big(bills[1:], threshold)

    return count_big(bills[1:], threshold)


def largest(bills):
    # Điều kiện dừng
    if len(bills) == 0:
        return None

    if len(bills) == 1:
        return bills[0]

    # Tìm hóa đơn lớn nhất trong phần còn lại
    largest_rest = largest(bills[1:])

    if bills[0] > largest_rest:
        return bills[0]

    return largest_rest


def add_bill(bills, amount_text):
    message = "Số tiền phải là số nguyên từ 1.000 đến 5.000.000"

    try:
        amount = int(amount_text.strip())
    except ValueError:
        raise ValueError(message)

    if amount < 1000 or amount > 5000000:
        raise ValueError(message)

    bills.append(amount)
    return amount


def tier(points):
    """Có sẵn. Hạng thẻ theo điểm."""
    if points >= 200:
        return "Kim cương"
    if points >= 100:
        return "Vàng"
    if points >= 50:
        return "Bạc"
    return "Thành viên"