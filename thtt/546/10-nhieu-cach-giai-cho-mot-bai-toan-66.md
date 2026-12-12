---
layout: thtt_article
title: "Nhiều cách giải cho một bài toán (Bài toán 66 – Đề bài toán 67/68)"
slug: "nhieu-cach-giai-cho-mot-bai-toan-66"
section: "Nhiều cách giải cho một bài toán"
author: "Dương Văn Sơn, Lê Mai, Trần Đức Phương"
issue: 546
month: 12
year: 2022
magazine_pages: "44–45"
pages: "44–45"
lang: vi
permalink: /thtt/546/nhieu-cach-giai-cho-mot-bai-toan-66/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/546/photos/sec-nhieu-cach-giai.webp' | relative_url }}" alt="Nhiều cách giải cho một bài toán">
</figure>

## Giải bài toán kỳ trước (IMO 2006)

**Bài toán (IMO 2006).** Xác định số thực nhỏ nhất $M$ sao cho bất đẳng thức
$$\lvert ab(a^2 - b^2) + bc(b^2 - c^2) + ca(c^2 - a^2)\rvert \le M(a^2 + b^2 + c^2)^2 \quad (1)$$
được thỏa mãn với mọi số thực $a, b, c$.

### Lời giải

- Nếu $a^2 + b^2 + c^2 = 0$ hay $a = b = c = 0$ thì $(1)$ luôn đúng với $M$ là số thực tùy ý.
- Nếu $a^2 + b^2 + c^2 \ne 0$ thì
$$(1) \iff \dfrac{\lvert(a - b)(b - c)(c - a)(a + b + c)\rvert}{(a^2 + b^2 + c^2)^2} \le M \quad (2).$$

#### Cách 1

Gọi vế trái của bất đẳng thức $(2)$ là $f(a, b, c)$. Vì $f(a, b, c) = f(-a, -b, -c)$; $a^2 + b^2 + c^2 = (-a)^2 + (-b)^2 + (-c)^2$ và vai trò của $a, b, c$ bình đẳng nên số thực $M$ cần tìm là số thực nhỏ nhất sao cho $(2)$ đúng với mọi số thực $a, b, c$ thỏa mãn $a^2 + b^2 + c^2 \ne 0$; $a + b + c \ge 0$ và $a \ge b \ge c$ *(điều kiện $(*)$)*.

Với mọi số thực $a, b, c$ thỏa mãn điều kiện $(*)$ ta có:
$$\lvert(a - b)(b - c)(c - a)(a + b + c)\rvert = (a - b)(b - c)(a - c)(a + b + c) \quad (3).$$

Áp dụng bất đẳng thức Cauchy, ta có:
$$\sqrt{2}(a - b)\sqrt{2}(b - c)\dfrac{\sqrt{2}}{2}(a - c)(a + b + c) \le \left[\dfrac{\sqrt{2}(a - b) + \sqrt{2}(b - c) + \dfrac{\sqrt{2}}{2}(a - c) + (a + b + c)}{4}\right]^4$$
$$\implies (a - b)(b - c)(a - c)(a + b + c) \le \dfrac{\sqrt{2}}{8192}\big[(2 + 3\sqrt{2})a + 2b + (2 - 3\sqrt{2})c\big]^4 \quad (4).$$

Áp dụng bất đẳng thức Bunyakovsky, ta có:
$$\big[(2 + 3\sqrt{2})a + 2b + (2 - 3\sqrt{2})c\big]^2 \le \big[(2 + 3\sqrt{2})^2 + 4 + (2 - 3\sqrt{2})^2\big](a^2 + b^2 + c^2) = 48(a^2 + b^2 + c^2) \quad (5).$$

Từ $(4)$ và $(5)$ suy ra:
$$(a - b)(b - c)(a - c)(a + b + c) \le \dfrac{9\sqrt{2}}{32}(a^2 + b^2 + c^2)^2 \quad (6).$$

Từ $(3)$ và $(6)$ suy ra $f(a, b, c) \le \dfrac{9\sqrt{2}}{32}$ với mọi $a, b, c$ thỏa mãn $(*)$. Dấu bằng xảy ra chẳng hạn khi $a = 2 + 3\sqrt{2},\; b = 2,\; c = 2 - 3\sqrt{2}$. Do đó $M = \dfrac{9\sqrt{2}}{32}$.

#### Cách 2

Lập luận như phần đầu cách 1, với mọi $a, b, c$ thỏa mãn $(*)$ ta có:
$$(a - b)(b - c) \le \left(\dfrac{a - b + b - c}{2}\right)^2 = \dfrac{(a - c)^2}{4} \implies (a - b)^2(b - c)^2(a - c)^2 \le \dfrac{(a - c)^6}{16} \quad (7).$$

