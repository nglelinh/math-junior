---
layout: thtt_article
title: "Xây dựng hệ thống bài tập bất đẳng thức từ một bài bất đẳng thức đơn giản"
slug: "04-xay-dung-he-thong-bai-tap-bat-dang-thuc-tu-mot-bai-bat-dang-thuc-don-gian"
section: "Diễn đàn dạy học toán theo chương trình và SGK mới"
author: "Phạm Duy Khánh (GV THPT Quỳ Châu, Nghệ An)"
issue: 545
month: 11
year: 2022
magazine_pages: "9–15"
lang: vi
permalink: /thtt/545/04-xay-dung-he-thong-bai-tap-bat-dang-thuc-tu-mot-bai-bat-dang-thuc-don-gian/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/545/photos/sec-dien-dan.webp' | relative_url }}" alt="Chuyên mục Diễn đàn dạy học toán theo chương trình và SGK mới">
</figure>

Trong hoạt động dạy học việc kích thích sự đam mê và sáng tạo của người học là rất quan trọng. Trong bài viết này tác giả khai thác một bài toán bất đẳng thức đơn giản từ đó dẫn dắt học sinh đi tìm ra những bài toán mới, điều đó được thể hiện thông qua nội dung sau.

Ta đã biết một bất đẳng thức đơn giản sau:

*Với mọi $a, b, c > 0$ ta có:*
$$(a + b)(b + c)(c + a) \ge 8abc \quad (1).$$

**Chứng minh.** Ta có: $a + b \ge 2\sqrt{ab}$, $b + c \ge 2\sqrt{bc}$, $c + a \ge 2\sqrt{ca}$.

Nhân vế theo vế các BĐT cùng chiều ta có điều phải chứng minh.

$$\text{BĐT } (1) \Leftrightarrow \frac{a + b}{c} \cdot \frac{b + c}{a} \cdot \frac{c + a}{b} \ge 8.$$

Đặt: $x = \dfrac{b + c}{a}, y = \dfrac{c + a}{b}, z = \dfrac{a + b}{c}$, từ đó ta có bài toán sau:

**Bài toán 1.** *Cho $x, y, z > 0$ thỏa mãn:*
$$\frac{1}{x + 1} + \frac{1}{y + 1} + \frac{1}{z + 1} = 1.$$
*Chứng minh rằng: $xyz \ge 8$.*

Dạng tổng quát của bài toán 1:

**Bài toán 2.** *Cho $x_i > 0$ ($\forall i = \overline{1, n}, n \ge 3$) thỏa mãn:*
$$\frac{1}{1 + x_1} + \frac{1}{1 + x_2} + \dots + \frac{1}{1 + x_n} = 1.$$
*Chứng minh rằng: $x_1 x_2 \dots x_n \ge (n - 1)^n$.*

**Chứng minh.** Từ giả thiết của bài toán lúc đó tồn tại các số thực dương $a_1, a_2, \dots, a_n$ sao cho:
$$x_1 = \frac{a_2 + a_3 + \dots + a_n}{a_1}, \quad x_2 = \frac{a_1 + a_3 + \dots + a_n}{a_2}, \quad \dots, \quad x_n = \frac{a_1 + a_2 + \dots + a_{n-1}}{a_n}.$$

$$\text{BĐT} \Leftrightarrow (a_2 + a_3 + \dots + a_n)(a_1 + a_3 + \dots + a_n) \cdots (a_1 + a_2 + \dots + a_{n-1}) \ge (n - 1)^n a_1 a_2 \dots a_n.$$

Áp dụng BĐT Cauchy cho mỗi nhân tử ở vế trái sau đó nhân vế theo vế các BĐT cùng chiều ta có điều phải chứng minh.

Trong bài toán 2 nếu đặt: $x_i = \dfrac{a_i}{1998}$ với $a_i > 0$, $\forall i = \overline{1, n}$; $n \ge 3$, ta có bài toán sau:

**Bài toán 3 (VMO 1998).** *Cho $a_i > 0$ ($\forall i = \overline{1, n}; n \ge 3$) thỏa mãn:*
$$\frac{1}{a_1 + 1998} + \frac{1}{a_2 + 1998} + \dots + \frac{1}{a_n + 1998} = \frac{1}{1998}.$$
*Chứng minh rằng:*
$$\frac{\sqrt[n]{a_1 a_2 \dots a_n}}{n - 1} \ge 1998.$$

Trong $(1)$ chuẩn hóa $a + b + c = 1$ ta có:
$$(1 - a)(1 - b)(1 - c) \ge 8abc \quad (2).$$

Áp dụng $(1)$ ta có:
$$(2a + b + c)(a + 2b + c)(a + b + 2c) \ge 8(a + b)(b + c)(c + a)$$
$$\Leftrightarrow (1 + a)(1 + b)(1 + c) \ge 8(a + b)(b + c)(c + a) \ge 64abc \quad (3).$$

Nhân $(2)$ và $(3)$ vế theo vế các BĐT cùng chiều ta có:
$$(1 - a^2)(1 - b^2)(1 - c^2) \ge 8^3 a^2 b^2 c^2 \Leftrightarrow \left(\frac{1}{a^2} - 1\right)\left(\frac{1}{b^2} - 1\right)\left(\frac{1}{c^2} - 1\right) \ge 8^3.$$

