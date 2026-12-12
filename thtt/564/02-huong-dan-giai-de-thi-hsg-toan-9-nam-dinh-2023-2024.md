---
layout: thtt_article
title: "Hướng dẫn giải đề thi chọn học sinh giỏi lớp 9, tỉnh Nam Định, môn Toán, năm học 2023–2024"
slug: "huong-dan-giai-de-thi-hsg-toan-9-nam-dinh-2023-2024"
section: "Đề thi và lời giải"
author: "Trần Xuân Đáng (5/7/136 Phan Đình Phùng, TP. Nam Định, tỉnh Nam Định) giới thiệu"
issue: 564
month: 6
year: 2024
magazine_pages: "6–11"
pages: "6–11"
lang: vi
permalink: /thtt/564/huong-dan-giai-de-thi-hsg-toan-9-nam-dinh-2023-2024/
---

**Câu 1.**
a) *Cho $x = \sqrt{3 - 2\sqrt{2} } + \sqrt{9 - 4\sqrt{2} }$. Tính giá trị của biểu thức $T = \dfrac{x^4 + 4x^3 - 12x^2 + 8x + 1}{x^2 + 4x - 13}$.*
b) *Cho $a, b, c$ là các số thực dương thỏa mãn $a + b + c = 5$ và $\sqrt{a} + \sqrt{b} + \sqrt{c} = 3$. Chứng minh rằng*
$$\frac{\sqrt{c} - \sqrt{b} }{a + 2(\sqrt{bc} - 1)} + \frac{\sqrt{a} - \sqrt{c} }{b + 2(\sqrt{ac} - 1)} + \frac{\sqrt{a} - \sqrt{b} }{c + 2(\sqrt{ab} - 1)} = \frac{2}{\sqrt{b} - \sqrt{a} }.$$

**Lời giải.**
a) Ta có $x = \sqrt{(\sqrt{2} - 1)^2} + \sqrt{(2\sqrt{2} - 1)^2} = 3\sqrt{2} - 2 \Rightarrow x + 2 = 3\sqrt{2}$. Khi đó $(x + 2)^2 = 18 \Rightarrow x^2 + 4x - 14 = 0$. Do đó:
$$T = \frac{x^2(x^2 + 4x - 14) + 2(x^2 + 4x) + 1}{x^2 + 4x - 13} = \frac{0 + 2 \cdot 14 + 1}{14 - 13} = 29.$$
Vậy $T = 29$.

b) Vì $a + b + c = 5$ và $\sqrt{a} + \sqrt{b} + \sqrt{c} = 3$ nên $\sqrt{ab} + \sqrt{bc} + \sqrt{ca} = 2$. Ta có:
$$a + 2(\sqrt{bc} - 1) = a + 2\sqrt{bc} - (\sqrt{ab} + \sqrt{bc} + \sqrt{ca}) = a + \sqrt{bc} - \sqrt{ab} - \sqrt{ca} = (\sqrt{a} - \sqrt{b})(\sqrt{a} - \sqrt{c}).$$
Tương tự cho hai mẫu còn lại. Do đó:
$$\text{VT} = \frac{\sqrt{c} - \sqrt{b} }{(\sqrt{a} - \sqrt{b})(\sqrt{a} - \sqrt{c})} + \frac{\sqrt{a} - \sqrt{c} }{(\sqrt{b} - \sqrt{c})(\sqrt{b} - \sqrt{a})} + \frac{\sqrt{a} - \sqrt{b} }{(\sqrt{c} - \sqrt{a})(\sqrt{c} - \sqrt{b})}$$
$$= \frac{1}{\sqrt{a} - \sqrt{c} } - \frac{1}{\sqrt{a} - \sqrt{b} } + \frac{1}{\sqrt{b} - \sqrt{a} } - \frac{1}{\sqrt{b} - \sqrt{c} } + \frac{1}{\sqrt{c} - \sqrt{a} } - \frac{1}{\sqrt{c} - \sqrt{b} } = \frac{2}{\sqrt{b} - \sqrt{a} }.$$

**Câu 2.**
a) *Tìm tất cả các cặp số tự nhiên $(x; y)$ thỏa mãn $3^x(9^x + 1 - 2^y) - 9^x(1 + 2^y) + 4^y = 1$.*
b) *Cho $a, b$ là hai số nguyên dương sao cho $p = a^2 + b^2$ là số nguyên tố và $p - 5$ chia hết cho $8$. Xét $x, y$ là hai số nguyên sao cho $ax^2 - by^2$ chia hết cho $p$. Chứng minh rằng $x, y$ cùng chia hết cho $p$.*

