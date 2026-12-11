---
layout: thtt_article
title: "Tìm giá trị lớn nhất của biểu thức các số nguyên"
slug: "02-tim-gia-tri-lon-nhat-cua-bieu-thuc-cac-so-nguyen"
section: "Dành cho Trung học cơ sở"
author: "Trần Hữu Tháp – Nguyễn Ngọc Khoa (Quảng Ngãi)"
issue: 266
month: "08"
year: 1999
magazine_pages: "2–3"
pages: "2–3"
lang: vi
permalink: /thtt/266/02-tim-gia-tri-lon-nhat-cua-bieu-thuc-cac-so-nguyen/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/266/photos/banner-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho các bạn Trung học cơ sở">
</figure>

## Bài toán 1

Cho $k \in \mathbb{N}$, $k \ge 2$, $x, y \in \mathbb{N}^*$ thỏa mãn $x + y = k$. Tính giá trị lớn nhất của tích $xy$, viết tắt là $\operatorname{GTLN}(xy)$.

**Giải.**

*Cách 1.* Nếu $k$ chẵn, dùng bất đẳng thức Côsi ta có ngay
$$xy \le \left(\frac{x+y}{2}\right)^2 = \left(\frac{k}{2}\right)^2,$$
lúc đó $\operatorname{GTLN}(xy) = \dfrac{k^2}{4}$ khi $x = y = \dfrac{k}{2}$.

Trường hợp tổng quát có thể giả sử $x \ge y \implies y \le \dfrac{k}{2} \implies y \le \left[\dfrac{k}{2}\right]$ (kí hiệu $[x]$ chỉ phần nguyên của $x$), thì
$$xy = (k - y)y = -y^2 + ky \le -\left[\frac{k}{2}\right]^2 + k\left[\frac{k}{2}\right]$$
(do $f(t) = -t^2 + kt$ đồng biến trên $\left(-\infty, \dfrac{k}{2}\right)$).

Suy ra $\operatorname{GTLN}(xy) = \left[\dfrac{k}{2}\right]\left(k - \left[\dfrac{k}{2}\right]\right)$ khi $x_0 = k - \left[\dfrac{k}{2}\right]$, $y_0 = \left[\dfrac{k}{2}\right]$.

Dù $k$ chẵn hay lẻ ta đều có $x_0 - y_0 \le 1$, điều này gợi ý cách chứng minh sau:

*Cách 2.* Không giảm tính tổng quát, giả sử $x \ge y$. Do $x, y$ chỉ nhận hữu hạn giá trị, nên $xy$ đạt được giá trị lớn nhất tại $x = x_0$, $y = y_0$. Giả sử $x_0 - y_0 > 1$. Ta có bộ hai số nguyên dương $(x_0 - 1, y_0 + 1)$ thỏa mãn $x_0 - 1 \ge y_0 + 1$ và $(x_0 - 1) + (y_0 + 1) = k$, nhưng:
$$(x_0 - 1)(y_0 + 1) = x_0 y_0 + (x_0 - y_0) - 1 > x_0 y_0 \implies \text{mâu thuẫn.}$$
Vậy phải có $x_0 - y_0 \le 1$. Xét hai trường hợp $x_0 - y_0 = 0$, $x_0 - y_0 = 1$ ta nhận được kết quả trên.

## Bài toán 2

Cho $k \in \mathbb{N}$, $k \ge 3$; $x, y, z \in \mathbb{N}^*$ thỏa mãn $x + y + z = k$ $(*)$. Tính $\operatorname{GTLN}(xyz)$.

**Giải.** Nếu $k \vdots 3$, dùng bất đẳng thức Côsi ta có ngay
$$xyz \le \left(\frac{x+y+z}{3}\right)^3 = \left(\frac{k}{3}\right)^3 \quad \text{khi } x = y = z = \frac{k}{3}.$$

Với $k$ bất kì, phương pháp khảo sát hàm bậc $2$ để giải bài toán 2 không còn hiệu quả nữa, như vậy để giải được bài toán 2, ta phải tìm một "kĩ thuật" khác, một phương pháp khác.

