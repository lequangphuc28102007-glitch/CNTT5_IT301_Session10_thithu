from collections import deque


class ExamRoom:
    def __init__(self, capacity, log_size=5):
        self.capacity = capacity
        self.waiting = deque()
        self.in_room = []
        self.log = deque(maxlen=log_size)


def arrive(room, code):
    """Đưa thí sinh vào cuối hàng chờ và ghi 'DEN <code>'. O(1)."""
    room.waiting.append(code)
    room.log.append(f"DEN {code}")


def admit(room):
    """Lấy thí sinh từ đầu hàng chờ vào phòng tới khi đủ capacity hoặc hết hàng. Mỗi người O(1)."""
    admitted = []
    while len(room.in_room) < room.capacity and room.waiting:
        code = room.waiting.popleft()
        room.in_room.append(code)
        room.log.append(f"VAO {code}")
        admitted.append(code)
    return admitted


def rejoin(room, code):
    """Thí sinh đang thi rớt mạng: rời phòng, vào đầu hàng chờ, ghi 'LAI <code>'."""
    if code not in room.in_room:
        return False
    room.in_room.remove(code)
    room.waiting.appendleft(code)
    room.log.append(f"LAI {code}")
    return True


def finish(room, code):
    """Thí sinh đang thi nộp bài: rời phòng, ghi 'NOP <code>'."""
    if code not in room.in_room:
        return False
    room.in_room.remove(code)
    room.log.append(f"NOP {code}")
    return True


def recent_log(room, k):
    """Trả tối đa k dòng nhật ký mới nhất (mới nhất đứng trước), không làm đổi room.log."""
    if k <= 0:
        return []
    result = []
    for entry in reversed(room.log):
        result.append(entry)
        if len(result) == k:
            break
    return result


# Đối chiếu lại tên khóa có sẵn trong starter/phong_thi.py nếu khác
ANSWERS = {
    "deque_appendleft": "O(1)",
    "list_insert_0": "O(n)",
    "list_pop_0_all": "O(n^2)",
}


if __name__ == "__main__":
    room = ExamRoom(capacity=2, log_size=4)
    for student in ("HV2001", "HV2002", "HV2003"):
        arrive(room, student)
    entered = admit(room)
    print(f"vào phòng: {entered} | chờ: {list(room.waiting)}")
    dropped = rejoin(room, "HV2002")
    print(f"HV2002 rớt mạng: {dropped} | chờ: {list(room.waiting)} | đang thi: {room.in_room}")
    entered = admit(room)
    done_ok = finish(room, "HV2001")
    done_missing = finish(room, "HV9999")
    print(f"vào phòng: {entered} | nộp HV2001: {done_ok} | nộp HV9999: {done_missing}")
    waiting_drop = rejoin(room, "HV2003")
    entered = admit(room)
    print(f"HV2003 rớt mạng: {waiting_drop} | vào phòng: {entered} | đang thi: {room.in_room}")
    print(f"nhật ký mới nhất: {recent_log(room, 2)}")
    print(f"cả nhật ký: {recent_log(room, 10)}")