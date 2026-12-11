---
layout: thtt_article
title: "Giải trí toán học: Giải đáp bài «Dựng hình tròn»"
slug: "14-giai-tri-toan-hoc"
section: "Giải trí toán học"
author: "Bình Phương"
issue: 265
month: "07"
year: 1999
magazine_pages: "24"
pages: "24"
lang: vi
permalink: /thtt/265/14-giai-tri-toan-hoc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/265/photos/banner-giai-tri.webp' | relative_url }}" alt="Chuyên mục Giải trí toán học">
</figure>

## Giải đáp bài «Dựng hình tròn»

Gọi hình tròn cần dựng có tâm $O$, bán kính $R$ và có diện tích bằng tổng diện tích của $n$ hình tròn bán kính $R_1, R_2, \dots, R_n$ đã cho. Khi đó:
$$R^2 = R_1^2 + R_2^2 + \dots + R_n^2.$$
Vì $R_1 + R_2 + \dots + R_n \le \dfrac{1}{2}$ nên $R^2 \le \dfrac{1}{4}$, suy ra $R \le \dfrac{1}{2}$.

Giả sử hình vuông đơn vị cho trước là $ABCD$.

1. **Dựng đoạn thẳng độ dài $R$:** Lấy $A$ làm tâm dựng các cung tròn bán kính $R_1, R_2, \dots, R_{n-1}$ lần lượt cắt cạnh $AB$ tại $A_1, A_2, \dots, A_{n-1}$; cung tròn tâm $A$ bán kính $R_n$ cắt cạnh $AD$ tại $B_1$.
   - Lấy $A$ làm tâm dựng cung tròn bán kính $A_1 B_1$ cắt $AD$ tại $B_2$. Trong tam giác vuông $AA_1B_1$ ta có:
     $$AB_2^2 = A_1B_1^2 = AB_1^2 + AA_1^2 = R_n^2 + R_1^2.$$
   - Lần lượt lấy trên $AD$ các đoạn $AB_3 = A_2B_2$, $AB_4 = A_3B_3$, $\dots$, $AB_{n-1} = A_{n-2}B_{n-2}$. Chứng minh tương tự:
     $$AB_3^2 = R_n^2 + R_1^2 + R_2^2, \quad \dots, \quad AB_{n-1}^2 = R_n^2 + R_1^2 + \dots + R_{n-2}^2.$$
   - Khi đó:
     $$A_{n-1}B_{n-1}^2 = AB_{n-1}^2 + AA_{n-1}^2 = R_n^2 + R_1^2 + \dots + R_{n-1}^2 = R^2 \implies A_{n-1}B_{n-1} = R.$$

2. **Dựng hình tròn bán kính $R$ nằm trong hình vuông $ABCD$:**
   - *Cách 1:* Lấy $A$ làm tâm dựng cung tròn bán kính $R$ cắt $AB$ tại $E$ và $AD$ tại $F$. Lấy $E, F$ làm tâm dựng hai cung tròn bán kính $R$ cắt nhau tại điểm thứ hai $Q$ khác $A$ (nằm trong $ABCD$). Dựng hình tròn $(Q; R)$ ta được hình tròn cần tìm.
   - *Cách 2 (chỉ dùng compa dựng tâm $O$ của hình vuông $ABCD$, theo bạn Nguyễn Trường Toán, lớp 11, Mê Linh, Vĩnh Phúc và bạn Nguyễn Chương Thạch, 9B, THCS Đặng Thai Mai, Vinh, Nghệ An):*
     - Dựng hai đường tròn $(A; AC)$ và $(C; 1)$; chúng cắt nhau tại $M$ và $N$.
     - Dựng hai đường tròn $(M; 1)$ và $(N; 1)$; giao điểm thứ hai $O$ khác $C$ của hai đường tròn này chính là tâm của hình vuông đơn vị $ABCD$.
     - Cuối cùng dựng hình tròn tâm $O$, bán kính $R$ đã xác định ở trên.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/265/figures/fig-14-1.svg' | relative_url }}" alt="Cách dựng tâm O của hình vuông đơn vị ABCD chỉ bằng compa">
  <figcaption>Dựng tâm $O$ của hình vuông đơn vị $ABCD$ chỉ bằng compa</figcaption>
</figure>
