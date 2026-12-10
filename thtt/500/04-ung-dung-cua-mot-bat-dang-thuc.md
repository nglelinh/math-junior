---
layout: thtt_article
title: "Ứng dụng của một bất đẳng thức"
slug: "04-ung-dung-cua-mot-bat-dang-thuc"
section: "Phương pháp giải toán"
author: "Trần Xuân Đáng (5/7/136 Phan Đình Phùng, TP. Nam Định)"
issue: 500
month: 2
year: 2019
magazine_pages: "7–11"
lang: vi
permalink: /thtt/500/04-ung-dung-cua-mot-bat-dang-thuc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/500/photos/sec-phuong-phap-giai-toan.webp' | relative_url }}" alt="Chuyên mục Phương pháp giải toán">
</figure>

Chúng ta hãy bắt đầu bằng việc chứng minh bất đẳng thức:
$$\frac{1}{(1 + x)^2} + \frac{1}{(1 + y)^2} \ge \frac{1}{1 + xy} \quad (1)$$
*trong đó $x, y$ là các số thực dương.*

Dấu "$=$" xảy ra khi và chỉ khi $x = y = 1$.

Thật vậy:
$$\begin{aligned}
(1) &\iff \frac{(x + 1)^2 + (y + 1)^2}{(xy + x + y + 1)^2} \ge \frac{1}{1 + xy} \\
&\iff \bigl[(x + 1)^2 + (y + 1)^2\bigr](1 + xy) \ge (xy + x + y + 1)^2 \\
&\iff (x^2 + y^2 + 2x + 2y + 2)(1 + xy) \ge (xy + x + y)^2 + 2(xy + x + y) + 1 \\
&\iff (x^2 + y^2 + 2x + 2y + 2) + (x^3 y + xy^3 + 2x^2 y + 2xy^2 + 2xy) \\
&\qquad \ge x^2 y^2 + x^2 + y^2 + 2x^2 y + 2xy^2 + 2xy + (2xy + 2x + 2y) + 1 \\
&\iff 1 + xy(x^2 + y^2) \ge 2xy + x^2 y^2 \\
&\iff xy(x - y)^2 + (1 - xy)^2 \ge 0. \quad (2)
\end{aligned}$$

Bất đẳng thức $(2)$ đúng, vậy bất đẳng thức $(1)$ đúng. Dấu "$=$" ở $(1)$ xảy ra khi và chỉ khi $x = y = 1$.

Sử dụng bất đẳng thức $(1)$ chúng ta có thể giải được các bài toán sau:

---

### Bài toán 1
*Cho các số thực dương $a, b, c, d$ thỏa mãn $abcd = 1$. Chứng minh rằng:*
$$\frac{1}{(1 + a)^2} + \frac{1}{(1 + b)^2} + \frac{1}{(1 + c)^2} + \frac{1}{(1 + d)^2} \ge 1.$$

**Lời giải.** Áp dụng bất đẳng thức $(1)$ ta có:
$$\frac{1}{(1 + a)^2} + \frac{1}{(1 + b)^2} \ge \frac{1}{1 + ab}, \qquad \frac{1}{(1 + c)^2} + \frac{1}{(1 + d)^2} \ge \frac{1}{1 + cd}.$$
Suy ra:
$$\frac{1}{(1 + a)^2} + \frac{1}{(1 + b)^2} + \frac{1}{(1 + c)^2} + \frac{1}{(1 + d)^2} \ge \frac{1}{1 + ab} + \frac{1}{1 + cd}.$$
Mặt khác:
$$\frac{1}{1 + ab} + \frac{1}{1 + cd} = \frac{1}{1 + ab} + \frac{ab}{ab + 1} = 1.$$
Suy ra:
$$\frac{1}{(1 + a)^2} + \frac{1}{(1 + b)^2} + \frac{1}{(1 + c)^2} + \frac{1}{(1 + d)^2} \ge 1.$$
Dấu "$=$" xảy ra khi và chỉ khi $a = b = c = d = 1$.

