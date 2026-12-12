---
layout: thtt_article
title: "Khai thác nhẩm nghiệm của phương trình bậc hai"
slug: "01-khai-thac-nham-nghiem-cua-phuong-trinh-bac-hai"
section: "Dành cho Trung học cơ sở"
author: "Trần Xuân Uy (Nam Định)"
issue: 415
month: "01"
year: 2012
magazine_pages: "1–2, 15"
pages: "1–2, 15"
lang: vi
permalink: /thtt/415/01-khai-thac-nham-nghiem-cua-phuong-trinh-bac-hai/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/415/photos/header-thcs.webp' | relative_url }}" alt="Dành cho Trung học cơ sở">
</figure>

Trong Sách giáo khoa Toán 9, ở bài *"Hệ thức Vi-ét và ứng dụng"* đã nêu hai cách nhẩm nghiệm của phương trình bậc hai như sau:

1) Nếu phương trình bậc hai $ax^2 + bx + c = 0$ có:
- a) $a + b + c = 0$ thì phương trình có một nghiệm là $x_1 = 1$, còn nghiệm kia là $x_2 = \dfrac{c}{a}$.
- b) $a - b + c = 0$ thì phương trình có một nghiệm là $x_1 = -1$, còn nghiệm kia là $x_2 = -\dfrac{c}{a}$.

2) Nếu hai số có tổng bằng $S$ và tích bằng $P$ thì hai số đó là hai nghiệm của phương trình $x^2 - Sx + P = 0$.

Sách giáo khoa Toán 9 còn có một ví dụ *"Tính nhẩm nghiệm của phương trình $x^2 - 5x + 6 = 0$"*, với lời giải *"Vì $2 + 3 = 5$; $2 \cdot 3 = 6$ nên $x_1 = 2$, $x_2 = 3$ là hai nghiệm của phương trình đã cho"*.

Trong rất nhiều trường hợp, nếu khéo léo phát hiện, triệt để khai thác nhẩm nghiệm thì ta có được lời giải ngắn gọn, thuyết phục. Sau đây là một số thí dụ minh họa.

---

**Thí dụ 1.** *Giải phương trình*

$$x^2 - x - 4m^2 + 6m - 2 = 0. \qquad (1)$$

*Phân tích.* Ta có $S = 1$; $P = -2(2m^2 - 3m + 1) = (-4m + 2)(m - 1) = (2m - 1)(-2m + 2) = \dots$

Ta chọn $P = (2m - 1)(-2m + 2)$ để $(2m - 1) + (-2m + 2) = 1 = S$.

*Lời giải.* Ta có $S = 1 = (2m - 1) + (-2m + 2)$, $P = -4m^2 + 6m - 2 = (2m - 1)(-2m + 2)$.

Suy ra PT (1) có hai nghiệm $x_1 = 2m - 1$; $x_2 = -2m + 2$. $\square$

---

**Thí dụ 2.** *Giải hệ phương trình*

$$\begin{cases} 2x^2 + xy - y^2 - 5x + y + 2 = 0 \\ x^2 + y^2 + x + y - 4 = 0. \end{cases} \qquad (2)$$

*Lời giải.* Phương trình thứ nhất của (2) tương đương:

$$y^2 - (x + 1)y - 2x^2 + 5x - 2 = 0. \qquad (2a)$$

Coi (2a) là phương trình bậc hai với ẩn $y$, $x$ là tham số, có $S = x + 1$ và

$$P = -2x^2 + 5x - 2 = -(x - 2)(2x - 1) = (-x + 2)(2x - 1) = (x - 2)(-2x + 1).$$

Ta chọn $P = (-x + 2)(2x - 1)$ để $(-x + 2) + (2x - 1) = x + 1 = S$.

Suy ra PT (2a) có hai nghiệm $y_1 = 2 - x$; $y_2 = 2x - 1$. Dẫn đến:

$$\begin{cases} y = 2 - x \\ x^2 + y^2 + x + y - 4 = 0; \end{cases} \qquad \begin{cases} y = 2x - 1 \\ x^2 + y^2 + x + y - 4 = 0. \end{cases}$$

