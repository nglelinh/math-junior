---
layout: thtt_article
title: "Một số bổ đề và ứng dụng trong chứng minh bất đẳng thức"
slug: "07-mot-so-bo-de-va-ung-dung-trong-chung-minh-bat-dang-thuc"
section: "Phương pháp giải toán"
author: "Hoàng Lê Nhật Tùng (GV THPT Khoa học Giáo dục, ĐHQG Hà Nội)"
issue: 543
month: 9
year: 2022
magazine_pages: "32–38"
lang: vi
permalink: /thtt/543/07-mot-so-bo-de-va-ung-dung-trong-chung-minh-bat-dang-thuc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/543/photos/sec-phuong-phap-giai-toan.webp' | relative_url }}" alt="Chuyên mục Phương pháp giải toán">
</figure>

**Lời mở đầu.** Bất đẳng thức là một mảng toán hay và khó. Trong quá trình xây dựng và chứng minh bất đẳng thức, tác giả nhận thấy rằng có rất nhiều những bổ đề hay và có ứng dụng rất nhiều trong các bài toán bất đẳng thức khó hay phức tạp. Việc làm quen những vấn đề này sẽ giúp ích rất nhiều cho bạn đọc trong quá trình tìm tòi lời giải cho những bài toán phức tạp trở nên đơn giản.

Trong bài viết này, tác giả xin đưa ra một số bổ đề cũng như các bài toán tương ứng giúp bạn đọc có cái nhìn khách quan hơn về những ứng dụng của chúng.

## Bổ đề 1

**Bổ đề 1.** *Với $a, b, c > 0$, ta có bất đẳng thức*
$$9(a + b)(b + c)(c + a) \ge 8(a + b + c)(ab + bc + ca).$$

**Chứng minh.** Thật vậy:
$$\begin{aligned}
&9(a + b)(b + c)(c + a) \ge 8(a + b + c)(ab + bc + ca) \\
&\iff 9(a^2 b + ab^2 + b^2 c + bc^2 + c^2 a + ca^2 + 2abc) \ge 8(a^2 b + ab^2 + b^2 c + bc^2 + c^2 a + ca^2 + 3abc) \\
&\iff a^2 b + ab^2 + b^2 c + bc^2 + c^2 a + ca^2 \ge 6abc \\
&\iff a(b^2 - 2bc + c^2) + b(c^2 - 2ca + a^2) + c(a^2 - 2ab + b^2) \ge 0 \\
&\iff a(b - c)^2 + b(c - a)^2 + c(a - b)^2 \ge 0
\end{aligned}$$
(luôn đúng $\forall a, b, c > 0$) hay bổ đề 1 được chứng minh. Dấu đẳng thức xảy ra khi $a = b = c > 0$.

### Bài toán 1
*Cho $a, b, c$ dương thỏa mãn $a + b + c = 3$. Chứng minh rằng*
$$\frac{a}{3a + bc} + \frac{b}{3b + ca} + \frac{c}{3c + ab} \le \frac{3}{4}.$$

**Lời giải.** Do $a + b + c = 3$ nên
$$\frac{a}{3a + bc} = \frac{a}{(a + b + c)a + bc} = \frac{a}{a(a + b) + c(a + b)} = \frac{a}{(a + b)(a + c)}.$$
Tương tự: $\dfrac{b}{3b + ca} = \dfrac{b}{(b + c)(b + a)}$; $\dfrac{c}{3c + ab} = \dfrac{c}{(c + a)(c + b)}$.

Từ đó:
$$\frac{a}{3a + bc} + \frac{b}{3b + ca} + \frac{c}{3c + ab} = \frac{a(b + c) + b(c + a) + c(a + b)}{(a + b)(b + c)(c + a)} = \frac{2(ab + bc + ca)}{(a + b)(b + c)(c + a)}.$$

Từ bổ đề 1, suy ra:
$$\frac{a}{3a + bc} + \frac{b}{3b + ca} + \frac{c}{3c + ab} \le \frac{2(ab + bc + ca)}{\dfrac{8}{9}(a + b + c)(ab + bc + ca)} = \frac{9}{4(a + b + c)} = \frac{9}{4\cdot 3} = \frac{3}{4}$$
hay ta có điều cần chứng minh. Dấu đẳng thức xảy ra khi $a = b = c = 1$.

### Bài toán 2
*Với $a, b, c$ là các số thực dương thỏa mãn $ab + bc + ca = 1$. Chứng minh rằng*
$$\frac{1}{(2a + b + c)^2} + \frac{1}{(2b + c + a)^2} + \frac{1}{(2c + a + b)^2} \le \frac{9}{16}.$$

