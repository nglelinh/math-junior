---
layout: thtt_article
title: "Chứng minh bất đẳng thức bằng phương pháp đánh giá đại diện"
slug: "05-chung-minh-bat-dang-thuc-bang-phuong-phap-danh-gia-dai-dien"
section: "Phương pháp giải toán"
author: "Nguyễn Việt Hùng – Đào Thị An (Yên Việt, Đông Cứu, Gia Bình, Bắc Ninh)"
issue: 446
month: "08"
year: 2014
magazine_pages: "10–14"
pages: "10–14"
lang: vi
permalink: /thtt/446/05-chung-minh-bat-dang-thuc-bang-phuong-phap-danh-gia-dai-dien/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/446/photos/header-ppgt.webp' | relative_url }}" alt="Phương pháp giải toán">
</figure>

## I. Kiến thức cơ sở

Số $\alpha$ gọi là nghiệm bội $k$ ($k \ge 2, k \in \mathbb{N}$) của đa thức $f(x)$ nếu $f(x)$ chia hết cho $(x - \alpha)^k$ và không chia hết cho $(x - \alpha)^{k+1}$, tức $f(x) = (x - \alpha)^k g(x)$ với $g(\alpha) \ne 0$. Khi $k = 2$, ta nói $f(x)$ có nghiệm kép $x = \alpha$.

**Định lí.** *Điều kiện cần và đủ để số $\alpha$ là nghiệm bội $k$ ($k \ge 2$) của đa thức $f(x)$ là $f^{(i)}(\alpha) = 0$ với mọi $i = \overline{0, k-1}$ và $f^{(k)}(\alpha) \ne 0$ (quy ước $f^{(0)}(x) = f(x)$).*

## II. Các thí dụ minh họa

**Thí dụ 1.** *Chứng minh rằng với mọi $a, b, c > 0$:*

$$\frac{a^3}{a^2 + ab + 2b^2} + \frac{b^3}{b^2 + bc + 2c^2} + \frac{c^3}{c^2 + ca + 2a^2} \ge \frac{a + b + c}{4}.$$

