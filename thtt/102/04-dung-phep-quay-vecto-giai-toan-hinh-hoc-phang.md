---
layout: thtt_article
title: "Dùng phép quay vectơ để giải toán hình học phẳng"
slug: "04-dung-phep-quay-vecto-giai-toan-hinh-hoc-phang"
section: "Tìm hiểu sâu thêm toán học phổ thông"
author: "Quốc Trinh (Theo tài liệu của Д. И. Хан)"
issue: 102
month: "5–6"
year: 1978
magazine_pages: "10–13"
lang: vi
permalink: /thtt/102/04-dung-phep-quay-vecto-giai-toan-hinh-hoc-phang/
---

Trước đây, vài tác giả đã giới thiệu với các bạn một số vấn đề về vectơ và việc ứng dụng vectơ. Sau đây chúng tôi xin giới thiệu thêm việc dùng phép quay vectơ để giải toán hình học phẳng. Trước hết là nhắc lại vài định nghĩa và định lý sau:

## 1. Phép quay trong mặt phẳng

Cho điểm $O$ cố định, một góc $\alpha$ có hướng, không đổi. Phép biến hình $f$ biến mỗi điểm $M$ thành điểm $M'$ (ký hiệu $f(M) = M'$) sao cho

$$|OM| = |OM'| \qquad \text{và góc} \qquad (\overrightarrow{OM},\, \overrightarrow{OM'}) = \alpha$$

được gọi là **phép quay tâm $O$, góc quay $\alpha$**. Phép quay với góc quay sai khác một bội của $2\pi$ được xem là đồng nhất.

## 2. Vài tính chất

- Phép quay trong mặt phẳng bảo tồn độ dài các đoạn thẳng và độ lớn của các góc.
- Trong phép quay mỗi đường thẳng có hướng tạo với ảnh của nó một góc bằng góc quay.

## 3. Định lý

Trong phép quay với góc $\alpha$ có hướng và không đổi với tâm quay bất kỳ, vectơ $\vec{a}$ luôn luôn có ảnh bằng vectơ không đổi ($\vec{a}'$).

Nói cách khác, ảnh của vectơ $\vec{a}$ trong phép quay với góc quay $\alpha$ có hướng và không đổi luôn luôn bằng vectơ $\vec{a}'$, không phụ thuộc vào vị trí của tâm quay.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/102/figures/fig-04-h1.svg' | relative_url }}" alt="Hình 1: Ảnh của vectơ a qua hai phép quay cùng góc alpha với tâm O1 và O2">
  <figcaption>Hình 1</figcaption>
</figure>

*Chứng minh.* Cho trước vectơ $\vec{a}$ và góc quay $\alpha$ (hình 1). Với tâm quay $O_1$, ảnh của $\vec{a}$ là

$$f(\vec{a}) = \vec{a}' \qquad \text{và} \qquad (\vec{a}, \vec{a}') = \alpha.$$

Với tâm quay khác $O_2$ bất kỳ và với góc quay $\alpha$ thì

$$f'(\vec{a}) = \vec{a}'' \qquad \text{và} \qquad (\vec{a}, \vec{a}'') = \alpha.$$

Ngoài ra vì phép quay bảo tồn độ dài các đoạn thẳng nên $|\vec{a}| = |\vec{a}'| = |\vec{a}''|$. Vậy các vectơ $\vec{a}'$ và $\vec{a}''$ có cùng độ dài và cùng tạo với vectơ $\vec{a}$ góc $\alpha$ nên $\vec{a}' = \vec{a}''$.

Dùng phép quay vectơ ta có thể giải rất nhanh, gọn một số bài toán hình học phẳng. Sau đây, để biểu diễn $\overrightarrow{A'B'}$ là ảnh của $\overrightarrow{AB}$ trong phép quay, ta dùng ký hiệu $\overrightarrow{AB} \to \overrightarrow{A'B'}$.

## Các ví dụ áp dụng

### Ví dụ 1

Trên các cạnh của hình bình hành dựng ra phía ngoài hình bình hành ấy các hình vuông. Chứng minh rằng tâm các hình vuông này là các đỉnh của một hình vuông.

*Lời giải.* Theo hình 2 thì

$$\overrightarrow{O_1O_4} = \overrightarrow{O_1A} + \overrightarrow{AO_4}. \tag{1}$$

Quay các vectơ $\overrightarrow{O_1A},\; \overrightarrow{AO_4}$ theo góc $+90^\circ$. Ta có ảnh của $\overrightarrow{O_1A}$ là $\overrightarrow{O_1B}$ mà ta ký hiệu:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/102/figures/fig-04-h2.svg' | relative_url }}" alt="Hình 2 (Ví dụ 1): Tâm bốn hình vuông dựng trên các cạnh hình bình hành ABCD tạo thành hình vuông O1O2O3O4">
  <figcaption>Hình 2</figcaption>
