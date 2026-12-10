---
layout: thtt_article
title: "Một số bài toán thi Vô địch Quốc tế lần thứ 21 (IMO 1979)"
slug: "06-thi-vo-dich-quoc-te-lan-thu-21"
section: "Toán học quốc tế"
category: "Toán học quốc tế"
author: "Tòa soạn"
issue: 110
month: 5
year: 1979
magazine_pages: "15–16"
pages: "Tr. 15–16"
lang: vi
permalink: /thtt/110/06-thi-vo-dich-quoc-te-lan-thu-21/
prev_url: /thtt/110/05-bai-toan-cat-ghep-hinh/
next_url: /thtt/110/
---

Như thường lệ, học sinh dự kỳ thi vô địch toán quốc tế năm nay phải giải $6$ bài toán (với số điểm tối đa là $40$) trong hai ngày thi, mỗi ngày giải ba bài toán trong $4$ giờ. Sau đây là các bài toán thi trong năm nay. Để bài báo khỏi quá dài, đối với mỗi bài toán chúng tôi chỉ đưa ra một cách giải, bạn đọc hãy suy nghĩ để tìm tòi ra các cách giải khác.

## Bài 1

*Cho những số tự nhiên $p$ và $q$ thỏa mãn đẳng thức:*

$$\frac{p}{q} = 1 - \frac{1}{2} + \frac{1}{3} - \frac{1}{4} + \dots - \frac{1}{1318} + \frac{1}{1319}.$$

*Chứng minh rằng $p \,\vdots\, 1979$.*

*(CHLB Đức đề nghị, 6 điểm).*

**Lời giải.** Ta có thể viết:

$$\begin{aligned}
\frac{p}{q} &= 1 + \frac{1}{2} + \frac{1}{3} + \dots + \frac{1}{1319} - 2\left(\frac{1}{2} + \frac{1}{4} + \dots + \frac{1}{1318}\right) \\
&= 1 + \frac{1}{2} + \frac{1}{3} + \dots + \frac{1}{1319} - \left(1 + \frac{1}{2} + \dots + \frac{1}{659}\right) \\
&= \frac{1}{660} + \frac{1}{661} + \dots + \frac{1}{1318} + \frac{1}{1319} \\
&= \frac{1979}{660 \cdot 1319} + \frac{1979}{661 \cdot 1318} + \dots + \frac{1979}{989 \cdot 990}.
\end{aligned}$$

Khi lấy mẫu số chung cho các phân số ở vế phải là $N = 660 \cdot 661 \cdots 1319$ thì ta có

$$\frac{p}{q} = \frac{1979 \cdot M}{N}.$$

$N$ là tích của các số nhỏ hơn $1979$ mà $1979$ là số nguyên tố nên khi đưa vế phải về phân số tối giản ta được $\dfrac{p}{q} = \dfrac{1979m}{n}$.

Vậy $p \,\vdots\, 1979$.

## Bài 2

*Cho một lăng trụ ngũ giác có hai đáy là $A_1A_2A_3A_4A_5$ và $B_1B_2B_3B_4B_5$. Người ta tô màu các cạnh đáy và tất cả các đoạn thẳng $A_iB_j$ ($i, j = 1, 2, \dots, 5$) bằng hai màu xanh và đỏ sao cho trong các tam giác có các cạnh được tô màu không có tam giác nào cả ba cạnh được tô cùng một màu.*

*Chứng minh rằng cả mười cạnh đáy phải được tô bằng cùng một màu.*

*(Bun-ga-ri đề nghị, 7 điểm).*

**Lời giải.** Để dễ trình bày bài lời giải, ta gọi chung các đoạn thẳng $A_iB_j$ ($i, j = 1, 2, \dots, 5$) là các *cạnh xiên* của lăng trụ. Nếu đỉnh $A_k$ chẳng hạn được nối với các đỉnh $B_j$ bằng $m$ cạnh xiên tô màu đỏ và $p = 5 - m$ cạnh xiên tô màu xanh thì ta nói $A_k$ có $m$ *cạnh xiên đỏ* và $p$ *cạnh xiên xanh*.

### 1. Ta chứng minh một tính chất cơ bản

**Tính chất.** *Trong tổng số $10$ cạnh xiên của hai đỉnh kề nhau trong một mặt đáy phải có ít nhất $5$ cạnh xiên khác màu với cạnh nối hai đỉnh đó.*

