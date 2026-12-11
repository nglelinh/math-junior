---
layout: thtt_article
title: "Sử dụng phản chứng trong chứng minh bất đẳng thức"
slug: "02-su-dung-phan-chung-trong-chung-minh-bat-dang-thuc"
section: "Dành cho Trung học cơ sở"
author: "Đặng Thanh Hải (GV Học viện Phòng không – Không quân, Hà Tây)"
issue: 287
month: "05"
year: 2001
magazine_pages: "2–3"
pages: "2–3"
lang: vi
permalink: /thtt/287/02-su-dung-phan-chung-trong-chung-minh-bat-dang-thuc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/287/photos/banner-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho các bạn Trung học cơ sở">
</figure>

Trong bài toán chứng minh một bất đẳng thức (BĐT) ta thường biến đổi tương đương hoặc biến đổi hệ quả từ BĐT đã biết, đã cho đến BĐT cần phải chứng minh. Nếu trong giả thiết hoặc kết luận của bài toán có nhiều bất đẳng thức thì nhiều khi dùng phương pháp phản chứng sẽ thuận lợi hơn. Xét các biểu thức $A$ và $B$.

- *Giả sử điều kiện $(*)$ cho các BĐT $A > 0$ và $B > 0$ đều đúng thì phủ định điều kiện $(*)$ là ít nhất một trong hai BĐT trên là sai, nghĩa là hoặc $A \le 0$ hoặc $B \le 0$.*
- *Giả sử điều kiện $(**)$ cho ít nhất một trong hai BĐT $A > 0$, $B > 0$ là đúng thì phủ định điều kiện $(**)$ là cả hai BĐT trên đều sai, nghĩa là $A \le 0$ và $B \le 0$.*

Bài này giới thiệu việc sử dụng phương pháp phản chứng trong chứng minh BĐT thông qua một số ví dụ.

**Ví dụ 1.** Cho các số thực $a, b, c$ thỏa mãn điều kiện
$$\begin{cases} a + b + c > 0 & (1) \\ ab + bc + ca > 0 & (2) \\ abc > 0 & (3) \end{cases}$$
Chứng minh rằng: $a, b, c > 0 \qquad (4)$.

*(Đề thi Vô địch Tiệp Khắc – 1959).*

*Giải.* Giả sử $(4)$ không đúng $\Rightarrow$ ít nhất $1$ trong $3$ số $a, b, c$ phải $\le 0$, không mất tính tổng quát, giả sử $a \le 0$. Do $abc > 0$ $(3)$
$$\Rightarrow \begin{cases} a < 0 \\ bc < 0 \end{cases} \Rightarrow \begin{cases} a < 0 \\ b < 0 \\ c > 0 \end{cases} \text{ hoặc } \begin{cases} a < 0 \\ b > 0 \\ c < 0 \end{cases}$$

Xét trường hợp $a < 0,\; b < 0,\; c > 0 \qquad (6)$. (Trường hợp $a < 0,\; b > 0,\; c < 0$ làm tương tự.)

Từ $(6) \Rightarrow a + b < 0$.

Từ đó và $(1)$ có $c > -a - b \Rightarrow c(a + b) < -(a + b)^2 \Rightarrow ab + c(a + b) < ab - (a + b)^2 = -(a^2 + b^2 + ab)$
$$\Rightarrow ab + bc + ca < -\left[\left(b + \frac{a}{2}\right)^2 + \frac{3a^2}{4}\right] < 0 \quad \text{(mâu thuẫn với (2))}.$$

Vậy $(4)$ đúng, tức là $a, b, c > 0$ (đpcm).

**Ví dụ 2.** Chứng minh rằng có ít nhất một trong ba bất đẳng thức sau là sai:
$$|x| < |y - z|,\quad |y| < |z - x|,\quad |z| < |x - y|$$
với mọi $x, y, z \in \mathbb{R}$.

*(Đề thi học sinh giỏi Matxcơva – 1986).*

