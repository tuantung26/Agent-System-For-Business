LEAVE_DAYS = {"mai": 8, "an": 6, "linh": 10}


def leave_policy(user):
    days = 12 if user.tenant == "acme" else 14
    return f"Chính sách {user.tenant.upper()}: {days} ngày phép/năm. Đăng ký trước ít nhất 3 ngày."
