---
layout: thtt_article
title: "Giải trí toán học: Giải đáp bài «Chỉ một lần cân» — Viết số trong hình vuông"
slug: "12-giai-tri-toan-hoc"
section: "Giải trí toán học"
author: "Bình Phương, Ngân Hồ"
issue: 256
month: "10"
year: 1998
magazine_pages: "Bìa 4"
pages: "Bìa 4"
lang: vi
permalink: /thtt/256/12-giai-tri-toan-hoc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/256/photos/banner-giai-tri.webp' | relative_url }}" alt="Chuyên mục Giải trí toán học">
</figure>

## Giải đáp bài «Chỉ một lần cân»

Ta ghi dấu các hòm tiền từ $1$ đến $5$ bởi $\text{I, II, III, IV, V}$. Lấy trong mỗi hòm một số đồng tiền theo quy tắc:
- Số đồng tiền lấy ra ở mỗi hòm là khác nhau.
- Số đồng tiền lấy ra ở bất kì hòm nào đều không là tổng của $2$ hay nhiều số đồng tiền lấy ra ở các hòm còn lại.

Cụ thể từ các hòm $\text{I, II, III, IV, V}$ ta lấy ra tương ứng $1, 2, 4, 8, 16$ đồng tiền.

Đem $31$ đồng tiền này *(lưu ý: bản in gốc ghi nhầm là $28$ đồng tiền và $280\text{g}$, thực tế $1 + 2 + 4 + 8 + 16 = 31$ đồng tiền và tổng khối lượng tiền thật là $10 \times 31 = 310\text{g}$)* lên cân ở một chiếc cân bàn chính xác. Giả sử ta được trọng lượng là $P$. Nếu $31$ đồng tiền này là thật cả thì trọng lượng sẽ là $10 \times 31 = 310\text{g}$. Như vậy $K = P - 310$ sẽ là số các đồng tiền giả (vì trọng lượng các đồng tiền giả là $11\text{g}$). Ta phân tích $K$ thành:
$$K = a \cdot 1 + b \cdot 2 + c \cdot 4 + d \cdot 8 + e \cdot 16$$
trong đó $a, b, c, d, e$ chỉ lấy các giá trị hoặc bằng $0$ hoặc bằng $1$. Vậy hòm nào ứng với các giá trị bằng $1$ của $a, b, c, d, e$ thì hòm ấy là tiền giả.

Thí dụ $K = 5 = 1 + 4$, tức $a = 1$, $c = 1$ còn $b = d = e = 0$. Nghĩa là các hòm $\text{I}$ và $\text{III}$ là tiền giả.

**Nhận xét.** Rất nhiều bạn có đáp án tốt như trên.

*BÌNH PHƯƠNG*

## Viết số trong hình vuông

Trong hình vuông bên có ghi sẵn hai số $19$ và $12$ nhắc ta nhớ đến ngày *Toàn quốc kháng chiến*. Các bạn hãy viết $14$ số tự nhiên từ $4$ đến $18$ (trừ số $12$ đã có) vào các ô còn lại của hình vuông sao cho tổng các số ở mỗi hàng ngang, mỗi hàng dọc và mỗi đường chéo đều bằng nhau.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/256/figures/fig-12-viet-so-hinh-vuong.svg' | relative_url }}" alt="Hình vuông 4x4 với hai ô đầu ghi số 19 và 12">
  <figcaption>Bảng hình vuông $4 \times 4$ trong bài «Viết số trong hình vuông»</figcaption>
</figure>

*NGÂN HỒ*
