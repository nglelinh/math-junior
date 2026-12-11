---
layout: thtt_article
title: "Phủ mặt phẳng mà ở mỗi đỉnh chung có nhiều hơn 3 đa giác đều"
slug: "15-phu-mat-phang-ma-o-moi-dinh-chung-co-nhieu-hon-3-da-giac-deu"
section: "Toán học muôn màu"
author: "Phi Phi"
issue: 333
month: "03"
year: 2005
magazine_pages: "Bìa 4, tiếp tr. 24"
pages: "Bìa 4, 24"
lang: vi
permalink: /thtt/333/15-phu-mat-phang-ma-o-moi-dinh-chung-co-nhieu-hon-3-da-giac-deu/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/333/photos/banner-toan-hoc-muon-mau.webp' | relative_url }}" alt="Chuyên mục Toán học muôn màu">
</figure>

*(Xem THTT số 326 tháng 8/2004 và số 329 tháng 11/2004)*

Xét đa giác đều $A_1 A_2 \dots A_n$ có $n$ cạnh với tâm $O$, góc ở đỉnh là $\widehat{A_n A_1 A_2} = \alpha$. Ta có

$$180^\circ = \widehat{OA_1 A_2} + \widehat{OA_2 A_1} + \widehat{A_1 O A_2} = \frac{\alpha}{2} + \frac{\alpha}{2} + \frac{360^\circ}{n} \implies \alpha = 180^\circ\left(1 - \frac{2}{n}\right).$$

### I. Trường hợp có 4 đa giác đều ở mỗi đỉnh chung

Giả sử ở mỗi đỉnh chung có bốn đa giác đều $k, m, n, p$ cạnh (tất cả các cạnh bằng nhau) là $\mathscr{D}_k, \mathscr{D}_m, \mathscr{D}_n, \mathscr{D}_p$ với các góc ở đỉnh là $\alpha_k, \alpha_m, \alpha_n, \alpha_p$. Điều kiện để bốn đa giác này có chung đỉnh và phủ kín mặt phẳng là

$$\alpha_k + \alpha_m + \alpha_n + \alpha_p = 360^\circ \implies \frac{1}{k} + \frac{1}{m} + \frac{1}{n} + \frac{1}{p} = 1 \qquad (1).$$

Giả sử $k \ge m \ge n \ge p$ (2). Dễ thấy $\frac{1}{k} + \frac{1}{m} + \frac{1}{n} + \frac{1}{p} \le \frac{4}{p}$ nên từ (1) suy ra $p \le 4$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/333/figures/thmm-hinh-1-2-3.svg' | relative_url }}" alt="Hình 1, 2, 3 — Phủ mặt phẳng với đỉnh loại A và B">
  <figcaption>Hình 1, Hình 2, Hình 3 — Tổ hợp các đa giác đều với đỉnh loại $A$ và loại $B$</figcaption>
</figure>

Xét các trường hợp sau:

**a)** Nếu $p = 4$ thì từ (1) có $\frac{1}{k} + \frac{1}{m} + \frac{1}{n} = \frac{3}{4} \le \frac{3}{n}$ nên $n \le 4$. Kết hợp với (2) có $n = 4$. Từ đó $\frac{1}{k} + \frac{1}{m} = \frac{1}{2} \le \frac{2}{m}$ nên $m \le 4$, suy ra $m = 4$ và $k = 4$. Lúc đó bốn hình vuông chung đỉnh và không có hai loại đa giác khác nhau.

**b)** Nếu $p = 3$ thì từ (1) có $\frac{1}{k} + \frac{1}{m} + \frac{1}{n} = \frac{2}{3} \le \frac{3}{n}$ nên $n \le 4$.

1. **Với $n = 4$** thì $\frac{1}{k} + \frac{1}{m} = \frac{5}{12} \le \frac{2}{m}$ nên $m \le 4$, suy ra $m = 4$ và $k = 6$. Từ đó nếu chú ý đến sự sắp xếp bốn đa giác hoán vị vòng quanh ở đỉnh chung thì ta có đỉnh loại $A$ dạng $(\mathscr{D}_6, \mathscr{D}_4, \mathscr{D}_3, \mathscr{D}_4)$ và đỉnh loại $B$ dạng $(\mathscr{D}_6, \mathscr{D}_4, \mathscr{D}_4, \mathscr{D}_3)$. Tổ hợp các đa giác đều dạng này để phủ mặt phẳng ta được các hình 1, 2, 3.
2. **Với $n = 3$** thì $\frac{1}{k} + \frac{1}{m} = \frac{1}{3} \le \frac{2}{m}$ nên $m \le 6$.
   - Với $m = 5$ thì $k$ không nguyên.
   - Với $m = 6$ thì $k = 6$. Lúc đó ta có đỉnh loại $C$ dạng $(\mathscr{D}_6, \mathscr{D}_3, \mathscr{D}_6, \mathscr{D}_3)$ và đỉnh loại $D$ dạng $(\mathscr{D}_6, \mathscr{D}_6, \mathscr{D}_3, \mathscr{D}_3)$ và tổ hợp các đa giác đều dạng này để phủ mặt phẳng ta có các hình 4, 5.
   - Với $m = 4$ thì $k = 12$. Lúc đó $(k, m, n, p) = (12, 4, 3, 3)$. Các bạn hãy tự xét các đỉnh kề nhau để thấy rằng trường hợp này không xảy ra.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/333/figures/thmm-hinh-4-5.svg' | relative_url }}" alt="Hình 4, 5 — Phủ mặt phẳng với đỉnh loại C và D">
  <figcaption>Hình 4, Hình 5 — Tổ hợp các đa giác đều với đỉnh loại $C$ và loại $D$</figcaption>
</figure>

Các bạn cũng tìm kiếm thêm xem việc tổ hợp các hình ở trên đã đầy đủ chưa?

### II. Trường hợp có 5 đa giác đều ở mỗi đỉnh chung

Lập luận tương tự trên dẫn đến giải phương trình nghiệm nguyên:

$$\frac{1}{k} + \frac{1}{m} + \frac{1}{n} + \frac{1}{p} + \frac{1}{q} = \frac{3}{2}.$$

Giả sử $k \ge m \ge n \ge p \ge q$. Giải tương tự ta có các nghiệm $(k, m, n, p, q)$ là $(6, 3, 3, 3, 3)$ và $(4, 4, 3, 3, 3)$ tương ứng với các hình 6, 7, 8. Việc tổ hợp các hình dạng này để phủ mặt phẳng dành cho bạn đọc.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/333/figures/thmm-hinh-6-7-8.svg' | relative_url }}" alt="Hình 6, 7, 8 — Cấu hình 5 đa giác đều chung đỉnh">
  <figcaption>Hình 6, Hình 7, Hình 8 — Các cấu hình đỉnh có 5 đa giác đều chung đỉnh</figcaption>
</figure>

### III. Trường hợp có từ 6 đa giác đều trở lên ở mỗi đỉnh chung

Nếu ở mỗi đỉnh chung có 6 đa giác đều trở lên thì chỉ xảy ra khi 6 đa giác đều là các tam giác đều, nên không thể có hai loại đa giác khác nhau.

*Phi Phi*
