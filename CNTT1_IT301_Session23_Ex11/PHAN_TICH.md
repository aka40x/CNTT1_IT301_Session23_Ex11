# Phân tích và thiết kế: kỳ nghỉ k đêm rẻ nhất

Họ tên: Trinh Huy Hoang
Lớp: CNTT1

Bảng giá dùng chung cho các phần dưới (14 đêm, đơn vị nghìn đồng):
`nightly = [800, 800, 950, 1200, 1200, 800, 750, 750, 800, 950, 1300, 1300, 850, 700]`

## 1. Input / Output

Quy ước kiểu: `nightly` là `list[int]` (giá mỗi đêm, có thể rỗng), `k` là `int`, `budget` là `int`.

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `window_totals` | `nightly: list[int]`, `k: int` | `list[int]` dài `n - k + 1`; phần tử d là tổng k đêm từ ngày d. Ví dụ k = 3 trên bảng giá trên: `[2550, 2950, 3350, 3200, 2750, 2300, 2300, 2500, 3050, 3550, 3450, 2850]` | Bẫy 2 (k > n, kể cả bảng rỗng): `[]`. Bẫy 3 (k ≤ 0): `ValueError("số đêm phải lớn hơn 0")`, kiểm tra trước cả việc bảng rỗng. Bẫy 4: k = 1 trả đúng bảng giá, k = n trả một phần tử (tổng cả bảng, 13150). Bẫy 5: 365.000 đêm, k = 90.000 trả 275.001 phần tử. Bẫy 1 không ảnh hưởng hàm này (chỉ tính tổng, chưa chọn ngày). |
| `cheapest_stay` | `nightly: list[int]`, `k: int` | `tuple[int, int]` = (ngày nhận phòng, tổng giá), ví dụ `(5, 2300)` | Bẫy 1: bằng giá lấy ngày sớm nhất, `[500, 300, 300, 500, 300, 300]` với k = 2 trả `(1, 600)` (ngày 1 và ngày 4 cùng 600). Bẫy 2: `None`. Bẫy 3: `ValueError` (do gọi `window_totals`). Bẫy 4: k = 1 trả `(13, 700)` trên bảng giá trên, k = n trả `(0, 13150)`. Bẫy 5: xong trong 0,03 s. |
| `stays_within` | `nightly: list[int]`, `k: int`, `budget: int` | `list[int]` ngày nhận phòng tăng dần, ví dụ k = 3, budget 2500: `[5, 6, 7]` | Bẫy 1: tổng bằng ngân sách vẫn tính (budget 2300 trả `[5, 6]`, budget 2299 trả `[]`). Bẫy 2: `[]`. Bẫy 3: `ValueError`. Bẫy 4: k = n, budget 14000 trả `[0]`. Không ngày nào vừa: `[]`. |
| `stay_report` | `nightly: list[int]`, `k: int`, `budget: int` | `list[str]` hai dòng: `3 đêm rẻ nhất: nhận ngày 5, tổng 2300` và `Vừa ngân sách 2500: nhận ngày 5, 6, 7` | Không ngày nào vừa: dòng hai ghi `nhận ngày không có ngày nào`. Bẫy 2 (k > n hoặc bảng rỗng): đúng một dòng, ví dụ `15 đêm: bảng giá chỉ có 14 đêm`, bảng rỗng ra `2 đêm: bảng giá chỉ có 0 đêm`. Bẫy 3: `ValueError` (k được kiểm tra trước khi xét độ dài bảng). |

## 2. Quy trình bốn bước

