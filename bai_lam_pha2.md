# BÀI LÀM PHA 2 – HACKATHON 01

- **Mã đề:** 09
- **Họ tên: Vũ Đức Hoàng**
- **Lớp:CNTT03**
- **Link repository:[github.com/vuduchoang316-creator/CNTT03_CTDC-GT_H01](https://github.com/vuduchoang316-creator/CNTT03_CTDC-GT_H01)**
- **Công cụ AI đã dùng (ChatGPT/Claude/Gemini): ChatGPT**
- **Link trò chuyện (Share), mỗi cuộc trò chuyện một dòng:[chatgpt.com/s/t_6b29e3ebe9b08191aea898c73d39ea39
  ](https://chatgpt.com/s/t_6b29e3ebe9b08191aea898c73d39ea39)[chatgpt.com/s/t_6b29e63a410081918abfe74439dc2e8f](https://chatgpt.com/s/t_6b29e63a410081918abfe74439dc2e8f)**

## 4.6. Khách tiêm rời hàng chờ

> Chấm trực tiếp trên file vaxpoint/hang_doi.py (phương thức roi_hang).

- [X] roi_hang

## 4.7. Kiểm thử roi_hang với pytest

> Hai hàm test chấm trực tiếp trên file vaxpoint/test_roi_hang.py.

### Kết quả chạy python -m pytest -q test_roi_hang.py

```text
2 passed in 0.02s
```

## 4.8. Kiểm chứng và phân tích

### a) Kết quả chạy python kiem_chung.py

```text
TH1. Hàng rỗng, gọi roi_hang("VX-111")
   roi_hang trả False; to_list() = []; size() = 0; head is None: True; tail is None: True
TH2. Hàng chỉ có VX-111, khách tiêm đó rời hàng
   roi_hang trả True; to_list() = []; size() = 0; head is None: True; tail is None: True
TH3. Hàng VX-111, VX-222, VX-333; khách tiêm cuối rời hàng, sau đó thêm VX-444
   roi_hang trả True; to_list() = ['VX-111', 'VX-222']; size() = 2; head is None: False; tail is None: False
   Sau khi thêm VX-444: to_list() = ['VX-111', 'VX-222', 'VX-444']; size() = 3; head is None: False; tail is None: False
TH4. Hàng VX-111, VX-222; gọi roi_hang("VX-999") (không có trong hàng)
   roi_hang trả False; to_list() = ['VX-111', 'VX-222']; size() = 2; head is None: False; tail is None: False
```

| Trường hợp                                                          | Đúng/Sai so với Mục 4.6 | Nếu Sai: chỗ sai |
| ---------------------------------------------------------------------- | --------------------------- | ------------------ |
| TH1. Hàng rỗng                                                       | Đúng                      |                    |
| TH2. Hàng chỉ có 1 khách tiêm, khách tiêm đó rời hàng       | Đúng                      |                    |
| TH3. Khách tiêm cuối rời hàng, sau đó thêm 1 khách tiêm mới | Đúng                      |                    |
| TH4. Mã tiêm chủng không có trong hàng                           | Đúng                      |                    |

### b) Độ phức tạp của roi_hang

| Bước                                                              | Độ phức tạp (xấu nhất) | Lý do (một câu)                                                                                                                                                                                                                                         |
| ------------------------------------------------------------------- | ---------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Tìm node có giá trị value                                       | O(n)                         | Phải duyệt lần lượt các node từ head đến khi tìm thấy node có giá trị bằng value hoặc đến cuối hàng. Trong trường hợp xấu nhất phải duyệt toàn bộ n node.                                                                    |
| Gỡ node khỏi hàng (đã biết node đó và node đứng trước) | O(1)                         | Khi đã xác định được node cần xóa và node đứng trước nó, chỉ cần thay đổi các liên kết `next`, cập nhật `head` hoặc `tail` nếu cần và giảm `_size` đi 1. Các thao tác này có thời gian thực hiện hằng số. |

Đổi sang danh sách liên kết đôi, độ phức tạp của cả roi_hang có giảm không? Vì sao?

Đổi sang danh sách liên kết đôi độ phức tạp không giảm vì , toàn bộ thao tác đều là phải duyệt qua toàn bộ các phần tử để rời hàng , về bộ nhớ thì đều tăng tuyến tính với n phần tử .
