---
layout: thtt_article
title: "Về bài toán số 1/136"
slug: "08-ve-bai-toan-so-1-136"
section: "Trao đổi với bạn đọc"
author: "Nguyễn Khắc Minh"
issue: 141
month: "1–2"
year: 1985
magazine_pages: "14–15, 13"
lang: vi
permalink: /thtt/141/08-ve-bai-toan-so-1-136/
---

Trong mục «Đề ra kỳ này» của báo TH và TT số 136 năm 1984 có bài toán sau (bài 1/136):

**Bài toán 1:** *Cho dãy số $\{x_n\}$ như sau: $x_1 = 20$, $x_2 = 100$ và*

$$x_{n+1} = 4x_n + 5x_{n-1} - 1964, \qquad \text{với mọi } n \ge 2.$$

*Chứng minh rằng: tồn tại một số của dãy chia hết cho $1984$.*

Bằng cách áp dụng nguyên lý Dirichlet ta có được lời giải của bài toán trên như đã trình bày trong báo TH và TT số 139 (mục «Giải bài kỳ trước»). Hơn thế, nguyên lý Dirichlet còn gợi ý cho chúng ta hướng mở rộng điều khẳng định của bài toán 1. Nhận xét thấy rằng, tập hợp vô hạn các số dư trong phép chia các số hạng của dãy $\{x_n\}$ cho $1984$ chỉ nhận một số hữu hạn các giá trị khác nhau (nhiều nhất là $1984$ giá trị) và trong đó chắc chắn có $1$ giá trị bằng $0$. Do vậy, theo nguyên lý Dirichlet, chắc chắn có ít nhất $2$ số dư cùng nhận $1$ giá trị nào đó. Từ đây nảy sinh một câu hỏi: có thể xảy ra trường hợp giá trị đó chính là giá trị bằng $0$ và do dãy $\{x_n\}$ có vô hạn số, số dư nhận giá trị này là vô hạn hay không? Nói một cách khác, ta cần kiểm định tính đúng đắn của bài toán sau:

**Bài toán 2:** *Với điều kiện của bài toán 1. Chứng minh rằng tồn tại vô số số của dãy chia hết cho $1984$.*

Bỏ qua thứ tự trình bày, xin nói ngay với các bạn rằng điều khẳng định của bài toán 2 hoàn toàn chính xác.

Phần lớn các bạn tham gia giải và gửi bài về Tòa soạn không chỉ dừng ở việc giải bài toán 1, mà đều giải bài toán 2. Tuy nhiên, lời giải của các bạn khá dài và phức tạp. Ở đây trình bày một lời giải gọn và đơn giản hơn để các bạn cùng tham khảo.

### Lời giải bài toán 2

Từ điều kiện của đầu bài ta có với mọi $n \ge 4$:

$$\begin{aligned}
x_n - 5x_{n-1} &= -(x_{n-1} - 5x_{n-2}) - 1964 \\
&= -\bigl[-(x_{n-2} - 5x_{n-3}) - 1964\bigr] - 1964 \\
&= x_{n-2} - 5x_{n-3}.
\end{aligned}$$

Suy ra với mọi $k \ge 2$:

$$x_{2k} - 5x_{2k-1} = x_{2k-2} - 5x_{2k-3} = \dots = x_2 - 5x_1 = 0, \tag{1}$$

$$x_{2k-1} - 5x_{2k-2} = x_{2k-3} - 5x_{2k-4} = \dots = x_3 - 5x_2 = 4 \cdot 100 + 5 \cdot 20 - 1964 - 5 \cdot 100 = -1964.$$

Do đó, với mọi $k \ge 2$:

$$\begin{aligned}
x_{2k} - 5^{2k-1} x_1 &= \sum_{i=2}^{2k} 5^{2k-i}(x_i - 5x_{i-1}) \\
&= -1964\left(5^{2k-3} + 5^{2k-5} + \dots + 5^3 + 5\right) \\
&= -5 \cdot 1964\left(5^{2k-4} + 5^{2k-6} + \dots + 5^2 + 1\right) \\
&= -5 \cdot 1964 \sum_{i=2}^{k} 5^{2(k-i)}.
\end{aligned}$$

Thay $x_1 = 20$ vào biểu thức trên ta được:

$$\begin{aligned}
x_{2k} &= 20\left[5^{2k-1} - 491 \sum_{i=2}^{k} 5^{2(k-i)}\right] \\
&= 20\left[5^{2k-1} + 5 \sum_{i=2}^{k} 5^{2(k-i)} - 496 \sum_{i=2}^{k} 5^{2(k-i)}\right] \\
&= 20\left[5 \sum_{i=1}^{k} 5^{2(k-i)} - 496 \sum_{i=2}^{k} 5^{2(k-i)}\right] \\
&= 20\left[\frac{5(5^{2k} - 1)}{5^2 - 1} - 496 \sum_{i=2}^{k} 5^{2(k-i)}\right]. \tag{2}
\end{aligned}$$

