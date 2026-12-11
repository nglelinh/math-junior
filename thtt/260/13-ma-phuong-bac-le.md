---
layout: thtt_article
title: "Ma phương bậc lẻ"
slug: "13-ma-phuong-bac-le"
section: "Lịch sử toán học"
author: "Nguyễn Danh Ninh (Hà Đông, Hà Tây)"
issue: 260
month: "02"
year: 1999
magazine_pages: "22"
pages: "22"
lang: vi
permalink: /thtt/260/13-ma-phuong-bac-le/
---

## 1. Ma phương bậc lẻ

Một bảng ô vuông gồm $n$ hàng, $n$ cột chứa $n \times n$ số tự nhiên liên tiếp bắt đầu từ $1$ đến $n^2$, mỗi số điền vào một ô sao cho khi cộng các số ở mỗi hàng ngang, cột dọc, đường chéo thì cùng được số $a$ gọi là *ma phương bậc $n$*.

Số $a$ gọi là *hằng số* của ma phương đó. Khi $n$ lấy giá trị lẻ, ta gọi là *ma phương bậc lẻ*.

Ta gọi số $(n^2 + 1) : 2$ là số trung ương (số ở chính giữa của bộ số từ $1$ đến $n^2$), thì:
$$a = (n^2 + 1) : 2 \times n.$$

**Thí dụ:**
- a) Các bảng ô gồm $3$ hàng, $3$ cột mỗi ô điền một số từ $1$ đến $9$ có tính chất trên gọi là ma phương bậc $3$. Hằng số của ma phương bậc $3$ đó là $(9 + 1) : 2 \times 3 = 15$.
- b) Các bảng ô gồm $5$ hàng, $5$ cột mỗi ô điền một số từ $1$ đến $25$ ($5 \times 5 = 25$) có tính chất trên gọi là ma phương bậc $5$. Hằng số của ma phương bậc $5$ đó là $(25 + 1) : 2 \times 5 = 65$.

## 2. Lập ma phương bậc lẻ bằng cách kẻ thêm ô phụ

Các dân tộc Á đông đã biết đến ma phương từ rất sớm — trước Công nguyên — như Trung Quốc, Ấn Độ. Người Ả Rập biết đến ma phương từ thế kỷ thứ 9. Mãi đến thế kỷ 15, một giáo sĩ người Hy Lạp tên là Moscopoulos ở thành Contantinople học được ma phương ở Á Đông mang về châu Âu và lập tức được các nhà toán học châu Âu nghiên cứu, tìm ra nhiều cách giải khác nhau. Cách kẻ thêm ô phụ là một trong các cách giải và cũng có tới mấy cách kẻ ô phụ khác nhau.

Sau đây là cách kẻ ô phụ dễ nhớ và dễ thực hiện nhất.

**Thí dụ:** Với ma phương bậc $3$, ta kẻ ô phụ và giải như sau (hình 1a). Các số ở ô phụ được điền vào các ô còn trống của ma phương như hình 1b tức là tịnh tiến các số nằm ngoài ma phương đến ô thứ $3$ trong ma phương.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/260/figures/fig-13-ma-phuong-3.svg' | relative_url }}" alt="Ma phương bậc 3 kẻ ô phụ (Hình 1a và 1b)">
  <figcaption>Hình 1(a) và 1(b): Lập ma phương bậc 3 bằng cách kẻ thêm ô phụ</figcaption>
</figure>

Ta cũng có thể điền các số ở ô phụ theo các hướng khác nhau rồi tịnh tiến tương tự như hình 1(b). Tuy nhiên tất cả các cách điền trên đều nhận được bằng cách xuất phát từ một ma phương ở hình 1(b) rồi lấy đối xứng qua bốn trục đối xứng của hình vuông.

Với bảng ô gồm $5$ hàng, $5$ cột và $25$ số lẻ liên tiếp từ $1$ đến $49$, ta kẻ và điền ô phụ để có ma phương bậc $5$ như sau: Từ hình 2(a) ta tịnh tiến các số nằm ngoài ma phương đến ô thứ $5$ trong ma phương sẽ được ma phương bậc $5$ như hình 2(b). Hằng số của ma phương bậc $5$ này là:
$$(1 + 49) : 2 \times 5 = 125.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/260/figures/fig-13-ma-phuong-5.svg' | relative_url }}" alt="Ma phương bậc 5 với 25 số lẻ từ 1 đến 49 (Hình 2a và 2b)">
  <figcaption>Hình 2(a) và 2(b): Lập ma phương bậc 5 từ 25 số lẻ liên tiếp từ 1 đến 49</figcaption>
</figure>

Cách kẻ và điền ô phụ trên vận dụng chung cho tất cả các ma phương bậc lẻ và chỉ cần lập một ma phương mỗi bậc rồi sau đó lấy đối xứng qua $4$ trục hình vuông ta được các ma phương có cùng hằng số đó.

## Bài tập vận dụng

Cho bộ số gồm $49$ số sau:
$$1, 2, 3, 4, 5, 6, 7,\; 10, 11, 12, 13, 14, 15, 16,\; 19, 20, 21, 22, 23, 24, 25,\; 28, 29, 30, 31, 32, 33, 34,$$
$$37, 38, 39, 40, 41, 42, 43,\; 46, 47, 48, 49, 50, 51, 52,\; 55, 56, 57, 58, 59, 60, 61.$$

Hãy lập ma phương bậc $7$ theo cách kẻ ô phụ.
