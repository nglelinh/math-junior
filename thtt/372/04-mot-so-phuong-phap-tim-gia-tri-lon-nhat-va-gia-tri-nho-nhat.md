---
layout: thtt_article
title: "Một số phương pháp tìm giá trị lớn nhất và giá trị nhỏ nhất"
slug: "04-mot-so-phuong-phap-tim-gia-tri-lon-nhat-va-gia-tri-nho-nhat"
section: "Chuẩn bị cho kì thi tốt nghiệp THPT và thi vào Đại học"
author: "Đặng Thanh Hải (GV Học viện Phòng không – Không quân, Hà Tây)"
issue: 372
month: "06"
year: 2008
magazine_pages: "6–8"
pages: "6–8"
lang: vi
permalink: /thtt/372/04-mot-so-phuong-phap-tim-gia-tri-lon-nhat-va-gia-tri-nho-nhat/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/372/photos/banner-daihoc.webp' | relative_url }}" alt="Chuyên mục Chuẩn bị cho kì thi tốt nghiệp THPT và thi vào Đại học">
</figure>

Bài toán tìm giá trị lớn nhất (GTLN), giá trị nhỏ nhất (GTNN) của một biểu thức hoặc một hàm số là bài toán thường xuất hiện ở các câu IV, câu V trong các kì thi tuyển sinh vào Đại học và Cao đẳng hay các kì thi học sinh giỏi các cấp. Bài viết xin trình bày một số phương pháp cơ bản để giải các bài toán thuộc dạng này.

## Phương pháp 1. Ước lượng giá trị của biểu thức hoặc của hàm số

Phương pháp này chủ yếu sử dụng các bất đẳng thức quen thuộc (Cauchy, Bunyakovski, ...) hoặc các BĐT cơ bản để ước lượng giá trị của biểu thức hoặc của hàm số. Từ đó tìm điều kiện xảy ra dấu đẳng thức để suy ra GTLN, GTNN cần tìm.

### Thí dụ 1

*Cho $x, y, z$ là các số thực dương thay đổi và thỏa mãn điều kiện $xyz = 1$. Tìm giá trị nhỏ nhất của biểu thức*

$$P = \frac{x^2(y + z)}{y\sqrt{y} + 2z\sqrt{z}} + \frac{y^2(z + x)}{z\sqrt{z} + 2x\sqrt{x}} + \frac{z^2(x + y)}{x\sqrt{x} + 2y\sqrt{y}}.$$

**Lời giải.** Áp dụng BĐT Cauchy cho hai số dương, ta có $y + z \ge 2\sqrt{yz} = 2\sqrt{\dfrac{1}{x}}$. Từ đó

$$x^2(y + z) \ge 2x^2\sqrt{\frac{1}{x}} = 2x\sqrt{x}, \text{ suy ra } \frac{x^2(y + z)}{y\sqrt{y} + 2z\sqrt{z}} \ge \frac{2x\sqrt{x}}{y\sqrt{y} + 2z\sqrt{z}}.$$

Xét hai BĐT tương tự nữa, ta thu được

$$P \ge 2\left(\frac{x\sqrt{x}}{y\sqrt{y} + 2z\sqrt{z}} + \frac{y\sqrt{y}}{z\sqrt{z} + 2x\sqrt{x}} + \frac{z\sqrt{z}}{x\sqrt{x} + 2y\sqrt{y}}\right) \quad (1).$$

Đặt $a = x\sqrt{x}, b = y\sqrt{y}, c = z\sqrt{z}$; thì $a, b, c$ là các số dương và $abc = 1$. Ta có

$$(1) \Leftrightarrow P \ge 2\left(\frac{a}{b + 2c} + \frac{b}{c + 2a} + \frac{c}{a + 2b}\right) = 2S \quad (2).$$

Áp dụng BĐT Bunyakovski ta có

$$\bigl(a(b + 2c) + b(c + 2a) + c(a + 2b)\bigr)\left(\frac{a}{b + 2c} + \frac{b}{c + 2a} + \frac{c}{a + 2b}\right) \ge (a + b + c)^2.$$

Từ đó $S \ge \dfrac{(a + b + c)^2}{3(ab + bc + ca)} \ge 1 \quad (3)$.

Từ (2) suy ra $P \ge 2$. Vậy GTNN của $P$ là $2$, đạt được khi và chỉ khi $x = y = z = 1$. $\square$

### Thí dụ 2

*Cho $x, y, z$ là ba số thực dương thay đổi. Tìm giá trị nhỏ nhất của biểu thức*

$$Q = x\left(\frac{x}{2} + \frac{1}{yz}\right) + y\left(\frac{y}{2} + \frac{1}{zx}\right) + z\left(\frac{z}{2} + \frac{1}{xy}\right).$$

**Lời giải.** Ta có

$$Q = \frac{x^2}{2} + \frac{y^2}{2} + \frac{z^2}{2} + \frac{x^2 + y^2 + z^2}{xyz} \quad (1).$$

Dễ thấy $x^2 + y^2 + z^2 \ge xy + yz + zx \quad (2)$. Từ (1) và (2) ta thấy

