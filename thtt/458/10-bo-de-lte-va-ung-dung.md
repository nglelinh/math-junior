---
layout: thtt_article
title: "Bổ đề LTE và ứng dụng"
issue: 458
article_number: 10
slug: 10-bo-de-lte-va-ung-dung
section: "Tìm hiểu sâu thêm Toán học phổ thông"
author: "Nguyễn Tuấn Ngọc"
magazine_pages: "28–31"
pages: "28–31"
lang: vi
permalink: /thtt/458/10-bo-de-lte-va-ung-dung/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/458/photos/banner-thst.webp' | relative_url }}" alt="Mục Tìm hiểu sâu thêm Toán học phổ thông">
</figure>

*NGUYỄN TUẤN NGỌC (GV THPT chuyên Tiền Giang)*

Bổ đề LTE (*Lifting The Exponent*) có rất nhiều ứng dụng trong các bài toán số học liên quan đến số mũ, nhất là các phương trình Diophant bậc cao. Bổ đề này giúp đưa các bài toán số học liên quan đến số mũ cao về bài toán có số mũ thấp hơn để giải quyết dễ dàng hơn. Trước khi đi vào các bổ đề, ta giới thiệu định nghĩa $v_p(x)$ và một vài tính chất cơ bản của nó.

## 1. Định nghĩa và các tính chất cơ bản

**1. Định nghĩa.** Cho số nguyên $x$ và $p$ là một số nguyên tố bất kì, ta định nghĩa $v_p(x)$ là số mũ cao nhất của $p$ mà chia hết $x$, tức là: nếu $x \ne 0$ thì $v_p(x) = n \in \mathbb{N}$ nếu $p^n \mid x$ và $p^{n+1} \nmid x$. Nếu $x = 0$ thì $v_p(0) = +\infty$.

**2. Các tính chất.** Từ định nghĩa $v_p(x)$, ta dễ dàng chứng minh được các tính chất sau đây:

**Tính chất 1.** Cho $x, y$ là hai số nguyên và $p$ là số nguyên tố. Khi đó, ta có:
- i) $v_p(xy) = v_p(x) + v_p(y)$.
- ii) $v_p(x + y) \ge \min\{v_p(x), v_p(y)\}$.
- iii) $v_p(x + y) = \min\{v_p(x), v_p(y)\}$ nếu $v_p(x) \ne v_p(y)$.

**Tính chất 2.** Cho $x, y$ là hai số nguyên và $n$ là số nguyên dương, $p$ là số nguyên tố sao cho $(n, p) = 1$ và $p \mid (x - y)$, $p \nmid x$, $p \nmid y$. Khi đó, $v_p(x^n - y^n) = v_p(x - y)$.

*Chứng minh.* Ta có $x^n - y^n = (x - y)(x^{n-1} + x^{n-2}y + x^{n-3}y^2 + \dots + y^{n-1})$. Ta chỉ cần chứng minh $p \nmid (x^{n-1} + x^{n-2}y + x^{n-3}y^2 + \dots + y^{n-1})$ sẽ suy ra $v_p(x^n - y^n) = v_p(x - y)$.

Thật vậy, ta có $p \mid (x - y) \Rightarrow x \equiv y \pmod{p}$, suy ra

$$x^{n-1} + x^{n-2}y + x^{n-3}y^2 + \dots + y^{n-1} \equiv x^{n-1} + x^{n-2}x + x^{n-3}x^2 + \dots + x^{n-1} \equiv nx^{n-1} \not\equiv 0 \pmod{p}.$$

**Tính chất 3.** Cho $x, y$ là hai số nguyên và $n$ là số nguyên dương lẻ, $p$ là số nguyên tố sao cho $(n, p) = 1$ và $p \mid (x + y)$, $p \nmid x$, $p \nmid y$. Khi đó, $v_p(x^n + y^n) = v_p(x + y)$.

*Chứng minh.* Theo Tính chất 2 ta có:

$$v_p(x^n + y^n) = v_p\bigl(x^n - (-y)^n\bigr) = v_p\bigl(x - (-y)\bigr) = v_p(x + y).$$

## 2. Các bổ đề LTE

**Bổ đề LTE 1.** Cho $x, y$ là hai số nguyên và $n$ là số nguyên dương, $p$ là số nguyên tố lẻ sao cho $p \mid (x - y)$ và $p \nmid x, p \nmid y$. Khi đó:

$$v_p(x^n - y^n) = v_p(x - y) + v_p(n).$$

*Chứng minh.* Ta chứng minh bằng qui nạp theo $v_p(n)$. Trước tiên ta chứng minh $v_p(x^p - y^p) = v_p(x - y) + 1$. Thật vậy,

$$x^p - y^p = (x - y)(x^{p-1} + x^{p-2}y + x^{p-3}y^2 + \dots + y^{p-1})$$
$$\Rightarrow v_p(x^p - y^p) = v_p(x - y) + v_p(x^{p-1} + x^{p-2}y + x^{p-3}y^2 + \dots + y^{p-1}).$$

Do đó, ta chỉ cần chứng minh $v_p(x^{p-1} + x^{p-2}y + x^{p-3}y^2 + \dots + y^{p-1}) = 1$, hay $p \mid (x^{p-1} + x^{p-2}y + x^{p-3}y^2 + \dots + y^{p-1})$ và $p^2 \nmid (x^{p-1} + x^{p-2}y + x^{p-3}y^2 + \dots + y^{p-1})$.

Vì $x \equiv y \pmod{p}$ nên $(x^{p-1} + x^{p-2}y + x^{p-3}y^2 + \dots + y^{p-1}) \equiv px^{p-1} \equiv 0 \pmod{p}$.

Đặt $y = x + kp$, $k \in \mathbb{Z}$. Với mọi số nguyên $t \in [1; p)$ ta có:

$$x^{p-1-t}y^t = x^{p-1-t}(x + kp)^t \equiv x^{p-1-t}\left(x^t + t(kp)x^{t-1} + \frac{t(t-1)}{2}(kp)^2 x^{t-2} + \dots\right)$$
$$\equiv x^{p-1-t}(x^t + t(kp)x^{t-1}) = x^{p-1} + tkpx^{p-2} \pmod{p^2}.$$

Do đó:

$$x^{p-1} + x^{p-2}y + x^{p-3}y^2 + \dots + y^{p-1}$$
$$\equiv x^{p-1} + (x^{p-1} + kpx^{p-2}) + (x^{p-1} + 2kpx^{p-2}) + \dots + (x^{p-1} + (p - 1)kpx^{p-2})$$
$$\equiv px^{p-1} + (1 + 2 + \dots + p - 1)kpx^{p-2} = px^{p-1} + \frac{p(p-1)}{2}\cdot kp\cdot x^{p-2} = px^{p-1} + \frac{p-1}{2}\cdot kp^2\cdot x^{p-2}$$
$$\equiv px^{p-1} \not\equiv 0 \pmod{p^2}.$$

Trở lại bài toán, giả sử $n = p^m \cdot q$, trong đó $(p, q) = 1$, $m, q \in \mathbb{N}$. Vì $x^k - y^k \mathrel{\vdots} x - y \Rightarrow x^k - y^k \mathrel{\vdots} p,\ \forall k \in \mathbb{Z}^+$, theo Tính chất 2 ta có:

$$v_p(x^n - y^n) = v_p\bigl[(x^{p^m})^q - (y^{p^m})^q\bigr] = v_p(x^{p^m} - y^{p^m}) = v_p\bigl[(x^{p^{m-1}})^p - (y^{p^{m-1}})^p\bigr]$$
$$= v_p(x^{p^{m-1}} - y^{p^{m-1}}) + 1 = \dots = v_p(x - y) + m = v_p(x - y) + v_p(n).$$

**Bổ đề LTE 2.** Cho $x, y$ là hai số nguyên và $n$ là số nguyên dương lẻ, $p$ là số nguyên tố lẻ sao cho $p \mid (x + y)$ và $p \nmid x, p \nmid y$. Khi đó:

$$v_p(x^n + y^n) = v_p(x + y) + v_p(n).$$

*Chứng minh.* Áp dụng Bổ đề LTE 1, ta có:

$$v_p(x^n + y^n) = v_p\bigl(x^n - (-y)^n\bigr) = v_p\bigl(x - (-y)\bigr) + v_p(n) = v_p(x + y) + v_p(n).$$

**Bổ đề LTE 3.** Cho $n$ là số nguyên dương và $x, y$ là hai số nguyên lẻ sao cho $4 \mid (x - y)$. Khi đó:

$$v_2(x^n - y^n) = v_2(x - y) + v_2(n).$$

