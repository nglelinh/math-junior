---
layout: thtt_article
title: "Chứng minh bất đẳng thức có điều kiện bằng phương pháp «cân bằng bậc»"
slug: "08-chung-minh-bat-dang-thuc-co-dieu-kien-bang-phuong-phap-can-bang-bac"
section: "Dành cho các bạn chuẩn bị thi đại học"
author: "Nguyễn Hoài Chương – Trịnh Bằng Giang (GV trường THPT Nguyễn Thượng Hiền, TP Hồ Chí Minh)"
issue: 274
month: "04"
year: 2000
magazine_pages: "8–9"
pages: "8–9"
lang: vi
permalink: /thtt/274/08-chung-minh-bat-dang-thuc-co-dieu-kien-bang-phuong-phap-can-bang-bac/
---

Trong bài viết này chúng tôi giới thiệu một phương pháp chứng minh một dạng bất đẳng thức (BĐT) khó: bất đẳng thức có điều kiện đối với các biến thường thấy xuất hiện trong đề thi vào Đại học.

Trước hết ta cần lưu ý:

**Định nghĩa.** Đa thức $f(x, y)$ của hai biến $x, y$ được gọi là đa thức đẳng cấp bậc $n$ (hay đồng bậc $n$) nếu có dạng
$$f(x, y) = a_0 x^n + a_1 x^{n-1} y^1 + a_2 x^{n-2} y^2 + \dots + a_{n-1} x^1 y^{n-1} + a_n y^n$$
trong đó $a_0, a_1, a_2, \dots, a_n$ là các số thực.

**Thí dụ.**

a) $x^3 + x^2 y + y^3$ là đa thức đẳng cấp bậc $3$.

b) $x^4 - x^3 y + y^4 - x^2 - y^2$ không là đa thức đẳng cấp.

*Ghi chú:* Đối với đa thức ba biến $f(x, y, z)$, ta cũng có các định nghĩa tương tự, nghĩa là tổng các số mũ của ba biến trong mỗi đơn thức là như nhau.

**Nguyên tắc thực hiện:** *Nếu vế trái (VT) và vế phải (VP) của bất đẳng thức cần chứng minh là hai đa thức đẳng cấp nhưng khác bậc thì ta cần tìm cách biến đổi sao cho $2$ vế của BĐT cần chứng minh có cùng bậc.*

Nguyên tắc trên được cụ thể hóa qua các ví dụ dưới đây.

## Các thí dụ

**Thí dụ 1.** *Cho $a + b = 2$. Chứng minh rằng*
$$a^4 + b^4 \ge a^3 + b^3. \qquad (1)$$

Trong BĐT cần chứng minh ta thấy VT bậc $4$, VP bậc $3$, vậy giữa hai vế có sự chênh lệch $1$ bậc.

Để cân bằng bậc, ta nhân $2$ vế cho $2$, sau đó thay số $2$ ở VP bằng $a + b$, như vậy là ta đã làm cho VP tăng lên $1$ bậc, khi đó bậc của hai vế sẽ bằng nhau.

**Giải.**
$$\begin{aligned}
(1) &\iff 2(a^4 + b^4) \ge 2(a^3 + b^3) \\
&\iff 2(a^4 + b^4) \ge (a + b)(a^3 + b^3) \\
&\iff (a^3 - b^3)(a - b) \ge 0 \\
&\iff (a - b)^2 \left[\left(a + \frac{b}{2}\right)^2 + \frac{3b^2}{4}\right] \ge 0 \quad (\text{hiển nhiên}).
\end{aligned}$$

**Thí dụ 2.** *(Học viện Công nghệ Bưu chính Viễn thông năm 1998–1999)*

*Cho $a + b + c = 3$. Chứng minh rằng*
$$a^4 + b^4 + c^4 \ge a^3 + b^3 + c^3. \qquad (2)$$

**Giải.**
$$\begin{aligned}
(2) &\iff 3(a^4 + b^4 + c^4) \ge 3(a^3 + b^3 + c^3) \\
&\iff 3(a^4 + b^4 + c^4) \ge (a + b + c)(a^3 + b^3 + c^3) \\
&\iff (a - b)(a^3 - b^3) + (b - c)(b^3 - c^3) + (c - a)(c^3 - a^3) \ge 0.
\end{aligned}$$
Điều này hiển nhiên vì $(x - y)(x^3 - y^3) \ge 0$, $\forall x, y \in \mathbb{R}$ (xem phần cuối thí dụ 1).