**Lời giải.** Gọi vế trái của bất đẳng thức cần chứng minh là $P$. Từ bất đẳng thức Cauchy cho $2$ số thực dương ta có:
$$\frac{1}{(2a + b + c)^2} = \frac{1}{\left[(a + b) + (a + c)\right]^2} \le \frac{1}{\left[2\sqrt{(a + b)(a + c)}\right]^2} = \frac{1}{4(a + b)(a + c)}.$$
Tương tự: $\dfrac{1}{(2b + c + a)^2} \le \dfrac{1}{4(b + c)(b + a)}$; $\dfrac{1}{(2c + a + b)^2} \le \dfrac{1}{4(c + a)(c + b)}$.

Từ đó:
$$P \le \frac{1}{4}\left(\frac{1}{(a + b)(a + c)} + \frac{1}{(b + c)(b + a)} + \frac{1}{(c + a)(c + b)}\right) = \frac{a + b + c}{2(a + b)(b + c)(c + a)}.$$

Từ bổ đề 1, suy ra:
$$P \le \frac{a + b + c}{2\cdot \dfrac{8}{9}(a + b + c)(ab + bc + ca)} = \frac{9}{16(ab + bc + ca)} = \frac{9}{16\cdot 1} = \frac{9}{16}$$
hay ta có điều cần chứng minh. Dấu đẳng thức xảy ra khi $a = b = c = \dfrac{1}{\sqrt{3}}$.

### Bài toán 3
*Cho $x, y, z > 0$ thỏa mãn $xyz = 1$. Chứng minh rằng*
$$\sqrt{\frac{2}{x + 1}} + \sqrt{\frac{2}{y + 1}} + \sqrt{\frac{2}{z + 1}} \le 3.$$

**Lời giải.** Do $xyz = 1$ nên tồn tại $m, n, p > 0$ thỏa mãn $x = \dfrac{m}{n}$, $y = \dfrac{n}{p}$, $z = \dfrac{p}{m}$. Từ đó:
$$\sqrt{\frac{2}{x + 1}} + \sqrt{\frac{2}{y + 1}} + \sqrt{\frac{2}{z + 1}} = \sqrt{\frac{2}{\frac{m}{n} + 1}} + \sqrt{\frac{2}{\frac{n}{p} + 1}} + \sqrt{\frac{2}{\frac{p}{m} + 1}} = \sqrt{\frac{2n}{m + n}} + \sqrt{\frac{2p}{n + p}} + \sqrt{\frac{2m}{p + m}}.$$

Từ bất đẳng thức Bunyakovsky, kết hợp với bổ đề 1 ta có:
$$\begin{aligned}
\left(\sqrt{\frac{2n}{m + n}} + \sqrt{\frac{2p}{n + p}} + \sqrt{\frac{2m}{p + m}}\right)^2
&= 2\left(\sqrt{n(p + m)}\cdot\sqrt{\frac{1}{(m + n)(m + p)}} + \sqrt{p(n + m)}\cdot\sqrt{\frac{1}{(n + p)(n + m)}} + \sqrt{m(p + n)}\cdot\sqrt{\frac{1}{(p + m)(p + n)}}\right)^2 \\
&\le 2\left[n(p + m) + p(n + m) + m(p + n)\right]\left(\frac{1}{(m + n)(m + p)} + \frac{1}{(n + p)(n + m)} + \frac{1}{(p + m)(p + n)}\right) \\
&= \frac{4(mn + np + pm)\cdot 2(m + n + p)}{(m + n)(n + p)(p + m)} \le \frac{8(m + n + p)(mn + np + pm)}{\dfrac{8}{9}(m + n + p)(mn + np + pm)} = 9.
\end{aligned}$$

Suy ra $\sqrt{\dfrac{2n}{m + n}} + \sqrt{\dfrac{2p}{n + p}} + \sqrt{\dfrac{2m}{p + m}} \le 3$, tức là $\sqrt{\dfrac{2}{x + 1}} + \sqrt{\dfrac{2}{y + 1}} + \sqrt{\dfrac{2}{z + 1}} \le 3$. Dấu đẳng thức xảy ra khi $x = y = z = 1$.

---

## Bổ đề 2

