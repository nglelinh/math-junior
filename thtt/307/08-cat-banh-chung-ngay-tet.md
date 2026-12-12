---
layout: thtt_article
title: "Cắt bánh chưng ngày Tết"
slug: "08-cat-banh-chung-ngay-tet"
section: "Toán học và đời sống"
author: "Phạm Trà Ân (Viện Toán học)"
issue: 307
month: "01"
year: 2003
magazine_pages: "11"
pages: "11"
lang: vi
permalink: /thtt/307/08-cat-banh-chung-ngay-tet/
---

Trước mặt bạn là một chiếc bánh chưng vuông ngày Tết đã bóc lá thơm mùi nếp mới và lá dong với 4 chiếc lạt giang mềm mại. Thường thì từ 4 sợi lạt ta cắt bánh chưng thành 8 miếng đều nhau. Có bao giờ bạn tự hỏi, với 4 chiếc lạt này ta có thể cắt chiếc bánh thành nhiều nhất bao nhiêu miếng bánh bằng cách chỉ đặt thẳng các sợi lạt trên một mặt của bánh?

Về mặt toán học, bài toán được phát biểu lại tổng quát như sau: *Trong một mặt phẳng số miền con tối đa $L_n$ được phân chia bởi $n$ đường thẳng là bao nhiêu?*

Ta cùng tìm lời giải cho câu hỏi này. Trước hết, hãy bắt tay vào thử vài trường hợp đơn giản:
- Với $n = 1$, 1 đường thẳng chia mặt phẳng thành 2 miền, do đó $L_1 = 2$.
- Với $n = 2$, 2 đường thẳng cắt nhau, chia mặt phẳng thành 4 miền, do đó $L_2 = 4$.

Đến đây ta thử tìm quy luật của $L_n$:

Khi xét $n = 3$, cho 3 đường thẳng $d_1, d_2, d_3$ từng cặp cắt nhau được tối đa là 7 miền con (hình 1). Như vậy $L_3 = 7$ và khi thêm đường thẳng thứ ba thì số miền tăng thêm 3.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/307/figures/banh-chung-hinh-1.svg' | relative_url }}" alt="Hình 1 — 3 đường thẳng chia mặt phẳng thành 7 miền">
  <figcaption>Hình 1</figcaption>
</figure>

Ta thử xét trường hợp tổng quát:

Giả sử $n - 1$ đường thẳng đầu tiên đã được sắp xếp để đạt được số tối đa $L_{n-1}$ miền con rồi. Thêm đường thẳng thứ $n$ nữa, giả sử số miền con sẽ tăng thêm là $k$, điều này xảy ra khi và chỉ khi đường thẳng thứ $n$ phân chia $k$ miền cũ, hay là đường thẳng thứ $n$ cắt các đường thẳng đã có ở $k - 1$ vị trí. Do đường thẳng thứ $n$ cắt $n - 1$ đường thẳng đã có ở nhiều nhất $n - 1$ điểm, vì vậy $k \le n$. Ta có được cận trên của $L_n$: $L_n \le L_{n-1} + n$.

Bây giờ ta chỉ ra rằng cận trên này là đạt được bằng cách đặt vị trí của đường thẳng thứ $n$ thỏa mãn hai điều kiện sau: đường thẳng thứ $n$ cắt tất cả $n - 1$ đường thẳng đã có và các giao điểm mới không trùng với tất cả các giao điểm đã có. Dễ thấy rằng lúc đó ta sẽ có số miền con là $L_{n-1} + n$. Do đó $L_n \ge L_{n-1} + n$. Vì vậy $L_n = L_{n-1} + n$ và ta có hệ thức đệ quy:
$$L_n = L_{n-1} + n, \quad \text{coi } L_0 = 1.$$

Ta có thể giải hệ thức đệ quy trên bằng phương pháp "duỗi dần ra" như sau:
$$\begin{aligned}
L_n &= L_{n-1} + n = L_{n-2} + (n - 1) + n \\
&= L_{n-3} + (n - 2) + (n - 1) + n \\
&\dots \\
&= L_0 + 1 + 2 + \dots + (n - 2) + (n - 1) + n \\
&= 1 + S_n, \quad \text{với } S_n = 1 + 2 + 3 + \dots + (n - 1) + n. \qquad (1)
\end{aligned}$$

$S_n$ chính là tổng của $n$ số tự nhiên đầu tiên và ta đã biết công thức $S_n = \dfrac{n(n + 1)}{2}$.

Đối với các bạn học sinh THCS, ta có thể dùng mẹo mà "Ông vua Toán học" Gauss đã dùng khi mới có 9 tuổi, để tính tổng $S_n$ như sau:

$$\begin{aligned}
S_n &= 1 + 2 + 3 + \dots + (n - 1) + n \\
{}+ \quad S_n &= n + (n - 1) + (n - 2) + \dots + 2 + 1 \\
\hline
2S_n &= (n + 1) + (n + 1) + (n + 1) + \dots + (n + 1) + (n + 1) = (n + 1)n.
\end{aligned}$$

Do đó $S_n = \dfrac{n(n + 1)}{2}$.

Thay vào $(1)$ ta có:
$$L_n = 1 + S_n = \frac{n(n + 1)}{2} + 1.$$

Với $n = 4$ thì: $L_4 = \dfrac{4 \times 5}{2} + 1 = 11$.

Cách giải trên còn cho ta cách "đặt lạt" để đạt được số miếng bánh nhiều nhất có thể:
- Đặt lạt 1 chia bánh làm 2 phần.
- Đặt lạt thứ $k$ ($2 \le k \le n$) cắt $(k - 1)$ lạt trước đó tại các giao điểm mới không trùng với các giao điểm đã có.

Như vậy Bài toán cắt bánh chưng ngày Tết đã được giải quyết một cách trọn vẹn.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/307/photos/banh-chung.webp' | relative_url }}" alt="Minh họa cắt bánh chưng bằng 4 chiếc lạt thành 11 miếng">
  <figcaption>Minh họa cách đặt 4 chiếc lạt cắt bánh chưng thành tối đa 11 miếng</figcaption>
</figure>