*Giải.* Giả sử cả $3$ bất đẳng thức đã cho là đúng
$$\Rightarrow \begin{cases} |x| < |y - z| \\ |y| < |z - x| \\ |z| < |x - y| \end{cases} \Rightarrow \begin{cases} x^2 < (y - z)^2 \\ y^2 < (z - x)^2 \\ z^2 < (x - y)^2 \end{cases}$$
$$\Rightarrow \begin{cases} x^2 - (y - z)^2 < 0 \\ y^2 - (z - x)^2 < 0 \\ z^2 - (x - y)^2 < 0 \end{cases} \Rightarrow \begin{cases} (x + y - z)(x + z - y) < 0 \\ (y + z - x)(y + x - z) < 0 \\ (z + x - y)(z + y - x) < 0 \end{cases}$$

Nhân theo từng vế của $3$ BĐT trên ta được:
$$(x + y - z)^2 (y + z - x)^2 (z + x - y)^2 < 0,$$
điều này là vô lí. Vậy điều giả sử sai $\Rightarrow$ đpcm.

**Ví dụ 3.** Cho $0 < a, b, c < 2$. Chứng minh rằng:
$$\min\{a(2 - b),\; b(2 - c),\; c(2 - a)\} \le 1.$$

*Giải.* Giả sử $\min\{a(2 - b),\; b(2 - c),\; c(2 - a)\} > 1$
$$\Rightarrow \begin{cases} a(2 - b) > 1 \\ b(2 - c) > 1 \\ c(2 - a) > 1 \end{cases} \Rightarrow a(2 - a)b(2 - b)c(2 - c) > 1 \qquad (1).$$

Mặt khác theo bất đẳng thức Côsi cho $2$ số dương ta có:
$$\begin{cases} 0 < a(2 - a) \le \left(\dfrac{a + 2 - a}{2}\right)^2 = 1 \\ 0 < b(2 - b) \le \left(\dfrac{b + 2 - b}{2}\right)^2 = 1 \\ 0 < c(2 - c) \le \left(\dfrac{c + 2 - c}{2}\right)^2 = 1 \end{cases}$$
$$\Rightarrow a(2 - a)b(2 - b)c(2 - c) \le 1 \quad \text{(mâu thuẫn với (1))}.$$

Vậy điều giả sử sai $\Rightarrow$ đpcm.

**Ví dụ 4.** Cho các số dương $a, b, c$ thỏa mãn $abc = 1$. Chứng minh rằng:
$$S = \left(a - 1 + \frac{1}{b}\right)\left(b - 1 + \frac{1}{c}\right)\left(c - 1 + \frac{1}{a}\right) \le 1.$$

*(Đề thi vô địch toán quốc tế – 2000).*

*Giải.* Giả sử $S > 1 \Rightarrow S^2 > 1$.

Ta có:
$$\begin{aligned}
S &= \left(a - 1 + \frac{1}{b}\right)\left(b - 1 + \frac{1}{c}\right)\left(c - 1 + \frac{1}{a}\right) \\
&= (a - 1 + ac)(b - 1 + ab)(c - 1 + bc) \\
&= (a - abc + ac)(b - abc + ab)(c - abc + bc) \\
&= a(1 - bc + c)\,b(1 - ac + a)\,c(1 - ab + b) \\
&= (1 - bc + c)(1 - ac + a)(1 - ab + b) && (1) \\
&= (abc - bc + c)(abc - ac + a)(abc - ab + b) \\
&= c(ab - b + 1)\,a(bc - c + 1)\,b(ac - a + 1) \\
&= (ab - b + 1)(bc - c + 1)(ac - a + 1). && (2)
\end{aligned}$$

Tách riêng $(1)$ và $(2)$ được
$$\begin{cases} S = (1 - bc + c)(1 - ac + a)(1 - ab + b) & (1) \\ S = (1 + bc - c)(1 + ac - a)(1 + ab - b) & (2) \end{cases}$$
$$\Rightarrow S^2 = \left[1 - (bc - c)^2\right]\left[1 - (ac - a)^2\right]\left[1 - (ab - b)^2\right].$$

Do
$$\begin{cases} S^2 > 1 \\ 1 - (bc - c)^2 \le 1,\; 1 - (ac - a)^2 \le 1,\; 1 - (ab - b)^2 \le 1 \end{cases}$$
$\Rightarrow$ Trong $3$ số $1 - (bc - c)^2$, $1 - (ac - a)^2$, $1 - (ab - b)^2$ phải có $2$ số âm và $1$ số dương (vì nếu có cả $3$ số dương thì $S^2 \le 1$). Không mất tính tổng quát giả sử:
$$\begin{cases} 1 - (bc - c)^2 > 0 & (3) \\ 1 - (ac - a)^2 < 0 & (4) \\ 1 - (ab - b)^2 < 0 \end{cases}$$