Từ đó ta có bài toán sau:

**Bài toán 4.** *Cho $a, b, c > 0$ thỏa mãn: $a + b + c = 1$. Chứng minh rằng:*
$$\left(\frac{1}{a^2} - 1\right)\left(\frac{1}{b^2} - 1\right)\left(\frac{1}{c^2} - 1\right) \ge 8^3.$$

Bài toán 4 có cách phát biểu khác như sau:

*Cho $a, b, c > 0$ thỏa mãn:*
$$\left(\frac{1}{a^2} - 1\right)\left(\frac{1}{b^2} - 1\right)\left(\frac{1}{c^2} - 1\right) \ge 8^3.$$
*Chứng minh rằng: $a + b + c \ge 1$.*

Với điều kiện $\left(\dfrac{1}{a^2} - 1\right)\left(\dfrac{1}{b^2} - 1\right)\left(\dfrac{1}{c^2} - 1\right) \ge 8^3$ lúc đó tồn tại các số dương $x, y, z$ sao cho:
$$\frac{1}{a^2} - 1 = \frac{8yz}{x^2}; \quad \frac{1}{b^2} - 1 = \frac{8zx}{y^2}; \quad \frac{1}{c^2} - 1 = \frac{8xy}{z^2},$$
suy ra:
$$a = \frac{x}{\sqrt{x^2 + 8yz}}; \quad b = \frac{y}{\sqrt{y^2 + 8zx}}; \quad c = \frac{z}{\sqrt{z^2 + 8xy}}.$$

Từ đó ta có bài toán sau:

**Bài toán 5 (IMO 2001).** *Chứng minh rằng với mọi $x, y, z > 0$ ta có bất đẳng thức sau:*
$$\frac{x}{\sqrt{x^2 + 8yz}} + \frac{y}{\sqrt{y^2 + 8zx}} + \frac{z}{\sqrt{z^2 + 8xy}} \ge 1.$$

Hoặc với điều kiện $\left(\dfrac{1}{a^2} - 1\right)\left(\dfrac{1}{b^2} - 1\right)\left(\dfrac{1}{c^2} - 1\right) \ge 8^3$ tồn tại các số thực dương $x, y, z$ sao cho:
$$\frac{1}{a^2} - 1 = \frac{8x^2}{yz}; \quad \frac{1}{b^2} - 1 = \frac{8y^2}{zx}; \quad \frac{1}{c^2} - 1 = \frac{8z^2}{xy}$$
hoặc:
$$\frac{1}{a^2} - 1 = \frac{8y}{x}; \quad \frac{1}{b^2} - 1 = \frac{8z}{y}; \quad \frac{1}{c^2} - 1 = \frac{8x}{z}.$$

Lúc đó ta có các bài toán sau:

**Bài toán 6.** *Cho $x, y, z > 0$, chứng minh rằng:*
$$\sqrt{\frac{xy}{8z^2 + xy}} + \sqrt{\frac{yz}{8x^2 + yz}} + \sqrt{\frac{zx}{8y^2 + zx}} \ge 1.$$

**Bài toán 7.** *Cho $x, y, z > 0$, chứng minh rằng:*
$$\sqrt{\frac{x}{x + 8y}} + \sqrt{\frac{y}{y + 8z}} + \sqrt{\frac{z}{z + 8x}} \ge 1.$$

Theo chứng minh ở bài toán 2 ta có:
$$(a_2 + a_3 + \dots + a_n)(a_1 + a_3 + \dots + a_n) \cdots (a_1 + a_2 + \dots + a_{n-1}) \ge (n - 1)^n a_1 a_2 \dots a_n \quad (4).$$

Hoàn toàn tương tự ta có:
$$(2a_1 + a_2 + \dots + a_n)(a_1 + 2a_2 + a_3 + \dots + a_n) \cdots (a_1 + a_2 + \dots + 2a_n) \ge (n + 1)^n a_1 a_2 \dots a_n \quad (5)$$
(với $a_i > 0, \forall i = \overline{1, n}$).

