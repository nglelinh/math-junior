---
layout: thtt_article
title: "Giải toán cực trị đại số với các biến có điều kiện"
slug: "02-giai-toan-cuc-tri-dai-so-voi-cac-bien-co-dieu-kien"
section: "Dành cho Trung học cơ sở"
author: "Nguyễn Ngọc Khoa (GV trường THPT Huỳnh Thúc Kháng, Sơn Tịnh, Quảng Ngãi)"
issue: 285
month: "03"
year: 2001
magazine_pages: "2–3"
pages: "2–3"
lang: vi
permalink: /thtt/285/02-giai-toan-cuc-tri-dai-so-voi-cac-bien-co-dieu-kien/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/285/photos/banner-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho các bạn Trung học cơ sở">
</figure>

Chúng ta đã quen biết bài toán tìm cực trị của hai biến mà các biến có một điều kiện ràng buộc:

**Bài toán 1.** *Tìm giá trị lớn nhất (GTLN) của tích $xy$ với $x, y$ là các số dương thỏa mãn điều kiện $x + y = s$, trong đó $s$ là số dương cho trước.*

Việc đưa ra nhiều cách giải bài này sẽ có ích.

**Cách 1.** Áp dụng trực tiếp bất đẳng thức (BĐT) Côsi:
$$xy \le \left(\frac{x+y}{2}\right)^2 = \left(\frac{s}{2}\right)^2 = \frac{s^2}{4}.$$
Vậy $\text{GTLN}(xy) = \dfrac{s^2}{4}$.

**Cách 2.** Đưa về xét cực trị của hàm một biến:
$$xy = x(s-x) = sx - x^2 = \frac{s^2}{4} - \left(x^2 - sx + \frac{s^2}{4}\right) = \frac{s^2}{4} - \left(x - \frac{s}{2}\right)^2 \le \frac{s^2}{4}.$$
Vậy $\text{GTLN}(xy) = \dfrac{s^2}{4}$.

**Cách 3.** Sắp thứ tự giá trị các biến (theo điều kiện hoặc khi vai trò của chúng như nhau) và so sánh với giá trị không đổi xen giữa chúng.

Giả sử $x \le y$. Từ $x + y = s$ có $x \le \dfrac{s}{2} \le y$ nên:
$$\left(x - \frac{s}{2}\right)\left(y - \frac{s}{2}\right) \le 0 \iff xy \le \frac{s}{2}\left(x + y - \frac{s}{2}\right) \iff xy \le \frac{s^2}{4}.$$
Vậy $\text{GTLN}(xy) = \dfrac{s^2}{4}$.

Trong cả 3 cách giải trên tích $xy$ đạt giá trị lớn nhất khi và chỉ khi $x = y = \dfrac{s}{2}$.

Việc giải bài toán như trên sẽ khó khăn hơn khi các biến bị ràng buộc thêm một điều kiện nữa.

---

**Bài toán 2.** *Tìm giá trị lớn nhất của tích $xy$ với $x, y$ là các số dương thỏa mãn 2 điều kiện:*
1. $x + y = s$;
2. $y \ge a$,

*trong đó $s, a$ là những số dương cho trước và $a < s$.*

**Lời giải.**

- Nếu $a \le \dfrac{s}{2}$ thì theo cách giải bài toán 1 ta có $\text{GTLN}(x, y) = \dfrac{s^2}{4}$ khi $x = y = \dfrac{s}{2} \ge a$.
- Xét trường hợp $a > \dfrac{s}{2}$. Lúc này không thể sử dụng cách giải 1 của bài 1.

  Theo cách 2, đặt $y = a + t$ với $t \ge 0$. Từ đó:
  $$xy = (s - y)y = (s - a - t)(a + t) = -t(t + 2a - s) + a(s - a) \le a(s - a)$$
  vì $t \ge 0$, $t + 2a - s \ge 0$. Đẳng thức xảy ra khi $t = 0$, $y = a$ và $\text{GTLN}(xy) = a(s - a)$.

  Theo cách 3 ta thấy $x < \dfrac{s}{2} < a \le y$ nên:
  $$(x - a)(y - a) \le 0 \iff xy \le a(x + y) - a^2 \iff xy \le as - a^2 = a(s - a).$$
  Đẳng thức xảy ra khi $y = a$ và $x = s - a$. Vậy $\text{GTLN}(xy) = a(s - a)$.

Trong bài toán 2 có thể thay điều kiện (2) bởi điều kiện $x \le b$ với $b < s$, lúc đó trong lời giải xét 2 trường hợp: $b \ge \dfrac{s}{2}$ và $b < \dfrac{s}{2}$ (chứng minh tương tự trên hoặc đặt $b = s - a$).

---

