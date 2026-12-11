---
layout: thtt_article
title: "Chứng minh một định lí trong bài đường tiệm cận (Giải tích 12 CCGD)"
slug: "07-chung-minh-mot-dinh-li-trong-bai-duong-tiem-can"
section: "Ống kính cải cách dạy và học toán"
author: "Lê Đình Châu"
issue: 208
month: "10"
year: 1994
magazine_pages: "14"
pages: "14"
lang: vi
permalink: /thtt/208/07-chung-minh-mot-dinh-li-trong-bai-duong-tiem-can/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/208/photos/ong-kinh-cai-cach.webp' | relative_url }}" alt="Mục Ống kính cải cách dạy và học toán — THTT Số 208">
</figure>

Trong chương trình Giải tích 12 Cải cách giáo dục (CCGD), cả ba bộ sách giáo khoa đều trình bày định lí cơ bản sau về đường tiệm cận:

> **Định lí:** Gọi $(C)$ là đồ thị của hàm số $y = f(x)$, giả sử $x$ có thể dần tới vô cực. Điều kiện cần và đủ để đường thẳng $(D)$ có phương trình $y = ax + b$ là đường tiệm cận của $(C)$ là:
>
> $$\lim_{x \to \infty} \big[f(x) - (ax + b)\big] = 0.$$

Tuy cách trình bày ở mỗi bộ sách có khác nhau, phép chứng minh truyền thống thường phải dựa vào hình vẽ minh họa đường thẳng $D$ cùng đường cong $(C)$ chưa xác định rõ và xét góc nhọn $\alpha$ tạo bởi trục hoành và đường thẳng $D$.

Vì học sinh lớp 12 đã được học công thức khoảng cách trong Hình học giải tích, có thể chứng minh định lí trên gọn gàng như sau:

**Chứng minh:** Lấy điểm $M(x, f(x)) \in (C)$, gọi $H$ là hình chiếu vuông góc của $M$ lên đường thẳng $D : ax - y + b = 0$. Khi đó khoảng cách từ $M$ đến $D$ là:

$$MH = \frac{|ax - f(x) + b|}{\sqrt{a^2 + 1}}.$$

Theo định nghĩa, $D$ là đường tiệm cận của $(C)$ khi và chỉ khi $\lim_{x \to \infty} MH = 0$, tức là:

$$\lim_{x \to \infty} \frac{|ax - f(x) + b|}{\sqrt{a^2 + 1}} = 0 \iff \lim_{x \to \infty} \big[ax - f(x) + b\big] = 0.$$

**Nhận xét:** Với cách chứng minh này, ta không cần đặt điều kiện $a \ne 0$ như ở một số sách giáo khoa; khi $a = 0$, đường thẳng $D$ chính là tiệm cận ngang của $(C)$. Nhờ vậy định lí áp dụng thống nhất cho cả hai trường hợp đường tiệm cận ngang và đường tiệm cận xiên.
