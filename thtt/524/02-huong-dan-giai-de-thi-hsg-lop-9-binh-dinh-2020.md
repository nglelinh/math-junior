---
layout: thtt_article
title: "Hướng dẫn giải đề thi chọn học sinh giỏi cấp tỉnh lớp 9 tỉnh Bình Định năm 2020"
slug: "02-huong-dan-giai-de-thi-hsg-lop-9-binh-dinh-2020"
section: "Hướng dẫn giải đề thi"
author: "Bùi Văn Chi (21/2 Lê Hồng Phong, TP. Quy Nhơn, Bình Định) giới thiệu"
issue: 524
month: 2
year: 2021
magazine_pages: "8–9, 11"
pages: "8–9, 11"
lang: vi
permalink: /thtt/524/02-huong-dan-giai-de-thi-hsg-lop-9-binh-dinh-2020/
---

**Bài 1.**

1) Ta có:
$$\sqrt{13 + \sqrt{48}} = \sqrt{13 + 4\sqrt{3}} = \sqrt{(2\sqrt{3} + 1)^2} = 2\sqrt{3} + 1$$
$$\Rightarrow \sqrt{5 - \sqrt{13 + \sqrt{48}}} = \sqrt{5 - (2\sqrt{3} + 1)} = \sqrt{4 - 2\sqrt{3}} = \sqrt{(\sqrt{3} - 1)^2} = \sqrt{3} - 1$$
$$\Rightarrow \sqrt{3 + \sqrt{5 - \sqrt{13 + \sqrt{48}}}} - \sqrt{2 + \sqrt{3}} + 1 = \sqrt{3 + \sqrt{3} - 1} - \sqrt{2 + \sqrt{3}} + 1 = \sqrt{2 + \sqrt{3}} - \sqrt{2 + \sqrt{3}} + 1 = 1.$$

Do đó $a = 1$, suy ra
$$M = (4a^{2019} - 4a^{2018} + 1)^{2019} = (4 \cdot 1^{2019} - 4 \cdot 1^{2018} + 1)^{2019} = (4 - 4 + 1)^{2019} = 1.$$

2) Ta có: $\sqrt{12n^2 + 1} = a\ (a \in \mathbb{N}^*)$
$$\Leftrightarrow 12n^2 + 1 = a^2 \Leftrightarrow 12n^2 = a^2 - 1 \Leftrightarrow 12n^2 = (a - 1)(a + 1) \Leftrightarrow 3n \cdot 4n = (a - 1)(a + 1).$$

Vì vế phải là tích của hai số tự nhiên hơn kém $2$ đơn vị nên suy ra chỉ có trường hợp $4n = 3n + 2 \Leftrightarrow n = 2$ (thỏa mãn), các trường hợp còn lại đều không thỏa mãn. Khi đó:
$$2\sqrt{12n^2 + 1} + 2 = 2\sqrt{12 \cdot 2^2 + 1} + 2 = 2 \cdot 7 + 2 = 16 = 4^2$$
là số chính phương.

**Bài 2.**

1) Đặt $t = x + 10 \Leftrightarrow x = t - 10$. PT đã cho trở thành:
$$8(t - 10) - (t - 1)t(t + 1) = 0 \Leftrightarrow 8t - 80 - t^3 + t = 0 \Leftrightarrow t^3 - 9t + 80 = 0 \Leftrightarrow (t + 5)(t^2 - 5t + 16) = 0$$
$$\Leftrightarrow \left[\begin{array}{l} t + 5 = 0 \\ t^2 - 5t + 16 = 0\ (\text{vô nghiệm}) \end{array}\right. \Leftrightarrow t = -5.$$

Khi đó $x = t - 10 = -5 - 10 = -15$. Vậy PT đã cho có một nghiệm $x = -15$.

2) Ta có: $\Delta = m^2(m - 2)^2 + 4(m - 1)^2 > 0,\ \forall m$.

Do đó PT đã cho có hai nghiệm phân biệt $x_1, x_2$. Theo hệ thức Viète ta có:
$$x_1 + x_2 = m(m - 2);\quad x_1 x_2 = -(m - 1)^2.$$

