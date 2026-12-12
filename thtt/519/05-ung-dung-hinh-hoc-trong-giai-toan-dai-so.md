---
layout: thtt_article
title: "Ứng dụng hình học trong giải toán đại số"
slug: "05-ung-dung-hinh-hoc-trong-giai-toan-dai-so"
section: "Diễn đàn dạy học toán"
author: "Nguyễn Tiên Tiến (GV THPT Gia Viễn B, Ninh Bình)"
issue: 519
month: 9
year: 2020
magazine_pages: "18–21, 24"
pages: "18–21, 24"
lang: vi
permalink: /thtt/519/05-ung-dung-hinh-hoc-trong-giai-toan-dai-so/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/519/photos/sec-dien-dan-day-hoc-toan.webp' | relative_url }}" alt="Chuyên mục Diễn đàn dạy học toán">
</figure>

Bài viết trình bày kỹ thuật sử dụng vị trí tương đối giữa đường thẳng với đường tròn trong mặt phẳng $Oxy$ và giữa mặt phẳng với mặt cầu trong không gian $Oxyz$ để giải quyết hiệu quả nhiều bài toán bất đẳng thức và tìm giá trị lớn nhất, giá trị nhỏ nhất.

### A. Kiến thức cần biết

**1) Trong mặt phẳng $Oxy$:** Cho điểm $A(x_0; y_0)$, đường thẳng $\Delta: ax + by + c = 0$ ($a^2 + b^2 \neq 0$) và đường tròn $(C): (x - m)^2 + (y - n)^2 = R^2$ có tâm $I(m; n)$, bán kính $R$.
- Khoảng cách từ $A$ đến $\Delta$: $d(A, \Delta) = \dfrac{|ax_0 + by_0 + c|}{\sqrt{a^2 + b^2}}$.
- Điều kiện cần và đủ để $\Delta$ và $(C)$ có điểm chung: $d(I, \Delta) \le R$.
- Nếu $A \in (C)$, tiếp tuyến của $(C)$ tại $A$ có phương trình:
  $$(x_0 - m)(x - m) + (y_0 - n)(y - n) = R^2.$$

**2) Trong không gian $Oxyz$:** Cho điểm $A(x_0; y_0; z_0)$, mặt phẳng $(\alpha): ax + by + cz + d = 0$ và mặt cầu $(S): (x - m)^2 + (y - n)^2 + (z - p)^2 = R^2$ có tâm $I(m; n; p)$, bán kính $R$.
- Khoảng cách từ $A$ đến $(\alpha)$: $d(A, (\alpha)) = \dfrac{|ax_0 + by_0 + cz_0 + d|}{\sqrt{a^2 + b^2 + c^2}}$.
- Điều kiện cần và đủ để $(\alpha)$ và $(S)$ có điểm chung: $d(I, (\alpha)) \le R$.
- Nếu $A \in (S)$, tiếp diện của $(S)$ tại $A$ có phương trình:
  $$(x_0 - m)(x - m) + (y_0 - n)(y - n) + (z_0 - p)(z - p) = R^2.$$

### B. Thí dụ minh họa

#### Thí dụ 1

Cho các số thực $a, b$ thỏa mãn $a^2 + b^2 + 16 = 8a + 6b$.
- a) Chứng minh rằng $10 \le 4a + 3b \le 40$.
- b) Chứng minh rằng $7b \le 24a \le 7b + 150$.

**Lời giải.** Viết lại giả thiết: $(a - 4)^2 + (b - 3)^2 = 9$.
Trong mặt phẳng $Oxy$, xét đường tròn $(C): (x - 4)^2 + (y - 3)^2 = 9$ (tâm $I(4; 3)$, bán kính $R = 3$) và hai đường thẳng $d_1: 4x + 3y - m = 0$, $d_2: 24x - 7y - n = 0$.
- a) Do tồn tại $(a; b) \in (C) \cap d_1$:
  $$d(I, d_1) \le R \iff \frac{|25 - m|}{5} \le 3 \iff |25 - m| \le 15 \iff 10 \le m \le 40.$$
  Suy ra $10 \le 4a + 3b \le 40$.
- b) Do $(C)$ và $d_2$ có điểm chung:
  $$d(I, d_2) \le R \iff \frac{|75 - n|}{\sqrt{24^2 + (-7)^2}} \le 3 \iff |75 - n| \le 75 \iff 0 \le n \le 150.$$
  Suy ra $0 \le 24a - 7b \le 150$, hay $7b \le 24a \le 7b + 150$.

#### Thí dụ 2

Cho $x, y \in \mathbb{R}$ thỏa mãn $x^2 + y^2 - 2x - 4y + 4 = 0$. Tìm giá trị lớn nhất và nhỏ nhất của $S = x^2 + y^2 + 4x + 2y$.

