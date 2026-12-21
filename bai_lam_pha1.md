# BÀI LÀM PHA 1 – HACKATHON 02 (TECHCARE)

- **Mã đề:** H02
- **Họ tên: Thân Văn Minh Tuyến**
- **Lớp: CNTT4**
- **Link repository:** https://github.com/monter182007-debug/CNTT4_CTDL-GT_H02
- **Hệ điều hành (Windows/macOS):Windows 10 Pro/2009/64-bit**
- **Phiên bản Python (gõ `python --version`):Python 3.14.5**

## Câu 1. Phân tích độ phức tạp thuật toán

| Hàm              | Độ phức tạp thời gian (xấu nhất) | Lý do (một câu)                                                                                 |
| ----------------- | --------------------------------------- | -------------------------------------------------------------------------------------------------- |
| tim_yeu_cau       | O(n)                                    | Trường hợp xấu nhất phải duyệt toàn bộ danh sách nếu mã cần tìm không có hoặc ở cuối danh sách. |
| dem_yeu_cau_trung | O(n^2)                                  | Hàm so sánh từng cặp phần tử bằng hai vòng lặp lồng nhau. |
| kiem_tra_tat_ca   | O(n)                                    | Trường hợp xấu nhất phải kiểm tra tất cả yêu cầu khi chúng đều có trạng thái `completed`. |

## Câu 2. Cài đặt hàng đợi bằng danh sách liên kết đơn

> Chấm trực tiếp trên file `techcare/hang_doi.py`. Đánh dấu `[x]` vào các mục đã hoàn thành.

- [X] enqueue
- [X] dequeue (gồm trường hợp hàng rỗng và lấy phần tử cuối cùng)
- [X] size

## Câu 3. Quản lý yêu cầu với chức năng Hoàn tác

> Chấm trực tiếp trên file `techcare/quan_ly_yeu_cau.py`.

- [X] them_yeu_cau
- [X] xoa_yeu_cau
- [X] hoan_tac

## Câu 4. Chức năng Làm lại

> Chấm trực tiếp trên file `techcare/quan_ly_yeu_cau.py`.

- [X] hoan_tac đẩy thao tác vào _lam_lai
- [X] lam_lai
- [X] them_yeu_cau, xoa_yeu_cau xoá hết _lam_lai khi có thao tác mới

## Câu 5. Bài toán đệ quy

> Mục a và phần sửa hàm ở mục b chấm trực tiếp trên file `techcare/de_quy.py`.

- [X] tong_chi_phi
- [X] la_doi_xung (đã sửa trường hợp cơ sở)

### b) Chuỗi gây lỗi

```text
if len(ma) == 1:
```

### b) Tên lỗi Python báo

```text
IndexError: string index out of range
```

### b) Nguyên nhân

(Viết 1-2 câu – xoá dòng này)

Điều kiện `len(ma) == 1` không xử lý chuỗi rỗng. Với chuỗi có độ dài chẵn, việc cắt hai đầu liên tiếp có thể tạo ra chuỗi rỗng, sau đó truy cập `ma[0]` và `ma[-1]` gây `IndexError`; điều kiện đúng là `len(ma) <= 1`.