**Bổ đề 2.** *Với $a, b, c > 0$ thỏa mãn $abc = 1$ thì*
$$\begin{cases} \dfrac{a}{ab + a + 1} + \dfrac{b}{bc + b + 1} + \dfrac{c}{ca + c + 1} = 1 \\[8pt] \dfrac{1}{ab + b + 1} + \dfrac{1}{bc + c + 1} + \dfrac{1}{ca + a + 1} = 1. \end{cases}$$

**Chứng minh.** Do $abc = 1$ nên:
$$\frac{a}{ab + a + 1} + \frac{b}{bc + b + 1} + \frac{c}{ca + c + 1} = \frac{a}{ab + a + 1} + \frac{ab}{abc + ab + a} + \frac{abc}{abc\cdot a + abc + ab} = \frac{a + ab + 1}{ab + a + 1} = 1;$$
$$\frac{1}{ab + b + 1} + \frac{1}{bc + c + 1} + \frac{1}{ca + a + 1} = \frac{1}{ab + b + 1} + \frac{ab}{abc\cdot b + abc + ab} + \frac{b}{abc + ab + b} = \frac{1 + ab + b}{ab + b + 1} = 1.$$

### Bài toán 4
*Cho $a, b, c > 0$; $abc = 1$. Chứng minh*
$$\frac{1}{ab + b + 4} + \frac{1}{bc + c + 4} + \frac{1}{ca + a + 4} \le \frac{1}{2}.$$

**Lời giải.** Từ bất đẳng thức Cauchy $\dfrac{1}{m} + \dfrac{1}{n} \ge \dfrac{2}{\sqrt{mn}} \ge \dfrac{4}{m + n}$ ($\forall m, n > 0$), ta có:
$$\frac{1}{ab + b + 1} + \frac{1}{3} \ge \frac{4}{ab + b + 1 + 3} = \frac{4}{ab + b + 4} \iff \frac{1}{ab + b + 4} \le \frac{1}{4}\left(\frac{1}{ab + b + 1} + \frac{1}{3}\right).$$

Tương tự: $\dfrac{1}{bc + c + 4} \le \dfrac{1}{4}\left(\dfrac{1}{bc + c + 1} + \dfrac{1}{3}\right)$; $\dfrac{1}{ca + a + 4} \le \dfrac{1}{4}\left(\dfrac{1}{ca + a + 1} + \dfrac{1}{3}\right)$.

Từ đó, kết hợp với bổ đề 2, suy ra:
$$\frac{1}{ab + b + 4} + \frac{1}{bc + c + 4} + \frac{1}{ca + a + 4} \le \frac{1}{4}\left(\frac{1}{ab + b + 1} + \frac{1}{bc + c + 1} + \frac{1}{ca + a + 1} + 1\right) = \frac{1}{4}(1 + 1) = \frac{1}{2}$$
hay ta có điều cần chứng minh. Dấu đẳng thức xảy ra khi $a = b = c = 1$.

*Đặc biệt.* Khi thay số $4$ bởi số $2$ ta có bài toán sau *(Thi HSG lớp 9 tỉnh Thái Bình, 2018)*: Với $a, b, c > 0$ thỏa mãn $abc = 1$, chứng minh rằng $\dfrac{1}{ab + b + 2} + \dfrac{1}{bc + c + 2} + \dfrac{1}{ca + a + 2} \le \dfrac{3}{4}$.

### Bài toán 5
*Cho các số thực dương $x, y, z$ thỏa mãn $xyz = 1$. Chứng minh rằng*
$$\frac{x}{2x^3 + y^3 + 6} + \frac{y}{2y^3 + z^3 + 6} + \frac{z}{2z^3 + x^3 + 6} \le \frac{1}{3}.$$

**Lời giải.** Từ bất đẳng thức Cauchy cho $3$ số thực dương ta có:
$$\frac{x}{2x^3 + y^3 + 6} = \frac{x}{(x^3 + y^3 + 1) + (x^3 + 1 + 1) + 3} \le \frac{x}{3xy + 3x + 3} = \frac{x}{3(xy + x + 1)}.$$

Tương tự: $\dfrac{y}{2y^3 + z^3 + 6} \le \dfrac{y}{3(yz + y + 1)}$; $\dfrac{z}{2z^3 + x^3 + 6} \le \dfrac{z}{3(zx + z + 1)}$.

