---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 285)"
slug: "10-giai-bai-ki-truoc-285"
section: "Giải bài kì trước"
author: "Ban biên tập THTT"
issue: 289
month: "07"
year: 2001
magazine_pages: "14–21"
pages: "14–21"
lang: vi
permalink: /thtt/289/10-giai-bai-ki-truoc-285/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/289/photos/header-giai-bai-ki-truoc.webp' | relative_url }}" alt="Giải bài kì trước">
</figure>

## Bài T1/285

*Cho số tự nhiên lẻ $p$ và các số nguyên $a, b, c, d, e$ thỏa mãn các điều kiện: tổng $a+b+c+d+e$ và tổng $a^2+b^2+c^2+d^2+e^2$ đều chia hết cho $p$. Chứng minh rằng số $a^5+b^5+c^5+d^5+e^5-5abcde$ cũng chia hết cho $p$.*

**Lời giải.** Xét đa thức

$$f(x) = (x - a)(x - b)(x - c)(x - d)(x - e).$$

Ta đặt

$$f(x) = x^5 - Ax^4 + Bx^3 - Cx^2 + Dx - abcde \qquad (*)$$

với $A = a + b + c + d + e$, $B = ab + ac + ad + ae + bc + bd + be + cd + ce + de$.

Lưu ý rằng

$$2B = (a + b + c + d + e)^2 - (a^2 + b^2 + c^2 + d^2 + e^2)$$

là bội của $p$, và do $p$ là số lẻ, cho nên $B$ là bội của $p$.

Thay $x = a, b, c, d, e$ vào $(*)$ và cộng theo vế, chú ý rằng $f(a) = f(b) = f(c) = f(d) = f(e) = 0$ được:

$$\begin{aligned}
a^5 + b^5 + c^5 + d^5 + e^5 - 5abcde &= A(a^4 + b^4 + c^4 + d^4 + e^4) - B(a^3 + b^3 + c^3 + d^3 + e^3) \\
&\quad + C(a^2 + b^2 + c^2 + d^2 + e^2) - D(a + b + c + d + e).
\end{aligned}$$

Do các hệ số $A, B, a^2+b^2+c^2+d^2+e^2, a+b+c+d+e$ là bội của $p$, nên vế trái cũng là bội của $p$ (đpcm).

**Nhận xét.** Có ít bạn giải được bài toán này; các bạn có lời giải ngắn gọn tương tự như trên đến từ Vĩnh Phúc, Hà Nam, Nam Định, Phú Yên, Khánh Hòa, Thanh Hóa, Quảng Ngãi. *(Vũ Đình Hòa)*

---

## Bài T2/285

*Giải hệ phương trình:*

$$\begin{cases} x^5 - x^4 + 2x^2 y = 2 & (1) \\ y^5 - y^4 + 2y^2 z = 2 & (2) \\ z^5 - z^4 + 2z^2 x = 2 & (3) \end{cases}$$

**Lời giải.** Thấy ngay $x, y, z$ khác $0$.

- Nếu $x > 1$ thì $x^5 - x^4 = x^4(x - 1) > 0 \Rightarrow 2x^2 y < 2 \Rightarrow y < \dfrac{1}{x^2} < 1$
  $\Rightarrow y^5 - y^4 = y^4(y - 1) < 0 \Rightarrow 2y^2 z > 2 \Rightarrow z > \dfrac{1}{y^2} > 1$
  $\Rightarrow z^5 - z^4 = z^4(z - 1) > 0 \Rightarrow 2z^2 x < 2 \Rightarrow x < \dfrac{1}{z^2} < 1$, mâu thuẫn.
- Nếu $x < 1$ thì tất cả các bất đẳng thức ở trên cùng đổi chiều nên cũng mâu thuẫn.
- Nếu $x = 1$ thì dễ dàng có $y = 1$ và $z = 1$.

Vậy hệ có nghiệm duy nhất $x = y = z = 1$.

**Nhận xét.** Hầu hết các bạn đều giải đúng. Xin lưu ý một số lập luận mắc sai lầm: xét hai trường hợp $x = y = z$ và $x \ne y \ne z \ne x$ (thiếu trường hợp $x = y \ne z$); xét $x = y = z = 1$ rồi chỉ xét $x \ne 1, y \ne 1, z \ne 1$; hoặc suy ra ngay $x = y = z$ do vai trò bình đẳng. *(LTN)*