1. **Lời giải tính lại từ đầu.** Với mỗi ngày nhận phòng d từ 0 đến n − k, cộng lần lượt `nightly[d]` đến `nightly[d + k - 1]` rồi ghi lại tổng. Có n − k + 1 kỳ nghỉ, mỗi kỳ cộng k − 1 lần giữa k giá.
2. **Phần việc lặp thừa giữa hai kỳ nghỉ liền nhau.** Kỳ nghỉ d gồm các đêm d, d + 1, ..., d + k − 1; kỳ nghỉ d + 1 gồm d + 1, ..., d + k. Hai kỳ chung k − 1 đêm (từ d + 1 đến d + k − 1), nhưng cách tính lại cộng chúng lại từ đầu ở mỗi kỳ. Khác nhau chỉ có hai đêm: đêm d rời đi, đêm d + k đi vào.
3. **Kỹ thuật bỏ phần lặp.** Cửa sổ trượt kích thước cố định: tính tổng kỳ nghỉ đầu một lần, sau đó mỗi lần dời một ngày thì `tổng mới = tổng cũ + nightly[i] - nightly[i - k]` (i là đêm mới đi vào). Phần chung k − 1 đêm không bao giờ phải cộng lại. Hàm chọn ngày rẻ nhất chỉ duyệt một lượt danh sách tổng và so sánh nghiêm ngặt (`<`) để bằng giá thì giữ ngày đầu.
4. **Cách đối chiếu.** So với cách tính lại `[sum(a[i:i + k]) for i in range(len(a) - k + 1)]` trên dữ liệu ngẫu nhiên: 6 test có sẵn (trong đó `test_doi_chieu_cach_tinh_lai` chạy 300 ca) đều xanh, và tôi chạy thêm 40.000 ca ngẫu nhiên (bảng giá rỗng đến 25 đêm, k từ 1 đến 28, nhiều giá trùng, có giá 0) so cả bốn hàm với vét cạn, không có ca sai. Ngoài ra đối chiếu tay bảng ở mục 4 với kịch bản của đề.

## 3. Giải thuật window_totals và lưu đồ

- B1. Nếu `k <= 0` thì báo `ValueError("số đêm phải lớn hơn 0")` và dừng (làm trước mọi việc khác, kể cả khi bảng giá rỗng).
- B2. Đặt `n = len(nightly)`. Nếu `k > n` thì trả `[]` (không có kỳ nghỉ nào).
- B3. Đặt `total = 0`, cộng `nightly[0]`, `nightly[1]`, ..., `nightly[k - 1]` vào `total` (đúng một lần, trước vòng trượt). Đặt `totals = [total]` (kỳ nghỉ ngày 0).
- B4. Cho `i` chạy từ `k` đến `n - 1`: `total = total + nightly[i] - nightly[i - k]`, rồi thêm `total` vào cuối `totals`.
- B5. Trả `totals` (có `n - k + 1` phần tử).

```mermaid
flowchart TD
    A(["Bắt đầu: nightly, k"]) --> B{"k <= 0 ?"}
    B -- "Có" --> C[/"Báo ValueError: số đêm phải lớn hơn 0"/]
    B -- "Không" --> D["n = len(nightly)"]
    D --> E{"k > n ?"}
    E -- "Có" --> F[/"Trả danh sách rỗng"/]
    E -- "Không" --> G["total = tổng k đêm đầu (cộng một lần)"]
    G --> H["totals = [total]"]
    H --> I["i = k"]
    I --> J{"i < n ?"}
    J -- "Không" --> K[/"Trả totals"/]
    J -- "Có" --> L["total = total + nightly[i] - nightly[i - k]"]
    L --> M["Thêm total vào totals"]
    M --> N["i = i + 1"]
    N --> J
```

Chọn ngày rẻ nhất (`cheapest_stay`) làm trên `totals`: đặt ngày tốt nhất là 0 với tổng `totals[0]`; với mỗi ngày tiếp theo, chỉ khi `totals[day] < tổng tốt nhất` (nhỏ hơn hẳn) mới đổi. Hai kỳ cùng tổng thấp nhất thì kỳ xuất hiện trước giữ nguyên, tức ngày sớm nhất. Không dùng hàm tìm nhỏ nhất kèm tìm chỉ số, nên không phải phụ thuộc cách hàm đó xử lý bằng giá.

## 4. Chạy tay k = 3

Kỳ nghỉ đầu (ngày 0): 800 + 800 + 950 = 2550. Từ đó trượt, mỗi dòng là một lần dời cửa sổ (đã làm đủ 11 lần trượt, đề yêu cầu ít nhất sáu):