Từ đó, kết hợp với bổ đề 2, suy ra:
$$\frac{x}{2x^3 + y^3 + 6} + \frac{y}{2y^3 + z^3 + 6} + \frac{z}{2z^3 + x^3 + 6} \le \frac{1}{3}\left(\frac{x}{xy + x + 1} + \frac{y}{yz + y + 1} + \frac{z}{zx + z + 1}\right) = \frac{1}{3}\cdot 1 = \frac{1}{3}$$
hay ta có điều cần chứng minh. Dấu đẳng thức xảy ra khi $x = y = z = 1$.

---

## Bổ đề 3

**Bổ đề 3.** *Với các số thực $x, y, z \ne -1$ thỏa mãn $x + y + z + 2 = xyz$ thì*
$$\frac{1}{x + 1} + \frac{1}{y + 1} + \frac{1}{z + 1} = 1.$$

**Chứng minh.** Thật vậy, ta có:
$$\begin{aligned}
x + y + z + 2 = xyz &\iff (xy + x + y + 1) + (yz + y + z + 1) + (zx + z + x + 1) = xyz + xy + yz + zx + x + y + z + 1 \\
&\iff (x + 1)(y + 1) + (y + 1)(z + 1) + (z + 1)(x + 1) = (x + 1)(y + 1)(z + 1) \\
&\iff \frac{1}{x + 1} + \frac{1}{y + 1} + \frac{1}{z + 1} = 1
\end{aligned}$$
và bổ đề được chứng minh.

*Tương tự,* với giả thiết $\begin{cases} x, y, z \ne -2 \\ xyz + xy + yz + zx = 4 \end{cases}$, ta có đẳng thức $\dfrac{1}{x + 2} + \dfrac{1}{y + 2} + \dfrac{1}{z + 2} = 1$.

### Bài toán 6
*Cho $x, y, z > 0$ thỏa mãn $xyz + xy + yz + zx = 4$. Chứng minh rằng*
$$\frac{1}{x + y + 4} + \frac{1}{y + z + 4} + \frac{1}{z + x + 4} \le \frac{1}{2}.$$

**Lời giải.** Vì $xyz + xy + yz + zx = 4$ nên theo bổ đề 3 ta có $\dfrac{1}{x + 2} + \dfrac{1}{y + 2} + \dfrac{1}{z + 2} = 1$ $(1)$.

Từ BĐT dạng $\dfrac{1}{m} + \dfrac{1}{n} \ge \dfrac{4}{m + n}$ ($\forall m, n > 0$) ta có:
$$\frac{1}{x + 2} + \frac{1}{y + 2} \ge \frac{4}{x + y + 4}; \quad \frac{1}{y + 2} + \frac{1}{z + 2} \ge \frac{4}{y + z + 4}; \quad \frac{1}{z + 2} + \frac{1}{x + 2} \ge \frac{4}{z + x + 4}.$$

Từ đó, suy ra:
$$\frac{4}{x + y + 4} + \frac{4}{y + z + 4} + \frac{4}{z + x + 4} \le 2\left(\frac{1}{x + 2} + \frac{1}{y + 2} + \frac{1}{z + 2}\right) = 2\cdot 1 = 2 \quad (\text{do } (1))$$
hay $\dfrac{1}{x + y + 4} + \dfrac{1}{y + z + 4} + \dfrac{1}{z + x + 4} \le \dfrac{1}{2}$. Dấu đẳng thức xảy ra khi $x = y = z = 1$.

*Mở rộng.* Do $\sqrt{2(x^2 + y^2)} \ge x + y$, $\sqrt{2(y^2 + z^2)} \ge y + z$, $\sqrt{2(z^2 + x^2)} \ge z + x$ ($\forall x, y, z > 0$) nên ta có bài toán sau *(Thi vào lớp 10 chuyên Tin Hà Nội, 2019)*: Cho các số thực dương $a, b, c$ thay đổi thỏa mãn $abc + ab + bc + ca = 4$. Tìm giá trị lớn nhất của biểu thức $P = \dfrac{1}{\sqrt{2(a^2 + b^2)} + 4} + \dfrac{1}{\sqrt{2(b^2 + c^2)} + 4} + \dfrac{1}{\sqrt{2(c^2 + a^2)} + 4}$.

### Bài toán 7
*Cho $a, b, c > 0$ thỏa mãn $abc = a + b + c + 2$. Chứng minh*
$$a + b + c \ge 4\left(\frac{1}{a} + \frac{1}{b} + \frac{1}{c}\right).$$

