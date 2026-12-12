---
layout: thtt_article
title: "Tính chất đường tròn bàng tiếp và ứng dụng"
slug: 02-tinh-chat-duong-tron-bang-tiep-va-ung-dung
section: "Dành cho Trung học cơ sở"
author: "Thái Nhật Phượng (GV THCS Nguyễn Văn Trỗi, Cam Nghĩa, Cam Ranh, Khánh Hòa)"
issue: 469
month: "07"
year: 2016
magazine_pages: "2–4"
pages: [4, 5, 6]
lang: vi
permalink: /thtt/469/02-tinh-chat-duong-tron-bang-tiep-va-ung-dung/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/469/photos/header-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho Trung học cơ sở">
</figure>

## I. TÍNH CHẤT

**1)** Xét $\triangle ABC$. Khi đó các điều kiện sau là tương đương:

a) $I_a$ là tâm đường tròn bàng tiếp trong góc $A$.

b) $I_a$ thuộc đường phân giác trong của $\widehat{A}$ nằm ngoài $\triangle ABC$ và $\widehat{BI_aC} = 90^\circ - \dfrac{\widehat{A}}{2}$.

c) $I_a$ thuộc đường phân giác ngoài của $\widehat{B}$ (hoặc $\widehat{C}$) và $\widehat{BI_aC} = 90^\circ - \dfrac{\widehat{A}}{2}$.

**2)** Đường tròn bàng tiếp $(I_a)$ trong $\widehat{A}$ của $\triangle ABC$ tiếp xúc với các đường thẳng $AB, BC, CA$ lần lượt tại $D, E, F$ thì $AD = AF = p$, $BD = BE = p - c$, $CE = CF = p - b$ (với $a = BC$, $b = CA$, $c = AB$, $2p = a + b + c$).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/469/figures/hinh-duong-tron-bang-tiep.svg' | relative_url }}" alt="Hình vẽ đường tròn nội tiếp, ngoại tiếp và các đường tròn bàng tiếp của tam giác ABC">
  <figcaption>Đường tròn nội tiếp $(I)$, đường tròn ngoại tiếp $(O)$ và các đường tròn bàng tiếp $(I_a), (I_b), (I_c)$ của $\triangle ABC$</figcaption>
</figure>

**3)** Nếu gọi $I, I_b, I_c$ lần lượt là tâm đường tròn nội tiếp, tâm đường tròn bàng tiếp trong góc $\widehat{B}$ và $\widehat{C}$ thì $I$ là trực tâm của $\triangle I_aI_bI_c$.

**4)** Đường tròn $(O)$ ngoại tiếp $\triangle ABC$ là đường tròn 9 điểm Euler của $\triangle I_aI_bI_c$.

**5)** Nếu gọi $r_a, r_b, r_c, r$ và $R$ lần lượt là các bán kính đường tròn bàng tiếp trong góc $\widehat{A}, \widehat{B}, \widehat{C}$, bán kính đường tròn nội tiếp, bán kính đường tròn ngoại tiếp $\triangle ABC$ thì ta có:

a) $\dfrac{1}{r_a} + \dfrac{1}{r_b} + \dfrac{1}{r_c} = \dfrac{1}{r} = \dfrac{1}{h_a} + \dfrac{1}{h_b} + \dfrac{1}{h_c}$.

b) $S = (p - a)r_a$.

c) $rr_a = (p - b)(p - c)$.

d) $OI_a^2 = R^2 + 2Rr_a$.

(với $S$ là diện tích $\triangle ABC$, $h_a, h_b, h_c$ là độ dài các đường cao kẻ từ $A, B, C$).

### Chứng minh

Các bạn tự chứng minh tính chất 1 và 2. Sau đây là chứng minh các tính chất 3, 4, 5.

**3)** Theo tính chất 2 tia phân giác của 2 góc kề bù ta có $AI_a \perp AI_b$. Tương tự có $BI_b \perp BI_c$ và $CI_c \perp CI_a$. Do đó $I_aA, I_bB, I_cC$ là ba đường cao của $\triangle I_aI_bI_c$ nên $I$ là trực tâm của $\triangle I_aI_bI_c$.

