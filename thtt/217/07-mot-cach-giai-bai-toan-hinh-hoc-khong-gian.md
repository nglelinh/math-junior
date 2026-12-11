---
layout: thtt_article
title: "Một cách giải bài toán Hình học không gian"
slug: "07-mot-cach-giai-bai-toan-hinh-hoc-khong-gian"
section: "Phương pháp giải toán"
author: "Cao Quân (TP Hồ Chí Minh)"
issue: 217
month: "7"
year: 1995
magazine_pages: "15"
pages: "15"
lang: vi
permalink: /thtt/217/07-mot-cach-giai-bai-toan-hinh-hoc-khong-gian/
---

Trong hình học không gian, thường phải xét giao của hai đường thẳng (mặt phẳng); trong trường hợp giao đó là rỗng, ta có hai đường thẳng (mặt phẳng) song song. Do đó những hiểu biết đơn giản về tập hợp (lớp 10), có thể giúp trình bày khá ngắn gọn lời giải một số bài toán hình học không gian.

Ta sẽ sử dụng tính chất giao hoán và kết hợp của phép giao hai tập hợp dưới dạng như sau:

Cho $\alpha, \beta, \gamma, \psi, \pi$ và $\theta$ là các tập hợp khác rỗng. Nếu ta có:

$$\pi = \alpha \cap \beta \quad \text{và} \quad \theta = \gamma \cap \psi$$

thì ta có:

$$\pi \cap \theta = (\alpha \cap \gamma) \cap (\beta \cap \psi).$$

Sử dụng tính chất này, ta giải bài toán sau đây:

### Bài toán

Cho hình tứ diện $ABCD$. Một mặt phẳng cắt các cạnh $CA, CB, DB, DA$ của tứ diện lần lượt tại $M, N, P, Q$ (các giao điểm này không trùng với bất cứ đỉnh nào của tứ diện).

a) Tìm điều kiện (cần và đủ) để $MNPQ$ là hình thang.

b) Tìm điều kiện (cần và đủ) để $MNPQ$ là hình bình hành.

c) Gọi $I$ là giao điểm của $MQ$ và $NP$. Chứng minh rằng $C, D, I$ thẳng hàng. Gọi $J$ là giao điểm của $MN$ và $QP$. Chứng minh rằng $A, B, J$ thẳng hàng.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/217/figures/fig-09-hinh-hoc-khong-gian.svg' | relative_url }}" alt="Thiết diện MNPQ của tứ diện ABCD">
  <figcaption>Thiết diện $MNPQ$ của tứ diện $ABCD$</figcaption>
</figure>

### Lời giải

**a)** Ta có:

$$MQ = \text{mp}(MNPQ) \cap \text{mp}(ADC), \qquad PN = \text{mp}(MNPQ) \cap \text{mp}(CBD).$$

Sử dụng tính chất giao hoán và kết hợp của phép giao hai tập hợp đã nói ở trên, chú ý rằng $\text{mp}(MNPQ) \cap \text{mp}(MNPQ) = \text{mp}(MNPQ)$ và $\text{mp}(ADC) \cap \text{mp}(CBD) = CD$, ta có:

$$MQ \cap PN = \text{mp}(MNPQ) \cap CD \qquad (1)$$

Suy ra:

$$MQ \cap PN = \varnothing \iff \text{mp}(MNPQ) \cap CD = \varnothing,$$

tức là $MQ \parallel PN \iff \text{mp}(MNPQ) \parallel CD$.

Như vậy: $MNPQ$ là hình thang có hai đáy là $MQ$ và $NP$ khi và chỉ khi mặt phẳng $(MNPQ)$ song song với $CD$.

**b)** Tương tự, ta có:

$$MN \cap PQ = \text{mp}(MNPQ) \cap AB \qquad (2)$$

do đó $MN \parallel PQ \iff \text{mp}(MNPQ) \parallel AB$.

Suy ra: $MNPQ$ là hình bình hành khi và chỉ khi $(MNPQ)$ song song với hai cạnh đối $AB$ và $CD$ của tứ diện đã cho.

**c)** Nếu $MQ \cap NP = \{I\}$ thì từ (1) ta có được $\text{mp}(MNPQ) \cap CD = \{I\}$, nghĩa là ba điểm $C, D, I$ thẳng hàng.

Tương tự, từ (2) suy ra $A, B, J$ thẳng hàng.

*Ghi chú:* Trong lời giải câu a, ta có thể xét $\text{mp}(ADC) \cap \text{mp}(BDC) = CD$, $\text{mp}(MNPQ) \cap \text{mp}(MNPQ) = \text{mp}(MNPQ)$ và suy ra (1): $MQ \cap PN = \text{mp}(MNPQ) \cap CD$.

Các bạn có thể thấy rằng lời giải rất ngắn gọn, không đòi hỏi phải vận dụng một số định lí đã học trước đó về sự song song của đường thẳng và mặt phẳng.
