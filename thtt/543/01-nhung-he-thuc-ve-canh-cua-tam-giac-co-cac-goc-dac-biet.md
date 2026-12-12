---
layout: thtt_article
title: "Những hệ thức về cạnh của tam giác có các góc đặc biệt"
slug: "01-nhung-he-thuc-ve-canh-cua-tam-giac-co-cac-goc-dac-biet"
section: "Dành cho Trung học cơ sở"
author: "Lục Bình (GV Trường Trưng Vương, TP. Đông Hà, Quảng Trị)"
issue: 543
month: 9
year: 2022
magazine_pages: "1–4"
pages: "1–4"
lang: vi
permalink: /thtt/543/01-nhung-he-thuc-ve-canh-cua-tam-giac-co-cac-goc-dac-biet/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/543/photos/sec-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho Trung học cơ sở">
</figure>

Trong tam giác $ABC$ ta ký hiệu
$$BC = a;\quad CA = b;\quad AB = c.$$

## 1. Tam giác có một góc đặc biệt

**Bài toán.** *Cho tam giác $ABC$.*
- a) *Nếu $\widehat{A} = 30^\circ$ thì $a^2 = b^2 + c^2 - bc\sqrt{3}$.*
- b) *Nếu $\widehat{A} = 135^\circ$ thì $a^2 = b^2 + c^2 + bc\sqrt{2}$.*

**Lời giải.**

a) Nếu $\widehat{A} = 30^\circ$ thì $a^2 = b^2 + c^2 - bc\sqrt{3}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/543/figures/fig-01-1.svg' | relative_url }}" alt="Tam giác ABC có góc A = 30 độ và đường cao BH">
</figure>

Giả sử $\widehat{C} < 90^\circ$. Kẻ đường cao $BH$ (nếu $\widehat{C} > 90^\circ$ ta kẻ đường cao $CH$ và thực hiện tương tự). Trong tam giác vuông $ABH$:
$$BH = \frac{c}{2} \Rightarrow AH = \frac{c\sqrt{3} }{2}.$$

Trong tam giác vuông $BCH$ có $\widehat{BAH} = 30^\circ$ nên:
$$a^2 = \left(\frac{c}{2}\right)^2 + \left(b - \frac{c\sqrt{3} }{2}\right)^2 \Rightarrow a^2 = b^2 + c^2 - bc\sqrt{3}.$$

*Nhận xét.*
- Với $\widehat{A} = 60^\circ$, giải tương tự như trên ta có hệ thức $a^2 = b^2 + c^2 - bc$.
- Với $\widehat{A} = 120^\circ$, ta có hệ thức $a^2 = b^2 + c^2 + bc$.

b) Nếu $\widehat{A} = 135^\circ$ thì $a^2 = b^2 + c^2 + bc\sqrt{2}$.

Kẻ đường cao $CH$ của tam giác $ABC$. Tam giác $ACH$ vuông cân tại $H$ nên $AH = CH = \dfrac{b}{\sqrt{2} }$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/543/figures/fig-01-2.svg' | relative_url }}" alt="Tam giác ABC có góc A = 135 độ và đường cao CH">
</figure>

Trong tam giác vuông $BCH$:
$$BC^2 = CH^2 + BH^2 \Rightarrow a^2 = \left(\frac{b}{\sqrt{2} }\right)^2 + \left(c + \frac{b}{\sqrt{2} }\right)^2 \Rightarrow a^2 = b^2 + c^2 + bc\sqrt{2}.$$

## 2. Tam giác cân

**Bài toán.** *Cho tam giác $ABC$ cân tại $A$.*
- a) *Nếu $\widehat{A} = 36^\circ$ thì $a^2 + ab = b^2$.*
- b) *Nếu $\widehat{A} = 40^\circ$ thì $a^3 + b^3\sqrt{3} = 3ab^2$.*
- c) *Nếu $\widehat{A} = 72^\circ$ thì $2a^2 = b^2(5 - \sqrt{5})$.*

**Lời giải.**

a) Nếu $\widehat{A} = 36^\circ$ thì $a^2 + ab = b^2$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/543/figures/fig-01-3.svg' | relative_url }}" alt="Tam giác cân ABC có góc A = 36 độ và phân giác BD">
</figure>

Kẻ phân giác $BD$ của tam giác $ABC$. Ta có $\triangle DAB$ cân tại $D$ nên $DA = a \Rightarrow DC = b - a$.

