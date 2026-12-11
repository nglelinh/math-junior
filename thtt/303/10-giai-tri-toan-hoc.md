---
layout: thtt_article
title: "Giải trí toán học: Một bài toán của Einstein — Số chẵn hay số lẻ?"
slug: "10-giai-tri-toan-hoc"
section: "Giải trí toán học"
author: "Hồng Quang, Nguyễn Văn Thiêm, THTT"
issue: 303
month: "09"
year: 2002
magazine_pages: "23"
pages: "23"
lang: vi
permalink: /thtt/303/10-giai-tri-toan-hoc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/303/photos/banner-giai-tri.webp' | relative_url }}" alt="Chuyên mục Giải trí toán học">
</figure>

## Giải đáp: Một bài toán của Einstein

Gọi $a_1, a_2, \dots, a_9$ là $9$ số từ $1$ đến $9$ đặt trong các vòng tròn như hình vẽ, đồng thời gọi $T$ là tổng các số ở ba đỉnh của một tam giác đều nào đó. Khi đó:
$$7T = 2(a_1 + a_2 + \dots + a_9) + (a_7 + a_8 + a_9) \implies T = 15.$$
Do đó $(a_1 + a_2 + a_9) + (a_3 + a_8 + a_4) = 30$ và $(a_2 + a_3 + a_7) + (a_7 + a_8 + a_9) = 30$, suy ra:
$$a_1 + a_4 = 2a_7 \qquad (1)$$
$\implies a_1 + a_4$ là số chẵn hay $a_1, a_4$ cùng tính chẵn lẻ, tương tự mỗi cặp số $(a_2, a_5),\; (a_6, a_3)$ có cùng tính chẵn lẻ.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/303/figures/fig-einstein-model.svg' | relative_url }}" alt="Sơ đồ 9 vòng tròn bài toán của Einstein">
</figure>

Nhận thấy từ $1$ đến $9$ có $5$ số lẻ, $4$ số chẵn, nên các số ở $3$ cặp $(a_1, a_4),\; (a_2, a_5),\; (a_3, a_6)$ không thể đều lẻ, hay có ít nhất một cặp mà cả hai số đều chẵn.

Nếu có hai trong ba cặp nói trên là cặp chẵn, giả sử đó là $(a_1, a_4);\; (a_2, a_5)$ thì $a_3, a_6, a_7, a_8, a_9$ lẻ. Vì $a_5 + a_6 + a_7 = 15$, và $a_6 + a_7$ là số chẵn nên $a_5$ lẻ (vô lí). Vậy chỉ có đúng một cặp trong $3$ cặp $(a_1, a_4),\; (a_2, a_5),\; (a_3, a_6)$ là cặp chẵn. Giả sử đó là $(a_1, a_4)$, lúc đó $a_2, a_3, a_5, a_6$ là các số lẻ. Mặt khác $a_1 + a_2 + a_9 = 15,\; a_3 + a_4 + a_8 = 15 \implies a_8, a_9$ là các số chẵn $\implies a_7$ là số lẻ. Cũng từ giả thiết bài toán, ta có:
$$(a_2 + a_3 + a_7) + (a_6 + a_5 + a_7) = 30 \implies (a_2 + a_3 + a_5 + a_6 + a_7) + a_7 = 30$$
$$\implies (1 + 3 + 5 + 7 + 9) + a_7 = 30 \implies a_7 = 5.$$
Từ $(1) \implies a_1 + a_4 = 10 = a_8 + a_9$. Vì $a_1, a_4, a_8, a_9$ là các số chẵn, nghĩa là $a_1, a_4, a_8, a_9 \in \{2, 4, 6, 8\}$ nên có $4$ cách điền cơ bản như dưới đây (nếu ta quay quanh tâm tam giác $a_7a_8a_9$ các góc $\alpha = 120^\circ,\; \beta = 240^\circ$ thì được tất cả $24$ cách điền số).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/303/figures/fig-einstein-4-solutions.svg' | relative_url }}" alt="4 cách điền số cơ bản của bài toán Einstein">
  <figcaption>Bốn cách điền số cơ bản (mỗi tam giác đều có tổng 3 đỉnh bằng 15).</figcaption>
</figure>

*(Các bạn có lời giải tốt hơn cả: Thân Anh Đức, Trần Mạnh Cường, Phan Thị Kim Hoa, Nguyễn Dựng, Khổng Minh Thảo).* — **Hồng Quang**

---

## Số chẵn hay số lẻ?

Bạn Thương viết tất cả các số nguyên từ $1$ đến $2002$. Sau đấy thay hai số nào đó bởi hiệu của chúng. Trong những số mới này, bạn ấy lại thay hai số nào đó bằng hiệu của chúng. Cứ thay như vậy mãi thì cuối cùng chỉ còn một số. *Sau 1 phút* bạn có thể cho biết số cuối cùng Thương nhận được là số chẵn hay lẻ không?

— **Nguyễn Văn Thiêm** *(Hà Nội)*

---

## Đón đọc THTT số 304 (10/2002)

- Các bạn sẽ biết lời giải đáp Cuộc thi Vui hè 2002 của THTT cùng với danh sách các bạn được giải.
- Hướng dẫn giải đề thi chọn học sinh giỏi toán THPT toàn quốc 2002.
- Cách lập ma phương bậc chẵn.
- Nét đẹp của phương trình thuận nghịch.
- Hướng dẫn giải đề thi tuyển sinh lớp 10 PTCTT trường ĐHKHTN – ĐHQG Hà Nội.
- Những lưu ý khi giải đề thi tuyển sinh đại học, cao đẳng khối B năm 2002.

*Các bạn nhớ đặt mua THTT quý IV nhé!* — **THTT**