| i | Thêm nightly[i] | Bớt nightly[i - 3] | Tổng mới | Ngày nhận phòng |
|---|---|---|---|---|
| 3 | 1200 | 800 (nightly[0]) | 2550 + 1200 − 800 = 2950 | 1 |
| 4 | 1200 | 800 (nightly[1]) | 2950 + 1200 − 800 = 3350 | 2 |
| 5 | 800 | 950 (nightly[2]) | 3350 + 800 − 950 = 3200 | 3 |
| 6 | 750 | 1200 (nightly[3]) | 3200 + 750 − 1200 = 2750 | 4 |
| 7 | 750 | 1200 (nightly[4]) | 2750 + 750 − 1200 = 2300 | 5 |
| 8 | 800 | 800 (nightly[5]) | 2300 + 800 − 800 = 2300 | 6 |
| 9 | 950 | 750 (nightly[6]) | 2300 + 950 − 750 = 2500 | 7 |
| 10 | 1300 | 750 (nightly[7]) | 2500 + 1300 − 750 = 3050 | 8 |
| 11 | 1300 | 800 (nightly[8]) | 3050 + 1300 − 800 = 3550 | 9 |
| 12 | 850 | 950 (nightly[9]) | 3550 + 850 − 950 = 3450 | 10 |
| 13 | 700 | 1300 (nightly[10]) | 3450 + 700 − 1300 = 2850 | 11 |

Kết quả khớp `window_totals` thật: `[2550, 2950, 3350, 3200, 2750, 2300, 2300, 2500, 3050, 3550, 3450, 2850]`, 12 phần tử đúng bằng 14 − 3 + 1.

Chọn ngày rẻ nhất: duyệt từ ngày 1, ngày 5 (2300) là lần đầu nhỏ hơn hẳn mọi tổng trước đó. Ngày 6 cũng 2300 nhưng không nhỏ hơn hẳn nên không đổi, kết quả `(5, 2300)` (đây chính là Bẫy 1). Ngân sách 2500: các ngày có tổng ≤ 2500 là 5 (2300), 6 (2300), 7 (2500, bằng ngân sách vẫn tính), ra `[5, 6, 7]`. Ngân sách 2000: không ngày nào, ra `nhận ngày không có ngày nào`.

## 5. Bộ dữ liệu thử

Tám bộ phủ đủ năm bẫy. Kết quả mong đợi tính tay như mục 4 (hoặc cộng tay từng kỳ nghỉ với các bảng nhỏ); cột cuối là kết quả chạy thật.

| Đầu vào | Kết quả mong đợi | Kết quả chạy thật |
|---|---|---|
| Bẫy 1: bảng giá của đề, k = 3, budget 2500 (ngày 5 và 6 cùng 2300) | `cheapest_stay` = (5, 2300); `stays_within` = [5, 6, 7]; báo cáo hai dòng "nhận ngày 5, tổng 2300" và "nhận ngày 5, 6, 7" | `(5, 2300)`; `[5, 6, 7]`; `['3 đêm rẻ nhất: nhận ngày 5, tổng 2300', 'Vừa ngân sách 2500: nhận ngày 5, 6, 7']` |
| Bẫy 1: `[500, 300, 300, 500, 300, 300]`, k = 2, budget 600 (tổng 800, 600, 800, 800, 600) | totals `[800, 600, 800, 800, 600]`; `cheapest_stay` = (1, 600); `stays_within` = [1, 4] | `[800, 600, 800, 800, 600]`; `(1, 600)`; `[1, 4]` |
| Bẫy 2: bảng giá của đề (14 đêm), k = 15, budget 9999 | `[]`; `None`; `[]`; một dòng `15 đêm: bảng giá chỉ có 14 đêm` | `[]`; `None`; `[]`; `['15 đêm: bảng giá chỉ có 14 đêm']` |
| Bẫy 2: bảng giá rỗng `[]`, k = 2, budget 10 | `[]`; `None`; `[]`; `2 đêm: bảng giá chỉ có 0 đêm` | `[]`; `None`; `[]`; `['2 đêm: bảng giá chỉ có 0 đêm']` |
| Bẫy 3: bảng giá của đề (và cả bảng rỗng), k = 0 và k = −1, gọi cả bốn hàm | `ValueError("số đêm phải lớn hơn 0")` | Cả bốn hàm, cả hai giá trị k, cả bảng rỗng đều báo `ValueError: số đêm phải lớn hơn 0` |
| Bẫy 4: bảng giá của đề, k = 1, budget 800 | totals đúng bằng bảng giá; đêm rẻ nhất là 700 ở ngày 13, `cheapest_stay` = (13, 700); các đêm giá ≤ 800 là ngày 0, 1, 5, 6, 7, 8, 13 | totals == bảng giá; `(13, 700)`; `[0, 1, 5, 6, 7, 8, 13]` |
| Bẫy 4: bảng giá của đề, k = 14 (= n), budget 14000 | đúng một kỳ nghỉ: `[13150]`; `(0, 13150)`; `[0]` | `[13150]`; `(0, 13150)`; `[0]` |
| Bẫy 5: `a[i] = 600 + (i * 37) % 900`, 365.000 đêm, k = 90.000 | 275.001 kỳ nghỉ; xong dưới 2 s | 275.001 kỳ nghỉ; `cheapest_stay` mất 0,027 s; trả `(0, 94455000)` |