---

### Bài toán 2
*(Đề thi vào lớp 10 chuyên toán, THPT chuyên Phan Bội Châu, Nghệ An năm học 2016–2017).*
*Tìm giá trị nhỏ nhất của biểu thức*
$$P = \frac{a^2}{(a + b)^2} + \frac{b^2}{(b + c)^2} + \frac{c}{4a}$$
*trong đó $a, b, c$ là các số thực dương.*

**Lời giải.** Ta có:
$$P = \frac{1}{\left(1 + \dfrac{b}{a}\right)^2} + \frac{1}{\left(1 + \dfrac{c}{b}\right)^2} + \frac{c}{4a}.$$
Áp dụng bất đẳng thức $(1)$ ta có:
$$\frac{1}{\left(1 + \dfrac{b}{a}\right)^2} + \frac{1}{\left(1 + \dfrac{c}{b}\right)^2} \ge \frac{1}{1 + \dfrac{c}{a}}.$$
Suy ra $P \ge \dfrac{1}{1 + \dfrac{c}{a}} + \dfrac{c}{4a}$. Mặt khác theo bất đẳng thức Cauchy ta có:
$$\frac{1}{1 + \dfrac{c}{a}} + \frac{c}{4a} = \frac{1}{1 + \dfrac{c}{a}} + \frac{1}{4}\left(1 + \frac{c}{a}\right) - \frac{1}{4} \ge \frac{3}{4}.$$
Suy ra $P \ge \dfrac{3}{4}$. Dấu "$=$" xảy ra khi và chỉ khi $a = b = c$. Vậy giá trị nhỏ nhất của $P$ là $\dfrac{3}{4}$.

---

Trong Tạp chí *Mathematical Reflections* số 6 năm 2017 có bài toán sau:

### Bài toán 3
*Cho các số thực dương $a, b, c$ thỏa mãn $ab + bc + ca = 3$. Chứng minh rằng:*
$$\frac{1}{(1 + a)^2} + \frac{1}{(1 + b)^2} + \frac{1}{(1 + c)^2} \ge \frac{3}{4}.$$

Sau đây là lời giải bài toán 3 của tác giả bài viết này.

**Lời giải.** Áp dụng bất đẳng thức $(1)$ ta có:
$$\frac{1}{(1 + a)^2} + \frac{1}{(1 + b)^2} \ge \frac{1}{1 + ab}, \quad \frac{1}{(1 + b)^2} + \frac{1}{(1 + c)^2} \ge \frac{1}{1 + bc} \quad \text{và} \quad \frac{1}{(1 + c)^2} + \frac{1}{(1 + a)^2} \ge \frac{1}{1 + ca}.$$
Suy ra:
$$\frac{1}{(1 + a)^2} + \frac{1}{(1 + b)^2} + \frac{1}{(1 + c)^2} \ge \frac{1}{2}\left(\frac{1}{1 + ab} + \frac{1}{1 + bc} + \frac{1}{1 + ca}\right).$$
Áp dụng bất đẳng thức Bunyakovsky ta có:
$$\left(\frac{1}{1 + ab} + \frac{1}{1 + bc} + \frac{1}{1 + ca}\right)(1 + ab + 1 + bc + 1 + ca) \ge 9.$$
Suy ra $\dfrac{1}{1 + ab} + \dfrac{1}{1 + bc} + \dfrac{1}{1 + ca} \ge \dfrac{3}{2}$.
Do đó $\dfrac{1}{(1 + a)^2} + \dfrac{1}{(1 + b)^2} + \dfrac{1}{(1 + c)^2} \ge \dfrac{3}{4}$.
Dấu "$=$" xảy ra khi và chỉ khi $a = b = c = 1$.

---

