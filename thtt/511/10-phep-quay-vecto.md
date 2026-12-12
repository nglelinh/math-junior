---
layout: thtt_article
title: "Phép quay vectơ"
slug: 10-phep-quay-vecto
section: "Phương pháp giải toán"
author: "Nguyễn Minh Hà (Giáo viên THPT chuyên ĐHSP Hà Nội)"
issue: 511
month: "01"
year: 2020
magazine_pages: "33–38"
pages: [35, 36, 37, 38, 39, 40]
lang: vi
permalink: /thtt/511/10-phep-quay-vecto/
---

<figure class="thtt-fig">
<img src="{{ '/public/thtt/511/photos/header-phuong-phap-giai-toan.webp' | relative_url }}" alt="Mục Phương pháp giải toán">
</figure>

Phép quay vectơ là một công cụ tốt để giải khá nhiều bài toán hình học. Tuy nhiên, cho đến nay, vẫn chưa có một tài liệu chính thống nào viết về phép quay vectơ. Vì lí do đó mà tôi viết bài báo này với hy vọng cung cấp thêm một công cụ tốt giúp các giáo viên dạy chuyên toán và các em học sinh chuyên toán giải nhanh chóng một số bài toán hình học.

## 1. Định nghĩa

Gọi $\mathcal{V}$ là tập hợp các vectơ trên mặt phẳng. Phép quay vectơ góc quay $\alpha$ ($\alpha \in \mathbb{R}$) là một ánh xạ đi từ $\mathcal{V}$ tới $\mathcal{V}$, kí hiệu là $Q^\alpha$, xác định như sau: $Q^\alpha(\vec{a}) = \vec{a}'$, ở đây $(\vec{a}, \vec{a}') \equiv \alpha \pmod{2\pi}$ và $|\vec{a}| = |\vec{a}'|$.

Từ định nghĩa trên, ta có ngay các hệ quả hiển nhiên sau:
- $Q^\alpha(\vec{a}) = \vec{0} \Leftrightarrow \vec{a} = \vec{0}$;
- $Q^\alpha(\vec{a}) = \vec{a} \Leftrightarrow \vec{a} = \vec{0}, \forall \alpha \not\equiv 0 \pmod{2\pi}$.

*Chú ý:*
- Theo quy ước thông thường hướng dương của mặt phẳng là hướng ngược chiều kim đồng hồ, hướng âm của mặt phẳng là hướng trùng chiều kim đồng hồ.
- Ảnh của vectơ $\overrightarrow{AB}$ qua phép quay vectơ $Q^\alpha$ được xác định đơn giản bằng phép quay thông thường $Q_O^\alpha$, ở đây $O$ là một điểm bất kì: $Q_O^\alpha(A) = A'; Q_O^\alpha(B) = B' \Rightarrow Q^\alpha(\overrightarrow{AB}) = \overrightarrow{A'B'}$.

## 2. Định lí

Phép quay vectơ có hai tính chất sau:
1) $Q^\alpha(\vec{a} + \vec{b}) = Q^\alpha(\vec{a}) + Q^\alpha(\vec{b}),\; \forall \vec{a}, \vec{b} \in \mathcal{V}$.
2) $Q^\alpha(k\vec{a}) = k Q^\alpha(\vec{a}),\; \forall k \in \mathbb{R}, \forall \vec{a} \in \mathcal{V}$.

## 3. Một vài bài toán điển hình

**Bài toán 1.** *Về phía ngoài tam giác $ABC$ ta dựng các tam giác đồng dạng $XBC, YCA, ZAB$. Chứng minh rằng các tam giác $ABC, XYZ$ có cùng trọng tâm.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/511/figures/hinh-29-pqvt-b1.svg' | relative_url }}" alt="Hình vẽ Bài toán 1 Phép quay vectơ">
<figcaption>Hình vẽ Bài toán 1.</figcaption>
</figure>

**Lời giải.** Dễ thấy các tam giác $XBC, YCA, ZAB$ không chỉ đồng dạng mà còn cùng hướng. Do đó tồn tại các số $\alpha, k$ sao cho $(\overrightarrow{BX}, \overrightarrow{BC}) \equiv (\overrightarrow{CY}, \overrightarrow{CA}) \equiv (\overrightarrow{AZ}, \overrightarrow{AB}) \equiv \alpha \pmod{2\pi}$; $\dfrac{BX}{BC} = \dfrac{CY}{CA} = \dfrac{AZ}{AB} = k$. Vậy:

$$Q^\alpha(\overrightarrow{BX} + \overrightarrow{CY} + \overrightarrow{AZ}) = Q^\alpha(\overrightarrow{BX}) + Q^\alpha(\overrightarrow{CY}) + Q^\alpha(\overrightarrow{AZ}) = k\overrightarrow{BC} + k\overrightarrow{CA} + k\overrightarrow{AB} = k\vec{0} = \vec{0}.$$

Do đó $\overrightarrow{BX} + \overrightarrow{CY} + \overrightarrow{AZ} = \vec{0}$. Điều đó có nghĩa là các tam giác $\triangle ABC, \triangle XYZ$ có cùng trọng tâm.

**Bài toán 2.** *Lục giác $ABCDEF$ nội tiếp đường tròn $(O, R)$ và thỏa mãn điều kiện $AB = CD = EF = R$. $M, N, P$ theo thứ tự là trung điểm của $BC, DE, FA$. Chứng minh rằng tam giác $\triangle MNP$ đều.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/511/figures/hinh-30-pqvt-b2.svg' | relative_url }}" alt="Hình vẽ Bài toán 2 Phép quay vectơ">
<figcaption>Hình vẽ Bài toán 2.</figcaption>
</figure>

**Lời giải.** Không mất tính tổng quát giả sử lục giác $ABCDEF$ có hướng dương. Vì $AB = CD = EF = R$ nên các tam giác $\triangle OAB, \triangle OCD, \triangle OEF$ là tam giác đều và cùng có hướng dương. Vậy:

$$\begin{aligned}
2Q^{60^\circ}(\overrightarrow{MN}) &= Q^{60^\circ}(2\overrightarrow{MN}) = Q^{60^\circ}(\overrightarrow{CD} + \overrightarrow{BE}) = Q^{60^\circ}(\overrightarrow{CD} + \overrightarrow{BO} + \overrightarrow{OE}) \\
&= Q^{60^\circ}(\overrightarrow{CD}) + Q^{60^\circ}(\overrightarrow{BO}) + Q^{60^\circ}(\overrightarrow{OE}) = \overrightarrow{CO} + \overrightarrow{BA} + \overrightarrow{OF} = \overrightarrow{CF} + \overrightarrow{BA} = 2\overrightarrow{MP}.
\end{aligned}$$

Điều đó có nghĩa là tam giác $MNP$ đều (có hướng dương).

**Bài toán 3.** *Cho $n$-giác $A_1A_2\dots A_n$ và các vectơ đơn vị $\vec{e}_1, \vec{e}_2, \dots, \vec{e}_n$ thỏa mãn điều kiện $(\vec{e}_1, \overrightarrow{A_1A_2}) \equiv (\vec{e}_2, \overrightarrow{A_2A_3}) \equiv \dots \equiv (\vec{e}_n, \overrightarrow{A_nA_1}) \equiv -\dfrac{\pi}{2} \pmod{2\pi}$. Chứng minh rằng $A_1A_2\vec{e}_1 + A_2A_3\vec{e}_2 + \dots + A_nA_1\vec{e}_n = \vec{0}$.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/511/figures/hinh-31-pqvt-b3.svg' | relative_url }}" alt="Hình vẽ Bài toán 3 Định lí con nhím">
<figcaption>Hình vẽ Bài toán 3 (Định lí con nhím).</figcaption>
</figure>

**Lời giải.** Không mất tính tổng quát giả sử $n$-giác $A_1A_2\dots A_n$ có hướng dương. Dễ thấy:

$$Q^{\frac{\pi}{2}}\left(A_1A_2\vec{e}_1 + A_2A_3\vec{e}_2 + \dots + A_nA_1\vec{e}_n\right) = \overrightarrow{A_1A_2} + \overrightarrow{A_2A_3} + \dots + \overrightarrow{A_nA_1} = \vec{0}.$$

