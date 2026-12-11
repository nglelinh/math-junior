---
layout: thtt_article
title: "Khai thác các phương pháp để giải một bài toán hình học"
slug: "09-khai-thac-cac-phuong-phap-de-giai-mot-bai-toan-hinh-hoc"
section: "Diễn đàn dạy và học toán"
author: "Đào Tam (ĐHSP Vinh, Nghệ An)"
issue: 258
month: "12"
year: 1998
magazine_pages: "19–20"
pages: "19–20"
lang: vi
permalink: /thtt/258/09-khai-thac-cac-phuong-phap-de-giai-mot-bai-toan-hinh-hoc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/258/photos/banner-dien-dan.webp' | relative_url }}" alt="Chuyên mục Diễn đàn dạy và học toán">
</figure>

Một trong những nguyên nhân học sinh không nắm vững các kiến thức hình học hiện nay, liên quan đến phương pháp luận của toán học là do hình học được đại số hóa ở mức độ cao. Nhiều học sinh có thể nhớ các biểu thức hình thức trong hình học giải tích nhưng không giải thích được ý nghĩa hình học – bản chất của nó, từ đó dẫn tới vận dụng máy móc hoặc không biết vận dụng trong các tình huống cụ thể.

Từ nguyên nhân nói trên, để nâng cao hiệu quả dạy học hình học ở trường PTTH, theo chúng tôi, cần quan tâm rèn luyện kĩ năng cho học sinh chuyển đổi ngôn ngữ từ phương pháp tổng hợp sang ngôn ngữ véctơ, tọa độ khi giải các bài toán hình học và ngược lại.

## Ví dụ minh họa

**Bài toán.** Cho tứ diện $OABC$ có góc tam diện đỉnh $O$ là góc tam diện vuông, $OA = OB = OC = 1$. Gọi $M, N$ lần lượt là các trung điểm các cạnh $AB, OA$. Tính khoảng cách giữa hai đường thẳng $OM$ và $CN$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/258/figures/fig-09-tu-dien-oabc.svg' | relative_url }}" alt="Hình vẽ tứ diện vuông OABC với trung điểm M của AB, N của OA, đoạn vuông góc chung EF và mặt phẳng song song (CKI)">
  <figcaption>Tứ diện vuông $OABC$ với các yếu tố dựng hình phụ.</figcaption>
</figure>

### 1) Bằng phương pháp tổng hợp

Có thể giải bài toán trên theo các cách sau:

a) Dựng đường vuông góc chung $EF$ của $OM$ và $CN$. Tính $EF$;

b) Khoảng cách cần tìm bằng khoảng cách từ một điểm bất kì trên đường thẳng $OM$ (ví dụ $O$) đến mặt phẳng $(\alpha) \parallel OM$ và chứa $CN$; $(\alpha)$ chính là mặt phẳng $(CKI)$, trong đó $OK \parallel AB$ và $KI \parallel OM$. Khi đó $OKIM$ là hình chữ nhật và dễ dàng chứng minh nếu $OH \perp CK$ thì $OH \perp \text{mp}(CKI)$.

Tính $OH$ từ tam giác vuông $COK$, có $OK = \dfrac{\sqrt{2}}{4}$ và $OC = 1$. Sử dụng công thức diện tích suy ra $OH = \dfrac{1}{3}$.

d) Xem khoảng cách cần tìm là đường cao của hình hộp có hai đáy lần lượt thuộc hai mặt phẳng song song chứa $OM$ và $CN$.

### 2) Giải bài toán trên theo phương pháp véctơ

**Cách 1 (dịch từ cách giải a của phương pháp tổng hợp):**

- $EF$ là đường vuông góc chung khi và chỉ khi:
  $$\begin{cases}
  \overrightarrow{OE} = x\,\overrightarrow{OM}, \\
  \overrightarrow{CF} = y\,\overrightarrow{CN}, \\
  \overrightarrow{EF} \cdot \overrightarrow{OM} = 0, \\
  \overrightarrow{EF} \cdot \overrightarrow{CN} = 0.
  \end{cases}$$

- Biểu diễn $\overrightarrow{OM}, \overrightarrow{CN}, \overrightarrow{EF}$ qua các véctơ cơ sở $\overrightarrow{OA} = \vec{a}$, $\overrightarrow{OB} = \vec{b}$, $\overrightarrow{OC} = \vec{c}$:
  $$\begin{aligned}
  \overrightarrow{EF} &= \overrightarrow{EO} + \overrightarrow{OC} + \overrightarrow{CF} = \overrightarrow{OC} + \overrightarrow{CF} - \overrightarrow{OE} \\
  &= \vec{c} + y\,\overrightarrow{CN} - x\,\overrightarrow{OM} \\
  &= \vec{c} - \frac{x}{2}(\vec{a} + \vec{b}) + y\left(\frac{1}{2}\vec{a} - \vec{c}\right) \\
  &= \frac{1}{2}(y - x)\vec{a} - \frac{1}{2}x\vec{b} + (1 - y)\vec{c}.
  \end{aligned}$$