---

## Bài T3/285

*Chứng minh bất đẳng thức*

$$\frac{2x^2 + 3y^2}{2x^3 + 3y^3} + \frac{2y^2 + 3x^2}{2y^3 + 3x^3} \le \frac{4}{x + y}$$

*trong đó $x, y$ là các số dương. Đẳng thức xảy ra khi nào?*

**Lời giải** *(của Nguyễn Thanh Tùng B, 7A1, THCS Láng Thượng, Hà Nội)*.

Đặt $\dfrac{x}{y} = t$. Do $x, y > 0 \Rightarrow t > 0$, bất đẳng thức $(1)$ tương đương với:

$$\frac{2t^2 + 3}{2t^3 + 3} + \frac{2 + 3t^2}{2 + 3t^3} \le \frac{4}{t + 1}$$

$$\Leftrightarrow (t + 1)(12t^5 + 13t^3 + 13t^2 + 12) \le 4(6t^6 + 13t^3 + 6)$$

$$\Leftrightarrow 12(t^6 - t^5 - t + 1) - 13t^2(t^2 - 2t + 1) \ge 0$$

$$\Leftrightarrow 12(t - 1)^2(t^4 + t^3 + t^2 + t + 1) - 13t^2(t - 1)^2 \ge 0$$

$$\Leftrightarrow (t - 1)^2\left[12(t^4 + t^3 + t^2 + t + 1) - 13t^2\right] \ge 0 \qquad (2)$$

Nhưng ta có

$$12(t^4 + t^3 + t^2 + t + 1) - 13t^2 = 12t^4 + 12t(t - 1)^2 + 11t^2 + 12 > 0.$$

Vậy $(2)$ đúng với mọi $x, y$ dương. Đẳng thức xảy ra khi $t = 1 \Leftrightarrow x = y$.

**Nhận xét.** Có rất nhiều lời giải đúng gửi đến tòa soạn. *(Tố Nguyên)*

---

## Bài T4/285

*Cho tam giác $ABC$ với điểm $M$ nằm trong tam giác. Các tia $AM, BM, CM$ cắt các cạnh $BC, CA, AB$ tương ứng tại $D, E, F$. Gọi $K$ là giao điểm của $DE$ và $CM$, gọi $H$ là giao điểm của $DF$ và $BM$. Chứng minh rằng các đường thẳng $AD, BK, CH$ đồng quy.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/289/figures/t4-285.svg' | relative_url }}" alt="Hình vẽ bài T4/285">
  <figcaption>Hình vẽ bài T4/285</figcaption>
</figure>

**Lời giải.** Áp dụng định lí Mênêlauyt cho $\triangle AMC$ (với bộ ba điểm thẳng hàng $E, K, D$) và $\triangle BMC$ (với bộ ba điểm thẳng hàng $F, H, D$) ta có:

$$\frac{KM}{KC} \cdot \frac{EC}{EA} \cdot \frac{DA}{DM} = 1, \qquad \frac{BH}{HM} \cdot \frac{DM}{DA} \cdot \frac{FA}{FB} = 1.$$

Suy ra

$$\frac{KM}{KC} = \frac{EA}{EC} \cdot \frac{DM}{DA}, \qquad \frac{BH}{HM} = \frac{FB}{FA} \cdot \frac{DA}{DM} \qquad (1)$$

Áp dụng định lí Xêva cho $\triangle ABC$ với bộ ba đường thẳng đồng quy $AD, BE, CF$:

$$\frac{CD}{BD} \cdot \frac{BF}{FA} \cdot \frac{AE}{EC} = 1 \Rightarrow \frac{CD}{BD} = \frac{FA}{BF} \cdot \frac{EC}{AE} \qquad (2)$$

Từ $(1)$ và $(2)$ ta có

$$\frac{KM}{KC} \cdot \frac{BH}{HM} \cdot \frac{CD}{BD} = 1.$$

Vậy theo phần đảo của định lí Xêva cho $\triangle MBC$, các đường thẳng $BK, CH, MD$ đồng quy, tức $AD, BK, CH$ đồng quy. *(Vũ Kim Thủy)*

---

## Bài T5/285