**Lời giải.** Từ giả thiết, $x^2 + y^2 = 2x + 4y - 4$, suy ra $S = 6x + 6y - 4 \iff 6x + 6y - S - 4 = 0$.
Trong $Oxy$, đường tròn $(C): x^2 + y^2 - 2x - 4y + 4 = 0$ có tâm $I(1; 2)$, bán kính $R = 1$, và đường thẳng $\Delta: 6x + 6y - S - 4 = 0$.
Điều kiện để $(C)$ và $\Delta$ có điểm chung:
$$d(I, \Delta) \le R \iff \frac{|14 - S|}{\sqrt{6^2 + 6^2}} \le 1 \iff 14 - 6\sqrt{2} \le S \le 14 + 6\sqrt{2}.$$
Vậy $\max S = 14 + 6\sqrt{2}$ và $\min S = 14 - 6\sqrt{2}$.

#### Thí dụ 3 (Trích đề thi HSG lớp 12 tỉnh Đồng Tháp, năm học 2019–2020)

Cho $x, y \in \mathbb{R}$ thỏa mãn $x^2 + 4y^2 + 1 = 2x + 8y$. Tìm GTLN và GTNN của $A = \dfrac{10y - 2x - 14}{2y + x + 1}$.

**Lời giải.** Biến đổi giả thiết: $(x - 1)^2 + (2y - 2)^2 = 4$.
Đặt $X = x,\; Y = 2y$, ta có $(X - 1)^2 + (Y - 2)^2 = 4$ $(*)$ và $A = \dfrac{5Y - 2X - 14}{Y + X + 1}$.
Vì $(X + Y - 3)^2 \le 2\big[(X - 1)^2 + (Y - 2)^2\big] = 8$, nên $4 - 2\sqrt{2} \le X + Y + 1 \le 4 + 2\sqrt{2} \implies$ mẫu số luôn dương.
Viết lại: $(A + 2)X + (A - 5)Y + A + 14 = 0$.
Xét đường tròn $(C): (X - 1)^2 + (Y - 2)^2 = 4$ (tâm $I(1; 2)$, $R = 2$) và đường thẳng $\Delta: (A + 2)X + (A - 5)Y + A + 14 = 0$.
Điều kiện có điểm chung:
$$d(I, \Delta) \le R \iff \frac{|4A + 6|}{\sqrt{(A + 2)^2 + (A - 5)^2}} \le 2 \iff A^2 + 9A - 10 \le 0 \iff -10 \le A \le 1.$$
Vậy $\min A = -10$ và $\max A = 1$.

*Chú ý (Tìm điểm đạt cực trị bằng phương trình tiếp tuyến):* Mọi tiếp tuyến của $(C)$ tại $(X_0; Y_0)$ có dạng $(X_0 - 1)(X - 1) + (Y_0 - 2)(Y - 2) = 4$.
- Khi $A = 1$: $\Delta: 3X - 4Y + 15 = 0 \iff \left(-\dfrac{1}{5} - 1\right)(X - 1) + \left(\dfrac{18}{5} - 2\right)(Y - 2) = 4$. Suy ra $X = -\dfrac{1}{5}, Y = \dfrac{18}{5}$, hay $x = -\dfrac{1}{5}, y = \dfrac{9}{5}$.
- Khi $A = -10$: $\Delta: 8X + 15Y = 4 \iff \left(\dfrac{1}{17} - 1\right)(X - 1) + \left(\dfrac{4}{17} - 2\right)(Y - 2) = 4$. Suy ra $X = \dfrac{1}{17}, Y = \dfrac{4}{17}$, hay $x = \dfrac{1}{17}, y = \dfrac{2}{17}$.

#### Thí dụ 4

Cho $x, y \in \mathbb{R}$ thỏa mãn $2x^2 + 2xy + y^2 = \dfrac{4}{5}$. Gọi $S$ là tập giá trị của $T = \dfrac{7x - 2y - 3}{4x + y + 3}$. Hỏi $S$ chứa bao nhiêu số nguyên?

**Lời giải.** Nhân hai vế giả thiết với $2$: $(2x + y)^2 + y^2 = \dfrac{8}{5}$.
Đặt $X = 2x + y,\; Y = y$, suy ra $2x = X - Y$, đường tròn $(C): X^2 + Y^2 = \left(\dfrac{2\sqrt{10}}{5}\right)^2$ (tâm $O(0; 0)$, $R = \dfrac{2\sqrt{10}}{5}$) và:
$$T = \frac{7X - 11Y - 6}{4X - 2Y + 6} \iff (4T - 7)X + (11 - 2T)Y + 6T + 6 = 0.$$
Điều kiện $(C)$ cắt $\Delta$:
$$d(O, \Delta) \le R \iff \frac{6|T + 1|}{\sqrt{(4T - 7)^2 + (11 - 2T)^2}} \le \frac{2\sqrt{10}}{5} \iff T^2 + 58T - 59 \le 0 \iff -59 \le T \le 1.$$
Vậy $S = [-59; 1]$, chứa tất cả $61$ số nguyên.