### Bài toán 4 *(Vietnam TST 2005)*
*Cho các số thực dương $a, b, c$. Chứng minh rằng:*
$$\frac{a^3}{(a + b)^3} + \frac{b^3}{(b + c)^3} + \frac{c^3}{(c + a)^3} \ge \frac{3}{8}.$$

**Lời giải.** Trước khi giải bài toán này ta có bổ đề sau:

**Bổ đề.** *Cho các số thực dương $a, b, c$ thỏa mãn $abc = 1$. Khi đó ta có:*
$$\frac{1}{(1 + a)^2} + \frac{1}{(1 + b)^2} + \frac{1}{(1 + c)^2} \ge \frac{3}{4}.$$

*Chứng minh.* Áp dụng bất đẳng thức $(1)$ ta có:
$$\frac{1}{(1 + a)^2} + \frac{1}{(1 + b)^2} \ge \frac{1}{1 + ab} \quad \text{và} \quad \frac{1}{(1 + c)^2} + \frac{1}{4} \ge \frac{1}{1 + c}.$$
Suy ra:
$$\frac{1}{(1 + a)^2} + \frac{1}{(1 + b)^2} + \frac{1}{(1 + c)^2} + \frac{1}{4} \ge \frac{1}{1 + ab} + \frac{1}{1 + c}.$$
Mặt khác $\dfrac{1}{1 + ab} + \dfrac{1}{1 + c} = \dfrac{1}{1 + ab} + \dfrac{ab}{ab + 1} = 1$.
Suy ra $\dfrac{1}{(1 + a)^2} + \dfrac{1}{(1 + b)^2} + \dfrac{1}{(1 + c)^2} + \dfrac{1}{4} \ge 1 \Rightarrow \dfrac{1}{(1 + a)^2} + \dfrac{1}{(1 + b)^2} + \dfrac{1}{(1 + c)^2} \ge \dfrac{3}{4}$.
Dấu "$=$" xảy ra khi và chỉ khi $a = b = c = 1$.

Chúng ta trở lại Bài toán 4. Đặt $P = \dfrac{a^3}{(a + b)^3} + \dfrac{b^3}{(b + c)^3} + \dfrac{c^3}{(c + a)^3}$.
Ta có:
$$P = \frac{1}{\left(1 + \dfrac{b}{a}\right)^3} + \frac{1}{\left(1 + \dfrac{c}{b}\right)^3} + \frac{1}{\left(1 + \dfrac{a}{c}\right)^3}.$$
Đặt $x = \dfrac{b}{a}, y = \dfrac{c}{b}, z = \dfrac{a}{c}$ thì $x > 0, y > 0, z > 0, xyz = 1$ và $P = \dfrac{1}{(1 + x)^3} + \dfrac{1}{(1 + y)^3} + \dfrac{1}{(1 + z)^3}$.

Áp dụng bất đẳng thức Cauchy ta có:
$$\frac{1}{(1 + x)^3} + \frac{1}{(1 + x)^3} + \frac{1}{8} \ge \frac{3}{2}\cdot\frac{1}{(1 + x)^2} \Rightarrow \frac{2}{(1 + x)^3} + \frac{1}{8} \ge \frac{3}{2}\cdot\frac{1}{(1 + x)^2}.$$
Tương tự:
$$\frac{2}{(1 + y)^3} + \frac{1}{8} \ge \frac{3}{2}\cdot\frac{1}{(1 + y)^2}, \qquad \frac{2}{(1 + z)^3} + \frac{1}{8} \ge \frac{3}{2}\cdot\frac{1}{(1 + z)^2}.$$
Suy ra:
$$2P + \frac{3}{8} \ge \frac{3}{2}\left[\frac{1}{(1 + x)^2} + \frac{1}{(1 + y)^2} + \frac{1}{(1 + z)^2}\right].$$
Mặt khác theo bổ đề trên ta có $\dfrac{1}{(1 + x)^2} + \dfrac{1}{(1 + y)^2} + \dfrac{1}{(1 + z)^2} \ge \dfrac{3}{4}$.
Suy ra $P \ge \dfrac{3}{8}$. Dấu "$=$" xảy ra khi và chỉ khi $a = b = c$.

