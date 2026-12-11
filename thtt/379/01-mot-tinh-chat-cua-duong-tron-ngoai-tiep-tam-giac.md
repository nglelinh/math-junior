---
layout: thtt_article
title: "Một tính chất của đường tròn ngoại tiếp tam giác"
slug: "01-mot-tinh-chat-cua-duong-tron-ngoai-tiep-tam-giac"
section: "Dành cho Trung học cơ sở"
author: "Thái Nhật Phượng (GV THCS Nguyễn Văn Trỗi, Cam Ranh, Khánh Hòa)"
issue: 379
month: "01"
year: 2009
magazine_pages: "1–2"
pages: "1–2"
lang: vi
permalink: /thtt/379/01-mot-tinh-chat-cua-duong-tron-ngoai-tiep-tam-giac/
---

### I. TÍNH CHẤT

*Tích hai cạnh của một tam giác bằng tích đường cao ứng với cạnh còn lại với đường kính của đường tròn ngoại tiếp tam giác đó.*

**Chứng minh.** (Hình 1)

Giả sử $\triangle ABC$ có đường cao $AH$, đường tròn $(O; R)$ đường kính $AD$ ngoại tiếp tam giác. Dễ thấy $\triangle AHB \backsim \triangle ACD$ (g.g)

$$\Rightarrow \frac{AH}{AC} = \frac{AB}{AD} \Rightarrow AH \cdot AD = AC \cdot AB. \qquad (*)$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/379/figures/01-hinh-1.svg' | relative_url }}" alt="Hình 1 — Tam giác ABC nội tiếp đường tròn (O; R), đường cao AH và đường kính AD">
  <figcaption>Hình 1</figcaption>
</figure>

Dưới đây, trong tam giác $ABC$ ta kí hiệu $a, b, c$ lần lượt là ba cạnh đối diện với đỉnh $A, B, C$; $O, R$ lần lượt là tâm và bán kính đường tròn ngoại tiếp tam giác; $I, r$ lần lượt là tâm và bán kính đường tròn nội tiếp tam giác; $h_a, h_b, h_c$ lần lượt là độ dài đường cao; $l_a, l_b, l_c$ lần lượt là độ dài đường phân giác trong kẻ từ các đỉnh $A, B, C$. Hệ thức $(*)$ có dạng $bc = 2R \cdot h_a$.

### II. HỆ QUẢ

**a)** Nếu $\triangle ABC$ vuông tại $A$ thì $a = 2R$, ta được một hệ thức trong tam giác vuông là $bc = a \cdot h_a$.

**b)** Nếu góc $B$ nhọn thì $2R = b : \dfrac{h_a}{c} = \dfrac{b}{\sin B}$. Tương tự, nếu các góc $A, B, C$ đều nhọn thì

$$2R = \frac{a}{\sin A} = \frac{b}{\sin B} = \frac{c}{\sin C}.$$

**c)** Từ $bc = 2R \cdot h_a \Rightarrow abc = 2R a h_a = 4R \cdot S_{ABC} \Rightarrow S_{ABC} = \dfrac{abc}{4R}$.

### III. ÁP DỤNG

**Bài toán 1.** *Cho đường tròn $(O; R)$. Hai dây cung $AB$ và $CD$ vuông góc với nhau. Chứng minh rằng*

$$\frac{(AD + BC)(AC + BD)}{AB + CD} = 2R.$$

**Lời giải.** (Hình 2)

Gọi $H$ là giao điểm của $AB$ và $CD$. Theo tính chất $(*)$ ta có $AC \cdot AD = 2R \cdot AH$ và $BC \cdot BD = 2R \cdot BH$. Suy ra

$$AC \cdot AD + BC \cdot BD = 2R(AH + BH) = 2R \cdot AB.$$

Tương tự $CA \cdot CB + DA \cdot DB = 2R \cdot CD$.

Do đó $AC \cdot AD + BC \cdot BD + CA \cdot CB + DA \cdot DB = 2R(AB + CD) \Rightarrow$ đpcm.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/379/figures/01-hinh-2.svg' | relative_url }}" alt="Hình 2 — Hai dây cung AB và CD vuông góc tại H trong đường tròn (O; R)">
  <figcaption>Hình 2</figcaption>
</figure>

**Bài toán 2.** *Cho $A$ là một điểm cố định trên đường tròn $(O; R)$. Hai dây cung thay đổi $AB$ và $AC$ luôn thoả mãn $AB \cdot AC = 3R^2$.*

*a) Chứng minh rằng $BC$ luôn tiếp xúc với một đường tròn cố định.*

*b) Xác định vị trí của các dây cung $AB$ và $AC$ để diện tích tam giác $ABC$ lớn nhất.*

**Lời giải.** (Hình 3)

a) Kẻ $AH \perp BC$, theo $(*)$ ta có

$$AB \cdot AC = 2R \cdot AH \Leftrightarrow AH = \frac{3R}{2}.$$

Vậy $BC$ luôn tiếp xúc với đường tròn $\left(A; \dfrac{3R}{2}\right)$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/379/figures/01-hinh-3.svg' | relative_url }}" alt="Hình 3 — Dây cung BC luôn tiếp xúc với đường tròn (A; 3R/2)">
  <figcaption>Hình 3</figcaption>
</figure>

