---
layout: thtt_article
title: "Phủ mặt phẳng bởi các đa giác đều"
slug: "01-toan-hoc-muon-mau-phu-mat-phang-boi-cac-da-giac-deu"
section: "Toán học muôn màu"
author: "Phi Phi"
issue: 329
month: "11"
year: 2004
magazine_pages: "Bìa 2 & tr. 4"
pages: "Bìa 2 & tr. 4"
lang: vi
permalink: /thtt/329/01-toan-hoc-muon-mau-phu-mat-phang-boi-cac-da-giac-deu/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/329/photos/banner-toan-hoc-muon-mau.webp' | relative_url }}" alt="Chuyên mục Toán học muôn màu">
</figure>

### Giải đáp: Phủ mặt phẳng mà ở mỗi đỉnh chung có 3 đa giác

Giả sử ở mỗi đỉnh chung có 3 đa giác đều $m, n, p$ cạnh là $\mathcal{D}_m, \mathcal{D}_n, \mathcal{D}_p$ (không xét trường hợp hai đa giác có đỉnh chung nằm trên cạnh của đa giác thứ ba), lúc đó độ dài các cạnh của $\mathcal{D}_m, \mathcal{D}_n, \mathcal{D}_p$ đều bằng nhau. Số đo góc trong của $\mathcal{D}_m, \mathcal{D}_n, \mathcal{D}_p$ lần lượt là (xem hình 1):

$$\alpha = 180^\circ \left(1 - \frac{2}{m}\right), \quad \beta = 180^\circ \left(1 - \frac{2}{n}\right), \quad \gamma = 180^\circ \left(1 - \frac{2}{p}\right).$$

*(Lưu ý: Trên bản in có lỗi in nhầm $\beta = 180^\circ(1 - \frac{2}{m})$, chính xác là $\beta = 180^\circ(1 - \frac{2}{n})$.)*

Điều kiện để ba đa giác này có chung đỉnh và phủ kín mặt phẳng là $\alpha + \beta + \gamma = 360^\circ$ hay

$$\frac{2}{m} + \frac{2}{n} + \frac{2}{p} = 1 \quad \text{hay} \quad \frac{1}{m} + \frac{1}{n} + \frac{1}{p} = \frac{1}{2}. \qquad (1)$$

**1)** Giả sử $m > n > p \ge 3$ thì từ (1) có $\frac{1}{2} < \frac{3}{p}$ nên $p < 6$.

Nhận xét rằng có $p$ đa giác $\mathcal{D}_n$ và $\mathcal{D}_m$ thay phiên nhau bao quanh đa giác $\mathcal{D}_p$ nên $p$ phải là số chẵn (hình 1). Vậy chỉ xảy ra $p = 4$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/329/figures/thmm-hinh-1-dinh-chung.svg' | relative_url }}" alt="Hình 1 — Ba đa giác đều chung đỉnh">
  <figcaption>Hình 1</figcaption>
</figure>

Từ (1) có $\frac{1}{m} + \frac{1}{n} = \frac{1}{4}$. Lại có $\frac{1}{4} < \frac{2}{n}$ nên $n < 8$.

Tương tự trên vì có $n$ đa giác $\mathcal{D}_p$ và $\mathcal{D}_m$ thay phiên nhau bao quanh đa giác $\mathcal{D}_n$ nên $n$ là số chẵn, suy ra $n = 6$, do đó $m = 12$.

Vậy nếu dùng *ba* đa giác đều có $m, n, p$ cạnh với $m > n > p$ để phủ mặt phẳng thì chỉ xảy ra một trường hợp là $p = 4, n = 6, m = 12$ (hình 2).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/329/figures/thmm-hinh-2-phu-4-6-12.svg' | relative_url }}" alt="Hình 2 — Phủ mặt phẳng với (4, 6, 12)">
  <figcaption>Hình 2</figcaption>
</figure>

**2) a)** Giả sử có $m = n > p$ thì từ (1) có

$$\frac{2}{n} + \frac{1}{p} = \frac{1}{2}. \qquad (2)$$

Từ đó có $\frac{1}{2} < \frac{3}{p}$ hay $p < 6$.

- Với $p = 3$ từ (2) có $n = 12$ (hình 3).
- Với $p = 4$ từ (2) có $n = 8$ (hình 4).
- Với $p = 5$ từ (2) suy ra số $n$ không nguyên.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/329/figures/thmm-hinh-3-phu-3-12-12.svg' | relative_url }}" alt="Hình 3 — Phủ mặt phẳng với (3, 12, 12)">
  <figcaption>Hình 3</figcaption>
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/329/figures/thmm-hinh-4-phu-4-8-8.svg' | relative_url }}" alt="Hình 4 — Phủ mặt phẳng với (4, 8, 8)">
  <figcaption>Hình 4</figcaption>
</figure>

**b)** Giả sử có $m > n = p$ thì từ (1) có

$$\frac{1}{m} + \frac{2}{p} = \frac{1}{2}. \qquad (3)$$

Từ đó có $\frac{1}{2} < \frac{3}{p}$ hay $p < 6$.

- Với $p = 3$ hoặc $p = 4$ thì số $m$ không dương.
- Với $p = 5$ thì $m = 10$. Trên hình 5 ta thấy tại mỗi đỉnh $A, B, C, E$ phải có đỉnh của hai đa giác đều 5 cạnh và một đa giác đều 10 cạnh, nhưng tại đỉnh $F$ thì điều đó không thể xảy ra.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/329/figures/thmm-hinh-5-phu-5-5-10-mau-thuan.svg' | relative_url }}" alt="Hình 5 — Trường hợp (5, 5, 10) không thể phủ mặt phẳng">
  <figcaption>Hình 5</figcaption>
</figure>

Vậy nếu dùng *hai đa giác cùng loại bằng nhau và một đa giác loại khác* để phủ mặt phẳng thì chỉ xảy ra hai trường hợp với số cạnh $(m, n, p)$ là $(12, 12, 3)$ và $(8, 8, 4)$.

### Dành cho bạn đọc

Bạn hãy dùng *ít nhất hai loại đa giác đều* để phủ mặt phẳng sao cho ở mỗi đỉnh chung có:

1. 4 đa giác kề nhau.
2. 5 đa giác kề nhau.
3. 6 đa giác kề nhau.

*(Có nhiều bài giải gửi đến Tòa soạn đã tìm ra nghiệm nguyên dương của phương trình (1) hoặc (2) hoặc (3) nhưng rất tiếc là không có bạn nào lập luận xem với nghiệm đó thì có tồn tại hình thỏa mãn đề bài hay không!)*

**PHI PHI**
