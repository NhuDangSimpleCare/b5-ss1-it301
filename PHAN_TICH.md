# Phản biện mã do AI viết: báo cáo khách hàng thân thiết

## 1. Các bộ dữ liệu thử

| Bộ | Dữ liệu (buyers, min_orders) | Kết quả đúng | Kết quả của mã AI | Đúng / Sai | Sau khi sửa (hàm 1 / hàm 2) |
|---|---|---|---|---|---|
| 1 | `(["KH01", "KH01", "KH02"], 2)` | `['KH01']` | `[]` | Sai | `['KH01']` / `['KH01']` |
| 2 | `(["KH03", "kh03 ", " KH03"], 2)` | `['KH03']` | `[]` | Sai | `['KH03']` / `['KH03']` |
| 3 | `(["kh01", "kh01", "kh01"], 2)` | `['KH01']` | `['kh01']` | Sai | `['KH01']` / `['KH01']` |
| 4 | `(["KH09", "KH09", "KH09", "KH02", "KH02", "KH02"], 2)` | `['KH02', 'KH09']` | `['KH09', 'KH02']` | Sai | `['KH02', 'KH09']` / `['KH02', 'KH09']` |
| 5 | `(["KH03", "KH01", "kh03 ", "KH02", " kh01", "KH03"], 2)` | `['KH01', 'KH03']` | `[]` | Sai | `['KH01', 'KH03']` / `['KH01', 'KH03']` |
| 6 | `(["kh05 ", "KH01", "KH05"], 1)` | `['KH01', 'KH05']` | `[]` | Sai | `['KH01', 'KH05']` / `['KH01', 'KH05']` |

## 2. Các lỗi tìm được

| Lỗi | Bộ dữ liệu làm lộ lỗi | Dòng lệnh gây lỗi | Nguyên nhân |
|---|---|---|---|
| 1 | Bộ 1: `(["KH01", "KH01", "KH02"], 2)` | Dòng 10: `if buyers.count(b) > min_orders and b not in result:` | Dùng phép so sánh `>` thay vì `>=`, bỏ sót khách có **đúng** `min_orders` đơn. |
| 2 | Bộ 2: `(["KH03", "kh03 ", " KH03"], 2)` và Bộ 3: `(["kh01", "kh01", "kh01"], 2)` | Dòng 9–11 (`for b in buyers:`, `buyers.count(b)`, `result.append(b)`) | Không chuẩn hóa chuỗi (`strip().upper()`), khiến cùng một khách bị coi là các mã khác nhau khi đếm và kết quả trả về không ở dạng chữ hoa sạch khoảng trắng. |
| 3 | Bộ 4: `(["KH09", "KH09", "KH09", "KH02", "KH02", "KH02"], 2)` | Dòng 12: `return result` | Chỉ thêm phần tử theo thứ tự xuất hiện trong `buyers` mà không sắp xếp tăng dần trước khi trả về. |

### Chạy tay lỗi 1

Bộ dữ liệu nhỏ nhất làm lộ lỗi: `buyers = ["KH01", "KH01", "KH02"]`, `min_orders = 2`.

| Lượt | `b` | `buyers.count(b)` | `buyers.count(b) > 2` | `result` sau lượt |
|---|---|---|---|---|
| 1 | `"KH01"` | `2` | `2 > 2` -> `False` | `[]` |
| 2 | `"KH01"` | `2` | `2 > 2` -> `False` | `[]` |
| 3 | `"KH02"` | `1` | `1 > 2` -> `False` | `[]` |

Kết thúc trả về `[]` thay vì `['KH01']`.

### Chạy tay lỗi 2

Bộ dữ liệu nhỏ nhất làm lộ lỗi: `buyers = ["KH03", "kh03 ", " KH03"]`, `min_orders = 2`.

