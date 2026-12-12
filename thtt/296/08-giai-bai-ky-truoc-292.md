---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 292)"
slug: "08-giai-bai-ky-truoc-292"
section: "Giải bài kì trước"
author: "Tòa soạn THTT"
issue: 296
month: "02"
year: 2002
magazine_pages: "14–21"
pages: "14–21"
lang: vi
permalink: /thtt/296/08-giai-bai-ky-truoc-292/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/296/photos/banner-giai-bai-ky-truoc.webp' | relative_url }}" alt="Chuyên mục Giải bài kì trước">
</figure>

## Bài T1/292

*Tìm tất cả các nghiệm nguyên của phương trình:*
$$\frac{3|3x - 4y| + 4|4x - 3y|}{\sqrt{x^2 + y^2}} = \sqrt{1201}. \qquad (1)$$

**Lời giải.** *(của bạn Đoàn Duy Thuyết, 9A2, THCS Lê Quý Đôn, Ý Yên, Nam Định)*

Cặp số $(x, y) = (0, 0)$ không là nghiệm của phương trình (1).
$$(1) \iff |9x - 12y| + |16x - 12y| = \sqrt{1201(x^2 + y^2)}. \qquad (2)$$
Dễ dàng chứng minh được công thức:
$$|A| + |B| = \begin{cases} |A + B| & \text{khi } A\cdot B \ge 0 \\ |A - B| & \text{khi } A\cdot B < 0. \end{cases}$$
Áp dụng công thức vào (2) được:
1) Khi $(9x - 12y)(16x - 12y) \ge 0$ thì:
$$(2) \implies |25x - 24y| = \sqrt{1201(x^2 + y^2)} \iff (24x + 25y)^2 = 0 \iff 24x + 25y = 0 \iff 24x = -25y.$$
Vì $(24, 25) = 1$ nên phải có $x = 25k$ ($k \in \mathbb{Z}, k \ne 0$) $\implies y = -24k$.

2) Khi $(9x - 12y)(16x - 12y) < 0$ thì:
$$(2) \implies |7x| = \sqrt{1201(x^2 + y^2)} \iff 1152x^2 + 1201y^2 = 0.$$
Phương trình này chỉ có nghiệm $(x, y) = (0, 0)$ nhưng không là nghiệm của (1).

Vậy mọi nghiệm nguyên của phương trình (1) có dạng $x = 25k, y = -24k$ với $k$ nguyên, $k \ne 0$.

*Nhận xét.* Bạn Nguyễn Trường Thọ (9A, THCS Giấy, Phong Châu, Phù Ninh, Phú Thọ) đã giải bài toán tổng quát hơn: tìm nghiệm nguyên của phương trình $\dfrac{a|ax - by| + b|bx - ay|}{\sqrt{x^2 + y^2}} = \sqrt{(a^2 + b^2)^2 + 4a^2b^2}$ với $a, b \in \mathbb{Z}$. — **Việt Hải**

---

## Bài T2/292

*Gọi $x, y, z$ là các số thực dương thỏa mãn điều kiện $xyz = 1$.*
*a) Tìm giá trị nhỏ nhất của biểu thức:*
$$A = \frac{x^2}{x + y + y^3z} + \frac{y^2}{y + z + z^3x} + \frac{z^2}{z + x + x^3y}.$$
*b) Tìm giá trị lớn nhất của biểu thức:*
$$B = \frac{x^2y^2}{x^2y^2 + x^7 + y^7} + \frac{y^2z^2}{y^2z^2 + y^7 + z^7} + \frac{z^2x^2}{z^2x^2 + z^7 + x^7}.$$

**Lời giải.**