**Lời giải.** Do $abc = a + b + c + 2$ nên theo bổ đề 3 thì $\dfrac{1}{a + 1} + \dfrac{1}{b + 1} + \dfrac{1}{c + 1} = 1$. Mặt khác,
$$\frac{1}{\dfrac{n + p}{m} + 1} + \frac{1}{\dfrac{m + p}{n} + 1} + \frac{1}{\dfrac{m + n}{p} + 1} = \frac{m}{n + p + m} + \frac{n}{m + p + n} + \frac{p}{m + n + p} = 1$$
nên tồn tại các số thực dương $m, n, p$ thỏa mãn $a = \dfrac{n + p}{m}$, $b = \dfrac{m + p}{n}$, $c = \dfrac{m + n}{p}$. Do đó:
$$\begin{aligned}
a + b + c \ge 4\left(\frac{1}{a} + \frac{1}{b} + \frac{1}{c}\right)
&\iff \frac{n + p}{m} + \frac{m + p}{n} + \frac{m + n}{p} \ge 4\left(\frac{m}{n + p} + \frac{n}{m + p} + \frac{p}{m + n}\right) \\
&\iff m\left(\frac{1}{n} + \frac{1}{p} - \frac{4}{n + p}\right) + n\left(\frac{1}{m} + \frac{1}{p} - \frac{4}{m + p}\right) + p\left(\frac{1}{m} + \frac{1}{n} - \frac{4}{m + n}\right) \ge 0 \\
&\iff \frac{m(n - p)^2}{np(n + p)} + \frac{n(p - m)^2}{pm(p + m)} + \frac{p(m - n)^2}{mn(m + n)} \ge 0
\end{aligned}$$
(luôn đúng $\forall m, n, p > 0$) và có điều cần chứng minh. Dấu đẳng thức xảy ra khi $m = n = p \iff a = b = c = 2$.

### Bài toán 8
*Cho các số thực dương $x, y, z$ thỏa mãn $xyz + xy + yz + zx = 4$. Chứng minh rằng*
$$\sqrt{\frac{3}{x^3 - x^2 + 3}} + \sqrt{\frac{3}{y^3 - y^2 + 3}} + \sqrt{\frac{3}{z^3 - z^2 + 3}} \le 3.$$

**Lời giải.** Gọi vế trái của bất đẳng thức cần chứng minh là $Q$. Do $xyz + xy + yz + zx = 4$ nên theo bổ đề 3 thì $\dfrac{1}{x + 2} + \dfrac{1}{y + 2} + \dfrac{1}{z + 2} = 1$.

Ta có $x^3 - x^2 - x + 1 = x^2(x - 1) - (x - 1) = (x^2 - 1)(x - 1) = (x - 1)^2(x + 1) \ge 0$, $\forall x > 0$.

Từ đó $x^3 - x^2 + 3 \ge x + 2 \Rightarrow \sqrt{\dfrac{3}{x^3 - x^2 + 3}} \le \sqrt{\dfrac{3}{x + 2}} = \sqrt{\dfrac{3}{x + 2}\cdot 1} \le \dfrac{\dfrac{3}{x + 2} + 1}{2} = \dfrac{3}{2(x + 2)} + \dfrac{1}{2}$.

Tương tự: $\sqrt{\dfrac{3}{y^3 - y^2 + 3}} \le \dfrac{3}{2(y + 2)} + \dfrac{1}{2}$; $\sqrt{\dfrac{3}{z^3 - z^2 + 3}} \le \dfrac{3}{2(z + 2)} + \dfrac{1}{2}$.

Suy ra:
$$Q \le \frac{3}{2}\left(\frac{1}{x + 2} + \frac{1}{y + 2} + \frac{1}{z + 2}\right) + \frac{3}{2} = \frac{3}{2}\cdot 1 + \frac{3}{2} = 3.$$
Dấu đẳng thức xảy ra khi $x = y = z = 1$.

---

## Bổ đề 4

**Bổ đề 4.** *Với $a, b, c > 0$ thỏa mãn $a + b + c + 1 = 4abc$ thì*
$$ab + bc + ca \ge a + b + c.$$

**Chứng minh.** Xét $3$ số hạng $a - 1$; $b - 1$; $c - 1$. Theo nguyên lý Dirichlet thì trong $3$ số hạng này luôn tồn tại ít nhất $1$ tích chứa $2$ số hạng có tích không âm. Giả sử $(a - 1)(b - 1) \ge 0 \iff ab - a - b + 1 \ge 0 \iff ab \ge a + b - 1 \iff ab + bc + ca \ge a + b + bc + ca - 1$.

Ta cần chứng minh $a + b + bc + ca - 1 \ge a + b + c \iff c(a + b - 1) \ge 1$ $(2)$.

