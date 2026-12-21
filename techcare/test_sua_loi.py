from hang_doi import LinkedQueue
from quan_ly_yeu_cau import QuanLyYeuCau


def test_enqueue_first_item_and_reuse_empty_queue():
    q = LinkedQueue()
    q.enqueue("YC1")

    assert q.to_list() == ["YC1"]
    assert q.size() == 1
    assert q.head is q.tail

    assert q.dequeue() == "YC1"
    assert q.head is None
    assert q.tail is None
    assert q.size() == 0

    q.enqueue("YC2")
    assert q.to_list() == ["YC2"]
    assert q.head is q.tail
    assert q.size() == 1


def test_redo_undo_add_and_delete():
    ql = QuanLyYeuCau()
    ql.them_yeu_cau("YC1")
    ql.them_yeu_cau("YC2")

    assert ql.hoan_tac() == "YC2"
    assert ql.ds_yeu_cau == ["YC1"]
    assert ql.lam_lai() == "YC2"
    assert ql.ds_yeu_cau == ["YC1", "YC2"]

    assert ql.xoa_yeu_cau("YC1") is True
    assert ql.ds_yeu_cau == ["YC2"]
    assert ql.hoan_tac() == "YC1"
    assert ql.ds_yeu_cau == ["YC1", "YC2"]
    assert ql.lam_lai() == "YC1"
    assert ql.ds_yeu_cau == ["YC2"]


def test_new_operation_clears_redo_history():
    ql = QuanLyYeuCau()
    ql.them_yeu_cau("YC1")
    assert ql.hoan_tac() == "YC1"

    ql.them_yeu_cau("YC2")
    assert ql.lam_lai() is None
    assert ql.ds_yeu_cau == ["YC2"]
