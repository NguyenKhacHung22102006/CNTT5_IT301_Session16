"""Bảng giá rau củ trong ngày của Bách Hóa Xanh: xem tăng dần theo giá, thêm, đổi giá, món rẻ nhất."""

import re


def make_items():
    """Có sẵn. Dữ liệu mẫu: list các cặp [tên mặt hàng, giá (đồng/kg)] theo thứ tự nhập."""
    return [["Cải ngọt", 18000], ["Cà chua", 25000], ["Hành lá", 8000], ["Khoai tây", 32000], ["Cà rốt", 22000]]


def check_price(text):
    """Giá là số nguyên từ 1000 đến 500000; sai thì ValueError."""
    text = str(text).strip()
    if not re.fullmatch(r"[+-]?\d+", text):
        raise ValueError("Giá phải là số nguyên từ 1000 đến 500000")
    price = int(text)
    if price < 1000 or price > 500000:
        raise ValueError("Giá phải là số nguyên từ 1000 đến 500000")
    return price


def find_index(items, name):
    """Vị trí mặt hàng có tên name (không phân biệt hoa thường, bỏ khoảng trắng hai đầu); không có thì -1."""
    normalized_name = str(name).strip().casefold()
    for index, (item_name, _price) in enumerate(items):
        if item_name.strip().casefold() == normalized_name:
            return index
    return -1


def add_item(items, name, price_text):
    """Thêm mặt hàng mới vào cuối; trả tên đã bỏ khoảng trắng."""
    clean_name = str(name).strip()
    if not clean_name:
        raise ValueError("Tên mặt hàng không được để trống")
    if find_index(items, clean_name) != -1:
        raise ValueError("Mặt hàng đã có: " + clean_name)
    price = check_price(price_text)
    items.append([clean_name, price])
    return clean_name


def update_price(items, name, price_text):
    """Đổi giá mặt hàng đã có; trả (tên, giá cũ, giá mới)."""
    clean_name = str(name).strip()
    index = find_index(items, clean_name)
    if index == -1:
        raise ValueError("Không có mặt hàng " + clean_name)
    new_price = check_price(price_text)
    item_name = items[index][0]
    old_price = items[index][1]
    items[index][1] = new_price
    return item_name, old_price, new_price


def sort_by_price(items):
    """List MỚI các cặp xếp giá tăng dần, cùng giá thì theo tên; Selection sort, không sửa items."""
    result = [pair[:] for pair in items]
    for i in range(len(result)):
        smallest = i
        for j in range(i + 1, len(result)):
            if (result[j][1], result[j][0].strip().casefold()) < (
                result[smallest][1],
                result[smallest][0].strip().casefold(),
            ):
                smallest = j
        if smallest != i:
            result[i], result[smallest] = result[smallest], result[i]
    return result


def cheapest(items, k_text):
    """k mặt hàng rẻ nhất (k từ 1 đến số mặt hàng), theo thứ tự tăng dần."""
    text = str(k_text).strip()
    if not re.fullmatch(r"\d+", text):
        raise ValueError("Số mặt hàng phải từ 1 đến " + str(len(items)))
    k = int(text)
    if k < 1 or k > len(items):
        raise ValueError("Số mặt hàng phải từ 1 đến " + str(len(items)))
    return sort_by_price(items)[:k]
