---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 374)"
slug: "10-giai-bai-ky-truoc-374"
section: "Giải bài kì trước"
author: "Ban Biên tập THTT"
issue: 378
month: "12"
year: 2008
magazine_pages: "18–26"
pages: "18–26"
lang: vi
permalink: /thtt/378/10-giai-bai-ky-truoc-374/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/378/photos/banner-gbkt.webp' | relative_url }}" alt="Chuyên mục Giải bài kì trước">
</figure>

## Bài T1/374

*Tìm tất cả các bộ ba số tự nhiên $a, b, c$ nhỏ hơn $20$ và thoả mãn điều kiện $a(a + 1) + b(b + 1) = c(c + 1)$, trong đó $a$ là số nguyên tố và $b$ chia hết cho $3$.*

**Lời giải.** Từ giả thiết $a(a + 1) + b(b + 1) = c(c + 1)$ $(1)$, ta thấy ngay $1 < a \le c$ và $0 \le b < c \Rightarrow c - b > 0$.

Cũng từ $(1)$ có $a(a + 1) = c^2 - b^2 + c - b = (c - b)(c + b + 1)$ $(2)$. Vì $a$ là số nguyên tố nên $c - b$ hoặc $c + b + 1$ chia hết cho $a$.

1. Nếu $c - b$ chia hết cho $a$ thì $a \le c - b$ và từ $(2)$ có $c + b + 1 \le a + 1 \le c - b + 1 \Rightarrow b = 0$ và $a = c$. Ta có các nghiệm $(a ; b ; c)$ là $(a ; 0 ; a)$ với $a$ là số nguyên tố nhỏ hơn $20$.
2. Nếu $c + b + 1$ chia hết cho $a$, ta đặt $c + b + 1 = ka$ $(3)$ với $k$ nguyên dương, lúc đó do $b \ge 0$ và $c \ge a$ nên $k \ge 2$. Thay $(3)$ vào $(2)$, suy ra $a + 1 = k(c - b)$ $(4)$. Thay thế $a$ ở $(4)$ vào $(3)$ được
$$c + b + 1 = k^2(c - b) - k \Leftrightarrow 2b = k^2(c - b) - (c - b) - (k + 1) \Leftrightarrow 2b = (k + 1)((k - 1)(c - b) - 1). \qquad (5)$$

Vì $c - b \ge 1$ nên $(k + 1)(k - 2) \le 2b < 40 \Rightarrow k < 7$. Thay các giá trị $k$ với $2 \le k \le 6$ vào $(5)$:
- Với $k = 2$ và $b = 3m$, từ $(5)$ có $c = 5m + 1$: $m = 1 \Rightarrow (5 ; 3 ; 6)$ (thoả mãn); $m = 2 \Rightarrow a = 9$ (loại); $m = 3 \Rightarrow (13 ; 9 ; 16)$ (thoả mãn); $m \ge 4 \Rightarrow c > 20$.
- Với $k = 3$ và $b = 3m$, từ $(5)$ có $4c = 15m + 2 \Rightarrow m = 4t + 2$: $t = 0, m = 2 \Rightarrow (5 ; 6 ; 8)$ (thoả mãn); $t = 1 \Rightarrow c > 20$.
- Với $k = 4$ và $b = 3m$: $15c = 51m - 5$ (vô nghiệm vì $3 \mid 15, 3 \mid 51$ nhưng $3 \nmid 5$).
- Với $k = 5$ và $b = 3m$: $4c = 13m + 1 \Rightarrow m = 3 \Rightarrow a = 4$ (loại).
- Với $k = 6$ và $b = 3m$: $35c = 111m + 7 \Rightarrow 7 \mid m$, vô nghiệm với $m < 7$.

