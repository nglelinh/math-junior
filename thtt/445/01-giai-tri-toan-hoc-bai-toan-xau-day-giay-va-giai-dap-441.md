---
layout: thtt_article
title: "Giải đáp «Giải nhất được thưởng √[n]{n}×10³ $» & Bài toán xâu dây giày"
slug: "01-giai-tri-toan-hoc-bai-toan-xau-day-giay-va-giai-dap-441"
section: "Giải trí Toán học"
author: "Hoàng Chi, Phi Phi"
issue: 445
month: "07"
year: 2014
magazine_pages: "Bìa 2"
pages: "Bìa 2"
lang: vi
permalink: /thtt/445/01-giai-tri-toan-hoc-bai-toan-xau-day-giay-va-giai-dap-441/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/445/photos/header-giai-tri.webp' | relative_url }}" alt="Giải trí toán học">
</figure>

## Giải đáp: Giải nhất được thưởng $\sqrt[n]{n} \times 10^3\text{\$}$

Mới đầu ai cũng tưởng $n$ càng lớn thì $\sqrt[n]{n}$ càng lớn, không ngờ với $n = 3$ thì sẽ được số tiền lớn nhất, tức là trong các số có dạng $\sqrt[n]{n}$ ($n \in \mathbb{N}, n > 1$) thì số $\sqrt[3]{3}$ là lớn nhất. Ta dùng phương pháp quy nạp để chứng minh mệnh đề này, tức là chứng minh: $\sqrt[3]{3} > \sqrt[n]{n} \Leftrightarrow 3^n > n^3$ với mọi $n \in \mathbb{N}, n > 1, n \ne 3$. Thật vậy:

Với $n = 2$ ta có: $\sqrt[3]{3} > \sqrt[2]{2} \Leftrightarrow 3^2 > 2^3$ (đúng); với $n = 4$ ta có: $\sqrt[3]{3} > \sqrt[4]{4} \Leftrightarrow 3^4 > 4^3 \Leftrightarrow 81 > 64$ (đúng).

Giả sử mệnh đề đúng với mỗi $n = k$, $k \in \mathbb{N}, k > 3$ nghĩa là $3^k > k^3$.

Ta cần chứng minh mệnh đề đúng với $n = k + 1$, tức là chứng minh $3^{k+1} > (k+1)^3$. Thật vậy, ta có:

$$3^{k+1} = 3 \cdot 3^k > 3 \cdot k^3 = k^3 + k^3 + \frac{1}{3}k^3 + \frac{2}{3}k^3 > k^3 + 3k^2 + \frac{1}{3} \cdot 3 \cdot 3 \cdot k + \frac{2}{3} \cdot 3 \cdot 3 \cdot 3 > k^3 + 3k^2 + 3k + 1 = (k+1)^3.$$

Vậy mệnh đề đúng với mọi $n \in \mathbb{N}, n > 3$. Do đó nếu được giải nhất, ta sẽ chọn $n = 3$, khi đó sẽ được số tiền lớn nhất là $\sqrt[3]{3} \cdot 10^3\text{\$}$.

**Nhận xét.** Khen ngợi em *Trần Duy Quân*, 11T1, THPT chuyên Nguyễn Bỉnh Khiêm, **Vĩnh Long** có lời giải đúng cho bài này.

*HOÀNG CHI*

## Bài toán xâu dây giày

*Nhân ngày hội bóng đá thế giới WORLD CUP BRASIL 2014, mời các bạn giải bài toán xâu dây giày.*

Một chiếc giày vải thể thao có 8 lỗ để xâu dây, dây xâu vào lỗ số (1), đi xuống dưới, xâu qua mỗi lỗ chỉ một lần, và đi ra lỗ số (2). Nhìn từ bên trên ở hình vẽ, dây giày đã nối lỗ số (4) với lỗ số (3); lỗ số (6) với lỗ số (5); lỗ số (8) với lỗ số (7) và dây đã kéo căng khép gần kín hai mép vải ở giữa. Ở bên dưới, dây giày phải xâu từ lỗ ở hàng lẻ sang lỗ ở hàng chẵn. Hãy chỉ ra *kiểu xâu dây*, tức là *thứ tự* xâu dây đi khuất bên dưới hình vẽ (với ba lần nối bên trên đã biết), sao cho đoạn dây từ lỗ (1) đến lỗ (2) là ngắn nhất. Bạn hãy giải thích cách xâu dây như thế.

*PHI PHI*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/445/figures/xau-day-giay.svg' | relative_url }}" alt="Sơ đồ 8 lỗ xâu dây giày">
  <figcaption>Sơ đồ 8 lỗ xâu dây trên chiếc giày thể thao</figcaption>
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/445/photos/world-cup-ball.webp' | relative_url }}" alt="Trái bóng World Cup Brasil 2014">
  <figcaption>Minh họa World Cup Brasil 2014</figcaption>
</figure>