Suy ra $A_1A_2\vec{e}_1 + A_2A_3\vec{e}_2 + \dots + A_nA_1\vec{e}_n = \vec{0}$. *(Chú ý: Kết quả trên được gọi là định lí con nhím).*

**Bài toán 4.** *Cho hai $\triangle ABC, \triangle XYZ$. Đoạn $BC$ theo thứ tự cắt các đoạn $XZ, XY$ tại $M, N$. Đoạn $CA$ theo thứ tự cắt các đoạn $YX, YZ$ tại $P, Q$. Đoạn $AB$ theo thứ tự cắt các đoạn $ZY, ZX$ tại $R, S$. Giả sử $MN = NP = PQ = QR = RS = SM$. Chứng minh rằng $\triangle ABC$ đều khi và chỉ khi $\triangle XYZ$ đều.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/511/figures/hinh-32-pqvt-b4.svg' | relative_url }}" alt="Hình vẽ Bài toán 4 Phép quay vectơ">
<figcaption>Hình vẽ Bài toán 4.</figcaption>
</figure>

**Lời giải.** *Điều kiện cần.* Gọi $\vec{e}_a, \vec{e}_z, \vec{e}_b, \vec{e}_x, \vec{e}_c, \vec{e}_y$ là các vectơ đơn vị hướng ra ngoài lục giác $MNPQRS$ và theo thứ tự vuông góc với $MN, NP, PQ, QR, RS, SM$. Vì $MN = NP = PQ = QR = RS = SM$ nên theo định lí con nhím $\vec{e}_a + \vec{e}_z + \vec{e}_b + \vec{e}_x + \vec{e}_c + \vec{e}_y = \vec{0}$ (1). Vì $\triangle ABC$ đều nên $\vec{e}_a + \vec{e}_b + \vec{e}_c = \vec{0}$ (2). Từ (1) và (2) suy ra $\vec{e}_x + \vec{e}_y + \vec{e}_z = \vec{0}$ (3). Áp dụng định lí con nhím cho $\triangle XYZ$: $YZ\vec{e}_x + ZX\vec{e}_y + XY\vec{e}_z = \vec{0}$ (4). Từ (3) và (4) suy ra $YZ = ZX = XY$, hay $\triangle XYZ$ đều. *Điều kiện đủ:* tương tự.

**Bài toán 5.** *Cho tam giác $ABC$ và các điểm $X, Y, Z$ sao cho các tam giác $XBC, YAC, ZBA$ đồng dạng cùng hướng. Chứng minh rằng $\overrightarrow{AY} = \overrightarrow{ZX}$.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/511/figures/hinh-33-pqvt-b5.svg' | relative_url }}" alt="Hình vẽ Bài toán 5 Phép quay vectơ">
<figcaption>Hình vẽ Bài toán 5.</figcaption>
</figure>

**Lời giải.** Vì $XBC, YAC, ZBA$ đồng dạng cùng hướng nên tồn tại $\alpha, k$ sao cho $(\overrightarrow{BX}, \overrightarrow{BC}) \equiv (\overrightarrow{AY}, \overrightarrow{AC}) \equiv (\overrightarrow{BZ}, \overrightarrow{BA}) \equiv \alpha \pmod{2\pi}$ và $\dfrac{BX}{BC} = \dfrac{AY}{AC} = \dfrac{BZ}{BA} = k$. Vậy:

$$Q^\alpha(\overrightarrow{AY} + \overrightarrow{XZ}) = Q^\alpha(\overrightarrow{AY} + \overrightarrow{XB} + \overrightarrow{BZ}) = k\overrightarrow{AC} + k\overrightarrow{CB} + k\overrightarrow{BA} = k\vec{0} = \vec{0}.$$

Do đó $\overrightarrow{AY} = \overrightarrow{ZX}$.

**Bài toán 6.** *Về phía ngoài tứ giác $ABCD$ ta dựng các tam giác đều $ABX, BCY, CDZ, DAT$. $E, F$ theo thứ tự là trung điểm của $AT, BY$. $O$ là tâm của tam giác $CDZ$. 1) Chứng minh rằng $XO \perp EF$. 2) Tính tỉ số $\dfrac{XO}{EF}$.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/511/figures/hinh-34-pqvt-b6.svg' | relative_url }}" alt="Hình vẽ Bài toán 6 Phép quay vectơ">
<figcaption>Hình vẽ Bài toán 6.</figcaption>
</figure>