a) *(của bạn Đoàn Duy Thuyết, 9A2, THCS Lê Quý Đôn, Ý Yên, Nam Định)*
$$A = \frac{x^3}{x^2 + yx + y^3zx} + \frac{y^3}{y^2 + zy + z^3xy} + \frac{z^3}{z^2 + xz + x^3yz} = \frac{x^3}{x^2 + yx + y^2} + \frac{y^3}{y^2 + zy + z^2} + \frac{z^3}{z^2 + xz + x^2}.$$
Áp dụng bất đẳng thức Bunhiacôpxki ta có:
$$A\big(x(x^2 + xy + y^2) + y(y^2 + yz + z^2) + z(z^2 + xz + x^2)\big) \ge (x^2 + y^2 + z^2)^2$$
$$\iff A(x + y + z)(x^2 + y^2 + z^2) \ge (x^2 + y^2 + z^2)^2 \implies A \ge \frac{x^2 + y^2 + z^2}{x + y + z} \ge \frac{x + y + z}{3}.$$
Áp dụng bất đẳng thức Côsi có $A \ge \dfrac{x + y + z}{3} \ge \sqrt[3]{xyz} = 1$. Giá trị nhỏ nhất $A = 1$ đạt được khi và chỉ khi $x = y = z = 1$.

b) *(của nhiều bạn)* Với hai số thực dương $x, y$ ta có $(x^3 - y^3)(x^4 - y^4) \ge 0$ và do đó ta có $x^7 + y^7 \ge x^3y^3(x + y)$, với đẳng thức xảy ra chỉ khi $x = y$. Sử dụng bất đẳng thức này và $xyz = 1$ ta có:
$$\frac{x^2y^2}{x^2y^2 + x^7 + y^7} \le \frac{x^2y^2}{x^2y^2 + x^3y^3(x + y)} = \frac{1}{1 + xy(x + y)} = \frac{1}{xyz + xy(x + y)} = \frac{1}{xy(x + y + z)} = \frac{z}{x + y + z}.$$
Tương tự với các số hạng khác của biểu thức $B$ ở đề bài ta có:
$$B \le \frac{z}{x + y + z} + \frac{x}{x + y + z} + \frac{y}{x + y + z} = 1.$$
Giá trị lớn nhất $B = 1$ đạt được khi và chỉ khi $x = y = z = 1$. — **Vũ Đình Hòa**

---

## Bài T3/292

*Giải phương trình:*
$$\sqrt{x^2 + x - 1} + \sqrt{x - x^2 + 1} = x^2 - x + 2. \qquad (1)$$

**Lời giải.** Điều kiện: $x^2 + x - 1 \ge 0$, $x - x^2 + 1 \ge 0$ (2).

Áp dụng bất đẳng thức Côsi cho mỗi số hạng ở vế trái của phương trình (1) ta có:
$$\sqrt{x^2 + x - 1} \le \frac{(x^2 + x - 1) + 1}{2} = \frac{x^2 + x}{2}, \qquad (3)$$
$$\sqrt{x - x^2 + 1} \le \frac{(x - x^2 + 1) + 1}{2} = \frac{x - x^2 + 2}{2}. \qquad (4)$$
Cộng theo từng vế của (3) và (4):
$$\sqrt{x^2 + x - 1} + \sqrt{x - x^2 + 1} \le x + 1.$$
Kết hợp với phương trình (1) ta được $x^2 - x + 2 \le x + 1$ hay $(x - 1)^2 \le 0$.

Đẳng thức xảy ra khi $x = 1$. Giá trị này thỏa mãn (2). Thử giá trị này vào phương trình (1) ta thấy $x = 1$ là nghiệm duy nhất của phương trình đã cho. — **Tố Nguyên**

---

## Bài T4/292

*Cho tam giác $ABC$ với $AB < AC$. Gọi $AD$ và $AM$ lần lượt là đường phân giác và đường trung tuyến của tam giác. Đường thẳng qua $D$ và vuông góc với $AD$ cắt cạnh $AC$ ở điểm $E$. So sánh diện tích hai tam giác $ADM$ và $CEM$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/296/figures/fig-08-t4-292.svg' | relative_url }}" alt="Hình minh họa Bài T4/292">
</figure>

