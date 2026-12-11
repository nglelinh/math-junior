---
layout: thtt_article
title: "Giải đáp Đố vui ngày hè 2016 (Đợt 1)"
slug: "02-giai-dap-do-vui-ngay-he-2016-dot-1"
section: "Giải trí toán học"
author: "Đan Quỳnh, An Minh & Như Hoàng (Hà Nội)"
issue: 471
month: 9
year: 2016
magazine_pages: "5–6"
lang: vi
permalink: /thtt/471/02-giai-dap-do-vui-ngay-he-2016-dot-1/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/471/photos/sec-giai-dap-do-vui.webp' | relative_url }}" alt="Giải đáp Đố vui ngày hè 2016 — Đợt 1">
</figure>

## Bài 1. Tìm đẳng thức

Bạn *Mùi* đến chơi nhà bạn *Thân*, thấy trên bàn có dòng chữ:
$$\overline{ab}.\overline{aac} = \overline{ac}.\overline{adb} = \overline{ad}.\overline{acd} = \overline{ae}.\overline{aee} = x.$$
Bạn *Mùi* thắc mắc thì bạn *Thân* trả lời: Bạn hãy thay $a, b, c, d, e$ bởi các chữ số khác nhau trong hệ thập phân để có đẳng thức đúng. Bạn có thể tìm được các đẳng thức số đó không?

**Lời giải.** Từ giả thiết $\overline{ad}.\overline{acd} = \overline{ae}.\overline{aee}$ ta có
$$(10a + d)(100a + 10c + d) = (10a + e)(100a + 10e + e),$$
hay là
$$100ac + 110ad + 10cd + d^2 = 210ae + 11e^2. \quad (1)$$
Từ đó và $\overline{ab}.\overline{aac} = \overline{ae}.\overline{aee}$ suy ra $d^2$, $e^2$ và tích $bc$ có cùng số dư $r$ ($0 \le r \le 9$) khi chia cho $10$, mà $d, e$ phân biệt nên $r \ne 0$ và $r \ne 5$. Do đó $(d, e)$ có thể là $(1, 9)$, $(9, 1)$, $(2, 8)$, $(8, 2)$, $(3, 7)$, $(7, 3)$, $(4, 6)$, $(6, 4)$. Xét các trường hợp sau:

- Nếu $(d, e)$ là $(1, 9)$ thì từ $(1)$ có $100ac + 110a + 10c + 1 = 1890a + 891$, nhưng đẳng thức này có vế trái nhỏ hơn vế phải. Nếu $(d, e)$ là $(2, 8)$, hoặc $(3, 7)$ hoặc $(7, 3)$ thì xét tương tự trên đẳng thức $(1)$ có vế trái nhỏ hơn vế phải.
- Nếu $(d, e)$ là $(9, 1)$ hoặc $(8, 2)$ hoặc $(7, 3)$ thì xét tương tự trên đẳng thức $(1)$ có vế trái lớn hơn vế phải.
- Nếu $(d, e)$ là $(4, 6)$ thì từ $(1)$ có
$$100ac + 40c = 820a + 380. \quad (2)$$
Do tích $bc$ có tận cùng là $6$ nên $(c, b)$ có thể là $(2, 3)$ hoặc $(3, 2)$ hoặc $(2, 8)$ hoặc $(8, 2)$ hoặc $(7, 8)$ hoặc $(8, 7)$. Thay lần lượt $c$ bằng $2, 3, 7, 8$ vào đẳng thức $(2)$ đều thấy vế trái nhỏ hơn vế phải.
- Nếu $(d, e)$ là $(6, 4)$ thì từ $(1)$ có
$$100ac + 60c = 180a + 140. \quad (3)$$
Do tích $bc$ có tận cùng là $6$ nên $(c, b)$ có thể $(2, 3)$ hoặc $(3, 2)$ hoặc $(2, 8)$ hoặc $(8, 2)$ hoặc $(7, 8)$ hoặc $(8, 7)$. Thay lần lượt $c$ bằng $3, 7, 8$ vào đẳng thức $(2)$ đều thấy vế trái lớn hơn vế phải, còn từ đẳng thức $(2)$ với $c = 2$ thì $a = 1$, dẫn đến $b = 8$ thỏa mãn giả thiết.

