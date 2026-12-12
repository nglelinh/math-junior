---
layout: thtt_article
title: "Bàn về một phương pháp dồn biến hay trong chứng minh bất đẳng thức"
slug: "08-ban-ve-mot-phuong-phap-don-bien-hay-trong-chung-minh-bat-dang-thuc"
section: "Phương pháp giải toán"
author: "Trần Trung Dũng (B12, D48, T31, Bộ Công an)"
issue: 519
month: 9
year: 2020
magazine_pages: "34–39"
pages: "34–39"
lang: vi
permalink: /thtt/519/08-ban-ve-mot-phuong-phap-don-bien-hay-trong-chung-minh-bat-dang-thuc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/519/photos/sec-phuong-phap-giai-toan.webp' | relative_url }}" alt="Chuyên mục Phương pháp giải toán">
</figure>

Nhiều bài toán bất đẳng thức đối xứng ba biến có giả thiết ràng buộc chặt như $ab + bc + ca + abc = 4$, $a^2 + b^2 + c^2 + abc = 4$, hay $a + b + c + abc = 4$ thường gây khó khăn nếu áp dụng trực tiếp các bất đẳng thức cổ điển. Bài viết giới thiệu kỹ thuật **dồn hai biến $a, b$ về cùng một biến phụ $t$** thỏa mãn chính đẳng thức giả thiết với biến thứ ba $c$ (tức thay $a, b$ bởi $t$ vào đẳng thức điều kiện để giải tìm $t$ theo $c$), từ đó đưa bất đẳng thức về một biến duy nhất.

### Thí dụ 1 (Việt Nam 1996)

Cho $a, b, c > 0$ thỏa mãn $ab + bc + ca + abc = 4$. Chứng minh rằng:
$$a + b + c \ge ab + bc + ca.$$

**Lời giải.** Không mất tính tổng quát, giả sử $c = \min(a, b, c)$, suy ra $0 < c \le 1$.
Xét số dương $t$ thỏa mãn đẳng thức giả thiết khi $a = b = t$:
$$(c + 1)t^2 + 2ct - 4 = 0. \quad (1)$$
Giải phương trình bậc hai theo $t$ với $\Delta' = c^2 + 4(c + 1) = (c + 2)^2$, ta được $t = \dfrac{2}{c + 1}$.
Trừ giả thiết cho $(1)$:
$$(ab - t^2)(c + 1) + c(a + b - 2t) = 0 \iff t^2 - ab = \frac{c}{c + 1}(a + b - 2t). \quad (2)$$
Suy ra $a + b \ge 2t$ (vì nếu $a + b < 2t$ thì $2t > 2\sqrt{ab} \implies t^2 - ab > 0$, kết hợp $(2)$ lại cho $a + b > 2t$, vô lý).
Ta chứng minh bước dồn biến:
$$a + b + c - (ab + bc + ca) \ge 2t + c - (t^2 + 2ct) \quad (3)$$
$$\iff (a + b - 2t)(1 - c) - (ab - t^2) \ge 0 \iff (a + b - 2t)\left(1 - c + \frac{c}{c + 1}\right) \ge 0,$$
luôn đúng vì $a + b - 2t \ge 0$ và $0 < c \le 1$.
Cuối cùng chứng minh $2t + c - (t^2 + 2ct) \ge 0$ $(4)$. Thay $t = \dfrac{2}{c + 1}$, $(4)$ tương đương với $c(c - 1)^2 \ge 0$ (đúng). Từ $(3)$ và $(4)$ suy ra đpcm.

### Thí dụ 2

Cho $a, b, c > 0$ thỏa mãn $ab + bc + ca + abc = 4$. Chứng minh rằng:
$$a^2 + b^2 + c^2 + abc + 8 \ge 4(a + b + c).$$

**Lời giải.** Tương tự Thí dụ 1, giả sử $c = \min(a, b, c) \in (0; 1]$ và chọn $t = \dfrac{2}{c + 1} \ge 1$.
Bước dồn biến:
$$a^2 + b^2 + c^2 + abc + 8 - 4(a + b + c) \ge 2t^2 + c^2 + ct^2 + 8 - 4(2t + c) \quad (1)$$
$$\iff (a + b)^2 - 4t^2 + (2 - c)(t^2 - ab) - 4(a + b - 2t) \ge 0$$
$$\iff (a + b - 2t)\left(a + b + 2t - 4 + (2 - c)\frac{c}{c + 1}\right) \ge 0. \quad (2)$$
Vì $t \ge 1$ và $a + b \ge 2t$ nên $a + b + 2t - 4 \ge 0$ và $(2 - c)\dfrac{c}{c + 1} > 0$, suy ra $(2)$ đúng.
Tiếp theo chứng minh $2t^2 + c^2 + ct^2 + 8 - 4(2t + c) \ge 0$ $(3)$. Thay $t = \dfrac{2}{c + 1}$, $(3)$ tương đương với $c^2(c - 1)^2 \ge 0$ (hiển nhiên đúng).