*Chứng minh:* Nếu hai đỉnh kề nhau $A_r, A_s$ của đáy $A_1A_2A_3A_4A_5$ (gọi là đáy $A$) chẳng hạn có nhiều hơn $5$ cạnh xiên cùng màu với cạnh $A_rA_s$ thì sẽ tìm được (ít nhất một) đỉnh $B_k$ của đáy $B_1B_2B_3B_4B_5$ (gọi là đáy $B$) sao cho các cạnh xiên $B_kA_r$ và $B_kA_s$ cùng màu với $A_rA_s$. Tam giác $B_kA_rA_s$ có ba cạnh cùng màu sẽ không thỏa mãn điều kiện tô màu. Từ đó suy ra điều phải chứng minh.

### 2. Ta chứng minh cả 5 cạnh của một đáy lăng trụ phải được tô cùng một màu

Thật vậy, giả sử ngược lại ta dùng hai màu để tô các cạnh của đáy $A$, thế thì sẽ tìm được hai cạnh kề nhau có màu khác nhau. Vì có thể đánh số lại các đỉnh nên có thể giả sử $A_1A_2$ đỏ và $A_2A_3$ xanh (hình 1). Xét các trường hợp sau:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/110/figures/fig-06-h1.svg' | relative_url }}" alt="Hình 1: Đáy ngũ giác A1A2A3A4A5 với cạnh A1A2 màu đỏ (đ) và A2A3 màu xanh (x)">
  <figcaption>Hình 1</figcaption>
</figure>

**a) Trường hợp $A_2$ có ít nhất $4$ cạnh xiên cùng màu.**

Nếu $A_2$ có ít nhất $4$ cạnh xiên xanh thì $B$ có ít nhất $3$ cạnh đỏ. Trong khi đó từ tính chất cơ bản suy ra $A_3$ có ít nhất $4$ cạnh xiên đỏ, do đó $B$ có ít nhất $3$ cạnh xanh. $B$ có $5$ cạnh mà có ít nhất $3$ cạnh đỏ và $3$ cạnh xanh, vô lí.

Nếu $A_2$ có ít nhất $4$ cạnh xiên đỏ thì lý luận tương tự bằng cách thay $A_3$ bằng $A_1$ cũng đi đến điều vô lí.

Như vậy trường hợp a) không xảy ra.

**b) Trường hợp $A_2$ chỉ có $3$ cạnh xiên cùng màu.**

Giả sử $A_2$ có $3$ cạnh xiên xanh. Bây giờ xem mỗi cạnh xiên $A_2B_j$ có màu gì ta ghi màu đó ở đỉnh $B_j$ tương ứng, chỉ có hai trường hợp như hình 2 (đánh số lại các đỉnh của đáy $B$ nếu cần).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/110/figures/fig-06-h2.svg' | relative_url }}" alt="Hình 2: Hai trường hợp (a) và (b) ghi màu cạnh xiên từ A2 lên các đỉnh đáy B">
  <figcaption>Hình 2</figcaption>
</figure>

Theo tính chất cơ bản, $A_3$ có ít nhất $3$ cạnh xiên đỏ, ba cạnh đó không thể nối đến cả $B_1, B_2, B_3$ trong trường hợp (a) và không thể nối đến cả $B_1$ và $B_2$ trong trường hợp (b) vì như vậy sẽ tạo ra tam giác có ba cạnh cùng màu đỏ. Như vậy một trong các đỉnh $B_1, B_2, B_3$ trong trường hợp (a) cũng như một trong các đỉnh $B_1, B_2$ trong trường hợp (b) được nối với $A_3$ bằng cạnh màu xanh, và như vậy lại tạo ra tam giác có ba cạnh cùng màu xanh (tam giác có hai đỉnh là $A_2, A_3$ và một trong các đỉnh nói trên).

Nếu $A_2$ có $3$ cạnh xiên đỏ thì lý luận tương tự bằng cách thay $A_3$ bằng $A_1$ ta cũng đi đến điều vô lí.

Tóm lại tất cả các trường hợp đều không thể xảy ra, tức là giả thiết các cạnh của đáy $A$ không tô cùng màu là không được. Vậy đáy $A$ có các cạnh được tô cùng một màu. Cũng vậy, đáy $B$ có các cạnh được tô cùng một màu.

