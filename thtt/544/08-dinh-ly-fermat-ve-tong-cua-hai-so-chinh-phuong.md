---
layout: thtt_article
title: "Định lý Fermat về tổng của hai số chính phương và các dạng khác"
slug: "08-dinh-ly-fermat-ve-tong-cua-hai-so-chinh-phuong"
section: "Bạn đọc tìm tòi"
author: "Trần Đức Sơn (Biên Hòa, Đồng Nai)"
issue: 544
month: 10
year: 2022
magazine_pages: "30–33"
pages: "30–33"
lang: vi
permalink: /thtt/544/08-dinh-ly-fermat-ve-tong-cua-hai-so-chinh-phuong/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/544/photos/sec-ban-doc-tim-toi.webp' | relative_url }}" alt="Chuyên mục Bạn đọc tìm tòi">
</figure>

Khi tra cứu Google chúng ta gõ cụm từ "Định lý Fermat về tổng của hai số chính phương" tại trang Wikipedia ta sẽ bắt gặp bài viết về định lý này một cách dễ dàng. Nội dung như sau: *$p$ là số nguyên tố lẻ thì $p$ là tổng của hai số chính phương khi và chỉ khi $p$ chia cho $4$ có số dư là $1$.* Trong bài viết này tôi xin trình bày một cách tiếp cận cho định lý trên và thêm hai dạng khác. Cụ thể là ta sẽ chứng minh ba bài toán sau:

1. $p = x^2 + y^2 \Leftrightarrow p = 4k + 1$
2. $p = x^2 + 2y^2 \Leftrightarrow p = 8k + 1$ hoặc $p = 8k + 3$
3. $p = x^2 + 3y^2 \Leftrightarrow p = 3k + 1$ hoặc $p = 3$

với $p$ là số nguyên tố lẻ và $x, y$ là các số tự nhiên. Hơn nữa sự biểu diễn của $p$ trong mỗi bài toán trên là duy nhất.

Phương pháp chính được sử dụng là ký hiệu Legendre và ý tưởng chính như sau: Ta kiểm chứng số nguyên tố $p$ đúng cho một (vài) trường hợp ban đầu. Giả sử tồn tại $p$ không biểu diễn được dưới dạng như mong muốn, ta chọn $p_0$ là số bé nhất như vậy, sau đó thì ta lại chỉ ra rằng $p_0$ cũng viết được dưới dạng mong muốn nên dẫn đến mâu thuẫn. Từ đó ta có điều cần chứng minh.

Trở lại bài viết, trước tiên ta sẽ chứng minh sự duy nhất trong biểu diễn của $p$ ở cả ba trường hợp trên bằng định lý tổng quát sau.

### Tính duy nhất và các kiến thức chuẩn bị

**Định lý 1.** *Nếu $p$ là số nguyên tố và viết được dưới dạng $p = x^2 + ay^2$ ($a, x, y \in \mathbb{N}$) thì biểu diễn đó là duy nhất.*

*Chứng minh.* Thật vậy nếu $p = x^2 + ay^2 = z^2 + at^2$ thì
$$p^2 = (x^2 + ay^2)(z^2 + at^2) = (xz + ayt)^2 + a(xt - yz)^2 = (xz - ayt)^2 + a(xt + yz)^2, \quad (z, t \in \mathbb{N}) \quad (1).$$

Nói thêm với $a = 0$ hoặc $y = 0$ hoặc $t = 0$ thì $p$ không thể là số nguyên tố vì thế $a, y, t \ge 1$.

Ta có $p \mid (pt^2 - py^2) = (x^2 + ay^2)t^2 - (z^2 + at^2)y^2 = (xt - yz)(xt + yz)$, vậy nên có ít nhất một trong hai số $(xt - yz)$, $(xt + yz)$ chia hết cho $p$ (vì $p$ là số nguyên tố).