| Lượt | `b` | `buyers.count(b)` | `buyers.count(b) > 2` | `result` sau lượt |
|---|---|---|---|---|
| 1 | `"KH03"` | `1` | `False` | `[]` |
| 2 | `"kh03 "` | `1` | `False` | `[]` |
| 3 | `" KH03"` | `1` | `False` | `[]` |

Do không chuẩn hóa `.strip().upper()`, cả 3 đơn của cùng một khách đều bị đếm là `1` và bị loại (và ngay cả khi sửa `>` với `min_orders = 1`, hàm sẽ trả về cả 3 chuỗi chưa chuẩn hóa thay vì `['KH03']`).

### Chạy tay lỗi 3

Bộ dữ liệu nhỏ nhất làm lộ lỗi: `buyers = ["KH09", "KH09", "KH09", "KH02", "KH02", "KH02"]`, `min_orders = 2` (dùng 3 đơn mỗi khách để tách riêng khỏi lỗi 1).

| Lượt | `b` | `buyers.count(b) > 2` | `b not in result` | `result` sau lượt |
|---|---|---|---|---|
| 1 | `"KH09"` | `True` (`3 > 2`) | `True` | `['KH09']` |
| 2–3 | `"KH09"` | `True` | `False` | `['KH09']` |
| 4 | `"KH02"` | `True` (`3 > 2`) | `True` | `['KH09', 'KH02']` |
| 5–6 | `"KH02"` | `True` | `False` | `['KH09', 'KH02']` |

Cuối hàm `return result` trả thẳng `['KH09', 'KH02']` theo thứ tự xuất hiện, không sắp xếp tăng dần thành `['KH02', 'KH09']`.

## 3. Độ phức tạp thật của mã AI

Số lần so sánh của `count()` với `n` đơn của `n` khách khác nhau: Mỗi lần gọi `buyers.count(b)` phải duyệt toàn bộ `n` phần tử của `buyers` (`n` phép so sánh). Vòng lặp `for b in buyers` gọi `count()` đúng `n` lần, nên tổng số phép so sánh là $n \times n = n^2$.

Số lần so sánh của `in result`:
- Với `min_orders >= 1` trên `n` khách khác nhau (mỗi khách chỉ có 1 đơn), biểu thức bên trái `buyers.count(b) > min_orders` luôn là `False` nên Python đoản mạch và không chạy `b not in result` (0 phép so sánh).
- Trong trường hợp xấu nhất khi mọi khách đều thỏa điều kiện (ví dụ `min_orders = 0` trong mã AI, hoặc với `min_orders = 1` sau khi sửa `>=`), `result` tăng dần từ 0 lên `n - 1` phần tử; ở lượt thứ `i` (`i = 0..n-1`), phép kiểm tra `in result` so sánh tối đa `i` lần, tổng cộng $0 + 1 + \dots + (n - 1) = \frac{n(n - 1)}{2}$ phép so sánh.

Big-O thời gian: `O(n^2)` ; bộ nhớ phụ: `O(n)` (vì danh sách `result` có thể chứa tới `n` mã khách khác nhau; sau khi sửa còn tạo thêm danh sách đã chuẩn hóa dài `n`).

Thời gian đo với 50.000 đơn (25.000 khách, mỗi khách 2 đơn, `min_orders = 2`):
- Mã AI gốc: `45.1196` giây (`Python 3.14.6`, máy `13th Gen Intel(R) Core(TM) i5-13500HX`).
- Mã `loyal_customers` sau khi sửa (vẫn dùng `count()`, lúc này 25.000 khách đều thỏa `>= 2` nên chạy thêm `in result`): `63.1818` giây.

## 4. Nhật ký giữ – sửa – loại bỏ