---

Bài toán sau là một bài toán tổng quát của Bài toán 4.

### Bài toán 5
*Cho số nguyên $n \ge 2$. Tìm giá trị nhỏ nhất của biểu thức*
$$E = \frac{a^n}{(a + b)^n} + \frac{b^n}{(b + c)^n} + \frac{c^n}{(c + a)^n}$$
*trong đó $a, b, c$ là các số thực dương.*

**Lời giải.**
- Với $n = 2$ thì:
$$E = \frac{a^2}{(a + b)^2} + \frac{b^2}{(b + c)^2} + \frac{c^2}{(c + a)^2} = \frac{1}{\left(1 + \dfrac{b}{a}\right)^2} + \frac{1}{\left(1 + \dfrac{c}{b}\right)^2} + \frac{1}{\left(1 + \dfrac{a}{c}\right)^2}.$$
Đặt $x = \dfrac{b}{a}, y = \dfrac{c}{b}, z = \dfrac{a}{c}$ thì $x > 0, y > 0, z > 0, xyz = 1$ và $E = \dfrac{1}{(1 + x)^2} + \dfrac{1}{(1 + y)^2} + \dfrac{1}{(1 + z)^2}$.
Mặt khác theo bổ đề trên thì $E \ge \dfrac{3}{4}$. Dấu "$=$" xảy ra khi và chỉ khi $a = b = c$. Vậy giá trị nhỏ nhất của $E$ là $\dfrac{3}{4}$.

- Xét trường hợp $n > 2$. Đặt $x = \dfrac{b}{a}, y = \dfrac{c}{b}, z = \dfrac{a}{c}$ thì $x, y, z > 0, xyz = 1$ và $E = \dfrac{1}{(1 + x)^n} + \dfrac{1}{(1 + y)^n} + \dfrac{1}{(1 + z)^n}$.
Áp dụng bất đẳng thức Cauchy cho $n$ số thực dương trong đó có hai số bằng $\dfrac{1}{(1 + x)^n}$ và $n - 2$ số bằng $\dfrac{1}{2^n}$ ta có:
$$\frac{2}{(1 + x)^n} + \frac{n - 2}{2^n} \ge \frac{n}{2^{n - 2}}\cdot\frac{1}{(1 + x)^2}.$$
Tương tự cho $y$ và $z$, suy ra:
$$2E + \frac{3(n - 2)}{2^n} \ge \frac{n}{2^{n - 2}}\left[\frac{1}{(1 + x)^2} + \frac{1}{(1 + y)^2} + \frac{1}{(1 + z)^2}\right] \ge \frac{n}{2^{n - 2}}\cdot\frac{3}{4}.$$
Suy ra $E \ge \dfrac{3}{2^n}$. Dấu "$=$" xảy ra khi và chỉ khi $a = b = c$. Vậy giá trị nhỏ nhất của $E$ là $\dfrac{3}{2^n}$.

---

Bài toán sau là một bài toán tổng quát của Bài toán 5.

### Bài toán 6
*Cho số thực $\alpha \ge 2$. Tìm giá trị nhỏ nhất của biểu thức*
$$F = \frac{a^\alpha}{(a + b)^\alpha} + \frac{b^\alpha}{(b + c)^\alpha} + \frac{c^\alpha}{(c + a)^\alpha}$$
*trong đó $a, b, c$ là các số thực dương.*