Tóm lại, bài toán có các nghiệm $(a ; b ; c)$ là $(2 ; 0 ; 2)$, $(3 ; 0 ; 3)$, $(5 ; 0 ; 5)$, $(7 ; 0 ; 7)$, $(11 ; 0 ; 11)$, $(13 ; 0 ; 13)$, $(17 ; 0 ; 17)$, $(19 ; 0 ; 19)$, $(5 ; 3 ; 6)$, $(5 ; 6 ; 8)$, $(13 ; 9 ; 16)$. $\square$ *(Việt Hải)*

## Bài T2/374

*Cho $f(n) = (n^2 + n + 1)^2 + 1$ với $n$ là số nguyên dương. Đặt $P_n = \dfrac{f(1)f(3)f(5)\dots f(2n - 1)}{f(2)f(4)f(6)\dots f(2n)}$. Chứng minh rằng $P_1 + P_2 + \dots + P_n < \dfrac{1}{2}$.*

**Lời giải.** Biến đổi $f(n) = ((n^2 + 1) + n)^2 + 1 = (n^2 + 1)^2 + 2n(n^2 + 1) + n^2 + 1 = (n^2 + 1)((n + 1)^2 + 1)$.

Suy ra
$$\frac{f(2n - 1)}{f(2n)} = \frac{((2n - 1)^2 + 1)(4n^2 + 1)}{(4n^2 + 1)((2n + 1)^2 + 1)} = \frac{(2n - 1)^2 + 1}{(2n + 1)^2 + 1}.$$

Do đó
$$P_n = \frac{1^2 + 1}{3^2 + 1}\cdot \frac{3^2 + 1}{5^2 + 1}\cdot \frac{5^2 + 1}{7^2 + 1}\cdots \frac{(2n - 1)^2 + 1}{(2n + 1)^2 + 1} = \frac{2}{(2n + 1)^2 + 1} = \frac{1}{2n^2 + 2n + 1} < \frac{1}{2n(n + 1)} = \frac{1}{2}\left(\frac{1}{n} - \frac{1}{n + 1}\right).$$

Vậy $P_1 + P_2 + \dots + P_n < \dfrac{1}{2}\left(1 - \dfrac{1}{n + 1}\right) < \dfrac{1}{2}$ (đpcm). $\square$ *(Nguyễn Xuân Bình)*

## Bài T3/374

*Tìm giá trị lớn nhất của biểu thức $T = \dfrac{(y + z)^2}{y^2 + z^2} - \dfrac{(x + z)^2}{x^2 + z^2}$, trong đó $x, y, z$ là các số thực thoả mãn điều kiện $x > y$; $z > 0$ và $z^2 \ge xy$.*

**Lời giải.** Ta có
$$T = 1 + \frac{2yz}{y^2 + z^2} - \left(1 + \frac{2xz}{x^2 + z^2}\right) = \frac{2z(y(x^2 + z^2) - x(y^2 + z^2))}{(y^2 + z^2)(x^2 + z^2)} = \frac{2z(x - y)(xy - z^2)}{(y^2 + z^2)(x^2 + z^2)} \le 0$$
(do $x > y, z > 0, z^2 \ge xy$). $T = 0 \Leftrightarrow z^2 = xy$. Vậy giá trị lớn nhất của $T$ bằng $0$, đạt được khi và chỉ khi $z^2 = xy$. $\square$ *(Trần Hữu Nam)*

## Bài T4/374

*Giải phương trình $\sqrt[3]{14 - x^3} + x = 2\left(1 + \sqrt{x^2 - 2x - 1}\right)$ $(1)$.*

