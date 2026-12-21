# BÀI LÀM PHA 1 – HACKATHON 02 (TECHCARE)

- **Mã đề:** H02
- **Họ tên:** Trần Gia Huy
- **Lớp:** CNTT4
- **Link repository:** https://github.com/dangchoine-dev/TranGiaHuy_B25DTCN180_CTDL_minipro_ss12
- **Hệ điều hành (Windows/macOS):** Windows
- **Phiên bản Python (gõ `python --version`):** Python 3.14.5

## Câu 1. Phân tích độ phức tạp thuật toán


| Hàm              | Độ phức tạp thời gian (xấu nhất) | Lý do (một câu)                                                                                                                    |
| ----------------- | --------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------- |
| tim_yeu_cau       | O(n)                                    | Vòng lặp for duyệt tuần tự qua tối đa toàn bộ n phần tử của danh sách khi mã cần tìm ở cuối hoặc không tồn tại. |
| dem_yeu_cau_trung | O(n^2)                                  | Sử dụng hai vòng lặp for lồng nhau để so sánh từng cặp phần tử nên tổng số lần so sánh là n(n - 1)/2.               |
| kiem_tra_tat_ca   | O(n)                                    | Vòng lặp for phải duyệt qua tất cả n phần tử trong trường hợp toàn bộ yêu cầu đều có trạng thái "completed".      |

## Câu 2. Cài đặt hàng đợi bằng danh sách liên kết đơn

> Chấm trực tiếp trên file `techcare/hang_doi.py`. Đánh dấu `[x]` vào các mục đã hoàn thành.

- [X]  enqueue
- [X]  dequeue (gồm trường hợp hàng rỗng và lấy phần tử cuối cùng)
- [X]  size

## Câu 3. Quản lý yêu cầu với chức năng Hoàn tác

> Chấm trực tiếp trên file `techcare/quan_ly_yeu_cau.py`.

- [X]  them_yeu_cau
- [X]  xoa_yeu_cau
- [X]  hoan_tac

## Câu 4. Chức năng Làm lại

> Chấm trực tiếp trên file `techcare/quan_ly_yeu_cau.py`.

- [X]  hoan_tac đẩy thao tác vào _lam_lai
- [X]  lam_lai
- [X]  them_yeu_cau, xoa_yeu_cau xoá hết _lam_lai khi có thao tác mới

## Câu 5. Bài toán đệ quy

> Mục a và phần sửa hàm ở mục b chấm trực tiếp trên file `techcare/de_quy.py`.

- [X]  tong_chi_phi
- [X]  la_doi_xung (đã sửa trường hợp cơ sở)

### b) Chuỗi gây lỗi

```text
"ABBA"
```

### b) Tên lỗi Python báo

```text
IndexError: string index out of range
```

### b) Nguyên nhân

Hàm chỉ dừng khi độ dài chuỗi bằng 1 nên với chuỗi độ dài chẵn hoặc chuỗi rỗng, độ dài giảm về 0 nhưng vẫn lấy phần tử ma[0] gây lỗi.
