---
layout: thtt_article
title: "Giải phương trình hàm bằng phương pháp thác triển miền giá trị"
slug: "07-giai-phuong-trinh-ham-bang-phuong-phap-thac-trien-mien-gia-tri"
section: "Phương pháp giải toán"
author: "Kiều Đình Minh (GV THPT chuyên Hùng Vương, Phú Thọ)"
issue: 559
month: 1
year: 2024
magazine_pages: "32–35"
pages: "32–35"
lang: vi
permalink: /thtt/559/07-giai-phuong-trinh-ham-bang-phuong-phap-thac-trien-mien-gia-tri/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/559/photos/sec-phuong-phap.webp' | relative_url }}" alt="Chuyên mục Phương pháp giải toán">
</figure>

Phương trình hàm là dạng toán hay và khó, thường xuất hiện trong các kỳ thi Olympic. Có nhiều phương pháp giải khác nhau cho bài toán phương trình hàm. Trong bài báo này chúng tôi muốn trao đổi với bạn đọc một phương pháp rất hay và hiệu quả mà chúng tôi tạm gọi là **"Phương pháp thác triển miền giá trị"**. Chúng ta cùng tìm hiểu phương pháp này qua từng thí dụ sau.

**Thí dụ 1.** *Tìm tất cả các hàm số thỏa mãn $f(x - f(y)) = 3f(x) - 2x - f(y),\ \forall x, y \in \mathbb{R}$.*

*Phân tích.* Phương trình đã cho được viết lại như sau:
$$f(x - f(y)) - 3f(x) = -2x - f(y),\quad \forall x, y \in \mathbb{R}.$$
Cố định $y$ thì ta thấy vế phải của phương trình nhận giá trị trên $\mathbb{R}$ với mọi $x \in \mathbb{R}$. Ngoài ra $x - f(y)$ cũng nhận giá trị trên $\mathbb{R}$ với mọi $x \in \mathbb{R}$. Do đó, với mỗi $t \in \mathbb{R}$, đều tồn tại $u, v \in \mathbb{R}$ sao cho $t = f(u) - 3f(v)$. Từ đó ta có nhu cầu đi tìm $f(t)$ hay là tìm $f(f(u) - 3f(v))$. Ta có lời giải cho bài toán như sau.

**Lời giải.** Giả sử tồn tại hàm số $f$ thỏa mãn điều kiện bài toán. Gọi $P(x, y)$ là phép thế giá trị các biến $x, y$ vào phương trình:
$$f(x - f(y)) = 3f(x) - 2x - f(y),\quad \forall x, y \in \mathbb{R} \quad (1).$$
Với $P(f(y), y)$, ta có:
$$f(0) = 3f(f(y)) - 3f(y),\ y \in \mathbb{R} \Rightarrow f(f(y)) = f(y) + \frac{a}{3},\ \forall y \in \mathbb{R},\ (a = f(0)) \quad (2).$$
Với $P(f(x), y)$ và sử dụng $(2)$, ta có:
$$f(f(x) - f(y)) = 3f(f(x)) - 2f(x) - f(y) = (f(x) - f(y)) + a,\quad \forall x, y \in \mathbb{R} \quad (3).$$
Với $P(f(x) - f(y), y)$ và sử dụng $(3)$, ta có:
$$f(f(x) - 2f(y)) = (f(x) - 2f(y)) + 3a,\quad \forall x, y \in \mathbb{R} \quad (4).$$
Với $P(f(x) - 2f(y), y)$ và sử dụng $(4)$, ta có:
$$f(f(x) - 3f(y)) = (f(x) - 3f(y)) + 9a,\quad \forall x, y \in \mathbb{R}.$$
Suy ra $f(t) = t + 9a,\ \forall t \in \mathbb{R}$. Thay vào phương trình $(1)$, ta được $a = 0$. Vậy tất cả các hàm số cần tìm là $f(x) = x,\ \forall x \in \mathbb{R}$.

**Thí dụ 2.** *Tìm tất cả các hàm số $f: \mathbb{R} \to \mathbb{R}$ thỏa mãn $f(x - f(y)) = f(x) + xf(y) + f(f(y)),\ \forall x, y \in \mathbb{R}$.*