**Lời giải.**
- **Cách 1.** Điều kiện $x^2 - 2x - 1 \ge 0$ $(2)$. PT $(1) \Leftrightarrow \sqrt[3]{14 - x^3} = 2\sqrt{x^2 - 2x - 1} + 2 - x$. Do $\sqrt{x^2 - 2x - 1} \ge 0$ nên $\sqrt[3]{14 - x^3} \ge 2 - x \Leftrightarrow 14 - x^3 \ge 8 - 12x + 6x^2 - x^3 \Leftrightarrow x^2 - 2x - 1 \le 0$ $(3)$. Từ $(2)$ và $(3)$ suy ra $x^2 - 2x - 1 = 0$, kết hợp $\sqrt[3]{14 - x^3} = 2 - x$ cho $x = 1 \pm \sqrt{2}$ (thử lại đều thoả mãn).
- **Cách 2.** Đặt $u = 2 - x$, $v = \sqrt{x^2 - 2x - 1}$ ($v \ge 0$), ta có $u^3 - 6v^2 = 14 - x^3$. Khi đó PT $(1)$ có dạng $\sqrt[3]{u^3 - 6v^2} = u + 2v \Leftrightarrow v\left(v^2 + 3(u + v)^2 + 3v\right) = 0$.
  - $v = 0 \Leftrightarrow x = 1 \pm \sqrt{2}$ (thoả mãn).
  - $v^2 + 3(u + v)^2 + 3v = 0 \Leftrightarrow u = v = 0$, vô nghiệm.

Vậy PT $(1)$ có hai nghiệm là $1 + \sqrt{2}$ và $1 - \sqrt{2}$. $\square$ *(Phạm Thị Bạch Ngọc)*

## Bài T5/374

*Giả sử $ABC$ là tam giác có ba góc nhọn nội tiếp đường tròn $(O ; R)$. Gọi $I, D, E$ là chân các đường cao lần lượt hạ từ $A, B, C$ xuống các cạnh $BC, CA, AB$. Chứng minh rằng chu vi tam giác $IDE$ không đổi khi $A, B, C$ thay đổi trên đường tròn $(O ; R)$ sao cho diện tích của tam giác $ABC$ luôn bằng $a^2$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/378/figures/fig-10-t5.svg' | relative_url }}" alt="Hình vẽ Bài T5/374">
  <figcaption>Hình vẽ Bài T5/374</figcaption>
</figure>

**Lời giải.** Tứ giác $BCDE$ nội tiếp (do $\widehat{BEC} = \widehat{BDC} = 90^\circ$) nên $\widehat{AED} = \widehat{ACB}$. Kéo dài $AO$ cắt đường tròn $(O ; R)$ tại $A'$. Ta có
$$\widehat{EAO} + \widehat{AED} = \widehat{BAA'} + \widehat{ACB} = \frac{1}{2}\operatorname{sđ}\widehat{BA'} + \frac{1}{2}\operatorname{sđ}\widehat{BA} = 90^\circ.$$
Từ đó suy ra $AO \perp DE$, do đó $S_{AEOD} = \dfrac{1}{2}AO \cdot DE = \dfrac{1}{2}R \cdot DE$. Tương tự, $S_{BEOI} = \dfrac{1}{2}R \cdot EI$, $S_{CDOI} = \dfrac{1}{2}R \cdot ID$.

Vậy $S_{ABC} = S_{AEOD} + S_{BEOI} + S_{CDOI} = \dfrac{1}{2}R(DE + EI + ID) \Rightarrow DE + EI + ID = \dfrac{2S_{ABC}}{R} = \dfrac{2a^2}{R}$, không đổi. $\square$

**Nhận xét.** Các bạn Thái Bảo Luật và Trần Thị Tuyết Kha (THCS Nguyễn Tất Thành, Phú Yên) đưa ra lời giải khác khá ngắn gọn dựa vào định lí sin: $EI = BH \cdot \sin\widehat{ABC} = \dfrac{(BD - HD)AC}{2R} = \dfrac{S_{ABC} - S_{HAC}}{R}$. *(Phan Thị Minh Nguyệt)*

## Bài T6/374

*Giải hệ phương trình*
$$\begin{cases} \sqrt{x^2 + 91} = \sqrt{y - 2} + y^2 \\ \sqrt{y^2 + 91} = \sqrt{x - 2} + x^2. \end{cases}$$