Thay vào điều kiện bài toán $2\sqrt{x_1 + x_2 - 2(m - 2)} - 3\sqrt{-x_1 x_2} \ge 1$, ta có:
$$2\sqrt{m(m - 2) - 2(m - 2)} - 3\sqrt{(m - 1)^2} \ge 1 \Leftrightarrow 2\sqrt{(m - 2)^2} - 3\sqrt{(m - 1)^2} \ge 1$$
$$\Leftrightarrow 2|m - 2| - 3|m - 1| \ge 1 \quad (1).$$

Xét $3$ trường hợp:
- $m < 1$: Khi đó $(1) \Leftrightarrow -2(m - 2) + 3(m - 1) \ge 1 \Leftrightarrow m + 1 \ge 1 \Leftrightarrow m \ge 0$. Kết hợp điều kiện $m < 1$ ta có: $0 \le m < 1\ (*)$.
- $m > 2$: Khi đó $(1) \Leftrightarrow 2(m - 2) - 3(m - 1) \ge 1 \Leftrightarrow -m - 1 \ge 1 \Leftrightarrow m \le -2$: không thỏa mãn.
- $1 \le m \le 2$: Khi đó $(1) \Leftrightarrow -2(m - 2) - 3(m - 1) \ge 1 \Leftrightarrow -5m + 7 \ge 1 \Leftrightarrow m \le \dfrac{6}{5}$. Kết hợp điều kiện ta có: $1 \le m \le \dfrac{6}{5}\ (**)$.

Kết hợp $(*)$ và $(**)$ ta có kết quả: $0 \le m \le \dfrac{6}{5}$.

**Bài 3.** Trước hết ta chứng minh BĐT phụ: Với $a, b, c > 0$ thì:
$$a(a - b)(a - c) + b(b - c)(b - a) + c(c - a)(c - b) \ge 0 \quad (1).$$

Vì $a, b, c$ có vai trò như nhau nên không mất tính tổng quát, giả sử $a \ge b \ge c > 0$.

Khi đó $c(c - a)(c - b) \ge 0\ (2)$. Ta cần chứng minh:
$$a(a - b)(a - c) + b(b - c)(b - a) \ge 0 \quad (3).$$

Biến đổi vế trái của $(3)$:
$$a(a - b)(a - c) + b(b - c)(b - a) = (a - b)[a(a - c) - b(b - c)] = (a - b)(a^2 - ac - b^2 + bc)$$
$$= (a - b)(a - b)(a + b - c) = (a - b)^2(a + b - c) \ge 0.$$

Từ $(2)$ và $(3)$ suy ra BĐT $(1)$ được chứng minh.

Khai triển BĐT $(1)$ và thực hiện các phép biến đổi ta có:
$$a^3 - a^2 b - a^2 c + abc + b^3 - b^2 a - b^2 c + abc + c^3 - c^2 a - c^2 b + abc \ge 0$$
$$\Leftrightarrow (a^3 + b^3) + c^3 - a^2 b - a^2 c - b^2 a - b^2 c - c^2 a - c^2 b + 3abc \ge 0$$
$$\Leftrightarrow (a + b)^3 - 3ab(a + b) + c^3 - a^2 b - a^2 c - b^2 a - b^2 c - c^2 a - c^2 b + 3abc \ge 0$$
$$\Leftrightarrow (a + b + c)^3 - 3(a + b)c(a + b + c) - 3ab(a + b + c) + 3abc + 3abc - a^2 b - a^2 c - b^2 a - b^2 c - c^2 a - c^2 b \ge 0$$
$$\Leftrightarrow (a + b + c)^3 - 3(a + b + c)(ab + bc + ca) + 6abc \ge a^2 b + a^2 c + b^2 a + b^2 c + c^2 a + c^2 b$$
$$\Leftrightarrow (a + b + c)^3 - 3(a + b + c)(ab + bc + ca) + 6abc \ge ab(a + b) + bc(b + c) + ca(c + a)$$
$$\Leftrightarrow (a + b + c)^3 - 3(a + b + c)(ab + bc + ca) + 6abc \ge ab(a + b + c - c) + bc(b + c + a - a) + ca(a + b + c - b)$$
$$\Leftrightarrow (a + b + c)^3 - 3(a + b + c)(ab + bc + ca) + 6abc \ge (a + b + c)(ab + bc + ca) - 3abc$$
$$\Leftrightarrow (a + b + c)^3 - 4(a + b + c)(ab + bc + ca) + 9abc \ge 0 \quad (2).$$