**Lời giải.** Kéo dài $DE$ cắt $AB$ kéo dài ở $G$. Từ $E$ kẻ $Ex \parallel AB$ cắt $BC$ tại $F$. Dễ thấy $\triangle DGB = \triangle DEF$. Suy ra $BD = DF$. Xét $3$ trường hợp sau:
- $AE = EC \implies F$ trùng với $M$. Có $FC = BM = 2MD$.
- $AE > EC \implies FC = MC - MF = BM - MF = BD + DM - MF = DM + DF - MF = 2DM$.
- $AE < EC \implies FC = FM + MC = FM + BM = FM + BD + DM = FM + DF + DM = 2DM$.

Trong cả $3$ trường hợp đều có $FC = 2DM$. Áp dụng định lí Talet ta có:
$$\frac{EC}{AC} = \frac{FC}{BC} = \frac{2MD}{2MC} = \frac{MD}{MC}. \qquad (1)$$
Mặt khác hai tam giác có chung đỉnh và đáy cùng nằm trên một đường thẳng thì tỉ số diện tích bằng tỉ số hai đáy nên:
$$\frac{S_{MEC}}{S_{MAC}} = \frac{EC}{AC}; \qquad \frac{S_{ADM}}{S_{AMC}} = \frac{MD}{MC}. \qquad (2)$$
Từ (1) và (2) ta có $\dfrac{S_{MEC}}{S_{MAC}} = \dfrac{S_{ADM}}{S_{AMC}}$ hay $S_{MEC} = S_{ADM}$. — **Vũ Kim Thủy**

---

## Bài T5/292

*Hai đường tròn $\mathcal{C}_1$ và $\mathcal{C}_2$ cắt nhau tại hai điểm $A, B$. Một điểm $P$ thay đổi trên đường tròn $\mathcal{C}_1$, $P$ khác $A$ và $B$. Các đường thẳng $PA, PB$ lại cắt $\mathcal{C}_2$ theo thứ tự tại $D$ và $E$. Gọi $M$ là trung điểm $DE$. Chứng minh rằng đường thẳng $PM$ đi qua một điểm cố định.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/296/figures/fig-08-t5-292.svg' | relative_url }}" alt="Hình minh họa Bài T5/292">
</figure>

**Lời giải.** *(Theo bạn Vương Anh Quyền, 9A, NK Trần Phú, Hải Phòng)*

Gọi $O_1, O_2$ là tâm của $\mathcal{C}_1, \mathcal{C}_2$ tương ứng. Đường thẳng $O_1O_2$ cắt $\mathcal{C}_2$ tại điểm $N$. Ta có:
$$\widehat{APB} = \widehat{DPE} = \frac{1}{2}\operatorname{sđ}\overset{\frown}{DQE} - \frac{1}{2}\operatorname{sđ}\overset{\frown}{ANB}.$$
Vì $\widehat{APB}$ không đổi, $\operatorname{sđ}\overset{\frown}{ANB}$ không đổi nên $\operatorname{sđ}\overset{\frown}{DQE}$ không đổi $\implies DE$ không đổi $\implies DM$ không đổi $\implies MO_2$ không đổi (1).

Qua $P$, kẻ tia $Px \perp PO_1$ sao cho tia $PA$ nằm giữa hai tia $Px$ và $PB$. Ta có $\widehat{ADE} = \widehat{ABP} = \widehat{APx} \implies Px \parallel DE$.

Vậy $PO_1 \perp DE$. Chú ý rằng $MO_2 \perp DE$. Ta có $PO_1 \parallel MO_2$.

Gọi $K$ là giao điểm của $PM$ và $O_1O_2$. Theo định lí Talét, ta có:
$$\frac{KO_1}{KO_2} = \frac{PO_1}{MO_2}. \qquad (2)$$
Từ (1), (2) với chú ý rằng $PO_1$ không đổi, ta có $\dfrac{KO_1}{KO_2}$ không đổi. Suy ra $K$ cố định. Vậy đường thẳng $PM$ luôn đi qua điểm $K$ cố định. — **Nguyễn Minh Hà**

---

## Bài T6/292

