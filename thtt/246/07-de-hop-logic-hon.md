---
layout: thtt_article
title: "Để hợp lôgic hơn"
slug: "07-de-hop-logic-hon"
section: "Trao đổi"
author: "Nguyễn Huy Đoan (ĐHSP – ĐHQG Hà Nội)"
issue: 246
month: "12"
year: 1997
magazine_pages: "Bìa 4"
pages: "Bìa 4"
lang: vi
permalink: /thtt/246/07-de-hop-logic-hon/
---

Tài liệu giáo khoa thí điểm môn hình học ban KHTN lớp 11 của các tác giả Văn Như Cương và Nguyễn Mộng Hy định nghĩa tích vô hướng của hai véctơ $\vec{a}$ và $\vec{b}$ bởi:
$$\vec{a}\cdot\vec{b} = \frac{1}{4}\left(|\vec{a} + \vec{b}|^2 - |\vec{a} - \vec{b}|^2\right). \tag{1}$$

Một tính chất của tích vô hướng được phát biểu và chứng minh như sau: *"Trong tam giác $ABC$ ta có*
$$\overrightarrow{AB}\cdot\overrightarrow{AC} = \frac{1}{2}\left(AB^2 + AC^2 - BC^2\right). \tag{2}$$

*Chứng minh:* Vì $\overrightarrow{BC} = \overrightarrow{AC} - \overrightarrow{AB}$ nên:
$$\overrightarrow{BC}^2 = (\overrightarrow{AC} - \overrightarrow{AB})^2 = \overrightarrow{AC}^2 + \overrightarrow{AB}^2 - 2\overrightarrow{AC}\cdot\overrightarrow{AB}. \tag{3}$$

*Từ đó suy ra $\overrightarrow{AB}\cdot\overrightarrow{AC} = \dfrac{1}{2}(AB^2 + AC^2 - BC^2)$."*

Sẽ không có gì đáng nói nếu (2) không được sử dụng để chứng minh một tính chất khác của tích vô hướng: tính phân phối của tích vô hướng đối với phép cộng véctơ:
$$\vec{a}(\vec{b} + \vec{c}) = \vec{a}\vec{b} + \vec{a}\vec{c}. \tag{4}$$

Bởi vì để chứng minh (2), ta đã dùng khai triển (3), nghĩa là đã phải sử dụng tính chất (4). Thành thử tác giả mắc phải vòng luẩn quẩn khi dùng (2) để chứng minh (4).

Theo tôi có thể dùng định nghĩa (1) để chứng minh (2) như sau: Dựng hình bình hành $ABDC$. Theo định nghĩa (1) có:
$$\overrightarrow{AB}\cdot\overrightarrow{AC} = \frac{1}{4}\left(|\overrightarrow{AB} + \overrightarrow{AC}|^2 - |\overrightarrow{AB} - \overrightarrow{AC}|^2\right) = \frac{1}{4}\left(AD^2 - BC^2\right). \tag{5}$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/246/figures/fig-07-hinh-binh-hanh.svg' | relative_url }}" alt="Hình bình hành ABDC minh họa chứng minh tích vô hướng">
  <figcaption>Hình bình hành $ABDC$</figcaption>
</figure>

Trong hình bình hành $ABDC$ có:
$$AD^2 = 2(AB^2 + AC^2) - BC^2. \tag{6}$$

Thế $AD^2$ trong (5) bởi (6) ta đi đến (2) (đpcm).
