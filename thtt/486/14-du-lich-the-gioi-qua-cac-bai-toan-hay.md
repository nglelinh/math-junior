---
layout: thtt_article
title: "Du lịch thế giới qua các bài toán hay (Bài 11–14)"
slug: 14-du-lich-the-gioi-qua-cac-bai-toan-hay
section: "Du lịch thế giới qua các bài toán hay"
author: "Hồ Hải – Trần Hữu Nam (Hà Nội)"
issue: 486
month: "12"
year: 2017
magazine_pages: "45-46"
pages: [47, 48]
lang: vi
permalink: /thtt/486/14-du-lich-the-gioi-qua-cac-bai-toan-hay/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/486/photos/header-du-lich-the-gioi.webp' | relative_url }}" alt="Biểu trưng chuyên mục Du lịch thế giới qua các bài toán hay">
  <figcaption>Du lịch thế giới qua các bài toán hay</figcaption>
</figure>

Tạp chí TH&TT số 486 giới thiệu với các bạn hai bài toán trong kì thi Junior Balkan MO cùng với lời giải của chúng.

## Bài 11 (Kỳ thi Junior Balkan MO, 1998, lần 2, nước đề xuất: Albania)

*Đề bài.* Tìm tất cả các cặp số nguyên dương $(x; y)$ sao cho
$$x^y = y^{x - y}. \tag{1}$$

*Lời giải.* Ta thấy ngay $x = y = 1$ là một nghiệm. Nếu $x > 1$ thì $x > y$, vì nếu $x \le y$ thì $y^{x - y} \le 1 < x^y$, mâu thuẫn. Vậy ta xét $x > y \ge 2$. Viết lại (1) dưới dạng
$$\left(\frac{x}{y}\right)^y = y^{x - 2y}. \tag{2}$$
Suy ra $x - 2y > 0$, và do đó $\dfrac{x}{y}$ là số nguyên lớn hơn $2$. Phương trình (2) tương đương với:
$$\frac{x}{y} = y^{\frac{x}{y} - 2}. \tag{3}$$
Từ $y^{\frac{x}{y} - 2} \ge 2^{\frac{x}{y} - 2}$ suy ra $\dfrac{x}{y} \ge 2^{\frac{x}{y} - 2}$. Bằng quy nạp, dễ chứng minh $2^{n - 2} > n$ với mọi $n \ge 5$. Do đó $\dfrac{x}{y} \le 4$, vậy $\dfrac{x}{y} = 3$ hoặc $\dfrac{x}{y} = 4$.
- Với $\dfrac{x}{y} = 3$, từ (3) suy ra $y = 3, x = 9$.
- Với $\dfrac{x}{y} = 4$, từ (3) suy ra $y = 2, x = 8$.

Vậy các nghiệm $(x; y)$ là $(1; 1)$, $(9; 3)$ và $(8; 2)$.

## Bài 12 (Kỳ thi Junior Balkan MO, 1997, lần 1, nước đề xuất: Bulgari)

*Đề bài.* Cho $9$ điểm nằm trong một hình vuông đơn vị. Chứng minh rằng luôn tồn tại $3$ điểm trong $9$ điểm đó là $3$ đỉnh của một tam giác có diện tích không lớn hơn $\dfrac{1}{8}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/486/figures/hinh-22-du-lich-bai12.svg' | relative_url }}" alt="Hình vẽ Bài 12 Junior Balkan MO 1997">
  <figcaption>Hình vẽ Bài 12</figcaption>
</figure>

*Lời giải.* Chia hình vuông đơn vị thành $4$ hình vuông nhỏ bằng nhau, mỗi hình có diện tích $\dfrac{1}{4}$. Theo nguyên lý Dirichlet, có ít nhất $3$ điểm $M, N, P$ nằm trong hoặc trên cạnh của cùng một hình vuông nhỏ $ABCD$ (diện tích $\dfrac{1}{4}$).

Xét các đường thẳng vẽ từ $M, N, P$ song song với $AD$. Sẽ có một đường nằm giữa hai đường kia; không mất tính tổng quát, giả sử $NS \parallel AD$ ($S \in MP$). Kẻ $MH$ và $PT$ vuông góc với $NS$ ($H, T \in NS$). Ta có:
$$S_{MNP} = S_{MNS} + S_{NSP} = \frac{1}{2}(MH \cdot NS + PT \cdot NS) = \frac{1}{2}NS(MH + PT) \le \frac{1}{2}AB \cdot AD = \frac{1}{2}S_{ABCD} = \frac{1}{8}.$$
Đẳng thức xảy ra khi $NS = AD$ và $MH + PT = AB$, nghĩa là một cạnh tam giác $MNP$ bằng cạnh hình vuông và đỉnh thứ ba nằm trên cạnh đối diện.

*Chú ý.* Nếu có hai đường thẳng song song với $AD$ trùng nhau thì ta thấy ngay $S_{MNP} \le \dfrac{1}{2}AB \cdot AD = \dfrac{1}{8}$.

*(Hồ Hải — Hà Nội)*

## Bài tập đề nghị

*Mời các bạn giải và gửi lời giải về Tòa soạn TH&TT trước ngày 30/1/2018:*

**Bài 13.** Tìm tất cả các nghiệm thực của phương trình $4x^2 - 40[x] + 51 = 0$, ở đó kí hiệu $[x]$ là số nguyên lớn nhất không vượt quá $x$.

**Bài 14.** Xét hoán vị $\sigma$ tùy ý của các số $0, 1, 2, 3, 4, 5, 6, 7, 8, 9$. Với mỗi bộ ba trong $8$ bộ ba gồm ba số hạng liên tiếp trong hoán vị $\sigma$, xét tổng của ba số này. Gọi $M(\sigma)$ là tổng lớn nhất trong $8$ tổng này. *(Ví dụ: với $\sigma = (4, 6, 2, 9, 0, 1, 8, 5, 7, 3)$, ta có $8$ tổng là $12, 17, 11, 10, 9, 14, 20, 15$ và $M(\sigma) = 20$.)*
a) Tìm một hoán vị $\sigma_1$ sao cho $M(\sigma_1) = 13$;
b) Tồn tại hay không một hoán vị $\sigma_2$ sao cho $M(\sigma_2) = 12$?

*(Trần Hữu Nam — Hà Nội)*