</figure>

$$\left.\begin{aligned}
\overrightarrow{O_1A} &\to \overrightarrow{O_1B}, \\
\text{và tương tự}\qquad \overrightarrow{AO_4} &\to \overrightarrow{BO_2}.
\end{aligned}\right\} \tag{2}$$

Từ hình 2, ta lại có:

$$\overrightarrow{O_1B} + \overrightarrow{BO_2} = \overrightarrow{O_1O_2}. \tag{3}$$

Dựa vào (1), (2) và (3) thì $\overrightarrow{O_1O_2}$ chính là ảnh của $\overrightarrow{O_1O_4}$ trong phép quay góc $+90^\circ$ nên $\widehat{O_4O_1O_2} = 90^\circ$ và $|O_1O_2| = |O_1O_4|$.

Tương tự $\widehat{O_1O_2O_3} = 90^\circ$ và $|O_1O_2| = |O_2O_3|$.

Vậy $O_1O_2O_3O_4$ là hình vuông.

### Ví dụ 2

Trên các cạnh của tứ giác bất kỳ dựng ra phía ngoài tứ giác ấy các hình vuông. Chứng minh rằng tâm các hình vuông này là các đỉnh của một tứ giác mới có các đường chéo bằng nhau và vuông góc với nhau.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/102/figures/fig-04-h3.svg' | relative_url }}" alt="Hình 3 (Ví dụ 2): Định lý Van Aubel — O1O3 vuông góc và bằng O2O4">
  <figcaption>Hình 3</figcaption>
</figure>

*Lời giải (Hình 3).* Ta cần chứng minh rằng $\overrightarrow{O_1O_3}$ là ảnh của $\overrightarrow{O_2O_4}$ trong phép quay $+90^\circ$.

Thật vậy: $\overrightarrow{O_2O_4} = \overrightarrow{O_2M} + \overrightarrow{MN} + \overrightarrow{NO_4}$, hay là

$$\overrightarrow{O_2O_4} = \overrightarrow{O_2M} + \frac{1}{2}(\overrightarrow{BC} + \overrightarrow{AD}) + \overrightarrow{NO_4}. \tag{1}$$

Quay mỗi vectơ ở vế phải của đẳng thức (1) góc $+90^\circ$ thì:

$$\overrightarrow{O_2M} \to \overrightarrow{MB} = \frac{1}{2}\overrightarrow{AB}, \qquad \frac{1}{2}\overrightarrow{BC} \to \overrightarrow{QO_3}, \qquad \frac{1}{2}\overrightarrow{AD} \to \overrightarrow{O_1P}, \qquad \overrightarrow{NO_4} \to \frac{1}{2}\overrightarrow{DC},$$

và

$$\begin{aligned}
\overrightarrow{O_2O_4} &\to \frac{1}{2}\overrightarrow{AB} + \overrightarrow{QO_3} + \overrightarrow{O_1P} + \frac{1}{2}\overrightarrow{DC} \\
&= \overrightarrow{O_1P} + \frac{1}{2}(\overrightarrow{AB} + \overrightarrow{DC}) + \overrightarrow{QO_3} \\
&= \overrightarrow{O_1P} + \overrightarrow{PQ} + \overrightarrow{QO_3} = \overrightarrow{O_1O_3}.
\end{aligned}$$

Vậy $\overrightarrow{O_1O_3}$ là ảnh của $\overrightarrow{O_2O_4}$ trong phép quay $+90^\circ$.

Vậy góc $(O_2O_4, O_1O_3) = 90^\circ$ và $|O_1O_3| = |O_2O_4|$.

### Ví dụ 3

Trên các cạnh $AB$ và $BC$ của tam giác $ABC$ dựng ra phía ngoài tam giác ấy các hình vuông $ABDE$ và $BCKF$. Chứng minh rằng đoạn thẳng $DF$ bằng hai lần trung tuyến $BP$ của tam giác $ABC$ và vuông góc với trung tuyến ấy.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/102/figures/fig-04-h4.svg' | relative_url }}" alt="Hình 4 (Ví dụ 3): Đoạn DF vuông góc và bằng hai lần trung tuyến BP">
  <figcaption>Hình 4</figcaption>
</figure>

*Lời giải (Hình 4).* Trong tam giác $ABC$:

$$2\overrightarrow{BP} = \overrightarrow{BA} + \overrightarrow{BC}.$$

