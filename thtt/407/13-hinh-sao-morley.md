---
layout: thtt_article
title: "Hình sao Morley"
slug: "13-hinh-sao-morley"
section: "Tìm hiểu sâu thêm Toán học sơ cấp"
author: "Nguyễn Văn Linh (HS lớp 12A2 Toán, trường chuyên KHTN, ĐHKHTN, ĐHQG Hà Nội)"
issue: 407
month: "05"
year: 2011
magazine_pages: "28–29"
pages: "28–29"
lang: vi
permalink: /thtt/407/13-hinh-sao-morley/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/407/photos/header-tim-hieu.webp' | relative_url }}" alt="Tìm hiểu sâu thêm Toán học sơ cấp">
</figure>

### 1. Mở đầu

Năm 1907, trên tạp chí *Transactions of the American Mathematical Society*, Frank Morley đã nêu bài toán sau:

*Cho năm điểm $A_1, A_2, A_3, A_4, A_5$ theo thứ tự trên cùng một đường tròn. Gọi $O_1, O_2, O_3, O_4, O_5$ lần lượt là điểm chính giữa các cung $\widehat{A_3 A_4}$, $\widehat{A_4 A_5}$, $\widehat{A_5 A_1}$, $\widehat{A_1 A_2}$, $\widehat{A_2 A_3}$. Kí hiệu $(O_1), (O_2), (O_3), (O_4), (O_5)$ là các đường tròn $(O_1; O_1 A_4)$, $(O_2; O_2 A_5)$, $(O_3; O_3 A_1)$, $(O_4; O_4 A_2)$, $(O_5; O_5 A_3)$. Gọi $B_1, B_2, B_3, B_4, B_5$ lần lượt là giao điểm thứ hai của các cặp đường tròn $(O_3)$ và $(O_4)$, $(O_4)$ và $(O_5)$, $(O_5)$ và $(O_1)$, $(O_1)$ và $(O_2)$, $(O_2)$ và $(O_3)$. Các cặp đường thẳng $(B_2 B_3, B_4 B_5)$, $(B_3 B_4, B_1 B_5)$, $(B_4 B_5, B_1 B_2)$, $(B_1 B_5, B_2 B_3)$, $(B_1 B_2, B_3 B_4)$ cắt nhau tạo thành hình sao $X_1 X_2 X_3 X_4 X_5$. Khi đó các đỉnh $X_1, X_2, X_3, X_4, X_5$ lần lượt nằm trên $(O_1), (O_2), (O_3), (O_4), (O_5)$.*

Hình sao $X_1 X_2 X_3 X_4 X_5$ được gọi là **hình sao Morley**. Bài viết này trình bày chứng minh định lí trên và khai thác một số tính chất trong trường hợp các đỉnh $X_1 X_2 X_3 X_4 X_5$ cùng nằm trên một đường tròn.

### 2. Chứng minh bài toán

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/407/figures/13-hinh-1.svg' | relative_url }}" alt="Hình 1 — Hình sao Morley">
  <figcaption>Hình 1</figcaption>
</figure>

Vì $(O_1)$ và $(O_5)$ cắt nhau tại $A_3$ và $B_3$ nên $O_1 O_5$ là tia phân giác của $\widehat{B_3 O_1 A_3}$. Mặt khác, $O_5$ là điểm chính giữa cung $\widehat{A_2 A_3}$ nên $O_1 O_5$ cũng là tia phân giác của $\widehat{A_2 O_1 A_3}$. Suy ra $O_1, B_3, A_2$ thẳng hàng.

Tương tự, $A_3, B_2, O_4$ thẳng hàng. Do đó

$$\widehat{B_2 B_3 A_2} = \widehat{B_2 A_3 A_2} = \widehat{O_4 O_1 A_2} \implies B_2 B_3 \parallel O_1 O_4.$$

Tương tự $B_1 B_5 \parallel O_2 O_4$. Từ đó suy ra

$$\widehat{B_1 X_4 B_2} = \widehat{O_1 O_4 O_2} \qquad (1)$$

Mà $O_1, O_2$ lần lượt là điểm chính giữa các cung $\widehat{A_3 A_4}$ và $\widehat{A_4 A_5}$, nên

$$\widehat{O_1 O_4 O_2} = \frac{1}{2}\widehat{A_3 O_4 A_5} \qquad (2)$$

Từ $(1)$ và $(2)$ thu được $\widehat{B_1 X_4 B_2} = \dfrac{1}{2}\widehat{B_1 O_4 B_2}$, chứng tỏ $X_4$ nằm trên đường tròn $(O_4)$. Tương tự cho các đỉnh còn lại. $\blacksquare$

### 3. Một số tính chất của hình sao Morley trong trường hợp đặc biệt

