---
layout: thtt_article
title: "Những số ngẫu nhiên của bài toán Collatz"
slug: "11-nhung-so-ngau-nhien-cua-bai-toan-collatz"
section: "Bạn có biết?"
author: "Phan Thanh Quang (Theo Benoît Rittaud, trong La Recherche)"
issue: 455
month: "05"
year: 2015
magazine_pages: "28"
pages: "28"
lang: vi
permalink: /thtt/455/11-nhung-so-ngau-nhien-cua-bai-toan-collatz/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/455/photos/header-ban-co-biet.webp' | relative_url }}" alt="Bạn có biết?">
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/455/photos/collatz-portrait.webp' | relative_url }}" alt="Lothar Collatz (1910–1990)">
  <figcaption>Lothar Collatz (1910 – 1990)</figcaption>
</figure>

Năm 1930 nhà Toán học Đức Lothar Collatz đã đề ra một bài toán đơn giản: Xuất phát từ số tự nhiên $n$ khác không, áp dụng phép toán sau:

- Nếu $n$ là số chẵn, chia $n$ cho $2$, có $\dfrac{n}{2}$.
- Nếu $n$ là số lẻ, nhân $n$ với $3$, cộng $1$, rồi chia cho $2$, tức có $\dfrac{3n + 1}{2}$.

Rồi lại tiếp tục áp dụng phép toán đó với số mới thu được. Ví dụ, bắt đầu từ $28$, ta có dãy:

$$28 - 14 - 7 - 11 - 17 - 26 - 13 - 20 - 10 - 5 - 8 - 4 - 2 - 1.$$

Khi đến $1$ rồi thì sẽ lặp chu trình $1 - 2 - 1 - 2 - 1 \dots$

**Giả thuyết Collatz** (còn gọi là bài toán Collatz) được phát biểu: *"Dù xuất phát từ số $n \in \mathbb{N}^*$ nào bất kỳ, rốt cuộc rồi cũng đi đến con số $1$."*

Thật không có bài toán nào mà đầu đề đơn giản như vậy, học sinh lớp 3 cũng hiểu được. Nhưng thật kì lạ, đến nay chưa ai chứng minh được mệnh đề ấy đúng với mọi $n \in \mathbb{N}^*$ hay tìm ra phản ví dụ. Nhiều nhà toán học tin rằng giả thuyết đúng, song tiến độ chứng minh vẫn rất chậm.

Chưa hết! Xuất phát từ $28$ chỉ qua $13$ bước đến $1$, nhưng xuất phát từ $27$ lại phải qua $71$ bước mới đến $1$. Số bước liên hệ với số xuất phát theo quy luật nào? Theo nhà toán học Paul Erdős, toán học hiện nay chưa đủ công cụ để giải quyết bài toán này. Thậm chí còn có giai thoại kì quái rằng bài toán này do KGB đặt ra để làm các nhà toán học Phương Tây tổn hao tâm lực mà không giải quyết được!

Hai nhà toán học Jeffrey Lagarias và Kannan Soundararajan ở Đại học Michigan lại quan tâm đến sự phân bố thống kê các chữ số đầu tiên của những số tạo thành bởi quy tắc Collatz. Chẳng hạn với dãy sinh từ $28$ ở trên, dãy chữ số đầu là:

$$2 - 1 - 7 - 1 - 1 - 2 - 1 - 2 - 1 - 5 - 8 - 4 - 2 - 1.$$

Họ đã chứng minh rằng nếu xuất phát từ một số rất lớn và xét các chữ số đầu ở phần đầu dãy, tần suất thống kê của các chữ số tuân theo **Luật Benford**: chữ số $1$ xuất hiện nhiều hơn chữ số $2$, chữ số $2$ nhiều hơn chữ số $3$,... (chữ số càng nhỏ tần suất càng lớn — quy luật từng được xác nhận thực tế ở bảng giá hàng hóa trong catalogue). Điều đáng chú ý là dù dãy Collatz sinh ra bởi một quy tắc hoàn toàn tất định, dãy chữ số đầu của nó lại mang dáng dấp ngẫu nhiên theo luật Benford — một bước nhỏ giúp hiểu thêm cấu trúc của "bài toán mẹ Collatz" vẫn còn bỏ ngỏ.