$$Q \ge \left(\frac{x^2}{2} + \frac{1}{x}\right) + \left(\frac{y^2}{2} + \frac{1}{y}\right) + \left(\frac{z^2}{2} + \frac{1}{z}\right).$$

Áp dụng BĐT Cauchy cho ba số dương ta được

$$\frac{x^2}{2} + \frac{1}{x} = \frac{x^2}{2} + \frac{1}{2x} + \frac{1}{2x} \ge 3\sqrt[3]{\frac{x^2}{2}\cdot\frac{1}{2x}\cdot\frac{1}{2x}} = \frac{3}{2}.$$

Hoàn toàn tương tự ta thấy $Q \ge \dfrac{3}{2} + \dfrac{3}{2} + \dfrac{3}{2} = \dfrac{9}{2}$.

Vậy GTNN của $Q$ là $\dfrac{9}{2}$, đạt được khi và chỉ khi $x = y = z = 1$. $\square$

## Phương pháp 2. Xét chiều biến thiên của hàm số

Sử dụng công cụ đạo hàm, thiết lập bảng biến thiên của hàm số $y = f(x)$ trên tập xác định của nó, từ đó suy ra GTLN, GTNN của hàm số đó.

### Thí dụ 3

*Cho hai số thực $x, y$ khác $0$ thay đổi thỏa mãn điều kiện $(x + y)xy = x^2 + y^2 - xy$. Tìm giá trị lớn nhất của biểu thức $A = \dfrac{1}{x^3} + \dfrac{1}{y^3}$.*

**Lời giải.** Từ giả thiết có

$$A = \frac{(x + y)(x^2 - xy + y^2)}{x^3 y^3} = \left(\frac{x + y}{xy}\right)^2 = \left(\frac{1}{x} + \frac{1}{y}\right)^2.$$

Đặt $x = ty$, cũng từ giả thiết $(x + y)xy = x^2 + y^2 - xy$ suy ra $(t + 1)ty^3 = (t^2 - t + 1)y^2$.

Do đó $y = \dfrac{t^2 - t + 1}{t^2 + t}$; $x = ty = \dfrac{t^2 - t + 1}{t + 1}$.

Từ đó $A = \left(\dfrac{1}{x} + \dfrac{1}{y}\right)^2 = \left(\dfrac{t^2 + 2t + 1}{t^2 - t + 1}\right)^2$.

Xét hàm số $f(t) = \dfrac{t^2 + 2t + 1}{t^2 - t + 1}$ có $f'(t) = \dfrac{-3t^2 + 3}{(t^2 - t + 1)^2}$. Giải PT $f'(t) = 0$ ta được $t = \pm 1$.

Lại có $\displaystyle\lim_{t \to \infty} f(t) = \lim_{t \to \infty} \frac{t^2 + 2t + 1}{t^2 - t + 1} = 1$, từ đó ta có bảng biến thiên:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/372/figures/gtln-bbt-1.svg' | relative_url }}" alt="Bảng biến thiên hàm số f(t) ở Thí dụ 3">
</figure>

Từ bảng biến thiên, ta có GTLN của $A$ là $f^2(1) = 16$, đạt được khi và chỉ khi $x = y = \dfrac{1}{2}$. $\square$

### Thí dụ 4

*Cho $x, y$ là các số thực thay đổi. Tìm giá trị nhỏ nhất của biểu thức*

$$B = \sqrt{(x - 1)^2 + y^2} + \sqrt{(x + 1)^2 + y^2} + |y - 2|.$$

**Lời giải.** Trên mặt phẳng với hệ trục tọa độ $Oxy$, xét các điểm $M(-1 + x; -y)$; $N(1 + x; y)$.

Ta có $OM + ON \ge MN$, suy ra

$$\sqrt{(x - 1)^2 + y^2} + \sqrt{(x + 1)^2 + y^2} \ge \sqrt{4 + 4y^2} = 2\sqrt{1 + y^2} \quad (1).$$

Đẳng thức xảy ra khi và chỉ khi $x = 0$. Từ (1) ta có

$$B \ge 2\sqrt{1 + y^2} + |y - 2| \quad (2).$$

Xét hàm số $f(y) = 2\sqrt{1 + y^2} + |y - 2|$.

- Với $y \ge 2$, ta có $f(y) = 2\sqrt{1 + y^2} + y - 2$ là hàm số đồng biến.
- Với $y < 2$, ta có $f(y) = 2\sqrt{1 + y^2} + 2 - y$, $f'(y) = \dfrac{2y}{\sqrt{1 + y^2}} - 1$. Giải PT $f'(y) = 0$, ta được $y = \dfrac{1}{\sqrt{3}}$.

Lập bảng biến thiên của hàm số $f(y)$:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/372/figures/gtln-bbt-2.svg' | relative_url }}" alt="Bảng biến thiên hàm số f(y) ở Thí dụ 4">
</figure>

Từ bảng biến thiên hàm số, ta có $\min B = 2 + \sqrt{3} \Leftrightarrow (x; y) = \left(0; \dfrac{1}{\sqrt{3}}\right)$. $\square$