Cách giải thứ 2 của bài toán 1 gợi ý giải bài toán 2 như sau:

Không giảm tính tổng quát, giả sử $x \ge y \ge z$ $(**)$.

Do $x, y, z$ nhận hữu hạn giá trị nên $xyz$ đạt được giá trị lớn nhất tại $x = x_0, y = y_0, z = z_0$.

Giả sử $x_0 - z_0 > 1$. Xét các trường hợp xảy ra:

a) $x_0 = y_0 > z_0 + 1$. Bộ ba số nguyên dương $(x_0, y_0 - 1, z_0 + 1)$ thỏa mãn điều kiện $(*)$ và $(**)$, nhưng:
$$x_0(y_0 - 1)(z_0 + 1) = x_0 y_0 z_0 + x_0(y_0 - z_0 - 1) > x_0 y_0 z_0 \implies \text{mâu thuẫn.}$$

b) $x_0 > y_0 > z_0$. Bộ ba số nguyên dương $(x_0 - 1, y_0, z_0 + 1)$ thỏa mãn điều kiện $(*)$ và $(**)$, nhưng:
$$(x_0 - 1)y_0(z_0 + 1) = x_0 y_0 z_0 + y_0(x_0 - z_0 - 1) > x_0 y_0 z_0 \implies \text{mâu thuẫn.}$$

c) $x_0 - 1 > y_0 = z_0$. Bộ ba số nguyên dương $(x_0 - 1, y_0 + 1, z_0)$ thỏa mãn điều kiện $(*)$ và $(**)$, nhưng:
$$(x_0 - 1)(y_0 + 1)z_0 = x_0 y_0 z_0 + z_0(x_0 - y_0 - 1) > x_0 y_0 z_0 \implies \text{mâu thuẫn.}$$

Từ (a), (b), (c) chỉ có thể: $x_0 - z_0 \le 1 \implies$ xảy ra hai trường hợp:

- a) $x_0 - z_0 = 0 \implies x_0 = y_0 = z_0 = \dfrac{k}{3}$, xảy ra $\iff k \equiv 0 \pmod{3}$.
- b) $x_0 - z_0 = 1$: xảy ra hai trường hợp:
  - $x_0 = y_0 + 1 = z_0 + 1 \implies x_0 = \dfrac{k+2}{3},\; y_0 = z_0 = \dfrac{k-1}{3}$, xảy ra $\iff k \equiv 1 \pmod{3}$.
  - $x_0 = y_0 = z_0 + 1 \implies x_0 = y_0 = \dfrac{k+1}{3},\; z_0 = \dfrac{k-2}{3}$, xảy ra $\iff k \equiv 2 \pmod{3}$.

**Kết luận:**

1. $k \equiv 0 \pmod{3}$: $\operatorname{GTLN}(xyz) = \left(\dfrac{k}{3}\right)^3$.
2. $k \equiv 1 \pmod{3}$: $\operatorname{GTLN}(xyz) = \left(\dfrac{k+2}{3}\right)\left(\dfrac{k-1}{3}\right)^2$.
3. $k \equiv 2 \pmod{3}$: $\operatorname{GTLN}(xyz) = \left(\dfrac{k+1}{3}\right)^2\left(\dfrac{k-2}{3}\right)$.

Ta đã giải các bài toán 1, 2 theo các bước sau:

- Tìm GTLN của biểu thức khi coi các biến là số thực, ở đây có thể sử dụng các BĐT.
- Dự đoán giá trị nguyên của các biến để biểu thức đạt GTLN.
- Chứng minh các giá trị đã dự đoán trên là đúng, ở đây có thể dùng phương pháp chứng minh phản chứng và phương pháp so sánh giá trị biểu thức khi cho các biến tăng hoặc giảm $1$ đơn vị.

## Bài toán 3