**Lời giải.**
a) Biến đổi phương trình:
$$3^x(9^x + 1 - 2^y) - 9^x(1 + 2^y) + (2^y - 1)(2^y + 1) = 0 \Leftrightarrow (9^x + 1 - 2^y)(3^x - 1 - 2^y) = 0.$$
- **TH1:** $9^x + 1 = 2^y$. Ta có $9^x + 1 \equiv 2 \pmod{4} \Rightarrow 2^y \equiv 2 \pmod{4} \Rightarrow y = 1 \Rightarrow 9^x = 1 \Rightarrow x = 0$. Ta được $(x; y) = (0; 1)$.
- **TH2:** $3^x = 1 + 2^y$.
  - $x = 0 \Rightarrow 2^y = 0$ (loại); $x = 1 \Rightarrow y = 1$ được $(1; 1)$; $x = 2 \Rightarrow y = 3$ được $(2; 3)$.
  - Với $x \ge 3$: nếu $x$ lẻ thì $3^x \equiv 3 \pmod{4} \Rightarrow 2^y \equiv 2 \pmod{4}$ (loại vì $y \ge 2$). Nếu $x = 2m$ ($m \ge 2$) thì $(3^m - 1)(3^m + 1) = 2^y \Rightarrow 3^m - 1 = 2^p,\ 3^m + 1 = 2^q$ ($p < q, p + q = y > 3$). Suy ra $2^q - 2^p = 2 \Rightarrow p = 1, q = 2$ (mâu thuẫn $p + q > 3$).

Vậy các cặp số tự nhiên thỏa mãn là $(0; 1),\ (1; 1),\ (2; 3)$.

b) Ta có $p - 5 \mathrel{\vdots} 8 \Rightarrow p = 8k + 5$ ($k \in \mathbb{N}$). Vì $(ax^2)^{4k+2} - (by^2)^{4k+2} \mathrel{\vdots} (ax^2 - by^2) \mathrel{\vdots} p$ nên $a^{4k+2}x^{8k+4} - b^{4k+2}y^{8k+4} \mathrel{\vdots} p$.
Viết lại:
$$a^{4k+2}x^{8k+4} - b^{4k+2}y^{8k+4} = (a^{4k+2} + b^{4k+2})x^{8k+4} - b^{4k+2}(x^{8k+4} + y^{8k+4}).$$
Do $a^{4k+2} + b^{4k+2} = (a^2)^{2k+1} + (b^2)^{2k+1} \mathrel{\vdots} (a^2 + b^2) = p$ và $b < p$ nên $x^{8k+4} + y^{8k+4} \mathrel{\vdots} p$ (1).
Nếu một trong hai số $x, y$ chia hết cho $p$ thì số còn lại cũng chia hết cho $p$. Nếu cả hai không chia hết cho $p$, theo định lí Fermat bé $x^{8k+4} = x^{p-1} \equiv 1 \pmod{p}$ và $y^{8k+4} \equiv 1 \pmod{p} \Rightarrow x^{8k+4} + y^{8k+4} \equiv 2 \pmod{p}$ (mâu thuẫn (1)). Vậy cả $x$ và $y$ chia hết cho $p$.

**Câu 3.**
a) *Giải phương trình $\sqrt{10x - 5} + \sqrt{5x^2 + 5} = 3\sqrt{x^2 + 2x}$.*
b) *Giải hệ phương trình*
$$\begin{cases} x^3 - 2y^3 + xy^2 + x^2 + 2y^2 + xy = 0 \\ (x + 1)\sqrt{y + 1} + (x + 6)\sqrt{y + 6} = x^2 - 5x + 12y. \end{cases}$$

**Lời giải.**
a) Điều kiện: $x \ge \dfrac{1}{2}$. Phương trình viết lại: $\sqrt{5}(\sqrt{2x - 1} + \sqrt{x^2 + 1}) = 3\sqrt{x^2 + 2x}$.
Đặt $a = \sqrt{2x - 1} \ge 0,\ b = \sqrt{x^2 + 1} > 0 \Rightarrow a^2 + b^2 = x^2 + 2x$. Ta có:
$$\sqrt{5}(a + b) = 3\sqrt{a^2 + b^2} \Rightarrow 2a^2 - 5ab + 2b^2 = 0 \Leftrightarrow (2a - b)(a - 2b) = 0.$$
- $2a = b \Leftrightarrow 4(2x - 1) = x^2 + 1 \Leftrightarrow x^2 - 8x + 5 = 0 \Leftrightarrow x = 4 \pm \sqrt{11}$ (thỏa mãn).
- $a = 2b \Leftrightarrow 2x - 1 = 4(x^2 + 1) \Leftrightarrow 4x^2 - 2x + 5 = 0$ (vô nghiệm).

