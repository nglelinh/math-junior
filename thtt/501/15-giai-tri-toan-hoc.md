---
layout: thtt_article
title: "Giải trí toán học — Giải đáp: Đố vui T1.2019 (Chào năm mới 2019) & Đố vui! Vẽ một nét qua 16 điểm"
slug: "15-giai-tri-toan-hoc"
section: "Giải trí toán học"
author: "Việt Hải & Đan Quỳnh (Hà Nội)"
issue: 501
month: 3
year: 2019
magazine_pages: "48"
lang: vi
permalink: /thtt/501/15-giai-tri-toan-hoc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/501/photos/sec-giai-tri-toan-hoc.webp' | relative_url }}" alt="Chuyên mục Giải trí toán học">
</figure>

### Giải đáp: Đố vui T1.2019 — Chào năm mới 2019

**Đề bài.** Chào đón năm mới 2019, bạn Kỷ đố bạn Hợi điền $6$ số tự nhiên phân biệt nhỏ hơn $340$ vào sáu vòng tròn phía ngoài và $3$ số tự nhiên vào ba phần của hình vành khăn của một hình hoa sao cho chúng có các tính chất sau đây:
1. Tổng sáu số trong các vòng tròn bằng tổng ba số ở hình vành khăn và bằng $2019$.
2. Tổng hai số trong hai vòng tròn kề nhau bằng số nằm trong hình vành khăn nếu hình vành khăn có cung tròn tiếp xúc với hai vòng tròn đó, và tổng hai số này bằng tổng hai số trong hai vòng tròn kề nhau khác nhưng không kề với hai vòng tròn ban đầu.

Chú ý rằng nếu từ một cách điền số ta quay $120^\circ$ quanh tâm của hình tròn trung tâm cùng chiều hoặc ngược chiều kim đồng hồ mà trùng với một cách điền số khác thì hai cách điền số đó được coi là một nghiệm.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/501/figures/fig-15-h1.svg' | relative_url }}" alt="Hình 1 — Sơ đồ các chữ cái a, b, c, d, e, g, h, i, k">
</figure>

**Lời giải.** Theo tính chất 1, số $2019$ bằng tổng của $6$ số tự nhiên liên tiếp mà số lớn nhất không vượt quá $340$ nên $2019 = 339 + 338 + 337 + 336 + 335 + 334$ (nếu thay một số bằng số nhỏ hơn thì tổng sẽ nhỏ hơn $2019$). Vậy $6$ số cần điền vào $6$ vòng tròn chính là $6$ số trên.

Gọi các số cần điền là $a, b, c, d, e, g, h, i, k$ như ở Hình 1. Từ tính chất 2 của giả thiết có:
$$a = d + e, \quad b = g + h, \quad c = i + k \implies a + b + c = d + e + g + h + i + k = 2019.$$
Lại theo tính chất 2:
$$d + e = h + i \quad (1); \qquad e + g = i + k \quad (2); \qquad g + h = d + k \quad (3).$$
Từ $d + e + g + h + i + k = 2019$ và (1), (2), (3) suy ra:
$$2(g + h) + i + e = 2019 \quad (6) \qquad \text{hoặc} \qquad 2(e + g) + d + h = 2019 \quad (7).$$

- **Trường hợp 1:** Số lớn nhất trong $6$ số trong vòng tròn là $k$ (theo phép quay $120^\circ$, xét $k$ là đủ thay cho $h$ hoặc $e$), suy ra $k = 339$. Từ (2) suy ra $i < e, i < g$ (4) và từ (3) suy ra $d < g, d < h$ (5), do đó số nhỏ nhất là $d$ hoặc $i$.
  1. Nếu $d = 334$: từ (3) có $b = g + h = d + k = 334 + 339 = 673$, thay vào (6) được $i + e = 673$ (8). Do $673 = 335 + 338 = 336 + 337$ (9) và do (4) nên $i = 335$ hoặc $i = 336$:
     - a) Nếu $i = 335$: $e = 338, c = 674 = 338 + g \Rightarrow g = 336, h = 337, a = 672, b = 673, c = 674$.
     - b) Nếu $i = 336$: $e = 337, c = 675 = 337 + g \Rightarrow g = 338, h = 335, a = 671, b = 673, c = 675$.
  2. Nếu $i = 334$: từ (2) có $c = i + k = 334 + 339 = 673 = e + g$, thay vào (7) được $d + h = 673$ (10). Tương tự có $d = 335$ ($h = 338, b = 674, g = 336, e = 337, a = 672, c = 673$) hoặc $d = 336$ ($h = 337, b = 675, g = 338, e = 335, a = 671, c = 673$).
  Như vậy khi số lớn nhất là $k$ có $4$ nghiệm.
- **Trường hợp 2:** Số lớn nhất là $i$. Phép đối xứng qua tiếp tuyến chung của hai đường tròn chứa $k$ và $i$ chuyển $k$ thành $i$, nên cho thêm $4$ nghiệm nữa.

Vậy bài toán có tất cả $8$ nghiệm. Một nghiệm được thể hiện trên Hình 2.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/501/figures/fig-15-h2.svg' | relative_url }}" alt="Hình 2 — Một nghiệm của bài toán Chào năm mới 2019">
</figure>

*Việt Hải (Hà Nội)*

---

### Đố vui! Vẽ một nét qua 16 điểm

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/501/photos/ill-do-vui.webp' | relative_url }}" alt="Đố vui!">
</figure>

Bạn hãy vẽ bằng một nét (không đứt đoạn) một đường gấp khúc khép kín gồm $6$ đoạn thẳng đi qua đủ $16$ điểm như ở hình trên, các điểm này lập thành các đỉnh của các ô vuông của hình vuông kích thước $4 \times 4$. Đường gấp khúc được vẽ có thể đi qua một điểm nhiều lần.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/501/figures/fig-15-16diem.svg' | relative_url }}" alt="Lưới 4x4 gồm 16 điểm">
</figure>

*Đan Quỳnh (Hà Nội)*