b) Gọi $K$ là trung điểm của $BC$, ta có $OK + OA \ge AK \ge AH$ nên

$$OK \ge \frac{3R}{2} - R = \frac{R}{2}.$$

Do $AH$ không đổi nên $S_{ABC}$ lớn nhất $\Leftrightarrow BC$ lớn nhất $\Leftrightarrow OK$ bé nhất $\Leftrightarrow OK = \dfrac{R}{2} \Leftrightarrow BC \perp OA$. Khi đó $\triangle ABC$ đều.

**Bài toán 3.** *Cho tam giác $ABC$ nội tiếp đường tròn $(O; R)$ với đường cao $AH = R\sqrt{2}$. Gọi $D$ và $K$ lần lượt là hình chiếu vuông góc của $H$ xuống $AB$ và $AC$. Chứng minh rằng*

$$S_{ADK} = \frac{1}{2}S_{ABC}.$$

**Lời giải.** (Hình 4)

Ta có $AD \cdot AB = AH^2 = AK \cdot AC \Rightarrow \dfrac{AD}{AC} = \dfrac{AK}{AB}$. Từ đó suy ra $\triangle ADK \backsim \triangle ACB$

$$\Rightarrow \frac{S_{ADK}}{S_{ACB}} = \left(\frac{AD}{AC}\right)^2 = \left(\frac{AH^2}{AB \cdot AC}\right)^2 = \left(\frac{AH^2}{2R \cdot AH}\right)^2 = \left(\frac{R\sqrt{2}}{2R}\right)^2 = \frac{1}{2}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/379/figures/01-hinh-4.svg' | relative_url }}" alt="Hình 4 — Hình chiếu D và K của H xuống AB và AC">
  <figcaption>Hình 4</figcaption>
</figure>

**Bài toán 4.** *Cho tam giác $ABC$ nội tiếp đường tròn $(O; R)$ và ngoại tiếp đường tròn $(I)$. Chứng minh rằng*

$$\frac{IA^2}{h_a} + \frac{IB^2}{h_b} + \frac{IC^2}{h_c} = 2R.$$

**Lời giải.** Ta có $\dfrac{IA^2}{bc} + \dfrac{IB^2}{ca} + \dfrac{IC^2}{ab} = 1$ (xem chứng minh trên THTT số 265, tháng 7/1999). Từ đây và từ tính chất $(*)$ suy ra

$$\frac{IA^2}{2R \cdot h_a} + \frac{IB^2}{2R \cdot h_b} + \frac{IC^2}{2R \cdot h_c} = 1 \Rightarrow \text{đpcm.}$$

**Bài toán 5.** *Chứng minh rằng diện tích tam giác $ABC$ có thể tính theo công thức*

$$S_{ABC} = \sqrt{\frac{R}{2} h_a h_b h_c}.$$

**Lời giải.** Theo tính chất $(*)$ ta có $ab = 2R \cdot h_c$, $bc = 2R \cdot h_a$, $ca = 2R \cdot h_b$. Suy ra

$$(abc)^2 = 8R^3 \cdot h_a h_b h_c \Rightarrow (4R \cdot S_{ABC})^2 = 8R^3 \cdot h_a h_b h_c \Rightarrow S_{ABC} = \sqrt{\frac{R}{2} h_a h_b h_c}.$$

**Bài toán 6.** *Chứng minh rằng với mọi tam giác $ABC$ ta có bất đẳng thức*

$$\frac{h_a^2}{bc} + \frac{h_b^2}{ca} + \frac{h_c^2}{ab} \ge \frac{9r}{2R}.$$

**Lời giải.** Ta có

$$\frac{h_a^2}{bc} + \frac{h_b^2}{ca} + \frac{h_c^2}{ab} = \frac{1}{2R}(h_a + h_b + h_c) = \frac{1}{R}\left(\frac{S_{ABC}}{a} + \frac{S_{ABC}}{b} + \frac{S_{ABC}}{c}\right).$$

Lại có $S_{ABC} = \dfrac{r(a + b + c)}{2}$ và áp dụng bất đẳng thức $(a + b + c)\left(\dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c}\right) \ge 9$. Suy ra đpcm.

---

Cuối cùng, mời các bạn cùng luyện tập thông qua một số bài toán sau đây.

1. Tam giác nhọn $ABC$ có chu vi $2p$ và bán kính đường tròn ngoại tiếp $R$, chứng minh rằng:
   - a) $\sin A + \sin B + \sin C = \dfrac{p}{R}$;
   - b) $S_{ABC} = 2R^2 \sin A \sin B \sin C$.

2. Chứng minh rằng trong tam giác $ABC$ ta có các bất đẳng thức sau:
   - a) $(a + b - c)(b + c - a)(c + a - b) \le 2R\sqrt{2R h_a h_b h_c}$;
   - b) $IA^2 \cdot IB^2 \cdot IC^2 \le \dfrac{8}{27} R^3 \cdot h_a h_b h_c$;
   - c) $h_a + h_b + h_c \ge \dfrac{(IA + IB + IC)^2}{2R}$.

3. Chứng minh rằng với tam giác $ABC$ bất kì ta có bất đẳng thức

$$\frac{ab}{l_c} + \frac{bc}{l_a} + \frac{ca}{l_b} \le 6R.$$
