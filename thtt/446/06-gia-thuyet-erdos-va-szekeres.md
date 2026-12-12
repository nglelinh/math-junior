---
layout: thtt_article
title: "Giả thuyết Erdös và Szekeres"
slug: "06-gia-thuyet-erdos-va-szekeres"
section: "Bạn có biết?"
author: "Vũ Đình Hòa (GV ĐHSP Hà Nội)"
issue: 446
month: "08"
year: 2014
magazine_pages: "15"
pages: "15"
lang: vi
permalink: /thtt/446/06-gia-thuyet-erdos-va-szekeres/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/446/photos/header-ban-co-biet.webp' | relative_url }}" alt="Bạn có biết?">
</figure>

Bài toán nổi tiếng của Erdös bắt nguồn từ một kết quả trong hình học tổ hợp do Esther Klein chứng minh năm 1932:

**Định lí 1 (E. Klein, 1932).** *Từ năm điểm bất kì trên mặt phẳng sao cho không có ba điểm nào thẳng hàng, luôn tồn tại bốn điểm là đỉnh của một tứ giác lồi.*

Từ kết quả này, Erdös và Szekeres đã độc lập chứng minh định lí tổng quát cho mọi $k \ge 4$:

**Định lí 2 (Erdös và Szekeres, 1935).** *Với mỗi số tự nhiên $k$ ($k \ge 4$), luôn tồn tại số nguyên dương $n(k)$ sao cho từ $n(k)$ điểm bất kì trên mặt phẳng không có ba điểm nào thẳng hàng, luôn tồn tại $k$ điểm là đỉnh của một $k$-giác lồi.*

Hai ông dự đoán giá trị chính xác của $n(k)$ bằng $2^{k-2} + 1$:

**Giả thuyết 1 (Erdös và Szekeres, 1935).** *Từ $2^{k-2} + 1$ ($k \in \mathbb{N}, k \ge 4$) điểm tùy ý trên mặt phẳng sao cho không có ba điểm nào thẳng hàng, luôn tồn tại $k$ điểm là đỉnh của một $k$-giác lồi.*

Trường hợp $k = 4$ chính là Định lí 1 ($n(4) = 5$). Trường hợp $k = 5$ được chứng minh bởi Endre Makai:

**Định lí 3 (Endre Makai).** *Từ chín điểm bất kì trên mặt phẳng không có ba điểm nào thẳng hàng, luôn tồn tại năm điểm là đỉnh của một ngũ giác lồi.*

Đồng thời, Endre Makai chỉ ra $n(5) = 9$ bằng một cấu hình 8 điểm trên mặt phẳng không chứa ngũ giác lồi nào.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/446/figures/makai-8-points.svg' | relative_url }}" alt="Ví dụ 8 điểm của Makai">
  <figcaption>Ví dụ 8 điểm của Makai không chứa ngũ giác lồi nào</figcaption>
</figure>

Trên Tạp chí Toán học và Tuổi trẻ số 33 (tháng 6/1967, tr. 14–16), Đoàn Hữu Dũng cũng đã công bố một chứng minh cho trường hợp $k = 5$. Đối với $k = 6$, năm 2006 G. Szekeres và L. Peters đã giải quyết bằng máy tính sau khoảng 300 giờ tính toán:

**Định lí 4 (G. Szekeres và L. Peters, 2006).** *Từ 17 điểm bất kì trên mặt phẳng không có ba điểm nào thẳng hàng, luôn tồn tại sáu điểm là đỉnh của một lục giác lồi.*

## Mở rộng về $k$-giác lồi rỗng

Một hướng mở rộng quan trọng của bài toán Erdös–Szekeres là xác định số $n(k, t)$ nhỏ nhất sao cho từ $n(k, t)$ điểm ở vị trí tổng quát luôn tồn tại một $k$-giác lồi chứa không quá $t$ điểm đã cho bên trong nó (trường hợp $t = 0$ gọi là $k$-giác lồi rỗng):

- Dễ kiểm tra $n(4, 0) = 5$.
- Harborth (1978) chứng minh $n(5, 0) = 10$.
- Horton (1983) chứng tỏ $n(k, 0)$ không tồn tại với mọi $k \ge 7$.
- Với $k = 6$: Nicolas (2007) chứng minh $n(6, 0) \le n(25)$, và Gerken (2008) cải thiện xuống $n(6, 0) \le n(9)$. Giá trị chính xác của $n(6, 0)$ vẫn còn mở, với giả thuyết:

**Giả thuyết 2.** $n(6, 0) = 30$.

Giả thuyết 1 và Giả thuyết 2 vẫn là những thách thức lớn của hình học tổ hợp hiện đại; bạn đọc có thể thử sức trước hết bằng việc tìm một lời giải ngắn gọn cho trường hợp $k = 5$ của Giả thuyết 1.
