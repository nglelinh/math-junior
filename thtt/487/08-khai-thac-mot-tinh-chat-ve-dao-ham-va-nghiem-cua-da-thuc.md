---
layout: thtt_article
title: "Khai thác một tính chất về đạo hàm và nghiệm của đa thức"
slug: 08-khai-thac-mot-tinh-chat-ve-dao-ham-va-nghiem-cua-da-thuc
section: "Phương pháp giải toán"
author: "Nguyễn Thành Nhân (GV THPT chuyên Hùng Vương, Bình Dương)"
issue: 487
month: "01"
year: 2018
magazine_pages: "19–23"
pages: [21, 22, 23, 24, 25]
lang: vi
permalink: /thtt/487/08-khai-thac-mot-tinh-chat-ve-dao-ham-va-nghiem-cua-da-thuc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/487/photos/header-pp-giai-toan.webp' | relative_url }}" alt="Chuyên mục Phương pháp giải toán">
</figure>

**Lời mở đầu.** *Đa thức thuộc lớp hàm khả vi (có đạo hàm) tại mọi điểm. Tính khả vi của đa thức được khai thác ở nhiều khía cạnh khác nhau. Trong khuôn khổ bài viết này, chúng ta cùng xét một tính chất quan trọng được khai thác rất nhiều trong các bài toán liên quan đến nghiệm. Ta xét bài toán sau:*

**Bài toán mở đầu.** *Cho đa thức hệ số thực $P(x)$ bậc $n \ge 1$ có $n$ nghiệm thực phân biệt $x_1, x_2, \dots, x_n$. Ký hiệu $P'(x)$ là đạo hàm cấp một của đa thức đó tại điểm $x$. Khi đó ta có*

