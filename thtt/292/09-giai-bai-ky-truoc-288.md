---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 288)"
slug: "09-giai-bai-ky-truoc-288"
section: "Giải bài kì trước"
author: "Tố Nguyên, Vũ Đình Hòa, L.T.N, Việt Hải, Vũ Kim Thủy, Đặng Hùng Thắng, Nguyễn Văn Mậu, Nguyễn Minh Đức, Nguyễn Đăng Phất, Mai Anh"
issue: 292
month: "10"
year: 2001
magazine_pages: "14–21"
pages: "14–21"
lang: vi
permalink: /thtt/292/09-giai-bai-ky-truoc-288/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/292/photos/banner-giai-bai-ky-truoc.webp' | relative_url }}" alt="Chuyên mục Giải bài kì trước">
</figure>

## Bài T1/288

*Tìm tất cả các số nguyên tố $p_1, p_2, p_3, p_4, p_5, p_6, p_7, p_8$ sao cho*
$$p_1^2 + p_2^2 + p_3^2 + p_4^2 + p_5^2 + p_6^2 + p_7^2 = p_8^2.$$

**Lời giải.** Với $p$ là số nguyên tố thì:
- hoặc $p = 2$ (chẵn), khi đó $p^2 = 4$;
- hoặc $p = 2m + 1$ (lẻ), khi đó $p^2 = 4m(m + 1) + 1 \equiv 1 \pmod{8}$.

Bây giờ từ $\displaystyle\sum_{i=1}^7 p_i^2 = p_8^2$ (1) suy ra $p_8^2 \ge 28$ và $p_8^2 \equiv 1 \pmod{8}$ (2).

Gọi $k$ là số các số chẵn trong dãy số $p_1, p_2, \dots, p_7$ ($0 \le k \le 7$) thì $\displaystyle\sum_{i=1}^7 p_i^2 = 4k + A$, trong đó $A$ là tổng bình phương tất cả các số lẻ trong dãy $p_1, p_2, \dots, p_7$ (gồm $7 - k$ số lẻ). Do đó:
$$\sum_{i=1}^7 p_i^2 \equiv 4k + (7 - k) \cdot 1 = 3k + 7 \pmod{8}. \qquad (3)$$

Từ $(1), (2), (3)$ suy ra $(3k + 6) \vdots 8 \iff 3(k + 2) \vdots 8$. Do $(3, 8) = 1$ nên $(k + 2) \vdots 8 \iff k = 6$ (vì $0 \le k \le 7$).

Nghĩa là trong dãy $p_1, p_2, \dots, p_7$ có đúng $6$ số bằng $2$. Giả sử $p_1 = p_2 = \dots = p_6 = 2$. Khi đó từ $(1)$ ta có $24 + p_7^2 = p_8^2$ hay $(p_8 - p_7)(p_8 + p_7) = 24$ (4). Do $p_7, p_8$ đều lẻ và $p_8 - p_7 < p_8 + p_7$ nên từ $(4)$ ta có $(p_8 - p_7, p_8 + p_7) = (2, 12)$ hoặc $(4, 6)$, giải ra $(p_7, p_8) = (5, 7)$ hoặc $(1, 5)$ (loại).

Tóm lại tất cả các số cần tìm là các bộ $(p_1, p_2, \dots, p_7, p_8)$ trong đó $(p_1, p_2, \dots, p_7)$ là một hoán vị của $(2, 2, 2, 2, 2, 2, 5)$ và $p_8 = 7$. — **Tố Nguyên**

## Bài T2/288

*Cho các số dương $a, b, c$ thỏa mãn $abc = 1$. Chứng minh rằng:*
$$\frac{a^3}{(1 + b)(1 + c)} + \frac{b^3}{(1 + c)(1 + a)} + \frac{c^3}{(1 + a)(1 + b)} \ge \frac{3}{4}.$$

**Lời giải** *(của bạn Lê Bảo Khánh, 9E, PTNK Lê Lợi, Hà Đông, Hà Tây).*