Vậy phương trình có nghiệm $x = 4 + \sqrt{11},\ x = 4 - \sqrt{11}$.

b) Điều kiện: $y \ge -1$. Phương trình (1) tương đương $(x + 1 - y)(x^2 + xy + 2y^2) = 0$.
- **TH1:** $x^2 + xy + 2y^2 = \left(x + \dfrac{y}{2}\right)^2 + \dfrac{7y^2}{4} = 0 \Rightarrow x = y = 0$ (không thỏa mãn PT 2).
- **TH2:** $y = x + 1$ ($x \ge -2$). Thay vào PT (2):
  $$(x + 1)\sqrt{x + 2} + (x + 6)\sqrt{x + 7} = x^2 + 7x + 12$$
  $$\Leftrightarrow (x + 1)(\sqrt{x + 2} - 2) + (x + 6)(\sqrt{x + 7} - 3) = x^2 + 2x - 8$$
  $$\Leftrightarrow (x - 2)\left(\frac{x + 1}{\sqrt{x + 2} + 2} + \frac{x + 6}{\sqrt{x + 7} + 3} - x - 4\right) = 0.$$
  Ta có $\dfrac{x + 1}{\sqrt{x + 2} + 2} - \dfrac{x + 2}{2} + \dfrac{x + 6}{\sqrt{x + 7} + 3} - \dfrac{x + 6}{2} < 0$ với mọi $x \ge -2$, nên nhân tử thứ hai vô nghiệm. Do đó $x = 2 \Rightarrow y = 3$.

Vậy hệ phương trình có nghiệm duy nhất $(x; y) = (2; 3)$.

**Câu 4.** *Từ điểm $M$ nằm ngoài đường tròn $(O)$, kẻ hai tiếp tuyến $MA, MB$ với đường tròn $(O)$ (với $A, B$ là hai tiếp điểm). Gọi $H$ là giao điểm của $OM$ và $AB$. Kẻ đường kính $BD$ của đường tròn $(O)$. Đường thẳng $MD$ cắt đường tròn $(O)$ tại điểm thứ hai là $C$. Tiếp tuyến tại $C$ của đường tròn $(O)$ cắt $MA, MB$ lần lượt tại $E, F$.*
a) *Chứng minh $\widehat{OCD} = \widehat{OHD}$ và $(ME + MF + EF)^2 = 4MH \cdot MO$.*
b) *Gọi $G$ là giao điểm của đường thẳng $OE$ và $AD$. Chứng minh tứ giác $OAGH$ là hình bình hành.*
c) *Chứng minh các đường thẳng $CD, HG, AF$ đồng quy.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/564/figures/fig-02-1.svg' | relative_url }}" alt="Hình vẽ Câu 4 đề thi HSG Toán 9 Nam Định 2023–2024">
</figure>

a) Trong $(O)$ có $\widehat{MAC} = \widehat{ADC} \Rightarrow \triangle MAC \sim \triangle MDA \Rightarrow MA^2 = MC \cdot MD$ (1).
Do $MA, MB$ là hai tiếp tuyến nên $MO \perp AB$; trong $\triangle MAO$ vuông tại $A$ có đường cao $AH$ nên $MA^2 = MH \cdot MO$ (4). Từ (1) và (4) suy ra $MC \cdot MD = MH \cdot MO \Rightarrow \triangle MCO \sim \triangle MHD \Rightarrow \widehat{MCO} = \widehat{MHD} \Rightarrow \widehat{OCD} = \widehat{OHD}$.

Ta có $EA = EC, FB = FC \Rightarrow ME + MF + EF = MA + MB = 2MA$. Vì $MA^2 = MH \cdot MO$ nên $(ME + MF + EF)^2 = 4MH \cdot MO$.

b) Gọi $I$ là giao điểm của $GO$ và $AH$. Ta có $AG \parallel HO$ (cùng vuông góc $AB$), $\widehat{IOA} = \dfrac{1}{2}\widehat{AOC} = \widehat{ADC} = \widehat{DMO}$. Lại có $\widehat{HIO} = \widehat{IAO} + \widehat{IOA} = \widehat{AMO} + \widehat{DMO} = \widehat{DMB}$, suy ra $\triangle IHO \sim \triangle MBD$ (g.g) $\Rightarrow \dfrac{HI}{HO} = \dfrac{MB}{BD}$ (5).
Lại có $\triangle AHO \sim \triangle MBO \Rightarrow \dfrac{HA}{HO} = \dfrac{MB}{BO} = \dfrac{2MB}{BD}$ (6). Từ (5) và (6) suy ra $AH = 2IH \Rightarrow IH = IA$. Do $AG \parallel HO$ nên $\dfrac{GI}{IO} = \dfrac{AI}{IH} = 1 \Rightarrow IG = IO$. Vậy $OAGH$ là hình bình hành.