**Lời giải.** 1) Không mất tính tổng quát giả sử $ABCD$ có hướng âm. Gọi $M, N, P, Q$ theo thứ tự là trung điểm của $AB, BC, CD, DA$; $H, K$ theo thứ tự là hình chiếu của $E, F$ trên $AD, BC$. Dễ thấy $(\overrightarrow{EH}, \overrightarrow{DA}) \equiv (\overrightarrow{AB}, \overrightarrow{MX}) \equiv (\overrightarrow{CD}, \overrightarrow{ZP}) \equiv (\overrightarrow{KF}, \overrightarrow{CB}) \equiv 90^\circ \pmod{360^\circ}$; $\dfrac{HA}{HD} = \dfrac{KB}{KC} = \dfrac{1}{3}$; $\dfrac{EH}{DA} = \dfrac{KF}{CB} = \dfrac{\sqrt{3}}{4}$; $\dfrac{AB}{MX} = \dfrac{CD}{ZP} = \dfrac{CD}{3OP} = \dfrac{2}{\sqrt{3}}$. Do đó:

$$\begin{aligned}
Q^{90^\circ}(\overrightarrow{EF}) &= Q^{90^\circ}(\overrightarrow{EH} + \overrightarrow{HK} + \overrightarrow{KF}) = Q^{90^\circ}\left(\overrightarrow{EH} + \frac{3}{4}\overrightarrow{AB} + \frac{1}{4}\overrightarrow{DC} + \overrightarrow{KF}\right) \\
&= \frac{\sqrt{3}}{4}\overrightarrow{DA} + \frac{3}{4}\cdot\frac{2}{\sqrt{3}}\overrightarrow{MX} + \frac{1}{4}\cdot\frac{2}{\sqrt{3}}\overrightarrow{ZP} + \frac{\sqrt{3}}{4}\overrightarrow{CB} \\
&= \frac{\sqrt{3}}{2}\overrightarrow{PM} + \frac{\sqrt{3}}{2}\overrightarrow{MX} + \frac{\sqrt{3}}{2}\overrightarrow{OP} = \frac{\sqrt{3}}{2}\overrightarrow{OX}.
\end{aligned}$$

Vậy $XO \perp EF$. 2) Theo phần 1, $EF = \dfrac{\sqrt{3}}{2}OX \Rightarrow \dfrac{XO}{EF} = \dfrac{2}{\sqrt{3}}$.

**Bài toán 7.** *Cho tứ giác $ABCD$, $O$ là trung điểm của $CD$. Dựng các điểm $M, N$ sao cho các tam giác $DAM, CNB, OAB$ đồng dạng cùng hướng. Chứng minh rằng tam giác $ONM$ đồng dạng cùng hướng với ba tam giác trên.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/511/figures/hinh-35-pqvt-b7.svg' | relative_url }}" alt="Hình vẽ Bài toán 7 Phép quay vectơ">
<figcaption>Hình vẽ Bài toán 7.</figcaption>
</figure>

**Lời giải.** Tồn tại $\alpha, k$ sao cho $(\overrightarrow{AB}, \overrightarrow{AO}) \equiv (\overrightarrow{AM}, \overrightarrow{AD}) \equiv (\overrightarrow{NB}, \overrightarrow{NC}) \equiv \alpha \pmod{2\pi}$ và $\dfrac{AO}{AB} = \dfrac{AD}{AM} = \dfrac{NC}{NB} = k$. Chú ý $\overrightarrow{OD} = \overrightarrow{CO}$, suy ra:

$$kQ^\alpha(\overrightarrow{NM}) = kQ^\alpha(\overrightarrow{NB}) + kQ^\alpha(\overrightarrow{BA}) + kQ^\alpha(\overrightarrow{AM}) = \overrightarrow{NC} + \overrightarrow{OA} + \overrightarrow{AD} = \overrightarrow{NC} + \overrightarrow{OD} = \overrightarrow{NC} + \overrightarrow{CO} = \overrightarrow{NO}.$$

Vậy tam giác $ONM$ đồng dạng cùng hướng với ba tam giác $DAM, CNB, OAB$.