Từ $\triangle BCD \sim \triangle ABC$ (g.g) suy ra:
$$\frac{BC}{AB} = \frac{CD}{BC} \Rightarrow \frac{a}{b} = \frac{b - a}{a} \Rightarrow a^2 + ab = b^2.$$

b) Nếu $\widehat{A} = 40^\circ$ thì $a^3 + b^3\sqrt{3} = 3ab^2$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/543/figures/fig-01-4.svg' | relative_url }}" alt="Tam giác cân ABC có góc A = 40 độ và điểm D trên AB sao cho CD = CB">
</figure>

Trên cạnh $AB$ lấy điểm $D$ sao cho $CD = CB$. Khi đó tam giác $CDB$ cân có $\widehat{C} = 40^\circ$. Do đó:
$$\triangle CDB \sim \triangle ABC \text{ (g.g)} \Rightarrow \frac{CD}{AB} = \frac{DB}{BC} \Rightarrow \frac{a}{b} = \frac{DB}{a} \Rightarrow DB = \frac{a^2}{b} \Rightarrow AD = \frac{b^2 - a^2}{b}.$$

Tam giác $CAD$ có góc $\widehat{C} = 30^\circ$ nên theo bài toán 1, câu a) ta có:
$$AD^2 = CA^2 + CD^2 - CA \cdot CD \cdot \sqrt{3}$$
hay
$$\left(\frac{b^2 - a^2}{b}\right)^2 = b^2 + a^2 - ba\sqrt{3} \Leftrightarrow a^4 + b^4 - 2a^2b^2 = b^4 + a^2b^2 - b^3a\sqrt{3} \Leftrightarrow a^3 + b^3\sqrt{3} = 3ab^2.$$

c) Nếu $\widehat{A} = 72^\circ$ thì $2a^2 = b^2(5 - \sqrt{5})$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/543/figures/fig-01-5.svg' | relative_url }}" alt="Tam giác cân ABC có góc A = 72 độ và các điểm D, E">
</figure>

Trên cạnh $AB$ lấy điểm $D$ sao cho $\widehat{BCD} = 18^\circ \Rightarrow \widehat{ACD} = 36^\circ$.

Trên cạnh $BC$ lấy điểm $E$ sao cho $\widehat{BAE} = 54^\circ \Rightarrow \widehat{CAE} = 18^\circ$.

Tam giác $CAD$ cân có góc ở đỉnh bằng $36^\circ$ nên theo bài toán 2, câu a) có:
$$AD^2 + AD \cdot CA = CA^2 \Rightarrow AD^2 + b \cdot AD = b^2 \Rightarrow \left(AD + \frac{b}{2}\right)^2 = \frac{5b^2}{4}$$
$$\Rightarrow AD = \frac{b(\sqrt{5} - 1)}{2} \Rightarrow BD = \frac{b(3 - \sqrt{5})}{2}.$$

Tiếp theo từ $\triangle EAB \sim \triangle ABC$ (g.g) suy ra:
$$\frac{EB}{AC} = \frac{AB}{BC} \Rightarrow EB = \frac{b^2}{a} \Rightarrow EC = a - \frac{b^2}{a} = \frac{a^2 - b^2}{a}.$$

Từ $\triangle AEC \sim \triangle CDB$ suy ra:
$$\frac{EC}{DB} = \frac{AC}{CB} \Rightarrow CB \cdot EC = AC \cdot DB \Rightarrow a \cdot \frac{a^2 - b^2}{a} = b \cdot \frac{b(3 - \sqrt{5})}{2} \Rightarrow 2a^2 = b^2(5 - \sqrt{5}).$$

## 3. Tam giác có các góc thỏa mãn $\widehat{A} + \widehat{C} = 2\widehat{B}$

**Bài toán.** *Cho tam giác $ABC$.*
- a) *Nếu $\widehat{A} = 40^\circ, \widehat{B} = 60^\circ, \widehat{C} = 80^\circ$ thì $b^2 + bc = c^2 + ca$.*
- b) *Nếu $\widehat{A} = 48^\circ, \widehat{B} = 60^\circ, \widehat{C} = 72^\circ$ thì $\dfrac{b}{2a - c} = \dfrac{\sqrt{5} + 1}{2}$.*

**Lời giải.**