### Thí dụ 3 (USA MO 2001)

Cho $a, b, c \ge 0$ thỏa mãn $a^2 + b^2 + c^2 + abc = 4$. Chứng minh rằng:
$$abc + 2 \ge ab + bc + ca \ge abc.$$

**Lời giải.** Dễ thấy $a, b, c \le 2$. Giả sử $c = \min(a, b, c)$, khi đó $0 \le c \le 1$.
Vế phải hiển nhiên: $ab + bc + ca - abc = ab(1 - c) + bc + ca \ge 0$.
Để chứng minh vế trái, đặt $t = \sqrt{2 - c}$, ta có $2t^2 + c^2 + t^2c = 4$. Trừ giả thiết:
$$a^2 + b^2 - 2t^2 + c(ab - t^2) = 0 \implies (a + b - 2t)(a + b + 2t) = (c - 2)(t^2 - ab). \quad (1)$$
Từ $a^2 + b^2 - 2t^2 = c(t^2 - ab)$ suy ra $a^2 + b^2 - 2t^2 \ge 0$ (vì nếu $2t^2 > a^2 + b^2$ thì $t^2 > ab \implies c(t^2 - ab) > 0$, mâu thuẫn). Do đó:
$$(a + b)^2 - 4t^2 = (a^2 + b^2 - 2t^2)\left(1 - \frac{2}{c}\right) \le 0 \implies a + b - 2t \le 0.$$
Bước dồn biến:
$$abc + 2 - (ab + bc + ca) \ge t^2c + 2 - (t^2 + 2ct) \quad (2)$$
$$\iff (t^2 - ab)(1 - c) - c(a + b - 2t) \ge 0 \iff (a + b - 2t)\left(\frac{(a + b + 2t)(1 - c)}{c - 2} - c\right) \ge 0,$$
luôn đúng vì $a + b - 2t \le 0$ và biểu thức trong ngoặc cũng $\le 0$ với mọi $c \in [0; 1]$.
Còn lại chứng minh $t^2c + 2 - (t^2 + 2ct) \ge 0$ $(3)$. Thay $t = \sqrt{2 - c}$, $(3)$ tương đương với $c(\sqrt{2 - c} - 1)^2 \ge 0$ (đúng).

### Thí dụ 4

Cho $a, b, c > 0$ thỏa mãn $a^2 + b^2 + c^2 + abc = 4$. Chứng minh rằng $a + b + c \le 3$.

**Lời giải.** Theo Thí dụ 3 (với $c = \min(a, b, c)$ và $t = \sqrt{2 - c}$), ta đã có $a + b \le 2t$.
Do đó chỉ cần chứng minh $2t + c \le 3 \iff 2\sqrt{2 - c} + c - 3 \le 0 \iff (\sqrt{2 - c} - 1)^2 \ge 0$, hiển nhiên đúng.

### Thí dụ 5

Cho $a, b, c \ge 0$ thỏa mãn $a^2 + b^2 + c^2 + 2abc = 1$. Chứng minh rằng:
$$a^2 + b^2 + c^2 \ge 4(a^2b^2 + b^2c^2 + c^2a^2).$$

**Lời giải.** Dễ thấy $a, b, c \le 1$. Giả sử $c = \min(a, b, c) \in \left[0; \dfrac{1}{2}\right]$.
Đặt $t = \sqrt{\dfrac{1 - c}{2}}$, ta có $2t^2 + c^2 + 2t^2c = 1$. Trừ giả thiết:
$$a^2 + b^2 - 2t^2 + 2c(ab - t^2) = 0 \iff t^2 - ab = \frac{1}{2c}(a^2 + b^2 - 2t^2). \quad (1)$$
Tương tự Thí dụ 3, suy ra $a^2 + b^2 - 2t^2 \ge 0$. Bước dồn biến:
$$a^2 + b^2 + c^2 - 4(a^2b^2 + b^2c^2 + c^2a^2) \ge 2t^2 + c^2 - 4(t^4 + 2c^2t^2) \quad (2)$$
$$\iff (a^2 + b^2 - 2t^2)(1 - 4c^2) + 4(t^4 - a^2b^2) \ge 0$$
$$\iff (a^2 + b^2 - 2t^2)\left(1 - 4c^2 + \frac{4(t^2 + ab)}{2c}\right) \ge 0,$$
đúng do $0 \le c \le \dfrac{1}{2}$ và $a^2 + b^2 - 2t^2 \ge 0$.
Cuối cùng chứng minh $2t^2 + c^2 - 4(t^4 + 2c^2t^2) \ge 0$ $(3)$. Thay $t = \sqrt{\dfrac{1 - c}{2}}$, $(3)$ tương đương với $c(2c - 1)^2 \ge 0$ (đúng).