#### Thí dụ 5

Cho $x, y, z \in \mathbb{R}$ thỏa mãn $x^2 + y^2 + z^2 = 4$. Tìm GTLN và GTNN của $f(x, y, z) = \dfrac{x - 3y - z - 1}{x + y + 2z - 5}$.

**Lời giải.** Đặt $m = \dfrac{x - 3y - z - 1}{x + y + 2z - 5}$, suy ra mặt phẳng:
$$(\alpha): (m - 1)x + (m + 3)y + (2m + 1)z + 1 - 5m = 0.$$
Xét mặt cầu $(S): x^2 + y^2 + z^2 = 4$ (tâm $O(0; 0; 0)$, $R = 2$). Điều kiện $(S)$ và $(\alpha)$ có điểm chung:
$$d(O, (\alpha)) \le 2 \iff \frac{|1 - 5m|}{\sqrt{(m - 1)^2 + (m + 3)^2 + (2m + 1)^2}} \le 2 \iff m^2 - 42m - 43 \le 0 \iff -1 \le m \le 43.$$
Vậy $\max f = 43$ và $\min f = -1$.

*Chú ý (Tìm điểm đạt cực trị bằng tiếp diện $x_0 x + y_0 y + z_0 z = 4$):*
- Khi $m = -1$: $(\alpha): 2x - 2y + z = 6 \iff \dfrac{4}{3}x - \dfrac{4}{3}y + \dfrac{2}{3}z = 4 \implies (x; y; z) = \left(\dfrac{4}{3}; -\dfrac{4}{3}; \dfrac{2}{3}\right)$.
- Khi $m = 43$: $(\alpha): 42x + 46y + 87z = 214 \iff \dfrac{84}{107}x + \dfrac{92}{107}y + \dfrac{174}{107}z = 4 \implies (x; y; z) = \left(\dfrac{84}{107}; \dfrac{92}{107}; \dfrac{174}{107}\right)$.

### C. Bài tập tự luyện

**Bài 1.** Cho $a, b \in \mathbb{R}$ thỏa mãn $\dfrac{(a - 2)^2}{9} + \dfrac{(2b + 3)^2}{4} = 1$.
a) Chứng minh rằng $-6 \le 4a + 5b \le 7$.
b) Chứng minh rằng $4b - 1 \le a \le 4b + 9$.

**Bài 2.** Cho $x, y \in \mathbb{R}$ thỏa mãn $x^2 + (y - 2)^2 = 9$. Tìm GTLN và GTNN của $F = \dfrac{x - 2y + 3}{2x + y + 5}$.

**Bài 3.** Cho $a, b \in \mathbb{R}$ thỏa mãn $4a^2 + 9b^2 - 12b - 5 = 0$. Tìm GTLN và GTNN của $M = \dfrac{2a - 6b + 3}{4a + 3b + 5}$.

**Bài 4.** Cho $x, y, z \in \mathbb{R}$ thỏa mãn $x^2 + y^2 + z^2 = 4$. Tìm GTLN và GTNN của $f(x, y, z) = \dfrac{x + 3y + z + 1}{2x + y - z - 5}$.

**Bài 5.** Cho $x, y, z \in \mathbb{R}$ thỏa mãn $5x^2 + 10y^2 + z^2 + 10xy - 4 = 0$. Gọi $S$ là tập giá trị của $F = \dfrac{x - 6y + z + 1}{3x + 2y + 2z - 5}$. Tập $S$ có bao nhiêu số nguyên?

**Bài 6.** Cho $x, y \in \mathbb{R}$ thỏa mãn $32^{2x^2 + 3xy - 1} + 20x^2 + 20xy + 10y^2 = 2^{5xy - 5y^2 - 1} + 8$. Tìm GTLN và GTNN của $T = \dfrac{7x - 2y - 3}{4x + y + 3}$.

**Bài 7.** Biết hệ phương trình $\begin{cases} mx - y + 1 = 0 \\ x^2 + 4y^2 = 1 \end{cases}$ có nghiệm duy nhất $(x; y)$. Giá trị của $m^2$ bằng:
A. $\dfrac{3}{4}$ &emsp; B. $\dfrac{1}{2}$ &emsp; C. $\dfrac{4}{5}$ &emsp; D. $\dfrac{2}{3}$.

