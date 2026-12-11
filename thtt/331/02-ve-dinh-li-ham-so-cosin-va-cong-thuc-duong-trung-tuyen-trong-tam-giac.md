---
layout: thtt_article
title: "Về định lí hàm số côsin và công thức đường trung tuyến trong tam giác"
slug: "02-ve-dinh-li-ham-so-cosin-va-cong-thuc-duong-trung-tuyen-trong-tam-giac"
section: "Dành cho Trung học cơ sở"
author: "Cao Ngọc Toản (GV THPT Tam Giang, Thừa Thiên – Huế)"
issue: 331
month: "01"
year: 2005
magazine_pages: "5–6"
pages: "5–6"
lang: vi
permalink: /thtt/331/02-ve-dinh-li-ham-so-cosin-va-cong-thuc-duong-trung-tuyen-trong-tam-giac/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/331/photos/banner-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho Trung học cơ sở">
</figure>

Định lí về hàm số côsin và công thức đường trung tuyến trong tam giác được đưa vào sách giáo khoa lớp 10 nhưng việc chứng minh nhờ vào công cụ vectơ. Tuy nhiên những công thức này có thể chứng minh được chỉ bằng kiến thức THCS nhờ phương pháp tổng hợp, có sử dụng định lí Pi-ta-go.

Cho tam giác $ABC$ với độ dài ba cạnh là $BC = a, CA = b, AB = c$. Gọi $M, N, P$ lần lượt là trung điểm của $BC, CA, AB$ và đặt $AM = m_a, BN = m_b, CP = m_c$.

Trước hết ta xét tam giác $ABC$ với hai góc nhọn, chẳng hạn các góc $B, C$ đều nhọn. Gọi $H$ là chân đường cao kẻ từ $A$ (h. 1).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/331/figures/thcs-hinh-1.svg' | relative_url }}" alt="Hình 1 — Tam giác ABC với đường cao AH và trung tuyến AM">
  <figcaption>Hình 1</figcaption>
</figure>

Áp dụng ĐL Pi-ta-go trong $\triangle ACH$ có $AH^2 + CH^2 = AC^2$ và trong $\triangle ABH$ có $AH^2 + BH^2 = AB^2$. Trừ theo từng vế hai đẳng thức trên được:

$$CH^2 - BH^2 = AC^2 - AB^2$$
$$\Rightarrow (BC - BH)^2 - BH^2 = AC^2 - AB^2$$
$$\Rightarrow BC^2 - 2BC \cdot BH = AC^2 - AB^2$$

hay $a^2 - 2a \cdot BH = b^2 - c^2 \Rightarrow BH = \dfrac{a^2 + c^2 - b^2}{2a}$ (1).

Trong $\triangle ABH$ có $\cos B = \dfrac{BH}{AB}$. Từ đó và (1) suy ra

$$\cos B = \frac{a^2 + c^2 - b^2}{2ac}$$

hay

$$b^2 = a^2 + c^2 - 2ac\cos B \qquad (2)$$

Tráo đổi kí hiệu điểm $B$ với điểm $C$ (h. 1) từ công thức (2) ta có

$$c^2 = a^2 + b^2 - 2ab\cos C \qquad (3)$$

Giả sử $AB < AC$ thì $BH < BM$ nên

$$HM = BM - BH = \frac{a}{2} - \frac{a^2 + c^2 - b^2}{2a} = \frac{b^2 - c^2}{2a}$$

*(Ghi chú: trong bản in ghi $\frac{c^2 - b^2}{2a}$, khi bình phương vẫn cho kết quả như nhau.)*

Từ đó

$$m_a^2 = AM^2 = AH^2 + HM^2 = AB^2 - BH^2 + HM^2$$
$$= c^2 - \left(\frac{a^2 + c^2 - b^2}{2a}\right)^2 + \left(\frac{c^2 - b^2}{2a}\right)^2 = c^2 - \frac{a^4 + 2a^2(c^2 - b^2)}{4a^2}$$
$$\Rightarrow m_a^2 = \frac{b^2 + c^2}{2} - \frac{a^2}{4} \qquad (4)$$

Nếu $AB > AC$ tráo đổi kí hiệu điểm $B$ với điểm $C$ (h. 1) thì trong công thức (4) chỉ đổi $b$ với $c$ nên ta vẫn có công thức (4).

Nếu $AB = AC$ thì $H$ trùng với $M$ và lúc đó $m_a^2 = b^2 - \dfrac{a^2}{4}$ nghĩa là công thức (4) vẫn đúng.

Bây giờ ta xét các trường hợp tam giác có góc $A$ nhọn hoặc tù hoặc vuông.

### 1) Tam giác $ABC$ có ba góc nhọn

Tam giác $ABC$ có góc $B, C$ đều nhọn nên đã có các công thức (2), (3), (4). Nếu góc $A$ nhọn thì áp dụng kết quả chứng minh trên đối với tam giác có các góc $A, C$ nhọn ta có công thức $m_b$ và $a$, với tam giác có các góc $A, B$ nhọn ta có công thức $m_c$. Như vậy với $\triangle ABC$ có ba góc nhọn có các công thức sau:

$$b^2 = a^2 + c^2 - 2ac\cos B \qquad (2)$$
$$c^2 = a^2 + b^2 - 2ab\cos C \qquad (3)$$
$$a^2 = b^2 + c^2 - 2bc\cos A \qquad (5)$$
$$m_a^2 = \frac{b^2 + c^2}{2} - \frac{a^2}{4} \qquad (4)$$
$$m_b^2 = \frac{a^2 + c^2}{2} - \frac{b^2}{4} \qquad (6)$$
$$m_c^2 = \frac{a^2 + b^2}{2} - \frac{c^2}{4} \qquad (7)$$

### 2) Tam giác $ABC$ có góc $A$ tù

Khi $\triangle ABC$ có góc $A$ tù thì các góc $B, C$ đều nhọn nên vẫn có các công thức (2), (3), (4). Ta chỉ cần xét thêm công thức của $a, m_b, m_c$. Gọi $BK$ là đường cao của $\triangle ABC$ (h. 2).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/331/figures/thcs-hinh-2.svg' | relative_url }}" alt="Hình 2 — Tam giác ABC có góc A tù, đường cao BK và trung tuyến BN">
  <figcaption>Hình 2</figcaption>
</figure>

Áp dụng ĐL Pi-ta-go trong $\triangle BCK$ có $BK^2 + CK^2 = BC^2$ và trong $\triangle BAK$ có $BK^2 + AK^2 = AB^2$. Trừ theo từng vế hai đẳng thức trên được:

$$CK^2 - AK^2 = BC^2 - AB^2$$
$$\Rightarrow (AC + AK)^2 - AK^2 = BC^2 - AB^2$$
$$\Rightarrow AC^2 + 2AC \cdot AK = BC^2 - AB^2$$

hay $b^2 + 2b \cdot AK = a^2 - c^2 \Rightarrow AK = \dfrac{a^2 - b^2 - c^2}{2b}$ (8).

Xét $\triangle ABK$ có $\cos(180^\circ - A) = \dfrac{AK}{AB}$. Từ đó và (8) suy ra

$$\cos(180^\circ - A) = \frac{a^2 - b^2 - c^2}{2bc}$$

hay

$$a^2 = b^2 + c^2 + 2bc\cos(180^\circ - A) \qquad (9)$$

Tính $m_b^2 = BN^2 = BK^2 + KN^2 = AB^2 - AK^2 + (AK + AN)^2 = AB^2 + AN^2 + 2AN \cdot AK$

hay

$$m_b^2 = c^2 + \frac{b^2}{4} + \frac{a^2 - b^2 - c^2}{2} = \frac{a^2 + c^2}{2} - \frac{b^2}{4}$$

Ta thấy lại công thức (6).

Tráo đổi kí hiệu điểm $B$ với điểm $C$ trên hình 2 từ công thức $m_b^2$ trên ta thấy lại công thức (7) đối với $m_c^2$. Như vậy với *tam giác $ABC$ có góc $A$ tù* ta vẫn có các công thức đường trung tuyến (4), (6), (7), còn với các cạnh thì có công thức:

$$b^2 = a^2 + c^2 - 2ac\cos B \qquad (2)$$
$$c^2 = a^2 + b^2 - 2ab\cos C \qquad (3)$$
$$a^2 = b^2 + c^2 + 2bc\cos(180^\circ - A) \qquad (9)$$

### 3) Tam giác $ABC$ có góc $A$ vuông

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/331/figures/thcs-hinh-3.svg' | relative_url }}" alt="Hình 3 — Tam giác ABC vuông tại A và ba đường trung tuyến AM, BN, CP">
  <figcaption>Hình 3</figcaption>
</figure>

Khi góc $A$ vuông (h. 3) thì theo ĐL Pi-ta-go có $a^2 = b^2 + c^2$ (10) còn các góc $B, C$ đều nhọn nên các công thức (2), (3), (4) vẫn đúng. Công thức (4) lúc đó trở thành:

$$m_a^2 = \frac{b^2 + c^2}{2} - \frac{a^2}{4} = \frac{a^2}{2} - \frac{a^2}{4} = \frac{a^2}{4} \Rightarrow m_a = \frac{a}{2} \qquad (11)$$

Ta có $m_b^2 = BN^2 = AB^2 + AN^2 \Rightarrow m_b^2 = c^2 + \dfrac{b^2}{4}$ (12).

Tráo đổi kí hiệu điểm $B$ với điểm $C$ và điểm $N$ với điểm $P$ trên hình 3 từ công thức $m_b^2$ trên ta có

$$m_c^2 = b^2 + \frac{c^2}{4} \qquad (13)$$

Chú ý rằng với điều kiện $a^2 = b^2 + c^2$ thì $(11) \Leftrightarrow (4)$, $(12) \Leftrightarrow (6)$ và $(13) \Leftrightarrow (7)$.

Như vậy với *tam giác $ABC$ có góc $A$ vuông* ta có các công thức:

$$b^2 = a^2 + c^2 - 2ac\cos B \qquad (2)$$
$$c^2 = a^2 + b^2 - 2ab\cos C \qquad (3)$$
$$a^2 = b^2 + c^2 \qquad (10)$$
$$m_a = \frac{a}{2} \qquad (11)$$
$$m_b^2 = c^2 + \frac{b^2}{4} \qquad (12)$$
$$m_c^2 = b^2 + \frac{c^2}{4} \qquad (13)$$

Sử dụng các công thức trên ta có thể giải được nhiều bài toán về hệ thức lượng trong tam giác bằng kiến thức THCS.
