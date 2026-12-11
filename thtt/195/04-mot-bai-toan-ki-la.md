---
layout: thtt_article
title: "Một bài toán kì lạ"
slug: "04-mot-bai-toan-ki-la"
section: "Dành cho các bạn phổ thông cơ sở"
author: "Nguyễn Văn Vĩnh"
issue: 195
month: "9"
year: 1993
magazine_pages: "8"
pages: "8"
lang: vi
permalink: /thtt/195/04-mot-bai-toan-ki-la/
---

Bạn hãy xét bài toán sau:

*Tìm một số $N$ có sáu chữ số cho biết các chữ số của $N$ đều khác nhau và khác $0$, hơn nữa các số $2N, 3N, 4N, 5N, 6N$ cũng được lập từ chính sáu chữ số của $N$.*

Bài toán có nhiều cách giải. Dưới đây là một cách giải: Giả sử $N = \overline{a_5 a_4 a_3 a_2 a_1 a_0}$. Vì $6N$ là số có $6$ chữ số nên $a_5 = 1$. Chữ số $a_0$ không thể là $2, 4, 6, 8, 5$ vì nếu ngược lại các số $5N$ và $2N$ có chữ số tận cùng là $0$, vô lí.

Vì $a_5 = 1$ nên $a_0$ chỉ có thể nhận một trong ba giá trị: $3, 7, 9$. Nếu $a_0 = 3$ thì $2N$ tận cùng là $6$, $3N$ tận cùng là $9$, $4N$ tận cùng là $2$, $5N$ tận cùng là $5$, $6N$ tận cùng là $8$, vô lí vì cả $6$ số $N, 2N, 3N, 4N, 5N, 6N$ đều gồm $6$ chữ số khác nhau. Lập luận tương tự ta có $a_0$ chỉ có thể là $7$.

Khi $N = \overline{1 a_4 a_3 a_2 a_1 7}$ ta suy ra bốn chữ số còn lại là $2, 4, 5, 8$. Tới đây bài toán đưa về: cần điền các số $2, 4, 5, 8$ vào các ô trống trong bảng sau sao cho các ô chỉ nhận một lần một trong các số $1, 2, 4, 5, 7, 8$.

| Bội của $N$ | $a_5$ | $a_4$ | $a_3$ | $a_2$ | $a_1$ | $a_0$ |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| $N$ | $1$ | | | | | $7$ |
| $2N$ | $2$ | | | | | $4$ |
| $3N$ | $4$ | | | | | $1$ |
| $4N$ | $5$ | | | | | $8$ |
| $5N$ | $7$ | | | | | $5$ |
| $6N$ | $8$ | | | | | $2$ |

Bạn có thể lí luận tiếp để nhận được kết quả:

$$\begin{aligned}
N &= 1\;4\;2\;8\;5\;7 \\
2N &= 2\;8\;5\;7\;1\;4 \\
3N &= 4\;2\;8\;5\;7\;1 \\
4N &= 5\;7\;1\;4\;2\;8 \\
5N &= 7\;1\;4\;2\;8\;5 \\
6N &= 8\;5\;7\;1\;4\;2
\end{aligned}$$

Như vậy số cần tìm là $N = 142857$.

Có một sự trùng hợp lí thú sau đây. Bạn dễ dàng kiểm tra được rằng các phân số $\dfrac{1}{7}, \dfrac{2}{7}, \dfrac{3}{7}, \dfrac{4}{7}, \dfrac{5}{7}, \dfrac{6}{7}$ là các số thập phân vô hạn tuần hoàn với chu kì tương ứng là $N, 2N, 3N, 4N, 5N, 6N$, nghĩa là:

$$\begin{aligned}
\frac{1}{7} &= 0,(142857) \\
\frac{2}{7} &= 0,(285714) \\
\frac{3}{7} &= 0,(428571) \\
\frac{4}{7} &= 0,(571428) \\
\frac{5}{7} &= 0,(714285) \\
\frac{6}{7} &= 0,(857142)
\end{aligned}$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/195/figures/fig-06-luc-giac-142857.svg' | relative_url }}" alt="Lục giác đều ghi các chữ số của 142857">
  <figcaption>Sáu chữ số của $N = 142857$ ghi trên các đỉnh lục giác đều theo chiều ngược kim đồng hồ</figcaption>
</figure>

Nếu ghi các chữ số của $N = 142857$ vào các đỉnh của lục giác đều (hình vẽ trên) thì tất cả sáu chu kì tuần hoàn của các phân số nêu ở trên được tính theo vòng tròn ngược chiều kim đồng hồ bắt đầu bằng $1$ (với $\dfrac{1}{7}$), bằng $2$ (với $\dfrac{2}{7}$), bằng $4$ (với $\dfrac{3}{7}$), bằng $5$ (với $\dfrac{4}{7}$), bằng $7$ (với $\dfrac{5}{7}$) và bằng $8$ (với $\dfrac{6}{7}$).
