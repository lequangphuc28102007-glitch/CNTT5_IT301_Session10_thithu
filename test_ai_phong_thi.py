from phong_thi import ExamRoom
from ai_phong_thi import note, peek_next, move_all_to_backup, waiting_position


def test_em_note_order_and_maxlen():
    room = ExamRoom(capacity=2, log_size=3)
    note(room, "SU_CO 1")
    note(room, "SU_CO 2")
    note(room, "SU_CO 3")
    note(room, "SU_CO 4")
    assert list(room.log) == ["SU_CO 2", "SU_CO 3", "SU_CO 4"]


def test_em_peek_next_empty_and_non_destructive():
    room = ExamRoom(capacity=2, log_size=3)
    assert peek_next(room) is None
    room.waiting.extend(["HV2001", "HV2002"])
    assert peek_next(room) == "HV2001"
    assert list(room.waiting) == ["HV2001", "HV2002"]


def test_em_move_all_to_backup_order_and_empty():
    room = ExamRoom(capacity=2, log_size=3)
    assert move_all_to_backup(room) == []
    room.waiting.extend(["HV2001", "HV2002", "HV2003"])
    assert move_all_to_backup(room) == ["HV2001", "HV2002", "HV2003"]
    assert list(room.waiting) == []


def test_em_waiting_position_one_based_and_missing():
    room = ExamRoom(capacity=2, log_size=3)
    assert waiting_position(room, "HV2001") is None
    room.waiting.extend(["HV2001", "HV2002", "HV2003"])
    assert waiting_position(room, "HV2001") == 1
    assert waiting_position(room, "HV2003") == 3
    assert waiting_position(room, "HV9999") is None


if __name__ == "__main__":
    import timeit

    for n in (25_000, 50_000, 100_000):
        state = {}

        def prepare(size=n):
            room = ExamRoom(capacity=2, log_size=5)
            room.waiting.extend(f"HV{i:04d}" for i in range(size))
            state["room"] = room

        elapsed = min(
            timeit.repeat(
                stmt=lambda: move_all_to_backup(state["room"]),
                setup=prepare,
                number=1,
                repeat=3,
            )
        )
        print(f"n={n:>7}: {elapsed:.6f}s")