- Nếu $(xt - yz) \vdots p$ mà $(xt - yz) \neq 0$ tức là $|xt - yz| \ge p$, khi thay vào $(1)$ dẫn tới $p^2 \ge (xz + ayt)^2 + ap^2 \ge p^2$ hay $(xz + ayt)^2 = 0$, vô lý vì $a, y, t \ge 1$.
  - Trường hợp $xt - yz = 0$, thay vào $(1)$ ta có $p = xz + ayt \le \frac{x^2 + z^2 + a(y^2 + t^2)}{2} = p$, từ đây $x = z,\ y = t$, tức biểu diễn là duy nhất.
- Nếu $(xt + yz) \vdots p$ mà $(xt + yz) \neq 0$ tức là $xt + yz \ge p$, khi thay vào $(1)$ dẫn tới $p^2 \ge (xz - ayt)^2 + ap^2 \ge p^2$, hay $a = 1,\ xz = ayt = yt$. Khi đó:
  $$p \le xt + yz \le \frac{x^2 + t^2 + y^2 + z^2}{2} = p.$$
  Như vậy $a = 1,\ x = t,\ y = z$ tức $p$ có biểu diễn duy nhất.
  - Trường hợp $xt + yz = 0$, như trên ta đã biết $y, t \ge 1$ suy ra $x = z = 0$ kéo theo $y = t = 1,\ a = p$ nên biểu diễn của $p$ là duy nhất. Định lý được chứng minh.

Tiếp đến ta sẽ nhắc lại về định nghĩa và một số tính chất của ký hiệu Legendre.

**Định nghĩa.** Cho $p$ là số nguyên tố lẻ, $a$ là số nguyên thỏa $(a, p) = 1$ thì
- $\left(\dfrac{a}{p}\right) = 1$ nếu $\exists x \in \mathbb{Z}$ để $a \equiv x^2 \pmod{p}$;
- $\left(\dfrac{a}{p}\right) = -1$ nếu $\nexists x \in \mathbb{Z}$ để $a \equiv x^2 \pmod{p}$.

**Tính chất.**
- Nếu $a \equiv b \pmod{p}$ thì $\left(\dfrac{a}{p}\right) = \left(\dfrac{b}{p}\right)$.
- $\left(\dfrac{ab}{p}\right) = \left(\dfrac{a}{p}\right)\left(\dfrac{b}{p}\right)$.
- $\left(\dfrac{1}{p}\right) = \left(\dfrac{a^2}{p}\right) = 1$.
- $\left(\dfrac{-1}{p}\right) = (-1)^{(p-1)/2}$.
- $\left(\dfrac{2}{p}\right) = (-1)^{(p^2-1)/8}$.
- $\left(\dfrac{a}{p}\right) \equiv a^{\frac{p-1}{2} } \pmod{p}$ (tiêu chuẩn Euler).
- $\left(\dfrac{a}{p}\right) = (-1)^N$, với $N$ là số các đồng dư $(\bmod\ p) > \dfrac{p}{2}$ trong tập $\dfrac{p-1}{2}$ số sau $\left\{ a\cdot 1,\ a\cdot 2,\ \ldots,\ a\cdot \dfrac{p-1}{2} \right\}$ (bổ đề Gauss).
- $\left(\dfrac{q}{p}\right) = \left(\dfrac{p}{q}\right)(-1)^{\frac{p-1}{2}\cdot\frac{q-1}{2} }$ với $p, q$ là các số nguyên tố lẻ và $(p, q) = 1$ (luật thuận nghịch bình phương).

Kế tiếp chúng ta chứng minh bổ đề sau:

**Bổ đề 2.** *Số tự nhiên bất kỳ $q$ được gọi là "có tính chất $a$" nếu $q = m^2 + an^2$. Với số nguyên tố $p$ "có tính chất $a$" (tức là $p = x^2 + ay^2$) là một ước số của $q$ thì $\dfrac{q}{p}$ cũng "có tính chất $a$" (tức là $\dfrac{q}{p} = u^2 + av^2$), ở đây $a, m, n, x, y, u, v \in \mathbb{N}$.*