**Bài toán 8.** *Cho các tam giác $A_1B_1C_1, A_2B_2C_2$ đồng dạng cùng hướng. $A_3, B_3, C_3$ theo thứ tự là trung điểm của $A_1A_2, B_1B_2, C_1C_2$. Chứng minh rằng: 1) Tam giác $A_3B_3C_3$ đồng dạng cùng hướng với các tam giác $A_1B_1C_1, A_2B_2C_2$. 2) $2S(A_3B_3C_3) \le S(A_1B_1C_1) + S(A_2B_2C_2)$.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/511/figures/hinh-36-pqvt-b8.svg' | relative_url }}" alt="Hình vẽ Bài toán 8 Phép quay vectơ">
<figcaption>Hình vẽ Bài toán 8.</figcaption>
</figure>

**Lời giải.** 1) Tồn tại $\alpha, k$ sao cho $(\overrightarrow{A_1B_1}, \overrightarrow{A_1C_1}) \equiv (\overrightarrow{A_2B_2}, \overrightarrow{A_2C_2}) \equiv \alpha \pmod{2\pi}$; $\dfrac{A_1C_1}{A_1B_1} = \dfrac{A_2C_2}{A_2B_2} = k$. Do đó $2kQ^\alpha(\overrightarrow{A_3B_3}) = kQ^\alpha(\overrightarrow{A_1B_1} + \overrightarrow{A_2B_2}) = \overrightarrow{A_1C_1} + \overrightarrow{A_2C_2} = 2\overrightarrow{A_3C_3}$, suy ra $\triangle A_3B_3C_3$ đồng dạng cùng hướng với $\triangle A_1B_1C_1, \triangle A_2B_2C_2$.

2) Đặt $S_1, S_2, S_3$ là diện tích các tam giác. Ta có $\dfrac{S_1 + S_2}{S_3} = \left(\dfrac{A_1B_1}{A_3B_3}\right)^2 + \left(\dfrac{A_2B_2}{A_3B_3}\right)^2 \ge \dfrac{1}{2}\left(\dfrac{A_1B_1 + A_2B_2}{A_3B_3}\right)^2 \ge 2$ (vì $A_1B_1 + A_2B_2 \ge 2A_3B_3$). Suy ra $S_1 + S_2 \ge 2S_3$.

**Bài toán 9.** *Về phía ngoài tam giác $ABC$ dựng các tam giác $ABP, BCQ, CAR$ thỏa mãn $\widehat{PAB} = \widehat{BQC} = 45^\circ; \widehat{ABP} = \widehat{QBC} = 75^\circ; \widehat{CAR} = 105^\circ; \dfrac{AC}{AR} = \dfrac{\sqrt{2}}{\sqrt{3}}$. Gọi $M$ là trung điểm $AP$. Tính tỉ số $\dfrac{QR}{CM}$.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/511/figures/hinh-37-pqvt-b9.svg' | relative_url }}" alt="Hình vẽ Bài toán 9 Phép quay vectơ">
<figcaption>Hình vẽ Bài toán 9.</figcaption>
</figure>

**Lời giải.** Theo định lý sin: $\dfrac{QB}{CB} = \dfrac{BA}{BP} = \dfrac{\sin 75^\circ}{\sin 60^\circ} = \sqrt{\dfrac{3}{2}} = \dfrac{AR}{AC}$. Suy ra:

$$Q^{75^\circ}(\overrightarrow{QR}) = Q^{75^\circ}(\overrightarrow{QB} + \overrightarrow{BA} + \overrightarrow{AR}) = \sqrt{\frac{3}{2}}(\overrightarrow{CB} + \overrightarrow{BP} + \overrightarrow{CA}) = \sqrt{\frac{3}{2}}(\overrightarrow{CP} + \overrightarrow{CA}) = \sqrt{6}\overrightarrow{CM}.$$

Vậy $\dfrac{QR}{CM} = \sqrt{6}$.

