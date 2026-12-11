---
layout: thtt_article
title: "Từ bất đẳng thức đại số đến bài toán cực trị hình học"
slug: "02-tu-bat-dang-thuc-dai-so-den-bai-toan-cuc-tri-hinh-hoc"
section: "Dành cho Trung học cơ sở"
author: "Tạ Toàn – Đỗ Tiến Hải (TP. Hồ Chí Minh)"
issue: 264
month: "06"
year: 1999
magazine_pages: "2–3"
pages: "2–3"
lang: vi
permalink: /thtt/264/02-tu-bat-dang-thuc-dai-so-den-bai-toan-cuc-tri-hinh-hoc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/264/photos/banner-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho các bạn Trung học cơ sở">
</figure>

Ta xuất phát từ $2$ bất đẳng thức đại số rất quen thuộc sau:

**BĐT 1:** Với các số dương $a, b, c$ có:
$$(a + b + c)\left(\frac{1}{a} + \frac{1}{b} + \frac{1}{c}\right) \ge 9.$$
Đẳng thức xảy ra khi $a = b = c$.

**Lời giải.**
$$\begin{aligned}
(a + b + c)\left(\frac{1}{a} + \frac{1}{b} + \frac{1}{c}\right) - 9
&= 1 + \frac{a}{b} + \frac{a}{c} + \frac{b}{a} + 1 + \frac{b}{c} + \frac{c}{a} + \frac{c}{b} + 1 - 9 \\
&= \left(\frac{a}{b} + \frac{b}{a} - 2\right) + \left(\frac{b}{c} + \frac{c}{b} - 2\right) + \left(\frac{c}{a} + \frac{a}{c} - 2\right) \\
&= \frac{(a - b)^2}{ab} + \frac{(b - c)^2}{bc} + \frac{(c - a)^2}{ac} \ge 0.
\end{aligned}$$
Đẳng thức xảy ra khi $a - b = b - c = c - a = 0 \iff a = b = c$.

**BĐT 2:** Với các số dương $a, b, c$ có:
$$\frac{a}{b + c} + \frac{b}{c + a} + \frac{c}{a + b} \ge \frac{3}{2}.$$
Đẳng thức xảy ra khi $a = b = c$.

**Lời giải.**
$$\begin{aligned}
\frac{a}{b + c} + \frac{b}{c + a} + \frac{c}{a + b}
&= \left(\frac{a}{b + c} + 1\right) + \left(\frac{b}{c + a} + 1\right) + \left(\frac{c}{a + b} + 1\right) - 3 \\
&= (a + b + c)\left(\frac{1}{b + c} + \frac{1}{c + a} + \frac{1}{a + b}\right) - 3 \\
&= \frac{1}{2}\big[(b + c) + (c + a) + (a + b)\big]\left(\frac{1}{b + c} + \frac{1}{c + a} + \frac{1}{a + b}\right) - 3 \\
&\ge \frac{9}{2} - 3 = \frac{3}{2} \quad \text{do áp dụng BĐT 1.}
\end{aligned}$$
Đẳng thức xảy ra khi $b + c = c + a = a + b \iff a = b = c$.

Có thể vận dụng $2$ bất đẳng thức trên vào giải quyết và sáng tạo ra các bài toán chứa bất đẳng thức hình học hoặc tìm cực trị hình học.

## Bài toán 1

Cho tam giác đều $ABC$ có cạnh bằng $a$. Gọi đường vuông góc từ điểm $M$ nằm trong tam giác đến các cạnh $BC, CA, AB$ lần lượt là $MD, ME, MF$. Xác định vị trí của $M$ để:

a) $\dfrac{1}{MD} + \dfrac{1}{ME} + \dfrac{1}{MF}$ đạt giá trị nhỏ nhất. Tính giá trị đó.

b) $\dfrac{1}{MD + ME} + \dfrac{1}{ME + MF} + \dfrac{1}{MF + MD}$ đạt giá trị nhỏ nhất. Tính giá trị đó.

**Lời giải.** Gọi $h = \dfrac{a\sqrt{3}}{2}$ là đường cao của tam giác đều $ABC$ và đặt $MD = x, ME = y, MF = z$. Ta có:
$$S_{ABC} = S_{MBC} + S_{MAC} + S_{MAB} \iff ah = ax + ay + az \iff x + y + z = h \text{ không đổi.}$$

a) Áp dụng BĐT 1 có:
$$(x + y + z)\left(\frac{1}{x} + \frac{1}{y} + \frac{1}{z}\right) \ge 9 \implies \frac{1}{x} + \frac{1}{y} + \frac{1}{z} \ge \frac{9}{h} = \frac{6\sqrt{3}}{a}.$$