**4)** Vì $I$ nằm trong $\triangle ABC$ nên $I$ cũng nằm trong $\triangle I_aI_bI_c$, suy ra $\triangle I_aI_bI_c$ là tam giác nhọn. Do đó $\triangle I_aI_bI_c$ có đường tròn Euler đi qua chân 3 đường cao $A, B, C$ tức là đường tròn $(O)$ ngoại tiếp $\triangle ABC$ và đi qua trung điểm của các đoạn thẳng $II_a, II_b, II_c, I_aI_b, I_bI_c, I_cI_a$.

*(Ghi chú. Đường tròn ngoại tiếp $\triangle I_aI_bI_c$ có tâm $J$ là điểm đối xứng của $I$ qua $O$ và có bán kính $R' = 2R$.)*

**5)** a) Kẻ $IP \perp AB$ thì $IP \parallel I_aD$, suy ra

$$\frac{IP}{I_aD} = \frac{AP}{AD} \Rightarrow \frac{r}{r_a} = \frac{p - a}{p}.$$

Tương tự $\dfrac{r}{r_b} = \dfrac{p - b}{p}$, $\dfrac{r}{r_c} = \dfrac{p - c}{p}$. Do đó:

$$r\left(\frac{1}{r_a} + \frac{1}{r_b} + \frac{1}{r_c}\right) = \frac{3p - (a + b + c)}{p} = 1 \Rightarrow \frac{1}{r_a} + \frac{1}{r_b} + \frac{1}{r_c} = \frac{1}{r}.$$

Mặt khác, $\dfrac{1}{h_a} + \dfrac{1}{h_b} + \dfrac{1}{h_c} = \dfrac{a}{2S} + \dfrac{b}{2S} + \dfrac{c}{2S} = \dfrac{p}{S} = \dfrac{1}{r}$ (đpcm).

b) Ta có $S = S_{I_aAB} + S_{I_aAC} - S_{I_aBC} = \dfrac{1}{2}r_a(c + b - a) = \dfrac{1}{2}r_a(2p - 2a) = (p - a)r_a$.

c) Kẻ $IQ \perp BC$. Ta có: $\triangle BIQ \backsim \triangle I_aBE$ (g.g)

$$\Rightarrow \frac{BQ}{I_aE} = \frac{IQ}{BE} \Rightarrow (p - b)(p - c) = rr_a.$$

d) Gọi $M = AI_a \cap (O)$, kẻ đường kính $MN$ của đường tròn $(O)$, kẻ $OH \perp AM$.

Ta có: $\triangle MBN \backsim \triangle I_aDA$ (g.g)

$$\Rightarrow \frac{MN}{I_aA} = \frac{MB}{I_aD} \Rightarrow 2Rr_a = I_aA \cdot MB = I_aA \cdot MI_a.$$

Từ đó: $R^2 + 2Rr_a = OM^2 + (I_aH + HM)(I_aH - HM) = OM^2 + I_aH^2 - HM^2 = OH^2 + I_aH^2 = OI_a^2$.

---

## II. ÁP DỤNG

### Bài toán 1
Chứng minh công thức Héron về diện tích tam giác

$$S = \sqrt{p(p - a)(p - b)(p - c)}.$$

**Lời giải.** Từ $S = pr = (p - a)r_a$ và $rr_a = (p - b)(p - c)$.

Suy ra: $S^2 = p(p - a)rr_a = p(p - a)(p - b)(p - c)$ (đpcm).

---

### Bài toán 2
Chứng minh rằng $r_a + r_b + r_c = 4R + r$.

**Lời giải.** Từ $S = (p - a)r_a = \dots$ ta có:

$$r_a + r_b + r_c - r = S\left(\frac{1}{p - a} + \frac{1}{p - b} + \frac{1}{p - c} - \frac{1}{p}\right)$$

