# Phân tích và thiết kế: Bảng doanh số TGDĐ

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem bảng | Lựa chọn (str): 1 hoặc 2 | Danh sách nhân viên theo thứ tự ban đầu hoặc doanh số giảm dần | Bảng rỗng: `Chưa có nhân viên nào.`; chọn sai: `Lựa chọn không hợp lệ.` |
| 2. Cập nhật | Mã nhân viên (str), doanh số mới (str) hoặc mã nhân viên cần xóa (str) | Cập nhật doanh số hoặc xóa nhân viên thành công | Không có mã: `Lỗi: Không có nhân viên <MÃ>`; doanh số sai: `Doanh số phải là số nguyên dương` |
| 3. Cao nhất và thấp nhất | Không cần nhập | In nhân viên có doanh số cao nhất và thấp nhất | Bảng rỗng: `Chưa có nhân viên nào.` |
| 4. Thống kê | Lựa chọn (str), ngưỡng KPI (str) nếu chọn 1 | Số nhân viên đạt KPI hoặc doanh số trung bình | Bảng rỗng: `Chưa có nhân viên nào.`; ngưỡng sai: `Ngưỡng KPI phải là số nguyên dương` |
| Menu chính, menu phụ | Lựa chọn (str) | Thực hiện chức năng tương ứng | Menu chính: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.`; menu phụ: `Lựa chọn không hợp lệ.` |

## 2. Luồng chương trình

1. Tạo danh sách nhân viên bằng `make_staff()`.
2. Hiển thị menu chính và nhận lựa chọn.
3. Thực hiện chức năng tương ứng:
   - Chức năng 1: Xem bảng theo thứ tự ban đầu hoặc xếp hạng doanh số.
   - Chức năng 2: Cộng doanh số hoặc xóa nhân viên.
   - Chức năng 3: Tìm nhân viên cao nhất và thấp nhất.
   - Chức năng 4: Đếm nhân viên đạt KPI hoặc tính doanh số trung bình.
   - Chức năng 5: In lời chào và kết thúc chương trình.
4. Nếu nhập sai, thông báo lỗi và quay lại menu.
5. Tiếp tục hiển thị menu cho đến khi người dùng chọn thoát.

## 3. Xếp hạng: sort() hay sorted()

Chọn `sorted()` vì tạo danh sách mới, không làm thay đổi thứ tự ban đầu của danh sách nhân viên.

```python
return sorted(staff, key=lambda s: s[2], reverse=True)
```

- `key=lambda s: s[2]`: Sắp xếp theo doanh số.
- `reverse=True`: Sắp xếp giảm dần.
- Nếu doanh số bằng nhau, Python giữ nguyên thứ tự ban đầu (sắp xếp ổn định).

## 4. Cao nhất và thấp nhất trong một lượt

| Cách | Big-O thời gian | Bộ nhớ phụ |
|---|---|---|
| Một lượt duyệt | O(n) | O(1) |
| Sắp xếp rồi lấy đầu, cuối | O(n log n) | O(n) |

**Lựa chọn:** Dùng một lượt duyệt vì nhanh hơn, tiết kiệm bộ nhớ và đáp ứng yêu cầu tìm cao nhất, thấp nhất trong một lượt. Dùng `>` và `<` để khi doanh số bằng nhau, nhân viên đứng trước được giữ lại.