Mà $3(a - c)^2 = 2(a - c)^2 + (a - b + b - c)^2 \le 2(a - b)^2 + 2(b - c)^2 + 2(c - a)^2$, nên
$$(a - c)^2 \le \dfrac{4}{3}(a^2 + b^2 + c^2 - ab - bc - ca) \quad (8).$$

Từ $(7)$ và $(8)$ suy ra:
$$(a - b)^2(b - c)^2(a - c)^2 \le \dfrac{4}{27}(a^2 + b^2 + c^2 - ab - bc - ca)^3 \quad (9).$$

Áp dụng bất đẳng thức Cauchy ta có:
$$\left[\dfrac{2}{3}(a^2 + b^2 + c^2 - ab - bc - ca)\right]^3 (a^2 + b^2 + c^2 + 2ab + 2bc + 2ca) \le \left[\dfrac{3(a^2 + b^2 + c^2)}{4}\right]^4$$
$$\implies (a^2 + b^2 + c^2 - ab - bc - ca)^3(a + b + c)^2 \le \dfrac{2187}{2048}(a^2 + b^2 + c^2)^4 \quad (10).$$

Từ $(9)$ và $(10)$ suy ra:
$$(a - b)^2(b - c)^2(c - a)^2(a + b + c)^2 \le \dfrac{81}{512}(a^2 + b^2 + c^2)^4 \implies f(a, b, c) \le \dfrac{9\sqrt{2}}{32}.$$

Dấu bằng xảy ra chẳng hạn khi $a = 2 + 3\sqrt{2},\; b = 2,\; c = 2 - 3\sqrt{2}$. Vậy $M = \dfrac{9\sqrt{2}}{32}$.

#### Cách 3

Chuẩn hóa $a^2 + b^2 + c^2 = 1$ và giả sử $a \ge b \ge c$. Đặt $x = a - b,\; y = b - c$ ($x, y \ge 0$). Ta có:
$$P = (a - b)(b - c)(a - c)\sqrt{(a + b + c)^2} = xy(x + y)\sqrt{3 - x^2 - y^2 - (x + y)^2} \quad (11).$$

Mà $xy \le \dfrac{(x + y)^2}{4}$ và $x^2 + y^2 \ge \dfrac{(x + y)^2}{2}$ $(12)$, nên từ $(11)$ và $(12)$ suy ra:
$$P \le \dfrac{\sqrt{6}}{8}(x + y)^3\sqrt{2 - (x + y)^2} \quad (13).$$

Đặt $t = x + y \in [0; \sqrt{2}]$, từ $(13)$ suy ra $P \le \dfrac{\sqrt{6}}{8} t^3\sqrt{2 - t^2}$ $(14)$. Xét $f(t) = t^3\sqrt{2 - t^2}$ trên $[0; \sqrt{2}]$, ta có $f'(t) = \dfrac{2t^2(3 - 2t^2)}{\sqrt{2 - t^2}}$; $f'(t) = 0 \iff t = \dfrac{\sqrt{6}}{2}$. Suy ra $\max_{t \in [0; \sqrt{2}]} f(t) = f\!\left(\dfrac{\sqrt{6}}{2}\right) = \dfrac{3\sqrt{3}}{4}$ $(15)$.

Từ $(14)$ và $(15)$ suy ra $P \le \dfrac{9\sqrt{2}}{32}$, đạt được chẳng hạn khi $a = \dfrac{2\sqrt{3} + 3\sqrt{6}}{12},\; b = \dfrac{\sqrt{3}}{6},\; c = \dfrac{2\sqrt{3} - 3\sqrt{6}}{12}$. Vậy $M = \dfrac{9\sqrt{2}}{32}$.

*Bình luận.* Lời giải theo cách 3 tự nhiên hơn cách 1 và cách 2. — *Dương Văn Sơn (GV THPT Kim Liên, Nam Đàn, Nghệ An)*

*Nhận xét.* Hoan nghênh các bạn Đào Văn Nam (Hà Nội), Trần Thị Thanh Thư (Thừa Thiên Huế), Nguyễn Hùng Cường (Bình Định), Trương Quang An (Quảng Ngãi) gửi lời giải hay. — *Lê Mai (Hà Nội)*

## Đề bài kỳ mới

**Bài toán 67** *(bài tập đề nghị mới, hạn gửi lời giải trước ngày 31/1/2023)*. Giải phương trình
$$x + \dfrac{x}{\sqrt{x^2 - 1}} = 2\sqrt{2}.$$

*Trần Đức Phương (GV THPT Giao Thủy, Nam Định)*
