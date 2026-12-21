"""Câu 7: Kiểm thử phương thức huy_yeu_cau với pytest."""
from hang_doi import LinkedQueue

def _tao_hang_doi_co_san(items):
    q = LinkedQueue()
    for item in items:
        q.enqueue(item)
    return q

def test_huy_yeu_cau_cuoi_hang():
    # PHA_2 (Câu 7a: xoá dòng assert False và viết kiểm thử)
    q = _tao_hang_doi_co_san(["YC1", "YC2", "YC3"])

    assert q.huy_yeu_cau("YC3") is True
    assert q.tail.value == "YC2"

    q.enqueue("YC4")
    assert q.tail.value == "YC4"
    ket_qua = [q.dequeue(), q.dequeue(), q.dequeue()]
    assert ket_qua == ["YC1", "YC2", "YC4"]
    assert q.head is None
    assert q.tail is None
    assert q._size == 0


def test_huy_yeu_cau_dau_hang():
    # PHA_2 (Câu 7b: xoá dòng assert False và viết kiểm thử)
    q = _tao_hang_doi_co_san(["YC1", "YC2"])

    assert q.huy_yeu_cau("YC1") is True
    assert q.head.value == "YC2"
    assert q.tail.value == "YC2"
    assert q._size == 1

    assert q.dequeue() == "YC2"
    assert q.head is None
    assert q.tail is None
    assert q._size == 0