**Lời giải.** Điều kiện $x \ge 2, y \ge 2$. Dễ thấy $x = y = 2$ không là nghiệm. Với $x > 2$ và $y > 2$, trừ theo vế hai phương trình và nhân liên hợp ta được:
$$(x - y)\left(\frac{x + y}{\sqrt{x^2 + 91} + \sqrt{y^2 + 91}} + \frac{1}{\sqrt{y - 2} + \sqrt{x - 2}} + x + y\right) = 0 \Leftrightarrow x = y.$$

Thay $x = y$ vào phương trình thứ nhất: $\sqrt{x^2 + 91} - 10 = \sqrt{x - 2} - 1 + x^2 - 9$
$$\Leftrightarrow (x - 3)\left((x + 3)\left(\frac{1}{\sqrt{x^2 + 91} + 10} - 1\right) - \frac{1}{\sqrt{x - 2} + 1}\right) = 0 \Leftrightarrow x = 3$$
(do thừa số thứ hai luôn âm với $x > 2$). Vậy hệ phương trình đã cho có nghiệm duy nhất là $x = y = 3$. $\square$ *(Nguyễn Anh Dũng)*

## Bài T7/374

*Cho các số thực dương $a, b, c$ thỏa mãn điều kiện $4(a + b + c) - 9 = 0$. Tìm giá trị lớn nhất của biểu thức*
$$S = \left(a + \sqrt{a^2 + 1}\right)^b \left(b + \sqrt{b^2 + 1}\right)^c \left(c + \sqrt{c^2 + 1}\right)^a.$$

**Lời giải.** Ta có $\ln S = b\ln\left(a + \sqrt{a^2 + 1}\right) + c\ln\left(b + \sqrt{b^2 + 1}\right) + a\ln\left(c + \sqrt{c^2 + 1}\right)$.

Xét hàm số $f(x) = \ln\left(x + \sqrt{x^2 + 1}\right)$, $x > 0$. Ta có $f'(x) = \dfrac{1}{\sqrt{x^2 + 1}} \Rightarrow f'\left(\dfrac{3}{4}\right) = \dfrac{4}{5}$. Tiếp tuyến $(d)$ của đồ thị $(C)$ tại $\left(\dfrac{3}{4} ; \ln 2\right)$ là $y = \dfrac{4}{5}x + \ln 2 - \dfrac{3}{5}$.

Lại có $f''(x) = \dfrac{-x}{(x^2 + 1)\sqrt{x^2 + 1}} < 0$, $\forall x > 0$, nên đồ thị $(C)$ lồi (lõm xuống) trên $(0 ; +\infty)$. Do đó $\ln\left(x + \sqrt{x^2 + 1}\right) \le \dfrac{4}{5}x + \ln 2 - \dfrac{3}{5}$, $\forall x > 0$.

Áp dụng cho $a, b, c$ rồi nhân lần lượt với $b, c, a$ và cộng theo vế:
$$\ln S \le \frac{4}{5}(ab + bc + ca) + \left(\ln 2 - \frac{3}{5}\right)(a + b + c) \le \frac{4}{5}\cdot \frac{(a + b + c)^2}{3} + \left(\ln 2 - \frac{3}{5}\right)(a + b + c) = \frac{9}{4}\ln 2.$$

Đẳng thức xảy ra khi và chỉ khi $a = b = c = \dfrac{3}{4}$. Vậy giá trị lớn nhất của $S$ là $4\sqrt[4]{2}$. $\square$

**Nhận xét.** Chỉ có hai bạn cho lời giải đúng (Nguyễn Sơn Tùng — THPT Ngô Quyền, Ba Vì và Phạm Văn Cảnh — THPT chuyên Lê Hồng Phong, Nam Định), cả hai đều dùng BĐT Jensen cho hàm $f(x) = \ln\left(x + \sqrt{x^2 + 1}\right)$. *(Nguyễn Thanh Hồng)*

## Bài T8/374

*Cho tam giác $ABC$ nội tiếp đường tròn tâm $O$, ngoại tiếp đường tròn tâm $I$ và góc $\widehat{AIO} = 90^\circ$. Chứng minh rằng diện tích tam giác $ABC$ nhỏ hơn $\dfrac{3\sqrt{3}}{4}AI^2$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/378/figures/fig-10-t8.svg' | relative_url }}" alt="Hình vẽ Bài T8/374">
  <figcaption>Hình vẽ Bài T8/374</figcaption>