*Cho tam giác $ABC$. Gọi $MN, PR, QS$ là hình chiếu vuông góc của $AB, BC, CA$ lên các đường phân giác ngoài của các góc $C, A, B$ tương ứng. Gọi $S, r$ lần lượt là diện tích và bán kính đường tròn nội tiếp $\triangle ABC$. Chứng minh rằng $MN + PR + QS \ge 6\sqrt[3]{Sr}$. Đẳng thức xảy ra khi nào?*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/289/figures/t5-285.svg' | relative_url }}" alt="Hình vẽ bài T5/285">
  <figcaption>Hình vẽ bài T5/285</figcaption>
</figure>

**Lời giải** *(của Nguyễn Tiến Việt, 9/13, THCS Thái Nguyên, Nha Trang, Khánh Hòa)*.

Gọi $AD$ là đường phân giác trong của $\triangle ABC$ và $AP, AR$ là đường phân giác ngoài. Dễ thấy $PR \perp AD$. Đặt $AB = c, AC = b, BC = a$, $2p = a + b + c$.

Giả sử $AC \ge AB$. Từ $B$ kẻ $BE \perp CR$ tại $E$, $BE$ cắt $AC$ tại $M$. Dễ thấy $AB = AM$ và $CM = AC - AB = b - c$ (nếu $AB > AC$ thì kẻ $CF \perp BP$).

Áp dụng định lí Pitago được:

$$PR^2 = BE^2 = BC^2 - CE^2 \ge BC^2 - CM^2 = a^2 - (b - c)^2 = 4(p - b)(p - c)$$

hay $PR \ge 2\sqrt{(p - b)(p - c)}$. Tương tự có $MN \ge 2\sqrt{(p - a)(p - b)}$, $QS \ge 2\sqrt{(p - a)(p - c)}$, do đó

$$\begin{aligned}
MN + PR + QS &\ge 2\left(\sqrt{(p-a)(p-b)} + \sqrt{(p-b)(p-c)} + \sqrt{(p-c)(p-a)}\right) \\
&\ge 6\sqrt[3]{(p-a)(p-b)(p-c)} = 6\sqrt[3]{\frac{S^2}{p}} = 6\sqrt[3]{S \cdot \frac{S}{p}} = 6\sqrt[3]{Sr} \quad (\text{đpcm}).
\end{aligned}$$

Đẳng thức xảy ra khi và chỉ khi $(p-a)(p-b) = (p-b)(p-c) = (p-c)(p-a) \Leftrightarrow a = b = c \Leftrightarrow \triangle ABC$ đều.

**Nhận xét.** Một số bạn làm cách khác: kẻ $BH$ và $CK$ vuông góc với phân giác trong $AD$, ta có $PR = AP + AR = BH + CK = \dfrac{2S}{AD}$. Thay $AD = \dfrac{2\sqrt{bc}}{b+c}\sqrt{p(p-a)} \le \sqrt{p(p-a)}$ được $PR \ge \dfrac{2S}{\sqrt{p(p-a)}}$, từ đó $MN \cdot PR \cdot QS \ge \dfrac{8S^3}{\sqrt{p^3(p-a)(p-b)(p-c)}} = \dfrac{8S^2}{p}$ và $MN + PR + QS \ge 3\sqrt[3]{MN \cdot PR \cdot QS} \ge 6\sqrt[3]{Sr}$. *(Việt Hải)*

---

## Bài T6/285

*Tìm số nguyên dương $k$ sao cho dãy số sau gồm toàn số nguyên: $a_1 = 1$, $a_{n+1} = 5a_n + \sqrt{ka_n^2 - 8}$ với mọi $n = 1, 2, 3, \ldots$*

**Lời giải** *(của Nguyễn Tuấn Dương, lớp 11A Toán, ĐHKHTN – ĐHQG Hà Nội)*.

Ta có $a_2 = 5 + \sqrt{k - 8}$. Đặt $\sqrt{k - 8} = t$ ($t \in \mathbb{N}$), khi đó

$$a_3 = 5(5 + t) + \sqrt{(t^2 + 8)(5 + t)^2 - 8}.$$

Để $a_3 \in \mathbb{Z}$ thì phải có

$$f(t) = (t^2 + 8)(5 + t)^2 - 8 = q^2 \quad (q \in \mathbb{N}).$$

