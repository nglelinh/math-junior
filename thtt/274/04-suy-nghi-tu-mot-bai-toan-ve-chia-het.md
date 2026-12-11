---
layout: thtt_article
title: "Suy nghĩ từ một bài toán về chia hết"
slug: "04-suy-nghi-tu-mot-bai-toan-ve-chia-het"
section: "Dành cho Trung học cơ sở"
author: "Nguyễn Thế Bình (GV trường PT chuyên Hà Giang)"
issue: 274
month: "04"
year: 2000
magazine_pages: "4"
pages: "4"
lang: vi
permalink: /thtt/274/04-suy-nghi-tu-mot-bai-toan-ve-chia-het/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/274/photos/banner-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho các bạn Trung học cơ sở">
</figure>

Rèn luyện khả năng khái quát hóa, đặc biệt hóa là điều hết sức quan trọng, nó giúp ta hiểu một cách sâu sắc và bản chất hơn những sự việc và hiện tượng đang khảo sát. Bài viết này sẽ trao đổi vài hướng phát triển của một bài toán về chia hết dành cho học sinh lớp 6. Trong kì thi chọn học sinh giỏi toán THCS toàn quốc năm 1981 có bài toán:

*Chứng minh rằng chữ số tận cùng của các số tự nhiên $n$ và $n^5$ là như nhau.*

Để giải bài toán này chỉ cần chứng minh $P = (n^5 - n) \vdots 10$.

Ta có thể biến đổi $P$ như sau:
$$\begin{aligned}
P &= n^5 - n = n(n^4 - 1) = n(n - 1)(n + 1)(n^2 + 1) \qquad (*) \\
&= n(n - 1)(n + 1)(n^2 - 4 + 5) \\
&= 5n(n - 1)(n + 1) + (n - 2)(n - 1)n(n + 1)(n + 2). \qquad (**)
\end{aligned}$$

Chú ý rằng: *Trong $k$ số tự nhiên liên tiếp bao giờ cũng tồn tại số chia hết cho $k$.* Từ đó mỗi số hạng trong $(**)$ chia hết cho $2$ và $5$ nên $P \vdots 10$ với mọi $n \in \mathbb{N}^*$.

Liệu $P = n^5 - n$ có thể chia hết cho số lớn hơn $10$ không?

Áp dụng điều trên vào $(*)$ thì $P$ chia hết cho $2, 3, 5$, mà ba số $2, 3, 5$ nguyên tố cùng nhau nên $P$ chia hết cho $2 \cdot 3 \cdot 5 = 30$. Ta khẳng định được:

**Bài toán 1.** *Chứng minh rằng $n^5 - n$ chia hết cho $30$ với số tự nhiên $n$ bất kì.*

Dễ thấy trong $2$ số chẵn liên tiếp thì có một số chia hết cho $2$ và một số chia hết cho $4$ nên: *Tích $2$ số chẵn liên tiếp chia hết cho $8$.*

Nếu trong giả thiết trên cho $n$ là số lẻ thì từ $(*)$ có $(n - 1)(n + 1)$ chia hết cho $8$, còn $n^2 + 1$ là số chẵn nên $P \vdots 16$, do đó $P \vdots 3 \cdot 5 \cdot 16 = 240$. Ta có:

**Bài toán 2.** *Chứng minh rằng $n^5 - n$ chia hết cho $240$ với số tự nhiên $n$ lẻ bất kì.*

Biểu thức $P = n^5 - n$ cần thay đổi như thế nào để nó chia hết cho $240$ cả khi $n$ là số chẵn?

Ta thấy $n$ chẵn thì:
$$n^4 \vdots 16 \implies n^4(n^4 - 1) \vdots 16 \cdot 3 \cdot 5 = 240.$$

Kết hợp với bài toán 2 ta có $n^4(n^4 - 1) \vdots 240$ hay là có:

**Bài toán 3.** *Chứng minh rằng $n^8 - n^4$ chia hết cho $240$ với số tự nhiên $n$ bất kì.*

Từ bài này có thể rút ra hệ quả sau:

**Bài toán 4.** *Chứng minh rằng với bất kì số tự nhiên $n$ thì $n^m(n^4 - 1)$ chia hết cho $240$ với mọi $m \ge 4$.*

Có thể mở rộng bài toán trên cho tổng của nhiều số tự nhiên.

**Bài toán 5.** *Cho $m, n$ và $a_1, a_2, \dots, a_n$ là các số tự nhiên. Chứng minh rằng: Tổng $a_1^m + a_2^m + \dots + a_n^m$ chia hết cho $120$ khi và chỉ khi tổng $a_1^{m+4} + a_2^{m+4} + \dots + a_n^{m+4}$ chia hết cho $120$.*

*Hướng dẫn giải:* Xét hiệu của hai tổng trên.

## Các bài tập áp dụng

**Bài 1.** Chứng minh rằng $n^8 - n^6 - n^4 + n^2$ chia hết cho $5760$ với số tự nhiên $n$ lẻ bất kì.

**Bài 2.** Chứng minh rằng $5^{4n+1} - 3^{4n+1} - 2$ chia hết cho $240$ với số tự nhiên $n$ bất kì.

**Bài 3.** Tìm số dư trong phép chia $2001^{1997} + 1997^{2001}$ cho $240$.

**Bài 4.** Tìm $7$ chữ số tận cùng của số $(1999^{1999} - 1999^{1995})(2001^{2001} - 2001^{1997})$.

> **Nhắn tin:** Các bạn đoạt giải trong các kì thi năm 1999 (Cuộc thi Toán và Vật lí năm 1998–1999, Cuộc thi Kỉ niệm 35 năm Tạp chí Toán học và Tuổi trẻ, Cuộc thi Mini Vui hè 99) hãy gửi gấp địa chỉ mới về Tòa soạn. — *THVTT*