*Chứng minh.* Giả sử $n = 2^m \cdot q$, trong đó $(2, q) = 1$, $q \in \mathbb{Z}^+$, $m \in \mathbb{N}$. Ta có $x^{2^m} - y^{2^m} \mathrel{\vdots} x - y \Rightarrow x^{2^m} - y^{2^m} \mathrel{\vdots} 2$. Do đó, theo Tính chất 2:

$$v_2(x^n - y^n) = v_2\bigl[(x^{2^m})^q - (y^{2^m})^q\bigr] = v_2(x^{2^m} - y^{2^m}).$$

Ta có $x^{2^m} - y^{2^m} = (x^{2^{m-1}} + y^{2^{m-1}})(x^{2^{m-2}} + y^{2^{m-2}})\dots(x^2 + y^2)(x + y)(x - y)$. Vì $x \equiv y \equiv \pm 1 \pmod{4} \Rightarrow x^{2^k} \equiv y^{2^k} \equiv 1 \pmod{4},\ \forall k \in \mathbb{Z}^+$, nên $x^{2^k} + y^{2^k} \equiv 2 \pmod{4},\ \forall k \in \mathbb{Z}^+$. Lại vì $x, y$ lẻ và $4 \mid (x - y)$ nên $x + y \equiv 2 \pmod{4}$. Suy ra $x^{2^m} - y^{2^m} = 2^m(x - y)\cdot A$, trong đó $A$ là số nguyên lẻ, suy ra

$$v_2(x^n - y^n) = v_2(x^{2^m} - y^{2^m}) = v_2(x - y) + m = v_2(x - y) + v_2(n).$$

**Bổ đề LTE 4.** Cho $x, y$ là hai số nguyên lẻ và $n$ là số nguyên dương chẵn. Khi đó:

$$v_2(x^n - y^n) = v_2(x - y) + v_2(x + y) + v_2(n) - 1.$$

*Chứng minh.* Giả sử $n = 2^m \cdot q$, trong đó $(2, q) = 1$, $q, m \in \mathbb{Z}^+$. Vì $x, y$ là hai số nguyên lẻ nên $x^{2^m} - y^{2^m} \mathrel{\vdots} 2$. Theo Tính chất 2:

$$v_2(x^n - y^n) = v_2\bigl[(x^{2^m})^q - (y^{2^m})^q\bigr] = v_2(x^{2^m} - y^{2^m}).$$

Vì $x, y$ là hai số nguyên lẻ nên $x^2 \equiv 1 \pmod{4}$, $y^2 \equiv 1 \pmod{4} \Rightarrow x^2 - y^2 \equiv 0 \pmod{4}$. Áp dụng Bổ đề LTE 3, ta có:

$$v_2(x^{2^m} - y^{2^m}) = v_2\bigl[(x^2)^{2^{m-1}} - (y^2)^{2^{m-1}}\bigr] = v_2(x^2 - y^2) + v_2(2^{m-1}) = v_2(x - y) + v_2(x + y) + m - 1.$$

Suy ra đpcm.

**Bổ đề LTE 5.** Cho $x, y$ là hai số nguyên lẻ và $n$ là số nguyên dương chẵn. Khi đó: $v_2(x^n + y^n) = 1$.

*Chứng minh.* Áp dụng Bổ đề LTE 4, ta có $v_2(x^n - y^n) = v_2(x - y) + v_2(x + y) + v_2(n) - 1$. Vì $x, y$ lẻ nên $v_2(x - y) \ge 1$, $v_2(x + y) \ge 1$, $v_2(n) \ge 1 \Rightarrow v_2(x^n - y^n) \ge 2$. Mà $v_2(2y^n) = 1$ (do $y$ lẻ) nên

$$v_2(x^n + y^n) = v_2(x^n - y^n + 2y^n) = v_2(2y^n) = 1 \quad (\text{theo Tính chất 1}).$$

## 3. Một số thí dụ ứng dụng

**Thí dụ 1.** Chứng minh rằng $3^{2^n} - 1$ chia hết cho $2^{n+2}$ và không chia hết cho $2^{n+3}$ với mọi số nguyên dương $n$.

*Lời giải.* Theo Bổ đề LTE 4 ta có:

$$v_2(3^{2^n} - 1) = v_2(3 - 1) + v_2(3 + 1) + v_2(2^n) - 1 = n + 2,$$

từ đó ta có đpcm.