**Lời giải.** Trong thí dụ này, cái khác với thí dụ 1 ở chỗ, hệ số của ẩn $x$ là $f(y)$ không phải là hằng số. Giả sử tồn tại hàm số $f$ thỏa mãn bài toán. Gọi $P(x, y)$ là phép thế giá trị các biến $x, y$ vào phương trình:
$$f(x - f(y)) = f(x) + xf(y) + f(f(y)),\quad \forall x, y \in \mathbb{R} \quad (1).$$
Nhận thấy $f(x) = 0,\ \forall x \in \mathbb{R}$ thỏa mãn bài toán. Xét $f(x) \not\equiv 0$, khi đó tồn tại $y_0$ sao cho $f(y_0) \ne 0$, suy ra:
$$f(x - f(y_0)) - f(x) = xf(y_0) + f(f(y_0)) \in \mathbb{R},\quad \forall x \in \mathbb{R}.$$
Do đó, với mỗi $t \in \mathbb{R}$, đều tồn tại $u, v \in \mathbb{R}$ sao cho $t = f(u) - f(v)$. Với $P(f(y), y)$, ta có:
$$f(f(y)) = -\frac{f^2(y)}{2} + \frac{a}{2},\quad \forall y \in \mathbb{R},\ (a = f(0)) \quad (2).$$
Với $P(f(x), y)$ và sử dụng $(2)$, ta có:
$$f(f(x) - f(y)) = -\frac{(f(x) - f(y))^2}{2} + a,\quad \forall x, y \in \mathbb{R} \quad (3).$$
Do đó $f(t) = -\dfrac{t^2}{2} + a,\ \forall t \in \mathbb{R}$ $(4)$. Thay $(4)$ vào $(1)$, ta được $a = 0$. Vậy tất cả các hàm số cần tìm là $f(x) = 0,\ \forall x \in \mathbb{R}$ và $f(x) = -\dfrac{x^2}{2},\ \forall x \in \mathbb{R}$.

**Thí dụ 3.** *Tìm tất cả các hàm số $f: \mathbb{R} \to \mathbb{R}$ thỏa mãn $2f(3x - 2f(y)) = 3f(x) - 4f(f(y)) - 3x - 1,\ \forall x, y \in \mathbb{R}$.*

**Lời giải.** Giả sử tồn tại hàm số $f$ thỏa mãn điều kiện bài toán. Gọi $P(x, y)$ là phép thế giá trị các biến $x, y$ vào phương trình:
$$2f(3x - 2f(y)) = 3f(x) - 4f(f(y)) - 3x - 1,\quad \forall x, y \in \mathbb{R} \quad (1).$$
Với $P(f(y), y)$, ta có:
$$2f(f(y)) = 3f(f(y)) - 4f(f(y)) - 3f(y) - 1 \Leftrightarrow 3f(f(y)) = -3f(y) - 1,\quad \forall y \in \mathbb{R} \quad (2).$$
Với $P(f(x), y)$ và sử dụng $(2)$, ta có:
$$2f(3f(x) - 2f(y)) = 3f(f(x)) - 4f(f(y)) - 3f(x) - 1 = -6f(x) + \frac{4}{3}(3f(y) + 1) - 2 = -2(3f(x) - 2f(y)) - \frac{2}{3}.$$
Suy ra $f(3f(x) - 2f(y)) = -(3f(x) - 2f(y)) - \dfrac{1}{3},\ \forall x, y \in \mathbb{R}$, hay $f(t) = -t - \dfrac{1}{3},\ \forall t \in \mathbb{R}$. Thử lại ta thấy thỏa mãn. Vậy hàm cần tìm là $f(x) = -x - \dfrac{1}{3},\ \forall x \in \mathbb{R}$.

**Thí dụ 4.** *Tìm tất cả các hàm số $f: \mathbb{R} \to \mathbb{R}$ thỏa mãn $f(f(x) + y) = f(f(x) - y) + 4f(x) \cdot y,\ \forall x, y \in \mathbb{R}$.*