c) Gọi $N = HG \cap CD$. Từ $OF \parallel MD$ (cùng vuông góc $BC$) $\Rightarrow \dfrac{MF}{FB} = \dfrac{DO}{BO} = 1 \Rightarrow MF = FB$. Do $HO$ là đường trung bình $\triangle ABD$ nên $AD = 2HO = 2AG \Rightarrow GD = \dfrac{3}{2}AD$.
Gọi $K = MH \cap AF$ thì $K$ là trọng tâm $\triangle AMB$, suy ra $MH = \dfrac{3}{2}KM \Rightarrow \dfrac{GD}{MH} = \dfrac{AD}{KM}$ (7).
Do $GD \parallel OM$ nên $\dfrac{ND}{NM} = \dfrac{GD}{MH}$ (8). Từ (7) và (8) có $\dfrac{ND}{NM} = \dfrac{AD}{KM}$ và $\widehat{ADN} = \widehat{KMN} \Rightarrow \triangle ADN \sim \triangle KMN$ (c.g.c) $\Rightarrow \widehat{AND} = \widehat{KNM}$. Mà $M, N, D$ thẳng hàng nên $A, K, N$ thẳng hàng, tức $A, N, F$ thẳng hàng. Vậy $CD, HG, AF$ đồng quy tại $N$.

**Câu 5.**
a) *Xét $a, b, c$ là các số thực dương thỏa mãn $a + b + c = 1$. Tìm giá trị nhỏ nhất của biểu thức $P = 14(a^2 + b^2 + c^2) + \dfrac{ab + bc + ca}{a^2b + b^2c + c^2a}$.*
b) *Trên một đường tròn cho $26$ điểm phân biệt. Mỗi điểm được tô bởi một trong $5$ màu: trắng, xanh, đỏ, tím, vàng. Giữa mỗi cặp điểm nối với nhau bằng một đoạn thẳng được tô bởi một trong $2$ màu: nâu hoặc đen. Chứng minh rằng luôn tồn tại một tam giác có ba đỉnh cùng màu và ba cạnh cùng màu.*

**Lời giải.**
a) Do $a + b + c = 1$ nên $ab + bc + ca = \dfrac{1 - (a^2 + b^2 + c^2)}{2}$. Lại có:
$$a^2 + b^2 + c^2 = (a^2 + b^2 + c^2)(a + b + c) = (a^3 + ab^2) + (b^3 + bc^2) + (c^3 + ca^2) + (a^2b + b^2c + c^2a)$$
$$\ge 2a^2b + 2b^2c + 2c^2a + a^2b + b^2c + c^2a = 3(a^2b + b^2c + c^2a).$$
Đặt $t = a^2 + b^2 + c^2 \ge \dfrac{1}{3}$, ta có:
$$P \ge 14t + \frac{3 - 3t}{2t} = \left(\frac{27t}{2} + \frac{3}{2t}\right) + \frac{t}{2} - \frac{3}{2} \ge 2\sqrt{\frac{27t}{2}\cdot\frac{3}{2t} } + \frac{1}{6} - \frac{3}{2} = 9 - \frac{4}{3} = \frac{23}{3}.$$
Đẳng thức xảy ra khi $a = b = c = \dfrac{1}{3}$. Vậy $\min P = \dfrac{23}{3}$.

b) Vì $26$ điểm phân biệt nằm trên một đường tròn được tô bằng $5$ màu nên theo nguyên lý Dirichlet có ít nhất $6$ điểm cùng màu; giả sử $6$ điểm $A, B, C, D, E, F$ cùng màu đỏ.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/564/figures/fig-02-2.svg' | relative_url }}" alt="Hình vẽ Câu 5b: 6 điểm A, B, C, D, E, F cùng màu trên đường tròn">
</figure>

Nối $5$ đoạn $AB, AC, AD, AE, AF$ tô bằng $2$ màu nâu, đen thì có ít nhất $3$ đoạn cùng màu, giả sử $AB, AC, AD$ cùng màu đen. Xét tam giác $BCD$:
- **TH1:** Nếu ba cạnh $BC, BD, DC$ cùng màu nâu thì $\triangle BCD$ có ba đỉnh màu đỏ và ba cạnh màu nâu (thỏa mãn).
- **TH2:** Nếu trong ba cạnh $BC, BD, DC$ có ít nhất một cạnh màu đen, giả sử $BC$ màu đen, thì $\triangle ABC$ có ba đỉnh màu đỏ và ba cạnh màu đen (thỏa mãn).

Vậy luôn tồn tại tam giác có ba đỉnh cùng màu và ba cạnh cùng màu.