Từ $(1)$ và $(2)$ suy ra:

$$x_{2k-1} = 4\left[\frac{5(5^{2k} - 1)}{5^2 - 1} - 496 \sum_{i=2}^{k} 5^{2(k-i)}\right]. \tag{3}$$

Ta sẽ chứng tỏ rằng với $k = 48p$, $p \ge 1$ thì $x_{2k} \mathrel{\vdots} 1984$ và $x_{2k-1} \mathrel{\vdots} 1984$.

Trước hết ta chứng minh:

$$(5^{2k} - 1) \mathrel{\vdots} 3 \cdot 31 \cdot 2^7 \qquad \text{với } k = 48p,\ p \ge 1.$$

Thật vậy, vì $5^2 = 25 \equiv 1 \pmod 3 \Rightarrow 5^{96p} \equiv 1 \pmod 3$, hay

$$(5^{96p} - 1) \mathrel{\vdots} 3. \tag{4}$$

Vì $5^3 \equiv 1 \pmod{31} \Rightarrow 5^{96p} \equiv 1 \pmod{31}$, suy ra

$$(5^{96p} - 1) \mathrel{\vdots} 31. \tag{5}$$

Ta lại có $5^4 \equiv 1 \pmod{2^4} \Rightarrow 5^4 = 2^4 \cdot m + 1 \Rightarrow 5^8 = (5^4)^2 = (2^4 \cdot m + 1)^2 = (2^4 \cdot m)^2 + 2 \cdot 2^4 \cdot m + 1 \Rightarrow 5^8 \equiv 1 \pmod{2^5}$.

Bằng cách suy luận tương tự ta cũng có:

$$(5^8)^2 = 5^{16} \equiv 1 \pmod{2^6}$$

và

$$(5^{16})^2 = 5^{32} \equiv 1 \pmod{2^7} \Rightarrow 5^{96p} \equiv 1 \pmod{2^7},$$

hay

$$(5^{96p} - 1) \mathrel{\vdots} 2^7. \tag{6}$$

Do $3, 31$ và $2^7$ đôi một nguyên tố cùng nhau nên từ $(4)$, $(5)$ và $(6)$ suy ra:

$$(5^{96p} - 1) \mathrel{\vdots} 3 \cdot 31 \cdot 2^7.$$

Mặt khác vì $3 \cdot 31 \cdot 2^7 = 24 \cdot 496$ nên

$$(5^{96p} - 1) \mathrel{\vdots} 24 \cdot 496. \tag{7}$$

Từ $(3)$ và $(7)$ suy ra: với $k = 48p$, $p \ge 1$ thì $x_{2k-1} \mathrel{\vdots} 4 \cdot 496$, tức $x_{2k-1} \mathrel{\vdots} 1984$. Đồng thời do $x_{2k} = 5x_{2k-1}$ nên ta cũng có $x_{2k} \mathrel{\vdots} 1984$ với $k = 48p$, $p \ge 1$.

Tóm lại, với mọi $p \ge 1$ thì $x_{96p-1} \mathrel{\vdots} 1984$ và $x_{96p} \mathrel{\vdots} 1984$.

Kết quả nhận được của các bạn gửi bài tới Tòa soạn hoặc không chính xác hoặc là những trường hợp riêng của kết quả nhận được trong lời giải trên.

### Hướng mở rộng khác

Hướng mở rộng bài toán 1 như đã trình bày ở trên không phải là duy nhất. Bài toán 1 còn có thể mở rộng theo một hướng khác. Cụ thể từ bài toán 1 ta có bài toán 3 sau:

**Bài toán 3:** *Cho $a, b, c, m$ là các số nguyên khác $0$ và $(b, m) = 1$. Cho $r_1, r_2$ và $k$ là các số nguyên thỏa mãn:*

$$r_2 - ar_1 = c + km.$$

*Lập dãy số $\{x_n\}$ như sau: $x_1 \equiv r_1 \pmod m$, $x_2 \equiv r_2 \pmod m$ và $x_{n+1} = ax_n + bx_{n-1} + c$, với mọi $n \ge 3$. Chứng minh rằng tồn tại một số của dãy chia hết cho $m$.*

Việc giải bài toán này xin nhường cho các bạn. Cuối cùng tôi muốn nói với các bạn rằng, từ bài toán 3, bằng cách chọn các số $a, b, c, m, r_1, r_2$ và $k$ thích hợp, các bạn sẽ có những bài toán mà về mặt hình thức có những ý nghĩa theo ý muốn.