### 3. Chứng minh các cạnh của hai đáy A và B phải được tô bằng cùng một màu

Giả sử các cạnh của đáy $A$ được tô màu đỏ. Xét cạnh $A_rA_s$ bất kỳ của $A$. Theo tính chất cơ bản, $A_r$ và $A_s$ có tổng số ít nhất $5$ cạnh xiên xanh và như vậy một trong $A_r$ hoặc $A_s$ có ít nhất $3$ cạnh xiên xanh, chẳng hạn đó là $A_r$. Ba cạnh xiên xanh đó nối với ba đỉnh của $B$ thì ít nhất với hai đỉnh kề nhau. Vậy cạnh nối hai đỉnh kề nhau này của $B$ phải được tô đỏ. Từ đó ta thấy các cạnh của đáy $B$ cũng phải tô màu đỏ như các cạnh của đáy $A$.

## Bài 3

*Cho hai đường tròn $(C_1)$ và $(C_2)$ cắt nhau và gọi $A$ là một trong các giao điểm của chúng. Hai chất điểm $M_1, M_2$ chuyển động trên $(C_1), (C_2)$ tương ứng, xuất phát từ $A$ cùng một lúc, theo cùng một chiều và có vận tốc không đổi. Sau một vòng, $M_1$ và $M_2$ trở về $A$ cùng một lúc.*

*Chứng minh rằng có một điểm $P$ sao cho ở bất kỳ thời điểm nào trong quá trình chuyển động thì hai chất điểm $M_1$ và $M_2$ luôn cách đều $P$.*

*(Liên Xô đề nghị, 7 điểm).*

*(Bài này là một trong những bài dễ của kỳ thi. Song vì hội đồng thi đặt nó ở vị trí bài khó nhất của ngày thi thứ nhất, nên có thể nhiều học sinh dự thi chưa làm đến bài này (do mất nhiều thì giờ làm bài 2 là bài khó nhưng người dự thi tưởng là dễ hơn bài 3). Cũng vì vị trí của nó và do cách ra đề, một số học sinh giải bài này cho là một bài toán phức tạp nên đã nghĩ đến hướng giải khá cầu kỳ. Chỉ có bạn **Lê Bá Khánh Trình** trong đoàn học sinh dự thi của nước ta nhận thấy bài này là một bài toán hình học đơn giản, nên đã giải theo cách thông thường rất ngắn gọn. Cách giải của bạn Trình cũng khác với đáp án. Vì vậy bạn Trình đã được tặng một giải đặc biệt về lời giải bài toán này).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/110/figures/fig-06-h3.svg' | relative_url }}" alt="Hình 3: Hai đường tròn (C1) và (C2) cắt nhau tại A, B và điểm cố định P là trung điểm RS">
  <figcaption>Hình 3</figcaption>
</figure>

**Lời giải.** Từ đầu bài suy ra (hình 3) ở một thời điểm bất kỳ thì độ lớn của cung mà $M_1$ đã đi qua bằng độ lớn của cung mà $M_2$ đã đi qua. Do đó nếu gọi $B$ là giao điểm thứ hai của hai đường tròn, nối $AB, M_1B, M_2B$ thì $\widehat{M_1BA} + \widehat{M_2BA} = 180^\circ$, tức là ba điểm $M_1, M_2$ và $B$ thẳng hàng.

Từ $M_1$ kẻ đường vuông góc với $M_1M_2$, cắt $(C_1)$ ở $R$, từ $M_2$ kẻ đường vuông góc với $M_1M_2$, cắt $(C_2)$ ở $S$. Từ tứ giác nội tiếp $M_1BAR$ suy ra $\widehat{RAB} = 90^\circ$. Từ tứ giác nội tiếp $M_2BAS$ suy ra $\widehat{BAS} = 90^\circ$. Vậy ba điểm $R, S, A$ nằm trên cùng một đường thẳng vuông góc với $AB$; do $AB$ cố định nên $RS$ cố định (khi $M_1$ và $M_2$ chuyển động). Từ định lý Ta-lét suy ra đường trung trực của đoạn $M_1M_2$ luôn đi qua trung điểm $P$ của đoạn thẳng cố định $RS$. Từ đó suy ra điều phải chứng minh.