Ghi chú về dòng cuối: dãy giá trên lặp lại sau mỗi 900 đêm và 90.000 chia hết cho 900, nên cả 275.001 kỳ nghỉ đều có đúng cùng tổng 94.455.000. Đây là trường hợp bằng giá ở quy mô lớn: kết quả `(0, ...)` cho thấy hàm giữ ngày sớm nhất, đúng Bẫy 1.

## 6. Độ phức tạp, số phép cộng

**Cách tính lại.** Mỗi trong n − k + 1 kỳ nghỉ cộng lại k giá, tức k − 1 phép cộng: tổng (n − k + 1)(k − 1) phép cộng, thời gian O(n·k) (lớn nhất khi k cỡ n / 2). Với n = 365.000, k = 90.000:
(365.000 − 90.000 + 1) × (90.000 − 1) = 275.001 × 89.999 = **24.749.814.999 phép cộng** (khoảng 2,47 × 10¹⁰). Tôi đã đối chiếu công thức này với đếm thật ở mọi cặp n < 40, k < 45, đều đúng.

Đo thật trên máy tôi (lấy mẫu rồi nhân với 275.001 kỳ nghỉ): cộng bằng `sum` trên lát cắt mất khoảng 0,75 ms mỗi kỳ, tức khoảng 205 giây; cộng bằng vòng `for` mất khoảng 3,07 ms mỗi kỳ, tức khoảng 844 giây (hơn 14 phút). Đều vượt xa giới hạn 2 giây.

**Cửa sổ trượt.** Kỳ nghỉ đầu cần k − 1 phép cộng, sau đó mỗi lần trượt (có n − k lần) cần một phép cộng và một phép trừ. Thời gian O(n); bộ nhớ phụ ngoài danh sách kết quả chỉ là O(1) (một biến `total`), danh sách kết quả có n − k + 1 phần tử. Với n = 365.000, k = 90.000:
89.999 + 275.000 = **364.999 phép cộng** và **275.000 phép trừ**, tổng **639.999 phép**.

So sánh: 24.749.814.999 / 639.999 ≈ 38.700 lần ít phép tính hơn (khoảng 67.800 lần nếu chỉ so số phép cộng). Số phép của cửa sổ trượt không còn phụ thuộc vào k như cách tính lại, k lớn mà cách tính lại tăng thì cửa sổ trượt vẫn chỉ cỡ n. Thời gian thật: `window_totals` 0,019 s, `cheapest_stay` 0,027 s, `stays_within` 0,031 s trên đúng bộ dữ liệu này.

`cheapest_stay` và `stays_within` mỗi hàm gọi `window_totals` một lần rồi duyệt thêm một lượt O(n − k + 1), nên vẫn O(n). `stay_report` gọi cả hai hàm nên tính bảng tổng hai lần (2 × O(n), vẫn O(n)); chấp nhận được vì đề yêu cầu các hàm dùng lại `window_totals`.
