---
layout: thtt_article
title: "Sàng nguyên tố trên bảng số bậc thang & Giải đáp «Tìm bội số trên bảng số bậc thang»"
slug: "16-toan-hoc-muon-mau-sang-nguyen-to-tren-bang-so-bac-thang"
section: "Toán học muôn màu"
author: "Phi Phi"
issue: 309
month: "03"
year: 2003
magazine_pages: "Bìa 3"
pages: "Bìa 3"
lang: vi
permalink: /thtt/309/16-toan-hoc-muon-mau-sang-nguyen-to-tren-bang-so-bac-thang/
---

## Sàng nguyên tố trên bảng số bậc thang

Như đã giới thiệu trên THTT số 306 (12/2002), khi đặt các hình vuông $V_k$ ($k = 2, 3, \ldots$) phủ kín bảng số bậc thang kiểu 2 (Hình 1) có hữu hạn hàng và cột, ta xác định được mọi bội số của $k$ trong bảng. Loại bỏ hết các bội số đó sẽ còn lại các số nguyên tố — gọi là *sàng nguyên tố trên bảng số bậc thang kiểu 2*. Ảnh bìa 1 của số 309 minh họa sàng nguyên tố này cùng các số nguyên tố ở phần phía trên bên phải bảng bậc thang.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/309/figures/fig-bang-so-bac-thang.svg' | relative_url }}" alt="Hình 1: Bảng số bậc thang kiểu 2 từ 1 đến 36">
  <figcaption>Hình 1 — Bảng số bậc thang kiểu 2 (các số nguyên tố in đỏ đậm)</figcaption>
</figure>

**Dành cho bạn đọc:** Hãy tìm các biểu thức $A(x), B(x), C(x), D(x), E(x)$ có giá trị chứa các dãy số nguyên tố (hoặc hợp số) liên tiếp thẳng hàng trên bìa 1 khi $x$ nhận các giá trị nguyên dương liên tiếp trong một khoảng thích hợp.

## Giải đáp: Tìm bội số trên bảng số bậc thang

Kí hiệu ô $(m, n)$ ở cột $m$, hàng $n$ của bảng bậc thang kiểu 2 chứa số $S(m, n)$. Vì ô cuối hàng $n - 1$ là $(n - 1)^2$ và ô cuối hàng $n$ là $n^2$ nên $S(m, n) = (n - 1)^2 + m$, và hàng $n$ có $2n - 1$ ô.

Xét hình vuông $V_k$ ($k > 1$) có $p$ hình $V_k$ bên trái và $q$ hình $V_k$ phía trên. Ô $(x, y)$ trong $V_k$ tương ứng với ô $(m, n)$ của bảng, trong đó $m = pk + x$ và $n = qk + y + 1$. Khi đó:
$$S(m, n) = (qk + y)^2 + pk + x = k(q^2 k + 2qy + p) + (x + y^2) = T + R,$$
với $T \;\vdots\; k$ và $R = x + y^2$. Do đó $S(m, n) \;\vdots\; k \iff R \;\vdots\; k$.

1) Tại ba ô $(k - 1, 1)$, $(k - 1, k - 1)$ và $(k, k)$ của $V_k$, giá trị $R$ lần lượt là $k$, $k(k - 1)$ và $k(k + 1)$ — đều chia hết cho $k$.
2) Mỗi hàng của $V_k$ gồm $k$ số nguyên liên tiếp nên có đúng một bội của $k$.
3) Nếu bỏ hàng thứ $k$ của $V_k$, hai ô đối xứng qua trục ngang có dạng $(x, m - r)$ và $(x, m + r)$ ($1 \le r \le m - 1$) khi $k = 2m$, hoặc $(x, m - r)$ và $(x, m + r + 1)$ ($0 \le r \le m - 1$) khi $k = 2m + 1$. Dễ kiểm tra trong cả hai trường hợp, giá trị $R$ ở hai ô đối xứng cùng chia hết hoặc cùng không chia hết cho $k$:
   - Với $k = 2m$: $\left(x + (m - r)^2\right) \;\vdots\; k \iff \left(x + (m + r)^2\right) \;\vdots\; k$.
   - Với $k = 2m + 1$: $\left(x + (m - r)^2\right) \;\vdots\; k \iff \left(x + (m + r + 1)^2\right) \;\vdots\; k$.

*Tặng phẩm cho các bạn có lời giải đúng: Nguyễn Đình Minh (Đà Nẵng), Phạm Tiến Dũng (Thanh Hóa), Trần Tiến Hiếu (Tp. Hồ Chí Minh), Trần Tiến Hoàng (Đồng Nai), Phạm Việt Đức (Hà Nội).*

*Phi Phi*
