"""Tự kiểm tra nhanh các hàm cơ bản (đạt hết chưa chắc đã đủ điểm)."""
from hang_doi import LinkedQueue
from quan_ly_yeu_cau import QuanLyYeuCau
from de_quy import tong_chi_phi, la_doi_xung


def kiem_tra():
    # Kiểm tra LinkedQueue
    q = LinkedQueue()
    q.enqueue("TC001")
    assert q.to_list() == ["TC001"], "Lỗi enqueue() phần tử đầu tiên"
    assert q.size() == 1, "Lỗi size() sau enqueue đầu tiên"
    assert q.head is q.tail, "Lỗi head/tail sau enqueue đầu tiên"
    assert q.dequeue() == "TC001", "Lỗi dequeue() phần tử duy nhất"
    assert q.head is None and q.tail is None, "Lỗi head/tail sau khi lấy phần tử duy nhất"

    q.enqueue("TC001")
    q.enqueue("TC002")
    assert q.size() == 2, "Lỗi size() sau enqueue"
    assert q.dequeue() == "TC001", "Lỗi dequeue()"
    assert q.dequeue() == "TC002", "Lỗi dequeue() phần tử cuối"
    assert q.head is None and q.tail is None, "Lỗi head/tail sau khi rỗng"

    # Kiểm tra QuanLyYeuCau
    ql = QuanLyYeuCau()
    ql.them_yeu_cau("TC001")
    ql.them_yeu_cau("TC002")
    assert ql.hoan_tac() == "TC002", "Lỗi hoan_tac()"
    assert ql.ds_yeu_cau == ["TC001"], "Lỗi ds_yeu_cau sau hoan_tac()"
    assert ql.lam_lai() == "TC002", "Lỗi lam_lai()"
    assert ql.ds_yeu_cau == ["TC001", "TC002"], "Lỗi ds_yeu_cau sau lam_lai()"
    assert ql.xoa_yeu_cau("TC001") is True, "Lỗi xoa_yeu_cau()"
    assert ql.hoan_tac() == "TC001", "Lỗi hoan_tac() thao tác xóa"
    assert ql.ds_yeu_cau == ["TC001", "TC002"], "Lỗi khôi phục yêu cầu đã xóa"
    assert ql.lam_lai() == "TC001", "Lỗi lam_lai() thao tác xóa"
    assert ql.ds_yeu_cau == ["TC002"], "Lỗi làm lại thao tác xóa"

    # Kiểm tra đệ quy
    assert tong_chi_phi([100, 200, 150]) == 450, "Lỗi tong_chi_phi()"
    assert tong_chi_phi([]) == 0, "Lỗi tong_chi_phi([])"
    assert la_doi_xung("ABBA") is True, "Lỗi la_doi_xung độ dài chẵn"
    assert la_doi_xung("ABA") is True, "Lỗi la_doi_xung độ dài lẻ"
    assert la_doi_xung("") is True, "Lỗi la_doi_xung chuỗi rỗng"

    print("Đạt tất cả kiểm tra nhanh!")


if __name__ == "__main__":
    kiem_tra()