Vì $a + b + c + 1 = 4abc$ nên $c = \dfrac{a + b + 1}{4ab - 1}$; do đó:
$$c(a + b - 1) \ge 1 \iff \left(\frac{a + b + 1}{4ab - 1}\right)(a + b - 1) \ge 1 \iff (a + b)^2 - 1 \ge 4ab - 1 \iff (a - b)^2 \ge 0 \text{ (đúng)}.$$
Do đó, bất đẳng thức $(2)$ đúng hay bổ đề 4 được chứng minh.

### Bài toán 9
*Cho $a, b, c > 0$; $a + b + c + 1 = 4abc$. Chứng minh*
$$\frac{ab^2}{a + 2c} + \frac{bc^2}{b + 2a} + \frac{ca^2}{c + 2b} \ge 1.$$

**Lời giải.** Từ bất đẳng thức Schwarz ta có:
$$\frac{ab^2}{a + 2c} + \frac{bc^2}{b + 2a} + \frac{ca^2}{c + 2b} = \frac{(ab)^2}{a(a + 2c)} + \frac{(bc)^2}{b(b + 2a)} + \frac{(ca)^2}{c(c + 2b)} \ge \frac{(ab + bc + ca)^2}{a(a + 2c) + b(b + 2a) + c(c + 2b)} = \frac{(ab + bc + ca)^2}{(a + b + c)^2}.$$

Kết hợp với bổ đề 4, suy ra:
$$\frac{ab^2}{a + 2c} + \frac{bc^2}{b + 2a} + \frac{ca^2}{c + 2b} \ge \frac{(ab + bc + ca)^2}{(a + b + c)^2} \ge \frac{(a + b + c)^2}{(a + b + c)^2} = 1$$
và có điều cần chứng minh. Dấu đẳng thức xảy ra khi $a = b = c = 1$.

*Mở rộng.* Ta có thể thay số $2$ bởi số thực $\alpha \ge 2$ tùy ý: Cho $a, b, c > 0$; $\alpha \ge 2$ và $a + b + c + 1 = 4abc$. Chứng minh $\dfrac{ab^2}{a + \alpha c} + \dfrac{bc^2}{b + \alpha a} + \dfrac{ca^2}{c + \alpha b} \ge \dfrac{3}{1 + \alpha}$. *(Lời giải tương tự, lưu ý thêm rằng $ab + bc + ca \le \dfrac{(a + b + c)^2}{3}$.)*

### Bài toán 10
*Cho $x, y, z > 0$, $x + y + z + 1 = 4xyz$. Chứng minh rằng*
$$\frac{xy}{2z + y} + \frac{yz}{2x + z} + \frac{zx}{2y + x} \ge 1.$$

**Lời giải.** Từ bất đẳng thức Schwarz ta có:
$$\frac{xy}{2z + y} + \frac{yz}{2x + z} + \frac{zx}{2y + x} = \frac{(xy)^2}{xy(2z + y)} + \frac{(yz)^2}{yz(2x + z)} + \frac{(zx)^2}{zx(2y + x)} \ge \frac{(xy + yz + zx)^2}{xy^2 + yz^2 + zx^2 + 6xyz}. \quad (3)$$

Mặt khác, từ bất đẳng thức Cauchy thì:
$$(x + y + z)(xy + yz + zx) = (xy^2 + yz^2 + zx^2) + (x^2 y + y^2 z + z^2 x) + 3xyz \ge (xy^2 + yz^2 + zx^2) + 3\sqrt[3]{x^3 y^3 z^3} + 3xyz = xy^2 + yz^2 + zx^2 + 6xyz.$$

Kết hợp với $(3)$ và từ bổ đề 4, suy ra:
$$\frac{xy}{2z + y} + \frac{yz}{2x + z} + \frac{zx}{2y + x} \ge \frac{(xy + yz + zx)^2}{(x + y + z)(xy + yz + zx)} = \frac{xy + yz + zx}{x + y + z} \ge 1$$
và có điều cần chứng minh. Dấu đẳng thức xảy ra khi $x = y = z = 1$.

---

## Bổ đề 5

**Bổ đề 5.** *Với $x, y$ là các số thực dương, ta có bất đẳng thức*
$$\frac{1}{(x + 1)^2} + \frac{1}{(y + 1)^2} \ge \frac{1}{xy + 1}.$$