b) Áp dụng BĐT 1 (bài in ghi nhầm BĐT 2) có:
$$(x + y + y + z + z + x)\left(\frac{1}{x + y} + \frac{1}{y + z} + \frac{1}{z + x}\right) \ge 9 \iff \frac{1}{x + y} + \frac{1}{y + z} + \frac{1}{z + x} \ge \frac{9}{2h} = \frac{3\sqrt{3}}{a}.$$

Trong cả $2$ trường hợp đẳng thức xảy ra khi $x = y = z$, lúc đó $M$ là tâm của $\triangle ABC$.

## Bài toán 2

Gọi $H$ là trực tâm của tam giác $ABC$ có ba góc nhọn với ba đường cao $AA_1, BB_1, CC_1$. Chứng minh rằng:

a) $\dfrac{AA_1}{HA_1} + \dfrac{BB_1}{HB_1} + \dfrac{CC_1}{HC_1} \ge 9$.

b) $\dfrac{HA_1}{HA} + \dfrac{HB_1}{HB} + \dfrac{HC_1}{HC} \ge \dfrac{3}{2}$.

Đẳng thức xảy ra khi nào?

**Lời giải.** Gọi diện tích các tam giác $ABC, HBC, HAC, HAB$ lần lượt là $S, S_1, S_2, S_3$ thì $S = S_1 + S_2 + S_3$.

a) Dễ thấy:
$$\frac{HA_1}{AA_1} = \frac{S_1}{S}; \quad \frac{HB_1}{BB_1} = \frac{S_2}{S}; \quad \frac{HC_1}{CC_1} = \frac{S_3}{S}.$$
Do đó:
$$\frac{HA_1}{AA_1} + \frac{HB_1}{BB_1} + \frac{HC_1}{CC_1} = 1.$$
Áp dụng BĐT 1 được:
$$\frac{AA_1}{HA_1} + \frac{BB_1}{HB_1} + \frac{CC_1}{HC_1} \ge 9.$$
Đẳng thức xảy ra khi $\dfrac{HA_1}{AA_1} = \dfrac{HB_1}{BB_1} = \dfrac{HC_1}{CC_1} = \dfrac{1}{3} \iff S_1 = S_2 = S_3 = \dfrac{S}{3}$, lúc đó $H$ vừa là trực tâm, vừa là trọng tâm $\triangle ABC$ nên $\triangle ABC$ là tam giác đều.

b) Từ $\dfrac{HA_1}{AA_1} = \dfrac{S_1}{S}$ suy ra:
$$\frac{HA_1}{HA} = \frac{HA_1}{AA_1 - HA_1} = \frac{S_1}{S - S_1} = \frac{S_1}{S_2 + S_3}.$$
Tương tự: $\dfrac{HB_1}{HB} = \dfrac{S_2}{S_1 + S_3}$; $\dfrac{HC_1}{HC} = \dfrac{S_3}{S_1 + S_2}$.

Áp dụng BĐT 2 có:
$$\frac{HA_1}{HA} + \frac{HB_1}{HB} + \frac{HC_1}{HC} \ge \frac{3}{2}.$$
Lập luận như trên đẳng thức xảy ra khi $\triangle ABC$ là tam giác đều.

## Bài toán 3

Xét tam giác $ABC$ có $3$ góc nhọn nội tiếp đường tròn $(O)$ với ba đường cao $AA_1, BB_1, CC_1$ lần lượt cắt $(O)$ lần nữa tại $D, E, F$. Xác định dạng của tam giác $ABC$ sao cho:

a) $\dfrac{AA_1}{DA_1} + \dfrac{BB_1}{EB_1} + \dfrac{CC_1}{FC_1}$ đạt giá trị nhỏ nhất. Tính giá trị đó.

b) $\dfrac{AA_1}{AD} + \dfrac{BB_1}{BE} + \dfrac{CC_1}{CF}$ đạt giá trị nhỏ nhất. Tính giá trị đó.

**Hướng dẫn giải.** Gọi $H$ là trực tâm của $\triangle ABC$. Dễ dàng chứng minh được $HA_1 = DA_1$; $HB_1 = EB_1$; $HC_1 = FC_1$.

a) Áp dụng bài toán 2. Tổng đang xét đạt giá trị nhỏ nhất là $9$ khi $\triangle ABC$ là tam giác đều.