Áp dụng BĐT Côsi được:
$$\frac{a^3}{(1 + b)(1 + c)} + \frac{1 + b}{8} + \frac{1 + c}{8} \ge 3\sqrt[3]{\frac{a^3(1 + b)(1 + c)}{(1 + b)(1 + c) \cdot 64}} = \frac{3a}{4}.$$
Tương tự cho hai phân thức còn lại. Cộng theo từng vế ba bất đẳng thức trên, ta có:
$$\frac{a^3}{(1 + b)(1 + c)} + \frac{b^3}{(1 + c)(1 + a)} + \frac{c^3}{(1 + a)(1 + b)} + \frac{3}{4} \ge \frac{a + b + c}{2}.$$
Vì $a + b + c \ge 3\sqrt[3]{abc} = 3$, do đó:
$$\frac{a^3}{(1 + b)(1 + c)} + \frac{b^3}{(1 + c)(1 + a)} + \frac{c^3}{(1 + a)(1 + b)} \ge \frac{3}{4}.$$
Đẳng thức xảy ra chỉ khi $a = b = c = 1$. — **Vũ Đình Hòa**

## Bài T3/288

*Tìm điều kiện cần và đủ đối với các số $a, b, c$ để phương trình sau vô nghiệm:*
$$a(ax^2 + bx + c)^2 + b(ax^2 + bx + c) + c = x.$$

**Lời giải.** Đặt $f(x) = ax^2 + bx + c$ thì phương trình đã cho trở thành $f(f(x)) = x \quad (*)$. Xét $g(x) = f(x) - x = ax^2 + (b - 1)x + c$.
- Nếu phương trình $g(x) = 0$ có nghiệm $x_0$ thì $f(x_0) = x_0 \implies f(f(x_0)) = f(x_0) = x_0$ nên $x_0$ là nghiệm của $(*)$.
- Nếu phương trình $g(x) = 0$ vô nghiệm thì $g(x) \ne 0$ với mọi $x$:
  - Khả năng 1: $g(x) > 0\;\forall x \implies f(x) > x\;\forall x \implies f(f(x)) > f(x) > x\;\forall x$, nên $(*)$ vô nghiệm.
  - Khả năng 2: $g(x) < 0\;\forall x \implies f(x) < x\;\forall x \implies f(f(x)) < f(x) < x\;\forall x$, nên $(*)$ vô nghiệm.

Từ đó $(*)$ vô nghiệm $\iff g(x) = 0$ vô nghiệm $\iff (a = 0, b = 1, c \ne 0)$ hoặc $(b - 1)^2 < 4ac$.

*(Cách phân tích thành nhân tử: $(*) \iff [ax^2 + (b - 1)x + c][a^2x^2 + a(b + 1)x + ac + b + 1] = 0$; nếu $(b - 1)^2 < 4ac$ thì $\Delta_2 = a^2[(b - 1)^2 - 4ac - 4] < 0$).* — **L.T.N**

## Bài T4/288

*Gọi $M$ là trung điểm cạnh $BC$ của tam giác $ABC$. Gọi $E$ và $F$ tương ứng là chân đường vuông góc kẻ từ $B$ tới $AC$ và từ $C$ tới $AB$. Biết tam giác $MEF$ là tam giác đều, tính tỉ số $\dfrac{IK}{R}$, trong đó $I$ là tâm đường tròn nội tiếp $\triangle ABC$ và $K$ là giao điểm (khác $A$) của tia $AI$ với đường tròn bán kính $R$ ngoại tiếp $\triangle ABC$.*

**Lời giải.** Từ $\widehat{BIK} = \dfrac{\widehat{A}}{2} + \dfrac{\widehat{B}}{2}$ và $\widehat{IBK} = \widehat{CBK} + \dfrac{\widehat{B}}{2}$ suy ra $\widehat{BIK} = \widehat{IBK} \implies BK = IK$ (1).

Chú ý $MF = BM = MC = ME$ nên $\triangle MEF$ cân ở đỉnh $M$. Vậy $\triangle MEF$ đều $\iff \widehat{EMF} = 60^\circ$ (2).

Khi $\widehat{A} = 90^\circ$ thì $E \equiv F \implies$ trái giả thiết nên chỉ xét $2$ trường hợp:

**a) $\triangle ABC$ có góc $A$ nhọn (Hình 1):**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/292/figures/fig-292-07-t4-288-hinh1.svg' | relative_url }}" alt="Hình 1 lời giải Bài T4/288 (góc A nhọn)">
  <figcaption>Hình 1 ($\widehat{A} < 90^\circ$)</figcaption>