*Cho $p$ là số nguyên tố lẻ và $a_1, a_2, \dots, a_{p-1}$ là $p - 1$ số nguyên không chia hết cho $p$. Chứng minh rằng trong các tổng $T = k_1a_1 + k_2a_2 + \dots + k_{p-1}a_{p-1}$, trong đó $k_i$ ($i = 1, 2, \dots, p - 1$) bằng $1$ hoặc bằng $-1$, có ít nhất một tổng chia hết cho $p$.*

**Lời giải.** *(của các bạn Đặng Đình Khánh, 11A1, PTCT–T, ĐHSP Hà Nội; Nguyễn Xuân Trường, 12A1, THPT chuyên Vĩnh Phúc)*

Ta chứng minh bằng quy nạp nhận xét sau: Tập hợp các số dạng $\sum_{i=1}^m k_i a_i$ có ít nhất $m + 1$ số dư phân biệt khi chia cho $p$ với $1 \le m \le p - 1$.

Thật vậy với $m = 1$ khẳng định đúng do $a_1 \not\equiv -a_1 \pmod{p}$.

Giả sử khẳng định đúng với $m - 1$: tồn tại $m$ số $T_1, T_2, \dots, T_m$ trong đó $T_i$ có dạng $\sum_{i=1}^{m-1} k_i a_i$ với các $k_i$ tương ứng và $T_i \not\equiv T_j \pmod{p}$. Xét hai tập hợp $A = \{T_i + a_m \mid i = 1, 2, \dots, m\}$ và $B = \{T_j - a_m \mid j = 1, 2, \dots, m\}$.

Nếu tồn tại $j$ với $1 \le j \le m$ sao cho $T_j - a_m \not\equiv T_i + a_m$ ($\forall i = 1, 2, \dots, m$) thì rõ ràng tập $\{T_i + a_m \mid i = 1, 2, \dots, m\} \cup \{T_j - a_m\}$ sẽ là $m + 1$ số phân biệt $\pmod{p}$ có dạng $\sum_{i=1}^m k_i a_i$.

Giả sử trái lại, khi đó $\sum_{i=1}^m (T_i + a_m) \equiv \sum_{j=1}^m (T_j - a_m) \implies 2ma_m \equiv 0 \pmod{p}$. Vì $m \le p - 1$, $a_m \not\equiv 0 \pmod{p}$ nên điều này không xảy ra. Nhận xét được chứng minh.

Đặc biệt với $m = p - 1$ thì theo nhận xét trên sẽ tồn tại một hệ thặng dư đầy đủ $\pmod{p}$ gồm các số có dạng $\sum_{i=1}^{p-1} k_i a_i$. Do đó phải có một số dạng $\sum_{i=1}^{p-1} k_i a_i$ chia hết cho $p$. — **Đặng Hùng Thắng**

---

## Bài T7/292

*Cho tam thức bậc hai $P(x) = x^2 + px + q$. Hãy tìm tất cả các đa thức bậc bốn $Q(x)$ có hệ số bậc cao nhất bằng $1$ sao cho $P(Q(x)) = Q(P(x))$.*

**Lời giải.** *(của bạn Phan Thành Nam, 11T2, THPT chuyên Lương Văn Chánh, Phú Yên và một số bạn khác)*

Ta thấy ngay đa thức $Q(x) = P(P(x))$ thỏa mãn các điều kiện của đề bài. Chúng ta chứng minh bằng phản chứng rằng đa thức đó là đa thức duy nhất có các tính chất trên.

Giả sử tồn tại hai đa thức $Q_1(x), Q_2(x)$ khác nhau và cùng thỏa mãn đề bài. Đặt $f(x) = Q_1(x) - Q_2(x)$. Như vậy $f(x) \not\equiv 0$. Hơn nữa vì $Q_1(x)$ và $Q_2(x)$ có bậc bằng $4$ và cùng có hệ số cao nhất bằng $1$ nên bậc của $f$ là $\deg f < 4$.