Giả sử ngũ giác $X_1 X_2 X_3 X_4 X_5$ nội tiếp một đường tròn. Khi đó ta có các tính chất sau:

**Tính chất 1.** *Các đường thẳng $X_1 A_1, X_2 A_2, X_3 A_3, X_4 A_4, X_5 A_5$ đồng quy tại một điểm (kí hiệu là $P$).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/407/figures/13-hinh-2.svg' | relative_url }}" alt="Hình 2 — Tính chất 1 của hình sao Morley nội tiếp">
  <figcaption>Hình 2</figcaption>
</figure>

*Chứng minh.* Do $B_1 B_5 \parallel O_2 O_4$, ta có $\widehat{B_1 O_4 O_2} = \widehat{X_4 B_1 O_4} = 90^\circ - \dfrac{1}{2}\widehat{B_1 O_4 X_4}$. Mặt khác $\widehat{B_1 O_4 O_2} = \dfrac{1}{2}\widehat{A_5 O_4 A_4}$, nên $\widehat{A_5 O_4 A_4} + \widehat{B_1 O_4 X_4} = 180^\circ$, kéo theo $X_4, O_4, A_4$ thẳng hàng.

Tương tự, các bộ ba điểm $(X_5, O_5, A_5)$ và $(X_3, O_3, A_3)$ thẳng hàng $(1)$.

Hơn nữa, $\widehat{X_4 X_3 X_5} = \widehat{X_4 X_2 X_5} = \widehat{O_4 O_2 O_5} = \widehat{O_4 O_3 O_5}$, mà $X_3 X_5 \parallel O_3 O_5$ nên $O_3 O_4 \parallel X_3 X_4$. Tương tự $O_4 O_5 \parallel X_4 X_5$. Hai tam giác $O_3 O_4 O_5$ và $X_3 X_4 X_5$ có các cạnh tương ứng song song nên $O_3 X_3, O_4 X_4, O_5 X_5$ đồng quy tại một điểm $P$. Kết hợp với $(1)$ suy ra $X_3 A_3, X_4 A_4, X_5 A_5$ đồng quy tại $P$ (tương tự cho các đường còn lại). Điểm $P$ chính là tâm vị tự của hai ngũ giác $X_1 X_2 X_3 X_4 X_5$ và $O_1 O_2 O_3 O_4 O_5$. $\blacksquare$

**Tính chất 2.** *Các đường vuông góc kẻ từ $X_1$ tới $B_3 B_4$, từ $X_2$ tới $B_4 B_5$, từ $X_3$ tới $B_1 B_5$, từ $X_4$ tới $B_1 B_2$, từ $X_5$ tới $B_2 B_3$ đồng quy tại một điểm (kí hiệu là $Q$).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/407/figures/13-hinh-3.svg' | relative_url }}" alt="Hình 3 — Tính chất 2 của hình sao Morley nội tiếp">
  <figcaption>Hình 3</figcaption>
</figure>

*Chứng minh.* Gọi $H_1, H_2, H_3, H_4, H_5$ lần lượt là hình chiếu của $X_1$ lên $B_3 B_4$, $X_2$ lên $B_4 B_5$, $X_3$ lên $B_1 B_5$, $X_4$ lên $B_1 B_2$, $X_5$ lên $B_2 B_3$.

Vì $X_1 X_5 \parallel O_1 O_5$ và $A_3 B_3 \perp O_1 O_5$ nên $A_3 B_3 \perp X_1 X_5$, suy ra $\widehat{A_3 X_1 X_5} = \widehat{B_3 A_3 X_1} - 90^\circ$. Mặt khác $\widehat{B_4 X_1 H_1} = 90^\circ - \widehat{X_1 B_4 H_1} = \widehat{B_3 A_3 X_1} - 90^\circ$, do đó $\widehat{A_3 X_1 X_5} = \widehat{B_4 X_1 H_1}$.

Tương tự $\widehat{A_3 X_5 X_1} = \widehat{H_5 X_5 X_3}$. Suy ra giao điểm $Q$ của $X_1 H_1$ và $X_5 H_5$ là điểm liên hợp đẳng giác của $A_3$ trong tam giác $X_1 X_3 X_5$. Vì $X_3, O_3, A_3$ thẳng hàng nên $X_3 Q$ và $X_3 O_3$ là hai đường đẳng giác trong góc $\widehat{B_1 X_3 B_5}$, suy ra $X_3, H_3, Q$ thẳng hàng. Vậy $X_1 H_1, X_3 H_3, X_5 H_5$ (và tương tự các đường còn lại) đồng quy tại $Q$. $\blacksquare$

*(Kì sau đăng tiếp)*