</figure>

$$\widehat{EMF} = 180^\circ - (\widehat{BMF} + \widehat{CME}) = 180^\circ - (180^\circ - 2\widehat{FBM} + 180^\circ - 2\widehat{ECM}) = 2(\widehat{FBM} + \widehat{ECM} - 90^\circ) = 180^\circ - 2\widehat{A}. \qquad (3)$$
Theo $(2)$ thì $\widehat{EMF} = 60^\circ$, từ $(3)$ có $180^\circ - 2\widehat{A} = 60^\circ \iff \widehat{A} = 60^\circ \iff \widehat{BAK} = 30^\circ \iff \widehat{BOK} = 60^\circ \iff BK = R$. Từ $(1)$ có $\dfrac{IK}{R} = 1$.

**b) $\triangle ABC$ có góc $A$ tù (Hình 2):**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/292/figures/fig-292-08-t4-288-hinh2.svg' | relative_url }}" alt="Hình 2 lời giải Bài T4/288 (góc A tù)">
  <figcaption>Hình 2 ($\widehat{A} > 90^\circ$)</figcaption>
</figure>

$$\widehat{EMF} = 180^\circ - (\widehat{BME} + \widehat{CMF}) = 2(\widehat{EBC} + \widehat{FCB} - 90^\circ) = 180^\circ - 2(\widehat{ECB} + \widehat{FBC}) = 2\widehat{A} - 180^\circ. \qquad (4)$$
Từ $(2)$ và $(4)$ có $2\widehat{A} - 180^\circ = 60^\circ \iff \widehat{A} = 120^\circ \iff \widehat{BAK} = 60^\circ \iff \widehat{BOK} = 120^\circ \iff BK = R\sqrt{3}$. Từ $(1)$ có $\dfrac{IK}{R} = \sqrt{3}$. — **Việt Hải**

## Bài T5/288

*Cho tứ giác $ABCD$ nội tiếp một đường tròn. Điểm $P$ chạy trên cung $BC$ không chứa $A$. Gọi $M$ và $N$ lần lượt là giao điểm của $BC$ với $PA$ và $PD$. Tính độ dài lớn nhất của $MN$.*

**Lời giải.** Trên đường thẳng $BC$ lấy $E$ trên tia $NM$ và $F$ trên tia $MN$ (tức $M$ ở giữa $E$ và $N$, $N$ ở giữa $M$ và $F$) sao cho $\widehat{AEB} = \widehat{DFC} = \widehat{APD} = \alpha$. Do $P \in \widehat{AD}$ cố định nên $\widehat{APD} = \alpha$ không đổi, do đó $E, F$ cố định.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/292/figures/fig-292-09-t5-288-tu-giac-noi-tiep.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T5/288">
  <figcaption>Hình vẽ Bài T5/288</figcaption>
</figure>

Vì $\widehat{AEM} = \widehat{APN}$ nên tứ giác $AEPN$ nội tiếp, suy ra $\widehat{EAM} = \widehat{ENP} = \widehat{DNF}$. Từ đó $\triangle EAM \sim \triangle FND$ nên $\dfrac{AE}{EM} = \dfrac{NF}{FD}$ hay $AE \cdot DF = EM \cdot NF$.

Ta có:
$$MN = EF - (EM + NF) \le EF - 2\sqrt{EM \cdot NF} = EF - 2\sqrt{AE \cdot DF}.$$
Vậy $MN$ lớn nhất bằng $EF - 2\sqrt{AE \cdot DF}$ với $E, F$ xác định như trên và $EM = NF = \sqrt{AE \cdot DF}$.

*Cách dựng $P$ để xác định vị trí $M, N$:* Dựng các cung chứa góc $\alpha$ trên $AB, CD$ cắt đường thẳng $BC$ tại $E, F$ nằm ngoài đoạn $BC$. Dựng $Q$ trên tia đối của $EA$ sao cho $EQ = DF$. Dựng tia $Ex \perp AQ$ cắt đường tròn đường kính $AQ$ tại $M'$. Đường tròn tâm $E$ bán kính $EM'$ cắt $BC$ tại $M$. $AM$ cắt đường tròn ngoại tiếp tứ giác $ABCD$ tại $P$, giao của $PD$ và $BC$ là $N$. — **Vũ Kim Thủy**

