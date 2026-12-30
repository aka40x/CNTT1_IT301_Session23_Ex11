"""Tìm kỳ nghỉ k đêm liên tiếp rẻ nhất trong bảng giá từng đêm trên iVIVU: cửa sổ trượt kích thước cố định."""


def window_totals(nightly, k):
    """Tổng giá của mọi kỳ nghỉ k đêm liên tiếp; k > số đêm trả []; k <= 0 báo ValueError("số đêm phải lớn hơn 0")."""
    if k <= 0:  # kiểm tra k trước mọi thứ khác, kể cả khi bảng giá rỗng
        raise ValueError("số đêm phải lớn hơn 0")
    night_count = len(nightly)
    if k > night_count:  # không đủ đêm cho một kỳ nghỉ nào
        return []

    total = 0
    for i in range(k):  # kỳ nghỉ đầu tiên: cộng k đêm đúng một lần
        total += nightly[i]
    totals = [total]

    for i in range(k, night_count):
        # Trượt một ngày: cộng đêm mới nightly[i], trừ đêm cũ nightly[i - k]; không cộng lại cả cửa sổ.
        total += nightly[i] - nightly[i - k]
        totals.append(total)
    return totals


def cheapest_stay(nightly, k):
    """Trả (ngày nhận phòng, tổng giá) của kỳ nghỉ k đêm rẻ nhất, bằng giá thì lấy ngày sớm nhất; không có kỳ nào thì None."""
    totals = window_totals(nightly, k)
    if not totals:
        return None

    best_day = 0
    best_total = totals[0]
    for day in range(1, len(totals)):
        # So sánh nghiêm ngặt (<): bằng giá thì giữ ngày đã chọn, tức ngày nhận phòng sớm nhất.
        if totals[day] < best_total:
            best_day = day
            best_total = totals[day]
    return best_day, best_total


def stays_within(nightly, k, budget):
    """List ngày nhận phòng (tăng dần) của các kỳ nghỉ k đêm có tổng giá không vượt budget."""
    totals = window_totals(nightly, k)
    days = []
    for day in range(len(totals)):
        if totals[day] <= budget:  # bằng ngân sách vẫn tính là vừa
            days.append(day)
    return days


def stay_report(nightly, k, budget):
    """Hai dòng báo cáo cho khách; bảng giá không đủ k đêm thì trả một dòng thông báo."""
    cheapest = cheapest_stay(nightly, k)  # k <= 0 báo ValueError ngay ở đây
    if cheapest is None:
        return [f"{k} đêm: bảng giá chỉ có {len(nightly)} đêm"]

    best_day, best_total = cheapest
    days = stays_within(nightly, k, budget)
    if days:
        days_text = ", ".join(str(day) for day in days)
    else:
        days_text = "không có ngày nào"
    return [
        f"{k} đêm rẻ nhất: nhận ngày {best_day}, tổng {best_total}",
        f"Vừa ngân sách {budget}: nhận ngày {days_text}",
    ]


if __name__ == "__main__":
    nightly = [800, 800, 950, 1200, 1200, 800, 750, 750, 800, 950, 1300, 1300, 850, 700]
    for k, budget in [(3, 2500), (3, 2000), (14, 14000), (15, 9999)]:
        for line in stay_report(nightly, k, budget):
            print(line)
    try:
        stay_report(nightly, 0, 1000)
    except ValueError as error:
        print("Lỗi:", error)
