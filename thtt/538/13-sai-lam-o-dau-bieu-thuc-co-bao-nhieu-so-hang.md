---
layout: thtt_article
title: "Sai lầm ở đâu? — Giải đáp Số 532 & Biểu thức có bao nhiêu số hạng?"
slug: "13-sai-lam-o-dau-bieu-thuc-co-bao-nhieu-so-hang"
section: "Sai lầm ở đâu?"
author: "Kihivi, Nguyễn Thanh Giang"
issue: 538
month: 4
year: 2022
magazine_pages: "47"
pages: "47"
lang: vi
permalink: /thtt/538/13-sai-lam-o-dau-bieu-thuc-co-bao-nhieu-so-hang/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/538/photos/sec-slod.webp' | relative_url }}" alt="Chuyên mục Sai lầm ở đâu?">
</figure>

## Giải đáp: Lời giải đã đúng chưa? *(Đề đăng trên TH&TT số 532, tháng 10/2021)*

**Phân tích sai lầm.** Lời giải của học sinh xét thiếu trường hợp $x = 3$ có thể thỏa mãn bất phương trình. Học sinh chia thành $x - 3 > 0$ và $x - 3 \le 0$ nhưng bỏ sót nghiệm tại biên $x = 3$.

*Lưu ý:*
$$f(x)g(x) \le 0 \Leftrightarrow \left[\begin{array}{l} \begin{cases} f(x) \le 0 \\ g(x) \ge 0 \end{cases} \\[12pt] \begin{cases} f(x) \ge 0 \\ g(x) \le 0. \end{cases} \end{array}\right.$$

**Lời giải đúng.** Sửa lại trường hợp 2:
- Nếu $x - 3 \ge 0 \Leftrightarrow x \ge 3$ thì $(1) \Leftrightarrow \sqrt{x^2 + 4} \le x + 3 \Leftrightarrow x^2 + 4 \le x^2 + 6x + 9 \Leftrightarrow x \ge -\dfrac{5}{6}$. Kết hợp $x \ge 3$ thu được nghiệm $x \ge 3$.

Vậy tập nghiệm đúng của bất phương trình là $S = \left(-\infty; -\dfrac{5}{6}\right] \cup [3; +\infty)$.

*Ghi nhận lời giải đúng:* Nguyễn Hùng Cường (Bình Định) cùng 8 học sinh THPT chuyên Quốc học Huế (Thừa Thiên Huế). — *Kihivi*

## Đề kỳ này: Biểu thức có bao nhiêu số hạng?

Trong một đề kiểm tra có câu hỏi trắc nghiệm: *Sau khi sử dụng công thức khai triển nhị thức Newton và rút gọn*
$$P = \left(x - \frac{1}{x^2}\right)^{20} + \left(x^3 - \frac{1}{x}\right)^{10} - 400x^{14}$$
*thì biểu thức $P$ sẽ có bao nhiêu số hạng?*
**A.** $28$ &emsp; **B.** $29$ &emsp; **C.** $30$ &emsp; **D.** $31$.

Một học sinh chọn đáp án **C** và giải thích:
Đặt $Q = \left(x - \dfrac{1}{x^2}\right)^{20} = \sum_{k=0}^{20} (-1)^k C_{20}^k x^{20 - 3k}$ (có $21$ số hạng) và $R = \left(x^3 - \dfrac{1}{x}\right)^{10} = \sum_{m=0}^{10} (-1)^m C_{10}^m x^{30 - 4m}$ (có $11$ số hạng).

Trong $Q$, số hạng chứa $x^{14}$ ứng với $20 - 3k = 14 \Leftrightarrow k = 2$, hệ số $C_{20}^2 = 190$. Trong $R$, số hạng chứa $x^{14}$ ứng với $30 - 4m = 14 \Leftrightarrow m = 4$, hệ số $C_{10}^4 = 210$. Do đó trong $P$, hệ số của $x^{14}$ bằng $190 + 210 - 400 = 0$, tức $P$ không có số hạng chứa $x^{14}$. Vậy sau rút gọn, $P$ có $21 + 11 - 2 = 30$ số hạng.

**Theo bạn, kết quả khai triển và rút gọn biểu thức $P$ có $30$ số hạng có đúng không?**

*Nguyễn Thanh Giang (GV THPT chuyên Hưng Yên)*
