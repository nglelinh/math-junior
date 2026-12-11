---
layout: thtt_article
title: "Sử dụng khai triển nhị thức Newton để chứng minh bất đẳng thức"
slug: "07-su-dung-khai-trien-nhi-thuc-newton-de-chung-minh-bat-dang-thuc"
section: "Phương pháp giải toán"
author: "Huỳnh Duy Thủy"
issue: 329
month: "11"
year: 2004
magazine_pages: "8–9"
pages: "8–9"
lang: vi
permalink: /thtt/329/07-su-dung-khai-trien-nhi-thuc-newton-de-chung-minh-bat-dang-thuc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/329/photos/banner-ppgt.webp' | relative_url }}" alt="Chuyên mục Phương pháp giải toán">
</figure>

*HUỲNH DUY THỦY (GV THPT Tăng Bạt Hổ, Hoài Nhơn, Bình Định)*

Trong nhiều trường hợp nếu ta sử dụng công thức khai triển nhị thức Newton để chứng minh bất đẳng thức (BĐT) thì lời giải tương đối gọn hơn so với việc sử dụng phương pháp quy nạp toán học. Ở bài báo này chúng tôi muốn giới thiệu một số ví dụ vận dụng khai triển nhị thức Newton để chứng minh một số BĐT với hi vọng nó sẽ giúp ích cho các bạn trong kì thi tuyển sinh vào các trường Đại học sắp tới.

Để chứng minh $A \ge B$ ta có thể làm như sau:

1. Nếu đưa được $A$ về dạng

$$A = (a + b)^n = \sum_{i=0}^{n} C_n^i a^{n-i} b^i$$

ta tìm cách chứng minh $B$ không lớn hơn tổng $T$ của một số số hạng trong chuỗi thì $B \le T \le A$ (gọi là *cách ngắt chuỗi dương*).

2. Nếu đưa được $B$ về dạng

$$B = (x + y)^n = \sum_{i=0}^{n} C_n^i x^{n-i} y^i \qquad (*)$$

ta tìm cách đánh giá mỗi số hạng của chuỗi $(*)$ không lớn hơn các biểu thức $T_j$ mà $\sum_{j=0}^{n} T_j \le A$, lúc đó $B \le \sum_{j=0}^{n} T_j \le A$.

Để làm sáng tỏ cách làm trên chúng tôi đưa ra một số bài toán minh họa.

### Ví dụ 1

*Chứng minh rằng với mọi số nguyên $m \ge 2$ ta có*

$$\left(\frac{m^2 - 1}{m^2}\right)^{2m+1} \left(1 + \frac{1}{m-1}\right)^2 < 1. \qquad (1)$$

**Lời giải.** Đưa BĐT (1) về dạng

$$\left(1 + \frac{1}{m^2 - 1}\right)^{2m+1} > \left(1 + \frac{1}{m-1}\right)^2 = 1 + \frac{2}{m-1} + \frac{1}{(m-1)^2}.$$

Dùng công thức khai triển nhị thức Newton ta được

$$\left(1 + \frac{1}{m^2 - 1}\right)^{2m+1} = 1 + C_{2m+1}^1 \left(\frac{1}{m^2 - 1}\right) + C_{2m+1}^2 \left(\frac{1}{m^2 - 1}\right)^2 + \dots + C_{2m+1}^{2m+1} \left(\frac{1}{m^2 - 1}\right)^{2m+1}.$$

Sử dụng cách *ngắt chuỗi dương*: do mọi số hạng trong khai triển nhị thức Newton trên đều dương nên để chứng minh BĐT (1) ta sẽ chứng minh

$$C_{2m+1}^1 \left(\frac{1}{m^2 - 1}\right) + C_{2m+1}^2 \left(\frac{1}{m^2 - 1}\right)^2 + C_{2m+1}^3 \left(\frac{1}{m^2 - 1}\right)^3 > \frac{2}{m-1} + \frac{1}{(m-1)^2}. \qquad (2)$$

Thật vậy:

$$(2) \Leftrightarrow \frac{2m+1}{m^2 - 1} + \frac{m(2m+1)}{(m^2 - 1)^2} + \frac{m(2m+1)(2m-1)}{3(m^2 - 1)^3} > \frac{1}{(m-1)^2} + \frac{2}{m-1} = \frac{2m - 1}{(m-1)^2}$$

$$\Leftrightarrow 4m^2 - 1 > 3m^2 - 3 \quad (\text{BĐT này hiển nhiên đúng}).$$

### Ví dụ 2

*Chứng minh BĐT $x^n + y^n \ge \frac{1}{2^{n-1}}$, trong đó $n$ là số tự nhiên; $x, y$ là các số thực thỏa mãn điều kiện $x + y = 1$.*