Ta có:
$$\begin{aligned}
f(P(x)) &= Q_1(P(x)) - Q_2(P(x)) = P(Q_1(x)) - P(Q_2(x)) \\
&= (Q_1(x))^2 + pQ_1(x) + q - (Q_2(x))^2 - pQ_2(x) - q \\
&= f(x)\cdot\big(Q_1(x) + Q_2(x) + p\big). \qquad (*)
\end{aligned}$$
Chú ý rằng nếu hai đa thức $\varphi(x)$ và $\psi(x)$ cùng không đồng nhất bằng $0$ thì $\deg\varphi(\psi(x)) = \deg\varphi \cdot \deg\psi$ và $\deg(\varphi(x)\psi(x)) = \deg\varphi + \deg\psi$.

Do đó từ $(*)$ ta có $2\deg f = 4 + \deg f \implies \deg f = 4$, mâu thuẫn với $\deg f < 4$. Vậy đa thức duy nhất thỏa mãn đề bài là:
$$Q(x) = P(P(x)) = x^4 + 2px^3 + (p^2 + p + 2q)x^2 + p(2q + p)x + q(p + q + 1).$$
— **Nguyễn Minh Đức**

---

## Bài T8/292

*Xét $k$ số không âm $x_1, x_2, \dots, x_k$.*
*a) Biết $x_1 + x_2 + \dots + x_k \ge k$. Chứng minh rằng $x_1^a + x_2^a + \dots + x_k^a \ge x_1 + x_2 + \dots + x_k$ với số thực $a \ge 1$.*
*b) Biết $x_1^b + x_2^b + \dots + x_k^b \ge k$. Chứng minh rằng $x_1^a + x_2^a + \dots + x_k^a \ge x_1^b + x_2^b + \dots + x_k^b$ với các số thực $a, b$ thỏa mãn $a \ge b > 0$.*

**Lời giải.**

a) Áp dụng bất đẳng thức Becnuli mở rộng: $t^\alpha \ge \alpha t - \alpha + 1$, $\forall t \ge 0, \alpha \ge 1$. Khi đó:
$$\sum_{i=1}^k x_i^a \ge a\sum_{i=1}^k x_i - ka + k \iff \sum_{i=1}^k x_i^a \ge \left(\sum_{i=1}^k x_i - k\right)(a - 1) + \sum_{i=1}^k x_i \ge \sum_{i=1}^k x_i$$
(từ giả thiết $\left(\sum_{i=1}^k x_i - k\right)(a - 1) \ge 0$).

b) Viết $x_i^a = (x_i^b)^\alpha$ với $x_i^b = y_i$, $\alpha = \dfrac{a}{b} \ge 1$, áp dụng kết quả câu a) ta được đpcm. — **Nguyễn Văn Mậu**

---

## Bài T9/292

*Cho tam giác $ABC$ với $r$ là bán kính đường tròn nội tiếp. Gọi $h_a, h_b, h_c$ là độ dài các đường cao với $h_a \le h_b \le h_c$. Chứng minh rằng:*
$$9r \le h_a + h_b + h_c \le 5r + 2r\left(\frac{\sin A}{\sin C} + \frac{\sin C}{\sin A}\right) = 9r + 2r\left(\sqrt{\frac{\sin A}{\sin C}} - \sqrt{\frac{\sin C}{\sin A}}\right)^2. \qquad (*)$$

**Lời giải.** *(của Hoàng Ngọc Minh, 11A1, THPT chuyên Hùng Vương, Phú Thọ và nhiều bạn khác)*