- Tính $EF$ theo công thức $EF = \sqrt{\overrightarrow{EF}^2}$. Ta có:
  $$\overrightarrow{EF}^2 = \frac{1}{4}(y - x)^2 + \frac{1}{4}x^2 + (1 - y)^2. \quad (1)$$
  $$\overrightarrow{EF} \cdot \overrightarrow{OM} = 0 \Leftrightarrow \frac{1}{4}(y - x) - \frac{1}{4}x = 0 \Leftrightarrow -2x + y = 0. \quad (2)$$
  $$\overrightarrow{EF} \cdot \overrightarrow{CN} = 0 \Leftrightarrow \frac{1}{4}(y - x) + y - 1 = 0 \Leftrightarrow 5y - x - 4 = 0. \quad (3)$$

Từ các phương trình $(1)$, $(2)$, $(3)$ suy ra $EF = \dfrac{1}{3}$.

**Cách 2 (tương ứng với cách giải b của phương pháp tổng hợp):**

Mặt phẳng chứa $CN$ và song song với $OM$ có các véctơ chỉ phương là $\overrightarrow{CK}, \overrightarrow{CN}$.

- $OH$ là khoảng cách từ $O$ đến mặt phẳng $(CKN)$ khi và chỉ khi:
  $$\begin{cases}
  \overrightarrow{OH} \cdot \overrightarrow{CK} = 0, & (1) \\
  \overrightarrow{CN} \cdot \overrightarrow{OH} = 0, & (2) \\
  \overrightarrow{CH} = x\,\overrightarrow{CK} + y\,\overrightarrow{CN}. & (3)
  \end{cases}$$

- Biểu thị $\overrightarrow{OH}$ qua ba véctơ $\vec{a}, \vec{b}, \vec{c}$:
  $$\overrightarrow{OH} = \overrightarrow{OC} + \overrightarrow{CH} = \vec{c} + x\,\overrightarrow{CK} + y\,\overrightarrow{CN} = \left(\frac{1}{2}y + \frac{1}{4}x\right)\vec{a} - \frac{1}{4}x\vec{b} + (1 - x - y)\vec{c}.$$

- Tính $OH$ theo công thức $OH = \sqrt{\overrightarrow{OH}^2}$, ta có:
  $$\overrightarrow{OH}^2 = \left(\frac{1}{2}y + \frac{1}{4}x\right)^2 + \frac{1}{16}x^2 + (1 - x - y)^2. \quad (4)$$
  Từ các điều kiện $(1)$, $(2)$, suy ra:
  $$\begin{cases}
  x + y - \dfrac{8}{9} = 0, & (5) \\
  x + \dfrac{10}{9}y - \dfrac{8}{9} = 0. & (6)
  \end{cases}$$
  Từ các phương trình $(4)$, $(5)$, $(6)$ suy ra $\overrightarrow{OH}^2 = \dfrac{12^2}{36^2}$ hay $OH = \dfrac{1}{3}$.

### 3) Giải bằng phương pháp tọa độ

Chọn hệ trục tọa độ sao cho $O(0, 0, 0)$; $A(1, 0, 0)$; $B(0, 1, 0)$; $C(0, 0, 1)$. Khi đó véctơ chỉ phương của đường thẳng $OM$ là $\vec{u} = \left(\dfrac{1}{2}, \dfrac{1}{2}, 0\right)$. Véctơ chỉ phương của đường thẳng $CN$ là $\vec{v} = \left(\dfrac{1}{2}, 0, -1\right)$.

Véctơ nối hai điểm của hai đường thẳng trên là $\overrightarrow{OC} = (0, 0, 1)$, khi đó khoảng cách $d$ cần tìm được tính:
$$d^2 = \frac{\begin{vmatrix} 0 & 0 & 1 \\ 1/2 & 1/2 & 0 \\ 1/2 & 0 & -1 \end{vmatrix}^2}{\begin{vmatrix} 1/2 & 0 \\ 0 & -1 \end{vmatrix}^2 + \begin{vmatrix} 0 & 1/2 \\ -1 & 1/2 \end{vmatrix}^2 + \begin{vmatrix} 1/2 & 1/2 \\ 1/2 & 0 \end{vmatrix}^2}$$
$$d = \frac{1/4}{\sqrt{1/4 + 1/4 + 1/16}} = \frac{1}{3}.$$

Công thức tính khoảng cách nói trên ứng với cách giải thể tích của phương pháp tổng hợp. Các phương pháp còn lại có thể dịch sang ngôn ngữ tọa độ và giải tương ứng theo quy trình sử dụng tọa độ.

## Các bài tập ứng dụng

1. Cho hình lập phương có cạnh bằng $a$. Tính khoảng cách giữa hai đường chéo của hai mặt bên kề nhau mà chúng chéo nhau.
2. Cho hình hộp chữ nhật $ABCDA_1B_1C_1D_1$ có các kích thước $AB = 15$; $AD = 10$; $AA_1 = 20$. Tính khoảng cách giữa hai đường thẳng $AD$ và $BD_1$.
3. Cho lăng trụ tam giác đều $ABCA_1B_1C_1$ có các cạnh bên bằng cạnh đáy và bằng $a$. Tính khoảng cách giữa hai đường chéo $A_1B$ và $B_1C$.