$$= S\left[\frac{p - a + p - b}{(p - a)(p - b)} + \frac{p - p + c}{p(p - c)}\right] = cS\left[\frac{1}{(p - a)(p - b)} + \frac{1}{p(p - c)}\right]$$

$$= cS \cdot \frac{p(p - c) + (p - a)(p - b)}{p(p - a)(p - b)(p - c)} = \frac{c}{S}\left[2p^2 - p(a + b + c) + ab\right] = \frac{abc}{S} = 4R$$

$$\Rightarrow r_a + r_b + r_c = 4R + r.$$

---

### Bài toán 3
Chứng minh rằng $\triangle ABC$ vuông tại $A$ khi và chỉ khi $r_a = r + r_b + r_c$.

**Lời giải.**

$$r_a = r + r_b + r_c \Leftrightarrow \frac{S}{p - a} = \frac{S}{p} + \frac{S}{p - b} + \frac{S}{p - c}$$

$$\Leftrightarrow \frac{1}{p - a} - \frac{1}{p} = \frac{1}{p - b} + \frac{1}{p - c} \Leftrightarrow \frac{a}{p(p - a)} = \frac{a}{(p - b)(p - c)}$$

$$\Leftrightarrow p(p - a) = (p - b)(p - c) \Leftrightarrow p(a - b - c) + bc = 0$$

$$\Leftrightarrow \left[a + (b + c)\right]\left[a - (b + c)\right] + 2bc = 0 \Leftrightarrow a^2 - (b + c)^2 + 2bc = 0$$

$$\Leftrightarrow a^2 = b^2 + c^2 \Leftrightarrow \triangle ABC \text{ vuông tại } A.$$

---

### Bài toán 4
Cho $\triangle ABC$. Gọi $d, d_a, d_b, d_c$ lần lượt là khoảng cách từ tâm đường tròn ngoại tiếp đến tâm đường tròn nội tiếp và tâm đường tròn bàng tiếp trong các góc $A, B, C$. Chứng minh rằng:

a) $\dfrac{1}{R^2 - d^2} = \dfrac{1}{d_a^2 - R^2} + \dfrac{1}{d_b^2 - R^2} + \dfrac{1}{d_c^2 - R^2}$.

b) $d^2 + d_a^2 + d_b^2 + d_c^2 = 12R^2$.

**Lời giải.** a) Từ $R^2 - d^2 = 2Rr$ (hệ thức Euler), $d_a^2 - R^2 = 2Rr_a$ và $\dfrac{1}{r_a} + \dfrac{1}{r_b} + \dfrac{1}{r_c} = \dfrac{1}{r}$ ta có:

$$\frac{1}{d_a^2 - R^2} + \frac{1}{d_b^2 - R^2} + \frac{1}{d_c^2 - R^2} = \frac{1}{2Rr_a} + \frac{1}{2Rr_b} + \frac{1}{2Rr_c}$$

$$= \frac{1}{2R}\left(\frac{1}{r_a} + \frac{1}{r_b} + \frac{1}{r_c}\right) = \frac{1}{2Rr} = \frac{1}{R^2 - d^2}.$$

b) $d^2 + d_a^2 + d_b^2 + d_c^2 = R^2 - 2Rr + R^2 + 2Rr_a + R^2 + 2Rr_b + R^2 + 2Rr_c = 4R^2 + 2R(r_a + r_b + r_c - r) = 4R^2 + 2R \cdot 4R = 12R^2$.

---

### Bài toán 5
Chứng minh rằng trong $\triangle ABC$ ta có

$$\tan\frac{A}{2}\cdot\tan\frac{B}{2} + \tan\frac{B}{2}\cdot\tan\frac{C}{2} + \tan\frac{C}{2}\cdot\tan\frac{A}{2} = 1.$$

**Lời giải.** Ta có