**Lời giải.** Giả sử tồn tại hàm số $f$ thỏa mãn bài toán. Gọi $P(x, y)$ là phép thế giá trị các biến $x, y$ vào phương trình:
$$f(f(x) + y) = f(f(x) - y) + 4f(x) \cdot y,\quad \forall x, y \in \mathbb{R} \quad (1).$$
Dễ thấy $f(x) = 0,\ \forall x \in \mathbb{R}$ thỏa mãn bài toán. Xét $f(x) \not\equiv 0$. Với $P(x, f(x))$, ta có:
$$f(2f(x)) = f(0) + 4f^2(x) = 4f^2(x) + a,\quad \forall x \in \mathbb{R}\ (a = f(0)) \quad (2).$$
Với $P(x, f(x) - 2f(y))$ và sử dụng $(2)$, ta có:
$$f(2f(x) - 2f(y)) = f(2f(y)) + 4f(x)(f(x) - 2f(y)) = 4(f(x) - f(y))^2 + a,\quad \forall x, y \in \mathbb{R}$$
hay $f(t) = t^2 + a,\ \forall t \in \mathbb{R}$. Thử lại ta thấy thỏa mãn. Tất cả các hàm cần tìm là: $f(x) = 0,\ \forall x \in \mathbb{R}$ và $f(x) = x^2 + a,\ \forall x \in \mathbb{R}$.

**Thí dụ 5.** *Tìm tất cả các hàm số $f: \mathbb{R} \to \mathbb{R}$ thỏa mãn $f^2(x) + 2yf(x) + f(y) = f(y + f(x)),\ \forall x, y \in \mathbb{R}$, với $f^2(x) = (f(x))^2$.*

**Lời giải.** Giả sử tồn tại hàm số $f$ thỏa mãn bài toán. Gọi $P(x, y)$ là phép thế giá trị các biến $x, y$ vào phương trình:
$$f^2(x) + 2yf(x) + f(y) = f(y + f(x)),\quad \forall x, y \in \mathbb{R} \quad (1).$$
Dễ thấy $f(x) = 0,\ \forall x \in \mathbb{R}$ thỏa mãn bài toán. Xét $f(x) \not\equiv 0$. Lấy $x_0 \in \mathbb{R}$ sao cho $f(x_0) \ne 0$, suy ra:
$$f(y + f(x_0)) - f(y) = f^2(x_0) + 2yf(x_0) \in \mathbb{R},\quad \forall y \in \mathbb{R}.$$
Do đó, với mỗi $t \in \mathbb{R}$, đều tồn tại $u, v \in \mathbb{R}$ sao cho $t = f(u) - f(v)$. Với $P(x, 0)$, ta có:
$$f^2(x) + f(0) = f(f(x)),\quad \forall x \in \mathbb{R} \quad (2).$$
Với $P(x, f(y) - f(x))$ và sử dụng $(2)$, ta có:
$$f^2(x) + 2(f(y) - f(x))f(x) + f(f(y) - f(x)) = f(f(y)),\quad \forall x, y \in \mathbb{R}$$
$$\Leftrightarrow f(f(y)) - f(f(y) - f(x)) = f^2(x) + 2f(y)f(x) - 2f^2(x),\quad \forall x, y \in \mathbb{R}$$
$$\Leftrightarrow f^2(y) + f(0) - f(f(y) - f(x)) = 2f(x)f(y) - f^2(x),\quad \forall x, y \in \mathbb{R}$$
$$\Leftrightarrow f(f(y) - f(x)) = (f(y) - f(x))^2 + f(0),\quad \forall x, y \in \mathbb{R}.$$
Từ đó suy ra $f(t) = t^2 + a,\ \forall t \in \mathbb{R}\ (a = f(0))$. Thử lại ta thấy thỏa mãn. Vậy các hàm thỏa mãn đề bài là $f(x) = 0,\ \forall x \in \mathbb{R}$ và $f(x) = x^2 + a,\ \forall x \in \mathbb{R}$.

**Thí dụ 6.** *Tìm tất cả các hàm số $f: \mathbb{R} \to \mathbb{R}$ thỏa mãn $f(f(x) + y) = f(x^2 - y^2) + 4f(x) \cdot y,\ \forall x, y \in \mathbb{R}$.*

