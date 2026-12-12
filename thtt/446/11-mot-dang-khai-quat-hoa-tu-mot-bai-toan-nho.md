---
layout: thtt_article
title: "Một dạng khái quát hóa từ một bài toán nhỏ"
slug: "11-mot-dang-khai-quat-hoa-tu-mot-bai-toan-nho"
section: "Bạn đọc tìm tòi"
author: "Nguyễn Đăng Phất (Hà Nội)"
issue: 446
month: "08"
year: 2014
magazine_pages: "28–29"
pages: "28–29"
lang: vi
permalink: /thtt/446/11-mot-dang-khai-quat-hoa-tu-mot-bai-toan-nho/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/446/photos/header-tim-toi.webp' | relative_url }}" alt="Bạn đọc tìm tòi">
</figure>

Bài viết đề xuất một dạng khái quát hóa của Bài T5/429 (tháng 3/2013) dành cho bậc THCS.

## Phát biểu bài toán

**Bài toán.** *Giả sử $ABC$ là một tam giác nhọn, nội tiếp đường tròn $(O)$ với $BC > CA > AB$. Trên $(O)$ lấy sáu điểm phân biệt $M, N, P, Q, R, S$ (khác $A, B, C$) sao cho:*

$$QB = BC = CR \tag{I}$$
$$SC = CA = AM \tag{II}$$
$$NA = AB = BP. \tag{III}$$

*Gọi $I_A, I_B, I_C$ lần lượt là tâm đường tròn nội tiếp các tam giác $APS, BNR$ và $CMQ$. Thế thì $\triangle I_A I_B I_C$ đồng dạng nghịch với $\triangle ABC$ (*).*

*(Kí hiệu đồng dạng thuận là cùng hướng, đồng dạng nghịch là ngược hướng. Về độ khó, bài toán khái quát này có tầm cỡ tương đương một bài hình học IMO.)*

## 1. Bổ đề

**Bổ đề.** *Gọi $T$ là một điểm bất kì trên $(O)$. Trên $(O)$ lấy ba điểm $A', B', C'$ sao cho các tam giác $ATA', BTB'$ và $CTC'$ lần lượt cân tại $A, B, C$ (có thể suy biến thành đoạn thẳng kể hai lần khi $T \in \{\overline{A}, \overline{B}, \overline{C}\}$, trong đó $\overline{A} = \mathcal{D}_O(A)$). Thế thì số đo các góc của tam giác $A'B'C'$ không phụ thuộc vào vị trí của điểm $T$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/446/figures/khai-quat-h1.svg' | relative_url }}" alt="Hình 1 - Bổ đề">
  <figcaption>Hình 1</figcaption>
</figure>

**Chứng minh.** Kí hiệu các góc của $\triangle ABC$ là $\widehat{A} = \alpha, \widehat{B} = \beta, \widehat{C} = \gamma$ ($0 < \gamma < \beta < \alpha < \frac{\pi}{2}$) và các góc của $\triangle A'B'C'$ là $\widehat{A'} = x, \widehat{B'} = y, \widehat{C'} = z$.

- Trong $\triangle A'B'C'$, ta có $x = \widehat{B'A'C'} = \dfrac{1}{2}\widehat{B'OC'} = \dfrac{1}{2}(\overrightarrow{OB'}, \overrightarrow{OC'}) \pmod{\pi}$ (1).
- Theo cách dựng, $B'$ đối xứng với $T$ qua đường kính $b = (B\overline{B})$ và $T$ đối xứng với $C'$ qua đường kính $c = (C\overline{C})$. Do đó $C'$ là ảnh của $B'$ qua tích hai phép đối xứng trục $\mathcal{D}_c \circ \mathcal{D}_b$, tức phép quay $Q(O, \varphi)$ với góc quay $\varphi = 2(b, c)$, trong đó:

$$(b, c) = \pi - \widehat{BOC} = \pi - 2\widehat{BAC} = \beta + \gamma - \alpha. \tag{2}$$

