---
layout: thtt_article
title: "Rèn luyện phong cách học toán"
slug: "02-ren-luyen-phong-cach-hoc-toan"
section: "Tìm hiểu sâu thêm toán học phổ thông"
author: "Vũ Bắc"
issue: 107
month: "3–4"
year: 1979
magazine_pages: "3–4"
lang: vi
permalink: /thtt/107/02-ren-luyen-phong-cach-hoc-toan/
---

Biết nhìn bài toán dưới nhiều khía cạnh khác nhau sẽ có cách giải khác nhau. Phân tích, so sánh các cách giải khác nhau và kết quả tìm được trong nhiều trường hợp sẽ dẫn ta đến những kết quả mới thú vị. Đó là một phong cách học tập toán một cách sáng tạo.

Hãy xét bài toán đơn giản sau đây:

*«Cho $F(x) = x^{n+1} - x^2$. Hãy tìm $F''(1) = ?$»*

Đây là một bài toán quá dễ đối với một học sinh cuối trường phổ thông. Ta có ngay:

$$\begin{aligned}
F''(x) &= (n + 1)n x^{n-1} - 2, \\
F''(1) &= (n + 1)n - 2. \tag{1}
\end{aligned}$$

Nếu ta nhìn nhận:

$$F(x) = x^2(x^{n-1} - 1) = x^2(x - 1)(x^{n-2} + x^{n-3} + \dots + 1) = (x - 1)(x^n + x^{n-1} + \dots + x^2)$$

là một tích của hai hàm số thì ta có thể giải bài toán bằng cách sử dụng công thức về đạo hàm của một tích các hàm số.

Ta có:

$$\begin{aligned}
F'(x) &= (x^n + x^{n-1} + \dots + x^2) + (x - 1)(n x^{n-1} + \dots + 2x), \\
F''(x) &= 2\bigl[n x^{n-1} + (n - 1)x^{n-2} + \dots + 2x\bigr] \\
       &\quad + (x - 1)\bigl[n(n - 1)x^{n-2} + (n - 1)(n - 2)x^{n-3} + \dots + 2\bigr], \\
F''(1) &= 2\bigl[n + (n - 1) + \dots + 2\bigr]. \tag{2}
\end{aligned}$$

**1.** Đem so sánh hai kết quả (1) và (2) ta có:

$$2 + 3 + \dots + (n - 1) + n = \frac{(n + 1)n - 2}{2}$$

$$1 + 2 + 3 + \dots + (n - 1) + n = \frac{(n + 1)n - 2}{2} + 1$$

$$\sum_{m=1}^{n} m = \frac{(n + 1)n}{2}. \tag{a}$$

Một kết quả thật bất ngờ. Đạo hàm $F''(x)$ tại điểm $x = 1$ đã giúp ta tìm được công thức tính tổng của $n$ số tự nhiên đầu tiên.

**2.** Kết quả ấy khiến ta phải đặt vấn đề sau: *«Thế thì liệu rằng đạo hàm bậc ba $F'''(x)$ có giúp ta được ích lợi gì không?»*

Ta thử giải quyết xem sao!

$$\begin{aligned}
F'''(x) &= (n + 1)n(n - 1)x^{n-2}, \\
F'''(1) &= (n + 1)n(n - 1). \tag{3}
\end{aligned}$$

Mặt khác nếu sử dụng công thức đạo hàm của một tích thì ta có:

$$\begin{aligned}
F'''(x) &= 3\bigl[2\cdot 1 + 3\cdot 2x + \dots + n(n - 1)x^{n-2}\bigr] \\
        &\quad + (x - 1)\bigl[3\cdot 2\cdot 1 + 4\cdot 3\cdot 2x + \dots + n(n - 1)(n - 2)x^{n-3}\bigr], \\