*Chứng minh.* Ta có $p \mid q$ nên
$$p \mid (qy^2 - pn^2) = m^2 y^2 - x^2 n^2 = (my - xn)(my + xn).$$
Vậy có ít nhất một trong hai số $my - xn,\ my + xn$ chia hết cho $p$ $(2)$.

Mặt khác ta lại có:
$$qp = (m^2 + an^2)(x^2 + ay^2) = (mx + any)^2 + a(my - nx)^2 = (mx - any)^2 + a(my + nx)^2.$$
Từ $(2)$ chẳng hạn $(my - xn) \vdots p$, thay vào tích $qp$ thì ta cũng có $(mx + any) \vdots p$. Do đó:
$$\frac{q}{p} = \left(\frac{mx + any}{p}\right)^2 + a\left(\frac{my - nx}{p}\right)^2 = u^2 + av^2.$$
Chứng minh tương tự cho trường hợp $(my + xn) \vdots p$. Bổ đề được chứng minh.

---

### Chứng minh ba bài toán

Bây giờ chúng ta sẽ đi vào chứng minh ba bài toán nói trên mà không nhắc lại về tính biểu diễn duy nhất.

#### Bài toán 1
*Cho $p$ là số nguyên tố lẻ thì $p = x^2 + y^2 \Leftrightarrow p = 4k + 1$.*

*Chứng minh.* Ta có tập hợp các số nguyên tố lẻ gồm các dạng: $\{4k + 1,\ 4k + 3\}$.

- **Điều kiện cần ($\Rightarrow$).** Ta chứng minh với $(u, v) = 1$ thì $u^2 + v^2$ không có các ước số nguyên tố dạng $p = 4k + 3$ $(3)$. Giả sử ngược lại $(u^2 + v^2) \vdots p = 4k + 3 \Rightarrow (u, p) = 1,\ (v, p) = 1$, vì nếu chẳng hạn $(u, p) \neq 1$ thì $u \vdots p \Rightarrow v \vdots p \Rightarrow (u, v) \neq 1$ (mâu thuẫn với $(u, v) = 1$). Theo định lý nhỏ Fermat thì:
  $$u^{p-1} \equiv 1 \pmod{p}, \quad v^{p-1} \equiv 1 \pmod{p} \Rightarrow u^{p-1} + v^{p-1} \equiv 2 \pmod{p} \quad (*).$$
  Mặt khác $u^{p-1} + v^{p-1} = u^{4k+2} + v^{4k+2} \vdots (u^2 + v^2) \vdots p$, điều này mâu thuẫn với $(*)$. Vậy với $(u, v) = 1$ thì $u^2 + v^2$ không có các ước số nguyên tố dạng $p = 4k + 3$. Từ $p = x^2 + y^2$ suy ra $(x, y) = 1$. Theo $(3)$ thì $p$ có dạng $p = 4k + 1$.