</figure>

**Lời giải.** Giả sử $R, r$ lần lượt là bán kính đường tròn ngoại tiếp, nội tiếp $\triangle ABC$ ($BC = a, AC = b, AB = c$). Từ $\widehat{AIO} = 90^\circ$ suy ra $OI^2 = R^2 - AI^2$. Theo hệ thức Euler $OI^2 = R^2 - 2Rr$, suy ra $AI^2 = 2Rr$ $(1)$.

Lại vì $S_{ABC} = \dfrac{abc}{4R} = \dfrac{(a + b + c)r}{2}$, nên $\dfrac{a + b + c}{abc} = \dfrac{1}{2Rr}$ $(2)$.

Từ $(1)$ và $(2)$ thu được
$$\frac{1}{bc} + \frac{1}{ac} + \frac{1}{ab} = \frac{1}{AI^2} \Rightarrow \frac{\sin A}{bc\sin A} + \frac{\sin B}{ac\sin B} + \frac{\sin C}{ab\sin C} = \frac{1}{AI^2}.$$
Do đó $\dfrac{2S_{ABC}}{AI^2} = \sin A + \sin B + \sin C \le \dfrac{3\sqrt{3}}{2}$ $(3)$. Do $\widehat{AIO} = 90^\circ$ nên tam giác $ABC$ không đều, dấu đẳng thức không xảy ra. Vậy $S_{ABC} < \dfrac{3\sqrt{3}}{4}AI^2$. $\square$ *(Hồ Quang Vinh)*

## Bài T9/374

*Cho $a, b, n$ là những số nguyên dương, $b > 1$ và $a$ chia hết cho $b^n - 1$. Chứng minh rằng khi biểu diễn số $a$ trong hệ cơ số $b$ thì được số chứa ít nhất $n$ chữ số khác $0$.*

**Lời giải** *(theo bạn Lưu Văn Đan, 11A1, khối THPT chuyên ĐHKHTN, ĐHQG Hà Nội).*

Gọi $\mathcal{A} = \{a \in \mathbb{N}^* \mid a \;\vdots\; (b^n - 1)\}$. Giả sử $s(a)$ là số chữ số khác $0$ của $a \in \mathcal{A}$ trong biểu diễn cơ số $b$. Đặt $s = \min s(a)$ và $\mathcal{H} = \{a \in \mathcal{A} : s(a) = s\}$. Trong tập $\mathcal{H}$ ta chọn số $A$ có tổng các chữ số trong biểu diễn cơ số $b$ là bé nhất.

Giả sử $A = \sum_{i=1}^s a_i b^{n_i}$ với $n_1 > n_2 > \dots > n_s$ và $a_i \in \{1, 2, \dots, b - 1\}$.

Ta chứng minh $n_i \not\equiv n_j \pmod{n}$ với $i \ne j$. Giả sử $n_i \equiv n_j \equiv r \pmod{n}$ ($0 \le r \le n - 1$). Xét $B = A - a_i b^{n_i} - a_j b^{n_j} + (a_i + a_j)b^{nn_1 + r}$. Ta có $A - B \;\vdots\; (b^n - 1)$ nên $B \in \mathcal{A}$:
- Nếu $a_i + a_j \le b - 1$ thì $B$ có $s - 1$ chữ số khác $0$, mâu thuẫn tính nhỏ nhất của $s$.
- Nếu $b \le a_i + a_j < 2b$, đặt $a_i + a_j = b + q$ ($0 \le q < b$), khi đó tổng các chữ số của $B$ giảm đi $b - 1 > 0$, mâu thuẫn tính nhỏ nhất của tổng các chữ số của $A$.