Quay các vectơ $\overrightarrow{BA},\; \overrightarrow{BC}$ góc $-90^\circ$ thì $\overrightarrow{BA} \to \overrightarrow{BD},\; \overrightarrow{BC} \to -\overrightarrow{BF}$, nên

$$2\overrightarrow{BP} \to (\overrightarrow{BD} - \overrightarrow{BF}) = \overrightarrow{FD}.$$

Vậy $2|BP| = |FD|$ và góc giữa $\overrightarrow{FD}$ và $\overrightarrow{BP}$ là $90^\circ$.

### Ví dụ 4

Trên các cạnh $AC$ và $BC$ của tam giác $ABC$ dựng ra ngoài tam giác ấy các tam giác đều $ACB_1$ và $BCA_1$. Hãy tính các góc trong tam giác $MA_1O$, trong đó $M$ là điểm giữa của cạnh $AB$, $O$ là tâm của tam giác $ACB_1$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/102/figures/fig-04-h5.svg' | relative_url }}" alt="Hình 5 (Ví dụ 4): Tam giác MA1O vuông tại M với các góc 60 độ và 30 độ">
  <figcaption>Hình 5</figcaption>
</figure>

*Lời giải (Hình 5).* Ta có $\overrightarrow{A_1O} = \overrightarrow{A_1C} + \overrightarrow{CO}$.

Quay các vectơ $\overrightarrow{A_1C},\; \overrightarrow{CO}$ góc $-60^\circ$ thì

$$\overrightarrow{A_1C} \to \overrightarrow{A_1B}, \qquad \overrightarrow{CO} \to \overrightarrow{OA}.$$

Ta dựng $\overrightarrow{BO_1}$ sao cho $\overrightarrow{BO_1} = \overrightarrow{OA}$.

Vậy trong phép quay góc $-60^\circ$ thì

$$\overrightarrow{A_1O} \to \overrightarrow{A_1B} + \overrightarrow{OA} \qquad \text{hay} \qquad \overrightarrow{A_1O} \to \overrightarrow{A_1B} + \overrightarrow{BO_1} = \overrightarrow{A_1O_1}.$$

Do đó tam giác $OA_1O_1$ là đều.

Vì $\overrightarrow{OA} = \overrightarrow{BO_1}$ nên $AOBO_1$ là hình bình hành. $M$, điểm giữa của $AB$, cũng là điểm giữa của đoạn thẳng $OO_1$.

Ta suy ra $\widehat{MOA_1} = 60^\circ,\; \widehat{OA_1M} = 30^\circ$ và $\widehat{OMA_1} = 90^\circ$.

### Ví dụ 5

Trên các cạnh $AC, BC$ của tam giác $ABC$, dựng ra ngoài tam giác ấy các hình vuông $ACDA_1$ và $BCEB_1$. Chứng minh rằng các đường thẳng $AB_1$ và $BA_1$ cắt nhau tại một điểm nằm trên đường vuông góc hạ từ $C$ xuống cạnh $AB$ của tam giác $ABC$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/102/figures/fig-04-h6.svg' | relative_url }}" alt="Hình 6 (Ví dụ 5): Các đường thẳng AB1, BA1 và đường cao CC1 đồng quy tại O">
  <figcaption>Hình 6</figcaption>
</figure>

*Lời giải (Hình 6).* Ta có

$$\overrightarrow{AB_1} = \overrightarrow{AB} + \overrightarrow{BB_1}. \tag{1}$$

Kéo dài đường cao $CC_1$ đoạn $CM$ bằng cạnh $AB$. Quay các vectơ $\overrightarrow{AB},\; \overrightarrow{BB_1}$ góc $+90^\circ$ thì

$$\overrightarrow{AB} \to \overrightarrow{MC}, \qquad \overrightarrow{BB_1} \to \overrightarrow{CB}$$

nên

$$\overrightarrow{AB_1} \to \overrightarrow{MC} + \overrightarrow{CB} = \overrightarrow{MB}.$$

Vì $\overrightarrow{MB}$ là ảnh của $\overrightarrow{AB_1}$ trong phép quay góc $+90^\circ$ nên $AB_1 \perp BM$.

Cũng tương tự, sẽ có $BA_1 \perp AM$.

Do đó $MC_1, AB_1, BA_1$ là các đường thẳng chứa các đường cao của tam giác $ABM$ nên cắt nhau tại một điểm (điểm đó nằm trên đường vuông góc hạ từ $C$ xuống cạnh $AB$).

Các bạn có thể dùng phép quay vectơ để giải các bài toán khác nữa.

*(Theo tài liệu của Д. И. ХАН)*