## Bài T6/288

*Cho số nguyên tố $p > 2$ sao cho $p - 2$ chia hết cho $3$. Chứng minh rằng trong tập hợp các số dạng $y^2 - x^3 - 1$ trong đó $x, y$ là các số nguyên không âm nhỏ hơn $p$ có nhiều nhất là $p - 1$ số chia hết cho $p$.*

**Lời giải** *(của bạn Võ Văn Thành, 10A, ĐHKHTN – ĐHQG Hà Nội).*

Trước hết ta chứng minh nhận xét: *Tập hợp $\{0^3, 1^3, \dots, (p - 1)^3\}$ lập thành một hệ thặng dư đầy đủ $\pmod{p}$.* Thật vậy, giả sử $a^3 \equiv b^3 \pmod{p}$ ($a, b \in \{0, \dots, p - 1\}$). Ta có $a = 0 \iff b = 0$. Giả sử $a, b \ne 0$. Theo định lí Phécma nhỏ $a^{p - 1} \equiv b^{p - 1} \equiv 1 \pmod{p}$. Theo giả thiết $p = 3k + 2 \implies a^{3k + 1} \equiv b^{3k + 1} \pmod{p}$. Mặt khác $a^3 \equiv b^3 \pmod{p} \implies a^{3k} \equiv b^{3k} \pmod{p}$. Suy ra $a \equiv b \pmod{p}$, mà $a, b < p$ nên $a = b$.

Như vậy với mỗi $y \in \{0, 1, \dots, p - 1\}$ tồn tại duy nhất $x \in \{0, 1, \dots, p - 1\}$ để $x^3 \equiv y^2 - 1 \pmod{p}$. Nói cách khác có đúng $p$ cặp $(y, x)$ với $0 \le x, y \le p - 1$ để $y^2 - x^3 - 1$ chia hết cho $p$. Lại có hai cặp $(y, x) = (1, 0)$ và $(y, x) = (3, 2)$ cho cùng một giá trị $y^2 - x^3 - 1 = 0$. Vậy tập $\{y^2 - x^3 - 1\}$ ở đó $y^2 - x^3 - 1$ chia hết cho $p$ có nhiều nhất $p - 1$ giá trị phân biệt.

*(Nhận xét: Bạn Nguyễn Lâm Tuyền, Hòa Bình chỉ ra với $p > 5$ còn có $(3, 0)$ và $(6, 3)$ cùng cho giá trị $8$, nên kết luận có thể thay "$p - 1$" bằng "$p - 2$").* — **Đặng Hùng Thắng**

## Bài T7/288

*Giải phương trình*
$$\sqrt[3]{81x - 8} = x^3 - 2x^2 + \frac{4}{3}x - 2. \qquad (*)$$

**Lời giải** *(của đa số các bạn).*

Đặt $\sqrt[3]{81x - 8} + 2 = 3y$ thì $3x = y^3 - 2y^2 + \dfrac{4}{3}y$. Kết hợp với $(*)$ ta được hệ:
$$\begin{cases} 3y = x^3 - 2x^2 + \dfrac{4}{3}x \\ 3x = y^3 - 2y^2 + \dfrac{4}{3}y. \end{cases}$$
Trừ từng vế ta được:
$$(x - y)\left(x^2 + xy + y^2 - 2x - 2y + \frac{13}{3}\right) = 0. \qquad (**)$$
Do $x^2 + xy + y^2 - 2x - 2y + \dfrac{13}{3} = \dfrac{1}{2}(x + y)^2 + \dfrac{1}{2}(x - 2)^2 + \dfrac{1}{2}(y - 2)^2 + \dfrac{1}{3} > 0$ nên $(**) \iff y = x$, và $(*) \iff 3x = x^3 - 2x^2 + \dfrac{4}{3}x \implies x_1 = 0,\; x_{2, 3} = \dfrac{3 \mp 2\sqrt{6}}{3}$. — **Nguyễn Văn Mậu**

## Bài T8/288