**Chứng minh.** Từ bất đẳng thức Bunyakovsky ta có:
$$\left[(\sqrt{xy})^2 + 1^2\right]\left[\left(\sqrt{\frac{x}{y}}\right)^2 + 1^2\right] \ge \left(\sqrt{xy}\cdot\sqrt{\frac{x}{y}} + 1\cdot 1\right)^2 = (x + 1)^2$$
$$\iff (xy + 1)\left(\frac{x}{y} + 1\right) \ge (x + 1)^2 \iff \frac{1}{(x + 1)^2} \ge \frac{y}{(xy + 1)(x + y)}.$$

Tương tự: $\dfrac{1}{(y + 1)^2} \ge \dfrac{x}{(xy + 1)(x + y)}$. Từ đó
$$\frac{1}{(x + 1)^2} + \frac{1}{(y + 1)^2} \ge \frac{y + x}{(xy + 1)(x + y)} = \frac{1}{xy + 1}$$
và bổ đề được chứng minh. Dấu đẳng thức xảy ra khi $x = y = 1$.

### Bài toán 11
*Cho $x, y, z$ là các số thực dương thỏa mãn $xyz = 1$. Chứng minh rằng*
$$\frac{2}{(x + 1)^2} + \frac{2}{(y + 1)^2} + \frac{2}{(z + 1)^2} \ge \frac{x}{x + 1} + \frac{y}{y + 1} + \frac{z}{z + 1}.$$

**Lời giải.** Từ bổ đề 5, kết hợp với $xyz = 1$ ta có:
$$\frac{1}{(x + 1)^2} + \frac{1}{(y + 1)^2} \ge \frac{1}{xy + 1} = \frac{1}{\dfrac{1}{z} + 1} = \frac{z}{z + 1}.$$
Tương tự: $\dfrac{1}{(y + 1)^2} + \dfrac{1}{(z + 1)^2} \ge \dfrac{x}{x + 1}$; $\dfrac{1}{(z + 1)^2} + \dfrac{1}{(x + 1)^2} \ge \dfrac{y}{y + 1}$.

Từ đó, suy ra $\dfrac{2}{(x + 1)^2} + \dfrac{2}{(y + 1)^2} + \dfrac{2}{(z + 1)^2} \ge \dfrac{x}{x + 1} + \dfrac{y}{y + 1} + \dfrac{z}{z + 1}$ và có điều cần chứng minh. Dấu đẳng thức xảy ra khi $x = y = z = 1$.

Ta có BĐT $\dfrac{1}{m} + \dfrac{1}{n} + \dfrac{1}{p} \ge \dfrac{9}{m + n + p}$ ($\forall m, n, p > 0$); khi thay giả thiết $xyz = 1$ bởi $xy + yz + zx = 3$ thì $\dfrac{1}{1 + xy} + \dfrac{1}{1 + yz} + \dfrac{1}{1 + zx} \ge \dfrac{9}{3 + xy + yz + zx} = \dfrac{3}{2}$. Khi đó, ta có bài toán sau:

### Bài toán 12
*Với $x, y, z > 0$; $xy + yz + zx = 3$. Chứng minh*
$$\frac{1}{(x + 1)^2} + \frac{1}{(y + 1)^2} + \frac{1}{(z + 1)^2} \ge \frac{3}{4}. \quad (4)$$

### Bài toán 13
*Cho $x, y, z$ là các số thực dương thỏa mãn $xy + yz + zx = 3$. Chứng minh rằng*
$$\frac{1}{(x + 1)^3} + \frac{1}{(y + 1)^3} + \frac{1}{(z + 1)^3} \ge \frac{3}{8}.$$

**Lời giải.** Gọi vế trái của bất đẳng thức cần chứng minh là $T$. Từ bất đẳng thức Cauchy cho $3$ số thực dương ta có:
$$\frac{1}{(x + 1)^3} + \frac{1}{(x + 1)^3} + \frac{1}{8} \ge 3\sqrt[3]{\frac{1}{(x + 1)^3}\cdot\frac{1}{(x + 1)^3}\cdot\frac{1}{8}} = \frac{3}{2}\cdot\frac{1}{(x + 1)^2} \iff \frac{2}{(x + 1)^3} \ge \frac{3}{2}\cdot\frac{1}{(x + 1)^2} - \frac{1}{8}.$$
Tương tự: $\dfrac{2}{(y + 1)^3} \ge \dfrac{3}{2}\cdot\dfrac{1}{(y + 1)^2} - \dfrac{1}{8}$; $\dfrac{2}{(z + 1)^3} \ge \dfrac{3}{2}\cdot\dfrac{1}{(z + 1)^2} - \dfrac{1}{8}$.

