"""Lịch suất chiếu trong ngày của CGV: xem theo nhiều tiêu chí bằng sorted và khóa tuple, đặt vé."""


def make_shows():
    """Có sẵn. Dữ liệu mẫu: list các suất [mã, phim, giờ, phòng, ghế trống] theo thứ tự lên lịch."""
    return [["S01", "Lật Mặt 8", "19:30", 3, 42], ["S02", "Doraemon", "09:15", 1, 120],
            ["S03", "Lật Mặt 8", "09:15", 2, 42], ["S04", "Mai", "21:50", 1, 0],
            ["S05", "Doraemon", "14:00", 2, 80], ["S06", "Mai", "19:30", 1, 42]]


def check_criterion(text):
    """Tiêu chí "1" (giờ), "2" (ghế trống), "3" (phim); trả chuỗi đã bỏ khoảng trắng; sai thì ValueError."""
    cleaned = str(text).strip()
    if cleaned not in ("1", "2", "3"):
        raise ValueError("Tiêu chí phải là 1, 2 hoặc 3")
    return cleaned


def sort_shows(shows, criterion):
    """List MỚI các suất xếp theo tiêu chí (một lần sorted với khóa tuple, không dùng reverse; không sửa shows).

    "1": giờ tăng, cùng giờ thì phòng tăng.
    "2": ghế trống giảm, cùng ghế thì giờ tăng, rồi phòng tăng.
    "3": tên phim A-Z, cùng phim thì giờ tăng.
    """
    mode = check_criterion(criterion)
    if mode == "1":
        # Khóa tuple: giờ tăng, cùng giờ phòng tăng
        return sorted(shows, key=lambda s: (s[2], s[3]))
    if mode == "2":
        # Khóa tuple: đổi dấu -s[4] để ghế trống giảm, cùng ghế giờ tăng rồi phòng tăng
        return sorted(shows, key=lambda s: (-s[4], s[2], s[3]))
    # mode == "3": tên phim A-Z, cùng phim giờ tăng
    return sorted(shows, key=lambda s: (s[1], s[2]))


def find_show(shows, code):
    """Suất có mã code (không phân biệt hoa thường); không có thì ValueError."""
    norm_code = str(code).strip().upper()
    for show in shows:
        if show[0].upper() == norm_code:
            return show
    raise ValueError(f"Không có suất {norm_code}")


def book(shows, code, seats_text):
    """Đặt vé: trừ số ghế trống của suất; trả (mã, ghế còn lại)."""
    show = find_show(shows, code)
    norm_code = show[0]
    available = show[4]
    if available <= 0:
        raise ValueError(f"Suất {norm_code} đã hết vé")

    raw = str(seats_text).strip()
    if not raw.isdigit():
        raise ValueError(f"Số vé phải từ 1 đến {available}")
    qty = int(raw)
    if qty < 1 or qty > available:
        raise ValueError(f"Số vé phải từ 1 đến {available}")

    show[4] = available - qty
    return (norm_code, show[4])


def still_open(shows):
    """List MỚI các suất còn ghế trống, xếp như tiêu chí "1"."""
    open_shows = [s for s in shows if s[4] > 0]
    return sort_shows(open_shows, "1")