F'''(1) &= 3\bigl[2\cdot 1 + 3\cdot 2 + \dots + n(n - 1)\bigr]. \tag{4}
\end{aligned}$$

Đem so sánh (3) và (4) ta được:

$$2\cdot 1 + 3\cdot 2 + \dots + n(n - 1) = \frac{(n + 1)n(n - 1)}{3}$$

$$\sum_{m=1}^{n} (m - 1)m = \frac{(n + 1)n(n - 1)}{3}. \tag{b}$$

Đây cũng là một kết quả khá đẹp: ta tìm được công thức tính tổng $\displaystyle\sum_{m=1}^{n} (m - 1)m$.

Song nếu ta chú ý khai triển:

$$\sum_{m=1}^{n} (m - 1)m = \sum_{m=1}^{n} m^2 - \sum_{m=1}^{n} m$$

thì ta có ngay:

$$\sum_{m=1}^{n} m^2 = \frac{n(n + 1)(2n + 1)}{6}. \tag{c}$$

Một kết quả rất hợp với mong muốn của ta: Đạo hàm hạng ba của $F(x)$ đã giúp ta tính được tổng các bình phương của $n$ số tự nhiên đầu tiên.

**3.** Từ đó một dự đoán khá chắc chắn của ta sẽ là: *«Đạo hàm hạng bốn $F^{(4)}(x)$ sẽ giúp ta tính được tổng $\displaystyle\sum_{m=1}^{n} m^3$.»*

Thật thế:

$$F^{(4)}(1) = (n + 1)n(n - 1)(n - 2). \tag{5}$$

Mặt khác nếu ta sử dụng công thức đạo hàm của một tích thì ta sẽ thu được kết quả như sau:

$$F^{(4)}(1) = 4\bigl[3\cdot 2\cdot 1 + 4\cdot 3\cdot 2 + \dots + n(n - 1)(n - 2)\bigr]. \tag{6}$$

Đem so sánh (5) và (6) ta có:

$$3\cdot 2\cdot 1 + 4\cdot 3\cdot 2 + \dots + n(n - 1)(n - 2) = \frac{(n + 1)n(n - 1)(n - 2)}{4},$$

$$\sum_{m=1}^{n} m(m - 1)(m - 2) = \frac{(n + 1)n(n - 1)(n - 2)}{4}. \tag{d}$$

Từ (d) ta suy dễ dàng ra kết quả sau:

$$\sum_{m=1}^{n} m^3 = \frac{n^2(n + 1)^2}{4}. \tag{e}$$

Điều ta dự đoán đã được chứng minh.

**4.** Một cách tổng quát bằng qui nạp toán học ta có thể chứng minh được rằng:

a) $F^{(k+1)}(x) = (k + 1)\displaystyle\sum_{m=1}^{n} m(m - 1)\dots\bigl(m - (k - 1)\bigr)x^{m-k}$ *(tại $x = 1$, các số hạng với $m < k$ đều bằng $0$)*:

$$F^{(k+1)}(1) = (k + 1)\sum_{m=1}^{n} m(m - 1)\dots\bigl(m - (k - 1)\bigr).$$

b) Mặt khác dễ dàng thấy rằng:

$$\begin{aligned}
F^{(k+1)}(x) &= (n + 1)n(n - 1)\dots\bigl(n - (k - 1)\bigr)x^{n-k}, \\
F^{(k+1)}(1) &= (n + 1)n(n - 1)\dots\bigl(n - (k - 1)\bigr).
\end{aligned}$$

Do đó:

$$\sum_{m=1}^{n} m(m - 1)\dots\bigl(m - (k - 1)\bigr) = \frac{(n + 1)n(n - 1)\dots\bigl(n - (k - 1)\bigr)}{k + 1}. \tag{f}$$

Ta lưu ý rằng:

$$m(m - 1)\dots\bigl(m - (k - 1)\bigr) = m^k - A_1 m^{k-1} + A_2 m^{k-2} - \dots + (-1)^{k-1} A_{k-1} m,$$

trong đó $A_r$ bằng tổng tất cả các tích gồm $r$ thừa số lấy từ trong tập hợp các số $0, 1, 2, \dots, (k - 1)$.

Chẳng hạn với $k = 4$ ta có:

$$m(m - 1)(m - 2)(m - 3) = m^4 - A_1 m^3 + A_2 m^2 - A_3 m,$$

trong đó:

$$\begin{aligned}
A_1 &= 1 + 2 + 3 = 6, \\
A_2 &= 1\cdot 2 + 2\cdot 3 + 1\cdot 3 = 11, \\
A_3 &= 1\cdot 2\cdot 3 = 6.
\end{aligned}$$

Bây giờ ta viết công thức (f) như sau:

$$\sum_{m=1}^{n} m^k - A_1 \sum_{m=1}^{n} m^{k-1} + A_2 \sum_{m=1}^{n} m^{k-2} - \dots + (-1)^{k-1} A_{k-1} \sum_{m=1}^{n} m = \frac{(n + 1)n(n - 1)\dots\bigl(n - (k - 1)\bigr)}{k + 1}. \tag{g}$$

Như vậy là đạo hàm hạng $(k + 1)$ tại điểm $x = 1$ của hàm $F(x)$ đã giúp ta tính được tổng $\displaystyle\sum_{m=1}^{n} m^k$ nếu như ta biết được các tổng $\displaystyle\sum_{m=1}^{n} m^i$, $i = 1, 2, \dots, k - 1$.

Chẳng hạn ta tính tổng $\displaystyle\sum_{m=1}^{n} m^4$.

Công thức (g) được sử dụng với $k = 4$, ta có:

$$\sum_{m=1}^{n} m^4 - A_1 \sum_{m=1}^{n} m^3 + A_2 \sum_{m=1}^{n} m^2 - A_3 \sum_{m=1}^{n} m = \frac{(n + 1)n(n - 1)(n - 2)(n - 3)}{5}$$

$$\sum_{m=1}^{n} m^4 = 6\sum_{m=1}^{n} m^3 - 11\sum_{m=1}^{n} m^2 + 6\sum_{m=1}^{n} m + \frac{(n + 1)n(n - 1)(n - 2)(n - 3)}{5}.$$

Trong đó $\displaystyle\sum_{m=1}^{n} m^3$, $\displaystyle\sum_{m=1}^{n} m^2$, $\displaystyle\sum_{m=1}^{n} m$ ta có công thức tính như phần trên kia đã chỉ ra.
