# BÀI LÀM PHA 2 – HACKATHON 02 (TECHCARE)

- **Mã đề:** H02
- **Họ tên:** Trần Gia Huy
- **Lớp:** CNTT4
- **Link repository:** https://github.com/dangchoine-dev/TranGiaHuy_B25DTCN180_CTDL_minipro_ss12
- **Công cụ AI đã dùng (ChatGPT/Claude/Gemini):** Gemini
- **Link trò chuyện (Share), mỗi cuộc trò chuyện một dòng:**

## Câu 6. Hủy yêu cầu hỗ trợ khỏi hàng đợi

> Chấm trực tiếp trên file `techcare/hang_doi.py` (phương thức `huy_yeu_cau`).

- [x] huy_yeu_cau

## Câu 7. Kiểm thử bằng pytest

> Hai hàm test chấm trực tiếp trên file `techcare/test_huy_yeu_cau.py`.

### Kết quả chạy `python -m pytest -q test_huy_yeu_cau.py`

```text
2 passed in 0.01s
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

| Trường hợp | Đúng/Sai | Nếu Sai: giải thích nguyên nhân |
|---|---|---|
| TH1. Hàng đợi rỗng | Đúng | |
| TH2. Hàng đợi chỉ có 1 phần tử và hủy phần tử đó | Đúng | |
| TH3. Hủy phần tử cuối hàng rồi thêm phần tử mới | Đúng | |
| TH4. Hủy mã không tồn tại | Đúng | |

### b) Phân tích độ phức tạp của `huy_yeu_cau`

| Bước | Độ phức tạp (xấu nhất) | Lý do (một câu) |
|---|---|---|
| Tìm Node cần hủy | O(n) | Duyệt tuần tự từ đầu hàng đợi qua tối đa n phần tử. |
| Gỡ Node khỏi danh sách liên kết (đã biết Node đứng trước) | O(1) | Chỉ cần đổi con trỏ liên kết sang node kế tiếp. |
| Tổng thể `huy_yeu_cau()` | O(n) | Gồm bước tìm kiếm O(n) cộng với bước gỡ node O(1). |

Nếu sử dụng danh sách liên kết đôi thì độ phức tạp tổng thể có giảm không? Giải thích:

Không giảm, vẫn là O(n) vì bước tìm kiếm theo mã vẫn phải duyệt tuần tự từ đầu danh sách.