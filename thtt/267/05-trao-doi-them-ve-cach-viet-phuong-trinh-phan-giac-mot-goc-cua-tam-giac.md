---
layout: thtt_article
title: "Trao đổi thêm về cách viết phương trình phân giác một góc của tam giác"
slug: "05-trao-doi-them-ve-cach-viet-phuong-trinh-phan-giac-mot-goc-cua-tam-giac"
section: "Diễn đàn dạy học toán"
author: "Thái Tăng Sỹ – Nguyễn Thị Thu Nhi (Trường PTTH Phan Bội Châu – Bình Thuận)"
issue: 267
month: "09"
year: 1999
magazine_pages: "7"
pages: "7"
lang: vi
permalink: /thtt/267/05-trao-doi-them-ve-cach-viet-phuong-trinh-phan-giac-mot-goc-cua-tam-giac/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/267/photos/banner-dien-dan.webp' | relative_url }}" alt="Chuyên mục Diễn đàn Dạy và Học toán">
</figure>

Bài *"Các phương pháp viết phương trình phân giác một góc của tam giác"* $(*)$ trên tạp chí Toán học và Tuổi trẻ số 1/1999 đã nêu bốn phương pháp viết phương trình phân giác một góc của tam giác. Sau đây chúng tôi xin giới thiệu thêm một phương pháp khác.

## Phương pháp 5

**Ví dụ.** Trong mặt phẳng $Oxy$, cho $A(19, \sqrt{35})$, $B(2, 0)$, $C(18, 0)$. Viết phương trình phân giác trong góc $A$ (ví dụ của $(*)$).

Gọi $d$ là đường phân giác trong của góc $A$. Điều kiện cần và đủ để điểm $M(x, y)$ khác $A$ nằm trên $d$ là:
$$\cos(\overrightarrow{AB}, \overrightarrow{AM}) = \cos(\overrightarrow{AM}, \overrightarrow{AC})$$
hay:
$$\frac{\overrightarrow{AB} \cdot \overrightarrow{AM}}{|\overrightarrow{AB}|} = \frac{\overrightarrow{AM} \cdot \overrightarrow{AC}}{|\overrightarrow{AC}|} \qquad (1)$$

Ta có:
$$\overrightarrow{AM} = (x - 19, y - \sqrt{35})$$
$$\overrightarrow{AB} = (-17, -\sqrt{35}), \quad |\overrightarrow{AB}| = 18.$$
$$\overrightarrow{AC} = (-1, -\sqrt{35}), \quad |\overrightarrow{AC}| = 6.$$

Từ đó:
$$\overrightarrow{AB} \cdot \overrightarrow{AM} = -17x - \sqrt{35}y + 358.$$
$$\overrightarrow{AM} \cdot \overrightarrow{AC} = -x - \sqrt{35}y + 54.$$

Thế vào $2$ vế của $(1)$, ta được:
$$\frac{-17x - \sqrt{35}y + 358}{18} = \frac{-x - \sqrt{35}y + 54}{6}$$
hay: $7x - \sqrt{35}y - 98 = 0$.

Vậy phương trình đường phân giác trong $d$ của góc $A$ là:
$$7x - \sqrt{35}y - 98 = 0.$$

**Chú ý.** Nếu $d'$ là đường phân giác ngoài của góc $A$ thì:
$$\cos(\overrightarrow{AB}, \overrightarrow{AM}) = -\cos(\overrightarrow{AM}, \overrightarrow{AC}).$$
Do đó phương trình đường phân giác ngoài $d'$ của góc $A$ là:
$$5x + \sqrt{35}y - 130 = 0.$$