Vậy $n_i \not\equiv n_j \pmod{n}$ ($i \ne j$), suy ra $s \le n$. Giả sử $s < n$, đặt $n_i \equiv r_i \pmod{n}$ ($0 \le r_i \le n - 1$). Xét $C = \sum_{i=1}^s a_i b^{r_i}$, ta có $C \in \mathcal{A}$, mặt khác $0 < C \le (b - 1)(b + b^2 + \dots + b^{n-1}) = b^n - b < b^n - 1$, mâu thuẫn. Vậy $s = n$. $\square$ *(Đặng Hùng Thắng)*

## Bài T10/374

*Cho các số thực $x, y, z$ thỏa mãn điều kiện $0 < z \le y \le x \le 8$ và $3x + 4y \ge \max\left\{xy ; \dfrac{1}{2}xyz - 8z\right\}$. Tìm giá trị lớn nhất của biểu thức $A = x^5 + y^5 + z^5$.*

**Lời giải.** Từ giả thiết ta có $\dfrac{8}{x} \ge 1$, $3x + 4y \ge xy \Rightarrow \dfrac{8}{x} + \dfrac{6}{y} \ge 2$, và $3x + 4y \ge \dfrac{1}{2}xyz - 8z \Rightarrow \dfrac{8}{x}\cdot \dfrac{6}{y} + \dfrac{6}{y}\cdot \dfrac{3}{z} + \dfrac{3}{z}\cdot \dfrac{8}{x} \ge 3$ $(1)$.

Đặt $a = \dfrac{8}{x}, b = \dfrac{6}{y}, c = \dfrac{3}{z}$, khi đó $a \ge 1$, $a + b \ge 2$, $ab + bc + ca \ge 3$. Biến đổi Abel:
$$8^5 + 6^5 + 3^5 = x^5 a^5 + y^5 b^5 + z^5 c^5 = (x^5 - y^5)a^5 + (y^5 - z^5)(a^5 + b^5) + z^5(a^5 + b^5 + c^5). \qquad (2)$$

Theo BĐT Cauchy cho $5$ số dương:
- $(a^5 + 4) + (b^5 + 4) \ge 5a + 5b \ge 10 \Rightarrow a^5 + b^5 \ge 2$.
- $a^5 + b^5 + 3 \ge 5ab$; cộng ba BĐT tương tự suy ra $a^5 + b^5 + c^5 \ge 3$.

Do đó từ $(2)$ và $x \ge y \ge z > 0$:
$$40787 = 8^5 + 6^5 + 3^5 \ge (x^5 - y^5)\cdot 1 + (y^5 - z^5)\cdot 2 + z^5 \cdot 3 = x^5 + y^5 + z^5.$$
Đẳng thức xảy ra khi và chỉ khi $x = 8, y = 6, z = 3$. Vậy $\max A = 40787$. $\square$ *(Nguyễn Minh Đức)*

## Bài T11/374

*Tìm tất cả các hàm số $f : \mathbb{R} \to \mathbb{R}$ thỏa mãn điều kiện $f(f(x) + y^2) = f^2(x) - f(x)f(y) + xy + x$ $(1)$.*

**Lời giải.** Từ $(1)$ thay $y$ bởi $-y$ ta được $f(f(x) + y^2) = f^2(x) - f(x)f(-y) - xy + x$ $(2)$. Kết hợp $(1)$ và $(2)$ suy ra $2xy = f(x)(f(y) - f(-y))$, $\forall x, y \in \mathbb{R}$ $(3)$.

Thay $x = y = -1$ vào $(1)$ ta được $f(f(-1) + 1) = 0$ $(4)$. Thay $x = f(-1) + 1$ vào $(3)$ nhận được $2(f(-1) + 1)y = 0, \forall y \in \mathbb{R} \Rightarrow f(-1) = -1$.

Thay $x = -1, y = 0$ vào $(1)$ được $f(0) = f(-1) = -1$ $(5)$. Thay $x = 0, y = -1$ vào $(1)$ được $f(0) = 1 + f(-1) = 0$ $(6)$. Từ $(5)$ và $(6)$ mâu thuẫn, suy ra không tồn tại hàm số thỏa mãn $(1)$. $\square$