Gọi $a, b, c$ là độ dài các cạnh của tam giác tương ứng với các đường cao có độ dài $h_a, h_b, h_c$, $S$ là diện tích tam giác, ta có các hệ thức sau:
$$2S = ah_a = bh_b = ch_c = (a + b + c)r = bc\sin A = ab\sin C, \qquad \frac{1}{h_a} + \frac{1}{h_b} + \frac{1}{h_c} = \frac{1}{r}.$$
Từ các hệ thức đó suy ra BĐT $(*)$ cần chứng minh tương đương với BĐT sau:
$$9 \le (a + b + c)\left(\frac{1}{a} + \frac{1}{b} + \frac{1}{c}\right) \le 5 + 2\left(\frac{a}{c} + \frac{c}{a}\right) = 9 + 2\left(\sqrt{\frac{a}{c}} - \sqrt{\frac{c}{a}}\right)^2. \qquad (**)$$
BĐT phía bên trái $(**)$ dễ dàng thiết lập được nhờ BĐT Côsi, đẳng thức ở đây xảy ra khi và chỉ khi $a = b = c$, nghĩa là $\triangle ABC$ là đều.

Ta chỉ còn phải chứng minh BĐT phía bên phải của $(**)$:
$$(a + b + c)\left(\frac{1}{a} + \frac{1}{b} + \frac{1}{c}\right) \le 5 + 2\left(\frac{a}{c} + \frac{c}{a}\right) \qquad (1)$$
$$\begin{aligned}
(1) &\iff \frac{a}{b} + \frac{b}{a} + \frac{b}{c} + \frac{c}{b} \le 2 + \frac{a}{c} + \frac{c}{a} \qquad (2) \\
&\iff a^2b + c^2b + 2abc \ge a^2c + b^2c + b^2a + c^2a \\
&\iff (a - b)(ab + bc - ca - c^2) \ge 0 \\
&\iff (a + c)(a - b)(b - c) \ge 0. \qquad (3)
\end{aligned}$$
Vì $h_a \le h_b \le h_c$ hay $\dfrac{2S}{a} \le \dfrac{2S}{b} \le \dfrac{2S}{c}$ suy ra $a \ge b \ge c$ nên (3) đúng $\implies$ (2) đúng $\implies$ (1) đúng. Dấu đẳng thức ở (1) xảy ra khi và chỉ khi hoặc $a = b$, hoặc $b = c$, nghĩa là khi tam giác $ABC$ cân ở $C$ hoặc cân ở $A$.

*Kết luận:* Hai dấu đẳng thức ở $(*)$ đạt được đồng thời khi và chỉ khi $ABC$ là một tam giác đều. — **Nguyễn Đăng Phất**

---

## Bài T10/292

*Cho tứ diện $ABCD$ có từng cặp cạnh đối diện bằng nhau. Gọi $\varphi$ là số đo góc nhị diện cạnh $AB$ của tứ diện. Chứng minh rằng:*
*a) $\cos\varphi = 1 - 2\operatorname{cotg} A \cdot \operatorname{cotg} B$.*
*b) $\sin\varphi \le \dfrac{1}{\sqrt{2\sin A \sin B}}$, trong đó $A, B$ là các góc của tam giác $ABC$. Đẳng thức xảy ra khi nào?*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/296/figures/fig-08-t10-292.svg' | relative_url }}" alt="Hình minh họa Bài T10/292">
</figure>

**Lời giải.**

a) Đặt $AB = CD = a$, $AC = BD = b$, $BC = AD = c$. Giả sử $S_0, R_0, \alpha$ lần lượt là diện tích một mặt nào đó của tứ diện $ABCD$, bán kính đường tròn ngoại tiếp $\triangle ABC$, góc giữa $AB$ và $CD$. Chiếu toàn bộ tứ diện $ABCD$ lên $\text{mp}(P)$ vuông góc với $AB$. Gọi $A_1$ là hình chiếu của $A, B$ lên $\text{mp}(P)$, $C_1, D_1$ lần lượt là hình chiếu của $C, D$ lên mặt phẳng đó. Gọi $CH, DK$ là đường cao của $\triangle CAB, \triangle DAB$ tương ứng.

Khi đó $\widehat{C_1A_1D_1} = \varphi$ và $A_1C_1 = CH = \dfrac{2S_0}{a}$, $A_1D_1 = DK = \dfrac{2S_0}{a}$, $C_1D_1 = a\sin\alpha$.