### Thí dụ 6

Cho $a, b, c > 0$ thỏa mãn $a^2 + b^2 + c^2 + abc = 4$. Tìm giá trị lớn nhất của:
$$P = a(1 + c\sqrt{b}) + b(1 + a\sqrt{c}) + c(1 + b\sqrt{a}).$$

**Lời giải.** Viết $P = (a + b + c) + (ac\sqrt{b} + ba\sqrt{c} + cb\sqrt{a})$.
Theo Thí dụ 4, $a + b + c \le 3$ $(1)$.
Giả sử $c = \min(a, b, c) \in (0; 1]$ và $t = \sqrt{2 - c}$. Theo Thí dụ 3 ta có $2t \ge a + b$ và $t^2 \ge ab$. Do đó:
$$4t \ge 2(a + b) \ge (\sqrt{a} + \sqrt{b})^2 \implies 2\sqrt{t} \ge \sqrt{a} + \sqrt{b}, \quad \text{và } t \ge \sqrt{ab}$$
$$\implies 2t\sqrt{t} \ge (\sqrt{a} + \sqrt{b})\sqrt{ab} = a\sqrt{b} + b\sqrt{a} \implies 2ct\sqrt{t} \ge ac\sqrt{b} + cb\sqrt{a}.$$
Kết hợp $ab\sqrt{c} \le t^2\sqrt{c}$, ta được:
$$ac\sqrt{b} + ba\sqrt{c} + cb\sqrt{a} \le 2ct\sqrt{t} + t^2\sqrt{c} = 2c(2 - c)^{3/4} + (2 - c)\sqrt{c} = f(c).$$
Xét $f(c)$ trên $(0; 1]$:
$$f'(c) = 2(2 - c)^{3/4} - \frac{3}{2}c(2 - c)^{-1/4} - \sqrt{c} + \frac{2 - c}{2\sqrt{c}}.$$
Với $c \in (0; 1]$, ta có $2(2 - c)^{3/4} \ge 2$, $\dfrac{3}{2}c(2 - c)^{-1/4} \le \dfrac{3}{2}$, $\sqrt{c} \le 1$, $\dfrac{2 - c}{2\sqrt{c}} \ge \dfrac{1}{2}$, nên $f'(c) \ge 2 - \dfrac{3}{2} - 1 + \dfrac{1}{2} = 0$.
Vậy $f(c)$ đồng biến trên $(0; 1]$, suy ra $f(c) \le f(1) = 3$ $(2)$.
Từ $(1)$ và $(2)$ suy ra $P \le 6$. Đẳng thức đạt tại $a = b = c = 1$, vậy $\max P = 6$.

### Thí dụ 7

Cho ba số thực $a, b, c \in \left(\dfrac{1}{2}; \dfrac{3\sqrt{2}}{2}\right)$ thỏa mãn $2(a^2 + b^2 + c^2) + 3abc = 9$. Chứng minh rằng $a + b + c \ge abc + 2$.