*Cho các số dương $a, b, c$ thỏa mãn $a^2 b^2 + b^2 c^2 + c^2 a^2 \ge a^2 b^2 c^2$. Chứng minh rằng:*
$$\frac{a^2 b^2}{c^3(a^2 + b^2)} + \frac{b^2 c^2}{a^3(b^2 + c^2)} + \frac{c^2 a^2}{b^3(c^2 + a^2)} \ge \frac{\sqrt{3}}{2}.$$

**Lời giải.** Gọi $A$ là vế trái. Đặt $a = \dfrac{1}{x}, b = \dfrac{1}{y}, c = \dfrac{1}{z}$. Từ giả thiết ta có $x, y, z > 0$, $x^2 + y^2 + z^2 \ge 1$ và
$$A = \frac{x^3}{y^2 + z^2} + \frac{y^3}{z^2 + x^2} + \frac{z^3}{x^2 + y^2}.$$
Kí hiệu $B = x(y^2 + z^2) + y(z^2 + x^2) + z(x^2 + y^2)$. Theo BĐT Bunhiacôpxki:
$$A \cdot B \ge (x^2 + y^2 + z^2)^2. \qquad (1)$$
Mặt khác áp dụng BĐT Bunhiacôpxki và $(u + v + s)^2 \ge 3(uv + vs + su)$ ta có:
$$\begin{aligned}
B^2 &= \left(x\sqrt{y^2 + z^2}\cdot\sqrt{y^2 + z^2} + y\sqrt{z^2 + x^2}\cdot\sqrt{z^2 + x^2} + z\sqrt{x^2 + y^2}\cdot\sqrt{x^2 + y^2}\right)^2 \\
&\le \left[x^2(y^2 + z^2) + y^2(z^2 + x^2) + z^2(x^2 + y^2)\right] \cdot 2(x^2 + y^2 + z^2) \\
&= 4(x^2 y^2 + y^2 z^2 + z^2 x^2)(x^2 + y^2 + z^2) \le \frac{4}{3}(x^2 + y^2 + z^2)^3. \qquad (2)
\end{aligned}$$
Kết hợp $(1)$ và $(2)$ được $A \ge \dfrac{(x^2 + y^2 + z^2)^2}{B} \ge \dfrac{\sqrt{3}}{2}\sqrt{x^2 + y^2 + z^2} \ge \dfrac{\sqrt{3}}{2}$. Đẳng thức xảy ra $\iff x = y = z = \dfrac{1}{\sqrt{3}}$, tức là $a = b = c = \sqrt{3}$. — **Nguyễn Minh Đức**

## Bài T9/288

*Chứng minh rằng với tam giác $ABC$ bất kì:*
$$(\sin A)^{\sin B} + (\sin B)^{\sin C} + (\sin C)^{\sin A} > 1{,}19. \qquad (1)$$
*(Nhiều bạn lấy ví dụ chứng tỏ đề ra T9/288 THTT 6/2001 chưa chính xác; xin sửa lại như trên).*

**Lời giải.** Chú ý hai sự kiện:
- *Sự kiện 1:* $(x^x)' = x^x(1 + \ln x) = 0 \iff x = \dfrac{1}{e}$. Hệ quả: với mọi $x > 0$ thì $x^x \ge \dfrac{1}{\sqrt[e]{e}} \approx 0{,}6922$ (2).
- *Sự kiện 2:* Với mọi $u, v \in (0, 1)$, dùng BĐT Bernoulli:
$$u^v = \frac{u}{u^{1 - v}} = \frac{u}{(1 - (1 - u))^{1 - v}} > \frac{u}{1 - (1 - u)(1 - v)} = \frac{u}{u + v - uv} > \frac{u}{u + v}. \qquad (3)$$

Không mất tính tổng quát giả sử $\sin A \ge \max\{\sin B, \sin C\}$. Theo $(2)$: $(\sin A)^{\sin B} \ge (\sin A)^{\sin A} \ge \dfrac{1}{\sqrt[e]{e}}$ (4).
Mặt khác theo $(3)$ và $\sin A < \sin B + \sin C$:
$$(\sin B)^{\sin C} + (\sin C)^{\sin A} > \frac{\sin B}{\sin B + \sin C} + \frac{\sin C}{\sin C + \sin A} > \frac{\sin B + \sin C}{2\sin B + 2\sin C} = \frac{1}{2}. \qquad (5)$$
Cộng $(4)$ và $(5)$ ta được $(1)$ (vì $\dfrac{1}{\sqrt[e]{e}} + \dfrac{1}{2} \approx 1{,}1922 > 1{,}19$).

