---
layout: thtt_article
title: "Nhiều cách giải cho một bài toán — Giải Bài toán 40 & Đề Bài toán 42"
slug: "10-nhieu-cach-giai-cho-mot-bai-toan-40"
section: "Nhiều cách giải cho một bài toán"
author: "Nguyễn Duy Thái, Lê Mai & Lê Văn Nam"
issue: 519
month: 9
year: 2020
magazine_pages: "42–44"
pages: "42–44"
lang: vi
permalink: /thtt/519/10-nhieu-cach-giai-cho-mot-bai-toan-40/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/519/photos/sec-nhieu-cach-giai.webp' | relative_url }}" alt="Chuyên mục Nhiều cách giải cho một bài toán">
</figure>

## Giải Bài toán 40

**Đề bài.** Giải phương trình $(2x + 10)\sqrt{x + 3} = x^2 + 11x + 12$ $(*)$.
*Nguyễn Duy Thái (GV THCS Đậu Liêu, TX. Hồng Lĩnh, Hà Tĩnh)*

### Cách 1: Biến đổi tương đương (nâng lũy thừa)

Điều kiện xác định và dấu hai vế:
$$\begin{cases} x \ge -3 \\ x^2 + 11x + 12 \ge 0 \end{cases} \iff x \ge \frac{-11 + \sqrt{73}}{2} \approx -1{,}227998. \quad (1)$$
Bình phương hai vế của $(*)$:
$$(2x + 10)^2(x + 3) = (x^2 + 11x + 12)^2 \iff x^4 + 18x^3 + 93x^2 + 44x - 156 = 0$$
$$\iff (x - 1)(x + 2)(x^2 + 17x + 78) = 0.$$
Vì $x^2 + 17x + 78 > 0$, ta được $x = 1$ (thỏa mãn $(1)$) hoặc $x = -2$ (loại). Vậy $x = 1$.

### Cách 2: Đưa về dạng $A^2 = B^2$

Với điều kiện $x \ge -3$, chuyển vế và ghép hằng đẳng thức:
$$(*) \iff (x + 5)^2 - 2(x + 5)\sqrt{x + 3} + (x + 3) = 16 \iff \left[(x + 5) - \sqrt{x + 3}\right]^2 = 4^2$$
$$\iff \left[\begin{array}{l} x + 5 - \sqrt{x + 3} = 4 \quad (1) \\ x + 5 - \sqrt{x + 3} = -4. \quad (2) \end{array}\right.$$
- Giải $(1)$: $\sqrt{x + 3} = x + 1 \iff \begin{cases} x \ge -1 \\ x^2 + x - 2 = 0 \end{cases} \iff x = 1$.
- Giải $(2)$: $\sqrt{x + 3} = x + 9 \implies x^2 + 17x + 78 = 0$ (vô nghiệm).

### Cách 3: Đặt một ẩn phụ hoàn toàn

Với $x \ge -3$, đặt $a = \sqrt{x + 3}$ ($a \ge 0$), suy ra $x = a^2 - 3$. Thay vào $(*)$:
$$2(a^2 - 3 + 5)a = (a^2 - 3)^2 + 11(a^2 - 3) + 12 \iff a^4 - 2a^3 + 5a^2 - 4a - 12 = 0$$
$$\iff (a + 1)(a - 2)(a^2 - a + 6) = 0.$$
Do $a \ge 0$ và $a^2 - a + 6 > 0$, chỉ nhận $a = 2 \implies \sqrt{x + 3} = 2 \iff x = 1$.

### Cách 4: Đặt hai ẩn phụ hoàn toàn

Với $x \ge -3$, đặt $a = x + 5$ ($a^2 = x^2 + 10x + 25$) và $b = \sqrt{x + 3} \ge 0$ ($b^2 = x + 3$).
Khi đó $x^2 + 11x + 12 = a^2 + b^2 - 16$, nên $(*)$ trở thành:
$$2ab = a^2 + b^2 - 16 \iff (a - b)^2 = 4^2 \iff a - b = 4 \text{ hoặc } a - b = -4.$$
Giải hai trường hợp như Cách 2 cho nghiệm duy nhất $x = 1$.

### Cách 5: Đặt ẩn phụ không hoàn toàn

Với $x \ge -3$, viết lại $(*)$ thành:
$$(\sqrt{x + 3})^2 - 2(x + 5)\sqrt{x + 3} + x^2 + 10x + 9 = 0.$$
Đặt $t = \sqrt{x + 3}$ ($t \ge 0$), thu được phương trình bậc hai theo $t$:
$$t^2 - 2(x + 5)t + x^2 + 10x + 9 = 0.$$
Có $\Delta'_t = (x + 5)^2 - (x^2 + 10x + 9) = 16$, suy ra $t_1 = x + 9$ (vô nghiệm) và $t_2 = x + 1 \implies x = 1$.

### Cách 6: Phân tích đưa về phương trình tích

Với $x \ge -3$, tách $x^2 + 11x + 12 = (x + 5)^2 + (\sqrt{x + 3})^2 - 16$ rồi nhóm nhân tử:
$$\big[(x + 5)^2 - (x + 5)\sqrt{x + 3}\big] + \big[(\sqrt{x + 3})^2 - (x + 5)\sqrt{x + 3}\big] - 16 = 0$$
$$\iff (x + 5 - \sqrt{x + 3})^2 - 4^2 = 0 \iff (x + 5 - \sqrt{x + 3} - 4)(x + 5 - \sqrt{x + 3} + 4) = 0.$$
Giải hai phương trình nhân tử thu được $x = 1$.

### Cách 7: Phương pháp nhân liên hợp

Nhẩm được nghiệm $x = 1$ (khi đó $\sqrt{x + 3} = 2$). Với $x \ge -3$:
$$(*) \iff 2(x + 5)\big(\sqrt{x + 3} - 2\big) - (x^2 + 7x - 8) = 0$$
$$\iff 2(x + 5)\cdot\frac{x - 1}{\sqrt{x + 3} + 2} - (x - 1)(x + 8) = 0 \iff (x - 1)\left[\frac{2(x + 5)}{\sqrt{x + 3} + 2} - (x + 8)\right] = 0.$$
- $x - 1 = 0 \iff x = 1$ (thỏa mãn).
- Biểu thức trong ngoặc vuông vô nghiệm với mọi $x \ge -3$.

*Nhận xét (Lê Mai, Hà Nội):* Ngoài 7 cách giải của tác giả Nguyễn Duy Thái, Tòa soạn còn nhận được lời giải đúng từ các bạn ở Điện Biên, Nghệ An, Thừa Thiên Huế, Quảng Ngãi, Bình Định, Đồng Tháp.

---

## Đề Bài toán 42

**Bài toán 42.** Cho hình chóp $S.ABCD$ có đáy $ABCD$ là hình vuông tâm $O$, $SA$ vuông góc với đáy hình chóp. Cho $AB = a,\; SA = a\sqrt{2}$. Gọi $H, K$ lần lượt là hình chiếu của $A$ trên $SB, SD$. Tính khoảng cách từ điểm $O$ đến mặt phẳng $(AHK)$.
*Lê Văn Nam (GV THPT Ninh Hòa, Yên Lập, Phú Thọ)*
*(Hạn gửi lời giải về Tòa soạn trước ngày 31/10/2020.)*
