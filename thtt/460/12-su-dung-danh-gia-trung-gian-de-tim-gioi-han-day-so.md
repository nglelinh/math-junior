---
layout: thtt_article
title: "Sử dụng đánh giá trung gian để tìm giới hạn dãy số"
slug: "12-su-dung-danh-gia-trung-gian-de-tim-gioi-han-day-so"
section: "Diễn đàn phương pháp giải toán"
author: "Trần Quốc Luật"
issue: 460
month: "10"
year: 2015
magazine_pages: "31–35"
pages: "31–35"
lang: vi
permalink: /thtt/460/12-su-dung-danh-gia-trung-gian-de-tim-gioi-han-day-so/
---

*TRẦN QUỐC LUẬT (GV THPT chuyên Hà Tĩnh)*

Với những dãy số xác định bởi công thức truy hồi có chứa tham số chỉ số $n$ (không tìm được công thức tổng quát hoặc không áp dụng trực tiếp được phương pháp điểm bất động), một hướng tiếp cận rất hiệu quả là tìm các **đánh giá trung gian** dạng $x_n \le L + \dfrac{1}{an + b}$ (hoặc $an + b$, $\dfrac{1}{\sqrt{an + b}}$) để chứng minh bằng quy nạp và áp dụng nguyên lí kẹp.

---

### Thí dụ 1
Cho dãy số $(x_n)$ xác định bởi:

$$x_1 = \frac{3}{2}; \qquad x_{n+1} = x_n^2 - 2x_n + \frac{2n + 11}{n + 5}, \quad \forall n \ge 1.$$

Chứng minh rằng dãy số có giới hạn hữu hạn và tìm giới hạn đó.

**Phân tích.** Điểm bất động là nghiệm của $x_0 = x_0^2 - 2x_0 + 2 \iff x_0 \in \{1, 2\}$. Dễ thấy $x_{n+1} = (x_n - 1)^2 + 1 + \dfrac{1}{n + 5} > 1$ với mọi $n \ge 1$. Ta dự đoán $\lim x_n = 1$ và tìm $a, b$ sao cho $x_n \le 1 + \dfrac{1}{an + b},\; \forall n \ge 1$.

Để quy nạp thành công (vì $f(x) = x^2 - 2x$ đồng biến trên $(1; +\infty)$), cần $0 < a + b \le 2$ và:

$$\left(1 + \frac{1}{ak + b}\right)^2 - 2\left(1 + \frac{1}{ak + b}\right) + \frac{2k + 11}{k + 5} \le 1 + \frac{1}{a(k + 1) + b}. \tag{**}$$

Chọn $b = 4a$ để đồng mẫu nhanh, $(**)$ trở thành $a(1 - a)(k + 4)^2 \ge k + 5$. Với $k = 1$ cần $25a(1 - a) \ge 6$ và $5a \le 2$; chọn $a = \dfrac{2}{5},\; b = \dfrac{8}{5}$ ta thu được đánh giá:

$$1 < x_n \le 1 + \frac{5}{2(n + 4)} = \frac{2n + 13}{2(n + 4)}, \quad \forall n \ge 1. \tag{*}$$

**Lời giải.** Ta đã có $x_n > 1,\; \forall n \ge 1$. Chứng minh $(*)$ bằng quy nạp: với $n = 1$, $x_1 = \frac{3}{2} \le \frac{15}{10}$ (đúng). Giả sử $x_k \le \dfrac{2k + 13}{2(k + 4)}$; vì $f(x) = x^2 - 2x$ đồng biến trên $(1; +\infty)$ nên:

$$x_{k+1} - \frac{2k + 15}{2(k + 5)} = f(x_k) + \frac{2k + 7}{2(k + 5)} \le f\left(\frac{2k + 13}{2(k + 4)}\right) + \frac{2k + 7}{2(k + 5)} = -\frac{(k - 1)(6k + 29)}{4(k + 4)^2(k + 5)} \le 0.$$