Vậy bài toán chỉ có một nghiệm là:
$$18 \cdot 112 = 12 \cdot 168 = 16 \cdot 126 = 14 \cdot 144 = 2016.$$

*ĐAN QUỲNH (Hà Nội)*

---

## Bài 2. Quân mã đi trên bàn cờ

Trên một bàn cờ hình chữ nhật kích thước $6 \times 8$ ô vuông có một quân mã đứng ở ô có dấu `*` như Hình 1. Quân mã đi theo quy tắc: Từ ô $A$ đến ô $B$ của hình chữ nhật kích thước $2 \times 3$ ô vuông theo hướng tùy ý (Hình 2). Bạn hãy chỉ ra đường đi của quân mã qua tất cả các ô còn lại của bàn cờ, mỗi ô đúng một lần.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/471/figures/fig-02-h1.svg' | relative_url }}" alt="Hình 1: Bàn cờ 6x8 với ô xuất phát *">
  <figcaption>Hình 1</figcaption>
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/471/figures/fig-02-h2.svg' | relative_url }}" alt="Hình 2: Quy tắc bước đi quân mã trên hình chữ nhật 2x3">
  <figcaption>Hình 2</figcaption>
</figure>

**Lời giải.** Bài toán có nhiều cách giải. Dưới đây chỉ ra ba đường đi của quân mã, các bước đi được đánh số thứ tự từ $1$ đến $47$ trên bàn cờ. Đường đi thứ nhất (Hình 3) khép kín (theo nghĩa đi tiếp một bước nữa thì về ô xuất phát), các đường đi thứ hai, thứ ba (Hình 4, 5) không khép kín.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/471/figures/fig-02-h3.svg' | relative_url }}" alt="Hình 3: Đường đi khép kín của quân mã trên bàn cờ 6x8">
  <figcaption>Hình 3</figcaption>
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/471/figures/fig-02-h4.svg' | relative_url }}" alt="Hình 4: Đường đi thứ hai của quân mã trên bàn cờ 6x8">
  <figcaption>Hình 4</figcaption>
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/471/figures/fig-02-h5.svg' | relative_url }}" alt="Hình 5: Đường đi thứ ba của quân mã trên bàn cờ 6x8">
  <figcaption>Hình 5</figcaption>
</figure>

*AN MINH (Hà Nội)*

---

## Bài 3. Số nào?

Tìm số nguyên dương nhỏ nhất được bắt đầu bởi chữ số $1$ biết rằng nếu ta chuyển chữ số $1$ đến vị trí cuối thì ta được số mới bằng ba lần số ban đầu. Hãy tìm tất cả các số có tính chất này.

**Lời giải.** Gọi số nguyên cần tìm là $\overline{1X}$, trong đó $X$ có $k$ chữ số. Khi đó $\overline{1X} = 10^k + X$.

Từ giả thiết ta có:
$$\overline{X1} = 3 \cdot \overline{1X} \iff 10X + 1 = 3(10^k + X) \iff X = \frac{3 \cdot 10^k - 1}{7}.$$
Để tìm $X$, ta thực hiện phép chia $3 \cdot 10^k$ cho $7$ cho đến khi có số dư là $1$:
$$3\underbrace{000\dots 0}_{k\text{ lần}} : 7 = 42857 \text{ (dư } 1\text{)}.$$
Vậy số nhỏ nhất có thể có của $X$ là $42857$ và số nguyên dương nhỏ nhất cần tìm là $142857$.

Sau chữ số đầu là $1$ có được, ta thực hiện phép chia cho đến số $1$ kế tiếp và cứ thế tiếp tục, ta sẽ được số có dạng:
$$\underbrace{142857142857\dots 142857}_{n\text{ lần}}.$$
Những số có tính chất này thỏa mãn bài toán.

*NHƯ HOÀNG (Hà Nội)*