*(Dự đoán: $(\sin A)^{\sin B} + (\sin B)^{\sin C} + (\sin C)^{\sin A} > \dfrac{1}{\sqrt[e]{e}} + 1$ với mọi $\triangle ABC$).* — **Nguyễn Minh Đức**

## Bài T10/288

*Cho tứ diện $SABC$ với $SA = a, SB = b, SC = c$. Một mặt phẳng thay đổi luôn đi qua trọng tâm của tứ diện, cắt các cạnh $SA, SB, SC$ tại các điểm $D, E, F$ tương ứng. Tìm giá trị nhỏ nhất của biểu thức*
$$\frac{1}{SD^2} + \frac{1}{SE^2} + \frac{1}{SF^2}.$$

**Lời giải** *(của nhiều bạn).*

Gọi $G$ là trọng tâm của tứ diện $SABC$, ta có $\overrightarrow{SG} = \dfrac{1}{4}(\overrightarrow{SA} + \overrightarrow{SB} + \overrightarrow{SC}) = \dfrac{1}{4}\left(\dfrac{SA}{SD}\overrightarrow{SD} + \dfrac{SB}{SE}\overrightarrow{SE} + \dfrac{SC}{SF}\overrightarrow{SF}\right)$. Vì bốn điểm $D, E, F, G$ đồng phẳng nên:
$$\frac{1}{4}\left(\frac{SA}{SD} + \frac{SB}{SE} + \frac{SC}{SF}\right) = 1 \iff \frac{a}{x} + \frac{b}{y} + \frac{c}{z} = 4 \qquad (3)$$
với $SD = x, SE = y, SF = z$ và $0 < x \le a,\; 0 < y \le b,\; 0 < z \le c$ (4).

Áp dụng BĐT Bunhiacôpxki cho $q(x, y, z) = \dfrac{1}{x^2} + \dfrac{1}{y^2} + \dfrac{1}{z^2}$:
$$16 = \left(a\cdot\frac{1}{x} + b\cdot\frac{1}{y} + c\cdot\frac{1}{z}\right)^2 \le (a^2 + b^2 + c^2)\left(\frac{1}{x^2} + \frac{1}{y^2} + \frac{1}{z^2}\right) \implies q(x, y, z) \ge \frac{16}{a^2 + b^2 + c^2}.$$
Đẳng thức đạt được $\iff ax = by = cz \iff x = \dfrac{a^2 + b^2 + c^2}{4a},\; y = \dfrac{a^2 + b^2 + c^2}{4b},\; z = \dfrac{a^2 + b^2 + c^2}{4c}$.
*(Chú ý điều kiện $x \le a, y \le b, z \le c$ tức $a^2 + b^2 + c^2 \le 4\min(a^2, b^2, c^2)$; khi $ax = by = cz$, sáu điểm $A, B, C, D, E, F$ cùng thuộc một mặt cầu).* — **Nguyễn Đăng Phất**

## Bài L1/288

*Một vật nhỏ khối lượng $m$ đặt ở đỉnh của một bán cầu nhẵn, bán kính $R$. Người ta tác dụng vào vật một lực không đổi $\vec{F}$ theo phương ngang và nó trượt xuống. Hãy xác định:*
*a) Vận tốc của vật lúc nó rời mặt cầu.*
*b) Góc $\theta_0$ giữa phương thẳng đứng và bán kính vectơ từ tâm $O$ của quả cầu đến vị trí mà vật rời khỏi mặt cầu. Tính $\theta_0$ khi $F = mg$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/292/figures/fig-292-10-l1-288-ban-cau.svg' | relative_url }}" alt="Phân tích lực tác dụng lên vật trượt trên bán cầu trong Bài L1/288">
  <figcaption>Hình vẽ Bài L1/288</figcaption>
</figure>