**Lời giải.**
- Nếu $\alpha = 2$ thì giá trị nhỏ nhất của $F$ là $\dfrac{3}{4}$.
- Xét trường hợp $\alpha > 2$. Đặt $x = \dfrac{b}{a}, y = \dfrac{c}{b}, z = \dfrac{a}{c}$ thì $x > 0, y > 0, z > 0, xyz = 1$ và:
$$F = \frac{1}{(1 + x)^\alpha} + \frac{1}{(1 + y)^\alpha} + \frac{1}{(1 + z)^\alpha}.$$
Xét hàm số $f(t) = t^{\frac{\alpha}{2}} - \dfrac{\alpha}{2}\left(\dfrac{1}{4}\right)^{\frac{\alpha}{2} - 1} t \;\;(0 < t < 1)$. Ta có:
$$f'(t) = \frac{\alpha}{2} t^{\frac{\alpha}{2} - 1} - \frac{\alpha}{2}\left(\frac{1}{4}\right)^{\frac{\alpha}{2} - 1} = \frac{\alpha}{2}\left[t^{\frac{\alpha}{2} - 1} - \left(\frac{1}{4}\right)^{\frac{\alpha}{2} - 1}\right].$$
$$f'(t) = 0 \iff t = \frac{1}{4}.$$

Bảng biến thiên của hàm số $f(t)$ như sau:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/500/figures/fig-04-bbt.svg' | relative_url }}" alt="Bảng biến thiên hàm số f(t)">
</figure>

Từ bảng biến thiên của hàm số $f(t)$ ta thấy:
$$f(t) \ge f\left(\frac{1}{4}\right), \;\forall t \in (0; 1) \implies f(t) \ge \frac{2 - \alpha}{2}\left(\frac{1}{4}\right)^{\frac{\alpha}{2}}, \;\forall t \in (0; 1).$$
Vì $0 < \dfrac{1}{(1 + x)^2} < 1$ nên:
$$\frac{1}{(1 + x)^\alpha} \ge \frac{\alpha}{2}\left(\frac{1}{4}\right)^{\frac{\alpha}{2} - 1}\cdot\frac{1}{(1 + x)^2} + \frac{2 - \alpha}{2}\left(\frac{1}{4}\right)^{\frac{\alpha}{2}}.$$
Tương tự cho $y$ và $z$, cộng lại suy ra:
$$F \ge \frac{\alpha}{2}\left(\frac{1}{4}\right)^{\frac{\alpha}{2} - 1}\left[\frac{1}{(1 + x)^2} + \frac{1}{(1 + y)^2} + \frac{1}{(1 + z)^2}\right] + \frac{3(2 - \alpha)}{2}\left(\frac{1}{4}\right)^{\frac{\alpha}{2}}.$$
Theo bổ đề trên ta có $\dfrac{1}{(1 + x)^2} + \dfrac{1}{(1 + y)^2} + \dfrac{1}{(1 + z)^2} \ge \dfrac{3}{4}$.
Suy ra $F \ge \dfrac{3}{2^\alpha}$. Dấu "$=$" xảy ra khi và chỉ khi $a = b = c$. Vậy giá trị nhỏ nhất của $F$ là $\dfrac{3}{2^\alpha}$.

---

Bài toán sau được sáng tác bởi tác giả bài viết này.

### Bài toán 7
*Tìm tất cả các số thực $k$ sao cho bất đẳng thức*
$$\frac{x^k}{(1 + x)^2} + \frac{y^k}{(1 + y)^2} + \frac{z^k}{(1 + z)^2} \ge \frac{3}{4}$$
*đúng với mọi bộ ba số thực dương $(x, y, z)$ thỏa mãn $xyz = 1$.*

**Lời giải.** Với số thực $k$ và các số thực dương $x, y, z$ thỏa mãn $xyz = 1$, đặt:
$$P = \frac{x^k}{(1 + x)^2} + \frac{y^k}{(1 + y)^2} + \frac{z^k}{(1 + z)^2}.$$
Giả sử $k$ là số thực sao cho $P \ge \dfrac{3}{4}$ đúng với mọi bộ ba số thực dương $(x, y, z)$ thỏa mãn $xyz = 1$.

