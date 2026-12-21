"""Câu 5: Bài toán đệ quy và sửa lỗi hàm kiểm tra chuỗi đối xứng.

KHÔNG dùng vòng lặp for/while, list comprehension, map(), reduce(), sum().
"""


def tong_chi_phi(ds_chi_phi):
    if not ds_chi_phi:
        return 0
    return ds_chi_phi[0] + tong_chi_phi(ds_chi_phi[1:])


def la_doi_xung(ma):
    if len(ma) <= 1:
        return True
    if ma[0] != ma[-1]:
        return False
    return la_doi_xung(ma[1:-1])