Đặt $p = a + b + c;\ q = ab + bc + ca;\ r = abc\ (p, q, r > 0)$.

Ta có: $(2) \Leftrightarrow p^3 - 4pq + 9r \ge 0 \Leftrightarrow 9r \ge p(4q - p^2)$.

Bằng cách thay $3$ số $a, b, c > 0$ bởi $3$ số $x, y, z > 0$ và đặt $p = x + y + z,\ q = xy + yz + zx,\ r = xyz$, ta cũng có BĐT:
$$9r \ge p(4q - p^2) \quad (3).$$

Trở lại BĐT ở đề bài, đặt $x = \dfrac{1}{a};\ y = \dfrac{1}{b};\ z = \dfrac{1}{c} \Rightarrow x, y, z > 0$ và $xyz = 1 \Rightarrow r = xyz = 1$. Thay $r = 1$ vào BĐT $(3)$ ta có:
$$9 \ge p(4q - p^2) \Leftrightarrow 4q - p^2 \le \frac{9}{p} \quad (4).$$

Vì vậy BĐT ở đề bài cần chứng minh tương đương với:
$$x^2 + y^2 + z^2 + 3 \ge 2\left(\frac{1}{x} + \frac{1}{y} + \frac{1}{z}\right) \Leftrightarrow x^2 + y^2 + z^2 + 3 \ge 2(xy + yz + zx)$$
$$\Leftrightarrow (x + y + z)^2 - 2(xy + yz + zx) + 3 \ge 2(xy + yz + zx) \Leftrightarrow (x + y + z)^2 + 3 \ge 4(xy + yz + zx)$$
$$\Leftrightarrow p^2 + 3 \ge 4q \quad (5).$$

Mặt khác, theo BĐT Cauchy ta có: $x + y + z \ge 3\sqrt[3]{xyz} = 3 \Leftrightarrow p \ge 3$.

Với $p \ge 3$, BĐT $(4) \Leftrightarrow 4q - p^2 \le \dfrac{9}{3} = 3 \Leftrightarrow 4q \le p^2 + 3 \Rightarrow$ BĐT $(5)$ đúng $\Rightarrow$ BĐT ở đề bài được chứng minh. Vậy
$$\frac{1}{a^2} + \frac{1}{b^2} + \frac{1}{c^2} + 3 \ge 2(a + b + c).$$
Dấu "$=$" xảy ra khi $a = b = c = 1$.

**Bài 4.**

1) Gọi $D, E, F$ lần lượt là trung điểm của các cạnh $BC, CA, AB$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/524/figures/fig-02-1.svg' | relative_url }}" alt="Hình vẽ Bài 4 ý 1: Tam giác ABC, điểm M và các hình bình hành đối xứng">
</figure>

Ta có $MAC_1B$ là hình bình hành $\Rightarrow MA = BC_1,\ MA \parallel BC_1$ và $AC_1 = MB,\ AC_1 \parallel MB$.

$MAB_1C$ là hình bình hành nên $MA = CB_1,\ MA \parallel B_1C$.

Từ đó suy ra $BCB_1C_1$ là hình bình hành nên hai đường chéo $BB_1$ và $CC_1$ cắt nhau tại trung điểm $H$ của mỗi đường.

$MBA_1C$ là hình bình hành nên $MB = CA_1,\ MB \parallel CA_1 \Rightarrow AC_1 = CA_1,\ AC_1 \parallel CA_1$.

Từ đó suy ra $AC_1A_1C$ là hình bình hành nên hai đường chéo $CC_1$ và $AA_1$ cắt nhau tại trung điểm mỗi đường. Vậy $A, H, A_1$ thẳng hàng.

2) a) Gọi $H$ là giao điểm hai đường cao $BB'$ và $CC'$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/524/figures/fig-02-2.svg' | relative_url }}" alt="Hình vẽ Bài 4 ý 2: Đường tròn (O) ngoại tiếp tam giác ABC có góc A bằng 45 độ">
</figure>