$$\tan\frac{B}{2}\cdot\tan\frac{C}{2} = \tan\widehat{IBC}\cdot\tan\widehat{ICA} = \tan\widehat{AI_aI_b}\cdot\tan\widehat{AI_bI}$$

$$= \frac{AI_b}{AI_a}\cdot\frac{AI}{AI_b} = \frac{AI}{AI_a} = \frac{IP}{I_aD} = \frac{r}{r_a}.$$

Tương tự $\tan\dfrac{C}{2}\cdot\tan\dfrac{A}{2} = \dfrac{r}{r_b}$, $\tan\dfrac{A}{2}\cdot\tan\dfrac{B}{2} = \dfrac{r}{r_c}$.

Do đó:

$$\tan\frac{A}{2}\cdot\tan\frac{B}{2} + \tan\frac{B}{2}\cdot\tan\frac{C}{2} + \tan\frac{C}{2}\cdot\tan\frac{A}{2} = r\left(\frac{1}{r_c} + \frac{1}{r_a} + \frac{1}{r_b}\right) = 1.$$

---

### Bài toán 6
a) Chứng minh rằng $S_{I_aI_bI_c} = 2pR$.

b) $\triangle ABC$ có chu vi không đổi là $2p$. Tìm giá trị nhỏ nhất của chu vi $\triangle I_aI_bI_c$.

**Lời giải.** a) Ta có: $JI_a \perp BC$ (vì $JI_a \parallel OM$ và $OM \perp BC$). Tương tự $JI_b \perp AC$, $JI_c \perp AB$ và $J$ nằm trong $\triangle I_aI_bI_c$ (vì $\triangle I_aI_bI_c$ nhọn).

Từ đó

$$S_{I_aI_bI_c} = S_{JCI_aB} + S_{JCI_bA} + S_{JAI_cB} = \frac{1}{2}(BC\cdot JI_a + CA\cdot JI_b + AB\cdot JI_c)$$

$$= \frac{1}{2}R'(AB + BC + CA) = pR' = 2pR.$$

($R'$ là bán kính đường tròn ngoại tiếp $\triangle I_aI_bI_c$, lưu ý $R' = 2R$).

b) Ta có: $S_{I_aI_bI_c} = pR' \ge 2pr'$ và $S_{I_aI_bI_c} = \dfrac{1}{2}r'(I_aI_b + I_bI_c + I_cI_a)$ ($r'$ là bán kính đường tròn nội tiếp $\triangle I_aI_bI_c$), nên

$$\frac{1}{2}r'(I_aI_b + I_bI_c + I_cI_a) \ge 2pr' \Rightarrow I_aI_b + I_bI_c + I_cI_a \ge 4p.$$

Đẳng thức xảy ra $\Leftrightarrow \triangle I_aI_bI_c$ đều $\Leftrightarrow \triangle ABC$ đều.

Vậy chu vi $\triangle I_aI_bI_c$ nhỏ nhất bằng $4p$.

---

### Bài tập 7
Với các ký hiệu và hình vẽ như phần đầu, gọi tiếp điểm của $BC$ với $(I_b)$ và $(I_c)$ lần lượt là $R$ và $S$. Chứng minh rằng:

a) $BC, QE, SR$ có cùng trung điểm.

b) $I$ và các trung điểm của $AQ$ và $BC$ thẳng hàng.

c) $AE, BF, CD$ đồng quy.

d) $AI \cdot AI_a = bc$.

**Lời giải.** a) Ta có $BQ = CE = p - b$ và $BS = CR = p - a$ (đpcm).

b) Vẽ đường kính $QIT$ của đường tròn $(I)$, ta có:

$$IP \parallel I_aD \Rightarrow \frac{AI}{AI_a} = \frac{IP}{I_aD} = \frac{IT}{I_aE}$$

mà $IT \parallel I_aE$ nên $A, T, E$ thẳng hàng. Từ đó, các trung điểm của $QE$ (hay $BC$), trung điểm của $QT$ (tức là $I$) và trung điểm của $AQ$ thẳng hàng.