Chọn $x = \dfrac{1}{n}, y = \dfrac{1}{n}, z = n^2$ ($n \in \mathbb{N}^*$). Khi đó $x, y, z$ là các số thực dương thỏa mãn $xyz = 1$ và:
$$P = \frac{2n^{2 - k}}{(n + 1)^2} + \frac{n^{2k}}{(n^2 + 1)^2} \ge \frac{3}{4}.$$
- Nếu $0 < k < 2$ thì $2 - k < 2$ và $2k < 4$. Suy ra $\lim\limits_{n \to +\infty} P = 0$. Đó là điều vô lí. Vậy $k \le 0$ hoặc $k \ge 2$.
- Giả sử $k = 0$: theo bổ đề thì $P = \dfrac{1}{(1 + x)^2} + \dfrac{1}{(1 + y)^2} + \dfrac{1}{(1 + z)^2} \ge \dfrac{3}{4}$.
- Giả sử $k < 0$: không mất tính tổng quát, giả sử $x \ge y \ge z$. Khi đó $x^k \le y^k \le z^k$ và $\dfrac{1}{(1 + x)^2} \le \dfrac{1}{(1 + y)^2} \le \dfrac{1}{(1 + z)^2}$. Áp dụng bất đẳng thức Chebyshev và bất đẳng thức Cauchy:
$$P \ge \frac{1}{3}(x^k + y^k + z^k)\left[\frac{1}{(1 + x)^2} + \frac{1}{(1 + y)^2} + \frac{1}{(1 + z)^2}\right] \ge \frac{1}{3}\cdot 3\sqrt[3]{(xyz)^k}\cdot\frac{3}{4} = \frac{3}{4}.$$
Dấu "$=$" xảy ra khi và chỉ khi $x = y = z = 1$.
- Giả sử $k = 2$: đặt $a = \dfrac{1}{x}, b = \dfrac{1}{y}, c = \dfrac{1}{z}$ ($abc = 1$), ta có $P = \dfrac{1}{(1 + a)^2} + \dfrac{1}{(1 + b)^2} + \dfrac{1}{(1 + c)^2} \ge \dfrac{3}{4}$.
- Giả sử $k > 2$: không mất tính tổng quát, giả sử $x \ge y \ge z$. Đặt $a = \dfrac{1}{x}, b = \dfrac{1}{y}, c = \dfrac{1}{z}$, ta có $abc = 1$, $a \le b \le c$ và:
$$P = \frac{1}{a^{k - 2}(1 + a)^2} + \frac{1}{b^{k - 2}(1 + b)^2} + \frac{1}{c^{k - 2}(1 + c)^2}.$$
Ta có $\dfrac{1}{a^{k - 2}} \ge \dfrac{1}{b^{k - 2}} \ge \dfrac{1}{c^{k - 2}}$ và $\dfrac{1}{(1 + a)^2} \ge \dfrac{1}{(1 + b)^2} \ge \dfrac{1}{(1 + c)^2}$. Áp dụng bất đẳng thức Chebyshev và Cauchy:
$$P \ge \frac{1}{3}\left(\frac{1}{a^{k - 2}} + \frac{1}{b^{k - 2}} + \frac{1}{c^{k - 2}}\right)\left[\frac{1}{(1 + a)^2} + \frac{1}{(1 + b)^2} + \frac{1}{(1 + c)^2}\right] \ge \frac{1}{3}\cdot 3\sqrt[3]{\frac{1}{(abc)^{k - 2}}}\cdot\frac{3}{4} = \frac{3}{4}.$$
Dấu "$=$" xảy ra khi và chỉ khi $x = y = z = 1$.

Vậy tập hợp các số thực $k$ thỏa mãn đề bài là $(-\infty; 0] \cup [2; +\infty)$.

---

### Bài tập