**Nhận xét.** Nếu thay giả thiết $(1)$ bởi $f(f(x) + y^2) = f^2(y) - f(x)f(y) + xy + x$ thì tồn tại duy nhất hàm số $f(x) \equiv x$. *(Nguyễn Văn Mậu)*

## Bài T12/374

*Xét tứ giác $ABCD$ có các đường chéo cắt nhau ở $K$ và $\widehat{ABC} = \widehat{ADC} = 90^\circ$; $AC = AB + AD$. Chứng minh rằng bán kính đường tròn nội tiếp các tam giác $ABK, ADK$ bằng nhau.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/378/figures/fig-10-t12.svg' | relative_url }}" alt="Hình vẽ Bài T12/374">
  <figcaption>Hình vẽ Bài T12/374</figcaption>
</figure>

**Lời giải** *(theo bạn Trần Tuấn Anh, 11A1, THPT Thuận Thành 1, Bắc Ninh).*

Gọi $O$ là trung điểm của $AC$, tứ giác $ABCD$ nội tiếp đường tròn tâm $O$, đường kính $AC$. Trên $AC$ lấy các điểm $E, F$ sao cho $AE = AB$; $AF = AD$. Từ $AC = AB + AD$ dễ thấy $OE = OF$.

Lấy $M$ thuộc đoạn $KB$ sao cho $AM$ là phân giác của góc $\widehat{KAB}$ $(1)$. Lấy $P$ thuộc tia $AM$ sao cho $OP \parallel BD$. Lấy $Q$ trên tia đối của tia $OP$ sao cho $OQ = OP$.

Dễ thấy $BPQD$ là hình thang cân; $EPFQ$ là hình bình hành. Suy ra $DQ = BP = EP = FQ$. Do đó $\triangle ADQ = \triangle AFQ$ (c.c.c), suy ra $AQ$ là phân giác của góc $\widehat{KAD}$ $(2)$.

Gọi $N$ là giao điểm của $AQ$ và $KD$. Theo định lí Thales có $\dfrac{KM}{OP} = \dfrac{KN}{OQ}$, mà $OP = OQ$ nên $KM = KN$ $(3)$.

Từ $(1)$, $(2)$ và $(3)$, theo tính chất đường phân giác:
$$\frac{KA \cdot KB}{KA + AB} = \frac{KA \cdot KD}{KA + AD} \Rightarrow \frac{KB}{KD} = \frac{KA + AB}{KD + AD} \Rightarrow \frac{KB}{KD} = \frac{KA + AB + KB}{KD + AD + KD}. \qquad (4)$$
(Chú ý: $\dfrac{KB}{KD} = \dfrac{KA + AB}{KA + AD} = \dfrac{KA + AB + KB}{KA + AD + KD}$.) Gọi $S_1, S_2$; $p_1, p_2$; $r_1, r_2$ là diện tích, nửa chu vi, bán kính nội tiếp của $\triangle AKB, \triangle AKD$. Từ $(4)$ suy ra $\dfrac{S_1}{S_2} = \dfrac{2p_1}{2p_2} \Rightarrow \dfrac{p_1 r_1}{p_2 r_2} = \dfrac{p_1}{p_2} \Rightarrow r_1 = r_2$ (đpcm). $\square$ *(Nguyễn Minh Hà)*

## Bài L1/374

*Ba sợi dây cao su, một đầu được nối với nhau, còn đầu kia được kéo chậm ra theo các hướng khác nhau (h. 1). Tại một thời điểm nào đó, độ dài của ba dây bằng nhau và bằng $L_1 = 20\text{ cm}$. Sau đó các dây được kéo dãn dưới các góc khác nhau (h. 2). Trong trường hợp sau, độ dài của ba dây bằng nhau và bằng $L_2 = 30\text{ cm}$. Biết rằng độ dài tự nhiên của dây dài nhất bằng $l_3 = 15\text{ cm}$. Hãy tìm độ dài tự nhiên của hai dây kia và tỉ số độ cứng của các dây.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/378/figures/fig-10-l1-h1.svg' | relative_url }}" alt="Hình 1 — Bài L1/374">
  <figcaption>Hình 1</figcaption>
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/378/figures/fig-10-l1-h2.svg' | relative_url }}" alt="Hình 2 — Bài L1/374">
  <figcaption>Hình 2</figcaption>