**Lời giải.** Giả sử tồn tại hàm số $f$ thỏa mãn bài toán. Gọi $P(x, y)$ là phép thế giá trị các biến $x, y$ vào phương trình:
$$f(f(x) + y) = f(x^2 - y^2) + 4f(x) \cdot y,\quad \forall x, y \in \mathbb{R} \quad (1).$$
Dễ thấy $f(x) = 0,\ \forall x \in \mathbb{R}$ thỏa mãn bài toán. Xét $f(x) \not\equiv 0$. Đặt $f(u) = v \ne 0$. Ta chứng minh các khẳng định sau:

1) Với $\forall x \in \mathbb{R},\ \exists a, b \in \mathbb{R}$ sao cho $x = f(a) - f(b)$. Thật vậy:
   - a) Với $P\left(u, \dfrac{x}{8v}\right)$ thì $f\left(v + \dfrac{x}{8v}\right) = f\left(u^2 - \left(\dfrac{x}{8v}\right)^2\right) + \dfrac{x}{2},\ \forall x \in \mathbb{R}$.
   - b) Với $P\left(u, -\dfrac{x}{8v}\right)$ thì $f\left(v - \dfrac{x}{8v}\right) = f\left(u^2 - \left(\dfrac{x}{8v}\right)^2\right) - \dfrac{x}{2},\ \forall x \in \mathbb{R}$.
   Từ $(a)$ và $(b)$ suy ra $x = f\left(v + \dfrac{x}{8v}\right) - f\left(v - \dfrac{x}{8v}\right)$.

2) $f$ là hàm chẵn. Thật vậy:
   - a) Với $P(x, f(y))$: $f(f(x) + f(y)) = f(x^2 - f^2(y)) + 4f(x)f(y),\ \forall x, y \in \mathbb{R}$.
   - b) Với $P(x, -f(y))$: $f(f(x) - f(y)) = f(x^2 - f^2(y)) - 4f(x)f(y),\ \forall x, y \in \mathbb{R}$.
   - c) Với $P(y, f(x))$: $f(f(x) + f(y)) = f(y^2 - f^2(x)) + 4f(x)f(y),\ \forall x, y \in \mathbb{R}$.
   - d) Với $P(y, -f(x))$: $f(f(y) - f(x)) = f(y^2 - f^2(x)) - 4f(x)f(y),\ \forall x, y \in \mathbb{R}$.
   Lấy $(a) - (b) - (c) + (d)$, ta được $f(f(x) - f(y)) = f(f(y) - f(x)),\ \forall x, y \in \mathbb{R} \Rightarrow f(x) = f(-x),\ \forall x \in \mathbb{R}$.

3) $f(x) = x \Rightarrow x = 0$. Thật vậy: với $P(x, -x)$ thì $f(f(x) - x) = f(0) - 4xf(x)$. Do đó, nếu $f(x) = x$ thì $f(0) = f(0) - 4x^2 \Rightarrow x = 0$.

4) $f(0) = 0$. Thật vậy: với $P(0, 0)$ thì $f(f(0)) = f(0) \Rightarrow f(0) = 0$.

5) Không có nghiệm hàm khác $0$. Thật vậy: với $P(0, u)$ thì $f(u) = f(-u^2) = f(u^2)$. Với $P(u, 0)$ thì $f(f(u)) = f(u^2)$. Vậy ta có $f(f(u)) = f(u) \Rightarrow f(u) = 0$, vô lý.

Vậy bài toán đã cho có nghiệm hàm duy nhất là $f(x) = 0,\ \forall x \in \mathbb{R}$.

**Thí dụ 7.** *Tìm tất cả các hàm số $f: \mathbb{R}^+ \to \mathbb{R}^+$ thỏa mãn $f\left(\dfrac{f(x)}{y}\right) = yf(y)f(f(x)),\ \forall x, y \in \mathbb{R}^+$.*