Ta có $f(t) = t^4 + 10t^3 + 33t^2 + 80t + 192$ *(bản in viết nhầm $8t$)* thỏa mãn

$$(t^2 + 5t + 4)^2 < f(t) < (t^2 + 5t + 14)^2 \quad \text{và } f(t) \vdots 2$$

$$\Rightarrow q = t^2 + 5t + v \quad (5 \le v \le 13,\; v \in \mathbb{N}).$$

Suy ra $v \in \{6, 8, 10, 12\}$. Thử trực tiếp ta được $v = 8$ và $q = t^2 + 5t + 8 \Rightarrow t = 4 \Rightarrow k = 24$.

Ngược lại, với $k = 24$ thì

$$a_{n+1} = 5a_n + \sqrt{24a_n^2 - 8} \Rightarrow a_{n+1}^2 - 10a_n a_{n+1} + a_n^2 + 8 = 0 \qquad (*)$$

Thay $n$ bởi $n+1$ ta có:

$$a_{n+2}^2 - 10a_{n+1} a_{n+2} + a_{n+1}^2 + 8 = 0 \qquad (**)$$

Trừ theo vế $(*)$ và $(**)$ ta được

$$(a_n - a_{n+2})(a_{n+2} + a_n - 10a_{n+1}) = 0 \qquad (***)$$

Do $\{a_n\}$ là dãy tăng nên $a_{n+2} = 10a_{n+1} - a_n$ với $a_1 = 1, a_2 = 9$.

Do vậy dãy $\{a_n\}$ gồm toàn số nguyên $\Leftrightarrow k = 24$.

**Nhận xét.** Có thể tổng quát hóa bài toán như sau: *"Cho $a, b \in \mathbb{Z}$. Tìm số nguyên $k$ sao cho dãy $a_1 = 1$; $a_{n+1} = a a_n + \sqrt{k a_n^2 - b}$ ($n = 1, 2, 3, \ldots$) gồm toàn số nguyên."* *(Nguyễn Văn Mậu)*

---

## Bài T7/285

*Xét dãy số $(x_n)$ ($n = 1, 2, 3, \ldots$) được xác định bởi:*

$$x_1 = a \ge 1, \qquad x_{n+1} = \frac{x_n^2 - 2\{x_n\}^2}{[x_n]^2},$$

*trong đó $[x]$ là phần nguyên của $x$ và $\{x\}$ là phần thập phân của $x$. Chứng minh rằng dãy số $(x_n)$ có giới hạn khi $n$ tăng vô hạn và tìm giới hạn đó.*

**Lời giải** *(của Trần Võ Huy, 10T, THPT NK TP. Hồ Chí Minh và một số bạn khác)*.

Ta xét hai trường hợp sau:

- **Trường hợp 1:** $a$ là số nguyên. Trong trường hợp này $x_n = 1$ với mọi $n \ge 2$. Nói riêng $\lim_{n\to\infty} x_n = 1$.
- **Trường hợp 2:** Số $a$ không nguyên. Ta có

$$x_2 = \frac{([a] + \{a\})^2 - 2\{a\}^2}{[a]^2} = 2 - \left(1 - \frac{\{a\}}{[a]}\right)^2 \in (1, 2) \quad \text{vì } 0 < \frac{\{a\}}{[a]} < 1.$$

Chứng minh bằng quy nạp theo $n$ được $1 < x_n < 2$ với mọi $n = 2, 3, 4, \ldots$ Từ đó với mọi $n \ge 2$:

$$x_{n+1} = \frac{x_n^2 - 2(x_n - 1)^2}{1}.$$

Suy ra

$$2 - x_{n+1} = (2 - x_n)^2 = \dots = (2 - x_2)^{2^{n-1}} \to 0 \quad \text{do } 0 < 2 - x_2 < 1.$$

Vậy khi $a$ không nguyên thì $\lim_{n\to\infty} x_n = 2$. *(Nguyễn Minh Đức)*

---

## Bài T8/285

*Tìm tất cả các giá trị thực của $x$ sao cho bất đẳng thức sau đúng với mọi số không âm $a, b, c$:*