Theo nguyên lí kẹp, dãy $(x_n)$ hội tụ và $\lim x_n = 1$.

*(Trong các thí dụ dưới đây chỉ trình bày phần phân tích chọn đánh giá trung gian; bạn đọc tự hoàn thiện bước quy nạp.)*

---

### Thí dụ 2 *(VMO-2012)*
Cho dãy số $(x_n)$ xác định bởi $x_1 = 3;\; x_n = \dfrac{n + 2}{3n}(x_{n-1} + 2),\; \forall n \ge 2$. Chứng minh dãy có giới hạn hữu hạn và tìm giới hạn đó.

**Phân tích.** Dễ thấy $x_n > 1,\; \forall n \ge 1$ và dự đoán $\lim x_n = 1$. Tìm $a, b$ để $x_n \le 1 + \dfrac{1}{an + b}$ với $0 < a + b \le \dfrac{1}{2}$ và:

$$\frac{k + 3}{3(k + 1)}\left(3 + \frac{1}{ak + b}\right) \le 1 + \frac{1}{a(k + 1) + b}.$$

Chọn $b = 3a$, bất đẳng thức trở thành $2(1 - 3a)k \ge 24a + 1$. Với $k = 1$ cần $30a \le 1$; chọn $a = \dfrac{1}{30},\; b = \dfrac{1}{10}$ ta thu được:

$$1 < x_n \le \frac{n + 33}{n + 3}, \quad \forall n \ge 1 \implies \lim x_n = 1.$$

---

### Thí dụ 3
Cho dãy số $(x_n)$ xác định bởi $x_1 = \dfrac{3}{2};\; x_{n+1} = 2x_n - \dfrac{4n + 1}{nx_n},\; \forall n \ge 1$. Tìm giới hạn của dãy số đã cho.

**Phân tích.** Hàm $f_n(x) = 2x - \dfrac{4n + 1}{nx}$ đồng biến trên $(0; +\infty)$. Tìm $a, b$ sao cho $x_n \ge an + b,\; \forall n \ge k_0$. Bước quy nạp đòi hỏi:

$$2(ak + b) - \frac{4k + 1}{k(ak + b)} \ge a(k + 1) + b \iff a^2k^3 + (2ab - a^2)k^2 + (b^2 - ab - 4)k - 1 \ge 0.$$

Kiểm tra bước cơ sở tại $n = 3$ ($x_3 = \dfrac{77}{6} \ge 3a + b$), chọn $a = 1,\; b = 2,\; k_0 = 3$ thỏa mãn, nên $x_n \ge n + 2,\; \forall n \ge 3 \implies \lim x_n = +\infty$.

---

### Thí dụ 4 *(VMO-2011)*
Cho dãy số $(x_n)$ xác định bởi $x_1 = 1;\; x_n = \dfrac{2n}{(n - 1)^2}(x_{n-1} + \dots + x_1),\; \forall n \ge 2$. Với mỗi $n \ge 1$, đặt $y_n = x_{n+1} - x_n$. Chứng minh dãy $(y_n)$ có giới hạn hữu hạn.

**Phân tích.** Biến đổi hệ thức truy hồi cho:

$$x_{n+1} = \left(1 + \frac{1}{n} + \frac{1}{n^2} + \frac{1}{n^3}\right)x_n, \qquad y_n = \frac{n^2 + n + 1}{n^3}x_n.$$

Ta kiểm tra được $y_{n+1} > y_n,\; \forall n \ge 1$ vì $(n^2 + 1)(n^2 + 3n + 3) > (n^2 + n + 1)(n + 1)^2$. Để chứng minh $(y_n)$ bị chặn trên, ta tìm $a, b$ sao cho $x_n \le an + b$ với mọi $n \ge k_0$. Bước quy nạp tương đương $-(a + b)k^2 - (a + b)k - b \ge 0$, cần $a + b < 0,\; b < 0$. Chọn $a = 5,\; b = -6,\; k_0 = 2$ (vì $x_2 = 4 \le 5 \cdot 2 - 6$) cho $x_n \le 5n - 6,\; \forall n \ge 2$, suy ra $(y_n)$ tăng và bị chặn trên nên hội tụ.