b) Ta có:
$$\frac{AD}{AA_1} + \frac{BE}{BB_1} + \frac{CF}{CC_1} = 1 + \frac{HA_1}{AA_1} + 1 + \frac{HB_1}{BB_1} + 1 + \frac{HC_1}{CC_1} = 4,$$
suy ra:
$$\frac{AA_1}{AD} + \frac{BB_1}{BE} + \frac{CC_1}{CF} \ge \frac{9}{4}.$$
Đẳng thức xảy ra khi $\triangle ABC$ là tam giác đều.

## Bài toán 4

Trong các tam giác ngoại tiếp đường tròn $(O, r)$, hãy xác định dạng của tam giác sao cho tổng độ dài ba đường cao đạt giá trị nhỏ nhất. Tính giá trị đó.

**Lời giải.** Gọi $h_a, h_b, h_c$ là độ dài các đường cao tương ứng với các cạnh $a, b, c$ của tam giác $ABC$ ngoại tiếp đường tròn $(O, r)$. Lập luận tương tự bài toán 2 được:
$$\frac{r}{h_a} + \frac{r}{h_b} + \frac{r}{h_c} = 1.$$
Áp dụng BĐT 1 có:
$$h_a + h_b + h_c = (h_a + h_b + h_c)\left(\frac{1}{h_a} + \frac{1}{h_b} + \frac{1}{h_c}\right)r \ge 9r.$$
Đẳng thức xảy ra khi $h_a = h_b = h_c$, lúc đó $\triangle ABC$ là tam giác đều.

## Bài toán 5

Cho tam giác $ABC$ và $M$ là điểm nằm trong tam giác. Kẻ $AM, BM, CM$ cắt các cạnh $BC, CA, AB$ lần lượt tại $A_1, B_1, C_1$. Xác định vị trí của điểm $M$ để:

a) $\dfrac{AA_1}{MA_1} + \dfrac{BB_1}{MB_1} + \dfrac{CC_1}{MC_1}$ đạt giá trị nhỏ nhất. Tính giá trị đó.

b) $\dfrac{MA}{MA_1} \cdot \dfrac{MB}{MB_1} \cdot \dfrac{MC}{MC_1}$ đạt giá trị nhỏ nhất. Tính giá trị đó.

**Hướng dẫn giải.** Gọi diện tích các tam giác $ABC, MBC, MAC, MAB$ lần lượt là $S, S_1, S_2, S_3$ thì $S = S_1 + S_2 + S_3$.

a) Lập luận tương tự bài toán 2 có:
$$\frac{AA_1}{MA_1} + \frac{BB_1}{MB_1} + \frac{CC_1}{MC_1} \ge 9.$$
Đẳng thức xảy ra khi $S_1 = S_2 = S_3 = \dfrac{S}{3}$, lúc đó $M$ là trọng tâm $\triangle ABC$.

b) Đặt $\dfrac{AA_1}{MA_1} = x$ thì $\dfrac{MA}{MA_1} = \dfrac{AA_1}{MA_1} - 1 = x - 1$.

Tương tự $\dfrac{MB}{MB_1} = \dfrac{BB_1}{MB_1} - 1 = y - 1$, $\dfrac{MC}{MC_1} = \dfrac{CC_1}{MC_1} - 1 = z - 1$.

Ta có $\dfrac{1}{x} + \dfrac{1}{y} + \dfrac{1}{z} = 1 \iff xy + yz + zx = xyz$.

Từ đó:
$$\begin{aligned}
\frac{MA}{MA_1} \cdot \frac{MB}{MB_1} \cdot \frac{MC}{MC_1}
&= (x - 1)(y - 1)(z - 1) \\
&= xyz - (xy + yz + zx) + x + y + z - 1 = x + y + z - 1 \\
&= (x + y + z)\left(\frac{1}{x} + \frac{1}{y} + \frac{1}{z}\right) - 1 \ge 9 - 1 = 8.
\end{aligned}$$
Đẳng thức xảy ra khi $x = y = z$, lúc đó $M$ là trọng tâm $\triangle ABC$. *(Đây là cách chứng minh khác của bài T5/252 (6/1998) có lời giải ở số 256 (10/1998)).*

## Bài tập tự luyện

Cho tam giác $ABC$ với các phân giác $AA_1, BB_1, CC_1$. Gọi $a_1, b_1, c_1$ lần lượt là các khoảng cách từ $A_1$ đến $AB$, $B_1$ đến $BC$, $C_1$ đến $CA$. Gọi $h_a, h_b, h_c$ lần lượt là độ dài ba đường cao của tam giác kẻ từ $A, B, C$. Chứng minh rằng:
$$\frac{a_1}{h_a} + \frac{b_1}{h_b} + \frac{c_1}{h_c} \ge \frac{3}{2}.$$