**Thí dụ 3.** *Cho $x > 0, y > 0$ và $x^3 + y^3 = x - y$. Chứng minh rằng $x^2 + y^2 < 1$.* $(3)$

**Phân tích:** Trong BĐT cần chứng minh ta thấy VT bậc $2$, VP bậc $0$, độ chênh lệch là $2$.

Từ giả thiết $x^3 + y^3 = x - y$, suy ra cách tạo cân bằng bậc là nhân VT với $(x - y)$ và nhân VP với $(x^3 + y^3)$.

**Giải.** Vì $x > 0, y > 0$ nên $x^3 + y^3 > 0$, vậy:
$$\begin{aligned}
(3) &\iff (x - y)(x^2 + y^2) < x^3 + y^3 \\
&\iff x^3 + xy^2 - yx^2 - y^3 < x^3 + y^3 \\
&\iff 0 < y(2y^2 - xy + x^2) \\
&\iff 0 < y\left[\frac{7y^2}{4} + \left(\frac{y}{2} - x\right)^2\right].
\end{aligned}$$
(Điều này là hiển nhiên vì $y > 0$.)

**Thí dụ 4.** *(Đại học Quốc gia Hà Nội, khối A, năm học 1998–1999)*

*Giả sử phương trình $x^3 - x^2 + ax + b = 0$ có $3$ nghiệm thực phân biệt. Chứng minh rằng*
$$a^2 + 3b > 0. \qquad (4)$$

**Giải.** Giả sử $x, y, z$ là $3$ nghiệm thực phân biệt của phương trình $x^3 - x^2 + ax + b = 0$. Theo định lí Viét, ta có:
$$\begin{cases} x + y + z = 1 \\ xy + yz + xz = a \\ xyz = -b. \end{cases}$$
Vậy
$$\begin{aligned}
(4) &\iff (xy + yz + zx)^2 > 3xyz \\
&\iff (xy + yz + zx)^2 > 3xyz(x + y + z) \\
&\iff (xy - yz)^2 + (yz - zx)^2 + (zx - xy)^2 > 0. \qquad (*)
\end{aligned}$$
Ta luôn có:
$$(xy - yz)^2 + (yz - zx)^2 + (zx - xy)^2 \ge 0. \qquad (**)$$
Dấu bằng xảy ra khi và chỉ khi:
$$xy - yz = 0, \quad yz - zx = 0, \quad zx - xy = 0$$
$$\iff y(x - z) = 0, \quad z(y - x) = 0, \quad x(z - y) = 0. \qquad (***)$$
Vì $x, y, z$ phân biệt, nên $(x - y) \ne 0$, $(y - z) \ne 0$, $(z - x) \ne 0$.

Do đó: $(***) \iff y = 0, z = 0, x = 0$, điều này trái với giả thiết $x, y, z$ phân biệt. Vậy không thể xảy ra dấu bằng trong $(**)$, suy ra $(*)$ đúng.

Trên đây ta đã đề cập một số ví dụ minh họa việc sử dụng phương pháp cân bằng bậc để chứng minh bất đẳng thức. Ngoài ra người ta còn dùng phương pháp này trong các bài toán về phương trình và hệ phương trình và một số dạng toán khác nữa. Xin mời các bạn làm thử các bài toán tương tự.

## Bài tập tự luyện

**Bài 1.** Cho $a + b \ge 2$. Chứng minh rằng $a^4 + b^4 \ge a^3 + b^3$.

**Bài 2.** *(ĐH Ngoại thương TP Hồ Chí Minh 1995–1996)*

Cho $x \ge 0, y \ge 0$ và $x^3 + y^3 = 2$. Chứng minh rằng $x^2 + y^2 \le 2$.

**Bài 3.** *(ĐH Y Dược TP Hồ Chí Minh 1992–1993)*

Cho $a + b \ge 2$. Chứng minh rằng $a^{n+1} + b^{n+1} \ge a^n + b^n$ ($\forall n \in \mathbb{N}$).