- **Điều kiện đủ ($\Leftarrow$).** Nếu $p = 4k + 1$, với $y \in \mathbb{Z},\ (y, p) = 1$ theo ký hiệu Legendre ta có:
  $$\left(\frac{-y^2}{p}\right) = \left(\frac{-1}{p}\right) = (-1)^{\frac{p-1}{2} } = 1.$$
  Do đó $\exists x \in \mathbb{Z}$ để $x^2 \equiv -y^2 \pmod{p}$ (hiển nhiên $(x, p) = 1$) hay $p \mid (x^2 + y^2)$.
  Đặt $x \equiv x_1 \pmod{p},\ y \equiv y_1 \pmod{p}$ với $x_1, y_1 \in \{1, 2, \ldots, p - 1\}$ thì $p \mid (x_1^2 + y_1^2)$.
  Ta thực hiện đổi biến như sau: nếu có bất kỳ số nào trong hai số $x_1, y_1 \ge \dfrac{p+1}{2}$ thì ta thay bằng $x_2 = p - x_1,\ y_2 = p - y_1$, còn nếu $x_1, y_1 < \dfrac{p+1}{2}$ thì ta giữ nguyên $x_2 = x_1,\ y_2 = y_1$. Như vậy thì $p \mid (x_2^2 + y_2^2)$ với $x_2, y_2 \le \dfrac{p-1}{2} < \dfrac{p}{2}$, hay
  $$pr = x_2^2 + y_2^2 < \frac{p^2}{2} \quad \text{với } r \in \mathbb{N}^*,\ r < \frac{p}{2} < p.$$
  Đặt $(x_2, y_2) = t$ ($t \in \mathbb{N}^*,\ t < p$) thì $x_2 = tx_3,\ y_2 = ty_3,\ (x_3, y_3) = 1$. Vì $pr \vdots t^2$ mà $p$ nguyên tố và $t < p$ nên $r = t^2 r_0$. Cuối cùng ta có:
  $$pr_0 = x_3^2 + y_3^2 \quad \text{với } (x_3, y_3) = 1,\ 0 < r_0, x_3, y_3 < p \quad (4).$$
  Dễ thấy với $p = 5 = 1^2 + 2^2$ có "tính chất $1$" (Bổ đề 2 ứng với $a = 1$). Giả sử tồn tại $p = 4k + 1$ không biểu diễn được dưới dạng $x^2 + y^2$ (tức là $p$ không có "tính chất $1$"). Gọi $p_0$ là số bé nhất như thế. Thay vào $(4)$ ta có:
  $$p_0 r_0 = x_3^2 + y_3^2 \quad \text{với } r_0 < p_0.$$
  Theo $(3)$ thì $x_3^2 + y_3^2$ không có ước nguyên tố dạng $(4l + 3)$ dẫn tới $r_0$ cũng không có ước nguyên tố dạng $(4l + 3)$ hay $r_0$ chỉ có thể có các ước nguyên tố là $\{2 \text{ và dạng } (4l + 1)\}$. Vì $r_0 < p_0$ nên các ước nguyên tố dạng $(4l + 1)$ của $r_0$ đều có "tính chất $1$". Ngoài ra $2$ cũng là số nguyên tố có "tính chất $1$". Áp dụng Bổ đề 2 lần lượt cho các phân số có dạng $\dfrac{A}{B}$ với $A$ có "tính chất $1$", $B$ là các ước có thể có của $r_0$ và cuối cùng thì $p_0 = \dfrac{x_3^2 + y_3^2}{r_0}$ cũng có "tính chất $1$", mâu thuẫn với điều giả sử. Vậy ta có điều phải chứng minh.

#### Bài toán 2
*Cho $p$ là số nguyên tố lẻ thì $p = x^2 + 2y^2 \Leftrightarrow p = 8k + 1$ hoặc $p = 8k + 3$.*

*Chứng minh.* Tập các số nguyên tố lẻ gồm các dạng: $\{8k + 1,\ 8k + 3,\ 8k + 5,\ 8k + 7\}$.

- **Điều kiện cần ($\Rightarrow$).** Ta chứng minh nếu $(u, v) = 1$ thì $u^2 + 2v^2$ không có ước nguyên tố có dạng $p = 8k + 5$ hoặc $p = 8k + 7$ $(5)$. Giả sử ngược lại $(u^2 + 2v^2) \vdots p$ ($p$ có dạng $8k + 5$ hoặc $8k + 7$). Nếu $v \vdots p$ thì $u \vdots p$ suy ra $(u, v) \neq 1$, vì thế $(v, p) = 1$. Mặt khác theo ký hiệu Legendre ta lại có:
  $$\left(\frac{-2v^2}{p}\right) = \left(\frac{-2}{p}\right) = \left(\frac{-1}{p}\right)\left(\frac{2}{p}\right) = (-1)^{\frac{p-1}{2} }(-1)^{\frac{p^2-1}{8} } = -1,$$
  tức là không tồn tại $u^2$ để $(u^2 + 2v^2) \vdots p$. Mâu thuẫn này cho ta khẳng định. Vậy nếu $p = x^2 + 2y^2 \Rightarrow (x, y) = 1 \Rightarrow p = 8k + 1$ hoặc $p = 8k + 3$.

