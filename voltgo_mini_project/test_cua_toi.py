from ctdl import LinkedQueue, LinkedStack
from lich_sac import LichSac
from tram_sac import TramSac
from tien_sac import tien_sac
from ai_thong_ke import bo_phien_xong


def test_queue_fifo_and_empty():
    q = LinkedQueue()
    q.enqueue("A")
    q.enqueue("B")
    assert q.dequeue() == "A"
    assert q.dequeue() == "B"
    assert q.head is None and q.tail is None
    try:
        q.dequeue()
        assert False
    except IndexError as exc:
        assert str(exc) == "hàng đợi rỗng"


def test_queue_remove_head_middle_tail():
    q = LinkedQueue()
    for value in "ABC":
        q.enqueue(value)
    assert q.roi_hang("A")
    assert q.roi_hang("B")
    assert q.roi_hang("C")
    assert q.size() == 0 and q.tail is None
    assert not q.roi_hang("X")


def test_stack_lifo_and_empty():
    stack = LinkedStack()
    stack.push(1)
    stack.push(2)
    assert stack.peek() == 2
    assert stack.pop() == 2
    assert stack.pop() == 1
    assert stack.size() == 0
    try:
        stack.peek()
        assert False
    except IndexError as exc:
        assert str(exc) == "ngăn xếp rỗng"


def test_schedule_duplicate_undo_redo():
    lich = LichSac()
    lich.dat_lich("A")
    try:
        lich.dat_lich("A")
        assert False
    except ValueError as exc:
        assert str(exc) == "Xe đã có lịch sạc"
    assert lich.hoan_tac() == "A"
    assert lich.ds_lich == []
    assert lich.lam_lai() == "A"
    assert lich.ds_lich == ["A"]


def test_schedule_cancel_restores_position():
    lich = LichSac()
    for plate in ["A", "B", "C"]:
        lich.dat_lich(plate)
    assert lich.huy_lich("B")
    assert lich.ds_lich == ["A", "C"]
    assert lich.hoan_tac() == "B"
    assert lich.ds_lich == ["A", "B", "C"]


def test_station_priority_and_fairness():
    tram = TramSac()
    for plate in ["P1", "P2", "P3", "P4"]:
        tram.xe_den(plate, 10)
    tram.xe_den("R1", 80)
    assert [tram.goi_xe().bien_so for _ in range(4)] == ["P1", "P2", "P3", "R1"]


def test_station_validation_and_recent_limit():
    tram = TramSac()
    for invalid in [-1, 101, 1.5, True]:
        try:
            tram.xe_den("A", invalid)
            assert False
        except ValueError:
            pass
    for i in range(6):
        tram.xe_den(f"X{i}", 80)
        tram.goi_xe()
    assert len(tram.gan_day) == 5


def test_tariff_progressive():
    assert tien_sac(35) == 137500
    assert tien_sac(0) == 0
    assert tien_sac(10) == 35000


def test_ai_filter_does_not_mutate():
    source = [{"trang_thai": "xong"}, {"trang_thai": "dang_sac"}]
    result = bo_phien_xong(source)
    assert result == [{"trang_thai": "dang_sac"}]
    assert len(source) == 2
