# BÀI LÀM PHA 2 – HACKATHON 02 (TECHCARE)

- **Mã đề:** H02
- **Họ tên:** Thân Văn Minh Tuyến
- **Lớp:** CNTT4
- **Link repository:** https://github.com/monter182007-debug/CNTT4_CTDL-GT_H02
- **Công cụ AI đã dùng (ChatGPT/Claude/Gemini):Gemini**
- **Link trò chuyện (Share), mỗi cuộc trò chuyện một dòng:[share.gemini.google/LjLqIo4tg8kN](https://share.gemini.google/LjLqIo4tg8kN)**

## Câu 6. Hủy yêu cầu hỗ trợ khỏi hàng đợi

> Chấm trực tiếp trên file `techcare/hang_doi.py` (phương thức `huy_yeu_cau`).

- [X] huy_yeu_cau

## Câu 7. Kiểm thử bằng pytest

> Hai hàm test chấm trực tiếp trên file `techcare/test_huy_yeu_cau.py`.

### Kết quả chạy `python -m pytest -q test_huy_yeu_cau.py`

```text
PS C:\Users\admin\OneDrive\Documents\CNTT4_CTDL-GT_H02\techcare> python -m pytest -q test_huy_yeu_cau.py
..                                                                                                                              [100%]
2 passed in 0.02s
```

## Câu 8. Kiểm chứng và phân tích

### a) Kết quả chạy `python kiem_chung.py`

```text
TH1. Hàng đợi rỗng, gọi huy_yeu_cau('TC001')
   huy_yeu_cau trả False; to_list() = []; size() = 0; head is None: True; tail is None: True
TH2. Hàng đợi chỉ có TC001, hủy TC001
   huy_yeu_cau trả True; to_list() = []; size() = 0; head is None: True; tail is None: True
TH3. Hàng TC001, TC002, TC003; hủy phần tử cuối rồi thêm TC004
   huy_yeu_cau trả True; to_list() = ['TC001', 'TC002']; size() = 2; head is None: False; tail is None: False
   Sau khi thêm TC004: to_list() = ['TC001', 'TC002', 'TC004']; size() = 3; head is None: False; tail is None: False
TH4. Hàng TC001, TC002; gọi huy_yeu_cau('TC999') (không có trong hàng)
   huy_yeu_cau trả False; to_list() = ['TC001', 'TC002']; size() = 2; head is None: False; tail is None: False
```

| Trường hợp                                                 | Đúng/Sai | Nếu Sai: giải thích nguyên nhân                                                                                                                                                                                             |
| ------------------------------------------------------------- | ---------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| TH1. Hàng đợi rỗng                                        | Đúng     | Trả về False nếu ds [ ] ,size() = 0; head is None: True; tail is None: True                                                                                                                                                  |
| TH2. Hàng đợi chỉ có 1 phần tử và hủy phần tử đó | Đúng     | Trả về `True`, xóa đúng `TC001`, cập nhật `head = None`, `tail = None`, `size() = 0`                                                                                                                            |
| TH3. Hủy phần tử cuối hàng rồi thêm phần tử mới     | Đúng     | Hủy `TC003` trả về `True`, còn `['TC001', 'TC002']`, `size() = 2`; sau khi `enqueue('TC004')` thành `['TC001', 'TC002', 'TC004']`, `size() = 3`, chứng tỏ con trỏ `tail` đã được cập nhật đúng. |
| TH4. Hủy mã không tồn tại                                | Đúng     | Trả về`False`, giữ nguyên`['TC001', 'TC002']`,`size() = 2`,`head`và`tail`không bị sai lệch.                                                                                                                    |

### b) Phân tích độ phức tạp của `huy_yeu_cau`

| Bước                                                                | Độ phức tạp (xấu nhất) | Lý do (một câu)                                                                   |
| --------------------------------------------------------------------- | ---------------------------- | ------------------------------------------------------------------------------------ |
| Tìm Node cần hủy                                                   | O(n)                         | Trong trường hợp xấu nhất phải duyệt qua tối đa n node. |
| Gỡ Node khỏi danh sách liên kết (đã biết Node đứng trước) | O(1)                         | Chỉ cần cập nhật lại vài con trỏ liên kết                                   |
| Tổng thể `huy_yeu_cau()`                                          | O(n)                         | Chi phí duyệt tìm O(n) chi phối tổng thời gian thực thi (O(n) + O(1) = O(n)). |

Nếu sử dụng danh sách liên kết đôi thì độ phức tạp tổng thể có giảm không? Giải thích:

**Không giảm**, vẫn là **O(n)** trong trường hợp xấu nhất. Danh sách liên kết đôi chỉ giúp thao tác gỡ node khi **đã có sẵn tham chiếu tới node đó** nhanh hơn (không cần tìm node đứng trước), nhưng bước **tìm kiếm theo mã yêu cầu** trong hàng đợi chưa được lập chỉ mục vẫn phải duyệt tuyến tính tối đa qua n phần tử.
