---
layout: thtt_article
title: "Chứng minh bất đẳng thức bằng biểu thức liên kết"
slug: "08-chung-minh-bat-dang-thuc-bang-bieu-thuc-lien-ket"
section: "Phương pháp giải toán"
author: "Nguyễn Văn Nho (GV THPT Nguyễn Duy Trinh, Nghi Lộc, Nghệ An)"
issue: 502
month: "04"
year: 2019
magazine_pages: "24–27"
lang: vi
permalink: /thtt/502/08-chung-minh-bat-dang-thuc-bang-bieu-thuc-lien-ket/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/502/photos/sec-phuong-phap-giai-toan.webp' | relative_url }}" alt="Chuyên mục Phương pháp giải toán">
</figure>

Bài viết giới thiệu đến bạn đọc phương pháp chứng minh bất đẳng thức bằng cách sử dụng biểu thức liên kết. Đây là một phương pháp rất hiệu quả cho việc chứng minh một số dạng bất đẳng thức phân thức.

### 1. Khái niệm biểu thức liên kết

Xét biểu thức $P$ có dạng:
$$P = f(a)g(a, b) + f(b)g(b, c) + f(c)g(c, a), \quad \forall a, b, c \in D,$$
trong đó $f(x)$ là một đa thức, $g(x, y)$ là một phân thức đối xứng với hai biến $x$ và $y$. Ta gọi biểu thức:
$$Q = f(b)g(a, b) + f(c)g(b, c) + f(a)g(c, a), \quad \forall a, b, c \in D$$
là **biểu thức liên kết** của biểu thức $P$ nếu $(f(x) - f(y))g(x, y) = x^n - y^n$ với mọi $x, y \in D$ (và ngược lại $P$ là biểu thức liên kết của $Q$).

**Tính chất.** Nếu hai biểu thức $P, Q$ liên kết với nhau thì $P = Q$.

---

### 2. Một số áp dụng

**Thí dụ 1.** *Cho $a, b, c > 0$. Chứng minh rằng:*
$$\frac{a^2}{a + b} + \frac{b^2}{b + c} + \frac{c^2}{c + a} \ge \frac{1}{2}(a + b + c). \quad (1)$$

*Lời giải.* Gọi vế trái là $P$, và xét biểu thức liên kết $Q = \frac{b^2}{a + b} + \frac{c^2}{b + c} + \frac{a^2}{c + a}$. Khi đó:
$$P - Q = \frac{a^2 - b^2}{a + b} + \frac{b^2 - c^2}{b + c} + \frac{c^2 - a^2}{c + a} = (a - b) + (b - c) + (c - a) = 0 \Rightarrow P = Q.$$
Sử dụng $x^2 + y^2 \ge \frac{(x + y)^2}{2}$, ta có:
$$2P = P + Q = \frac{a^2 + b^2}{a + b} + \frac{b^2 + c^2}{b + c} + \frac{c^2 + a^2}{c + a} \ge \frac{a + b}{2} + \frac{b + c}{2} + \frac{c + a}{2} = a + b + c \Rightarrow P \ge \frac{a + b + c}{2}.$$
Dấu đẳng thức xảy ra khi và chỉ khi $a = b = c$.

**Thí dụ 2.** *Cho $a, b, c > 0$. Chứng minh rằng:*
$$\frac{a^2}{a + b} + \frac{b^2}{b + c} + \frac{c^2}{c + a} \ge \frac{ab}{a + b} + \frac{bc}{b + c} + \frac{ca}{c + a}. \quad (2)$$

*Lời giải.* Với $P, Q$ như Thí dụ 1, ta có $P = Q$. Áp dụng BĐT Bunyakovsky:
$$P^2 = PQ = \left(\frac{a^2}{a + b} + \frac{b^2}{b + c} + \frac{c^2}{c + a}\right)\left(\frac{b^2}{a + b} + \frac{c^2}{b + c} + \frac{a^2}{c + a}\right) \ge \left(\frac{ab}{a + b} + \frac{bc}{b + c} + \frac{ca}{c + a}\right)^2.$$
Suy ra đpcm. Dấu bằng xảy ra khi và chỉ khi $a = b = c$.

**Thí dụ 3.** *Cho ba số thực dương $x, y, z$ thỏa mãn $xyz = 1$. Chứng minh rằng:*
$$\frac{x^2}{x + y + y^3z} + \frac{y^2}{y + z + z^3x} + \frac{z^2}{z + x + x^3y} \ge 1.$$

*Lời giải.* Do $xyz = 1$ nên $y^3z = \frac{y^2}{x}$, suy ra vế trái viết lại là:
$$P = \frac{x^3}{x^2 + xy + y^2} + \frac{y^3}{y^2 + yz + z^2} + \frac{z^3}{z^2 + zx + x^2}.$$
Xét biểu thức liên kết $Q = \frac{y^3}{x^2 + xy + y^2} + \frac{z^3}{y^2 + yz + z^2} + \frac{x^3}{z^2 + zx + x^2}$. Ta có $P - Q = (x - y) + (y - z) + (z - x) = 0 \Rightarrow P = Q$.

Mặt khác, từ $\frac{ab}{a^2 + ab + b^2} \le \frac{1}{3}$ suy ra $\frac{x^2 - xy + y^2}{x^2 + xy + y^2} = 1 - \frac{2xy}{x^2 + xy + y^2} \ge \frac{1}{3}$. Do đó:
$$2P = P + Q = \sum_{\text{cyc}} (x + y)\frac{x^2 - xy + y^2}{x^2 + xy + y^2} \ge \frac{2(x + y + z)}{3} \ge 2\sqrt[3]{xyz} = 2 \Rightarrow P \ge 1.$$
Dấu đẳng thức xảy ra khi và chỉ khi $x = y = z = 1$.