c) Vì $BE = BD$, $CE = CF$, $AD = AF$ nên

$$\frac{EB}{EC}\cdot\frac{FC}{FA}\cdot\frac{DA}{DB} = 1.$$

Do đó, theo định lí Ceva đảo thì $AE, BF, CD$ đồng quy.

d) Ta có $\triangle AIC \backsim \triangle ABI_a$ (g.g) $\Rightarrow AI \cdot AI_a = AC \cdot AB = bc$.

---

## BÀI TẬP

Từ bài 1 đến bài 5, các ký hiệu và hình vẽ như phần đầu. Chứng minh rằng:

**1.**
a) $\dfrac{1}{r_a} = \dfrac{1}{h_b} + \dfrac{1}{h_c} - \dfrac{1}{h_a}$.
b) $S = \sqrt{rr_ar_br_c}$.
c) $r = (p - a)\tan\dfrac{A}{2}$.
d) $r_a = p\tan\dfrac{A}{2}$.
e) $r_ar_b + r_br_c + r_cr_a = p^2$.
f) $4rr_a \le a^2$.
g) $\dfrac{r_a}{h_a} + \dfrac{r_b}{h_b} + \dfrac{r_c}{h_c} \ge 3$.
h) $\dfrac{abc}{r} \ge \dfrac{a^3}{r_a} + \dfrac{b^3}{r_b} + \dfrac{c^3}{r_c}$.
i) $I_aA \cdot I_aB \cdot I_aC = 4Rr_a^2$.
k) Nếu $\widehat{A} > 90^\circ$ thì $II_a(AI_a + AI) = 4R(r_a + r)$.

**2.** a) Gọi tiếp điểm của $AC$ với $(I_b)$ là $U$, tiếp điểm của $AB$ với $(I_c)$ là $V$. Chứng minh rằng $AE, BU, CV$ đồng quy.

b) Tam giác $ABC$ nội tiếp $(O; R)$ cố định. Tìm điều kiện của $\triangle ABC$ để $OI_a + OI_b + OI_c$ lớn nhất.

c) Gọi $G, G'$ lần lượt là trọng tâm của $\triangle ABC$ và $\triangle I_aI_bI_c$. Chứng minh rằng nếu $\tan\dfrac{B}{2}\cdot\tan\dfrac{C}{2} = \dfrac{1}{3}$ thì $IG \parallel BC$ và $IG' \parallel I_bI_c$.

d) Gọi $BB'$ và $CC'$ là 2 đường phân giác của $\triangle ABC$ và $IK$ là khoảng cách từ $I$ đến $B'C'$. Chứng minh rằng $IK \cdot OI_a = Rr$.

e) Đường thẳng đi qua các trung điểm của $BC$ và $AQ$ cắt đường cao $AL$ của $\triangle ABC$ tại $X$. Chứng minh rằng $AX = r$.

**3.** Chứng minh rằng $\triangle ABC$ đều $\Leftrightarrow r_a + r_b + r_c = 9r$.

**4.** Chứng minh rằng $\triangle ABC$ vuông $\Leftrightarrow r + r_b + r_c = p$ (hoặc hoán vị $r_a, r_b, r_c$).

**5.** Tính độ dài cạnh huyền của $\triangle ABC$ vuông tại $A$ theo $r$ và $r_a$.

**6.** Cho $\triangle ABC$ ngoại tiếp $(I; r)$. Kẻ 3 tiếp tuyến của $(I)$ lần lượt là $x \parallel BC$, $y \parallel AC$, $t \parallel AB$, $x$ cắt $AB, AC$ tại $M, N$; $y$ cắt $BA, BC$ tại $P, Q$; $t$ cắt $CB, CA$ tại $E, F$. Gọi $(I_1; r_1)$, $(I_2; r_2)$, $(I_3; r_3)$ lần lượt là đường tròn nội tiếp $\triangle AMN$, $\triangle BPQ$, $\triangle CEF$. Chứng minh rằng $r_1 + r_2 + r_3 = r$.