Tam giác $ABB'$ vuông tại $B'$ có $\widehat{A} = 45^\circ$ nên vuông cân, do đó $B'A = B'B$. Mặt khác, $OA = OB$ nên $OB'$ là đường trung trực của $AB \Rightarrow OB' \perp AB$. Mặt khác, $CC' \perp AB$ nên $OB' \parallel CC'$ hay $OB' \parallel HC'\ (1)$. Lập luận tương tự ta có $OC' \parallel HB'\ (2)$.

Từ $(1), (2)$ suy ra $OB'HC'$ là hình bình hành, do đó $\widehat{B'HC'} = \widehat{B'OC'}$. Vì $O$ và $O'$ đối xứng qua $B'C'$ nên $\widehat{B'OC'} = \widehat{B'O'C'}$, do đó $\widehat{B'HC'} = \widehat{B'O'C'}$.

Ta lại có tứ giác $AB'HC'$ nội tiếp có góc $\widehat{A} = 45^\circ$ nên $\widehat{B'HC'} = 135^\circ$. Do đó: $\widehat{B'O'C'} + \widehat{B'AC'} = 135^\circ + 45^\circ = 180^\circ \Leftrightarrow$ tứ giác $AB'O'C'$ nội tiếp.

Vậy $4$ điểm $A, C', O', B'$ cùng nằm trên một đường tròn.

b) Gọi $I$ là trung điểm của $BC$.

Ta có: $\widehat{BB'C} = \widehat{CC'B} = 90^\circ$ nên tứ giác $BC'B'C$ nội tiếp đường tròn tâm $I$, bán kính bằng $\dfrac{BC}{2} = \dfrac{a}{2}$.

Tam giác $ACC'$ vuông tại $C'$ có $\widehat{A} = 45^\circ$ nên $\widehat{ACC'} = 45^\circ$. Từ đó suy ra $\widehat{B'IC'} = 2\widehat{ACC'} = 90^\circ$ (cùng chắn cung $\stackrel{\frown}{B'C'}$).

Do đó tam giác $IB'C'$ vuông cân tại $I \Rightarrow B'C' = IB'\sqrt{2} = \dfrac{a\sqrt{2}}{2}$. Vậy $B'C' = \dfrac{a\sqrt{2}}{2}$.

**Bài 5.** Đặt $c = a + b - 2ab$
$$\Leftrightarrow c = a(1 - 2b) + \frac{1}{2}(2b - 1) + \frac{1}{2} = (1 - 2b)\left(a - \frac{1}{2}\right) + \frac{1}{2} = -2\left(b - \frac{1}{2}\right)\left(a - \frac{1}{2}\right) + \frac{1}{2}$$
$$\Leftrightarrow c - \frac{1}{2} = -2\left(a - \frac{1}{2}\right)\left(b - \frac{1}{2}\right).$$

Với bộ $n$ số thực $x_1; x_2; \dots; x_n\ (n \in \mathbb{N},\ n \ge 2)$, xét biểu thức:
$$f(x_1, x_2, \dots, x_n) = (-2)^{n-1}\left(x_1 - \frac{1}{2}\right)\left(x_2 - \frac{1}{2}\right)\cdots\left(x_n - \frac{1}{2}\right).$$

Khi xóa hai số $x_1, x_2$ bất kỳ trong dãy số trên và thay bằng số $x_1 + x_2 - 2x_1 x_2$, các số còn lại giữ nguyên thì giá trị của biểu thức $f$ không thay đổi. Gọi $t$ là số cuối cùng còn lại trên bảng. Ta có:
$$f(t) = f\left(\frac{1}{2020}; \frac{2}{2020}; \dots; \frac{2020}{2020}\right) = (-2)^{2019}\left(\frac{1}{2020} - \frac{1}{2}\right)\left(\frac{2}{2020} - \frac{1}{2}\right)\cdots\left(\frac{2020}{2020} - \frac{1}{2}\right).$$

Vì tích có thừa số $\left(\dfrac{1010}{2020} - \dfrac{1}{2}\right) = 0$ nên $f(t) = 0 \Leftrightarrow t - \dfrac{1}{2} = 0 \Leftrightarrow t = \dfrac{1}{2}$.

Vậy số cuối cùng còn lại trên bảng là $\dfrac{1}{2}$.
