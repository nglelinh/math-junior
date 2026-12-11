---
layout: thtt_article
title: "Một mẹo nhỏ để giải bài toán về diện tích ở lớp 8"
slug: "01-mot-meo-nho-de-giai-bai-toan-ve-dien-tich-o-lop-8"
section: "Dành cho các bạn Trung học cơ sở"
author: "Vũ Hữu Bình"
issue: 202
month: "4"
year: 1994
magazine_pages: "1"
pages: "1"
lang: vi
permalink: /thtt/202/01-mot-meo-nho-de-giai-bai-toan-ve-dien-tich-o-lop-8/
---

Ta xét bài toán diện tích sau thuộc chương trình lớp 8:

*Cho tam giác $ABC$. Qua điểm $D$ thuộc cạnh $BC$ kẻ các đường thẳng song song với các cạnh của tam giác tạo thành hai tam giác nhỏ có diện tích $4\text{ cm}^2$ và $9\text{ cm}^2$. Tính diện tích tam giác $ABC$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/202/figures/fig-01-dien-tich-tam-giac.svg' | relative_url }}" alt="Tam giác ABC với điểm D trên BC, DE song song AC, DF song song AB tạo thành hai tam giác nhỏ có diện tích 4 và 9">
  <figcaption>Minh họa bài toán diện tích tam giác $ABC$</figcaption>
</figure>

Với học sinh lớp 9, giải bài toán trên không khó khăn lắm:

Ta có:
$$\frac{BD}{BC} + \frac{DC}{BC} = 1 \tag{1}$$

Đặt $\text{dt}(ABC) = S$. Các tam giác $EBD$ và $FDC$ đồng dạng với $\triangle ABC$ nên:
$$\left(\frac{BD}{BC}\right)^2 = \frac{4}{S}, \quad \left(\frac{DC}{BC}\right)^2 = \frac{9}{S} \tag{2}$$

Suy ra:
$$\frac{BD}{BC} = \frac{2}{\sqrt{S}}, \quad \frac{DC}{BC} = \frac{3}{\sqrt{S}} \tag{3}$$

Từ $(1)$ và $(3)$: $\dfrac{2}{\sqrt{S}} + \dfrac{3}{\sqrt{S}} = 1$. Do đó $\sqrt{S} = 5$.

Vậy $S = 25\text{ (cm}^2\text{)}$.

Học sinh lớp 8 chưa học căn bậc hai nên để giải bài toán trên thường phải biến đổi như sau:

Bình phương hai vế của $(1)$:
$$\left(\frac{BD}{BC}\right)^2 + \left(\frac{DC}{BC}\right)^2 + 2\cdot\frac{BD\cdot DC}{BC^2} = 1$$
$$\frac{4}{S} + \frac{9}{S} + 2\cdot\frac{BD\cdot DC}{BC^2} = 1 \tag{4}$$

Từ $(2)$:
$$\left(\frac{BD}{BC}\cdot\frac{DC}{BC}\right)^2 = \frac{36}{S^2} \Rightarrow \frac{BD\cdot DC}{BC^2} = \frac{6}{S} \tag{5}$$

Từ $(4), (5)$: $\dfrac{13}{S} + 2\cdot\dfrac{6}{S} = 1$. Do đó $S = 25\text{ (cm}^2\text{)}$.

Sở dĩ phải "đi đường vòng" như trên vì ở lớp 8 chưa có khái niệm về $\sqrt{S}$. Để tháo gỡ vướng mắc này chỉ cần một mẹo nhỏ: **đặt $S = d^2$** (với $d > 0$). Như vậy lời giải đối với lớp 8 cũng rất ngắn gọn:

Ta có $\left(\dfrac{BD}{BC}\right)^2 = \dfrac{4}{d^2}$, $\left(\dfrac{DC}{BC}\right)^2 = \dfrac{9}{d^2}$ nên $\dfrac{BD}{BC} = \dfrac{2}{d}$, $\dfrac{DC}{BC} = \dfrac{3}{d}$.

Ta lại có: $\dfrac{BD}{BC} + \dfrac{DC}{BC} = 1 \Rightarrow \dfrac{2}{d} + \dfrac{3}{d} = 1 \Rightarrow d = 5$.

Vậy $S = d^2 = 25\text{ (cm}^2\text{)}$.

Tổng quát của bài toán trên: nếu diện tích các tam giác nhỏ là $a^2$ và $b^2$ ($a, b > 0$) thì diện tích tam giác $ABC$ bằng $(a + b)^2$.

---

**Bài tập tự luyện:** Bạn hãy dùng phương pháp trên để giải bài toán sau với kiến thức lớp 8:

Cho tam giác $ABC$ và một điểm $O$ nằm trong tam giác. Qua $O$ vẽ các đường thẳng song song với các cạnh của tam giác, chia nó ra ba tam giác nhỏ và ba hình bình hành. Tính diện tích tam giác $ABC$ biết diện tích ba tam giác nhỏ bằng:

a) $4\text{ cm}^2$, $9\text{ cm}^2$, $16\text{ cm}^2$;

b) $a^2$, $b^2$, $c^2$.

*Đáp số:* a) $81\text{ cm}^2$; b) $(a + b + c)^2$.