**Lời giải.** Để vận dụng khai triển nhị thức Newton ta đặt $x = \frac{1}{2} + a$, $y = \frac{1}{2} - a$, khi đó

$$\begin{aligned}
x^n + y^n &= \left(\frac{1}{2} + a\right)^n + \left(\frac{1}{2} - a\right)^n \\
&= \left[C_n^0 \left(\frac{1}{2}\right)^n + C_n^1 \left(\frac{1}{2}\right)^{n-1} a + C_n^2 \left(\frac{1}{2}\right)^{n-2} a^2 + C_n^3 \left(\frac{1}{2}\right)^{n-3} a^3 + \dots + C_n^n a^n\right] \\
&\quad + \left[C_n^0 \left(\frac{1}{2}\right)^n - C_n^1 \left(\frac{1}{2}\right)^{n-1} a + C_n^2 \left(\frac{1}{2}\right)^{n-2} a^2 - C_n^3 \left(\frac{1}{2}\right)^{n-3} a^3 + \dots + (-1)^n C_n^n a^n\right].
\end{aligned}$$

Dù $n$ chẵn hay $n$ lẻ thì cũng có

$$x^n + y^n \ge \frac{1}{2^{n-1}} + C_n^2 \cdot \frac{a^2}{2^{n-3}} + C_n^4 \cdot \frac{a^4}{2^{n-5}} \ge \frac{1}{2^{n-1}}.$$

Dấu đẳng thức xảy ra khi $a = 0$, tức là $x = y = \frac{1}{2}$.

### Ví dụ 3

*Chứng minh rằng nếu $n$ là số tự nhiên lớn hơn $1$ thì ta có BĐT:*

$$\sqrt[n]{n} < 1 + \sqrt{\frac{2}{n}}.$$

**Lời giải.** Khi gặp bài này nhiều bạn có lẽ nghĩ đến việc sử dụng phương pháp quy nạp toán học (theo $n$) để giải. Nhưng nếu để ý với $n > 1$ thì $\sqrt[n]{n} > 1$ nên có thể đặt $\sqrt[n]{n} = 1 + x$ (với $x > 0$), lúc đó theo công thức khai triển nhị thức Newton

$$n = (1 + x)^n = 1 + nx + \frac{n(n-1)}{2} x^2 + \dots + x^n > 1 + \frac{n(n-1)}{2} x^2,$$

từ đó $x^2 < \frac{2}{n}$ hay $x < \sqrt{\frac{2}{n}}$. Vì rằng $\sqrt[n]{n} = 1 + x$ nên suy ra $\sqrt[n]{n} < 1 + \sqrt{\frac{2}{n}}$.

### Ví dụ 4

*Giả sử $n$ là số nguyên dương. Hãy chứng minh*

$$\left(1 + \frac{1}{n}\right)^n < 2 + \sum_{k=2}^{n} \frac{1}{k!}.$$

**Lời giải.** Nhận xét rằng

$$\left(1 + \frac{1}{n}\right)^n = C_n^0 + C_n^1 \left(\frac{1}{n}\right) + C_n^2 \left(\frac{1}{n^2}\right) + \dots + C_n^n \left(\frac{1}{n^n}\right).$$

Mặt khác ta nhận thấy:

$$C_n^k \left(\frac{1}{n^k}\right) = \frac{1}{k!} \cdot \frac{n!}{(n - k)! n^k} < \frac{1}{k!} \quad (k = 2, \dots, n).$$

Do đó $\left(1 + \frac{1}{n}\right)^n < 2 + \sum_{k=2}^{n} \frac{1}{k!}$ (đpcm).

### Bài tập tự luyện

Để kết thúc bài báo xin mời các bạn thử giải các bài tập sau theo phương pháp trên.

1. Giả sử $p_k = \left(1 - \frac{1}{n}\right)\left(1 - \frac{2}{n}\right)\dots\left(1 - \frac{k-1}{n}\right)$ với $2 \le k < n$. Chứng minh BĐT

$$2 + \sum_{k=2}^{n-1} \frac{p_k}{k!} < \left(1 + \frac{1}{n}\right)^n.$$

2. Cho $x_1, x_2, \dots, x_n$ là các số thực dương. Đặt $S = \sum_{i=1}^{n} x_i$. Chứng minh rằng

$$(1 + x_1)(1 + x_2)\dots(1 + x_n) \le 1 + S + \frac{S^2}{2!} + \dots + \frac{S^n}{n!}.$$

*HD:* Sử dụng BĐT Cô-si cho các số dương $1 + x_1, 1 + x_2, \dots, 1 + x_n$, sau đó áp dụng công thức khai triển nhị thức Newton cho biểu thức $\left(1 + \frac{S}{n}\right)^n$.