**Thí dụ 4.** *Cho $a, b, c > 0$. Chứng minh rằng:*
$$\frac{a^4}{(a^2 + b^2)(a + b)} + \frac{b^4}{(b^2 + c^2)(b + c)} + \frac{c^4}{(c^2 + a^2)(c + a)} \ge \frac{1}{4}(a + b + c).$$

*Lời giải.* Đặt biểu thức liên kết $Q = \sum_{\text{cyc}} \frac{b^4}{(a^2 + b^2)(a + b)}$, ta có $P - Q = (a - b) + (b - c) + (c - a) = 0 \Rightarrow P = Q$.

Vì $x^4 + y^4 \ge \frac{(x^2 + y^2)^2}{2} \ge \frac{(x^2 + y^2)(x + y)^2}{4}$, suy ra $\frac{x^4 + y^4}{(x^2 + y^2)(x + y)} \ge \frac{x + y}{4}$. Do đó $2P = P + Q \ge \frac{a + b + c}{2} \Rightarrow P \ge \frac{a + b + c}{4}$. Dấu bằng khi $a = b = c$.

**Thí dụ 5.** *Cho $a, b, c > 0$. Chứng minh rằng:*
$$\frac{a^5}{a^4 + ab(a^2 + b^2) + b^4 + a^2b^2} + \frac{b^5}{b^4 + bc(b^2 + c^2) + c^4 + b^2c^2} + \frac{c^5}{c^4 + ca(c^2 + a^2) + a^4 + c^2a^2} \ge \frac{1}{5}(a + b + c).$$

*Lời giải.* Với biểu thức liên kết $Q = \sum_{\text{cyc}} \frac{b^5}{a^4 + ab(a^2 + b^2) + b^4 + a^2b^2}$, ta dễ kiểm tra $P - Q = 0 \Rightarrow P = Q$. Lại có với mọi $x, y > 0$:
$$\frac{x^4 - x^3y + x^2y^2 - xy^3 + y^4}{x^4 + x^3y + x^2y^2 + xy^3 + y^4} \ge \frac{1}{5} \Leftrightarrow \left(\frac{x}{y} - 1\right)^2\left[2\left(\frac{x}{y} + \frac{1}{4}\right)^2 + \frac{15}{8}\right] \ge 0.$$
Từ đó $2P = P + Q \ge \frac{2(a + b + c)}{5} \Rightarrow P \ge \frac{a + b + c}{5}$. Dấu bằng khi $a = b = c$.

**Thí dụ 6.** *Cho các số thực dương $a, b, c$. Chứng minh rằng:*
$$\frac{(a + b)a^3}{a^2 + ab + b^2} + \frac{(b + c)b^3}{b^2 + bc + c^2} + \frac{(c + a)c^3}{c^2 + ca + a^2} \ge \frac{2(a + b + c)^2}{9}.$$

*Lời giải.* Xét $Q = \sum_{\text{cyc}} \frac{(a + b)b^3}{a^2 + ab + b^2}$. Ta có $P - Q = (a^2 - b^2) + (b^2 - c^2) + (c^2 - a^2) = 0 \Rightarrow P = Q$. Áp dụng $\frac{a^2 - ab + b^2}{a^2 + ab + b^2} \ge \frac{1}{3}$ và $x^2 + y^2 + z^2 \ge \frac{(x + y + z)^2}{3}$:
$$2P = P + Q \ge \frac{(a + b)^2 + (b + c)^2 + (c + a)^2}{3} \ge \frac{4(a + b + c)^2}{9} \Rightarrow P \ge \frac{2(a + b + c)^2}{9}.$$
Dấu đẳng thức xảy ra khi và chỉ khi $a = b = c$.

---

### Bài tập

1. Cho $a, b, c > 0$. Chứng minh rằng:
$$\frac{a^4}{a^3 + b^3 + ab(a + b)} + \frac{b^4}{b^3 + c^3 + bc(b + c)} + \frac{c^4}{c^3 + a^3 + ca(c + a)} \ge \frac{a + b + c}{4}.$$
2. Cho $a, b, c > 0$. Chứng minh rằng:
$$\frac{a^8}{(a^4 + b^4)(a^2 + b^2)(a + b)} + \frac{b^8}{(b^4 + c^4)(b^2 + c^2)(b + c)} + \frac{c^8}{(c^4 + a^4)(c^2 + a^2)(c + a)} \ge \frac{1}{8}(a + b + c).$$
3. Cho $a, b, c > 0$. Chứng minh rằng:
$$\frac{a^3}{a^2 + ab + b^2} + \frac{b^3}{b^2 + bc + c^2} + \frac{c^3}{c^2 + ca + a^2} \ge \frac{a + b + c}{3}.$$
4. Cho $a, b, c > 0$. Chứng minh rằng:
$$\frac{(a + b)(a^2 + b^2)a^3}{a^2 + ab + b^2} + \frac{(b + c)(b^2 + c^2)b^3}{b^2 + bc + c^2} + \frac{(c + a)(c^2 + a^2)c^3}{c^2 + ca + a^2} \ge \frac{4(a + b + c)^4}{81}.$$
