---
layout: thtt_article
title: "Sử dụng công thức đường phân giác vào giải toán"
slug: "02-su-dung-cong-thuc-duong-phan-giac-vao-giai-toan"
section: "Dành cho Trung học cơ sở"
author: "Hoàng Văn Đắc"
issue: 340
month: "10"
year: 2005
magazine_pages: "1–2"
pages: "1–2"
lang: vi
permalink: /thtt/340/02-su-dung-cong-thuc-duong-phan-giac-vao-giai-toan/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/340/photos/banner-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho Trung học cơ sở">
</figure>

*HOÀNG VĂN ĐẮC (GV THCS Vũ Hữu, Bình Giang, Hải Dương)*

Sử dụng định lí Ta-lét và tam giác đồng dạng ta có thể tính được độ dài đường phân giác trong của một tam giác theo các cạnh của nó. Xét tam giác $ABC$ với các cạnh $BC = a, AC = b, AB = c$. Gọi ba đường phân giác trong của $\triangle ABC$ là $AD = d_a, BE = d_b, CF = d_c$.

### Công thức đường phân giác trong của tam giác

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/340/figures/thcs-hinh-1-phan-giac.svg' | relative_url }}" alt="Hình 1 — Chứng minh công thức độ dài đường phân giác trong AD của tam giác ABC">
  <figcaption>Hình 1</figcaption>
</figure>

Theo tính chất đường phân giác trong ta có:

$$\frac{BD}{c} = \frac{CD}{b} = \frac{BD + CD}{b + c} = \frac{BC}{b + c} = \frac{a}{b + c}.$$

Từ đó có $BD = \dfrac{ac}{b + c}$ $(1)$ và $CD = \dfrac{ab}{b + c}$ $(2)$.

Trong nửa mặt phẳng bờ $BC$ không chứa $A$ dựng tia $CK$ sao cho $\widehat{BCK} = \widehat{BAD}$, tia $CK$ cắt tia $AD$ ở $K$ (h. 1). Ta có $\widehat{ADB} = \widehat{CDK}$ và $\widehat{ABD} = \widehat{CKD}$, nên $\triangle ABD \sim \triangle CKD$ (g.g), suy ra $\dfrac{AD}{BD} = \dfrac{CD}{KD} \Leftrightarrow AD \cdot DK = BD \cdot CD$.

Lại có $\triangle ABD \sim \triangle AKC$ (g.g), suy ra $\dfrac{AB}{AD} = \dfrac{AK}{AC} \Leftrightarrow AB \cdot AC = AD \cdot AK$.

Trừ hai đẳng thức trên: $AD \cdot AK - AD \cdot DK = AB \cdot AC - BD \cdot CD$. Chú ý $AK - DK = AD$ nên $AD^2 = AB \cdot AC - BD \cdot CD$, hay

$$d_a^2 = bc - BD \cdot CD. \qquad (3)$$

Từ $(1), (2), (3)$ suy ra:

$$d_a^2 = bc - \frac{a^2 bc}{(b + c)^2} \quad (4), \qquad \text{hay} \qquad d_a^2 = bc\left(1 - \frac{a^2}{(b + c)^2}\right). \qquad (5)$$

Để ý rằng $(b + c)^2 - a^2 = (b + c + a)(b + c - a) = 2p(2p - 2a) = 4p(p - a)$, nên từ $(5)$ có:

$$d_a^2 = \frac{4p(p - a)bc}{(b + c)^2} \quad \text{hay} \quad d_a = \frac{2}{b + c}\sqrt{bcp(p - a)}. \qquad (6)$$

Từ $(4), (5), (6)$ với chú ý $(b + c)^2 \ge 4bc$ ta có các bất đẳng thức đối với độ dài đường phân giác trong:

$$bc - \frac{a^2}{4} \le d_a^2 < bc \quad (7) \qquad \text{và} \qquad d_a^2 \le p(p - a). \qquad (8)$$

Đẳng thức ở $(8)$ xảy ra khi và chỉ khi $AB = AC$. Đối với $d_b, d_c$ có các công thức tương tự.

### Một số bài toán ứng dụng công thức đường phân giác

**Bài toán 1.** *Gọi $d_a, d_b, d_c$ là độ dài ba đường phân giác của tam giác $ABC$ với $AB + BC + CA = 2p$. Chứng minh rằng:*

a) $ab + bc + ca - \dfrac{1}{4}(a^2 + b^2 + c^2) \le d_a^2 + d_b^2 + d_c^2 \le p^2$;

b) $d_a + d_b + d_c \le p\sqrt{3}$.

**Lời giải.**