Trong các BĐT $(4)$ và $(5)$ chuẩn hóa: $a_1 + a_2 + \dots + a_n = 1$ ta có:
$$(1 - a_1)(1 - a_2) \dots (1 - a_n) \ge (n - 1)^n a_1 a_2 \dots a_n \quad (4')$$
$$(1 + a_1)(1 + a_2) \dots (1 + a_n) \ge (n + 1)^n a_1 a_2 \dots a_n \quad (5').$$

Nhân $(4')$ với $(5')$ theo vế ta có:
$$(1 - a_1^2)(1 - a_2^2) \dots (1 - a_n^2) \ge (n^2 - 1)^n a_1^2 a_2^2 \dots a_n^2$$
$$\Leftrightarrow \left(\frac{1}{a_1^2} - 1\right)\left(\frac{1}{a_2^2} - 1\right) \dots \left(\frac{1}{a_n^2} - 1\right) \ge (n^2 - 1)^n.$$

Ta có bài toán sau:

**Bài toán 8.** *Cho $a_i > 0$ ($\forall i = \overline{1, n}, n \ge 3$) thỏa mãn: $a_1 + a_2 + \dots + a_n = 1$. Chứng minh rằng:*
$$\left(\frac{1}{a_1^2} - 1\right)\left(\frac{1}{a_2^2} - 1\right) \dots \left(\frac{1}{a_n^2} - 1\right) \ge (n^2 - 1)^n.$$

Cách phát biểu dạng khác của bài toán 8:

*Cho $a_i > 0$ ($\forall i = \overline{1, n}, n \ge 3$) thỏa mãn:*
$$\left(\frac{1}{a_1^2} - 1\right)\left(\frac{1}{a_2^2} - 1\right) \dots \left(\frac{1}{a_n^2} - 1\right) \ge (n^2 - 1)^n \quad (*).$$
*Chứng minh rằng: $a_1 + a_2 + \dots + a_n \ge 1$.*

Với điều kiện $(*)$ lúc đó tồn tại các số thực dương $x_1, x_2, \dots, x_n$ sao cho:
$$\frac{1}{a_1^2} - 1 = \frac{(n^2 - 1)x_2}{x_1}; \quad \frac{1}{a_2^2} - 1 = \frac{(n^2 - 1)x_3}{x_2}; \quad \dots; \quad \frac{1}{a_n^2} - 1 = \frac{(n^2 - 1)x_1}{x_n}.$$
hoặc:
$$\frac{1}{a_1^2} - 1 = \frac{(n^2 - 1)x_2 x_3}{x_1^2}; \quad \frac{1}{a_2^2} - 1 = \frac{(n^2 - 1)x_3 x_4}{x_2^2}; \quad \dots; \quad \frac{1}{a_n^2} - 1 = \frac{(n^2 - 1)x_1 x_2}{x_n^2}.$$
hoặc:
$$\frac{1}{a_1^2} - 1 = \frac{(n^2 - 1)x_2 x_3 \dots x_n}{x_1^{n-1}}; \quad \frac{1}{a_2^2} - 1 = \frac{(n^2 - 1)x_1 x_3 \dots x_n}{x_2^{n-1}}; \quad \dots; \quad \frac{1}{a_n^2} - 1 = \frac{(n^2 - 1)x_1 x_2 \dots x_{n-1}}{x_n^{n-1}}.$$

Lúc đó ta có các bài toán mới sau:

**Bài toán 9.** *Cho $x_i > 0$ ($\forall i = \overline{1, n}, n \ge 3$). Chứng minh rằng:*
$$\sqrt{\frac{x_1}{x_1 + (n^2 - 1)x_2}} + \sqrt{\frac{x_2}{x_2 + (n^2 - 1)x_3}} + \dots + \sqrt{\frac{x_n}{x_n + (n^2 - 1)x_1}} \ge 1.$$

**Bài toán 10 (Tổng quát IMO 2001).** *Cho $x_i > 0$ ($\forall i = \overline{1, n}, n \ge 3$). Chứng minh rằng:*
$$\frac{x_1}{\sqrt{x_1^2 + (n^2 - 1)x_2 x_3}} + \frac{x_2}{\sqrt{x_2^2 + (n^2 - 1)x_3 x_4}} + \dots + \frac{x_n}{\sqrt{x_n^2 + (n^2 - 1)x_1 x_2}} \ge 1.$$

**Bài toán 11 (Mở rộng IMO 2001).** *Cho $x_i > 0$ ($\forall i = \overline{1, n}, n \ge 3$). Chứng minh rằng:*
$$\sqrt{\frac{x_1^{n-1}}{x_1^{n-1} + (n^2 - 1)x_2 x_3 \dots x_n}} + \sqrt{\frac{x_2^{n-1}}{x_2^{n-1} + (n^2 - 1)x_1 x_3 \dots x_n}} + \dots + \sqrt{\frac{x_n^{n-1}}{x_n^{n-1} + (n^2 - 1)x_1 x_2 \dots x_{n-1}}} \ge 1.$$

Có rất nhiều cách thiết lập bộ số dương $(x_1, x_2, \dots, x_n)$ để thỏa mãn điều kiện $(*)$. Các ví dụ trên là những ví dụ điển hình cho phương pháp. Bây giờ ta sẽ dùng phương pháp đổi biến để từ ba bài toán trên ta tạo ra các bài toán mới. Về ý tưởng cách đặt giống nhau và cùng dẫn tới một bài toán, chẳng hạn ở bài toán 10:
$$\text{BĐT} \Leftrightarrow \frac{1}{\sqrt{1 + \dfrac{(n^2 - 1)x_2 x_3}{x_1^2}}} + \frac{1}{\sqrt{1 + \dfrac{(n^2 - 1)x_3 x_4}{x_2^2}}} + \dots + \frac{1}{\sqrt{1 + \dfrac{(n^2 - 1)x_1 x_2}{x_n^2}}} \ge 1.$$

Đặt: $a_1^n = \dfrac{(n^2 - 1)x_2 x_3}{x_1^2}$; $a_2^n = \dfrac{(n^2 - 1)x_3 x_4}{x_2^2}$; $\dots$; $a_n^n = \dfrac{(n^2 - 1)x_1 x_2}{x_n^2}$.

Ta có bài toán sau:

**Bài toán 12.** *Cho $a_i > 0$ ($\forall i = \overline{1, n}, n \ge 3$) thỏa mãn: $a_1 a_2 \dots a_n = n^2 - 1$. Chứng minh rằng:*
$$\frac{1}{\sqrt{1 + a_1^n}} + \frac{1}{\sqrt{1 + a_2^n}} + \dots + \frac{1}{\sqrt{1 + a_n^n}} \ge 1.$$

Hoặc: Đặt $a_1 = \dfrac{x_2 x_3}{x_1^2}$; $a_2 = \dfrac{x_3 x_4}{x_2^2}$; $\dots$; $a_n = \dfrac{x_1 x_2}{x_n^2}$, ta có:

**Bài toán 13.** *Cho $a_i > 0$ ($\forall i = \overline{1, n}, n \ge 3$) thỏa mãn: $a_1 a_2 \dots a_n = 1$. Chứng minh rằng:*
$$\frac{1}{\sqrt{1 + (n^2 - 1)a_1}} + \frac{1}{\sqrt{1 + (n^2 - 1)a_2}} + \dots + \frac{1}{\sqrt{1 + (n^2 - 1)a_n}} \ge 1.$$

Trong bài toán 13, đặt: $a_1 = x_1 x_2 \dots x_k$; $a_2 = x_2 x_3 \dots x_{k+1}$; $\dots$; $a_n = x_n x_1 \dots x_{k+n-1}$ (ta xem $x_{n+k} = x_k$; $2 \le k \le n - 1$; $k \in \mathbb{N}$). Ta có bài toán:

**Bài toán 14.** *Cho $x_i > 0$ ($\forall i = \overline{1, n}, n \ge 3$) thỏa mãn: $x_1 x_2 \dots x_n = 1$. Chứng minh rằng với mọi $k: 2 \le k \le n - 1, k \in \mathbb{Z}$, ta có bất đẳng thức sau:*
$$\frac{1}{\sqrt{1 + (n^2 - 1)x_1 x_2 \dots x_k}} + \frac{1}{\sqrt{1 + (n^2 - 1)x_2 x_3 \dots x_{k+1}}} + \dots + \frac{1}{\sqrt{1 + (n^2 - 1)x_n x_1 \dots x_{n+k-1}}} \ge 1.$$

Phải chăng sự mở rộng cho bài toán IMO 2001 đến đó đã dừng hay chưa? Điều đó thể hiện qua bài toán sau:

**Bài toán 15.** *Cho $a_i > 0$ ($\forall i = \overline{1, n}, n \ge 3$) thỏa mãn: $\displaystyle\sum_{i=1}^n a_i = 1$. Chứng minh rằng:*
$$\prod_{i=1}^n (1 - a_i^{n-1}) \ge (n^{n-1} - 1)^n \prod_{i=1}^n a_i^{n-1}.$$

**Chứng minh.**
$$\text{BĐT} \Leftrightarrow \prod_{i=1}^n \left(\sum_{\substack{j=1 \\ j \ne i}}^n a_j\right) \left(\sum_{k=0}^{n-2} a_i^k\right) \ge (n^{n-1} - 1)^n \prod_{i=1}^n a_i^{n-1}.$$

Ta có: $\displaystyle\prod_{i=1}^n \left(\sum_{\substack{j=1 \\ j \ne i}}^n a_j\right) \ge (n - 1)^n \prod_{i=1}^n a_i$, ta cần chứng minh:
$$\prod_{i=1}^n \left(\sum_{k=0}^{n-2} a_i^k\right) \ge (n^{n-2} + n^{n-1} + \dots + n + 1)^n \prod_{i=1}^n a_i^{n-2}$$
$$\Leftrightarrow \prod_{i=1}^n \left(\sum_{k=0}^{n-2} \frac{1}{a_i^k}\right) \ge (n^{n-2} + n^{n-3} + \dots + n + 1)^n$$
$$\Leftrightarrow \left(1 + \frac{1}{a_1} + \frac{1}{a_1^2} + \dots + \frac{1}{a_1^{n-2}}\right)\left(1 + \frac{1}{a_2} + \frac{1}{a_2^2} + \dots + \frac{1}{a_2^{n-2}}\right) \cdots \left(1 + \frac{1}{a_n} + \frac{1}{a_n^2} + \dots + \frac{1}{a_n^{n-2}}\right) \ge (n^{n-2} + n^{n-3} + \dots + n + 1)^n.$$

Áp dụng BĐT Hölder cho vế trái ta có:
$$\text{VT} \ge \left(1 + \frac{1}{\sqrt[n]{a_1 a_2 \dots a_n}} + \frac{1}{\sqrt[n]{(a_1 a_2 \dots a_n)^2}} + \dots + \frac{1}{\sqrt[n]{(a_1 a_2 \dots a_n)^{n-2}}}\right)^n \ge (1 + n + \dots + n^{n-3} + n^{n-2})^n.$$

Ta viết lại BĐT vừa chứng minh:
$$\text{BĐT} \Leftrightarrow \prod_{i=1}^n \left(\frac{1}{a_i^{n-1}} - 1\right) \ge (n^{n-1} - 1)^n.$$

Bài toán có cách phát biểu khác như sau:

*Cho $a_i > 0$ ($\forall i = \overline{1, n}, n \ge 3$) thỏa mãn:*
$$\prod_{i=1}^n \left(\frac{1}{a_i^{n-1}} - 1\right) = (n^{n-1} - 1)^n.$$
*Chứng minh rằng: $a_1 + a_2 + \dots + a_n \ge 1$.*

Với điều kiện của bài toán này lúc đó tồn tại các số dương $x_1, x_2, \dots, x_n$ sao cho:
$$\frac{1}{a_i^{n-1}} - 1 = \frac{(n^{n-1} - 1)\displaystyle\prod_{\substack{j=1 \\ j \ne i}}^n x_j}{x_i^{n-1}} \Leftrightarrow a_i^{n-1} = \frac{x_i^{n-1}}{x_i^{n-1} + (n^{n-1} - 1)\displaystyle\prod_{\substack{j=1 \\ j \ne i}}^n x_j} \Leftrightarrow a_i = \frac{x_i}{\sqrt[n-1]{x_i^{n-1} + (n^{n-1} - 1)\displaystyle\prod_{\substack{j=1 \\ j \ne i}}^n x_j}}.$$

Ta có bài toán sau:

**Bài toán 16 (Mở rộng tổng quát IMO 2001).** *Cho $x_i > 0$ ($\forall i = \overline{1, n}, n \ge 3$), chứng minh rằng:*
$$\frac{x_1}{\sqrt[n-1]{x_1^{n-1} + (n^{n-1} - 1)x_2 x_3 \dots x_n}} + \frac{x_2}{\sqrt[n-1]{x_2^{n-1} + (n^{n-1} - 1)x_1 x_3 \dots x_n}} + \dots + \frac{x_n}{\sqrt[n-1]{x_n^{n-1} + (n^{n-1} - 1)x_1 x_2 \dots x_{n-1}}} \ge 1.$$

Đặt $a_1^n = \dfrac{(n^{n-1} - 1)x_2 x_3 \dots x_n}{x_1^{n-1}}$; $a_2^n = \dfrac{(n^{n-1} - 1)x_1 x_3 \dots x_n}{x_2^{n-1}}$; $\dots$; $a_n^n = \dfrac{(n^{n-1} - 1)x_1 x_2 \dots x_{n-1}}{x_n^{n-1}}$.

Ta có bài toán:

**Bài toán 17.** *Cho $a_i > 0$ ($\forall i = \overline{1, n}, n \ge 3$) thỏa mãn $a_1 a_2 \dots a_n = n^{n-1} - 1$. Chứng minh rằng:*
$$\frac{1}{\sqrt[n-1]{1 + a_1^n}} + \frac{1}{\sqrt[n-1]{1 + a_2^n}} + \dots + \frac{1}{\sqrt[n-1]{1 + a_n^n}} \ge 1.$$

Đặt $a_1 = \dfrac{x_2 x_3 \dots x_n}{x_1^{n-1}}$; $a_2 = \dfrac{x_1 x_3 \dots x_n}{x_2^{n-1}}$; $\dots$; $a_n = \dfrac{x_1 x_2 \dots x_{n-1}}{x_n^{n-1}}$, khi đó ta có bài toán sau:

**Bài toán 18.** *Cho $a_i > 0$ ($\forall i = \overline{1, n}, n \ge 3$) thỏa mãn $a_1 a_2 \dots a_n = 1$. Chứng minh rằng:*
$$\frac{1}{\sqrt[n-1]{1 + (n^{n-1} - 1)a_1}} + \frac{1}{\sqrt[n-1]{1 + (n^{n-1} - 1)a_2}} + \dots + \frac{1}{\sqrt[n-1]{1 + (n^{n-1} - 1)a_n}} \ge 1.$$

Trong bài toán 18, đặt: $a_1 = x_1 x_2 \dots x_k$; $a_2 = x_2 x_3 \dots x_{k+1}$; $\dots$; $a_n = x_n x_1 \dots x_{n+k-1}$ (xem $x_{n+k} = x_k$, $2 \le k \le n - 1, k \in \mathbb{N}$), ta có bài toán:

**Bài toán 19.** *Cho $x_i > 0$ ($\forall i = \overline{1, n}; n \ge 3$) thỏa mãn: $x_1 x_2 \dots x_n = 1$. Chứng minh rằng với $\forall k$ thỏa mãn $2 \le k \le n - 1, k \in \mathbb{Z}$, ta có:*
$$\frac{1}{\sqrt[n-1]{1 + (n^{n-1} - 1)x_1 x_2 \dots x_k}} + \frac{1}{\sqrt[n-1]{1 + (n^{n-1} - 1)x_2 x_3 \dots x_{k+1}}} + \dots + \frac{1}{\sqrt[n-1]{1 + (n^{n-1} - 1)x_n x_1 \dots x_{n+k-1}}} \ge 1.$$

Bây giờ ta tiếp tục nghiên cứu BĐT mở rộng tổng quát IMO 2001.

Xét bất đẳng thức sau: *Với mọi $x_i > 0, \forall i = \overline{1, n}$ ta có:*
$$\frac{x_1}{\sqrt[n-1]{x_1^{n-1} + k x_2 x_3 \dots x_n}} + \frac{x_2}{\sqrt[n-1]{x_2^{n-1} + k x_1 x_3 \dots x_n}} + \dots + \frac{x_n}{\sqrt[n-1]{x_n^{n-1} + k x_1 x_2 \dots x_{n-1}}} \ge \frac{n}{\sqrt[n-1]{k + 1}} \quad (a).$$

$$\text{VT}(a) \ge \frac{x_1}{\sqrt[n-1]{x_1^{n-1} + k x_2 x_3 \dots x_n}}.$$

Cố định $x_1$, cho $x_i \to 0, \forall i = \overline{2, n}$, ta có:
$$1 \ge \frac{n}{\sqrt[n-1]{k + 1}} \Leftrightarrow k \ge n^{n-1} - 1.$$

Ta chứng minh: $\forall k \ge n^{n-1} - 1$, ta có BĐT $(a)$.

Thật vậy: Áp dụng BĐT Hölder cho $(n - 1)$ dãy:
$$\left\{\sqrt[n]{\frac{x_1}{\sqrt[n-1]{x_1^{n-1} + k x_2 x_3 \dots x_n}}};\; \sqrt[n]{\frac{x_2}{\sqrt[n-1]{x_2^{n-1} + k x_1 x_3 \dots x_n}}};\; \dots;\; \sqrt[n]{\frac{x_n}{\sqrt[n-1]{x_n^{n-1} + k x_1 x_2 \dots x_{n-1}}}}\right\}$$
và $1$ dãy:
$$\left\{\sqrt[n]{x_1(x_1^{n-1} + k x_2 x_3 \dots x_n)};\; \sqrt[n]{x_2(x_2^{n-1} + k x_1 x_3 \dots x_n)};\; \dots;\; \sqrt[n]{x_n(x_n^{n-1} + k x_1 x_2 \dots x_{n-1})}\right\}$$
ta có:
$$(\text{VT})^{n-1}\left(x_1^n + x_2^n + \dots + x_n^n + k n x_1 x_2 \dots x_n\right) \ge (x_1 + x_2 + \dots + x_n)^n$$
$$\Leftrightarrow (\text{VT})^{n-1} \ge \frac{(x_1 + x_2 + \dots + x_n)^n}{x_1^n + x_2^n + \dots + x_n^n + k n x_1 x_2 \dots x_n} \stackrel{\text{cm}}{\ge} \frac{n^{n-1}}{k + 1}$$
$$\Leftrightarrow (k + 1)(x_1 + x_2 + \dots + x_n)^n \ge n^{n-1}\left(x_1^n + x_2^n + \dots + x_n^n + k n x_1 x_2 \dots x_n\right).$$

Ta có: $(k + 1)(x_1^n + x_2^n + \dots + x_n^n) \ge n^{n-1}(x_1^n + x_2^n + \dots + x_n^n)$.

Áp dụng BĐT Cauchy cho vế trái khi tách $(k + 1)(x_1^n + x_2^n + \dots + x_n^n)$ ra khỏi $(k + 1)(x_1 + x_2 + \dots + x_n)^n$ (chú ý điểm rơi là $x_i = x_j, \forall i, j = \overline{1, n}$) $\Rightarrow$ đpcm.

Từ đó ta có lớp bài toán sau:

**Bài toán 20.** *Cho $x_i > 0$ ($\forall i = \overline{1, n}; n \ge 3$), chứng minh rằng với $\forall k \ge n^{n-1} - 1$, ta có bất đẳng thức:*
$$\frac{x_1}{\sqrt[n-1]{x_1^{n-1} + k x_2 x_3 \dots x_n}} + \frac{x_2}{\sqrt[n-1]{x_2^{n-1} + k x_1 x_3 \dots x_n}} + \dots + \frac{x_n}{\sqrt[n-1]{x_n^{n-1} + k x_1 x_2 \dots x_{n-1}}} \ge \frac{n}{\sqrt[n-1]{k + 1}}.$$

$k = n^{n-1} - 1$ là hằng số tốt nhất (nhỏ nhất) để có BĐT trên.

Hoàn toàn giống với cách đặt ẩn phụ cho bài toán mở rộng IMO 2001 ta có bài toán sau:

**Bài toán 21.** *Cho $a_i > 0$ ($\forall i = \overline{1, n}, n \ge 3$) thỏa mãn $a_1 a_2 \dots a_n = k$. Chứng minh rằng: $\forall k \ge n^{n-1} - 1$, ta có bất đẳng thức:*
$$\frac{1}{\sqrt[n-1]{1 + a_1^n}} + \frac{1}{\sqrt[n-1]{1 + a_2^n}} + \dots + \frac{1}{\sqrt[n-1]{1 + a_n^n}} \ge \frac{n}{\sqrt[n-1]{k + 1}}.$$

**Bài toán 22.** *Cho $a_i > 0$ ($\forall i = \overline{1, n}, n \ge 3$) thỏa mãn $a_1 a_2 \dots a_n = 1$. Chứng minh rằng với $\forall k \ge n^{n-1} - 1$ ta có:*
$$\frac{1}{\sqrt[n-1]{1 + k a_1^n}} + \frac{1}{\sqrt[n-1]{1 + k a_2^n}} + \dots + \frac{1}{\sqrt[n-1]{1 + k a_n^n}} \ge \frac{n}{\sqrt[n-1]{k + 1}}.$$

**Bài toán 23.** *Cho $a_i > 0$ ($\forall i = \overline{1, n}, n \ge 3$) thỏa mãn $a_1 a_2 \dots a_n = 1$. Chứng minh rằng với $\forall k \ge n^{n-1} - 1$; $\forall l: 2 \le l \le n - 1, l \in \mathbb{N}$, ta có bất đẳng thức:*
$$\frac{1}{\sqrt[n-1]{1 + k a_1 a_2 \dots a_l}} + \frac{1}{\sqrt[n-1]{1 + k a_2 a_3 \dots a_{l+1}}} + \dots + \frac{1}{\sqrt[n-1]{1 + k a_n a_1 \dots a_{n+l-1}}} \ge \frac{n}{\sqrt[n-1]{k + 1}}.$$

Trong BĐT $(1)$: $(a + b)(b + c)(c + a) \ge 8abc$, đặt: $x = b + c, y = c + a, z = a + b$, ta có:
$$2a = y + z - x, \quad 2b = z + x - y, \quad 2c = x + y - z.$$

Và ta có BĐT sau:
$$xyz \ge (x + y - z)(y + z - x)(z + x - y) \quad (6) \quad \textbf{(BĐT Schur)}.$$

Trong trường hợp này BĐT $(6)$ với các biến $x, y, z$ là ba cạnh của một tam giác, tuy nhiên ta đã biết rằng BĐT $(6)$ đúng với mọi số thực dương $x, y, z$ và ta sẽ nghiên cứu cho mọi $x, y, z > 0$.

Chuẩn hóa $x + y + z = 1$ ta có bài toán:

**Bài toán 24.** *Cho $x, y, z > 0$ thỏa mãn $x + y + z = 1$. Chứng minh rằng:*
$$xyz \ge (1 - 2x)(1 - 2y)(1 - 2z).$$

Bài toán 24 có cách phát biểu khác như sau:

*Cho $x, y, z > 0$ thỏa mãn*
$$\left(\frac{1}{x} - 2\right)\left(\frac{1}{y} - 2\right)\left(\frac{1}{z} - 2\right) = 1.$$
*Chứng minh rằng $x + y + z \le 1$.*

Với điều kiện $\left(\dfrac{1}{x} - 2\right)\left(\dfrac{1}{y} - 2\right)\left(\dfrac{1}{z} - 2\right) = 1$ tồn tại các số dương $a, b, c$ sao cho:
$$\frac{1}{x} - 2 = \frac{b}{a}; \quad \frac{1}{y} - 2 = \frac{c}{b}; \quad \frac{1}{z} - 2 = \frac{a}{c}$$
hoặc:
$$\frac{1}{x} - 2 = \frac{bc}{a^2}; \quad \frac{1}{y} - 2 = \frac{ca}{b^2}; \quad \frac{1}{z} - 2 = \frac{ab}{c^2},$$
lúc đó ta có bài toán sau:

**Bài toán 25 (Olympic Toán Moldova năm 2002).** *Cho $a, b, c > 0$, chứng minh rằng:*
$$\frac{a}{2a + b} + \frac{b}{2b + c} + \frac{c}{2c + a} \le 1.$$

**Bài toán 26.** *Cho $a, b, c > 0$, chứng minh rằng:*
$$\frac{a^2}{2a^2 + bc} + \frac{b^2}{2b^2 + ca} + \frac{c^2}{2c^2 + ab} \le 1.$$

Trong bài toán 25 đặt: $x = \dfrac{b}{a}; y = \dfrac{c}{b}; z = \dfrac{a}{c}$, lúc đó ta có bài toán sau:

**Bài toán 27.** *Cho $x, y, z > 0$ thỏa mãn $xyz = 1$. Chứng minh rằng:*
$$\frac{1}{2 + x} + \frac{1}{2 + y} + \frac{1}{2 + z} \le 1.$$

Phép đặt tương tự như trên cho bài toán 26 cũng cho kết quả là bài toán 27. Ta có một kết quả tổng quát cho BĐT $(6)$:

**Bài toán 28.** *Cho $x_i > 0$ ($\forall i = \overline{1, n}, n \ge 3$) thỏa mãn: $\left(\displaystyle\sum_{\substack{j=1 \\ j \ne i}}^n x_j - (n - 2)x_i\right) > 0$. Chứng minh rằng:*
$$\prod_{i=1}^n x_i \ge \prod_{i=1}^n \left(\sum_{\substack{j=1 \\ j \ne i}}^n x_j - (n - 2)x_i\right) \quad (7).$$

**Chứng minh.** Ta có:
$$\sqrt[n-1]{\left[x_2 + x_3 + \dots + x_n - (n - 2)x_1\right]\left[x_1 + x_3 + \dots + x_n - (n - 2)x_2\right] \cdots \left[x_1 + x_2 + \dots + x_{n-2} - (n - 2)x_{n-1}\right]} \le x_n.$$

Tương tự cho các trường hợp còn lại sau đó nhân vế theo vế các BĐT cùng chiều, ta có điều phải chứng minh.

Trong $(7)$ chuẩn hóa $x_1 + x_2 + \dots + x_n = 1$ ta có bài toán sau:

**Bài toán 29.** *Cho $x_i > 0$ ($\forall i = \overline{1, n}, n \ge 3$) thỏa mãn $\displaystyle\sum_{i=1}^n x_i = 1$. Chứng minh rằng:*
$$\prod_{i=1}^n x_i \ge \prod_{i=1}^n \left(1 - (n - 1)x_i\right) \Leftrightarrow \prod_{i=1}^n \left(\frac{1}{x_i} + 1 - n\right) \le 1.$$

**Bài toán tương đương.** *Cho $x_i > 0$ ($\forall i = \overline{1, n}, n \ge 3$) thỏa mãn:*
$$\prod_{i=1}^n \left(\frac{1}{x_i} + 1 - n\right) = 1 \quad (8).$$
*Chứng minh rằng: $x_1 + x_2 + \dots + x_n \le 1$.*

Trong $(8)$ lúc đó tồn tại $a_i > 0$ ($\forall i = \overline{1, n}, n \ge 3$) sao cho:
$$\frac{1}{x_i} + 1 - n = \frac{a_{i+1}}{a_i} \qquad \text{hoặc} \qquad \frac{1}{x_i} + 1 - n = \frac{a_{i+1} a_{i+2}}{a_i^2}$$
(xem $a_{n+1} = a_1; a_{n+2} = a_2$).

Lúc đó ta có bài toán sau:

**Bài toán 30.** *Cho $a_i > 0$ ($\forall i = \overline{1, n}, n \ge 3$). Chứng minh rằng:*
$$\frac{a_1}{(n - 1)a_1 + a_2} + \frac{a_2}{(n - 1)a_2 + a_3} + \dots + \frac{a_n}{(n - 1)a_n + a_1} \le 1.$$

**Bài toán 31.** *Cho $a_i > 0$ ($\forall i = \overline{1, n}, n \ge 3$). Chứng minh rằng:*
$$\frac{a_1^2}{(n - 1)a_1^2 + a_2 a_3} + \frac{a_2^2}{(n - 1)a_2^2 + a_3 a_4} + \dots + \frac{a_n^2}{(n - 1)a_n^2 + a_1 a_2} \le 1.$$

Bằng cách đổi biến số như trong bài toán 25 ta có bài toán:

**Bài toán 32 (Olympic Romania, năm 1999).** *Cho $a_i > 0$ ($\forall i = \overline{1, n}, n \ge 3$) thỏa mãn: $a_1 a_2 \dots a_n = 1$. Chứng minh rằng:*
$$\frac{1}{n - 1 + a_1} + \frac{1}{n - 1 + a_2} + \dots + \frac{1}{n - 1 + a_n} \le 1.$$

Lại có:
$$(7) \Leftrightarrow \prod_{i=1}^n \left(\frac{\displaystyle\sum_{\substack{j=1 \\ j \ne i}}^n x_j}{x_i} - (n - 2)\right) \le 1 \quad (n \ge 3).$$

Đặt $a_i = \dfrac{\displaystyle\sum_{\substack{j=1 \\ j \ne i}}^n x_j}{x_i}$ ($\forall i = \overline{1, n}, n \ge 3$), ta có bài toán sau:

**Bài toán 33.** *Cho $a_i > 0$ ($\forall i = \overline{1, n}, n \ge 3$) thỏa mãn:*
$$\frac{1}{1 + a_1} + \frac{1}{1 + a_2} + \dots + \frac{1}{1 + a_n} = 1.$$
*Chứng minh rằng:*
$$(a_1 + 2 - n)(a_2 + 2 - n) \dots (a_n + 2 - n) \le 1.$$

Ta thấy từ một bài toán đơn giản bằng việc chịu khó suy nghĩ và tìm tòi ta đã xây dựng được một hệ thống bài tập phục vụ cho công việc giảng dạy và học tập. Tuy nhiên vẫn còn nhiều bài toán hay mà tác giả chưa khai thác hết được. Rất mong quý bạn đọc góp ý và đóng góp những bài toán hay hơn. Sau đây là phần bài tập dành cho bạn đọc.

### Bài tập
Hãy xây dựng hệ thống bài tập từ bài toán sau:

*Cho $a, b, c$ là các số thực dương, chứng minh rằng:*
$$\frac{a}{b + c} + \frac{b}{c + a} + \frac{c}{a + b} \ge \frac{3}{2}.$$