*Phân tích.* Tìm đánh giá đại diện $\dfrac{a^3}{a^2 + ab + 2b^2} \ge ma + nb \Leftrightarrow f(a) = (1 - m)a^3 - (m + n)a^2 b - (2m + n)ab^2 - 2nb^3 \ge 0$. Chọn $m, n$ để $a = b$ là nghiệm kép ($f(b) = f'(b) = 0$), được $\begin{cases} 4m + 4n = 1 \\ 7m + 3n = 3 \end{cases} \Leftrightarrow m = \dfrac{9}{16}, n = -\dfrac{5}{16}$.

*Lời giải.* Ta có $\dfrac{a^3}{a^2 + ab + 2b^2} - \dfrac{9a - 5b}{16} = \dfrac{(a - b)^2(7a + 10b)}{16(a^2 + ab + 2b^2)} \ge 0$. Cộng ba bất đẳng thức hoán vị suy ra đpcm. $\square$

---

**Thí dụ 2.** *Chứng minh rằng với mọi $a, b, c > 0$:*

$$\frac{5a^3 - ab^2}{a + b} + \frac{5b^3 - bc^2}{b + c} + \frac{5c^3 - ca^2}{c + a} \ge 2(a^2 + b^2 + c^2).$$

*Phân tích.* Tìm đánh giá $\dfrac{5a^3 - ab^2}{a + b} \ge ma^2 + nb^2$. Xét $f(a) = (5 - m)a^3 - ma^2 b - (1 + n)ab^2 - nb^3$; điều kiện $f(b) = f'(b) = 0$ cho $m = 3, n = -1$.

*Lời giải.* $\dfrac{5a^3 - ab^2}{a + b} - (3a^2 - b^2) = \dfrac{(a - b)^2(2a + b)}{a + b} \ge 0$. Cộng ba bất đẳng thức tương tự suy ra đpcm. $\square$

---

**Thí dụ 3.** *Cho $a, b, c > 0$ có tổng bằng $9$. Chứng minh:*

$$\frac{a^3 + b^3}{ab + 9} + \frac{b^3 + c^3}{bc + 9} + \frac{c^3 + a^3}{ca + 9} \ge 9.$$

*Phân tích.* Tìm $\dfrac{a^3 + b^3}{ab + 9} \ge m(a + b) + n$ với dấu bằng tại $a = b = 3$. Điều kiện $f(b) = f'(b) = 0$ tại $b = 3$ cho $m = 1, n = -3$.

*Lời giải.* Ta có $\dfrac{a^3 + b^3}{ab + 9} \ge \dfrac{4(a^3 + b^3)}{(a + b)^2 + 36} \ge \dfrac{(a + b)^3}{(a + b)^2 + 36} \ge a + b - 3$ vì $(a + b)^3 - (a + b - 3)((a + b)^2 + 36) = (a + b - 6)^2 \cdot 3 \ge 0$ (tức $(a + b - 6)^2 \ge 0$). Cộng ba đánh giá tương tự suy ra đpcm. $\square$

---

**Thí dụ 4 (Moldova 2005).** *Cho $a, b, c > 0$ thỏa mãn $a^4 + b^4 + c^4 = 3$. Chứng minh:*

$$\frac{1}{4 - ab} + \frac{1}{4 - bc} + \frac{1}{4 - ca} \le 1.$$

*Phân tích.* Tìm $\dfrac{1}{4 - ab} \le m(ab)^2 + n$. Đặt $t = ab$, xét $f(t) = mt^3 - 4mt^2 + nt - 4n + 1$; điều kiện $f(1) = f'(1) = 0$ cho $m = \dfrac{1}{18}, n = \dfrac{5}{18}$.

*Lời giải.* Ta chứng minh $\dfrac{1}{4 - ab} \le \dfrac{(ab)^2 + 5}{18} \Leftrightarrow (ab - 1)^2(ab - 2) \le 0$. Đúng vì $3 = a^4 + b^4 + c^4 > a^4 + b^4 \ge 2(ab)^2 \implies ab < \sqrt{\dfrac{3}{2}} < 2$. Cộng ba đánh giá tương tự ta có đpcm. $\square$

---

**Thí dụ 5.** *Cho $a, b, c > 0$ thỏa mãn $ab^2 + bc^2 + ca^2 = 3$. Chứng minh:*

$$\frac{2a^5 + 3b^5}{ab} + \frac{2b^5 + 3c^5}{bc} + \frac{2c^5 + 3a^5}{ca} \ge 15(a^3 + b^3 + c^3 - 2).$$

*Phân tích.* Tìm $\dfrac{2a^5 + 3b^5}{ab} \ge ma^3 + nab^2 + pb^3$ sao cho $f(a) = 2a^5 + 3b^5 - ab(ma^3 + nab^2 + pb^3)$ có $a = b$ là nghiệm bội 4 ($f(b) = f'(b) = f''(b) = f'''(b) = 0$). Giải hệ thu được $m = 5, n = -10, p = 10$.

*Lời giải.* Ta có $\dfrac{2a^5 + 3b^5}{ab} \ge 5a^3 - 10ab^2 + 10b^3 \Leftrightarrow (a - b)^4(2a + 3b) \ge 0$ (đúng). Cộng ba bất đẳng thức hoán vị suy ra đpcm. $\square$

---

**Thí dụ 6.** *Chứng minh với mọi $a, b, c > 0$:*

$$\frac{4a^3 + 5b^3 - 3a^2 b + 10ab^2}{3a + b} + \frac{4b^3 + 5c^3 - 3b^2 c + 10bc^2}{3b + c} + \frac{4c^3 + 5a^3 - 3c^2 a + 10ca^2}{3c + a} \ge 5(a^2 + b^2 + c^2) - (ab + bc + ca).$$

*Phân tích.* Tìm $\dfrac{4a^3 + 5b^3 - 3a^2 b + 10ab^2}{3a + b} \ge ma^2 + nb^2 - ab$ với nghiệm kép $a = b$, cho $m = 1, n = 4$.

*Lời giải.* $\dfrac{4a^3 + 5b^3 - 3a^2 b + 10ab^2}{3a + b} \ge a^2 + 4b^2 - ab \Leftrightarrow (a - b)^2(a + b) \ge 0$. Cộng ba đánh giá hoán vị suy ra đpcm. $\square$

---

**Thí dụ 7.** *Cho $a, b, c > 0$ thỏa mãn $a^2 + b^2 + c^2 = 1$. Tìm giá trị nhỏ nhất của $E = \dfrac{a}{b^2 + c^2} + \dfrac{b}{c^2 + a^2} + \dfrac{c}{a^2 + b^2}$.*

*Phân tích.* Dự đoán đạt GTNN tại $a = b = c = \dfrac{\sqrt{3}}{3}$. Tìm $\dfrac{a}{1 - a^2} \ge ma^2 + n$ với nghiệm kép $a = \dfrac{\sqrt{3}}{3}$ cho $m = \dfrac{3\sqrt{3}}{2}, n = 0$.

*Lời giải.* Ta có $\dfrac{a}{1 - a^2} \ge \dfrac{3\sqrt{3}}{2}a^2 \Leftrightarrow (\sqrt{3}a - 1)^2(\sqrt{3}a + 2) \ge 0$ (luôn đúng). Cộng ba đánh giá suy ra $E \ge \dfrac{3\sqrt{3}}{2}(a^2 + b^2 + c^2) = \dfrac{3\sqrt{3}}{2}$. Vậy $\min E = \dfrac{3\sqrt{3}}{2}$ khi $a = b = c = \dfrac{\sqrt{3}}{3}$. $\square$

---

**Thí dụ 8 (Crux).** *Cho $a, b, c > 0$ thỏa mãn $\dfrac{1}{a + 1} + \dfrac{1}{b + 1} + \dfrac{1}{c + 1} = 2$. Chứng minh $\dfrac{1}{4a + 1} + \dfrac{1}{4b + 1} + \dfrac{1}{4c + 1} \ge 1$.*

*Phân tích.* Tìm $\dfrac{1}{4a + 1} \ge \dfrac{m}{a + 1} + n$ với nghiệm kép $a = \dfrac{1}{2}$ cho $m = 1, n = -\dfrac{1}{3}$.

*Lời giải.* $\dfrac{1}{4a + 1} \ge \dfrac{1}{a + 1} - \dfrac{1}{3} \Leftrightarrow (2a - 1)^2 \ge 0$. Cộng ba bất đẳng thức suy ra đpcm. $\square$

*Nhận xét (Tổng quát):* Nếu $a_i > 0$ ($i = \overline{1, n}$) thỏa mãn $\sum\limits_{i=1}^n \dfrac{1}{a_i + 1} = n - 1$ thì $\sum\limits_{i=1}^n \dfrac{1}{4a_i + 1} \ge \dfrac{2n - 3}{3}$.

---

**Thí dụ 9 (Japan 1997).** *Chứng minh với mọi $a, b, c > 0$:*

$$\frac{(b + c - a)^2}{(b + c)^2 + a^2} + \frac{(c + a - b)^2}{(c + a)^2 + b^2} + \frac{(a + b - c)^2}{(a + b)^2 + c^2} \ge \frac{3}{5}.$$

*Lời giải.* Chuẩn hóa $a + b + c = 3$, cần chứng minh $\sum\dfrac{(3 - 2a)^2}{2a^2 - 6a + 9} \ge \dfrac{3}{5}$. Tìm đánh giá $\dfrac{(3 - 2a)^2}{2a^2 - 6a + 9} \ge ma + n$ với nghiệm kép $a = 1$ thu được $m = -\dfrac{18}{25}, n = \dfrac{23}{25}$. Thật vậy, $\dfrac{(3 - 2a)^2}{2a^2 - 6a + 9} \ge \dfrac{-18a + 23}{25} \Leftrightarrow (a - 1)^2(2a + 1) \ge 0$. Cộng ba đánh giá suy ra $\text{VT} \ge \dfrac{-18(a + b + c) + 69}{25} = \dfrac{3}{5}$. $\square$

---

**Thí dụ 10.** *Cho $a, b, c > 0$ thỏa mãn $a^2 + b^2 + c^2 = 3$. Chứng minh $\dfrac{1}{2 - a} + \dfrac{1}{2 - b} + \dfrac{1}{2 - c} \ge 3$.*

*Lời giải.* Ta chứng minh $\dfrac{1}{2 - a} \ge \dfrac{a^2 + 1}{2} \Leftrightarrow a(a - 1)^2 \ge 0$ (đúng với $a > 0$). Cộng ba bất đẳng thức suy ra $\text{VT} \ge \dfrac{a^2 + b^2 + c^2 + 3}{2} = 3$. $\square$

## III. Bài tập đề nghị

1. Cho $x, y, z \le 1$ và $x + y + z = 1$. Chứng minh $\dfrac{1}{1 + x^2} + \dfrac{1}{1 + y^2} + \dfrac{1}{1 + z^2} \le \dfrac{27}{10}$.
2. *(Poland 1996)* Cho $a, b, c \ge -\dfrac{3}{4}$ và $a + b + c = 1$. Chứng minh $\dfrac{a}{a^2 + 1} + \dfrac{b}{b^2 + 1} + \dfrac{c}{c^2 + 1} \le \dfrac{9}{10}$.
3. *(USA 2003)* Chứng minh với mọi $a, b, c > 0$: $\dfrac{(2a + b + c)^2}{2a^2 + (b + c)^2} + \dfrac{(2b + c + a)^2}{2b^2 + (c + a)^2} + \dfrac{(2c + a + b)^2}{2c^2 + (a + b)^2} \le 8$.
4. *(China 2006)* Cho $a, b, c > 0$ có tổng bằng $3$. Chứng minh $\dfrac{a^2 + 9}{2a^2 + (b + c)^2} + \dfrac{b^2 + 9}{2b^2 + (c + a)^2} + \dfrac{c^2 + 9}{2c^2 + (a + b)^2} \le 5$.
5. *(France 2007)* Cho $a, b, c, d > 0$ có tổng bằng $1$. Chứng minh $6(a^3 + b^3 + c^3 + d^3) \ge a^2 + b^2 + c^2 + d^2 + \dfrac{1}{8}$.
6. Cho $a, b, c > 0$ có tổng bằng $3$. Chứng minh $\dfrac{1}{a^2 + b + c} + \dfrac{1}{b^2 + c + a} + \dfrac{1}{c^2 + a + b} \le 1$.
7. Cho $a, b, c > 0$ thỏa mãn $a^2 + b^2 + c^2 = 3$. Tìm GTNN của $E = 3(a + b + c) + 2\left(\dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c}\right)$.
8. Chứng minh với mọi $a, b, c > 0$: $\dfrac{3a^3 + 7b^3}{2a + 3b} + \dfrac{3b^3 + 7c^3}{2b + 3c} + \dfrac{3c^3 + 7a^3}{2c + 3a} \ge 3(a^2 + b^2 + c^2) - (ab + bc + ca)$.
9. *(Crux)* Cho $a, b, c > 0$ thỏa mãn $a^2 + b^2 + c^2 = 1$. Chứng minh $a + b + c + \dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c} \ge 4\sqrt{3}$.
10. *(Toán học và Tuổi trẻ)* Cho $x, y, z > 0$ thỏa mãn $x + 2y + 3z = \dfrac{1}{4}$. Tìm GTLN của $F = \dfrac{232y^3 - x^3}{2xy + 24y^2} + \dfrac{783z^3 - 8y^3}{6yz + 54z^2} + \dfrac{29x^3 - 27z^3}{3zx + 6x^2}$.