**Thí dụ 2.** Cho $a, b$ là hai số nguyên, $p$ là số nguyên tố. Chứng minh rằng: nếu $a \equiv b \pmod{p}$ thì $a^{p^n} \equiv b^{p^n} \pmod{p^{n+1}},\ \forall n \in \mathbb{Z}^+$.

*Lời giải.* Nếu $a, b$ chia hết cho $p$ thì $a^{p^n}, b^{p^n}$ chia hết cho $p^{p^n},\ \forall n \in \mathbb{Z}^+$, do đó chia hết cho $p^{n+1},\ \forall n \in \mathbb{Z}^+$ (do $p^n = [1 + (p - 1)]^n \ge 1 + n(p - 1) \ge n + 1$). Vì vậy $a^{p^n} \equiv b^{p^n} \equiv 0 \pmod{p^{n+1}},\ \forall n \in \mathbb{Z}^+$.

Ta xét $a, b$ không chia hết cho $p$, chia hai trường hợp:
- *TH1:* $p = 2$ thì $a, b$ lẻ (do $a, b$ không chia hết cho $p$) nên $v_2(a - b) \ge 1$, $v_2(a + b) \ge 1$. Theo Bổ đề LTE 4 ta có:

$$v_2(a^{2^n} - b^{2^n}) = v_2(a - b) + v_2(a + b) + v_2(2^n) - 1 \ge n + 1.$$

Do đó $a^{2^n} - b^{2^n} \mathrel{\vdots} 2^{n+1},\ \forall n \in \mathbb{Z}^+$ hay $a^{2^n} \equiv b^{2^n} \pmod{2^{n+1}},\ \forall n \in \mathbb{Z}^+$.

- *TH2:* $p$ là số nguyên tố lẻ thì theo Bổ đề LTE 1 ta có:

$$v_p(a^{p^n} - b^{p^n}) = v_p(a - b) + v_p(p^n) \ge n + 1.$$

Do đó $a^{p^n} \equiv b^{p^n} \pmod{p^{n+1}},\ \forall n \in \mathbb{Z}^+$.

**Thí dụ 3.** Tìm số nguyên dương $n$ nhỏ nhất thỏa mãn: $2^{2015} \mid 17^n - 1$.

*Lời giải.* Giả sử $n$ là số nguyên dương sao cho $2^{2015} \mid 17^n - 1$. Vì $4 \mid (17 - 1)$ nên theo Bổ đề LTE 3 ta có:

$$v_2(17^n - 1^n) = v_2(17 - 1) + v_2(n) = 4 + v_2(n).$$

Suy ra $4 + v_2(n) \ge 2015 \Rightarrow v_2(n) \ge 2011 \Rightarrow n \ge 2^{2011}$. Hơn nữa cũng theo Bổ đề LTE 3 ta có:

$$v_2(17^{2^{2011}} - 1) = v_2(17 - 1) + v_2(2^{2011}) = 4 + 2011 = 2015.$$

Do đó $2^{2015} \mid (17^{2^{2011}} - 1)$. Vậy số nguyên dương nhỏ nhất thỏa mãn bài toán là $2^{2011}$.

**Thí dụ 4.** *(Ireland 1996)* Cho số nguyên tố $p$ và $a, n$ là hai số nguyên dương. Chứng minh rằng: nếu $2^p + 3^p = a^n$ thì $n = 1$.

*Lời giải.*
- Nếu $p = 2$ thì $a^n = 13 \Rightarrow a = 13$ và $n = 1$.
- Nếu $p = 5$ thì $a^n = 275 = 5^2 \cdot 11 \Rightarrow a = 275$, $n = 1$.
- Nếu $p \nmid 5$ thì vì $5 \mid (2 + 3)$ và $5 \nmid 2$, $5 \nmid 3$ nên theo Bổ đề LTE 2 ta có:

$$v_5(2^p + 3^p) = v_5(2 + 3) + v_5(p) = 1.$$

Suy ra $a^n = 2^p + 3^p = 5 \cdot m$, với $m \in \mathbb{Z}^+$, $(5, m) = 1$. Do đó $a^n \mathrel{\vdots} 5 \Rightarrow a \mathrel{\vdots} 5$ và $n = 1$ (do $5$ là số nguyên tố).

**Thí dụ 5.** *(Czech Slovakia 1996)* Tìm tất cả các bộ ba $(x; y; p)$ gồm hai số nguyên không âm $x, y$ và số nguyên tố $p$ thỏa mãn: $p^x - y^p = 1$.