---

### Thí dụ 5
Cho dãy số $(x_n)$ xác định bởi $x_1 = 2;\; x_{n+1} = x_n + \dfrac{n}{x_n},\; \forall n \ge 1$. Chứng minh rằng các dãy $y_n = \dfrac{x_n}{n}$ và $z_n = x_n - n$ có giới hạn hữu hạn và tìm các giới hạn đó.

**Phân tích.**
- Với $y_n = \dfrac{x_n}{n}$: $y_1 = 2,\; y_{n+1} = f_n(y_n)$ với $f_n(x) = x - \dfrac{x^2 - 1}{x(n + 1)}$ đồng biến trên $(1; +\infty)$, suy ra $y_n > 1,\; \forall n \ge 1$. Tìm $a, b$ để $y_n \le 1 + \dfrac{1}{an + b}$ dẫn tới $a^2k^2 + (a^2 + 3ab)k + 2b^2 + ab + b > 0$; chọn $a = 1,\; b = 0$ được $1 < y_n \le 1 + \dfrac{1}{n} \implies \lim y_n = 1$.
- Với $z_n = x_n - n$: $z_{n+1} = g_n(z_n)$ với $g_n(x) = x - \dfrac{x}{x + n}$ đồng biến trên $(0; +\infty)$ và $z_n > 0$. Tìm $a, b$ để $z_n \le \dfrac{1}{an + b}$ ($n \ge 2$) dẫn tới $a(a + b)k + ab - a + b^2 \ge 0$; chọn $a = \dfrac{1}{2},\; b = 1$ được $0 < z_n \le \dfrac{2}{n + 2},\; \forall n \ge 2 \implies \lim z_n = 0$.

---

### Thí dụ 6
Cho dãy số $(x_n)$ xác định bởi $x_1 = \dfrac{1}{2};\; x_{n+1} = \dfrac{nx_n^2}{1 + (n + 1)x_n},\; \forall n \ge 1$. Chứng minh dãy $y_n = \dfrac{x_2}{x_1} + \dfrac{x_3}{x_2} + \dots + \dfrac{x_{n+1}}{x_n}$ hội tụ và tìm giới hạn.

**Phân tích.** Ta có $\dfrac{x_{k+1}}{x_k} = \dfrac{kx_k}{1 + (k + 1)x_k} = kx_k - (k + 1)x_{k+1}$, do đó $y_n = x_1 - (n + 1)x_{n+1} = \dfrac{1}{2} - (n + 1)x_{n+1}$.

Dự đoán $\lim y_n = \dfrac{1}{2}$, ta chứng minh $x_n \le \dfrac{1}{n(an + b)}$. Do $f(x) = \dfrac{nx^2}{1 + (n + 1)x}$ đồng biến trên $(0; +\infty)$, điều kiện quy nạp đưa về $a^2k^3 + 2abk^2 + (b^2 - a)k - a > 0$, đúng với $a = b = 1$. Vậy $0 < x_n \le \dfrac{1}{n(n + 1)}$, suy ra $\dfrac{1}{2} - \dfrac{1}{n + 2} < y_n < \dfrac{1}{2} \implies \lim y_n = \dfrac{1}{2}$.

---

### Thí dụ 7 *(VMO-2015)*
Cho $a \in [0; 1]$ và dãy $(x_n)$ xác định bởi $x_1 = 3;\; x_{n+1} = \dfrac{x_n}{2} + \dfrac{n^2}{4n^2 + a}\sqrt{x_n^2 + 3},\; \forall n \ge 1$. Chứng minh $(x_n)$ có giới hạn hữu hạn.

**Phân tích.** Kẹp $a_n \ge x_n \ge b_n > 0$ bởi hai dãy:

$$a_1 = 3,\; a_{n+1} = \frac{a_n}{2} + \frac{1}{4}\sqrt{a_n^2 + 3}; \qquad b_1 = 3,\; b_{n+1} = \frac{b_n}{2} + \frac{n^2}{4n^2 + 1}\sqrt{b_n^2 + 3}.$$

Dễ chứng minh $\lim a_n = 1$. Mặt khác, theo Cauchy–Schwarz $\sqrt{4(b_n^2 + 3)} \ge b_n + 3$, nên $b_{n+1} \ge f_n(b_n)$ với $f_n(x) = \dfrac{x}{2} + \dfrac{n^2(x + 3)}{2(4n^2 + 1)}$ đồng biến trên $(0; +\infty)$. Tìm $a, b > 0$ sao cho $b_n \ge 1 - \dfrac{1}{an + b}$ dẫn tới:

$$3ak^3 + (3b - 5a - a^2)k^2 + (a - a^2 - 2ab)k + (b - a - ab - b^2) \ge 0.$$

Chọn $a = \dfrac{1}{3},\; b = 1$ được $(k + 1)(9k^2 + 2k - 6) \ge 0$ (đúng $\forall k \ge 1$). Do đó $a_n \ge x_n \ge b_n \ge 1 - \dfrac{3}{n + 3}$, theo nguyên lí kẹp ta có $\lim x_n = 1$.

---

### Thí dụ 8 *(Olympic vùng Duyên hải và Đồng bằng Bắc Bộ 2015)*
Cho dãy $(x_n)$ xác định bởi $x_1 = 2;\; x_{n+1} = \dfrac{(n + 1)^2}{x_n + 1},\; \forall n \ge 1$. Chứng minh dãy $y_n = \dfrac{x_n}{n}$ hội tụ và tìm giới hạn.

**Phân tích.** Ta có $y_1 = 2,\; y_{n+1} = \dfrac{n + 1}{ny_n + 1}$. Xét dãy chỉ số lẻ $z_n = y_{2n-1} > 1$: ta chứng minh $1 < z_n \le 1 + \dfrac{1}{n}$ (chọn $a = 1,\; b = 0$ cho điều kiện quy nạp $4k \ge 1$), suy ra $\lim z_n = 1$.

Với dãy chỉ số chẵn $t_n = y_{2n} < 1$, ta có $t_{n+1} = \dfrac{2n + 2}{(2n + 1)z_{n+1} + 1} \ge \dfrac{2(n + 1)^2}{2n^2 + 6n + 3}$, suy ra $\lim t_n = 1$. Vậy $\lim y_n = 1$.

---

### Thí dụ 9
Cho dãy $(x_n)$ xác định bởi $x_1 = 1;\; x_n = \dfrac{2n - 3}{2n}x_{n-1},\; \forall n \ge 2$. Chứng minh dãy $y_n = x_1 + \dots + x_n$ có giới hạn hữu hạn và tìm giới hạn đó.

**Phân tích.** Từ $x_{n-1} = 2\bigl[(n - 1)x_{n-1} - nx_n\bigr]$, suy ra $y_n = 2\bigl[1 - (n + 1)x_{n+1}\bigr]$. Đặt $z_n = nx_n$, ta có $z_1 = 1$ và $z_{n+1} = \dfrac{2n - 1}{2n}z_n$. Thử đánh giá dạng $\dfrac{1}{an + b}$ không thành công, chuyển sang đánh giá dạng $z_n \le \dfrac{1}{\sqrt{an + b}}$: điều kiện quy nạp là $(3a + 4b)k - a - b \ge 0$, chọn $a = 1,\; b = 0$ được $0 < z_n \le \dfrac{1}{\sqrt{n}}$. Do đó $\lim z_n = 0$ và $\lim y_n = 2$.

---

### Thí dụ 10
Cho dãy $(x_n)$ xác định bởi:

$$x_1 = 4; \qquad x_{n+1} = \frac{n + 1}{3n}\sqrt{x_n^2 + nx_n + 2n^2} + \frac{2n^2 + 3n + 1}{x_n + 5n}, \quad \forall n \ge 1.$$

Chứng minh rằng dãy $y_n = \dfrac{x_n}{n + 1}$ có giới hạn hữu hạn và tìm giới hạn đó.

**Phân tích.** Đặt $x_n = na_n$, ta có $a_{n+1} = \dfrac{\sqrt{a_n^2 + a_n + 2}}{3} + \dfrac{2n + 1}{n(a_n + 5)}$. Quy nạp được $a_n > 1,\; \forall n \ge 1$. Vì $\sqrt{a_n^2 + a_n + 2} < a_n + 1$ nên $a_{n+1} < g_n(a_n) = \dfrac{a_n + 1}{3} + \dfrac{2n + 1}{n(a_n + 5)}$ (đồng biến trên $(0; +\infty)$).

Tìm $a > 0$ (chọn $b = 0$) để $a_n \le 1 + \dfrac{1}{an}$ dẫn tới $(13 - 3a)a^2k^2 + (-3a^2 - 5a + 2)ak - a \ge 0$; chọn $a = \dfrac{1}{3}$ thỏa mãn ($2k \ge 1$). Suy ra $1 < a_n \le 1 + \dfrac{3}{n}$, do đó $\lim a_n = 1$ và $\lim y_n = 1$.

---

### Thí dụ 11
Cho dãy $(x_n)$ xác định bởi $x_0 = x_1 = 0$ và:

$$x_n = \sum_{i=1}^n \frac{(i - 1)(x_{i-1} + 1) + (n - i)(x_{n-i} + 1)}{n^2}, \quad \forall n \ge 2.$$

Chứng minh rằng dãy $y_n = \dfrac{x_n}{\ln n}$ có giới hạn hữu hạn và tìm giới hạn đó.

**Phân tích.** Rút gọn tổng ta được $x_{n+1} = \dfrac{n(n + 2)}{(n + 1)^2}x_n + \dfrac{2n}{(n + 1)^2}$ với mọi $n \ge 2$. Áp dụng định lí Stolz, nếu $\dfrac{nx_n}{(n + 1)^2} \to 0$ thì $y_n \to 2$. Ta chỉ cần chứng minh bằng quy nạp $x_n < 2\sqrt{n}$ ($\forall n \ge 2$): bước quy nạp đưa về $\dfrac{k^2 + 2k}{\sqrt{k} + \sqrt{k + 1}} > \dfrac{k^2 - k - 1}{k + \sqrt{k + 1}}$, luôn đúng với mọi $k \ge 2$. Suy ra $\lim y_n = 2$.

---

## Bài tập vận dụng

1. Cho dãy $(x_n)$ xác định bởi $x_1 = 1;\; x_{n+1} = \sqrt{n(n + 1)}\dfrac{x_n}{x_n^2 + n},\; \forall n \ge 1$. Chứng minh dãy có giới hạn hữu hạn.
2. Cho dãy $(x_n)$ xác định bởi $x_1 = \dfrac{1}{2};\; x_{n+1} = x_n + \dfrac{\sqrt[3]{x_n}}{n^2},\; \forall n \ge 1$. Chứng minh dãy có giới hạn hữu hạn.
3. Cho hai dãy $(x_n), (y_n)$ xác định bởi $x_1 = 2;\; y_1 = 1;\; x_{n+1} = x_n^2 + 1;\; y_{n+1} = x_ny_n,\; \forall n \ge 1$. Chứng minh dãy $z_n = \dfrac{x_n}{y_n}$ có giới hạn hữu hạn.
4. Cho dãy $(x_n)$ xác định bởi $x_0 = 1{,}9;\; x_n = \dfrac{x_{n-1}^2 - 1}{n},\; \forall n \ge 1$. Chứng minh dãy có giới hạn hữu hạn.
