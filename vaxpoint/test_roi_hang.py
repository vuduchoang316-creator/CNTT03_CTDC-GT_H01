"""Mục 4.7 (Pha 2): kiểm thử phương thức roi_hang của LinkedQueue.
Chạy trong thư mục vaxpoint: python -m pytest -q test_roi_hang.py
Khi viết thân hàm test, xoá dòng assert False đi kèm.
"""

from hang_doi import LinkedQueue


def test_roi_khach_tiem_cuoi_hang():
    # Tao hang doi moi
    hang = LinkedQueue()

    # Them 3 khach tiem
    hang.enqueue("VX-111")
    hang.enqueue("VX-222")
    hang.enqueue("VX-333")

    # Cho khach cuoi hang roi hang
    ket_qua = hang.roi_hang("VX-333")

    # Kiem tra ket qua xoa
    assert ket_qua == True

    # Them 1 khach tiem moi
    hang.enqueue("VX-444")

    # Kiem tra thu tu khach tiem trong hang
    assert hang.to_list() == ["VX-111", "VX-222", "VX-444"]


def test_roi_khach_tiem_dau_hang():
    # Tao hang doi moi
    hang = LinkedQueue()

    # Them 2 khach tiem
    hang.enqueue("VX-111")
    hang.enqueue("VX-222")

    # Cho khach dau hang roi hang
    ket_qua = hang.roi_hang("VX-111")

    # Kiem tra gia tri roi_hang tra ve
    assert ket_qua == True

    # Kiem tra khach tiep theo duoc dequeue
    assert hang.dequeue() == "VX-222"

