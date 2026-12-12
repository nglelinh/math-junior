---
layout: thtt_article
title: "Giải trí toán học: Chào năm mới 2019 & Vẽ một nét qua 16 điểm"
slug: 15-giai-tri-toan-hoc
section: "Giải trí toán học"
author: "Việt Hải & Đan Quỳnh"
issue: 501
month: "03"
year: 2019
magazine_pages: "Bìa 3"
pages: [51]
lang: vi
permalink: /thtt/501/15-giai-tri-toan-hoc/
---

<figure class="thtt-fig">
<img src="{{ '/public/thtt/501/photos/header-giai-tri-toan-hoc.webp' | relative_url }}" alt="Mục Giải trí toán học">
</figure>

### Giải đáp: Đố vui T1.2019 — Chào năm mới 2019

**Đề bài.** *Điền $6$ số tự nhiên phân biệt nhỏ hơn $340$ vào sáu vòng tròn phía ngoài và $3$ số tự nhiên vào ba phần của hình vành khăn của một hình hoa (ở giữa là số $2019$) sao cho:*
1. *Tổng sáu số trong các vòng tròn bằng tổng ba số ở hình vành khăn và bằng $2019$;*
2. *Tổng hai số trong hai vòng tròn kề nhau bằng số nằm trong hình vành khăn tiếp xúc với hai vòng tròn đó, đồng thời bằng tổng hai số trong hai vòng tròn kề nhau khác không kề với hai vòng tròn ban đầu.*

*(Các cách điền trùng nhau qua phép quay $120^\circ$ quanh tâm coi là một nghiệm.)*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/501/figures/hinh-42-giai-tri-hoa-2019.svg' | relative_url }}" alt="Hình 1 (ký hiệu các ô a,b,c,d,e,g,h,i,k) và Hình 2 (một nghiệm điền số chào năm mới 2019)">
<figcaption>Hình 1 (ký hiệu các vị trí) và Hình 2 (một nghiệm của bài toán).</figcaption>
</figure>

**Lời giải.** Do $2019 = 339 + 338 + 337 + 336 + 335 + 334$ là tổng của $6$ số tự nhiên phân biệt lớn nhất nhỏ hơn $340$, nên $6$ số cần điền vào $6$ vòng tròn chính là $\{334, 335, 336, 337, 338, 339\}$.

Ký hiệu các số như Hình 1. Theo tính chất 2: $a = d + e = h + i \;(1)$, $b = g + h = d + k \;(3)$, $c = i + k = e + g \;(2)$, và $a + b + c = d + e + g + h + i + k = 2019$.

Từ đó suy ra $2(g + h) + i + e = 2019 \;(6)$ và $2(e + g) + d + h = 2019 \;(7)$.

- Nếu số lớn nhất là $k = 339$ (đại diện qua phép quay $120^\circ$ cho $k, h, e$): từ $(2), (3)$ có $i < e, i < g$ và $d < g, d < h$, nên số nhỏ nhất $334$ là $d$ hoặc $i$.
  1. Nếu $d = 334$: $b = g + h = 673 \Rightarrow i + e = 673$, suy ra $\{i, e\} \in \{\{335, 338\}, \{336, 337\}\}$, cho $2$ nghiệm: $(d, e, g, h, i, k) = (334, 338, 336, 337, 335, 339)$ với $(a, b, c) = (672, 673, 674)$, và $(334, 337, 338, 335, 336, 339)$ với $(a, b, c) = (671, 673, 675)$.
  2. Nếu $i = 334$: tương tự $c = e + g = 673 \Rightarrow d + h = 673$, cho thêm $2$ nghiệm: $(335, 337, 336, 338, 334, 339)$ và $(336, 335, 338, 337, 334, 339)$.
- Nếu số lớn nhất là $i = 339$: lấy đối xứng qua tiếp tuyến chung của hai đường tròn chứa $k$ và $i$ thu được thêm $4$ nghiệm nữa.

Vậy bài toán có tất cả $8$ nghiệm (một nghiệm thể hiện ở Hình 2).

*Việt Hải (Hà Nội)*

---

### Đố vui: Vẽ một nét qua 16 điểm

*Bạn hãy vẽ bằng một nét (không đứt đoạn) một đường gấp khúc khép kín gồm $6$ đoạn thẳng đi qua đủ $16$ điểm lập thành lưới hình vuông $4 \times 4$ như hình vẽ. Đường gấp khúc có thể đi qua một điểm nhiều lần.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/501/figures/hinh-43-do-vui-16-diem.svg' | relative_url }}" alt="Lưới 16 điểm 4x4 cho bài đố vui vẽ một nét">
<figcaption>Lưới 16 điểm $4 \times 4$.</figcaption>
</figure>

*Đan Quỳnh (Hà Nội)*