**Bài toán 10.** *Cho tam giác $ABC$. $(X), (Y), (Z)$ theo thứ tự là các đường tròn bàng tiếp đối diện các đỉnh $A, B, C$. $T$ là tiếp điểm của $(X)$ và $BC$. $Y', Z'$ theo thứ tự là điểm đối xứng của $Y, Z$ qua trung điểm của $AC, AB$. Chứng minh rằng $AT \perp Y'Z'$.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/511/figures/hinh-38-pqvt-b10.svg' | relative_url }}" alt="Hình vẽ Bài toán 10 Phép quay vectơ">
<figcaption>Hình vẽ Bài toán 10.</figcaption>
</figure>

**Lời giải.** Gọi $I$ là giao điểm của $AX, BY, CZ$; $M$ là trung điểm của $BC$. Do $YAY'C, ZAZ'B$ là hình bình hành nên $\overrightarrow{Y'Z'} = \overrightarrow{CY} + \overrightarrow{ZB}$. Dễ thấy $\widehat{YCI} = 90^\circ = \widehat{ZBI}$, nên $\dfrac{CY}{CI} = \dfrac{BZ}{BI} = k$. Mặt khác $IM \parallel AT$. Vậy:

$$Q^{90^\circ}(\overrightarrow{Y'Z'}) = Q^{90^\circ}(\overrightarrow{CY}) + Q^{90^\circ}(\overrightarrow{ZB}) = k(\overrightarrow{CI} + \overrightarrow{BI}) = 2k\overrightarrow{MI} \parallel \overrightarrow{AT} \Rightarrow AT \perp Y'Z'.$$

**Bài toán 11.** *Về phía trong hình bình hành $ABCD$ ta dựng các tam giác đều $ABP, BCQ$. $H$ là giao điểm của đường thẳng qua $P$ vuông góc với $PD$ và đường thẳng qua $Q$ vuông góc với $QD$. Chứng minh rằng $BH \perp AC$.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/511/figures/hinh-39-pqvt-b11.svg' | relative_url }}" alt="Hình vẽ Bài toán 11 Phép quay vectơ">
<figcaption>Hình vẽ Bài toán 11.</figcaption>
</figure>

**Lời giải.** Gọi $O$ là giao điểm của $AC$ và $BD$; $G$ là tâm tam giác đều $DQP$. Ta có $Q^{60^\circ}(\overrightarrow{DQ}) = Q^{60^\circ}(\overrightarrow{AB} + \overrightarrow{CQ}) = \overrightarrow{AP} + \overrightarrow{DA} = \overrightarrow{DP}$, nên $\triangle DQP$ đều. Vì $HP \perp DP, HQ \perp DQ$ nên $G$ là trung điểm $DH$, kết hợp $O$ là trung điểm $DB$ suy ra $BH \parallel OG$. Mặt khác $\triangle QAG = \triangle PCG$ nên $GA = GC$, kết hợp $OA = OC$ suy ra $GO \perp AC$, vậy $BH \perp AC$.

**Bài toán 12.** *Cho tam giác nhọn $ABC$. Các điểm $M, N$ thuộc đoạn $BC$ và các điểm $P, Q$ theo thứ tự thuộc các đoạn $CA, AB$ sao cho $MNPQ$ là hình vuông. $O$ là tâm của $MNPQ$. $Y, Y'$ theo thứ tự là tiếp điểm của $MQ, BM$ và đường tròn nội tiếp tam giác $BMQ$. $Z, Z'$ theo thứ tự là tiếp điểm của $NP, CN$ và đường tròn nội tiếp tam giác $CNP$. $S$ là trung điểm của $Y'Z'$. Chứng minh rằng $OS \perp YZ$.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/511/figures/hinh-40-pqvt-b12.svg' | relative_url }}" alt="Hình vẽ Bài toán 12 Phép quay vectơ">
<figcaption>Hình vẽ Bài toán 12.</figcaption>
</figure>

**Lời giải.** Gọi $E$ là điểm thuộc tia đối tia $QP$ sao cho $\overrightarrow{QE} = \overrightarrow{Z'N}$. Rõ ràng $EQZ'N$ là hình bình hành. Vì $O$ là trung điểm $NQ$ nên $O$ là trung điểm $Z'E$, kết hợp $S$ là trung điểm $Z'Y'$ ta có $\overrightarrow{Y'E} = 2\overrightarrow{SO}$ (1). Lại có:

$$Q^{90^\circ}(\overrightarrow{YZ}) = Q^{90^\circ}(\overrightarrow{YM} + \overrightarrow{MN} + \overrightarrow{NZ}) = \overrightarrow{Y'M} + \overrightarrow{MQ} + \overrightarrow{QE} = \overrightarrow{Y'E} \quad (2).$$

Từ (1) và (2) suy ra $SO \perp YZ$.

## 4. Các bài tập đề nghị

1. Lục giác $ABCDEF$ có các cặp cạnh đối song song và bằng nhau. Về phía ngoài lục giác ta dựng các tam giác đều $ABX, CDY, EFZ$. Chứng minh rằng tam giác $XYZ$ đều.
2. Về phía ngoài tam giác $ABC$ dựng các tam giác đều $ABE, ACF$. $O$ là tâm của tam giác đều $ABE$. $M$ là trung điểm của $EF$. Chứng minh rằng tam giác $COM$ vuông và có một góc bằng $60^\circ$.
3. Cho tam giác $ABC$ ($AB, AC > BC$). Đường tròn nội tiếp $(I)$ theo thứ tự tiếp xúc với $BC, CA, AB$ tại $X, Y, Z$. $G$ là trọng tâm tam giác $XYZ$. Trên các tia $BA, CA$ theo thứ tự lấy các điểm $E, F$ sao cho $EB = BC = CF$. Chứng minh rằng $IG \perp EF$.
4. Cho tứ giác $ABCD$ ngoại tiếp đường tròn $(I)$. $E, F$ theo thứ tự là trung điểm của $AC, BD$. Chứng minh rằng $I, E, F$ thẳng hàng.
5. Cho lục giác $ABCDEF$ nội tiếp đường tròn $(O, R)$ và thỏa mãn điều kiện $AB = CD = EF$. Về phía ngoài lục giác ta dựng các tam giác đồng dạng $ABM, BCN, CDP, DEQ, EFR, FAS$ và theo thứ tự cân tại $M, N, P, Q, R, S$. $G_1, G_2$ theo thứ tự là trọng tâm các tam giác $MPR, NQS$. Chứng minh rằng ba điểm $O, G_1, G_2$ thẳng hàng.
6. Cho $n$-giác đều $A_1A_2\dots A_n$ và điểm $M$. $M_i$ là điểm đối xứng của $M$ qua $A_iA_{i+1}$ ($A_{n+1} = A_1$). Chứng minh rằng các hệ điểm $\{A_i\}_{1 \le i \le n}, \{M_i\}_{1 \le i \le n}$ có cùng trọng tâm.
7. Cho các tam giác đều và cùng hướng $A_1B_1C_1, A_2B_2C_2, A_3B_3C_3$. Các điểm $G_1, G_2, G_3$ theo thứ tự là trọng tâm của các tam giác $A_1C_2B_3, A_2C_3B_1, A_3C_1B_2$. Chứng minh rằng tam giác $G_1G_2G_3$ đều và cùng hướng với các tam giác đã cho.
8. Về phía ngoài tam giác $ABC$ ta dựng tam giác $BCX$ thỏa mãn $\widehat{XCB} = \alpha; \widehat{XBC} = \beta$ và tam giác $CAY, ABZ$ cân tại $Y, Z$ sao cho $\widehat{CYA} = 2\beta; \widehat{AZB} = 2\alpha$ ($\alpha + \beta > \widehat{BAC}$). Chứng minh rằng $\dfrac{S(AYXZ)}{S(BCX)} = \dfrac{2YZ^2}{BC^2}$.
9. Cho tứ giác $ABCD$ có $AC = BD$ và các điểm $X, Y, Z, T$ sao cho các tam giác $AXB, BYC, CZD, DTA$ đồng dạng cùng hướng và cân tại $X, Y, Z, T$. Chứng minh rằng $XZ \perp YT$.
10. Cho hai đường tròn $(O_1), (O_2)$ và số $\alpha$. Các điểm $M_1, M_2$ theo thứ tự chạy trên $(O_1), (O_2)$ sao cho $(\overrightarrow{O_1M_1}, \overrightarrow{O_2M_2}) \equiv \alpha \pmod{2\pi}$. Dựng tam giác đều và có hướng dương $MM_1M_2$. Tìm quỹ tích $M$.