a) Từ $(8)$ có $d_a^2 + d_b^2 + d_c^2 \le p(p - a) + p(p - b) + p(p - c) = 3p^2 - 2p^2 = p^2$.

Áp dụng $(7)$ được $d_a^2 + d_b^2 + d_c^2 \ge (ab + bc + ca) - \dfrac{1}{4}(a^2 + b^2 + c^2)$.

b) Áp dụng BĐT Bu-nhi-a-cốp-xki và (a) ta có $(d_a + d_b + d_c)^2 \le 3(d_a^2 + d_b^2 + d_c^2) \le 3p^2$, suy ra đpcm.

Đẳng thức xảy ra ở (a) cũng như ở (b) khi $a = b = c$, nghĩa là $\triangle ABC$ đều.

**Bài toán 2.** *Chứng minh rằng tam giác $ABC$ cân với đáy $BC$ nếu hai phân giác trong $BE$ và $CF$ bằng nhau.*

**Lời giải.** Sử dụng công thức $(4)$:

$$d_b = d_c \Rightarrow d_b^2 = d_c^2 \Rightarrow ac - \frac{b^2 ac}{(a + c)^2} = ab - \frac{c^2 ab}{(a + b)^2}$$

$$\Rightarrow c - b + bc\left(\frac{c}{(a + b)^2} - \frac{b}{(a + c)^2}\right) = 0 \Rightarrow c - b + bc \cdot \frac{c^3 - b^3 + a^2(c - b) + 2a(c^2 - b^2)}{(a + b)^2(a + c)^2} = 0$$

$$\Rightarrow (c - b)\left(1 + bc \cdot \frac{c^2 + cb + b^2 + a^2 + 2a(c + b)}{(a + b)^2(a + c)^2}\right) = 0 \Rightarrow c = b \text{ hay } AB = AC.$$

**Bài toán 3.** *Giả sử các đường phân giác trong $BE$ và $CF$ của tam giác $ABC$ cắt đường tròn ngoại tiếp $\triangle ABC$ lần lượt tại $M$ và $N$. Chứng minh rằng khi $EM = FN$ thì $\triangle ABC$ cân với đáy $BC$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/340/figures/thcs-hinh-2-phan-giac.svg' | relative_url }}" alt="Hình 2 — Hai đường phân giác BE, CF cắt đường tròn ngoại tiếp tam giác ABC tại M, N">
  <figcaption>Hình 2</figcaption>
</figure>

Sử dụng tính chất các góc nội tiếp (h. 2) ta có: $\triangle ABE \sim \triangle MCE$ nên $\dfrac{AE}{BE} = \dfrac{ME}{CE}$ $(9)$, và $\triangle ACF \sim \triangle NBF$ nên $\dfrac{AF}{CF} = \dfrac{NF}{BF}$ $(10)$.

Từ $(9), (10)$ và sử dụng các công thức $(1), (2), (6)$ ta được:

$$EM = \frac{AE \cdot CE}{BE} = \frac{b^2 ca}{(a + c)\sqrt{ac(a + c + b)(a + c - b)}}, \qquad (11)$$

$$FN = \frac{AF \cdot BF}{CF} = \frac{c^2 ba}{(a + b)\sqrt{ab(a + b + c)(a + b - c)}}. \qquad (12)$$

Từ $EM = FN$ suy ra $b(a + b)\sqrt{b(a + b - c)} = c(a + c)\sqrt{c(a + c - b)}$, tức

$$b^3(a + b)^2(a + b - c) - c^3(a + c)^2(a + c - b) = 0$$

$$\Rightarrow (b - c)(a + b + c)\left[b^2(a + b)(a + b - c) + c^2(a + c)(a + c - b) + bc(a + b)(a + c)\right] = 0 \Rightarrow b = c \text{ hay } AB = AC.$$

### Bài tập

Hãy sử dụng công thức đường phân giác và công thức Hê-rông về diện tích $S$ của $\triangle ABC$ để làm các bài tập sau:

- **Bài 1.** Chứng minh rằng $d_a \cdot d_b \cdot d_c \le pS$.
- **Bài 2.** Chứng minh rằng $d_a^2 + d_b^2 + d_c^2 \ge 3\sqrt{3}\,S$.
- **Bài 3.** Cho tam giác $ABC$. Gọi $MN, PR, QS$ là hình chiếu vuông góc của các đoạn thẳng $AB, BC, CA$ lên các đường phân giác ngoài ở các đỉnh $C, A, B$ tương ứng. Chứng minh rằng:
  $$MN + PR + QS \ge 6\sqrt[3]{\frac{S^2}{p}}.$$