*Lời giải.* Dễ thấy nếu $x = 0$ thì $y = 0$ và ngược lại, $y = 0$ thì $x = 0$. Ta xét $x, y > 0$.
- Nếu $p = 2$ thì ta có $2^x = y^2 + 1 \Rightarrow y$ lẻ nên theo Bổ đề LTE 5 ta có $x = v_2(2^x) = v_2(y^2 + 1) = 1 \Rightarrow y = 1$.
- Nếu $p$ lẻ thì $p^x = y^p + 1$. Theo định lí Fermat nhỏ ta có $p^x = y^p + 1 \equiv y + 1 \pmod{p} \Rightarrow p \mid (y + 1)$. Hiển nhiên $y$ và $1$ đều không chia hết cho $p$, nên theo Bổ đề LTE 2 ta có:

$$v_p(y^p + 1) = v_p(y + 1) + v_p(p) = v_p(y + 1) + 1.$$

Vì $y^p + 1 = p^x \Rightarrow v_p(y^p + 1) = x \Rightarrow v_p(y + 1) = x - 1$. Ta có:

$$p^x = y^p + 1 = (y + 1)(y^{p-1} - y^{p-2} + \dots + y^2 - y + 1).$$

Do đó:

$$\begin{cases} y + 1 = p^{x-1} \\ y^{p-1} - y^{p-2} + \dots + y^2 - y + 1 = p. \end{cases}$$

  - Nếu $y = 1$ thì $p^x = 2$ (loại vì $p$ lẻ).
  - Nếu $y = 2$ thì $p^{x-1} = 3 \Rightarrow p = 3, x = 2$ (thỏa mãn).
  - Nếu $y > 2$ thì $p = y^{p-1} - y^{p-2} + \dots + y^2 - y + 1 = y^{p-2}(y - 1) + y^{p-4}(y - 1) + \dots + y(y - 1) + 1 > y + 1 = p^{x-1} \Rightarrow x = 1 \Rightarrow v_p(y + 1) = 0$, vô lí vì $p \mid (y + 1)$.

Vậy bộ ba các số $(x; y; p)$ cần tìm là $(1; 1; 2)$, $(2; 2; 3)$, $(0; 0; p)$, trong đó $p$ là số nguyên tố tùy ý.

**Thí dụ 6.** Cho $a, b$ là hai số hữu tỉ phân biệt sao cho $a^n - b^n \in \mathbb{Z},\ \forall n \in \mathbb{Z}^+$. Chứng minh rằng $a, b$ cũng là số nguyên.

*Lời giải.* Nếu $a = -b$ thì ta có $2a = m \in \mathbb{Z}$ và $2a^3 \in \mathbb{Z}$. Do đó $2a^3 = \frac{m^3}{4} \in \mathbb{Z} \Rightarrow m \mathrel{\vdots} 2 \Rightarrow a \in \mathbb{Z}$ và $b \in \mathbb{Z}$.