- **Điều kiện đủ ($\Leftarrow$).** Nếu $p = 8k + 1$ hoặc $p = 8k + 3$ với $y \in \mathbb{Z},\ (y, p) = 1$ theo ký hiệu Legendre ta có:
  $$\left(\frac{-2y^2}{p}\right) = \left(\frac{-2}{p}\right) = \left(\frac{-1}{p}\right)\left(\frac{2}{p}\right) = (-1)^{\frac{p-1}{2} }(-1)^{\frac{p^2-1}{8} } = 1.$$
  Do đó $\exists x \in \mathbb{Z}$ để $x^2 \equiv -2y^2 \pmod{p}$ (hiển nhiên $(x, p) = 1$) hay $p \mid (x^2 + 2y^2)$. Đặt $x \equiv x_1 \pmod{p},\ y \equiv y_1 \pmod{p}$ với $x_1, y_1 \in \{1, 2, \ldots, p - 1\}$ thì $p \mid (x_1^2 + 2y_1^2)$.
  Lặp lại các bước tương tự trong Bài toán 1 ta có:
  $$pr = x_2^2 + 2y_2^2 < \frac{3p^2}{4} \quad \text{với } r \in \mathbb{N}^*,\ r < \frac{3p}{4} < p.$$
  Và cuối cùng ta có:
  $$pr_0 = x_3^2 + 2y_3^2 \quad \text{với } (x_3, y_3) = 1,\ 0 < r_0, x_3, y_3 < p \quad (6).$$
  Ta thấy rằng $p = 3 = 8 \cdot 0 + 3 = 1^2 + 2 \cdot 1^2$ và $p = 17 = 8 \cdot 2 + 1 = 3^2 + 2 \cdot 2^2$ đều có "tính chất $2$" (Bổ đề 2 ứng với $a = 2$). Giả sử tồn tại $p = 8k + 1$ hoặc $p = 8k + 3$ không biểu diễn được dưới dạng $x^2 + 2y^2$ (tức là $p$ không có "tính chất $2$"). Gọi $p_0$ là số bé nhất như thế. Thay vào $(6)$ ta có $p_0 r_0 = x_3^2 + 2y_3^2$ với $r_0 < p_0$.
  Theo $(5)$ thì $x_3^2 + 2y_3^2$ không có ước nguyên tố dạng $8l + 5$ hoặc $8l + 7$ dẫn tới $r_0$ cũng không có ước nguyên tố dạng $8l + 5,\ 8l + 7$ hay $r_0$ chỉ có thể có các ước nguyên tố là $\{2 \text{ và dạng } 8l + 1,\ 8l + 3\}$. Vì $r_0 < p_0$ nên các ước nguyên tố dạng $8l + 1,\ 8l + 3$ của $r_0$ đều có "tính chất $2$". Ngoài ra $2$ cũng là số nguyên tố có "tính chất $2$". Áp dụng Bổ đề 2 lần lượt cho các ước có thể có của $r_0$ và cuối cùng thì $p_0 = \dfrac{x_3^2 + 2y_3^2}{r_0}$ cũng có "tính chất $2$", mâu thuẫn với điều giả sử. Vậy ta có điều phải chứng minh.

#### Bài toán 3
*Cho $p$ là số nguyên tố lẻ thì $p = x^2 + 3y^2 \Leftrightarrow p = 3$ hoặc $p = 3k + 1$.*

*Chứng minh.* Với $p = 3$ thì khá dễ dàng ta có $3 = 0^2 + 3 \cdot 1^2$. Với $p > 3$ thì tập các số nguyên tố lẻ gồm các dạng: $\{3k + 1,\ 3k + 2\}$.