</figure>

**Lời giải.**
- Trong trường hợp đầu (Hình 1): $\vec{F}_1 + \vec{F}_2 + \vec{F}_3 = \vec{0}$ và các góc đôi một bằng $120^\circ$ nên $F_1 = F_2 = F_3$, hay
$$k_1(L_1 - l_1) = k_2(L_1 - l_2) = k_3(L_1 - l_3). \qquad (1)$$
- Trong trường hợp sau (Hình 2): $\vec{F}'_1 + \vec{F}'_2 + \vec{F}'_3 = \vec{0}$. Chiếu lên hai trục ta được:
$$k_1(L_2 - l_1) = k_2(L_2 - l_2), \qquad (2)$$
$$\sqrt{2}\,k_1(L_2 - l_1) = k_3(L_2 - l_3). \qquad (3)$$

Giải hệ $(1)$, $(2)$, $(3)$ ta được $l_1 = l_2 = 10{,}8\text{ cm}$; $l_3 = 15\text{ cm}$; $k_3 : k_2 : k_1 = 1{,}78 : 1 : 1$. $\square$ *(Nguyễn Xuân Quang)*

## Bài L2/374

*Một đoạn mạch điện $AD$ có hiệu điện thế $U_{AD}$ không đổi và có ba điện trở $R_1, R_2, R_3$ mắc nối tiếp với $R_1 = r, R_2 = 2r, R_3 = 3r$. Nếu mắc hai cực của một vôn kế $V$ vào $A$ và $B$ thì vôn kế chỉ $10{,}8\text{ V}$; nếu mắc vôn kế $V$ vào $B$ và $C$ thì vôn kế chỉ $20{,}79\text{ V}$. Hỏi nếu mắc $V$ vào $C$ và $D$ thì vôn kế $V$ chỉ bao nhiêu? Hãy tính $U_{AD}$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/378/figures/fig-10-l2.svg' | relative_url }}" alt="Hình vẽ Bài L2/374">
  <figcaption>Hình vẽ Bài L2/374</figcaption>
</figure>

**Lời giải.** Gọi $R$ là điện trở của vôn kế. Điện trở toàn mạch trong ba trường hợp lần lượt là:
$$R_{\text{tm}1} = \frac{Rr}{R + r} + 5r = \frac{6Rr + 5r^2}{R + r}; \quad R_{\text{tm}2} = \frac{6Rr + 8r^2}{R + 2r}; \quad R_{\text{tm}3} = \frac{6Rr + 9r^2}{R + 3r}.$$

Suy ra
$$\frac{U_{AD}}{U_{AB}} = 6 + \frac{5r}{R} \quad (4); \qquad \frac{U_{AD}}{U_{BC}} = 3 + \frac{4r}{R} \quad (5); \qquad \frac{U_{AD}}{U_{CD}} = 2 + \frac{3r}{R} \quad (6).$$

Chia $(4)$ cho $(5)$ ta được $\dfrac{U_{BC}}{U_{AB}} = \dfrac{6 + \frac{5r}{R}}{3 + \frac{4r}{R}} = \dfrac{20{,}79}{10{,}8}$, rút ra $R = 12r$.

Từ $(4)$ suy ra $U_{AD} = 10{,}8\left(6 + \dfrac{5}{12}\right) = 69{,}3\text{ V}$. Từ $(6)$ suy ra $U_{CD} = \dfrac{69{,}3}{2 + 0{,}25} = 30{,}8\text{ V}$. $\square$ *(Nguyễn Văn Thuận)*
