def note(room, text):
    """Ghi một dòng sự cố vào phía mới (bên phải) của nhật ký."""
    room.log.append(text)


def peek_next(room):
    """Xem thí sinh đứng đầu hàng chờ mà không lấy ra; hàng rỗng trả None."""
    if not room.waiting:
        return None
    return room.waiting[0]


def move_all_to_backup(room):
    """Chuyển toàn bộ hàng chờ sang phòng dự bị theo đúng thứ tự hàng, tổng O(n)."""
    moved = []
    while room.waiting:
        moved.append(room.waiting.popleft())
    return moved


def waiting_position(room, code):
    """Trả vị trí của code trong hàng chờ (đếm từ 1); không có trả None."""
    for pos, item in enumerate(room.waiting, start=1):
        if item == code:
            return pos
    return None