**Lời giải.** Giả sử tồn tại hàm số $f$ thỏa mãn bài toán. Gọi $P(x, y)$ là phép thế giá trị các biến $x, y$ vào phương trình:
$$f\left(\frac{f(x)}{y}\right) = yf(y)f(f(x)),\quad \forall x, y \in \mathbb{R}^+ \quad (1).$$
Với $P(x, 1)$, ta có $f(f(x)) = f(1)f(f(x)),\ \forall x \in \mathbb{R}^+ \Rightarrow f(1) = 1$.
Với $P(x, f(x))$, ta có:
$$1 = f(1) = f(x)f(f(x))f(f(x)),\ \forall x \in \mathbb{R}^+ \Rightarrow f(f(x)) = \frac{1}{\sqrt{f(x)} } \quad (2).$$
Với $P(x, f(y))$ và sử dụng $(2)$, ta được:
$$f\left(\frac{f(x)}{f(y)}\right) = f(y)f(f(y))f(f(x)) = f(y) \cdot \frac{1}{\sqrt{f(y)} } \cdot \frac{1}{\sqrt{f(x)} } = \sqrt{\frac{f(y)}{f(x)} } \quad (3).$$
Phương trình đã cho được viết lại dưới dạng:
$$\frac{f\left(\dfrac{f(x)}{y}\right)}{f(y)} = yf(f(x)),\quad \forall x, y \in \mathbb{R}^+.$$
Cố định $x \in \mathbb{R}^+$ và cho $y$ chạy trên $\mathbb{R}^+$, ta suy ra với mọi số thực dương $t \in \mathbb{R}^+$ luôn viết được dưới dạng $t = \dfrac{f(u)}{f(v)},\ u, v \in \mathbb{R}^+$. Từ đó và sử dụng $(3)$ ta có:
$$f(t) = f\left(\frac{f(u)}{f(v)}\right) = \sqrt{\frac{f(v)}{f(u)} } = \frac{1}{\sqrt{t} }$$
hay $f(x) = \dfrac{1}{\sqrt{x} },\ \forall x \in \mathbb{R}^+$. Thử lại ta thấy thỏa mãn.

## Bài tập luyện tập

1. Tìm tất cả các hàm số $f: \mathbb{R} \to \mathbb{R}$ thỏa mãn $f(x - f(y)) = 2f(x) + x + f(y),\ \forall x, y \in \mathbb{R}$.
2. Tìm tất cả các hàm số $f: \mathbb{R} \to \mathbb{R}$ thỏa mãn $f(f(x) + y) = 2x + f(f(y) - x),\ \forall x, y \in \mathbb{R}$.
3. Tìm tất cả các hàm số $f: \mathbb{R} \to \mathbb{R}$ thỏa mãn $f^2(x) + 2yf(x) + f(y) = f(y + f(x)),\ \forall x, y \in \mathbb{R}$.
4. Tìm tất cả các hàm số $f: \mathbb{R} \to \mathbb{R}$ thỏa mãn $f(x + f(y)) = f^2(y) + 2xf(y) + f(-x),\ \forall x, y \in \mathbb{R}$.
5. Tìm tất cả các hàm số $f: \mathbb{R} \to \mathbb{R}$ thỏa mãn $f(x + f(y)) = f^4(y) + 4x^3f(y) + 6x^2f^2(y) + 4xf^3(y) + f(-x),\ \forall x, y \in \mathbb{R}$.
6. Tìm tất cả các hàm số $f: \mathbb{R} \to \mathbb{R}$ thỏa mãn $f(x - 2f(y)) = 5f(x) - 4x - 2f(y),\ \forall x, y \in \mathbb{R}$.
7. Tìm tất cả các hàm số $f: \mathbb{R} \to \mathbb{R}$ thỏa mãn $f(2x + f(y)) = f(2x) + xf(2y) + f(f(y)),\ \forall x, y \in \mathbb{R}$.
8. Tìm tất cả các hàm số $f: \mathbb{R} \to \mathbb{R}$ thỏa mãn $f(x + f(y)) = f(x) + \dfrac{1}{8}xf(4y) + f(f(y)),\ \forall x, y \in \mathbb{R}$.
9. Tìm tất cả các hàm số $f: \mathbb{R} \to \mathbb{R}$ thỏa mãn $f(x + f(y)) = f(y^2 + 3) + 2xf(y) + f(x) - 3,\ \forall x, y \in \mathbb{R}$.
10. Tìm tất cả các hàm số $f: \mathbb{R}^+ \to \mathbb{R}^+$ thỏa mãn $xf(xf(y)) = f(f(y)),\ \forall x, y \in \mathbb{R}^+$.
