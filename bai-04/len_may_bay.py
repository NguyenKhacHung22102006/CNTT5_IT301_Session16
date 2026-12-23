"""Thứ tự lên máy bay của Vietjet Air: theo nhóm ưu tiên, rồi hàng ghế từ cuối máy bay lên."""

import re

GROUPS = ["Hỗ trợ đặc biệt", "SkyBoss", "Thường"]


def make_passengers():
    """Có sẵn. Dữ liệu mẫu: list hành khách [mã vé, nhóm, ghế] theo thứ tự check-in."""
    return [["VJ1001", "Thường", "12C"], ["VJ1002", "SkyBoss", "2A"], ["VJ1003", "Thường", "31F"],
            ["VJ1004", "Hỗ trợ đặc biệt", "18B"], ["VJ1005", "Thường", "31A"], ["VJ1006", "SkyBoss", "1C"]]


def parse_seat(text):
    """Ghế dạng <hàng 1-40><chữ A-F>, ví dụ 31F; trả (hàng, chữ); sai thì ValueError."""
    clean_text = str(text).strip().upper()
    match = re.fullmatch(r"([1-9]|[12]\d|3\d|40)([A-F])", clean_text)
    if not match:
        raise ValueError("Ghế phải gồm hàng 1-40 và chữ A-F, ví dụ 31F")
    return int(match.group(1)), match.group(2)


def group_rank(name):
    """Hạng của nhóm (0, 1, 2), không phân biệt hoa thường; sai thì ValueError."""
    normalized_name = str(name).strip().casefold()
    for rank, group_name in enumerate(GROUPS):
        if normalized_name == group_name.casefold():
            return rank
    raise ValueError("Nhóm phải là một trong: Hỗ trợ đặc biệt, SkyBoss, Thường")


def check_in(passengers, ticket, group, seat):
    """Thêm hành khách; trả mã vé đã viết hoa."""
    clean_ticket = str(ticket).strip().upper()
    if not re.fullmatch(r"VJ\d{4}", clean_ticket):
        raise ValueError("Mã vé phải có dạng VJ và 4 chữ số")
    for existing_ticket, _existing_group, _existing_seat in passengers:
        if existing_ticket.upper() == clean_ticket:
            raise ValueError("Hành khách đã check-in: " + existing_ticket)
    clean_group_name = str(group).strip().casefold()
    rank = group_rank(group)
    clean_group = GROUPS[rank]
    _row, _letter = parse_seat(seat)
    clean_seat = str(seat).strip().upper()
    for _existing_ticket, _existing_group, existing_seat in passengers:
        if existing_seat.strip().upper() == clean_seat:
            raise ValueError("Ghế " + existing_seat.upper() + " đã có người")
    passengers.append([clean_ticket, clean_group, clean_seat])
    return clean_ticket


def boarding_order(passengers):
    """List MỚI theo thứ tự lên máy bay; Insertion sort, không sửa passengers."""
    def priority(passenger):
        ticket, group, seat = passenger
        row, letter = parse_seat(seat)
        return group_rank(group), -row, letter

    result = [passenger[:] for passenger in passengers]
    for i in range(1, len(result)):
        passenger = result[i]
        j = i - 1
        while j >= 0 and priority(result[j]) > priority(passenger):
            result[j + 1] = result[j]
            j -= 1
        result[j + 1] = passenger
    return result


def board(passengers, k_text):
    """Mời k khách đầu theo thứ tự lên máy bay (k từ 1 đến số khách đang chờ); xóa họ khỏi danh sách; trả list mã vé."""
    text = str(k_text).strip()
    if not re.fullmatch(r"\d+", text):
        raise ValueError("Số khách phải từ 1 đến " + str(len(passengers)))
    k = int(text)
    if k < 1 or k > len(passengers):
        raise ValueError("Số khách phải từ 1 đến " + str(len(passengers)))
    boarding = boarding_order(passengers)
    tickets = []
    for passenger in boarding[:k]:
        tickets.append(passenger[0])
        for index, existing in enumerate(passengers):
            if existing[0] == passenger[0]:
                del passengers[index]
                break
    return tickets
