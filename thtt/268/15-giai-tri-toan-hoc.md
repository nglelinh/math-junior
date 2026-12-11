---
layout: thtt_article
title: "Giải trí toán học: Giải đáp bài «Điền số vào các ô tròn» — Cắt ghép hình — Nhớ một thời"
slug: "15-giai-tri-toan-hoc"
section: "Giải trí toán học"
author: "Bình Phương, Phạm Hùng, Nguyễn Công Quỳ"
issue: 268
month: "10"
year: 1999
magazine_pages: "Bìa 3"
pages: "Bìa 3"
lang: vi
permalink: /thtt/268/15-giai-tri-toan-hoc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/268/photos/banner-giai-tri.webp' | relative_url }}" alt="Chuyên mục Giải trí toán học">
</figure>

## Giải đáp bài «Điền số vào các ô tròn»

Kí hiệu các số trong mỗi ô tròn như Hình 1.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/268/figures/fig-15-hinh-1-2.svg' | relative_url }}" alt="Hình 1 và Hình 2 bài Điền số vào các ô tròn">
  <figcaption>Hình 1 (kí hiệu các ô tròn) và Hình 2 (một cách điền số thỏa mãn)</figcaption>
</figure>

Ta có tổng các số đó bằng $1 + 2 + \dots + 11 = 66$.

Gọi tổng của 3 số trên mỗi đoạn thẳng là $S$. Chú ý rằng $a$ thuộc 5 đoạn thẳng, $f$ và $g$ thuộc 3 đoạn thẳng, các số còn lại đều thuộc 2 đoạn thẳng.

Xét tổng các số trên 5 đoạn thẳng chứa $a$ ta được:
$$5S = 66 + 4a \implies 5S = 55 + 5a + 11 - a \implies 11 - a \text{ chia hết cho } 5.$$
Vì $1 \le a \le 11$ nên $a$ chỉ có thể bằng $1$ hoặc $6$ hoặc $11$ $(*)$.

Xét tổng các số trên 8 đoạn thẳng, không kể đường chéo $(ag)$ ta được:
$$8S = 2a + 2 \cdot 66 \implies 4S = a + 66 \quad (**)\implies a \text{ chẵn.}$$

Kết hợp với $(*)$ ta thấy $a = 6$. Từ $(**)$ có $S = 18$.

Từ đó ta đi tìm các cặp số thẳng hàng với $a$ với tổng bằng $S - a = 18 - 6 = 12$. Có 5 cặp số như thế:
$$12 = 1 + 11 = 2 + 10 = 3 + 9 = 4 + 8 = 5 + 7. \tag{***}$$

Với $(f, g) = (1, 11)$ thì $d + m = b + r = 17 = 10 + 7 = 9 + 8$ và $e + n = c + s = 7 = 2 + 5 = 3 + 4$ rồi chọn các số này sao cho $d + e = m + n = b + c = r + s = 12$ (xem 1 cách chọn trên Hình 2). Có 4 cách chọn như thế tương ứng với việc đổi vị trí từng cặp số sau (không xét đối xứng qua $ag$): $(d, e)$ và $(m, n)$, $(b, c)$ và $(r, s)$. Với $(f, g) = (11, 1)$ cũng có 4 cách chọn. Vì $(f, g)$ có thể lấy giá trị trong 5 cặp số $(***)$ nên có tất cả $8 \times 5 = 40$ cách điền số khác nhau.

Xét bài toán điền các số $1, 2, \dots, 22$ sao cho trên mỗi đoạn thẳng có 4 số. Kí hiệu các số từ $1$ đến $22$ bởi các chữ $a_1, a_2, \dots, a_{22}$, ta có:
$$a_1 + a_2 + \dots + a_{22} = 1 + 2 + \dots + 22 = 253.$$
Gọi tổng 4 số trong các ô tròn trên mỗi đường thẳng là $S$. Xét tổng tất cả các số trên 12 đoạn thẳng không kể đường chéo, trong đó $a_1$ thuộc 6 đoạn thẳng, ta có:
$$12S = 4a_1 + 2 \cdot 253 \implies 6S = 2a_1 + 253.$$
Vế trái là một số chẵn vế phải là một số lẻ, bài toán vô nghiệm, tức không có cách điền 22 số thỏa mãn đề bài.

**Nhận xét.** Có rất nhiều đáp án gửi tới, nhưng chỉ có một đáp án tốt là của bạn Đào Anh Tuấn, 12A1, PTTH CB, Sơn Tây, Hà Tây. — *BÌNH PHƯƠNG*

## Cắt ghép hình

Hãy cắt một miếng gỗ mỏng *hình vuông*, thành nhiều mảnh sao cho khi ghép các mảnh đó lại ta được một *hình tam giác cân*, trong mỗi trường hợp sau:
a) cắt thành 3 mảnh gồm 1 tam giác và 2 tứ giác bằng nhau.
b) cắt thành 4 mảnh gồm 1 tam giác vuông và 3 tứ giác.

*PHẠM HÙNG (Hà Nội)*

## Nhớ một thời

> Lấy toán làm vui suốt cả đời  
> Say mê mà chẳng viết nên lời  
> Xưa còn sung sức luôn làm toán  
> Nay đã nghỉ hưu, chưa hết thời  
> Bạn trẻ thông minh đâu kém cựa  
> Tài cao năng khiếu chả thua người  
> Ước mong Báo Toán là nơi hẹn  
> Tập hợp tài năng trẻ tuyệt vời

*NGUYỄN CÔNG QUỲ*