Giải ra ta được HPT đã cho có hai nghiệm là $(x; y) = (1; 1)$ và $(x; y) = \left(-\dfrac{4}{5}; -\dfrac{13}{5}\right)$. $\square$

*Nhận xét.* Để biến đổi $2x^2 + xy - y^2 - 5x + y + 2 = 0$ thành $(x + y - 2)(2x - y - 1) = 0$ thu được $y = 2 - x$ và $y = 2x - 1$ bằng cách tách, thêm bớt,... rõ ràng khó khăn hơn nhiều so với phân tích $-2x^2 + 5x - 2$ thành $(2 - x)(2x - 1)$.

---

**Thí dụ 3.** *Tìm $m$ để phương trình sau có nghiệm:*

$$\frac{(1 + x)x^3}{2} = (x + m)(x + 2m). \qquad (3)$$

*Lời giải.*

$$(3) \Leftrightarrow 4m^2 + 6xm - x^4 - x^3 + 2x^2 = 0 \Leftrightarrow m^2 + \frac{3x}{2}m + \frac{-x^4 - x^3 + 2x^2}{4} = 0. \qquad (3a)$$

Coi (3a) là phương trình bậc hai với ẩn $m$, $x$ là tham số. Ta có:

$$S = -\frac{3x}{2} = \frac{-x^2 - 2x}{2} + \frac{x^2 - x}{2};$$

$$P = \frac{-x^4 - x^3 + 2x^2}{4} = \frac{-x^4 + x^3 - 2x^3 + 2x^2}{4} = \frac{-x^2(x^2 - x) - 2x(x^2 - x)}{4} = \frac{-x^2 - 2x}{2} \cdot \frac{x^2 - x}{2}.$$

Do đó PT (3a) có hai nghiệm $m_1 = \dfrac{-x^2 - 2x}{2}$; $m_2 = \dfrac{x^2 - x}{2}$. Vì vậy ta có:

$$x^2 + 2x + 2m = 0 \quad (3b) \qquad \text{hoặc} \qquad x^2 - x - 2m = 0 \quad (3c).$$

PT (3) có nghiệm $\Leftrightarrow$ PT (3b) hoặc PT (3c) có nghiệm

$$\Leftrightarrow \left[\begin{array}{l} 1 - 2m \ge 0 \\ 1 + 8m \ge 0 \end{array}\right. \Leftrightarrow m \le \frac{1}{2} \text{ hoặc } m \ge -\frac{1}{8}.$$

Suy ra PT (3) luôn có nghiệm với mọi $m$. $\square$

*Nhận xét.* Phân tích bằng cách tách, thêm, bớt,... để đưa PT (3) trực tiếp về PT (3b) hoặc PT (3c) khó hơn rất nhiều so với phân tích $-x^4 - x^3 + 2x^2$ thành $(-x^2 - 2x)(x^2 - x)$.

---

**Thí dụ 4.** *Cho phương trình*

$$x^2 - m(m + 1)x + m^3 = 0. \qquad (4)$$

*Xác định tham số $m$ để nghiệm lớn hơn của phương trình (4) không nhỏ hơn $\dfrac{1}{4}$.*

*Lời giải.* Ta có $P = m^3 = m^2 \cdot m$; $S = m(m + 1) = m^2 + m$ nên PT (4) luôn có hai nghiệm $x_1 = m^2$, $x_2 = m$. Xảy ra hai khả năng:

1) $\begin{cases} m^2 < m \\ m \ge \dfrac{1}{4} \end{cases} \Leftrightarrow \dfrac{1}{4} \le m < 1;$