$$\frac{P'(x)}{P(x)} = \sum_{i=1}^{n} \frac{1}{x - x_i}. \qquad (*)$$

**Chứng minh.** Theo định lý Bézout ta có

$$P(x) = a(x - x_1)(x - x_2)\dots(x - x_n) \quad \text{với } a \ne 0.$$

Khi đó

$$P'(x) = a(x - x_2)(x - x_3)\dots(x - x_n) + \dots + a(x - x_1)(x - x_2)\dots(x - x_{n-1}).$$

Vậy nên $\dfrac{P'(x)}{P(x)} = \displaystyle\sum_{i=1}^{n} \dfrac{1}{x - x_i}$. Bài toán được chứng minh.

Tiếp theo ta sẽ đi xét một số ứng dụng của bài toán trên. Ta bắt đầu với bài toán sau.

### Bài toán 1
*Cho đa thức $P(x) = x^4 - x^3 - 7x^2 + 4x + 6$ có bốn nghiệm thực phân biệt $x_1, x_2, x_3, x_4$. Tính tổng*

$$S = \frac{1}{x_1^2 - 4x_1 + 3} + \frac{1}{x_2^2 - 4x_2 + 3} + \frac{1}{x_3^2 - 4x_3 + 3} + \frac{1}{x_4^2 - 4x_4 + 3}.$$

**Lời giải.** Ta có $P(x) = (x - x_1)(x - x_2)(x - x_3)(x - x_4)$, $P'(x) = 4x^3 - 3x^2 - 14x + 4$.

Dễ thấy

$$S = \frac{1}{2}\sum_{i=1}^{4}\left(\frac{1}{x_i - 3} - \frac{1}{x_i - 1}\right) = \frac{1}{2}\left(\sum_{i=1}^{4}\frac{1}{x_i - 3} - \sum_{i=1}^{4}\frac{1}{x_i - 1}\right).$$

Áp dụng bài toán trên ta có

$$S = \frac{1}{2}\left(\frac{P'(1)}{P(1)} - \frac{P'(3)}{P(3)}\right) = \frac{-35}{9}.$$

**Nhận xét.** *Với biểu thức đơn giản ta có thể dùng định lí Viète để tính. Nhưng với biểu thức phức tạp thì dùng định lí Viète là không tối ưu. Dấu hiệu để sử dụng bài toán mở đầu đó chính là mỗi phân thức trong tổng $S$ có thể tách được thành dạng $\dfrac{1}{x - x_i}$ trong đó $x_i$ là các nghiệm.*

Với ý tưởng trên bạn đọc hãy giải thử bài toán sau đây.

### Bài toán 2 *(Chọn đội tuyển Toán TP. Hồ Chí Minh, năm 2016)*
*Cho đa thức với hệ số thực $P(x) = x^{2016} + a_{2015}x^{2015} + a_{2014}x^{2014} + \dots + a_1 x + a_0$ có $2016$ nghiệm thực phân biệt và $P(1)P(2) \ne 0$, $\dfrac{P'(2)}{P(2)} - \dfrac{P'(1)}{P(1)} = 2016$. Chứng minh rằng tồn tại ít nhất một nghiệm của $P(x)$ thuộc khoảng $(1; 2)$.*

Tiếp theo bằng cách đánh giá hệ số của đa thức ta có được một vài kết quả khá tổng quát.

### Bài toán 3
*Cho đa thức $P(x)$ có bậc $n > 1$ và có $n$ nghiệm thực phân biệt $x_1, x_2, \dots, x_n$. Chứng minh rằng khi đó ta có*

$$\frac{1}{P'(x_1)} + \frac{1}{P'(x_2)} + \dots + \frac{1}{P'(x_n)} = 0. \qquad (1)$$

**Chứng minh.** Với mỗi $k \in \{1; 2; \dots; n\}$ ta xét đa thức

$$P_k(x) = a(x - x_1)(x - x_2)\dots(x - x_{k-1})(x - x_{k+1})\dots(x - x_n) = \frac{P(x)}{x - x_k}.$$

Khi đó $P'(x) = P_1(x) + P_2(x) + \dots + P_n(x)$.

Lại có $P_k(x_i) = 0$ ($k \ne i$) và $P_i(x_i) \ne 0$. Từ đó ta suy ra $P'(x_i) = P_i(x_i), \forall i = \overline{1; n}$.

Vậy $\dfrac{P_i(x_i)}{P'(x_i)} = 1$. Ta xét đa thức phụ

$$Q(x) = \sum_{i=1}^{n} \frac{P_i(x)}{P'(x_i)} - 1$$

thì đa thức này có $n$ nghiệm thực phân biệt $x_1, x_2, \dots, x_n$ trong khi bậc của nó không quá $n - 1$ do đó $Q(x)$ là đa thức đồng nhất không. Nói riêng, hệ số bậc cao nhất của nó là

$$\frac{1}{P'(x_1)} + \frac{1}{P'(x_2)} + \dots + \frac{1}{P'(x_n)} = 0.$$

Bài toán được chứng minh.

**Nhận xét.** *Ở lời giải trên ta sử dụng một tính chất của đa thức đó là: Nếu đa thức có bậc $n$ và có nhiều hơn $n$ nghiệm thì đa thức đó đồng nhất không. Kỹ thuật này được dùng khá nhiều khi lập luận liên quan đến hệ số của đa thức. Trong bài toán 3 nếu ta sử dụng đồng nhất hệ số tự do của đa thức phụ $Q(x)$ thì ta có được lời giải cho bài toán sau đây.*

### Bài toán 4 *(Đề chính thức trường Đông toán học miền Nam 2017)*
*Cho đa thức monic $P(x)$ bậc $n > 1$ (tức là đa thức có hệ số bậc cao nhất bằng $1$) có $n$ nghiệm thực $x_1, x_2, \dots, x_n$ phân biệt khác $0$. Chứng minh rằng*

$$\frac{1}{x_1 P'(x_1)} + \frac{1}{x_2 P'(x_2)} + \dots + \frac{1}{x_n P'(x_n)} = \frac{(-1)^{n+1}}{x_1 x_2 \dots x_n}.$$

Bây giờ nếu sử dụng tới đạo hàm cấp hai thì ta lại có kết quả sau đây.

### Bài toán 5
*Cho đa thức $P(x) \in \mathbb{R}[x]$ có $\deg P = n$ và có $n$ nghiệm phân biệt $x_1, x_2, \dots, x_n$. Chứng minh rằng ta có đẳng thức*

$$\sum_{i=1}^{n} \frac{P''(x_i)}{P'(x_i)} = 0. \qquad (2)$$

**Phân tích tìm hướng giải.** Để chứng minh bài toán này tương tự với cách xét đa thức $P_k(x)$ như trên thì ta xét đa thức $R_{ij}(x)$ như sau

$$P(x) = (x - x_i)Q_i(x) = (x - x_i)(x - x_j)R_{ij}(x)$$

với $i \ne j$. Khi đó

$$P'(x) = \sum_{i=1}^{n} Q_i(x); \qquad P''(x) = \sum_{i=1}^{n}\sum_{j \ne i} R_{ij}(x).$$

Lập luận tương tự ta có được khẳng định $(2)$. Lời giải chi tiết xin dành cho bạn đọc.

Trong các bài tập tiếp theo ta cần xét thêm tính đơn điệu của hàm số trong quá trình lập luận.

### Bài toán 6
*Cho đa thức hệ số thực $P(x)$ bậc $n > 1$ có $n$ nghiệm thực phân biệt. Gọi $D$ là tổng độ dài các khoảng nghiệm của bất phương trình $\dfrac{P'(x)}{P(x)} \ge 2018$. Tìm $n$ để $D = 1$.*

**Phân tích tìm lời giải.** Sự xuất hiện của giả thiết $\dfrac{P'(x)}{P(x)} \ge 2018$ đưa ta đi đến suy nghĩ sẽ sử dụng bài toán mở đầu ở trên. Thật vậy, theo định lí Bézout ta có $P(x) = a\displaystyle\prod_{k=1}^{n}(x - x_k)$ với $a \ne 0$ và ta giả sử các nghiệm được sắp xếp theo thứ tự lớn dần là $x_1 < x_2 < \dots < x_n$. Do đó ta có

$$\frac{P'(x)}{P(x)} \ge 2018 \Leftrightarrow \sum_{k=1}^{n}\frac{1}{x - x_k} \ge 2018.$$

Đặt

$$G(x) = \frac{P'(x)}{P(x)} = \sum_{k=1}^{n}\frac{1}{x - x_k} \Rightarrow G'(x) = \sum_{k=1}^{n}\frac{-1}{(x - x_k)^2} < 0.$$

Ta có bảng biến thiên như sau:

| $x$ | $-\infty$ | | $x_1$ | | $x_2 \;\dots\; x_n$ | | $+\infty$ |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| $G'(x)$ | | $-$ | $\Vert$ | $-$ | $\Vert$ | $-$ | |
| $G(x)$ | $0$ | $\searrow$ | $-\infty \;\Vert\; +\infty$ | $\searrow$ | $-\infty \;\Vert\; +\infty$ | $\searrow$ | $0$ |

Do đó phương trình $G(x) = 2018$ có $n$ nghiệm thực $x_1 < t_1 < x_2 < t_2 < \dots < x_n < t_n$. Tập nghiệm của bất phương trình là $S = \displaystyle\bigcup_{i=1}^{n}(x_i; t_i]$. Tổng độ dài các khoảng nghiệm của bất phương trình là $D = \displaystyle\sum_{i=1}^{n}(t_i - x_i) = \sum_{i=1}^{n}t_i - \sum_{i=1}^{n}x_i$. Mặt khác ta lại có $t_i$ ($i = \overline{1; n}$) là nghiệm của phương trình:

$$\frac{P'(x)}{P(x)} = 2018 \Leftrightarrow P'(x) = 2018P(x)$$

$$\Leftrightarrow a\sum_{k=1}^{n}\left(\prod_{\substack{i=1 \\ i \ne k}}^{n}(x - x_i)\right) = 2018a\prod_{i=1}^{n}(x - x_i)$$

$$\Leftrightarrow 2018a\prod_{i=1}^{n}(x - x_i) - a\sum_{k=1}^{n}\left(\prod_{\substack{i=1 \\ i \ne k}}^{n}(x - x_i)\right) = 0. \qquad (3)$$

Phương trình $(3)$ có hệ số của $x^n$ (bậc cao nhất) là $2018a$, hệ số của $x^{n-1}$ là $-2018a(x_1 + x_2 + \dots + x_n) - na$.

Áp dụng định lí Viète ta có

$$\sum_{i=1}^{n}t_i = -\frac{-2018a(x_1 + x_2 + \dots + x_n) - na}{2018a} = \sum_{i=1}^{n}x_i + \frac{n}{2018}.$$

Vậy $D = \displaystyle\sum_{i=1}^{n}(t_i - x_i) = \sum_{i=1}^{n}t_i - \sum_{i=1}^{n}x_i = \frac{n}{2018}$. Do đó $D = 1$ khi $n = 2018$.

**Nhận xét.** *Do ta cần xuất hiện các khoảng nghiệm của bất phương trình $\dfrac{P'(x)}{P(x)} \ge 2018$, tức là các nghiệm của phương trình $\dfrac{P'(x)}{P(x)} = 2018$ nên việc xét tính đơn điệu của hàm $G(x) = \dfrac{P'(x)}{P(x)}$ là hoàn toàn tự nhiên.*

Một bài toán tương tự sau đây cũng đã xuất hiện trong một đề thi. Mời bạn đọc thử sức.

### Bài toán 7
*Chứng minh rằng tập nghiệm của bất phương trình*

$$\frac{1}{x-1} + \frac{2}{x-2} + \frac{3}{x-3} + \dots + \frac{70}{x-70} \ge \frac{5}{4}$$

*là hợp các khoảng rời nhau và có tổng độ dài là $1988$.*

Ngoài ra chúng ta chứng minh được bài toán tổng quát sau đây. Phần chứng minh xin dành cho bạn đọc.

### Bài toán 8
*Cho đa thức hệ số thực $P(x) = a_0 x^n + a_1 x^{n-1} + \dots + a_{n-1}x + a_n$ ($a_0 \ne 0$) bậc $n$, có $n$ nghiệm thực phân biệt và số $c > 0$. Chứng minh rằng bất phương trình $\dfrac{P'(x)}{P(x)} \ge c$ có tập nghiệm là hợp của một số nửa khoảng có tổng độ dài là $\dfrac{n}{c}$.*

### Bài toán 9
*Ứng với mỗi đa thức $P(x)$ với hệ số thực và có nhiều hơn một nghiệm thực, gọi $d(P)$ là khoảng cách nhỏ nhất giữa hai nghiệm thực bất kì của nó. Giả sử các đa thức với hệ số thực $P(x)$ và $P(x) + P'(x)$ đều có bậc $k > 1$ và có $k$ nghiệm thực phân biệt. Chứng minh rằng*

$$d(P + P') \ge d(P). \qquad (4)$$

**Chứng minh.** Ta kí hiệu các nghiệm của $P(x)$ là $x_1 < x_2 < \dots < x_k$. Ta chứng minh bài toán trên bằng phản chứng.

Giả sử $d(P + P') = b - a < d(P)$ trong đó $a, b$ là hai nghiệm gần nhau nhất của đa thức $P(x) + P'(x)$ và $b > a$. Do đa thức $P(x)$ không có nghiệm bội nên ta suy ra $a, b$ không phải là nghiệm của $P'(x)$. Ta để ý là $P(a) + P'(a) = 0$; $P(b) + P'(b) = 0$. Nên từ đó ta suy ra

$$\frac{P'(a)}{P(a)} = -1; \qquad \frac{P'(b)}{P(b)} = -1. \qquad (5)$$

Theo định lí Bézout ta có $P(x) = a_0 \displaystyle\prod_{i=1}^{k}(x - x_i)$ với $a_0 \ne 0$. Khi đó ta có $\dfrac{P'(x)}{P(x)} = \displaystyle\sum_{i=1}^{k}\dfrac{1}{x - x_i}$.

Hàm số $G(x) = \dfrac{P'(x)}{P(x)}$ có

$$G'(x) = -\sum_{i=1}^{k}\frac{1}{(x - x_i)^2} < 0$$

nên nghịch biến trên từng khoảng xác định của nó. Từ $(5)$ ta có $G(a) = G(b) = -1$ nên ta suy ra $a, b$ phải nằm ở hai khoảng xác định khác nhau. Cũng vì $a, b$ là hai giá trị gần nhau nhất của nghiệm $P(x) + P'(x)$ và gần hơn bất cứ hai nghiệm nào của $P(x)$ nên suy ra tồn tại duy nhất một nghiệm $x_j \in (a; b)$.

Từ $d(P + P') = b - a < d(P)$ nên suy ra $x_{i+1} - x_i > b - a \Leftrightarrow a - x_i > b - x_{i+1}$ với mọi $i = \overline{1; k-1}$. Cũng từ tính gần nhất của $a, b$ và từ $a - x_i > b - x_{i+1}$ nên ta suy ra $(a - x_i)(b - x_{i+1}) > 0$ (có thể vẽ lên trục số để kiểm tra). Từ đó ta suy ra được

$$\frac{1}{a - x_i} < \frac{1}{b - x_{i+1}} \quad (\forall i = \overline{1; k-1}) \qquad (6)$$

và hiển nhiên ta có $a - x_k < 0 < b - x_1$ nên

$$\frac{1}{a - x_k} < \frac{1}{b - x_1}. \qquad (7)$$

Vì vậy cộng vế theo vế các bất đẳng thức trong $(6)$ và $(7)$ ta thu được

$$-1 = \frac{P'(a)}{P(a)} = \sum_{i=1}^{k}\frac{1}{a - x_i} < \sum_{i=1}^{k}\frac{1}{b - x_i} = -1 \quad \text{(vô lý)}.$$

Vậy $d(P + P') \ge d(P)$.

### Bài toán 10
*Tìm tất cả các đa thức bậc $n = 2018$ có hệ số thực $P(x)$ sao cho đa thức đạo hàm $P'(x)$ là ước của $P(x)$. Nghĩa là tồn tại đa thức hệ số thực $Q(x)$ sao cho*

$$P(x) = P'(x)\cdot Q(x). \qquad (8)$$

**Lời giải.** Ta có $\deg P(x) = n$ nên $\deg P'(x) = n - 1$. Bằng cách so sánh hệ số bậc cao nhất của hai đa thức ở hai vế trong $(8)$ ta suy ra $Q(x) = \dfrac{1}{n}(x - \alpha)$ với $\alpha \in \mathbb{R}$. Như vậy

$$P(x) = \frac{1}{n}P'(x)(x - \alpha), \qquad \text{hay} \qquad \frac{P'(x)}{P(x)} = \frac{n}{x - \alpha}. \qquad (9)$$

Gọi $x_1 = \alpha, x_2, \dots, x_k$ ($1 \le k \le n$) là các nghiệm phức khác nhau của $P(x)$ với các bội tương ứng là $p_1, p_2, \dots, p_k$ sao cho $p_1 + p_2 + \dots + p_k = n$. Khi đó

$$P(x) = a(x - x_1)^{p_1}(x - x_2)^{p_2}\dots(x - x_k)^{p_k} \quad \text{với } a \ne 0.$$

Khi đó:

$$\frac{P'(x)}{P(x)} = \sum_{i=1}^{k}\frac{p_i}{x - x_i}. \qquad (10)$$

Ta sẽ chứng minh $k = 1$.

Thật vậy nếu $k \ge 2$. Trong $(9)$ ta xét

$$\lim_{x \to x_i}(x - x_i)\frac{P'(x)}{P(x)} = \lim_{x \to x_i}(x - x_i)\cdot\frac{n}{x - \alpha} = 0, \quad i = \overline{2; k}.$$

Trong $(10)$ ta có

$$\lim_{x \to x_i}(x - x_i)\frac{P'(x)}{P(x)} = \lim_{x \to x_i}(x - x_i)\cdot\sum_{j=1}^{k}\frac{p_j}{x - x_j} = p_i, \quad i = \overline{2; k}.$$

Như vậy $p_i = 0, \forall i = \overline{2; k}$ (vô lý).

Vậy $P(x) = a(x - x_1)^{2018}$, $a \ne 0$. Thử lại ta thấy đa thức này thỏa mãn.

### Bài toán 11
*a) Cho đa thức hệ số thực $Q(x)$ bậc $n$ và có $n$ nghiệm thực phân biệt. Chứng minh rằng*

$$\left[Q'(x)\right]^2 > Q(x)\cdot Q''(x), \quad \forall x \in \mathbb{R}.$$

*b) Cho đa thức hệ số thực $P(x) = a_0 + a_1 x + \dots + a_n x^n$ ($a_n \ne 0$) có $n$ nghiệm thực phân biệt. Chứng minh rằng*

$$a_{k-1}\cdot a_{k+1} < a_k^2, \quad \forall k \in \{1; 2; \dots; n-1\}.$$

**Chứng minh.** a) Gọi các nghiệm phân biệt của $Q(x)$ là $x_1, x_2, \dots, x_n$. Khi đó

$$\frac{Q'(x)}{Q(x)} = \sum_{i=1}^{n}\frac{1}{x - x_i}.$$

Lấy đạo hàm hai vế ta được

$$\frac{\left[Q'(x)\right]^2 - Q(x)\cdot Q''(x)}{Q^2(x)} = \sum_{i=1}^{n}\frac{1}{(x - x_i)^2}. \qquad (11)$$

Với $x = x_i$ ($i = \overline{1; n}$) thì $Q(x_i) = 0$ và $Q'(x_i) \ne 0$ nên ta có $\left[Q'(x_i)\right]^2 > Q(x_i)\cdot Q''(x_i)$.

Với $x \ne x_i$ ($i = \overline{1; n}$) thì ta có từ $(11)$ ta có $\left[Q'(x)\right]^2 > Q(x)\cdot Q''(x)$.

Như vậy $\left[Q'(x)\right]^2 > Q(x)\cdot Q''(x), \forall x \in \mathbb{R}$.

b) Áp dụng bài toán ở câu a), ta xét đa thức $Q(x) = P^{(k-1)}(x)$, $k = \overline{1; n-1}$.

Ta có $\left[Q'(x)\right]^2 > Q(x)\cdot Q''(x), \forall x \in \mathbb{R}$. Do đó

$$\left[P^{(k)}(0)\right]^2 > P^{(k-1)}(0)\cdot P^{(k+1)}(0)$$

$$\Leftrightarrow (k!\,a_k)^2 > (k-1)!\,a_{k-1}\cdot(k+1)!\,a_{k+1} \Leftrightarrow a_{k-1}\cdot a_{k+1} < \frac{k}{k+1}a_k^2 < a_k^2.$$

Bài toán được chứng minh.

**Nhận xét.** *Bài toán sau là một trường hợp của bài toán 11b). Ta cũng có thể sử dụng định lí Viète để giải quyết nó. Bạn đọc thử chứng minh.*

### Bài toán 12
*Biết rằng đa thức $P(x) = x^{2020} + a_1 x^{2019} + \dots + a_{2019}x + a_{2020}$ có $2020$ nghiệm thực khác nhau và $a_{2015} = 2015$, $a_{2017} = 2017$. Chứng minh rằng $|a_{2016}| > 2016$.*

**Lời kết.** Trên đây là một số bài toán khai thác xung quanh một tính chất liên quan đến tính khả vi và nghiệm của đa thức. Tính khả vi là đặc trưng cơ bản của đa thức. Do đó sẽ còn những khai thác khác mà tác giả chưa biết. Mong nhận được trao đổi từ bạn đọc.