Phép quay $Q(O, \varphi)$ biến $\overrightarrow{OB'} \mapsto \overrightarrow{OC'}$, nên $(\overrightarrow{OB'}, \overrightarrow{OC'}) = \varphi = 2x \pmod{2\pi}$. Đối chiếu (1) và (2) suy ra:

$$x = \beta + \gamma - \alpha, \qquad y = \gamma + \alpha - \beta, \qquad z = \alpha + \beta - \gamma. \tag{3}$$

Ta nói $\triangle \mathcal{T}(A'B'C')$ sinh bởi $T \in (O)$ *gắn kết đối ngẫu* với $\triangle ABC$. Khi $T$ chạy trên $(O)$, mọi tam giác $\mathcal{T}$ như vậy đều bằng nhau thuận (cùng hướng) và nghịch hướng với $\triangle ABC$ (vì cùng nội tiếp $(O)$ và đồng dạng nhau).

## 2. Áp dụng bổ đề vào bài toán ban đầu

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/446/figures/khai-quat-h2.svg' | relative_url }}" alt="Hình 2 - Áp dụng bổ đề">
  <figcaption>Hình 2</figcaption>
</figure>

Hệ thống điều kiện (I), (II), (III) chính là trường hợp chọn $T$ lần lượt trùng với ba đỉnh $A, B, C$ của $\triangle ABC$. Khi đó ba tam giác gắn kết đối ngẫu tương ứng là ba tam giác bằng nhau thuận:

$$\triangle APS = \triangle NBR = \triangle MQC \quad (=\mathcal{T}_i, \; i = 1, 2, 3). \tag{4}$$

## 3. Chứng minh mệnh đề (*)

- a) Ba tam giác $APS, NBR, MQC$ bằng nhau thuận và cùng nội tiếp $(O)$, nên đôi một là ảnh của nhau qua các phép quay quanh tâm $O$.
- b) Từ $AN = BP$ (điều kiện III), phép quay $Q_1\big(O, \varphi_1 = (\overrightarrow{OA}, \overrightarrow{ON})\big)$ biến $A \mapsto N, P \mapsto B, S \mapsto R$, do đó biến $\triangle APS \to \triangle NBR$ và $I_A \mapsto I_B$.
- c) Phép quay $Q_2\big(O, \varphi_2 = (\overrightarrow{ON}, \overrightarrow{OM})\big)$ biến $N \mapsto M, B \mapsto Q, R \mapsto C$, suy ra $I_B \mapsto I_C$.
- d) Phép quay $Q_3\big(O, \varphi_3 = (\overrightarrow{OM}, \overrightarrow{OA})\big)$ biến $M \mapsto A, Q \mapsto P, C \mapsto S$, suy ra $I_C \mapsto I_A$.
- e) Tích ba phép quay $Q_3 \circ Q_2 \circ Q_1 = Q(O, 2\pi)$ đưa $\triangle APS$ về chính nó và $I_A \mapsto I_B \mapsto I_C \mapsto I_A$.
- f) Từ $NA = AB = BP$ suy ra $(OA, ON) \equiv (OB, OA) \pmod{\pi}$ (i); tương tự $(ON, OM) \equiv (OC, OB) \pmod{\pi}$ (ii) và $(OM, OA) \equiv (OA, OC) \pmod{\pi}$ (iii).
- g) Các phép quay $Q_1, Q_2, Q_3$ bảo toàn khoảng cách tới $O$, nên $OI_A = OI_B = OI_C = \rho$ (bán kính đường tròn ngoại tiếp $\triangle I_A I_B I_C$) và:

$$\begin{cases} (OI_A, OI_B) \equiv (OB, OA) \pmod{\pi} & (\text{i'}) \\ (OI_B, OI_C) \equiv (OC, OB) \pmod{\pi} & (\text{ii'}) \\ (OI_C, OI_A) \equiv (OA, OC) \pmod{\pi}. & (\text{iii'}) \end{cases}$$

- h) Từ (i'), (ii'), (iii') suy ra $\triangle I_A I_B I_C$ đồng dạng nghịch với $\triangle ABC$ (đpcm). $\square$
