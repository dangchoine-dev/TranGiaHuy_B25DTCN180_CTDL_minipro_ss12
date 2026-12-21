"""Câu 7: Kiểm thử phương thức huy_yeu_cau với pytest."""
from hang_doi import LinkedQueue


def test_huy_yeu_cau_cuoi_hang():
    q = LinkedQueue()
    q.enqueue("TC001")
    q.enqueue("TC002")
    q.enqueue("TC003")
    assert q.huy_yeu_cau("TC003") is True
    q.enqueue("TC004")
    assert q.to_list() == ["TC001", "TC002", "TC004"]
    assert q.size() == 3
    assert q.tail.value == "TC004"
    assert q.dequeue() == "TC001"
    assert q.dequeue() == "TC002"
    assert q.dequeue() == "TC004"
    assert q.is_empty() is True


def test_huy_yeu_cau_dau_hang():
    q = LinkedQueue()
    q.enqueue("TC001")
    q.enqueue("TC002")
    assert q.huy_yeu_cau("TC001") is True
    assert q.size() == 1
    assert q.dequeue() == "TC002"
    assert q.is_empty() is True