$$\left[a^2 + b^2 + (x-1)c^2\right]\left[a^2 + c^2 + (x-1)b^2\right]\left[b^2 + c^2 + (x-1)a^2\right] \le (a^2 + bcx)(b^2 + acx)(c^2 + abx).$$

**Lời giải** *(của Phan Thành Nam, 10T2, THPT chuyên Lương Văn Chánh, Phú Yên)*.

Cho $a = b$, $c = 0$ ta có

$$2x^2 a^6 \le x a^6 \Leftrightarrow 2x^2 \le x \Leftrightarrow 0 \le x \le \frac{1}{2}.$$

Đảo lại giả sử $x \in \left[0, \frac{1}{2}\right]$. Không giảm tổng quát giả sử $a \ge b \ge c \ge 0$. Đặt

$$\begin{aligned}
A &= b^2 + c^2 + (x - 1)a^2, & A_1 &= a^2 + xbc, \\
B &= a^2 + c^2 + (x - 1)b^2, & B_1 &= b^2 + xac, \\
C &= a^2 + b^2 + (x - 1)c^2, & C_1 &= c^2 + xab.
\end{aligned}$$

Dễ thấy $B, C, A_1, B_1, C_1 \ge 0$. Nếu $A \le 0$ thì BĐT ở đề bài đúng nên chỉ cần xét trường hợp $A > 0$.

Ta có

$$AB - C_1^2 = (a - b)^2\left[xc^2 + (x - 1)(a + b)^2\right] \le 0 \quad \text{vì } xc^2 \le (1 - x)c^2 \le (1 - x)(a + b)^2.$$

Vậy $AB \le C_1^2$ $(1)$. Tương tự:

$$AC - B_1^2 = (a - c)^2\left[xb^2 + (x - 1)(a + c)^2\right] = k \le 0 \qquad (2)$$

$$BC - A_1^2 = (b - c)^2\left[xa^2 + (x - 1)(b + c)^2\right] \qquad (3)$$

Ta sẽ chứng minh $BC - A_1^2 \le -k$ $(4)$. Thật vậy vì $0 \le x \le 1 - x \Rightarrow xa^2 \le (1 - x)(a + c)^2$, $xb^2 \le (1 - x)(b + c)^2$, do đó

$$xa^2 + (x - 1)(b + c)^2 \le (1 - x)(a + c)^2 - xb^2.$$

Hơn nữa $a - c \ge b - c \ge 0$ mà $(1 - x)(a + c)^2 \ge (1 - x)b^2 \ge xb^2$, do đó

$$(b - c)^2\left[xa^2 + (x - 1)(b + c)^2\right] \le (a - c)^2\left[(1 - x)(a + c)^2 - xb^2\right] = -k.$$

Thành thử từ $(2), (4)$ có

$$AC \cdot BC \le (B_1^2 + k)(A_1^2 - k) = A_1^2 B_1^2 + kA_1^2 - kB_1^2 - k^2 \le A_1^2 B_1^2 \qquad (5)$$

(do $A_1 \ge B_1 \ge 0 \ge k$). Nhân $(1)$ và $(5)$ theo từng vế ta có đpcm.

**Đáp số:** $x \in \left[0, \dfrac{1}{2}\right]$. *(Đặng Hùng Thắng)*

---

## Bài T9/285

*Gọi $I$ và $O$ lần lượt là tâm các đường tròn nội tiếp và ngoại tiếp của một tam giác $ABC$. Các tia $AI, BI$ và $CI$ cắt lại đường tròn tâm $O$ tương ứng ở $A', B'$ và $C'$. Gọi $r_a, r_b, r_c$ lần lượt là bán kính đường tròn bàng tiếp của tam giác $ABC$ ứng với các góc $A, B, C$. Gọi $r'_a, r'_b, r'_c$ lần lượt là bán kính đường tròn bàng tiếp của tam giác $A'B'C'$ ứng với các góc $A', B', C'$. Chứng minh rằng:*

$$r'_a + r'_b + r'_c \ge r_a + r_b + r_c \qquad (*)$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/289/figures/t9-285.svg' | relative_url }}" alt="Hình vẽ bài T9/285">
  <figcaption>Hình vẽ bài T9/285</figcaption>
</figure>

**Lời giải** *(của Phạm Trung Hiếu, 11A1, PTCT–T, ĐHSP Vinh, Nghệ An)*.

