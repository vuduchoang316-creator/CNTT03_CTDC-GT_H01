# BÀI LÀM PHA 1 – HACKATHON 01

- **Mã đề:** 09
- **Họ tên: Vũ Đức Hoàng**
- **Lớp: CNTT03**
- **Link repository:[github.com/vuduchoang316-creator/CNTT03_CTDC-GT_H01](https://github.com/vuduchoang316-creator/CNTT03_CTDC-GT_H01)**
- **Hệ điều hành (Windows/macOS):Windows **
- **Phiên bản Python (gõ `python --version`):Python 3.11.9**

## 4.1. Phân tích độ phức tạp

| Hàm           | Độ phức tạp thời gian (xấu nhất) | Lý do (một câu)                                                                                                                                                                              |
| -------------- | --------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| tim_khach_tiem | O(n)                                    | Vì với trường hợp xấu nhất là không tìm thấy mã thì phải duyệt toàn bộ danh sách                                                                                              |
| loc_trung      | O(n)                                    | Vì với trường hợp xấu nhất mã trùng nằm ở cuối hoặc không được tìm thấy thì hàm phải duyệt toàn bộ danh sách để tìm ra được lịch trùng                        |
| goi_het        | O(n)                                    | Vì với hàm này sẽ gọi hết toàn bộ những phần tử có trong mảng ra ngoài để thực hiện xử lý , điều kiện dừng cũng là đến khi danh sách không còn phần tử nào  |

## 4.2. Hàng khách tiêm chờ tiêm

> Chấm trực tiếp trên file vaxpoint/hang_doi.py. Đánh dấu `[x]` vào các mục đã làm để tự kiểm tra.

- [X] enqueue
- [X] dequeue (gồm trường hợp hàng rỗng và lấy phần tử cuối cùng)
- [X] size

## 4.3. Lịch tiêm có nút Hoàn tác

> Chấm trực tiếp trên file vaxpoint/lich_tiem.py.

- [X] huy_tiem
- [X] hoan_tac

## 4.4. Nút Làm lại

> Chấm trực tiếp trên file vaxpoint/lich_tiem.py.

- [X] hoan_tac đẩy thao tác vào _lam_lai
- [X] lam_lai
- [X] dat_tiem, huy_tiem xoá hết các thao tác chờ làm lại

## 4.5. Đệ quy

> Mục a và phần sửa hàm ở mục b chấm trực tiếp trên file vaxpoint/de_quy.py.

### b) Mã làm hàm la_doi_xung lỗi

```text
if len(ma) == 1
```

### b) Tên lỗi Python báo

```text
IndexError: string index out of range
```

### b) Nguyên nhân

(Viết 1-2 câu – xoá dòng này)

Nguyên nhân là do đặt sai trường hợp cơ sở dẫn để chưa kiểm tra trạng thái rỗng của toàn bộ mã