- **Điều kiện cần ($\Rightarrow$).** Ta chứng minh nếu $(u, v) = 1$ thì $u^2 + 3v^2$ không có ước nguyên tố $p = 3k + 2$ $(7)$. Giả sử ngược lại $(u^2 + 3v^2) \vdots p$. Nếu $v \vdots p$ thì $u \vdots p \Rightarrow (u, v) \neq 1$, vì thế $(v, p) = 1$. Mặt khác theo ký hiệu Legendre ta lại có:
  $$\left(\frac{-3v^2}{p}\right) = \left(\frac{-3}{p}\right) = \left(\frac{-1}{p}\right)\left(\frac{3}{p}\right) = \left(\frac{-1}{p}\right)\left(\frac{p}{3}\right)(-1)^{\frac{p-1}{2}\cdot\frac{3-1}{2} } = \left(\frac{2}{3}\right) = -1.$$
  Tức là không tồn tại $u^2$ để $(u^2 + 3v^2) \vdots p$. Mâu thuẫn này cho ta khẳng định. Vậy nếu $p = x^2 + 3y^2 \Rightarrow (x, y) = 1 \Rightarrow p = 3k + 1$.

- **Điều kiện đủ ($\Leftarrow$).** Nếu $p = 3k + 1$, với $y \in \mathbb{Z},\ (y, p) = 1$ theo ký hiệu Legendre ta có:
  $$\left(\frac{-3y^2}{p}\right) = \left(\frac{-3}{p}\right) = \left(\frac{-1}{p}\right)\left(\frac{3}{p}\right) = \left(\frac{-1}{p}\right)\left(\frac{p}{3}\right)(-1)^{\frac{p-1}{2}\cdot\frac{3-1}{2} } = \left(\frac{1}{3}\right) = 1.$$
  Do đó $\exists x \in \mathbb{Z}$ để $x^2 \equiv -3y^2 \pmod{p}$ (hiển nhiên $(x, p) = 1$) hay $p \mid (x^2 + 3y^2)$. Đặt $x \equiv x_1 \pmod{p},\ y \equiv y_1 \pmod{p}$ với $x_1, y_1 \in \{1, 2, \ldots, p - 1\}$ thì $p \mid (x_1^2 + 3y_1^2)$.
  Lặp lại các bước tương tự trong Bài toán 1 ta có:
  $$pr = x_2^2 + 3y_2^2 < \frac{4p^2}{4} = p^2 \quad \text{với } r \in \mathbb{N}^*,\ r < p.$$
  Và cuối cùng ta có:
  $$pr_0 = x_3^2 + 3y_3^2 \quad \text{với } (x_3, y_3) = 1,\ 0 < r_0, x_3, y_3 < p \quad (8).$$
  Dễ thấy với $p = 7 = 2^2 + 3 \cdot 1^2$ có "tính chất $3$" (Bổ đề 2 ứng với $a = 3$). Giả sử tồn tại $p = 3k + 1$ không biểu diễn được dưới dạng $x^2 + 3y^2$ (tức là $p$ không có "tính chất $3$"). Gọi $p_0$ là số bé nhất như thế. Thay vào $(8)$ ta có $p_0 r_0 = x_3^2 + 3y_3^2$ với $r_0 < p_0$.
  Theo $(7)$ thì $x_3^2 + 3y_3^2$ không có ước nguyên tố dạng $(3l + 2)$ dẫn tới $r_0$ cũng không có ước nguyên tố dạng $(3l + 2)$, hay $r_0$ chỉ có thể có các ước nguyên tố là $\{3 \text{ và dạng } (3l + 1)\}$. Vì $r_0 < p_0$ nên các ước nguyên tố dạng $(3l + 1)$ của $r_0$ đều có "tính chất $3$". Ngoài ra $3$ cũng là số nguyên tố có "tính chất $3$". Áp dụng Bổ đề 2 lần lượt cho các ước có thể có của $r_0$ và cuối cùng thì $p_0 = \dfrac{x_3^2 + 3y_3^2}{r_0}$ cũng có "tính chất $3$", mâu thuẫn với điều giả sử. Vậy ta có điều phải chứng minh.