**Lời giải.**
a) Áp dụng định luật II Niutơn chiếu lên phương bán kính: $mg\cos\theta - F\sin\theta - N = \dfrac{mv^2}{R}$. Vật rời khỏi mặt cầu tại $\theta = \theta_0$ khi $N = 0$:
$$mg\cos\theta_0 - F\sin\theta_0 = \frac{mv^2}{R}. \qquad (1)$$
Áp dụng định lí về động năng:
$$mgR(1 - \cos\theta_0) + FR\sin\theta_0 = \frac{mv^2}{2}. \qquad (2)$$

b) Từ $(1)$ và $(2)$ suy ra $g\cos\theta_0 - \dfrac{F}{m}\sin\theta_0 = \dfrac{2g}{3}$ (3) (và $v = \sqrt{\dfrac{2gR}{3}}$). Đặt $\dfrac{F}{m} = a_0$, chia hai vế cho $\sqrt{g^2 + a_0^2}$ và đặt $\sin\varphi = \dfrac{g}{\sqrt{g^2 + a_0^2}}, \cos\varphi = \dfrac{a_0}{\sqrt{g^2 + a_0^2}}$ ta được:
$$\sin(\varphi - \theta_0) = \frac{2g}{3\sqrt{g^2 + a_0^2}} \implies \theta_0 = \varphi - \arcsin\left(\frac{2g}{3\sqrt{g^2 + a_0^2}}\right).$$
Khi $F = mg$ thì $a_0 = g \implies \varphi = 45^\circ$ và $\theta_0 = 45^\circ - \arcsin\dfrac{\sqrt{2}}{3} \approx 16^\circ 53'$. — **Mai Anh**

## Bài L2/288

*Một xilanh kín đặt thẳng đứng có $2$ pittông chia thành $3$ ngăn. Mỗi phần chứa một mol khí lí tưởng. Khi nhiệt độ các ngăn khí là $T_1$ thì tỉ số thể tích các phần là $V_1 : V_2 : V_3 = 5 : 3 : 1$. Khi nhiệt độ các phần là $T_2$ thì tỉ số thể tích các phần là $V'_1 : V'_2 : V'_3 = x : 2 : 1$. Tìm $x$ và $\dfrac{T_2}{T_1}$. Bỏ qua ma sát giữa các pittông và xilanh.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/292/figures/fig-292-11-l2-288-xilanh.svg' | relative_url }}" alt="Xilanh kín 3 ngăn với 2 pittông m1, m2 trong Bài L2/288">
  <figcaption>Sơ đồ xilanh Bài L2/288</figcaption>
</figure>

**Hướng dẫn giải.** Kí hiệu $m_1, m_2$ là khối lượng các pittông. Ở nhiệt độ $T_1$:
$$m_1 g = (P_2 - P_1)S, \quad m_2 g = (P_3 - P_2)S \implies \frac{m_1}{m_2} = \frac{1 - \dfrac{P_1}{P_2}}{\dfrac{P_3}{P_2} - 1} = \frac{1 - \dfrac{V_2}{V_1}}{\dfrac{V_2}{V_3} - 1} = \frac{1 - \dfrac{3}{5}}{3 - 1} = \frac{1}{5}. \qquad (1)$$
Tương tự ở nhiệt độ $T_2$:
$$\frac{m_1}{m_2} = \frac{1 - \dfrac{P'_1}{P'_2}}{\dfrac{P'_3}{P'_2} - 1} = \frac{1 - \dfrac{2}{x}}{2 - 1} = \frac{x - 2}{x}. \qquad (2)$$
Từ $(1)$ và $(2)$ tìm được $x = 2{,}5$.

Kí hiệu $V$ là thể tích tổng cộng của cả $3$ ngăn: $V_3 = \dfrac{V}{9}$ và $V'_3 = \dfrac{V}{5{,}5}$. Áp dụng phương trình trạng thái: $\dfrac{T_2}{T_1} = \dfrac{P'_3 V'_3}{P_3 V_3} = \dfrac{P'_3}{P_3} \cdot \dfrac{9}{5{,}5}$. Mặt khác $m_2 g = (P_3 - P_2)S = (P'_3 - P'_2)S \implies \dfrac{2}{3}P_3 = \dfrac{P'_3}{2} \implies \dfrac{P'_3}{P_3} = \dfrac{4}{3}$. Từ đó:
$$\frac{T_2}{T_1} = \frac{4}{3} \times \frac{9}{5{,}5} \approx 2{,}18.$$

— **Mai Anh**
