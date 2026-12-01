"""Báo cáo khách hàng thân thiết của gian hàng Shopee. Hàm loyal_customers do trợ lý AI viết."""


def loyal_customers(buyers, min_orders):
    """Trả về list mã khách có từ min_orders đơn trở lên, xếp tăng dần theo mã."""
    # Chuẩn hóa sang list mới (không làm thay đổi list đầu vào), giữ cách đếm bằng count().
    # Độ phức tạp: thời gian O(n^2), bộ nhớ phụ O(n).
    normalized = [b.strip().upper() for b in buyers]
    result = []
    for code in normalized:
        if normalized.count(code) >= min_orders and code not in result:
            result.append(code)
    result.sort()
    return result


def loyal_customers_fast(buyers, min_orders):
    """Giải pháp thứ hai do bạn đề xuất: cùng kết quả với loyal_customers nhưng nhanh hơn khi danh sách dài."""
    if not buyers:
        return []

    # Chuẩn hóa sang list mới để không sửa list đầu vào: thời gian O(n), bộ nhớ phụ O(n)
    normalized = [b.strip().upper() for b in buyers]
    # Sắp xếp tăng dần để các đơn cùng một khách đứng cạnh nhau: O(n log n)
    normalized.sort()

    # Duyệt tuyến tính một lượt để đếm từng nhóm mã giống nhau: O(n)
    result = []
    current_code = normalized[0]
    current_count = 1
    for code in normalized[1:]:
        if code == current_code:
            current_count += 1
        else:
            if current_count >= min_orders:
                result.append(current_code)
            current_code = code
            current_count = 1
    if current_count >= min_orders:
        result.append(current_code)
    return result


if __name__ == "__main__":
    # Đoạn chạy thử với các bộ dữ liệu kiểm chứng trên cả hai hàm
    test_cases = [
        (["KH01", "KH02", "KH01", "KH03", "KH01"], 2),
        (["KH01", "KH01", "KH02"], 2),
        (["KH03", "kh03 ", " KH03"], 2),
        (["kh01", "kh01", "kh01"], 2),
        (["KH09", "KH09", "KH09", "KH02", "KH02", "KH02"], 2),
        (["KH03", "KH01", "kh03 ", "KH02", " kh01", "KH03"], 2),
        (["kh05 ", "KH01", "KH05"], 1),
    ]
    for idx, (buyers, min_orders) in enumerate(test_cases, 1):
        snapshot = list(buyers)
        r1 = loyal_customers(buyers, min_orders)
        r2 = loyal_customers_fast(buyers, min_orders)
        assert buyers == snapshot, "Không được làm thay đổi list đầu vào!"
        print(f"Bộ {idx}: min_orders={min_orders} | hàm 1={r1} | hàm 2={r2}")