2) $\begin{cases} m^2 > m \\ m^2 \ge \dfrac{1}{4} \end{cases} \Leftrightarrow \left[\begin{array}{l} m \le -\dfrac{1}{2} \\ m > 1. \end{array}\right.$

Vậy $m \le -\dfrac{1}{2}$ hoặc $m \ge \dfrac{1}{4}$ và $m \ne 1$ là các giá trị cần tìm. $\square$

---

**Thí dụ 5.** *Giải phương trình*

$$x^2 - 2x - 1 = 2(1 - x)\sqrt{x^2 + 2x - 1}. \qquad (5)$$

*Lời giải.* Đặt $\sqrt{x^2 + 2x - 1} = t$ $(*)$ thì PT (5) trở thành:

$$t^2 + 2(x - 1)t - 4x = 0. \qquad (5a)$$

Coi (5a) là phương trình bậc hai với ẩn $t$, $x$ là tham số, ta có:

$$P = -4x = -2x \cdot 2; \qquad S = -2(x - 1) = -2x + 2.$$

Suy ra PT (5a) có hai nghiệm $t_1 = -2x$; $t_2 = 2$.

Thay $t$ tìm được vào PT $(*)$, giải ra ta có $x = -1 - \sqrt{6}$ và $x = -1 + \sqrt{6}$ là hai nghiệm của PT (5). $\square$

---

**Thí dụ 6.** *Giải phương trình*

$$x - 2\sqrt{x - 1} - (x - 1)\sqrt{x} + \sqrt{x^2 - x} = 0. \qquad (6)$$

*Lời giải.* ĐK $x \ge 1$. Đặt $\sqrt{x - 1} = t \ge 0$, $\sqrt{x} = u \ge 1$ thì $u > t$ và $t^2 - u^2 = -1 \Rightarrow u^2 - t^2 - 1 = 0$.

PT (6) trở thành $u^2 - 2t - t^2u + tu = u^2 - t^2 - 1 \Leftrightarrow$

$$(u - 1)t^2 + (2 - u)t - 1 = 0. \qquad (6a)$$

- Nếu $u = 1$ thì PT (6a) trở thành $t - 1 = 0 \Leftrightarrow t = 1$, trái với $u > t$.
- Nếu $u > 1$, coi (6a) là phương trình bậc hai với ẩn $t$ và $u$ là tham số, ta có $a + b + c = u - 1 + 2 - u - 1 = 0$ nên PT (6a) có hai nghiệm $t_1 = 1$; $t_2 = \dfrac{-1}{u - 1} < 0$ (loại).

Suy ra $x = 2$ là nghiệm duy nhất của PT (6). $\square$

*Nhận xét.* Nhiều bài toán không bắt buộc phải tìm nghiệm của phương trình bậc hai, nhưng nếu có thể nhẩm nghiệm (theo tổng và tích hoặc theo $a \pm b + c = 0$) thì cách giải sẽ tối ưu hơn. Sau đây là hai thí dụ minh họa.

---

**Thí dụ 7.** *Tìm $m$ ($m \ne 0$) và $n$ để phương trình*

$$mx^2 + (mn + 1)x + n = 0 \qquad (7)$$

*có nghiệm duy nhất bằng $\dfrac{1}{2}$.*

*Lời giải.*

*Cách 1.* PT (7) có nghiệm duy nhất bằng $\dfrac{1}{2}$ khi và chỉ khi

$$\begin{cases} \Delta = (mn - 1)^2 = 0 \\ m\left(\dfrac{1}{2}\right)^2 + (mn + 1)\dfrac{1}{2} + n = 0 \end{cases} \Leftrightarrow \begin{cases} m = -2 \\ n = -\dfrac{1}{2}. \end{cases}$$

*Cách 2.* Ta có

$$S = -\frac{mn + 1}{m} = (-n) + \left(-\frac{1}{m}\right); \qquad P = \frac{n}{m} = (-n) \cdot \left(-\frac{1}{m}\right).$$

Suy ra PT (7) luôn có nghiệm $x_1 = -n$; $x_2 = -\dfrac{1}{m}$.

Để PT (7) có nghiệm duy nhất là $\dfrac{1}{2}$ thì phải có $x_1 = x_2 = \dfrac{1}{2} \Leftrightarrow m = -2; \; n = -\dfrac{1}{2}$. $\square$

---

**Thí dụ 8.** *Cho phương trình*

$$(m + 2)x^2 + (1 - 3m)x + 2m - 3 = 0. \qquad (8)$$

*Trong trường hợp phương trình (8) có hai nghiệm $x_1, x_2$, tìm hệ thức liên hệ giữa $x_1, x_2$ không phụ thuộc vào $m$.*

*Lời giải.*

*Cách 1.* Điều kiện để PT (8) có hai nghiệm $x_1, x_2$ là

$$\begin{cases} m + 2 \ne 0 \\ \Delta = (m - 5)^2 \ge 0 \end{cases} \Leftrightarrow m \ne -2.$$

Khi đó $x_1 + x_2 = \dfrac{3m - 1}{m + 2}$; $x_1 x_2 = \dfrac{2m - 3}{m + 2}$.

Tiếp theo dùng phương pháp thế hoặc phương pháp cộng để khử $m$, ta thu được $x_1 + x_2 = 1 + x_1 x_2$.

*Cách 2.* ĐK $m \ne -2$. Khi đó PT (8) là một PT bậc hai thỏa mãn $a + b + c = 0$ nên có hai nghiệm $x_1 = 1$, $x_2 = \dfrac{2m - 3}{m + 2}$. Lại có:

$$x_1 + x_2 = x_1 + 1 \cdot x_2 = 1 + x_1 x_2 \Rightarrow x_1 + x_2 = 1 + x_1 x_2. \quad \square$$

---

Xin "bật mí", các phương trình (1), (2a), (3a), (4), (5a), (6a), (7), (8) đều có biệt thức $\Delta$ dạng $\Delta = A^2$. Bạn đọc hãy giải lại các phương trình này bằng cách dùng công thức nghiệm hoặc bằng cách khác để lựa chọn cho mình cách giải phù hợp. Cuối cùng là một số bài tập để bạn đọc rèn luyện nhẩm nghiệm.

### Bài tập tự luyện

1. Giải phương trình $4x^2 - 8x + 3 = (1 - 2x)\sqrt{4x^2 - 6x + 3}$.
2. Giải phương trình $4\sqrt{1 - x} + 3x = 1 + 2\sqrt{1 + x} + \sqrt{1 - x^2}$.
3. Giải hệ phương trình $\begin{cases} x - \dfrac{4}{x} = 2y - \dfrac{2}{y} \\ 2x = y^3 + 3. \end{cases}$
4. Tìm $m$ để phương trình $1 + \dfrac{5m - 3}{x - m} = \dfrac{5(2m + 1)(1 - m)}{(x - m)(x - 3m + 1)}$ chỉ có một nghiệm và tìm nghiệm đó.
5. Tìm $m$ để phương trình $(2m + 1)x^2 - (2m^2 + m + 1)x + m = 0$ có hai nghiệm phân biệt khác $2012$.
6. Tìm $m$ để phương trình $2x^3 - (m + 2)x^2 - mx + m^2 = 0$ có hai nghiệm phân biệt; tìm hai nghiệm đó.
7. Cho $x_1, x_2$ là hai nghiệm của phương trình $x^2 + 2(m + 2)x - 4m - 12 = 0$.
   - a) Tìm hệ thức liên hệ giữa $x_1, x_2$ không phụ thuộc vào $m$.
   - b) Tìm $m$ sao cho: i) $x_1 = x_2^2$; ii) $1 < x_1 < x_2 < 3$.
8. Cho $x_1, x_2$ là hai nghiệm của phương trình $x^2 - 2x - m^2 + 4m - 3 = 0$. Tìm $m$ sao cho:
   - a) $x_1 = 5x_2$.
   - b) $(x_1 + 1)x_2$ đạt giá trị lớn nhất.
9. Trên mặt phẳng tọa độ $Oxy$, gọi $A$ và $B$ là hai giao điểm của đường thẳng $(d): y = 2(m - 1)x - m$ và parabol $(P): y = (m - 2)x^2$ ($m \ne 2$). Tìm $m$ sao cho:
   - a) $A$ và $B$ cùng nằm trong góc phần tư thứ nhất.
   - b) $x_A^3 + x_B^3 = 9$.
10. Cho phương trình $mx^2 - 5x - (m + 5) = 0$. Trong trường hợp phương trình có hai nghiệm $x_1, x_2$, tìm $m$ để $10x_1 x_2 - 3(x_1^2 + x_2^2) = 0$.