Từ đó, kết hợp $(4)$, suy ra:
$$2T \ge \frac{3}{2}\left(\frac{1}{(x + 1)^2} + \frac{1}{(y + 1)^2} + \frac{1}{(z + 1)^2}\right) - \frac{3}{8} \ge \frac{3}{2}\cdot\frac{3}{4} - \frac{3}{8} = \frac{3}{4} \iff T \ge \frac{3}{8}$$
và có điều cần chứng minh. Dấu đẳng thức xảy ra khi $x = y = z = 1$.

### Bài toán 14
*Với $a, b, c > 0$ thỏa mãn $abc = 1$. Chứng minh rằng*
$$\frac{1}{(a + 1)^4} + \frac{1}{(b + 1)^4} + \frac{1}{4\sqrt{c}} \ge \frac{3}{8}.$$

**Lời giải.** Từ bất đẳng thức Cauchy cho $2$ số thực dương ta có:
$$\frac{1}{(a + 1)^4} + \frac{1}{16} \ge 2\sqrt{\frac{1}{(a + 1)^4}\cdot\frac{1}{16}} = \frac{1}{2}\cdot\frac{1}{(a + 1)^2}; \qquad \frac{1}{(b + 1)^4} + \frac{1}{16} \ge \frac{1}{2}\cdot\frac{1}{(b + 1)^2}.$$

Từ đó, kết hợp với bổ đề 5 và giả thiết, suy ra:
$$\begin{aligned}
\frac{1}{(a + 1)^4} + \frac{1}{(b + 1)^4} + \frac{1}{4\sqrt{c}}
&\ge \frac{1}{2}\left(\frac{1}{(a + 1)^2} + \frac{1}{(b + 1)^2}\right) - \frac{1}{8} + \frac{1}{4\sqrt{c}} \\
&\ge \frac{1}{2}\cdot\frac{1}{ab + 1} - \frac{1}{8} + \frac{1}{4\sqrt{c}} = \frac{1}{2}\cdot\frac{1}{\dfrac{1}{c} + 1} + \frac{1}{4\sqrt{c\cdot 1}} - \frac{1}{8} \\
&\ge \frac{c}{2(c + 1)} + \frac{1}{2(c + 1)} - \frac{1}{8} = \frac{c + 1}{2(c + 1)} - \frac{1}{8} = \frac{1}{2} - \frac{1}{8} = \frac{3}{8}
\end{aligned}$$
và có điều cần chứng minh. Dấu đẳng thức xảy ra khi $a = b = c = 1$.

---

## Bài tập áp dụng

Để kết thúc bài viết, chúng tôi xin đưa ra một số bài tập áp dụng.

1. Cho $a, b, c > 0$; $abc(a + b + c)^3 = 1$. Tìm giá trị nhỏ nhất của $T = (a + b)(b + c)(c + a)$.
2. Với $x, y, z$ là các số thực dương thỏa mãn $x + y + z + 2 = xyz$. Chứng minh rằng
$$\frac{1}{3x + y + 4} + \frac{1}{3y + z + 4} + \frac{1}{3z + x + 4} \le \frac{1}{4}.$$
3. Cho $m, n, p > 0$ thỏa mãn $mnp = 1$. Chứng minh rằng:
$$\frac{1}{m^4 - 2m + 2n^2 + 5} + \frac{1}{n^4 - 2n + 2p^2 + 5} + \frac{1}{p^4 - 2p + 2m^2 + 5} \le \frac{1}{2}.$$
4. Cho $x, y, z > 0$ thỏa mãn $\sqrt{xy} + \sqrt{yz} + \sqrt{zx} = 1$. Tìm giá trị nhỏ nhất của biểu thức $Q = (3x + y + z)(3y + z + x)(3z + x + y)$.
5. Cho $a, b, c$ là các số thực dương thỏa mãn $a^2 + b^2 + c^2 + ab + bc + ca = 6$. Chứng minh rằng
$$\frac{1}{(a + b)^2} + \frac{1}{(b + c)^2} + \frac{1}{(c + a)^2} \ge \frac{3}{4}.$$
6. Với $a, b, c$ là các số thực dương. Chứng minh rằng
$$\frac{1}{(a + 1)^2} + \frac{1}{(b + 1)^2} + \frac{1}{(c + 1)^2} + \frac{ab + bc + ca}{8} \ge \frac{9}{8}.$$
