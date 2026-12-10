---
layout: thtt_article
title: "Giải đáp đố vui T12.2019: Ma phương 4×4 với số 2019"
slug: "06-giai-dap-do-vui-t12-2019"
section: "Giải đáp đố vui"
author: "Nguyễn Việt Hải (Hà Nội)"
issue: 515
month: 5
year: 2020
magazine_pages: "22"
lang: vi
permalink: /thtt/515/06-giai-dap-do-vui-t12-2019/
---

**Đề bài.** Cho hình vuông $ABCD$ gồm $16$ ô vuông như Hình 1. Điền vào mỗi ô vuông còn trống một số có ba chữ số lập từ tập $\{3, 4, 5, 6\}$ sao cho các số trong $16$ ô đều khác nhau, đồng thời tổng các số trên mỗi hàng ngang, mỗi cột dọc và hai đường chéo $AC, BD$ đều bằng $2019$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/515/figures/fig-06-h1.svg' | relative_url }}" alt="Hình 1: Bảng ma phương 4x4 ban đầu">
  <figcaption>Hình 1</figcaption>
</figure>

**Lời giải.** Tổng các số trên đường chéo $AC$ là $346 + 464 + 545 + 664 = 2019$.

Gọi $a, b, c, d$ là các chữ số hàng đơn vị của $4$ số thuộc một hàng hoặc cột. Vì $12 = 3 \cdot 4 \le a + b + c + d \le 6 \cdot 4 = 24$ và tổng $4$ số bằng $2019$, ta phải có $a + b + c + d = 19$ (các bộ $4$ chữ số có tổng $19$ gồm: $3+4+6+6$, $3+5+5+6$, $4+4+5+6$, $4+5+5+5$).

Tương tự, tổng các chữ số hàng chục ở mỗi hàng/cột phải là $20$ (nhờ nhớ $1$ từ hàng đơn vị, $20 + 1 = 21 \equiv 1 \pmod{10}$), và tổng các chữ số hàng trăm ở mỗi hàng/cột phải là $18$ ($18 + 2 = 20$). Tổ hợp ba ma phương $4\times 4$ cho hàng trăm, hàng chục, hàng đơn vị sao cho $16$ số thu được đôi một khác nhau, ta được một cách điền như Hình 2.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/515/figures/fig-06-h2.svg' | relative_url }}" alt="Hình 2: Ma phương 4x4 hoàn chỉnh tổng 2019">
  <figcaption>Hình 2</figcaption>
</figure>

*Nhận xét.* Hoan nghênh bạn Nguyễn Ngọc Diệp (6A3, THCS Pom Lót, huyện Điện Biên, Điện Biên) đã có đáp án đúng.