**Bài 8.** Cho $x, y \in \mathbb{R}$ thỏa mãn $(x - 3)^2 + (y - 3)^2 = 6$. Giá trị lớn nhất của $\dfrac{y}{x}$ bằng:
A. $3 + 2\sqrt{2}$ &emsp; B. $6 + 2\sqrt{3}$ &emsp; C. $3\sqrt{3}$ &emsp; D. $6$.

**Bài 9.** Cho $a, b \in \mathbb{R}$ thỏa mãn $a^2 + b^2 > 1$ và $\log_{a^2 + b^2}(a + b) \ge 1$. Giá trị lớn nhất của $P = 2a + 4b - 3$ là:
A. $\sqrt{10}$ &emsp; B. $2\sqrt{10}$ &emsp; C. $\dfrac{1}{\sqrt{10}}$ &emsp; D. $\dfrac{\sqrt{10}}{2}$.

**Bài 10** *(Trích đề thi thử năm 2019, THPT chuyên Hà Tĩnh)*. Cho $x, y \in \mathbb{R}$ thỏa mãn $x^2 - xy + y^2 = 1$ và hàm số $f(t) = 2t^3 - 3t^2 + 1$. Gọi $M, m$ là GTLN và GTNN của $Q = f\!\left(\dfrac{5x - y + 2}{x + y + 4}\right)$. Tổng $M + m$ bằng:
A. $-4 - 3\sqrt{2}$ &emsp; B. $-4 - 5\sqrt{2}$ &emsp; C. $-4 - 4\sqrt{2}$ &emsp; D. $-4 - 2\sqrt{2}$.

**Bài 11** *(Trích đề thi thử năm 2020, Sở GDĐT Thái Nguyên)*. Cho $x, y, z \in \mathbb{R}$ thỏa mãn:
$$\log_4\!\left(\frac{x + y + z}{x^2 + y^2 + z^2 + 1}\right) = x(x - 4) + y(y - 4) + z(z - 4).$$
Giá trị lớn nhất của $K = \dfrac{x + 2y}{x + y + z}$ thuộc khoảng nào dưới đây?
A. $(3; 4)$ &emsp; B. $(-2; -1)$ &emsp; C. $(4; 5)$ &emsp; D. $(1; 2)$.

**Bài 12** *(Trích đề kiểm định chất lượng lớp 12 tỉnh Ninh Bình, năm học 2019–2020)*. Cho $x, y \in \mathbb{R}$ thỏa mãn $\log_2(3 + x^2 + y^2) + \log_{\frac{1}{2}}(xy + 4) = 0$. Gọi $M, m$ là GTLN và GTNN của $F = \dfrac{5x - y}{x + y + 4}$. Giá trị của $M^2 + m^2$ bằng:
A. $\dfrac{100}{9}$ &emsp; B. $50$ &emsp; C. $\dfrac{67}{9}$ &emsp; D. $\dfrac{58}{9}$.

**Bài 13** *(Trích đề thi HSG lớp 12 tỉnh Bắc Giang, năm học 2019–2020)*. Cho $a, b \in \mathbb{R}$ thỏa mãn $\log_{a^2 + 4b^2 + 1}(2a - 8b) = 1$. Gọi $M = \dfrac{x + \sqrt{y}}{2}$ ($x, y \in \mathbb{Z}$) là GTLN của $P = \dfrac{4b + 2}{a + 2b + 5}$. Giá trị $x + y$ bằng:
A. $26$ &emsp; B. $30$ &emsp; C. $18$ &emsp; D. $28$.

**Bài 14** *(Trích đề thi HSG lớp 12 tỉnh Ninh Bình, năm học 2019–2020)*. Cho số phức $z = x + yi$ ($x, y \in \mathbb{R}$) thỏa mãn $|z - 3 + 4i| = 2\sqrt{2}$. Gọi $M, m$ là GTLN và GTNN của $f(x, y) = \dfrac{x - 2y - 7}{2x + y + 6}$. Giá trị $M^2 + m^2$ bằng:
A. $\dfrac{80}{9}$ &emsp; B. $\dfrac{64}{9}$ &emsp; C. $\dfrac{82}{9}$ &emsp; D. $\dfrac{28}{3}$.

**Bài 15** *(Trích đề cương ôn tập học kỳ II lớp 12 trường THPT Chu Văn An – Hà Nội)*. Cho $x, y, z \in \mathbb{R}$ thỏa mãn:
$$\log_{16}\!\left(\frac{x + y + z}{2x^2 + 2y^2 + 2z^2 + 1}\right) = x(x - 2) + y(y - 2) + z(z - 2).$$
Tổng GTLN và GTNN của $F = \dfrac{x + y - z}{x + y + z}$ bằng:
A. $\dfrac{1}{3}$ &emsp; B. $-\dfrac{1}{3}$ &emsp; C. $\dfrac{2}{3}$ &emsp; D. $-\dfrac{2}{3}$.
