#bài 9 prompt 1
def sum_array(arr: list[float]) -> float:
    """Tính tổng các phần tử của mảng/list.

    Args:
        arr (list[float]): Danh sách các số thực cần tính tổng.

    Returns:
        float: Tổng các phần tử trong danh sách.

    Raises:
        TypeError: Nếu một phần tử trong danh sách không phải là số.

    Examples:
        >>> sum_array([1, 2, 3.5])
        6.5
        >>> sum_array([])
        0.0
    """
    # Kiểm tra kiểu dữ liệu các phần tử, nếu có phần tử không phải số thì báo lỗi
    for x in arr:
        if not isinstance(x, (int, float)):
            raise TypeError("All elements must be numbers")
    # Sử dụng hàm sum để tính tổng các phần tử
    return float(sum(arr))