Từ $(3) \Rightarrow \begin{cases} (1 + bc - c)(1 - bc + c) > 0 \\ (1 + bc - c) + (1 - bc + c) = 2 > 0 \end{cases} \Rightarrow \begin{cases} 1 + bc - c > 0 & (5) \\ 1 - bc + c > 0 & (6) \end{cases}$

Từ $(5) \Rightarrow abc + bc - c > 0 \Rightarrow c(ab + b - 1) > 0 \Rightarrow ab + b - abc > 0 \Rightarrow b(a + 1 - ac) > 0 \Rightarrow a + 1 - ac > 0$.

Từ đó và $(4)$:
$$(1 + a - ac)(1 - a + ac) < 0 \Rightarrow 1 - a + ac < 0 \qquad (7).$$

Từ $(5)$ và $(7) \Rightarrow (1 - c + bc)(1 - a + ac) < 0$.

Từ đó và $(2)$ có
$$S = (1 - c + bc)(1 - a + ac)(1 - b + ab) > 1 > 0$$
$$\Rightarrow 1 - b + ab < 0 \Rightarrow abc - b + ab < 0 \Rightarrow b(ac - 1 + a) < 0$$
$$\Rightarrow ac - abc + a < 0 \Rightarrow a(c - bc + 1) < 0 \Rightarrow 1 - bc + c < 0 \quad \text{(mâu thuẫn với (6))}.$$

Vậy phải có $S \le 1$ (đpcm).

## Bài tập

1) Cho $0 < a, b, c < 1$. Chứng minh rằng có ít nhất một bất đẳng thức sau là sai:
$$a(1 - b) > \frac{1}{4},\quad b(1 - c) > \frac{1}{4},\quad c(1 - a) > \frac{1}{4}.$$

2) Cho $a + b = 2cd$. Chứng minh rằng ít nhất một bất đẳng thức sau là đúng: $c^2 \ge a$, $d^2 \ge b$.

3) Giải hệ bất phương trình:
$$\begin{cases} |x| < |y - z + t| \\ |y| < |x - z + t| \\ |z| < |x - y + t| \\ |t| < |x - y + z| \end{cases}$$
*(Đề thi HS giỏi Matxcơva – 1986).*

4) Các số thực $a, b, c, x, y, z$ thỏa mãn điều kiện $\begin{cases} a > 0 \\ (b - 1)^2 - 4ac < 0 \end{cases}$. Chứng minh rằng có ít nhất một trong các bất đẳng thức sau là sai:
$$ax^2 + bx + c \le y,\quad ay^2 + by + c \le z,\quad az^2 + bz + c \le x.$$

5) Cho các số $a, b, c, A, B, C$ thỏa mãn $\begin{cases} aC - 2bB + cA = 0 \\ ac - b^2 > 0 \end{cases}$. Chứng minh rằng: $AC - B^2 \le 0$.

> **Đính chính:** Trong bài *Phương pháp đơn giản giải bài toán quân mã đi tuần* THTT số 286 (4–2001) có một số lỗi do biên tập. Xin bạn đọc vui lòng sửa lại theo chữ in đậm:
> - Trang 23 dòng 3–6: *"Nếu $CT(\alpha)$ có hai đầu mút $a$ và $b$ của một cạnh lần lượt kề với hai đỉnh $c, d$ không thuộc $(\alpha)$ (h.2), thì bằng cách lập **cạnh $(a - c)$ và cạnh $(b - d)$ sau đó cắt cạnh $(a - b)$**, ta được $LT(c - d)$..."*
> - Trang 23 dòng 8–10: *"...Ta gọi đây là **phép cắt nối** ở cắt $CT(\alpha)$ và nối với các đỉnh $c, d$ thành $LT(c - d)$..."*
> - Bìa 3 hình 5: Đề nghị xóa bỏ các số ở bên phải và ở phía dưới hình vuông bàn cờ.
>
> Thành thật xin lỗi tác giả và bạn đọc. — *THTT*
