"""Nghiệp vụ bảng doanh số tháng của nhân viên bán hàng cửa hàng Thế Giới Di Động (TGDĐ) Quận 7.

Mỗi nhân viên là một list: [mã nhân viên, họ tên, doanh số tháng (triệu đồng)].
"""

SAMPLE_STAFF = [
    ["NV01", "Nguyễn Hải", 120],
    ["NV02", "Trần Mai", 95],
    ["NV03", "Lê Phong", 150],
    ["NV04", "Phạm Quỳnh", 95],
    ["NV05", "Đỗ Khoa", 60],
]


def make_staff():
    """Có sẵn. Trả về bản sao bảng mẫu."""
    return [s[:] for s in SAMPLE_STAFF]


def format_staff(s):
    """Có sẵn. "NV03 | Lê Phong | 150 triệu"."""
    return f"{s[0]} | {s[1]} | {s[2]} triệu"


def parse_positive(text, message):
    """Có sẵn. Đổi chuỗi thành số nguyên dương; sai báo ValueError(message)."""
    text = text.strip()
    if not text.isdigit() or int(text) == 0:
        raise ValueError(message)
    return int(text)


def find_staff(staff, code):
    code = code.strip().upper()

    for s in staff:
        if s[0].upper() == code:
            return s

    return None


def add_sales(staff, code, amount_text):
    """Cộng doanh số đơn mới cho nhân viên, trả về nhân viên đó. Lỗi (bảng giữ nguyên):
    "Không có nhân viên <MÃ>", "Doanh số phải là số nguyên dương"."""
    nv=find_staff(staff,code)
    if nv is None:
        raise ValueError(f"Không có nhân viên {code.strip().upper()}")
    amount = parse_positive(
        amount_text,
        "Doanh số phải là số nguyên dương"
    )

    nv[2] += amount
    return nv


def remove_staff(staff, code):
    """Xóa nhân viên nghỉ việc, trả về nhân viên đã xóa; không có báo ValueError("Không có nhân viên <MÃ>")."""
    nv=find_staff(staff,code)
    if nv is None:
            raise ValueError(f"Không có nhân viên {code.strip().upper()}")
    staff.remove(nv)
    return nv


def ranking(staff):
    return sorted(staff, key=lambda s: s[2], reverse=True)


def best_and_worst(staff):
    if len(staff) == 0:
        return None, None

    cao = thap = staff[0]

    for s in staff:
        if s[2] > cao[2]:
            cao = s

        if s[2] < thap[2]:
            thap = s

    return cao, thap


def count_kpi(staff, threshold_text):
    threshold = parse_positive(
        threshold_text,
        "Ngưỡng KPI phải là số nguyên dương"
    )

    dem = 0

    for s in staff:
        if s[2] >= threshold:
            dem += 1

    return dem


def average_sales(staff):
    if len(staff) == 0:
        return None

    tong = 0

    for s in staff:
        tong += s[2]

    return tong / len(staff)