Cho $k \in \mathbb{N}$, $k \ge 3$; $x, y, z \in \mathbb{N}^*$ thỏa mãn $x + y + z = k$. Tính $\operatorname{GTLN}(xy + xz + yz)$.

**Hướng dẫn giải.** Sử dụng bất đẳng thức $3(xy + yz + zx) \le (x + y + z)^2$.

## Bài toán 4

Cho $k \in \mathbb{N}$, $k \ge 3$; $x, y, z \in \mathbb{N}^*$ thỏa mãn $x + y + z = k$. Tính $\operatorname{GTLN}(xy + 2xz + 3yz)$.

**Hướng dẫn giải.** Khác với các bài toán 1, 2, 3, trong bài toán 4 vai trò $x, y, z$ đã không còn "bình đẳng". Đặt $A(x, y, z) = xy + 2xz + 3yz$. Nhận xét rằng: nếu $x > 1$, khi $x$ giảm $1$ đơn vị và $y$ hoặc $z$ tăng $1$ đơn vị, dùng phương pháp so sánh ta có hoặc $A(x - 1, y + 1, z)$ hoặc $A(x - 1, y, z + 1)$ đều lớn hơn $A(x, y, z)$, điều này cho phép ta dự đoán $A$ đạt giá trị lớn nhất khi $x = 1$. Ta chứng minh bằng phương pháp phản chứng như sau:

Do $x, y, z$ nhận hữu hạn giá trị, nên $A$ đạt GTLN tại $x = x_0, y = y_0, z = z_0$. Giả sử $x_0 > 1$. Xét hai trường hợp xảy ra:

a) $z_0 \ge y_0$. Ta có bộ ba số nguyên dương $(x_0 - 1, y_0 + 1, z_0)$ thỏa mãn $(x_0 - 1) + (y_0 + 1) + z_0 = k$, nhưng:
$$(x_0 - 1)(y_0 + 1) + 2(x_0 - 1)z_0 + 3(y_0 + 1)z_0 = x_0 y_0 + 2x_0 z_0 + 3y_0 z_0 + (z_0 - y_0) + (x_0 - 1) > x_0 y_0 + 2x_0 z_0 + 3y_0 z_0 \implies \text{mâu thuẫn.}$$

b) $y_0 \ge z_0$. Ta có bộ ba số nguyên dương $(x_0 - 1, y_0, z_0 + 1)$ thỏa mãn $(x_0 - 1) + y_0 + (z_0 + 1) = k$, nhưng:
$$(x_0 - 1)y_0 + 2(x_0 - 1)(z_0 + 1) + 3y_0(z_0 + 1) = x_0 y_0 + 2x_0 z_0 + 3y_0 z_0 + 2(y_0 - z_0) + 2(x_0 - 1) > x_0 y_0 + 2x_0 z_0 + 3y_0 z_0 \implies \text{mâu thuẫn.}$$

Vậy $x_0 = 1$. Dùng phương pháp so sánh để xét tiếp $A(1, y, z)$.

## Bài toán 5

Cho $k \in \mathbb{N}^*$, $k \ge 6$, $x, y, z \in \mathbb{N}^*$. Tính $\operatorname{GTLN}\big((x + y + z)(y + 2z) + (y + z)z\big)$ với $x + y + z = k$.

**Hướng dẫn giải.** Do $x, y, z$ nhận hữu hạn giá trị nên $(x + y + z)(y + 2z) + (y + z)z$ đạt giá trị lớn nhất tại $x = x_0, y = y_0, z = z_0$.

Giả sử $x_0 > 1$ và $y_0 > 1$, chọn bộ ba số nguyên dương $(x_0 - 1, y_0 - 1, z_0 + 1)$ để dẫn đến mâu thuẫn. Vậy $x_0 = 1$, hoặc $y_0 = 1$. Xét hai trường hợp để tìm GTLN.

Cuối cùng, xin bạn giúp chúng tôi giải quyết một số vấn đề sau: hoàn chỉnh tất cả các bài giải, tìm lời giải hay hơn, đẹp hơn, tổng quát hóa các bài toán trên.
