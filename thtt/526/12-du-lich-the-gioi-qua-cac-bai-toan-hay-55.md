---
layout: thtt_article
title: "Du lịch thế giới qua các bài toán hay (Bài toán 55 & Đề nghị Bài toán 57)"
slug: "12-du-lich-the-gioi-qua-cac-bai-toan-hay-55"
section: "Du lịch thế giới qua các bài toán hay"
author: "Như Hoàng, Khánh Hữu"
issue: 526
month: 4
year: 2021
magazine_pages: "46"
pages: "46"
lang: vi
permalink: /thtt/526/12-du-lich-the-gioi-qua-cac-bai-toan-hay-55/
---

<figure class="thtt-fig thtt-sec-banner">
  <img src="{{ '/public/thtt/526/photos/sec-du-lich.webp' | relative_url }}" alt="Du lịch thế giới qua các bài toán hay">
</figure>

## Bài toán 55

**Đề bài.** Cho tam giác $ABC$ có $AB = 3,\ BC = 5,\ AC = 7$ và $AD, CE$ là các đường phân giác trong cắt nhau tại $P$. Tính độ dài $AP$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/526/figures/fig-12-1.svg' | relative_url }}" alt="Hình vẽ bài toán 55">
  <figcaption>Hình vẽ minh họa Bài toán 55.</figcaption>
</figure>

### Cách 1 (Định lí côsin và bán kính đường tròn nội tiếp)

Theo định lí côsin:
$$\cos B = \frac{BA^2 + BC^2 - AC^2}{2BA \cdot BC} = \frac{3^2 + 5^2 - 7^2}{2 \cdot 3 \cdot 5} = -\frac{1}{2} \Rightarrow \widehat{ABC} = 120^\circ.$$
Vì $P$ là giao điểm các phân giác trong nên $P$ là tâm đường tròn nội tiếp $\triangle ABC$. Vẽ $PL \perp AB$ thì $PL = r$ và $\widehat{PBL} = 60^\circ$. Nửa chu vi tam giác là $p = \dfrac{3 + 5 + 7}{2} = \dfrac{15}{2}$, diện tích là:
$$S_{ABC} = \frac{1}{2}BA \cdot BC \cdot \sin 120^\circ = \frac{15\sqrt{3}}{4} = pr = \frac{15}{2}r \Rightarrow r = \frac{\sqrt{3}}{2}.$$
Trong tam giác vuông $BLP$: $BL = LP \cdot \cot 60^\circ = \dfrac{\sqrt{3}}{2} \cdot \dfrac{1}{\sqrt{3}} = \dfrac{1}{2}$, suy ra $AL = AB - BL = 3 - \dfrac{1}{2} = \dfrac{5}{2}$.
Áp dụng định lí Pythagore cho $\triangle ALP$:
$$AP^2 = AL^2 + LP^2 = \frac{25}{4} + \frac{3}{4} = 7 \Rightarrow AP = \sqrt{7}.$$

### Cách 2 (Tính chất đường phân giác và công thức độ dài phân giác)

Theo tính chất phân giác $AD$:
$$\frac{BD}{AB} = \frac{DC}{AC} = \frac{BD + DC}{AB + AC} = \frac{5}{10} = \frac{1}{2} \Rightarrow DC = \frac{7}{2},\quad BD = \frac{3}{2}.$$
Vì $CP$ là phân giác của $\triangle ACD$:
$$\frac{AP}{AC} = \frac{PD}{DC} = \frac{AD}{AC + DC} = \frac{AD}{\dfrac{21}{2}} \Rightarrow AP = \frac{AC \cdot AD}{\dfrac{21}{2}}.$$
Với $p = \dfrac{15}{2}$, độ dài phân giác $AD = l_a$ bằng:
$$AD = \frac{2bc}{b + c}\sqrt{\frac{p(p - a)}{bc}} = \frac{2 \cdot 7 \cdot 3}{7 + 3}\sqrt{\frac{\dfrac{15}{2}\left(\dfrac{15}{2} - 5\right)}{3 \cdot 7}} = \frac{3\sqrt{7}}{2}.$$
Do đó $AP = \dfrac{\dfrac{3\sqrt{7}}{2} \cdot 7}{\dfrac{21}{2}} = \sqrt{7}$.

*Nhận xét (Như Hoàng):* Tòa soạn chúc mừng các bạn học sinh đến từ Hải Phòng, Hưng Yên, Thừa Thiên Huế, Hà Nội, Bến Tre và Quảng Bình đã gửi lời giải đúng.

---

## Bài tập đề nghị: Bài toán 57

*(Gửi lời giải về Tòa soạn trước ngày 31-5-2021.)*

Với $t$ thuộc tập hợp các số thực thì giá trị lớn nhất của biểu thức $\dfrac{(2^t - 3t)t}{4^t}$ là bao nhiêu?

- **A.** $\dfrac{1}{16}$
- **B.** $\dfrac{1}{15}$
- **C.** $\dfrac{1}{12}$
- **D.** $\dfrac{1}{10}$
- **E.** $\dfrac{1}{9}$

*— Khánh Hữu (Hà Nội).*