**Bài toán 3.** *Tìm giá trị lớn nhất của tích $xyz$ với $x, y, z$ là các số dương thỏa mãn các điều kiện:*
1. $x + y + z = s$;
2. $z \ge a$,

*trong đó $s, a$ là những số dương cho trước và $a < s$.*

**Lời giải.**

- Nếu $a \le \dfrac{s}{3}$ thì áp dụng BĐT Côsi ta có:
  $$xyz \le \left(\frac{x+y+z}{3}\right)^3 = \left(\frac{s}{3}\right)^3.$$
  Đẳng thức xảy ra khi và chỉ khi $x = y = z = \dfrac{s}{3}$, lúc đó $\text{GTLN}(xyz) = \left(\dfrac{s}{3}\right)^3$.
- Xét trường hợp $a > \dfrac{s}{3}$.

  Theo BĐT Côsi:
  $$xy \le \left(\frac{x+y}{2}\right)^2. \qquad (*)$$
  Ta có $x + y + a \le x + y + z = s < 3a \implies x + y < 2a \implies \dfrac{x+y}{2} < a$.

  Áp dụng cách giải 3 từ $\dfrac{x+y}{2} < a \le z$ có:
  $$\left(\frac{x+y}{2} - a\right)(z - a) \le 0 \iff \left(\frac{x+y}{2}\right)z \le a\left(\frac{x+y}{2} + z - a\right). \qquad (**)$$
  Từ $(*)$ và $(**)$ và sử dụng BĐT Côsi có:
  $$xyz \le \left(\frac{x+y}{2}\right)\left(\frac{x+y}{2}\right)z \le a\left(\frac{x+y}{2}\right)\left(\frac{x+y}{2} + z - a\right) \le a\left(\frac{\dfrac{x+y}{2} + \dfrac{x+y}{2} + z - a}{2}\right)^2 = a\left(\frac{s - a}{2}\right)^2.$$
  Đẳng thức xảy ra khi $z = a$ và $x = y = \dfrac{s - a}{2}$, lúc đó $\text{GTLN}(xyz) = a\left(\dfrac{s - a}{2}\right)^2$.

Kết quả của bài toán 3 có thể không xảy ra như trên nếu ta thêm điều kiện $x < \dfrac{s - a}{2} < y$.

---

**Bài toán 4.** *Phát biểu như bài toán 3 và thêm điều kiện:*
3. $y \ge b$ *với $b$ là số dương cho trước và $b \le a < s$.*

**Lời giải.**

- Nếu $b \le \dfrac{s - a}{2}$ thì giải như bài toán 3.
- Xét trường hợp $b > \dfrac{s - a}{2} \iff s < a + 2b$.

  Lúc đó $x = s - (y + z) < s - (a + b) < a + 2b - (a + b) = b$.

  Áp dụng cách giải 3 với $x < b \le y$, ta có:
  $$(x - b)(y - b) \le 0 \iff xy \le b(x + y - b). \qquad (***)$$
  Lại có $x + y - b = s - z - b < s - a - b < (a + 2b) - (a + b) = b \le a$.

  Từ $x + y - b < a \le z$ có:
  $$(x + y - b - a)(z - a) \le 0 \iff (x + y - b)z \le a(x + y - b + z - a) = a(s - a - b).$$
  Từ đó và $(***)$ suy ra:
  $$xyz \le b(x + y - b)z \le ba(s - a - b).$$
  Đẳng thức xảy ra khi $z = a$, $y = b$ và $x = s - a - b$, lúc đó $\text{GTLN}(xyz) = ab(s - a - b)$.

**Kết luận của bài toán 4:**

- Nếu $s \ge 3a \implies \text{GTLN}(xyz) = (s/3)^3$.
- Nếu $a + 2b \le s < 3a \implies \text{GTLN}(xyz) = a\left(\dfrac{s - a}{2}\right)^2$.
- Nếu $s < a + 2b \implies \text{GTLN}(xyz) = ab(s - a - b)$.

Bạn hãy phát biểu bài toán 4 khi thay điều kiện (2) và (3) bởi $z \le a$ và $y \le b$ với $a \le b < s$.

Như vậy từ một bài toán tìm cực trị đại số với các biến có 1 điều kiện ta đã đề xuất và giải bài toán cực trị đại số với các biến bị ràng buộc bởi nhiều điều kiện hơn.

## Mời các bạn tiếp tục giải các bài toán sau

1. Tìm giá trị lớn nhất của $xy + yz + zx$ trong bài toán 4.
2. Tìm giá trị lớn nhất của tích $xyzt$ với $x, y, z, t$ là các số dương thỏa mãn các điều kiện: $x + y + z + t = s$; $t \ge a$; $z \ge b$; $y \ge c$, trong đó $s, a, b, c$ là các số dương đã cho và $c < b < a < s$.