Xét $a \ne \pm b$. Giả sử $a = \frac{x}{z}$, $b = \frac{y}{z'}$, trong đó $x, y \in \mathbb{Z}$, $z, z' \in \mathbb{Z}^+$, $(x, z) = (y, z') = 1$. Ta có:

$$a - b = \frac{x}{z} - \frac{y}{z'} \in \mathbb{Z} \Rightarrow z'(a - b) = z'\cdot\frac{x}{z} - y \in \mathbb{Z} \Rightarrow z'\cdot\frac{x}{z} \in \mathbb{Z}.$$

Vì $(x, z) = 1$ nên $z \mid z'$. Tương tự $z' \mid z$, do đó $z' = z$. Vậy $a = \frac{x}{z}$, $b = \frac{y}{z}$, trong đó $(x, z) = (y, z) = 1$, $x \ne \pm y$ (do $a \ne \pm b$).

Ta sẽ chứng minh $z = 1$. Giả sử phản chứng $z > 1$. Theo giả thiết ta có $z^n \mid (x^n - y^n),\ \forall n \in \mathbb{Z}^+$. Gọi $p$ là một ước nguyên tố của $z$ thì $p^n \mid z^n \mid (x^n - y^n),\ \forall n \in \mathbb{Z}^+$, nói riêng với $n = 1$ thì $p \mid (x - y)$. Suy ra $n \le v_p(x^n - y^n),\ \forall n \in \mathbb{Z}^+$. Vì $(x, z) = (y, z) = 1$ nên $p \nmid x, p \nmid y$. Ta xét hai trường hợp:
- *TH1:* $p = 2$. Khi đó $2 \nmid x, 2 \nmid y \Rightarrow x, y$ là hai số nguyên lẻ. Theo Bổ đề LTE 4 ta có:

$$2^m \le v_2(x^{2^m} - y^{2^m}) = v_2(x - y) + v_2(x + y) + v_2(2^m) - 1 = v_2(x - y) + v_2(x + y) + m - 1, \quad \forall m \in \mathbb{Z}^+$$
$$\Rightarrow 2^m - m \le v_2(x - y) + v_2(x + y) - 1, \quad \forall m \in \mathbb{Z}^+.$$

Điều này vô lí vì $2^m - m = (1 + 1)^m - m > C_m^2 - m = \frac{m(m - 1)}{2} - m$ ($\forall m > 1, m \in \mathbb{Z}^+$) nên $\lim_{m \to +\infty}(2^m - m) = +\infty$, mà $x \ne \pm y$ nên $v_2(x - y) + v_2(x + y) - 1$ là hữu hạn.

- *TH2:* $p$ là số nguyên tố lẻ thì theo Bổ đề LTE 1 ta có:

$$p^m \le v_p(x^{p^m} - y^{p^m}) = v_p(x - y) + v_p(p^m) = v_p(x - y) + m, \quad \forall m \in \mathbb{Z}^+.$$

Điều này vô lí vì $\lim_{m \to +\infty}(p^m - m) = +\infty$ và $v_p(x - y)$ là hữu hạn (do $x \ne y$). Vậy $z = 1$ và ta có đpcm.

**Thí dụ 7.** Cho $a, b$ là hai số thực phân biệt sao cho $a^n - b^n \in \mathbb{Z},\ \forall n \in \mathbb{Z}^+$. Chứng minh rằng $a, b$ cũng là số nguyên.

*Lời giải.* Ta có:

$$\begin{cases} a - b = k \in \mathbb{Z},\ k \ne 0 \\ (a - b)(a + b) = a^2 - b^2 = m \in \mathbb{Z} \end{cases} \Rightarrow \begin{cases} a - b = k \in \mathbb{Q} \\ a + b = \dfrac{m}{k} \in \mathbb{Q} \end{cases} \Rightarrow \begin{cases} a \in \mathbb{Q} \\ b \in \mathbb{Q}. \end{cases}$$

Áp dụng Thí dụ 6 ta có $a \in \mathbb{Z}$ và $b \in \mathbb{Z}$.

**Thí dụ 8.** Cho $a, b$ là hai số hữu tỉ sao cho $a^n + b^n \in \mathbb{Z},\ \forall n \in \mathbb{Z}^+$. Chứng minh rằng $a, b$ cũng là số nguyên.

*Lời giải.* Nếu $a = -b$ thì ta có $2a^2 = m \in \mathbb{Z}$ và $2a^4 \in \mathbb{Z}$. Do đó $2a^4 = \frac{m^2}{2} \in \mathbb{Z} \Rightarrow m \mathrel{\vdots} 2 \Rightarrow a^2 \in \mathbb{Z}$, mà $a \in \mathbb{Q}$ nên $a \in \mathbb{Z}$, suy ra $b \in \mathbb{Z}$.

Xét $a \ne -b$. Giả sử $a = \frac{x}{z}$, $b = \frac{y}{z'}$, trong đó $x, y \in \mathbb{Z}$, $z, z' \in \mathbb{Z}^+$, $(x, z) = (y, z') = 1$. Ta có:

$$a + b = \frac{x}{z} + \frac{y}{z'} \in \mathbb{Z} \Rightarrow z'(a + b) = z'\cdot\frac{x}{z} + y \in \mathbb{Z} \Rightarrow z'\cdot\frac{x}{z} \in \mathbb{Z}.$$

Vì $(x, z) = 1$ nên $z \mid z'$. Tương tự $z' \mid z$, do đó $z' = z$. Vậy $a = \frac{x}{z}$, $b = \frac{y}{z}$, trong đó $(x, z) = (y, z) = 1$, $x \ne -y$ (do $a \ne -b$).

Ta sẽ chứng minh $z = 1$. Giả sử phản chứng $z > 1$. Theo giả thiết ta có $z^n \mid (x^n + y^n),\ \forall n \in \mathbb{Z}^+$. Gọi $p$ là một ước nguyên tố của $z$ thì $p^n \mid z^n \mid (x^n + y^n),\ \forall n \in \mathbb{Z}^+$, nói riêng với $n = 1$ thì $p \mid (x + y)$. Suy ra $n \le v_p(x^n + y^n),\ \forall n \in \mathbb{Z}^+$. Vì $(x, z) = (y, z) = 1$ nên $p \nmid x, p \nmid y$. Ta xét hai trường hợp:
- *TH1:* $p = 2$. Khi đó $2 \nmid x, 2 \nmid y \Rightarrow x, y$ là hai số nguyên lẻ. Theo Bổ đề LTE 5 ta có $2^m \le v_2(x^{2^m} + y^{2^m}) = 1,\ \forall m \in \mathbb{Z}^+$. Điều này vô lí.
- *TH2:* $p$ là số nguyên tố lẻ thì theo Bổ đề LTE 2 ta có:

$$p^m \le v_p(x^{p^m} + y^{p^m}) = v_p(x + y) + v_p(p^m) = v_p(x + y) + m, \quad \forall m \in \mathbb{Z}^+.$$

Điều này vô lí vì $\lim_{m \to +\infty}(p^m - m) = +\infty$ và $v_p(x + y)$ là hữu hạn (do $x \ne -y$). Vậy $z = 1$ và ta có đpcm.

*Chú ý.* Tồn tại hai số vô tỉ $a, b$ sao cho $a^n + b^n \in \mathbb{Z},\ \forall n \in \mathbb{Z}^+$. Thật vậy, với $a = 1 - \sqrt{2}$, $b = 1 + \sqrt{2}$ thì $a, b$ là hai số vô tỉ. Đặt $a^n + b^n = (1 - \sqrt{2})^n + (1 + \sqrt{2})^n = S_n$. Ta có $a, b$ là hai nghiệm của phương trình $x^2 - 2x - 1 = 0$. Từ đó dễ thấy $S_{n+2} - 2S_{n+1} - S_n = 0$. Do $S_1 = 2$, $S_2 = 6 \in \mathbb{Z}$ nên bằng quy nạp ta chứng minh được $S_n \in \mathbb{Z},\ \forall n \in \mathbb{Z}^+$.

**Thí dụ 9.** Tìm tất cả các số nguyên dương $x$ sao cho $2^x - 1$ là số chính phương.

*Lời giải.* Giả sử $2^x - 1 = y^2$, $y \in \mathbb{Z}^+$. Vì $x$ là số nguyên dương nên $2^x - 1$ là số lẻ, suy ra $y$ là số lẻ. Nên theo Bổ đề LTE 5 ta có:

$$x = v_2(2^x) = v_2(y^2 + 1) = 1.$$

## 4. Bài tập rèn luyện

1. Cho $m$ là một số nguyên dương. Tìm các số nguyên dương $x, y, n$ sao cho: $(x^2 + y^2)^m = (xy)^n$.
2. Tìm tất cả các số nguyên dương $x, y, z$ sao cho: $x^{2009} + y^{2009} = 7^z$.
3. *(Olympic 30–4–2012, Lớp 10)* Chứng minh rằng với mọi số nguyên tố $p$, không tồn tại hai số nguyên dương $x, y$ sao cho: $2^p + 3^p = x^{y+1}$.
4. Tìm tất cả các số nguyên dương $a, b > 1$ sao cho $b^a \mid a^b - 1$.
5. *(IMO 1990)* Tìm tất cả các số nguyên dương $n$ sao cho $n^2 \mid 2^n + 1$.
6. *(IMO 2000)* Có tồn tại hay không một số nguyên dương $n$ sao cho $n$ có đúng $2000$ ước nguyên tố và $n$ chia hết $2^n + 1$?
7. Tìm tất cả các số nguyên dương $n$ sao cho $n \mid 2^{n-1} + 1$.
8. Tìm tất cả các số nguyên không âm $x, y, z$ thỏa mãn: $2^x + 3^y = z^2$.
9. Giải phương trình nghiệm nguyên dương: $(n - 1)! + 1 = n^m$.
10. *(Bulgaria 1997)* Cho $n$ là số nguyên dương sao cho $3^n - 2^n$ là lũy thừa của một số nguyên tố. Chứng minh rằng $n$ là một số nguyên tố.
