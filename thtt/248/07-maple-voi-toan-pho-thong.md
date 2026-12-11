---
layout: thtt_article
title: "Maple với toán phổ thông"
slug: "07-maple-voi-toan-pho-thong"
section: "Tin học"
author: "Phạm Huy Điển – Tạ Duy Phượng (Viện Toán học – Hà Nội)"
issue: 248
month: "02"
year: 1998
magazine_pages: "19–20"
pages: "19–20"
lang: vi
permalink: /thtt/248/07-maple-voi-toan-pho-thong/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/248/photos/tin-hoc.webp' | relative_url }}" alt="Chuyên mục Tin học">
</figure>

Cho đến rất gần đây, việc ứng dụng công cụ toán học vào thực tiễn còn gặp nhiều rào cản về tính toán số và tính toán đại số. Với sự phát triển của công nghệ thông tin, các hệ tính toán hình thức vạn năng như **MAPLE** (do nhóm nhà khoa học Canada và Đức xây dựng) cho phép thực hiện các phép tính số học, đại số, vi tích phân, thống kê, vẽ đồ thị bằng những câu lệnh gần gũi với ngôn ngữ toán học thông thường.

Sau khi khởi động MAPLE, dấu nhắc lệnh `[>` xuất hiện; người dùng nhập biểu thức kết thúc bằng dấu chấm phẩy `;` rồi nhấn `Enter` để nhận kết quả.

**Thí dụ mở đầu:**
- Tính $97!$:
```maple
[> 97!;
96192759682482119853328425949563698712343813919172976158104477319333745612481875498805879175589072651261284189679678167647067832320000000000000000000000
```
- Tối giản phân số $\dfrac{2244851485148514627}{8118811881188118000}$ *(Vô địch Anh, 1986)*:
```maple
[> 2244851485148514627/8118811881188118000;
553/2000
```

## I. MAPLE và Số học

### 1. Tính toán với các số nguyên
1. **Phân tích ra thừa số nguyên tố** bằng lệnh `ifactor`:
   ```maple
   [> ifactor(10000000000000000000000000000001);
   (11)(909090909090909090909090909091)
   ```
2. **Tìm ước số chung lớn nhất** bằng lệnh `gcd(A, B)`:
   Tìm $\gcd(2^{1964} - 1,\; 2^{1996} - 1)$ (hai số có khoảng 600 chữ số):
   ```maple
   [> gcd(2^1964 - 1, 2^1996 - 1);
   15
   ```
3. **Tìm nghiệm nguyên của phương trình** bằng lệnh `isolve`:
   ```maple
   [> isolve(7*x^2 + 13*y^2 = 1820);
   {x = 13, y = 7}, {x = 13, y = -7}, {y = -7, x = -13}, {y = 7, x = -13}
   ```

### 2. Tính toán với các số thập phân
Dùng lệnh `evalf(M, n)` để tính giá trị biểu thức $M$ chính xác đến $n$ chữ số thập phân:
- Tính $\sqrt{2}$ chính xác đến 50 chữ số:
  ```maple
  [> evalf(sqrt(2), 50);
  1.4142135623730950488016887242096980785696718753769
  ```
- Tính $\sin\left(\dfrac{\pi}{12}\right)$ chính xác đến 20 chữ số:
  ```maple
  [> evalf(sin(Pi/12), 20);
  .25881904510252076235
  ```
  *(Trong khi năm 1946–1947 Ferguson và Wrench tính $\pi$ đến 808 chữ số, MAPLE có thể tính $\pi$ đến 15.000 chữ số trong vòng một phút.)*

### 3. Tính toán với các biểu thức số học
*Thí dụ* *(HS giỏi cấp 2 miền Bắc, lần thứ 10, 1970–1971)*: Rút gọn $\dfrac{2^{19} 27^3 + 15 \cdot 4^9 9^4}{6^9 2^{10} + 12^{10}}$:
```maple
[> (2^19*27^3 + 15*4^9*9^4) / (6^9*2^10 + 12^10);
1/2
```

Các phép toán dùng `+`, `-`, `*`, `/`, `^`, căn bậc hai là `sqrt(.)`, hằng số $\pi$ là `Pi`, còn số $e$ được viết là `exp(1)`. MAPLE giữ nguyên dạng chính xác (tính toán hình thức) để tránh sai số làm tròn.

*Thí dụ:* Với biểu thức $\dfrac{2^3(\sqrt{3} - \pi)}{(3^2 + 4 \cdot 5)(\log_2 3 - e)}$:
```maple
[> (2^3*(sqrt(3) - Pi)) / ((3^2 + 4*5) * (log[2](3) - exp(1)));
```
MAPLE trả về dạng chính xác:
$$\frac{8(\sqrt{3} - \pi)}{29\left(\dfrac{\ln 3}{\ln 2} - e\right)},$$
và có thể lấy giá trị xấp xỉ tới 60 chữ số thập phân bằng `evalf(", 60);`:
```maple
.3430975899025116004150097000974579743225274196796102999379352
```

## II. MAPLE và Đại số

### 1. Tính toán với các biểu thức đại số
- **Phân tích đa thức thành nhân tử** *(Thi vào 10 Chuyên Toán, ĐH Tổng hợp Hà Nội, 1991–1992, vòng 2)*:
  Phân tích $(x - y)^5 + (y - z)^5 + (z - x)^5$:
  ```maple
  [> factor((x - y)^5 + (y - z)^5 + (z - x)^5);
  -5*(y - z)*(z - x)*(x - y)*(x^2 - x*y - z*x + y^2 + z^2 - y*z)
  ```
- **Đơn giản biểu thức** bằng lệnh `simplify` *(HS Giỏi cấp 2 miền Bắc, vòng 1, 1961–1962)*:
  Đơn giản $\dfrac{1}{a(a - b)(a - c)} + \dfrac{1}{b(b - a)(b - c)} + \dfrac{1}{c(c - a)(c - b)}$:
  ```maple
  [> simplify(1/(a*(a - b)*(a - c)) + 1/(b*(b - a)*(b - c)) + 1/(c*(c - a)*(c - b)));
  1/(a*b*c)
  ```

### 2. Giải phương trình và bất phương trình
Dùng lệnh `solve(f(x) = g(x))` để giải phương trình và `solve(f(x) < g(x))` cho bất phương trình.

*Thí dụ* *(HS Giỏi lớp 9, Hà Nội, 1994–1995)*: Giải phương trình $(x + 2)^2 + (x + 3)^3 + (x + 4)^4 = 2$:
```maple
[> solve((x + 2)^2 + (x + 3)^3 + (x + 4)^4 = 2);
{x = -5}, {x = -3}, {x = -9/2 + 1/2*sqrt(5)}, {x = -9/2 - 1/2*sqrt(5)}
```

Tác giả kết luận rằng dù hoàn hảo đến đâu, mọi công cụ tính toán vẫn chỉ là phương tiện hỗ trợ giảm nhẹ thao tác tính toán thuần túy để "mài sắc" tư duy toán học chứ không thể thay thế tư duy.