| Phần trong mã của AI | Quyết định (giữ / sửa / loại bỏ) | Lý do |
|---|---|---|
| Vòng lặp `for b in buyers` | Sửa | Duyệt trên danh sách mới đã chuẩn hóa `.strip().upper()` (không sửa list đầu vào), đồng thời ở giải pháp tối ưu thay bằng sắp xếp rồi đếm 1 lượt. |
| `buyers.count(b) > min_orders` | Sửa (trong `loyal_customers`) / Loại bỏ (trong `loyal_customers_fast`) | Sửa `>` thành `>=` để tính cả khách có đúng `min_orders` đơn; trong giải pháp nhanh loại bỏ `count()` vì tốn `O(n)` mỗi lượt, gây ra `O(n^2)`. |
| `b not in result` và `append` | Giữ (có điều kiện trong `loyal_customers`) / Loại bỏ kiểm tra `in` (trong `loyal_customers_fast`) | Trong `loyal_customers`, vẫn cần lọc trùng khi duyệt theo đơn; trong `loyal_customers_fast`, các mã giống nhau đã đứng cạnh nhau sau khi sắp xếp nên chỉ cần `append` một lần cho mỗi nhóm mà không cần `in result`. |
| Giá trị trả về `result` | Sửa | Bổ sung sắp xếp tăng dần (`result.sort()` ở `loyal_customers`; tự động tăng dần sau khi sắp xếp `normalized` ở `loyal_customers_fast`). |
| Lời giải thích "O(n), bộ nhớ phụ O(1)" | Loại bỏ | Sai hoàn toàn về độ phức tạp: thời gian thực tế là `O(n^2)` và bộ nhớ phụ là `O(n)`. |

## 5. Giải pháp thứ hai

Ý tưởng: Không dùng `set`, `dict` hay `collections`. Tạo một danh sách mới chứa các mã khách đã chuẩn hóa (`strip().upper()`), sắp xếp danh sách này tăng dần (`O(n log n)`). Sau khi sắp xếp, toàn bộ đơn hàng của cùng một khách nằm liền kề nhau và đã theo đúng thứ tự mã tăng dần; chỉ cần duyệt tuyến tính danh sách một lượt (`O(n)`) để đếm độ dài từng đoạn giống nhau và thêm mã vào `result` nếu số lượng `>= min_orders`.

Mã giả:

```text
HÀM loyal_customers_fast(buyers, min_orders):
    NẾU buyers rỗng: TRẢ VỀ []
    normalized <- [b.strip().upper() VỚI MỖI b TRONG buyers]
    SẮP XẾP normalized tăng dần

    result <- []
    current_code <- normalized[0]
    current_count <- 1

    VỚI MỖI code TRONG normalized[1..]:
        NẾU code == current_code:
            current_count <- current_count + 1
        NGƯỢC LẠI:
            NẾU current_count >= min_orders:
                THÊM current_code VÀO result
            current_code <- code
            current_count <- 1

    NẾU current_count >= min_orders:
        THÊM current_code VÀO result
    TRẢ VỀ result
```

| Tiêu chí | Mã AI đã sửa | Giải pháp thứ hai |
|---|---|---|
| Thời gian (Big-O) | `O(n^2)` | `O(n log n)` |
| Bộ nhớ phụ (Big-O) | `O(n)` | `O(n)` |
| Thời gian đo với 50.000 đơn | `63.1818` giây | `0.0117` giây |
| Dễ đọc | Ngắn, quen thuộc nhưng tiềm ẩn bẫy hiệu năng | Rõ ràng, mạch lạc, dễ theo dõi luồng đếm nhóm |
| Phù hợp với 100 đơn / 50.000 đơn | Dùng được cho 100 đơn; quá chậm cho 50.000 đơn | Phù hợp cho cả 100 đơn lẫn 50.000 đơn |

Giải pháp chọn cho báo cáo quý và lý do: Chọn **`loyal_customers_fast` (Giải pháp thứ hai)**. Với gian hàng lớn có 50.000 đơn mỗi quý, `loyal_customers_fast` chỉ mất `0.0117` giây (nhanh hơn khoảng 5.400 lần so với `63.1818` giây của cách dùng `count()`), cho kết quả chính xác 100%, không dùng thêm cấu trúc bảng băm hay làm thay đổi dữ liệu đầu vào.