Áp dụng định lí hàm số côsin cho $\triangle A_1C_1D_1$ ta có:
$$C_1D_1^2 = A_1C_1^2 + A_1D_1^2 - 2A_1C_1 \cdot A_1D_1 \cdot \cos\varphi \iff \frac{a^2\sin^2\alpha}{4} = \frac{2S_0^2(1 - \cos\varphi)}{a^2}. \qquad (1)$$
Sử dụng phương pháp hình hộp ngoại tiếp tứ diện ta nhận được hệ thức $\cos\alpha = \dfrac{|c^2 - b^2|}{a^2}$. Do đó từ (1) suy ra:
$$2S_0^2(1 - \cos\varphi) = \frac{1}{4}(a^2 + c^2 - b^2)(a^2 + b^2 - c^2) = a^2bc\cos A\cos B. \qquad (2)$$
Từ $S_0 = \dfrac{abc}{4R_0}$, $b = 2R_0\sin B$, $c = 2R_0\sin A$ và (2), ta nhận được:
$$\sin A\sin B(1 - \cos\varphi) = 2\cos A\cos B \iff 2\operatorname{cotg} A \cdot \operatorname{cotg} B + \cos\varphi = 1 \quad (\text{đpcm}).$$

b) *(Dựa theo Nguyễn Xuân Trường, 12A1, THPT chuyên Vĩnh Phúc)* Sử dụng kết quả câu a), ta có:
$$\sin^2\varphi = 1 - \cos^2\varphi = 1 - (1 - 2\operatorname{cotg} A\operatorname{cotg} B)^2 = 4\operatorname{cotg} A\operatorname{cotg} B(1 - \operatorname{cotg} A\operatorname{cotg} B) = \frac{8\cos A\cos B\cos C}{2\sin^2 A\sin^2 B}. \qquad (3)$$
Với mọi $\triangle ABC$ ta có bất đẳng thức $\cos A\cos B\cos C \le \dfrac{1}{8}$, dấu bằng xảy ra khi và chỉ khi $\triangle ABC$ đều. Do đó từ (3) ta được:
$$\sin\varphi \le \frac{1}{\sqrt{2\sin A\sin B}} \quad (\text{đpcm}).$$
Dấu đẳng thức xảy ra khi và chỉ khi $ABCD$ là tứ diện đều. — **Hồ Quang Vinh**

---

## Bài L1/292

*Một chiếc thuyền khối lượng $m = 50\text{ kg}$ chuyển động thẳng trên mặt nước với vận tốc đầu $v_0 = 10\text{ m/s}$, chịu lực cản của nước $\vec{F}_c = -\alpha\vec{v}$ với $\vec{v}$ là vận tốc của thuyền, $\alpha$ là hằng số dương.*
*a) Biết quãng đường thuyền đi được khi vận tốc giảm từ $v_0$ đến $v = 5\text{ m/s}$ là $40\text{ m}$. Xác định $\alpha$ và thời gian thuyền đi được quãng đường đó.*
*b) Xác định quãng đường thuyền đi được đến khi dừng lại và thời gian đi quãng đường đó.*

**Lời giải.**

a) Chọn trục $Ox$ hướng theo chiều chuyển động của thuyền. Áp dụng định luật II Niutơn ta có:
$$ma = m\frac{dv}{dt} = -\alpha v \qquad (1) \implies dv = -\frac{\alpha}{m}dx \quad \left(\text{vì } v = \frac{dx}{dt}\right).$$
$$\implies \int_{v_0}^v dv = \int_0^x -\frac{\alpha}{m}\,dx \implies \alpha = m\frac{v_0 - v}{x} = 50\cdot\frac{10 - 5}{40} = 6{,}25\text{ (kg/s)}. \qquad (2)$$
Ngoài ra, theo (1): $\dfrac{dv}{v} = -\dfrac{\alpha}{m}\,dt \implies t = \dfrac{m}{\alpha}\ln\dfrac{v_0}{v} = 8\ln 2 \approx 5{,}5\text{ s}$ (3).

