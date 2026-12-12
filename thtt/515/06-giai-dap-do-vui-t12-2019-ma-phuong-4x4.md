---
layout: thtt_article
title: "Giải đáp Đố vui T12.2019: Ma phương 4×4 với số 2019"
slug: "06-giai-dap-do-vui-t12-2019-ma-phuong-4x4"
section: "Đố vui"
author: "Nguyễn Việt Hải (Hà Nội)"
issue: 515
month: 5
year: 2020
magazine_pages: "22"
pages: "22"
lang: vi
permalink: /thtt/515/06-giai-dap-do-vui-t12-2019-ma-phuong-4x4/
---

**Đề bài.** *Cho hình vuông $ABCD$ gồm $16$ ô vuông như Hình 1. Hãy điền tiếp vào mỗi ô trống một số có ba chữ số dùng các chữ số thuộc tập $\{3, 4, 5, 6\}$ sao cho tất cả $16$ số đều khác nhau và tổng các số trên mỗi hàng ngang, mỗi cột dọc và hai đường chéo $AC, BD$ đều bằng $2019$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/515/figures/fig-06-h1.svg' | relative_url }}" alt="Hình 1: Ma phương 4x4 cho trước đường chéo AC">
  <figcaption>Hình 1</figcaption>
</figure>

**Lời giải.** Tổng các số trên đường chéo $AC$ bằng:
$$346 + 464 + 545 + 664 = 2019.$$
Gọi $a, b, c, d$ là các chữ số hàng đơn vị của $4$ số thuộc một cột (hoặc hàng, đường chéo). Vì $12 = 3 \cdot 4 \le a + b + c + d \le 6 \cdot 4 = 24$ và tổng tận cùng là $9$, nên $a + b + c + d = 19$.

Từ bốn cách phân tích $19 = 3 + 4 + 6 + 6 = 3 + 5 + 5 + 6 = 4 + 4 + 5 + 6 = 4 + 5 + 5 + 5$, ta lập được ma phương $4 \times 4$ có tổng mỗi hàng, cột và đường chéo bằng $19$.

Làm tương tự:
- Với $a, b, c, d$ là các chữ số hàng chục (có nhớ $1$ từ hàng đơn vị và tổng hàng chục tận cùng là $1$): $a + b + c + d = 20$.
- Với $a, b, c, d$ là các chữ số hàng trăm (có nhớ $2$ từ hàng chục): $a + b + c + d = 18$.

Tổ hợp ba ma phương $4 \times 4$ tương ứng với hàng trăm, hàng chục và hàng đơn vị (chọn sao cho tất cả $16$ số có ba chữ số đôi một khác nhau), ta thu được một cách điền thỏa mãn như ở Hình 2.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/515/figures/fig-06-h2.svg' | relative_url }}" alt="Hình 2: Đáp án ma phương 4x4 với tổng 2019">
  <figcaption>Hình 2</figcaption>
</figure>

*Nhận xét.* Hoan nghênh bạn Nguyễn Ngọc Diệp (6A3, THCS Pom Lót, huyện Điện Biên, Điện Biên) đã gửi đáp án đúng.