1. Cho các số thực dương $a, b, c, d$ thỏa mãn $\dfrac{1}{(1 + a)^2} + \dfrac{1}{(1 + b)^2} + \dfrac{1}{(1 + c)^2} + \dfrac{1}{(1 + d)^2} \le 1$. Chứng minh rằng $abcd \ge 1$.
2. Cho các số thực dương $a, b, c, d$. Chứng minh rằng $\dfrac{a^3}{(a + b)^3} + \dfrac{b^3}{(b + c)^3} + \dfrac{c^3}{(c + d)^3} + \dfrac{d^3}{(d + a)^3} \ge \dfrac{1}{2}$.
3. Tìm giá trị nhỏ nhất của biểu thức $E = \dfrac{a^2}{(1 + a)^2} + \dfrac{4b^2}{(1 + 2b)^2} + \dfrac{36c^3}{(1 + 3c)^3}$ trong đó $a, b, c$ là các số thực dương thỏa mãn $abc = \dfrac{1}{6}$.
4. Tìm giá trị nhỏ nhất của biểu thức $P = \dfrac{a^2}{(a + b)^2} + \dfrac{b^2}{(b + c)^2} + \dfrac{4c^3}{3(c + a)^3}$ trong đó $a, b, c$ là các số thực dương.
5. Cho các số thực dương $a, b, c$ thỏa mãn $abc = 1$. Chứng minh rằng $\dfrac{b + c}{(1 + a)^2} + \dfrac{c + a}{(1 + b)^2} + \dfrac{a + b}{(1 + c)^2} \ge \dfrac{3}{2}$.
6. Cho các số thực dương $a, b, c$ thỏa mãn $abc = 1$. Chứng minh rằng $\dfrac{b^2 + c^2}{(1 + a)^2} + \dfrac{c^2 + a^2}{(1 + b)^2} + \dfrac{a^2 + b^2}{(1 + c)^2} \ge \dfrac{3}{2}$.
7. Cho các số thực dương $a, b, c$ thỏa mãn $abc = 1$. Chứng minh rằng $\dfrac{b^{2019} + c^{2019}}{(1 + a)^2} + \dfrac{c^{2019} + a^{2019}}{(1 + b)^2} + \dfrac{a^{2019} + b^{2019}}{(1 + c)^2} \ge \dfrac{3}{2}$.
8. Cho các số thực dương $a, b, c$ thỏa mãn $abc = 1$. Chứng minh rằng $\dfrac{a}{(1 + a)^2} + \dfrac{b}{(1 + b)^2} + \dfrac{c}{(1 + c)^2} + \dfrac{4}{(1 + a)(1 + b)(1 + c)} \le \dfrac{5}{4}$.
9. Cho các số thực dương $a, b, c$ thỏa mãn $abc = 1$. Chứng minh rằng $\dfrac{1}{(1 + a)^2} + \dfrac{1}{(1 + b)^2} + \dfrac{1}{(1 + c)^2} + \dfrac{2}{(1 + a)(1 + b)(1 + c)} \ge 1$.
10. Cho các số thực dương $a, b, c$ thỏa mãn $abc = 1$. Chứng minh rằng $\dfrac{1}{(1 + a)^2} + \dfrac{1}{(1 + b)^2} + \dfrac{1}{(1 + c)^2} + \dfrac{1}{1 + a + b + c} \ge 1$.
11. Cho các số thực dương $a, b, c$ thỏa mãn $ab + bc + ca = 3$. Chứng minh rằng $\dfrac{1}{1 + a^2} + \dfrac{1}{1 + b^2} + \dfrac{1}{1 + c^2} \ge \dfrac{3}{2}$.
12. Cho các số thực dương $a, b, c$ thỏa mãn $abc = 1$. Chứng minh rằng $\dfrac{1}{(1 + a)^2} + \dfrac{1}{(1 + b)^2} + \dfrac{1}{(1 + c)^2} + 3 \ge \dfrac{5}{2}\left(\dfrac{1}{1 + a} + \dfrac{1}{1 + b} + \dfrac{1}{1 + c}\right)$.