b) Theo (2) quãng đường lớn nhất mà thuyền đi được (ứng với $v = 0$) là $x_{\max} = \dfrac{m}{\alpha}v_0 = 80\text{ m}$.

Ngoài ra, từ (3) suy ra $v = v_0 e^{-\frac{\alpha}{m}t}$. Do đó $v = 0$ ứng với $t = \infty$: sau khoảng thời gian rất lớn thuyền dừng lại. Trên thực tế thời gian đi là hữu hạn vì quy luật phụ thuộc vào vận tốc của lực cản không còn như trên. — **Mai Anh**

---

## Bài L2/292

*Cho mạch điện như hình vẽ: $C_1 = C_2 = C_3 = \dfrac{1}{2}C_4 = 45\,\mu\text{F}$; $U = 24\text{ V}$; $R = 11\,\Omega$. Ban đầu các khóa $K, K_1, K_2$ đều mở, các tụ chưa tích điện. Đóng khóa $K$, các tụ tích điện hoàn toàn. Sau đó, mở khóa $K$ và đóng đồng thời hai khóa $K_1, K_2$.*
*a) Tìm nhiệt lượng tổng cộng tỏa ra trên các điện trở cho đến khi trạng thái mạch điện đã ổn định.*
*b) Xác định cường độ dòng điện chạy qua các điện trở khi $U_{C_2} = \dfrac{1}{12}U$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/296/figures/fig-08-l2-292.svg' | relative_url }}" alt="Mạch điện Bài L2/292">
</figure>

**Lời giải.**

a) Khi $K$ đóng, các tụ điện tích lũy năng lượng tổng cộng là:
$$W_0 = \frac{1}{2}\cdot 2CU^2 + \frac{1}{2}\cdot\frac{C}{3}U^2 = \frac{7}{6}CU^2.$$
Khi mở $K$ và đóng đồng thời $K_1, K_2$ thì các tụ mắc song song. Áp dụng định luật bảo toàn điện tích, tính được hiệu điện thế $U'$ trên các tụ điện:
$$(3C + 2C)U' = \frac{CU}{3} + 2CU \implies U' = \frac{7U}{15}.$$
Lúc này năng lượng tổng cộng của các tụ điện là $W = \dfrac{1}{2}\cdot 5C U'^2 = \dfrac{49}{90}CU^2$. Nhiệt lượng tỏa ra trên các điện trở là:
$$\Delta W = W_0 - W = \frac{28}{45}CU^2 \approx 1{,}62\cdot 10^{-2}\text{ J}.$$

b) Mạch có tính đối xứng nên cường độ dòng điện qua các điện trở như nhau và luôn có $U_{C_1} = U_{C_3}$. Dòng điện qua các điện trở có cường độ $I_1, I_2$ ứng với khi $U_{MN} = \dfrac{1}{12}U$ và khi $U_{MN} = -\dfrac{1}{12}U$.
- Tại thời điểm $t_1$ khi $U_{MN} = U_2 = \dfrac{1}{12}U$, áp dụng định luật bảo toàn điện tích tại nút $A$ ta có $2U_1 + 2U_4 - U_2 = \dfrac{7}{3}U$ (1). Ngoài ra xét các mắt $AMNBA$ và $AMNA$ ta có $2U_1 + U_2 - U_4 = 0$ (2) và $U_1 + U_2 - I_1 R = 0$ (3). Từ (1), (2), (3) tìm được $I_1 = \dfrac{11U}{24R} = 1\text{ A}$.
- Tương tự, tại thời điểm $t_2$ khi $U_{MN} = -\dfrac{1}{12}U$, ta có các phương trình: $2U'_1 + 2U'_4 + U'_2 = \dfrac{7}{3}U$ (4); $2U'_1 - U'_2 - U'_4 = 0$ (5); và $U'_1 - U'_2 - I_2 R = 0$ (6). Từ đó tìm được $I_2 = \dfrac{23U}{72R} = \dfrac{23}{33} \approx 0{,}7\text{ (A)}$. — **Mai Anh**