## Phương pháp 3. Tìm miền giá trị của hàm số

Cho hàm số $y = f(x)$ xác định trên tập $X \subseteq \mathbb{R}$. Để tìm GTLN, GTNN của hàm $y = f(x)$ ta tìm miền giá trị của $y$, tức là tìm điều kiện của tham số $y$ để phương trình $y = f(x)$ (ẩn $x$) có nghiệm trên tập $X$.

### Thí dụ 5

*Cho $x$ là số thực dương thay đổi. Tìm giá trị nhỏ nhất của hàm số*

$$y = x + \sqrt{x^2 + \frac{1}{x}} \quad (1).$$

**Lời giải.** Ta có

$$(1) \Leftrightarrow \sqrt{x^2 + \frac{1}{x}} = y - x \Leftrightarrow \begin{cases} y > x \\ \dfrac{1}{x} = y^2 - 2xy \end{cases} \Leftrightarrow \begin{cases} y > x \\ 2yx^2 - y^2 x + 1 = 0. \end{cases}$$

Để tìm tập giá trị của $y = x + \sqrt{x^2 + \dfrac{1}{x}}$, ta tìm tất cả các giá trị của $y$ sao cho PT (ẩn $x$):

$$2yx^2 - y^2 x + 1 = 0 \text{ có nghiệm thỏa mãn } 0 < x < y \quad (2).$$

Đặt $f(x) = 2yx^2 - y^2 x + 1$. Do $f(0) = 1 > 0$; $f(y) = y^3 + 1 > 0$; $y > 0$ nên

$$(2) \Leftrightarrow \begin{cases} \Delta \ge 0 \\ \dfrac{S}{2} < y \end{cases} \Leftrightarrow \begin{cases} y^4 - 8y \ge 0 \\ \dfrac{y^2}{4y} < y \end{cases} \Leftrightarrow y \ge 2.$$

Vậy tập giá trị của $y$ là $[2, +\infty)$. Từ đó GTNN của $y$ là $2$, đạt được khi và chỉ khi $x = \dfrac{1}{2}$.

### Thí dụ 6

*Xác định các số thực $a, b$ sao cho hàm số $y = \dfrac{ax + b}{x^2 + 1}$ có giá trị lớn nhất bằng $4$, và giá trị nhỏ nhất bằng $-1$.*

**Lời giải.** Hàm số có tập xác định là $\mathbb{R}$. Ta tìm tập giá trị của hàm $y$, nghĩa là tìm tất cả giá trị của tham số $y$ sao cho PT $\dfrac{ax + b}{x^2 + 1} = y$ (ẩn $x$) có nghiệm $x \in \mathbb{R}$ (1).

Ta có $(1) \Leftrightarrow yx^2 - ax + y - b = 0 \quad (2)$.

- Nếu $y = 0$, thì $(2) \Leftrightarrow ax + b = 0$, PT này có nghiệm $\Leftrightarrow \left[\begin{array}{l} a \ne 0 \\ a = b = 0. \end{array}\right.$
- Nếu $y \ne 0$, thì PT (2) có nghiệm $\Leftrightarrow \Delta = a^2 - 4y(y - b) \ge 0 \Leftrightarrow \dfrac{b - \sqrt{b^2 + a^2}}{2} \le y \le \dfrac{b + \sqrt{b^2 + a^2}}{2}$.

(Do $|b| \le \sqrt{b^2 + a^2}$ nên $\dfrac{b - \sqrt{b^2 + a^2}}{2} \le 0 \le \dfrac{b + \sqrt{b^2 + a^2}}{2}$).

Từ đó suy ra tập giá trị của $y$ là $\left[\dfrac{b - \sqrt{b^2 + a^2}}{2}; \dfrac{b + \sqrt{b^2 + a^2}}{2}\right]$.

Vậy $\begin{cases} \max y = \dfrac{b + \sqrt{b^2 + a^2}}{2} \\[6pt] \min y = \dfrac{b - \sqrt{b^2 + a^2}}{2}. \end{cases}$

Từ giả thiết đề bài ta tìm được $(a; b) = (4; 3)$ hoặc $(a; b) = (-4; 3)$.

## Bài tập luyện tập

Để kết thúc bài viết, mời các bạn luyện tập theo các phương pháp đã nêu ở trên qua các bài toán sau:

1. Cho $x > y > 0$ là các số thực thay đổi. Tìm giá trị nhỏ nhất của biểu thức
   $$P = x + \frac{1}{xy(x - y)}.$$
2. Xác định số thực $k$ sao cho hàm số $y = \dfrac{k\sin x + 1}{\cos x + 2}$ có GTNN nhỏ hơn $-1$.
3. Cho $x \ne 0$; $y \ne 0$ là các số thực thay đổi. Tìm GTNN của biểu thức
   $$Q = \frac{x^4}{y^4} + \frac{y^4}{x^4} - \frac{x^2}{y^2} - \frac{y^2}{x^2} + \frac{x}{y} + \frac{y}{x}.$$
4. Tìm GTLN và GTNN của hàm số $y = x + \sqrt{4 - x^2}$.