a) Nếu $\widehat{A} = 40^\circ, \widehat{B} = 60^\circ, \widehat{C} = 80^\circ$ thì $b^2 + bc = c^2 + ca$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/543/figures/fig-01-6.svg' | relative_url }}" alt="Tam giác ABC có các góc 40, 60, 80 độ với tam giác đều DBC và điểm E">
</figure>

Trên cạnh $AB$ lấy điểm $D$ sao cho tam giác $DBC$ đều. Trên tia $CD$ kéo dài lấy điểm $E$ sao cho $\widehat{AED} = 80^\circ$. Đặt $AD = m, DE = n$, ta có:
$$AB = AD + DB \Rightarrow c = m + a.$$

Tam giác $CAE$ cân nên:
$$CE = CA = CD + DE \Rightarrow b = n + a.$$

Ta có:
$$\triangle ADE \sim \triangle ABC \Rightarrow \frac{AD}{AB} = \frac{DE}{BC} \Rightarrow \frac{m}{c} = \frac{n}{a} \Rightarrow \frac{m}{c} = \frac{m + n}{c + a} = \frac{b + c - 2a}{c + a} \Rightarrow m = \frac{c(b + c - 2a)}{c + a}.$$

Thay $m$ vào đẳng thức trên ta được:
$$c = \frac{c(b + c - 2a)}{c + a} + a \Rightarrow a^2 + bc = 2ca \quad (1).$$

Mặt khác tam giác $ABC$ có góc $\widehat{B} = 60^\circ$ nên $CA^2 = AB^2 + BC^2 - AB \cdot BC$ hay:
$$b^2 = c^2 + a^2 - ca \Rightarrow ca = c^2 + a^2 - b^2 \quad (2).$$

Từ $(1)$ và $(2)$ suy ra:
$$a^2 + bc = ca + (c^2 + a^2 - b^2) \Rightarrow b^2 + bc = c^2 + ca.$$

b) Nếu $\widehat{A} = 48^\circ, \widehat{B} = 60^\circ, \widehat{C} = 72^\circ$ thì $\dfrac{b}{2a - c} = \dfrac{\sqrt{5} + 1}{2}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/543/figures/fig-01-7.svg' | relative_url }}" alt="Tam giác ABC có các góc 48, 60, 72 độ và điểm D trên BC">
</figure>

Trên cạnh $BC$ lấy điểm $D$ sao cho $\widehat{DAC} = 36^\circ$. Đặt $BD = m, DC = n \Rightarrow m + n = a$. Tam giác $ADC$ cân tại $A$ có góc $\widehat{A} = 36^\circ$ nên:
$$DC^2 + DC \cdot AD = AC^2 \Rightarrow \left(n + \frac{b}{2}\right)^2 = \frac{5b^2}{4} \Rightarrow n = \frac{b(\sqrt{5} - 1)}{2}.$$

Tam giác $BAD$ có góc $\widehat{B} = 60^\circ$ nên $b^2 = c^2 + m^2 - cm$.

Tam giác $BAC$ có góc $\widehat{B} = 60^\circ$ nên $b^2 = c^2 + a^2 - ca$.

Suy ra:
$$a^2 - m^2 = ca - cm \Rightarrow (a + m)(a - m) = c(a - m) \Rightarrow m = c - a.$$

Do đó:
$$m + n = a \Rightarrow c - a + \frac{b(\sqrt{5} - 1)}{2} = a \Rightarrow 2a - c = \frac{b(\sqrt{5} - 1)}{2} \Rightarrow \frac{b}{2a - c} = \frac{\sqrt{5} + 1}{2}.$$

## 4. Các bài toán vận dụng

**Bài 1.** *Cho tam giác $ABC$ có góc $\widehat{A} = 75^\circ$. Chứng minh:*
$$a^2 = b^2 + c^2 - bc \cdot \frac{\sqrt{6} - \sqrt{2} }{2}.$$

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/543/figures/fig-01-8.svg' | relative_url }}" alt="Tam giác ABC có góc A = 75 độ và các điểm D, H, E">
</figure>

Trên cạnh $BC$ lấy điểm $D$ sao cho $\widehat{BAD} = 30^\circ$. Qua $C$ kẻ đường thẳng vuông góc với $AD$ cắt $AD$ tại $H$ và $AB$ tại $E$ và đặt $BE = m, EH = n$.

