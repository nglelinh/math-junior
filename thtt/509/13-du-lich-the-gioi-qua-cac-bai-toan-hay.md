---
layout: thtt_article
title: "Du lịch thế giới qua các bài toán hay (Bài 38 & Bài 40)"
slug: 13-du-lich-the-gioi-qua-cac-bai-toan-hay
section: "Du lịch thế giới qua các bài toán hay"
author: "Như Hoàng & Hoàng Chi (Hà Nội)"
issue: 509
month: "11"
year: 2019
magazine_pages: "46"
pages: [48]
lang: vi
permalink: /thtt/509/13-du-lich-the-gioi-qua-cac-bai-toan-hay/
---

<figure class="thtt-fig">
<img src="{{ '/public/thtt/509/photos/header-du-lich-the-gioi.webp' | relative_url }}" alt="Mục Du lịch thế giới qua các bài toán hay">
</figure>

Trong bài kỳ này là lời giải bài toán được đưa ra trong phần bài tập đề nghị ở TH&TT số 507, T9.2019.

**BÀI 38** *($\pi$ in sky, issue 20, 2017)*. *Tìm hai chữ số tận cùng của số $2^{2016} + 2^{2017}$.*

**Lời giải.** *Cách 1.* Ta viết số đã cho dưới dạng:

$$2^{2016} + 2^{2017} = 2^{2016}(1 + 2) = 3 \cdot 2^{2016} = 3 \cdot 2^{16} \cdot 2^{2000} = 3 \cdot 2^{16} \cdot (2^{20})^{100}.$$

Hai chữ số cuối của số $2^{16} = 2^8 \cdot 2^8$ là 36; hai chữ số cuối của số $2^{20} = (1024)^2$ là 76. Nếu một số có hai chữ số tận cùng là 76 thì lũy thừa với số mũ nguyên dương tùy ý của số đó cũng có hai chữ số tận cùng là 76. Vậy hai chữ số tận cùng của số $(2^{20})^{100}$ là 76.

Từ hai chữ số tận cùng của số $3 \cdot 2^{16}$ là 08 và hai chữ số tận cùng của số $(2^{20})^{100}$ là 76 suy ra hai chữ số tận cùng của số $2^{2016} + 2^{2017}$ là 08.

*Cách 2.* Ta có: $2^{10} = 1024 \equiv (-1) \pmod{25} \Rightarrow (2^{10})^{201} \equiv -1 \pmod{25}\; (1)$. Lại có $2^4 = 16 \equiv -9 \pmod{25}\; (2)$. Từ (1) và (2) suy ra $2^{2014} \equiv 9 \pmod{25} \Rightarrow 2^{2016} = 2^2 \cdot 2^{2014} = 2^2(25k + 9) = 100k + 36\; (k \in \mathbb{N}) \Rightarrow 2^{2016} \equiv 36 \pmod{100}\; (3) \Rightarrow 2^{2017} = 2 \cdot 2^{2016} \equiv 72 \pmod{100}\; (4)$.

Từ (3) và (4) suy ra $2^{2016} + 2^{2017} \equiv 36 + 72 \equiv 08 \pmod{100}$. Vậy hai chữ số tận cùng của số $2^{2016} + 2^{2017}$ là 08.

*Như Hoàng (Hà Nội)*

## BÀI TẬP ĐỀ NGHỊ

**Bài 40.** *Cho lục giác lồi $ABCDEF$ sao cho $AB = BC,\; CD = DE,\; EF = FA$. Chứng minh rằng*

$$\frac{BC}{BE} + \frac{DE}{DA} + \frac{FA}{FC} \ge \frac{3}{2}.$$

*Khi nào đẳng thức xảy ra.*

*Hoàng Chi (Hà Nội)*

## Math Jokes

A math professor, a native Texan, was asked by one of his students: *"What is mathematics good for?"*

He replied: *"This question makes me sick. If you show someone the Grand Canyon for the first time, and he asks you: 'What's it good for?' what would you do? Well, you'd kick that guy off the cliff!"*
