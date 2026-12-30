
"""Gộp danh sách khách của hai đại lý cho một đoàn trên iVIVU."""


def normalize(code):
    """Chuẩn hóa mã khách."""
    return code.strip().upper()


def merge_guests(first, second):
    """Gộp hai danh sách mã khách, bỏ mã trùng, giữ thứ tự xuất hiện đầu tiên."""
    result = []
    seen = set()

    for code in first:
        code = normalize(code)
        if code not in seen:
            seen.add(code)
            result.append(code)

    for code in second:
        code = normalize(code)
        if code not in seen:
            seen.add(code)
            result.append(code)

    return result


def count_shared(first, second):
    """Số khách có mặt ở cả hai danh sách, mỗi khách chỉ đếm một lần."""
    second_seen = set()

    for code in second:
        second_seen.add(normalize(code))

    first_seen = set()
    count = 0

    for code in first:
        code = normalize(code)

        if code in second_seen and code not in first_seen:
            first_seen.add(code)
            count += 1

    return count


def summary(first, second):
    """Dòng tổng kết cho điều phối viên đoàn."""
    return f"Gộp: {len(merge_guests(first, second))} khách | Trùng giữa hai đại lý: {count_shared(first, second)}"


if __name__ == "__main__":
    first = ["KH07", "KH11", "KH20", "KH07"]
    second = ["KH11", "KH35", "KH20"]

    print(merge_guests(first, second))
    print(count_shared(first, second))
    print(summary(first, second))