Gọi $p$ là nửa chu vi tam giác $ABC$; $R$ là bán kính đường tròn ngoại tiếp (chung) của hai tam giác $ABC$ và $A'B'C'$. Trên hình vẽ ta kí hiệu $I_a$ là tâm và $C_2$ là tiếp điểm trên tia $AB$ của đường tròn bàng tiếp của tam giác $ABC$ ứng với góc $A$ thì $I_aC_2 = r_a$ và $AC_2 = p$. Ta có hệ thức:

$$r_a = p \tan \frac{A}{2} \qquad (1)$$

Vì $A + B + C = \pi$, áp dụng định lí hàm số sin và các công thức lượng giác, ta được:

$$\begin{aligned}
r_a = p \tan \frac{A}{2} &= R(\sin A + \sin B + \sin C)\tan\frac{A}{2} \\
&= R\left(2\sin^2\frac{A}{2} + 2\sin\frac{A}{2}\cos\frac{B-C}{2}\right) \\
&= R\left(2\sin^2\frac{A}{2} + 2\cos\frac{B+C}{2}\cos\frac{B-C}{2}\right) \\
&= R(1 - \cos A + \cos B + \cos C) \qquad (2)
\end{aligned}$$

Tương tự, ta được $r_b = R(1 + \cos A - \cos B + \cos C)$ $(3)$ và $r_c = R(1 + \cos A + \cos B - \cos C)$ $(4)$. Cộng theo vế $(2), (3), (4)$ ta được:

$$r_a + r_b + r_c = R(3 + \cos A + \cos B + \cos C) \qquad (5)$$

Đối với tam giác $A'B'C'$ nội tiếp đường tròn $(O, R)$ ta cũng có:

$$r'_a + r'_b + r'_c = R(3 + \cos A' + \cos B' + \cos C') \qquad (5')$$

Đối chiếu $(5)$ và $(5')$, BĐT $(*)$ tương đương với:

$$\cos A + \cos B + \cos C \le \cos A' + \cos B' + \cos C' \qquad (**)$$

Nhưng dễ thấy rằng $\widehat{A'} = \frac{1}{2}(\widehat{B} + \widehat{C})$, $\widehat{B'} = \frac{1}{2}(\widehat{C} + \widehat{A})$ và $\widehat{C'} = \frac{1}{2}(\widehat{A} + \widehat{B})$ $(6)$, từ đó suy ra

$$\cos A' = \sin\frac{A}{2}, \qquad \cos B' = \sin\frac{B}{2}, \qquad \cos C' = \sin\frac{C}{2} \qquad (7)$$

Mặt khác,

$$\cos A + \cos B = 2\cos\frac{A+B}{2}\cos\frac{A-B}{2} \le 2\cos\frac{A+B}{2} = 2\sin\frac{C}{2} \qquad (8)$$

Tương tự có $\cos B + \cos C \le 2\sin\frac{A}{2}$ $(9)$ và $\cos C + \cos A \le 2\sin\frac{B}{2}$ $(10)$. Cộng theo vế $(8), (9), (10)$ rồi đối chiếu với $(7)$ ta thu được $(**)$, do đó được $(*)$ (đpcm).

Dấu đẳng thức xảy ra khi và chỉ khi $\cos\frac{A-B}{2} = \cos\frac{B-C}{2} = \cos\frac{C-A}{2} = 1 \Leftrightarrow A = B = C$, tức tam giác $ABC$ đều.

**Nhận xét.** Do $r_a + r_b + r_c = 4R + r$, BĐT $(*)$ còn tương đương với $r' \ge r$ (trong đó $r'$ là bán kính đường tròn nội tiếp $\triangle A'B'C'$). Ngoài ra một số bạn còn đề xuất và chứng minh các BĐT mở rộng như $r'_a r'_b r'_c \ge r_a r_b r_c$, $r'_a r'_b + r'_b r'_c + r'_c r'_a \ge r_a r_b + r_b r_c + r_c r_a$, và $\frac{1}{r'_a} + \frac{1}{r'_b} + \frac{1}{r'_c} \le \frac{1}{r_a} + \frac{1}{r_b} + \frac{1}{r_c}$, cũng như tổng quát hóa góc chia tỉ lệ $k \in [0, 1]$ bằng BĐT Jensen cho hàm $\sin$. *(Nguyễn Đăng Phát)*

---

## Bài T10/285

*Cho 5 điểm phân biệt $A_1, A_2, A_3, A_4, A_5$ không đồng phẳng nhưng cùng nằm trên một mặt cầu. Chứng minh rằng các mặt phẳng, mỗi mặt đi qua trọng tâm của tam giác có các đỉnh là 3 trong 5 điểm nói trên và vuông góc với đường thẳng nối hai điểm còn lại, thì đồng quy.*

**Lời giải** *(dựa theo lời giải của các bạn Cao Việt Dũng, Hoàng Xuân Quang, 11A1, THPT chuyên Vĩnh Phúc)*.

Ta kí hiệu như sau: $O$ là tâm của mặt cầu nói trong đề bài, $G$ là trọng tâm của hệ năm điểm $A_1, A_2, A_3, A_4, A_5$; $G_{ij}$ là trọng tâm của tam giác nói trong đề bài và không nhận $A_i, A_j$ là đỉnh ($1 \le i \ne j \le 5$); $(P_{ij})$ là mặt phẳng qua $G_{ij}$ và vuông góc với $A_i A_j$; $H_{ij}$ là trung điểm đoạn $A_i A_j$. Với mọi $i, j$ sao cho $1 \le i \ne j \le 5$ ta có:

$$\begin{aligned}
\left(5\overrightarrow{OG} - 3\overrightarrow{OG_{ij}}\right)\cdot \overrightarrow{A_i A_j} &= \left(\sum_{1 \le k \le 5} \overrightarrow{OA_k} - \left(\sum_{1 \le k \le 5} \overrightarrow{OA_k} - (\overrightarrow{OA_i} + \overrightarrow{OA_j})\right)\right)\cdot \overrightarrow{A_i A_j} \\
&= \left(\overrightarrow{OA_i} + \overrightarrow{OA_j}\right)\cdot \overrightarrow{A_i A_j} = 2\overrightarrow{OH_{ij}}\cdot \overrightarrow{A_i A_j} = 0 \qquad (1)
\end{aligned}$$

vì $OH_{ij} \perp A_i A_j$.

Lấy điểm $X$ sao cho $\overrightarrow{OX} = \dfrac{3}{5}\overrightarrow{OG}$, ta có:

$$5\overrightarrow{OG} - 3\overrightarrow{OG_{ij}} = 5\overrightarrow{OG} - 3(\overrightarrow{XG_{ij}} - \overrightarrow{XO}) = (5\overrightarrow{OG} - 3\overrightarrow{OX}) - 3\overrightarrow{XG_{ij}} = 3\overrightarrow{G_{ij}X} \qquad (2)$$

Từ $(1), (2)$ suy ra $\overrightarrow{G_{ij}X} \cdot \overrightarrow{A_i A_j} = 0 \Rightarrow G_{ij}X \perp A_i A_j \Rightarrow X \in (P_{ij})$.

Từ đó suy ra các mặt phẳng $(P_{ij})$ đồng quy tại điểm $X$. *(Nguyễn Minh Hà)*

---

## Bài L1/285

*Máng nghiêng gồm phần thẳng và phần hình tròn bán kính $R$ như hình vẽ: góc $\alpha = 60^\circ$. Hai quả cầu $m_1 = 1{,}2\text{ kg}$, $m_2 = 0{,}8\text{ kg}$ nối với nhau bằng sợi dây vắt qua ròng rọc cố định. Lúc đầu $m_2$ cách sàn một khoảng $h = 5{,}2\text{ m}$ và $m_1$ ở thấp hơn $m_2$ một khoảng $h_0 = 1{,}6\text{ m}$. Sau khi 2 quả cầu bắt đầu chuyển động được 2 giây thì $m_2$ đột ngột bị tuột khỏi dây nối. Bỏ qua mọi ma sát, khối lượng dây, ròng rọc và kích thước của vật. Lấy $g = 10\text{ m/s}^2$. Tính trị số lớn nhất của $R$ để quả cầu $m_1$ không rời máng khi chuyển động.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/289/figures/l1-285.svg' | relative_url }}" alt="Hình vẽ bài L1/285">
  <figcaption>Hình vẽ bài L1/285</figcaption>
</figure>

**Lời giải.** Ta kí hiệu $\vec{T}$ là lực căng của dây. Chọn chiều dương hướng lên phía trên, dọc theo phần thẳng của máng, và áp dụng định luật II Niutơn cho $m_1$ và $m_2$ ta có:

$$T - m_1 g \cos\alpha = m_1 a; \qquad m_2 g - T = m_2 a$$

$$\Rightarrow a = \frac{m_2 g - m_1 g \cos\alpha}{m_1 + m_2} = 1\text{ m/s}^2.$$

Ta thấy $a > 0$ nên $m_1$ đi lên; sau $2\text{ s}$, $m_1$ đi lên dọc theo phần thẳng của máng được một đoạn $x = \dfrac{at^2}{2} = 2\text{ m}$, nghĩa là theo phương thẳng đứng độ cao của $m_1$ tăng thêm $\Delta h = x\cos\alpha = 1\text{ m}$. Vận tốc của $m_1$ khi dây đứt: $v = at = 2\text{ m/s}$. Chọn gốc thế năng tại chân máng, cơ năng của $m_1$ khi dây đứt là:

$$E = \frac{m_1 v^2}{2} + m_1 g(h - h_0 + \Delta h) = 57{,}6\text{ (J)}.$$

Muốn $m_1$ không rời khỏi máng, $m_1$ phải lên tới đỉnh $A$ của phần tròn của máng, muốn vậy phải có:

$$\frac{m_1 v_1^2}{R} \ge m_1 g \text{ hay } v_1^2 \ge Rg \qquad (1)$$

với $v_1$ là vận tốc của $m_1$ tại $A$. Mặt khác, theo định luật bảo toàn cơ năng:

$$\frac{m_1 v_1^2}{2} + m_1 g \cdot 2R = E \qquad (2)$$

Từ $(1)$ và $(2)$ rút ra:

$$R \le \frac{2E}{5m_1 g} = 1{,}92\text{ (m)}.$$

Nghĩa là $R_{\max} = 1{,}92\text{ m}$. *(Mai Anh)*

---

## Bài L2/285

*Cho một mạch điện như sơ đồ bên: $R_1 = 10\,\Omega$, $C = 100\,\mu\text{F}$, cuộn dây thuần cảm có độ tự cảm $L$; $R_a \approx 0$; $u_{MQ} = 100\sqrt{2}\sin 100\pi t\text{ (V)}$. Tìm $R_2$ và $L$, biết rằng ampe kế đều chỉ $10\text{ A}$ khi: a) khóa $K_1$ và $K_2$ đều mở; b) khóa $K_1$ đóng, $K_2$ mở. Tìm số chỉ ampe kế khi khóa $K_1$ và $K_2$ đều đóng.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/289/figures/l2-285.svg' | relative_url }}" alt="Sơ đồ mạch điện bài L2/285">
  <figcaption>Sơ đồ mạch điện bài L2/285</figcaption>
</figure>

**Hướng dẫn giải.** $Z_C = \dfrac{100}{\pi}\;(\Omega)$. Khi khóa $K_1$ và $K_2$ mở, tổng trở của mạch bằng: $Z = \dfrac{U}{I} = \dfrac{100}{10} = 10\,\Omega$; mặt khác $Z = \sqrt{R_1^2 + (Z_L - Z_C)^2}$, với $R_1 = 10\,\Omega$. Suy ra $Z_L = Z_C = \dfrac{100}{\pi}\;(\Omega)$ và

$$L = \frac{Z_L}{\omega} = \frac{1}{\pi^2} \approx 0{,}1\text{ (H)}.$$

Khi khóa $K_1, K_2$ đều đóng, do $Z_L = Z_C$ nên $I_L = I_C \Rightarrow \vec{I}_L = -\vec{I}_C \Rightarrow \vec{I}_2 = \vec{I}_L + \vec{I}_C = \vec{0}$, nghĩa là không có dòng điện qua $R_2$, do đó số chỉ ampe kế bây giờ là $I_a = I_1 = \dfrac{U_{MQ}}{R_1} = 10\text{ A}$. Ta thấy trong cả 3 trường hợp đều không có dòng điện qua $R_2$, như vậy các kết quả trên là đúng với mọi giá trị của $R_2$. *(Mai Anh)*