Ta có tam giác $HAC$ vuông cân nên $AH = \dfrac{b}{\sqrt{2} }$.

Tam giác $EAH$ có góc $\widehat{A} = 30^\circ$ do đó:
$$EH = \frac{EA}{2};\quad EH = \frac{AH}{\sqrt{3} } \text{ hay } n = \frac{c + m}{2} = \frac{b}{\sqrt{6} } \Rightarrow n = \frac{b}{\sqrt{6} };\quad m = \frac{2b}{\sqrt{6} } - c.$$

Tam giác $EBC$ có góc $\widehat{E} = 60^\circ$ nên:
$$a^2 = m^2 + \left(n + \frac{b}{\sqrt{2} }\right)^2 - m\left(n + \frac{b}{\sqrt{2} }\right).$$

Thay $m, n$ vào ta có:
$$a^2 = \left(\frac{2b}{\sqrt{6} } - c\right)^2 + \left(\frac{b}{\sqrt{6} } + \frac{b}{\sqrt{2} }\right)^2 - \left(\frac{2b}{\sqrt{6} } - c\right)\left(\frac{b}{\sqrt{6} } + \frac{b}{\sqrt{2} }\right).$$

Khai triển và rút gọn ta được:
$$a^2 = b^2 + c^2 - bc \cdot \frac{\sqrt{6} - \sqrt{2} }{2}.$$

**Bài 2.** *Cho tam giác $ABC$ nhọn có $BC = a$, góc $\widehat{A} = 60^\circ$, $O$ là điểm Torricelli của tam giác $ABC$. Đặt $OA = m, OB = n, OC = p$. Chứng minh:*
$$a^2 = m^2 + n^2 + p^2.$$

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/543/figures/fig-01-9.svg' | relative_url }}" alt="Tam giác nhọn ABC góc A = 60 độ và điểm Torricelli O">
</figure>

Hai tam giác $OAB$ và $OCA$ có:
$$\widehat{OAB} + \widehat{OAC} = 60^\circ;\quad \widehat{OCA} + \widehat{OAC} = 60^\circ \Rightarrow \widehat{OAB} = \widehat{OCA};$$
$$\widehat{AOB} = \widehat{COA} = 120^\circ \Rightarrow \triangle OAB \sim \triangle OCA \text{ (g.g)} \Rightarrow \frac{OA}{OC} = \frac{OB}{OA} \Rightarrow m^2 = np.$$

Tam giác $OBC$ có $\widehat{O} = 120^\circ$ nên:
$$a^2 = n^2 + p^2 + np.$$

Vậy $a^2 = m^2 + n^2 + p^2$.

## 5. Bài tập tự luyện

**Bài 1.** Cho tam giác $ABC$ có $BC = a, AC = b, AB = c$. Chứng minh rằng:
- a) Nếu $\widehat{A} = 45^\circ$ thì $a^2 = b^2 + c^2 - bc\sqrt{2}$.
- b) Nếu $\widehat{A} = 150^\circ$ thì $a^2 = b^2 + c^2 + bc\sqrt{3}$.

**Bài 2.** Cho tam giác $ABC$ cân tại $A$ có $BC = a, AB = AC = b$. Chứng minh rằng:
- a) Nếu $\widehat{A} = 20^\circ$ thì $a^3 + b^3 = 3ab^2$.
- b) Nếu $\widehat{A} = 80^\circ$ thì $a^3 + b^3\sqrt{3} = 3ab^2$.
- c) Nếu $\widehat{A} = 108^\circ$ thì $a^2 - b^2 = ab$.

**Bài 3.** Cho tam giác $ABC$ có $BC = a, AC = b, AB = c$. Chứng minh rằng:
- a) Nếu $\widehat{A} = 45^\circ, \widehat{B} = 60^\circ, \widehat{C} = 75^\circ$ thì $2c - a = b\sqrt{2}$.
- b) Nếu $\widehat{A} = 50^\circ, \widehat{B} = 60^\circ, \widehat{C} = 70^\circ$ thì $(c^2 - a^2)(c^2 - 2ca) = (b^2 - c^2)(2c - a)^2$.

Còn rất nhiều các trường hợp các góc của tam giác liên quan với các nội dung bài viết. Qua bài viết này, hy vọng các bạn học sinh sẽ tìm thêm được các hệ thức mới!
