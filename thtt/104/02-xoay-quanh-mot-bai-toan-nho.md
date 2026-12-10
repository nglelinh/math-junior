---
layout: thtt_article
title: "Xoay quanh một bài toán nhỏ"
slug: "02-xoay-quanh-mot-bai-toan-nho"
section: "Bạn đọc tìm tòi"
author: "Nguyễn Viết Thành (Đông Hà, Phúc Thọ, Nghi Lộc, Nghệ Tĩnh)"
issue: 104
month: 10
year: 1978
magazine_pages: "4"
lang: vi
permalink: /thtt/104/02-xoay-quanh-mot-bai-toan-nho/
---

Đã một năm qua, tôi tham gia sản xuất ở hợp tác xã, nhưng những bài toán mà tôi gặp khi còn ngồi trên ghế nhà trường vẫn sống trong tôi như một kỷ niệm không quên. Vì thế, ngoài những giờ lao động, tôi lại đến với các bài toán.

Năm trước, khi học bài: «Dựng hình bằng phương pháp đại số», thầy giáo đã ra cho chúng tôi bài toán sau:

**Bài toán 1.** Cho trước đoạn thẳng $a$. Hãy dựng bằng thước và com pa đoạn thẳng $a\sqrt[4]{2}$.

Tôi còn nhớ là khi đó, cả lớp chúng tôi đều chịu bó tay. Tại sao lại dựng được đoạn thẳng $a\sqrt[4]{2}$? Vì chúng tôi mới chỉ học cách dựng đoạn thẳng $a\sqrt{2}$ (khi biết đoạn thẳng $a$) thôi mà... Thời gian trôi đi, mà bài toán đó vẫn khi ẩn, khi hiện trong trí nhớ của tôi.

Đến nay, sau một thời gian loay hoay, tôi đã khám phá ra sự bí mật của bài toán 1 và thấy rằng cách dựng đoạn thẳng $a\sqrt[4]{2}$ là dựa trên việc có đoạn thẳng $a\sqrt{2}$.

Trước hết tôi cũng muốn nói thêm điều này: Trong lúc dựng đoạn thẳng $a\sqrt{2}$, tôi tìm thấy một điều thú vị là: dựa trên cách dựng đoạn thẳng $a\sqrt{2}$, ta sẽ dựng được đoạn thẳng $a\sqrt{3}$..., dựa trên cách dựng đoạn thẳng $a\sqrt{n-1}$, ta sẽ dựng được đoạn thẳng $a\sqrt{n}$ (hình 1).

<figure class="thtt-fig"><img src="{{ '/public/thtt/104/figures/fig01-xoan-oc-can-n.svg' | relative_url }}" alt="Hình 1: Cách dựng các đoạn thẳng a√2, a√3, a√4, ..., a√n"><figcaption>Hình 1</figcaption></figure>

Như vậy, từ việc giải bài toán đơn giản là dựng đoạn thẳng $a\sqrt{2}$, tôi đã giải được bài toán sau:

**Bài toán 2.** Cho trước đoạn thẳng $a$. Hãy dựng bằng thước và com pa đoạn thẳng $a\sqrt{n}$, với $n$ là số tự nhiên.

Bây giờ tôi trở lại bài toán 1.

Để ý rằng $(a\sqrt[4]{2})^2 = a^2\sqrt{2} = a \cdot a\sqrt{2}$, ta thấy $a\sqrt[4]{2}$ là trung bình nhân của hai đoạn $a$ và $a\sqrt{2}$. (Cách dựng chúng ta đều đã biết).

Tôi đi đến bài toán tổng quát sau:

**Bài toán 3.** Cho trước đoạn thẳng $a$. Hãy dựng bằng thước và com pa đoạn thẳng $a\sqrt[2^k]{2}$.

Để ý rằng

$$\left(a\sqrt[2^k]{2}\right)^2 = a \cdot a\sqrt[2^{k-1}]{2}$$

ta sẽ có lời giải của bài toán 3 (hình 2).

<figure class="thtt-fig"><img src="{{ '/public/thtt/104/figures/fig02-dung-can-bac-2k.svg' | relative_url }}" alt="Hình 2: Dựng các đoạn thẳng a√2, a căn bậc 4 của 2, a căn bậc 8 của 2 bằng trung bình nhân trên nửa đường tròn"><figcaption>Hình 2</figcaption></figure>

Từ các bài toán nói trên tôi tìm ra bài toán tổng quát hơn:

**Bài toán 4.** Cho trước đoạn thẳng $a$. Hãy dựng bằng thước và compa đoạn thẳng $a\sqrt[2^k]{n}$; với $n, k$ là các số tự nhiên.