**Lời giải.** Giả sử $c = \min(a, b, c)$, khi đó $\dfrac{1}{2} < c \le 1$.
Đặt $t = \sqrt{\dfrac{9 - 2c^2}{3c + 4}} \ge 1$, ta có $2(2t^2 + c^2) + 3ct^2 = 9$. Trừ giả thiết:
$$2(a^2 + b^2 - 2t^2) + 3c(ab - t^2) = 0 \iff t^2 - ab = \frac{2(a + b + 2t)}{3c - 4}(a + b - 2t). \quad (1)$$
Từ $2(a^2 + b^2 - 2t^2) = 3c(t^2 - ab)$ suy ra $a^2 + b^2 - 2t^2 \ge 0$ và $t^2 - ab \ge 0$. Do $3c - 4 < 0$, từ $(1)$ suy ra $a + b - 2t \le 0$.
Bước dồn biến:
$$a + b + c - abc - 2 \ge 2t + c - t^2c - 2 \quad (2)$$
$$\iff a + b - 2t + c(t^2 - ab) \ge 0 \iff (a + b - 2t)\frac{3c - 4 + 2ac + 2bc + 4tc}{3c - 4} \ge 0. \quad (3)$$
Trong hai số $a, b$ phải có một số $\ge 1$ (giả sử $a \ge 1$), do đó $2ac + 4tc + 3c - 4 \ge 9c - 4 > 0$ (vì $c > \dfrac{1}{2}$). Vì $2bc \ge 0$, $3c - 4 < 0$ và $a + b - 2t \le 0$, bất đẳng thức $(3)$ đúng.
Tiếp theo chứng minh $2t + c - t^2c - 2 \ge 0$ $(4)$. Coi vế trái là tam thức bậc hai ẩn $t$ có hai nghiệm là $1$ và $\dfrac{2 - c}{c} \ge 1$.
Với $\dfrac{1}{2} < c < 1$, ta chỉ cần chứng minh $t \le \dfrac{2 - c}{c}$:
$$\frac{9 - 2c^2}{3c + 4} \le \frac{(2 - c)^2}{c^2} \iff 2c^4 + 3c^3 - 17c^2 - 4c + 16 \ge 0 \iff (c - 1)(2c^3 + 5c^2 - 12c - 16) \ge 0,$$
đúng với $c \in \left(\dfrac{1}{2}; 1\right]$. Vậy $(4)$ đúng, suy ra đpcm.

### Thí dụ 8

Cho $a, b, c \ge 0$ thỏa mãn $a + b + c + abc = 4$. Chứng minh rằng:
$$a^2 + b^2 + c^2 + 12 \ge 5(ab + bc + ca).$$

**Lời giải.** Giả sử $c = \min(a, b, c) \in [0; 1]$.
- Nếu $c = 0$: $a + b = 4 \implies ab \le 4$, nên $a^2 + b^2 + 12 \ge 2ab + 12 \ge 2ab + 3ab = 5ab$.
- Nếu $c > 0$: đặt $t = \dfrac{-1 + \sqrt{1 - c^2 + 4c}}{c}$, dễ thấy $t \ge 1$ và $2t + c + t^2c = 4$ $(1)$.
  Trừ giả thiết cho $(1)$: $a + b - 2t = c(t^2 - ab)$, suy ra $a + b - 2t \ge 0$, $t^2 - ab \ge 0$ và $t^2 - ab = \dfrac{a + b - 2t}{c}$.
  Bước dồn biến:
  $$a^2 + b^2 + c^2 + 12 - 5(ab + bc + ca) \ge 2t^2 + c^2 + 12 - 5(t^2 + 2ct) \quad (2)$$
  $$\iff (a + b - 2t)\left(a + b + 2t + \frac{7}{c} - 5c\right) \ge 0,$$
  đúng do $c \le 1 \implies \dfrac{7}{c} - 5c > 0$.
  Cuối cùng chứng minh $2t^2 + c^2 + 12 - 5(t^2 + 2ct) \ge 0$ $(4)$. Từ $(1)$ rút $c = \dfrac{4 - 2t}{1 + t^2}$ (với $1 \le t \le 2$), thay vào $(4)$ và quy đồng thu được:
  $$-3t^6 + 26t^4 - 40t^3 + 45t^2 - 56t + 28 \ge 0 \iff (t - 1)^2(2 - t)(3t^3 + 12t^2 + 7t + 14) \ge 0,$$
  hiển nhiên đúng với $t \in [1; 2]$. Bài toán được chứng minh.

### Bài tập

**Bài 1.** Cho $a, b, c \ge 1$ thỏa mãn $a + b + c + 2 = abc$. Chứng minh rằng:
$$bc\sqrt{a^2 - 1} + ca\sqrt{b^2 - 1} + ab\sqrt{c^2 - 1} \le \frac{3\sqrt{3}}{2}abc.$$

**Bài 2.** Cho $a, b, c \ge 0$ thỏa mãn $a + b + c + abc = 4$. Chứng minh rằng $3(a^2 + b^2 + c^2) + 13(ab + bc + ca) \ge 48$.

**Bài 3.** Cho $a, b, c > 0$ thỏa mãn $ab + bc + ca + abc = 4$. Tìm GTNN của $P = a + b + c + abc$.

**Bài 4.** Cho $a, b, c > 0$ thỏa mãn $ab + bc + ca + abc = 4$. Chứng minh rằng $\dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c} \ge a + b + c$.

**Bài 5.** Cho $a, b, c > 0$ thỏa mãn $a^2 + b^2 + c^2 + abc = 4$. Chứng minh rằng $\dfrac{ab}{c} + \dfrac{bc}{a} + \dfrac{ca}{b} \ge a^2 + b^2 + c^2$.
