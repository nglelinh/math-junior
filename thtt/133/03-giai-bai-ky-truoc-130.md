---
layout: thtt_article
title: "Giải bài kỳ trước (Bài 1/130 – Bài 10/130)"
slug: "03-giai-bai-ky-truoc-130"
section: "Giải bài kỳ trước"
issue: 133
month: "9–10"
year: 1983
magazine_pages: "5–9"
lang: vi
permalink: /thtt/133/03-giai-bai-ky-truoc-130/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/133/photos/giai-bai-ky-truoc.webp' | relative_url }}" alt="Minh họa tiêu đề chuyên mục Giải bài kỳ trước">
</figure>

## Bài 1/130

**Đề bài.** Tại một quầy bán văn phòng phẩm có bán hai loại vở. Giá mỗi quyển vở là số nguyên đồng. $A$ mua $10$ quyển vở, $B$ mua $16$ quyển vở và $C$ mua $26$ quyển vở. Mỗi người phải trả $56$ đồng. Bạn hãy tìm giá mỗi quyển vở mỗi loại.

**Lời giải** *(của Trần Nam Dũng – 12CT Phan Chu Trinh, Đà Nẵng; Vũ Ngọc Văn Khoa – 2/25 Trần Cao Vân, Đà Nẵng và một số bạn khác).*

Gọi giá hai loại vở là $x$ và $y$, giả sử $x > y$. Số vở loại $x$ đồng mà $A, B, C$ mua tương ứng là $a, b, c$. Ta có

$$\begin{aligned}
xa + y(10 - a) &= 56, \\
xb + y(16 - b) &= 56, \\
xc + y(26 - c) &= 56,
\end{aligned}$$

hay

$$\begin{aligned}
(x - y)a + 10y &= 56 \qquad (1) \\
(x - y)b + 16y &= 56 \qquad (2) \\
(x - y)c + 26y &= 56 \qquad (3)
\end{aligned}$$

Vì $x - y > 0$ nên từ $(3)$ có $26y < 56 \implies y < 3$.

1) $y = 1$: Từ $(1)$ và $(2)$ cho

$$(x - y)a = 46, \qquad (x - y)b = 40$$

$\implies \frac{a}{b} = \frac{23}{20} \implies a \vdots 23$, vô lý vì $a < 10$.

2) $y = 2$: $(1)$ cho $x - y = \frac{36}{a} \implies x - y \ge \frac{36}{10}$. $(3)$ cho $(x - y)c = 4 \implies x - y \le 4$. Vậy $x - y = 4 \implies x = 6$. Thay $x - y = 4$ và $y = 2$ vào $(1), (2), (3)$ ta được $a = 9$, $b = 6$, $c = 1$ là các số nguyên $< 10$. Vậy giá hai loại vở là $6$ đồng và $2$ đồng.

*Nhận xét:* Một số bạn học sinh ở Hà Nội, Đà Nẵng, Qui Nhơn, Nghĩa Bình, Nghệ Tĩnh cũng có lời giải tốt.

## Bài 2/130

**Đề bài.** Chứng minh rằng ít nhất một trong các phương trình bậc hai sau đây có nghiệm (thực):

$$\begin{aligned}
ax^2 + 2bx + c &= 0, \\
bx^2 + 2cx + a &= 0, \\
cx^2 + 2ax + b &= 0.
\end{aligned}$$

**Lời giải.** Các biệt số của ba phương trình lần lượt là:

$$\Delta'_1 = b^2 - ac, \qquad \Delta'_2 = c^2 - ba, \qquad \Delta'_3 = a^2 - cb.$$

Ta có

$$\Delta'_1 + \Delta'_2 + \Delta'_3 = \frac{(a - b)^2 + (b - c)^2 + (c - a)^2}{2} \ge 0.$$

Vậy ít nhất một $\Delta'_i \ge 0 \implies$ ít nhất một trong ba phương trình cho có nghiệm.

*P.H.*

## Bài 3/130

**Đề bài.** Gọi $S$ là tổng tất cả các ước số của số $N$. Hãy tìm tất cả các số có dạng $N = pqr^n$ thỏa mãn điều kiện $S = 3N$, trong đó $p, q, r$ là các số nguyên tố khác nhau.

**Lời giải.** Từ đề bài ta có

$$(p + 1)(q + 1)(r^n + r^{n-1} + \dots + 1) = 3pqr^n$$

hay

$$\left(1 + \frac{1}{p}\right)\left(1 + \frac{1}{q}\right) = \frac{3r^n(r - 1)}{r^{n+1} - 1}. \qquad (1)$$

Do $p, q$ là các số nguyên tố khác nhau nên $\left(1 + \frac{1}{p}\right)\left(1 + \frac{1}{q}\right) \le \left(1 + \frac{1}{2}\right)\left(1 + \frac{1}{3}\right) = 2$. Vậy từ $(1)$ có:

$$\frac{3r^n(r - 1)}{r^{n+1} - 1} \le 2 \iff 3 \ge r + \frac{2}{r^n}.$$

Từ đây với chú ý $r$ là số nguyên tố, ta có $r = 2$. Khi này

$$\frac{(p + 1)(q + 1)}{pq} = \frac{3 \cdot 2^n}{2^{n+1} - 1} > \frac{3}{2},$$

và từ đó ta có

$$2 > pq - 2p - 2q \quad \text{hay} \quad 6 > (q - 2)(p - 2).$$

Do $p, q, r$ là 3 số nguyên tố khác nhau, mà $r = 2$ nên $(q - 2)(p - 2) \ge 3$ và $p, q$ là các số lẻ. Vậy $(p - 2)(q - 2)$ chỉ nhận các giá trị lẻ $3$ và $5$. Vì vai trò $p, q$ như nhau, nên không ảnh hưởng đến kết quả ta giả thiết $p > q$.

a) Với $(p - 2)(q - 2) = 3$ ta có $p = 5$, $q = 3$ và thế vào $(1)$ ta tìm ngay được $n = 3$. Vậy $N = 5 \cdot 3 \cdot 2^3 = 120$.

b) Với $(p - 2)(q - 2) = 5$ ta có $p = 7$, $q = 3$ và thế vào $(1)$ ta tìm ngay được $n = 5$. Vậy $N = 7 \cdot 3 \cdot 2^5 = 672$.

Tóm lại: có hai số thỏa mãn đề bài là $120$ và $672$.

*Nhận xét:* Có nhiều bạn giải được bài này nhưng lại phân tích theo các trường hợp chẵn, lẻ của $q$ nên lời giải còn dài. Lời giải tốt hơn cả là của các bạn Tạ Trung Phong (Hải Hưng) và Nguyễn Văn Hưng (Đà Nẵng).

## Bài 4/130

**Đề bài.** Cho $(a_1, a_2, \dots, a_n)$ là một hoán vị của dãy $(1, 2, \dots, n)$. Hãy tìm tất cả các giá trị có thể có của

$$S_n = \sum_{i=1}^{n} |a_i - i|.$$

**Lời giải.** Trước hết ta có nhận xét $|a_i - i| + (a_i + i) = 2\max\{a_i, i\}$. Từ đó có

$$S_n + 2\sum_{i=1}^{n} i = \sum_{i=1}^{n} \left\{|a_i - i| + (a_i + i)\right\} = 2\sum_{i=1}^{n} \max\{a_i, i\}.$$

Vậy $S_n$ là một số chẵn.

Ta có $S_n = 2\sum_{i=1}^{n} \max\{a_i, i\} - n(n + 1)$; vậy

$$S_n \le 4\left\{n + (n - 1) + \dots + \left(\frac{n}{2} + 1\right)\right\} - n(n + 1) = \frac{n^2}{2}$$

nếu $n$ chẵn, và

$$S_n \le 4\left\{n + (n - 1) + \dots + \left(\left[\frac{n}{2}\right] + 2\right)\right\} + 2\left(\left[\frac{n}{2}\right] + 1\right) - n(n + 1) = \frac{n^2 - 1}{2}$$

nếu $n$ lẻ.

Trong cả hai trường hợp, dấu đẳng thức đạt được tại hoán vị $(n, n - 1, \dots, 1)$, tức là đối với hoán vị này thì $S_n$ có giá trị lớn nhất.

Xét một hoán vị $(a_1, a_2, \dots, a_n)$ có số $a_p < a_{p+1}$ ($1 \le p \le n - 1$) và gọi $S_n$ tương ứng với nó là $S_n^{(1)}$. Đổi chỗ hai số $a_p$ và $a_{p+1}$ cho nhau ta được hoán vị mới có $S_n$ tương ứng là $S_n^{(2)}$. Ta có

$$S_n^{(2)} - S_n^{(1)} = A + B,$$

với

$$A = |a_{p+1} - p| - |a_{p+1} - (p + 1)|, \qquad B = |a_p - (p + 1)| - |a_p - p|.$$

Ta thấy $A$ và $B$ chỉ nhận các giá trị $0, 1, -1$, nhưng ít nhất một trong $A, B$ nhận giá trị $1$. Vậy $S_n^{(2)} - S_n^{(1)}$ chỉ có thể bằng $0$ hoặc bằng $2$.

Xuất phát từ hoán vị $(1, 2, \dots, n)$ có $S_n = 0$ ta thực hiện các phép đổi chỗ lần lượt các số $n - 1, n - 2, \dots, 1$ cho từng số đứng liền sau. Đối với mỗi số ta tiến hành đến khi chúng ở vị trí cuối cùng. Cuối cùng ta được hoán vị $(n, n - 1, \dots, 1)$. Như vậy, $S_n$ tăng từ $0$ đến giá trị lớn nhất của nó, mỗi phép đổi chỗ thì $S_n$ không đổi hoặc tăng $2$ đơn vị. Vậy $S_n$ nhận mọi giá trị chẵn trong các số từ $0$ đến $\frac{n^2}{2}$.

Ở trên ta đã chứng minh $S_n$ là một số chẵn, vậy tất cả các giá trị có thể có của $S_n$ là tất cả các số chẵn từ $0$ đến $\frac{n^2}{2}$ (tức $\left[\frac{n^2}{2}\right]$).

*Nhận xét:* Các bạn Nguyễn Văn Hưng (Đà Nẵng), Nguyễn Phương Lan (Hà Nội) có lời giải tốt.

## Bài 5/130

**Đề bài.** Đặt

$$T = x_1 + x_2 + \dots + x_n - x_1 x_2 - \dots - x_1 x_n - x_2 x_3 - \dots - x_{n-1} x_n$$

với $0 \le x_i \le 1$, $i = 1, 2, \dots, n$. Chứng minh rằng, với $n \ge 3$ ta có:

$$\frac{3n - n^2}{2} \le T \le 1.$$

**Lời giải.** Ta cố định các biến $x_2, x_3, \dots, x_n$, riêng biến $x_1 = x$ biến thiên trong đoạn $[0, 1]$. Khi đó $T$ có dạng $T = kx + b$ với các số cố định:

$$k = 1 - x_2 - x_3 - \dots - x_n \quad \text{và} \quad b = x_2 + \dots + x_n - x_2 x_3 - \dots - x_2 x_n - x_3 x_4 - \dots - x_{n-1} x_n.$$

Rõ ràng, khi này các giá trị lớn nhất và nhỏ nhất của hàm tuyến tính đạt được tại $0$ hoặc $1$ là các nút của đoạn $[0, 1]$. Chú ý rằng các số $x_2, x_3, \dots, x_n$ tuy là cố định nhưng trước khi cố định chúng lấy các giá trị tùy ý thuộc $[0, 1]$. Do vậy, sau khi áp dụng tương tự các lập luận trên vào $x_2, x_3, \dots$, ta có kết quả là: các giá trị lớn nhất và nhỏ nhất của $T$ đạt được khi một vài số trong các số $x_i$ bằng $1$, còn các số còn lại bằng $0$. Gọi số các số bằng $1$ là $m$, vậy $m$ là số nguyên và $0 \le m \le n$. Khi đó:

$$\sum_{i=1}^{n} x_i = m \quad \text{và} \quad x_1 x_2 + \dots + x_1 x_n + x_2 x_3 + \dots + x_{n-1} x_n = C_m^2,$$

nên $T = m - \frac{m(m - 1)}{2} = \frac{3m - m^2}{2}$. Nếu coi $m$ là biến liên tục thì đây là phương trình parabol mà đồ thị của nó quay bề lõm xuống dưới, tọa độ đỉnh là $\left(\frac{3}{2}; \frac{9}{8}\right)$ và cắt trục hoành ở $0$ và $3$. Bài toán của ta $m$ nguyên và $0 \le m \le n$ mà tại $m = 1, m = 2$ (là các giá trị nguyên không âm gần hoành độ của đỉnh nhất), giá trị của $T$ đều bằng $1$, nên giá trị lớn nhất $T_{\max} = 1$ đạt được tại $m = 1$ hoặc $m = 2$. Còn vì $n \ge 3$ nên $T_{\min}$ đạt được tại $m = n$ và $T_{\min} = \frac{3n - n^2}{2}$.

*Nhận xét:* Các bạn Trần Nam Dũng, Nguyễn Ngọc Văn Khoa (Đà Nẵng) có lời giải tương đối tốt.

*T.V.T.*

## Bài 6/130

**Đề bài.** Giả sử $a > 0$, lập dãy số $(x_k)$ ($k = 0, 1, 2, \dots$) theo quy luật

$$x_0 = a, \qquad x_{k+1} = x_k + \frac{1}{x_k^2} \quad (k = 0, 1, \dots).$$

1) Chứng minh rằng tồn tại hai số dương $\alpha$ và $A$, và hãy xác định hai số ấy, sao cho

$$\lim_{n \to \infty} \frac{x_n^\alpha}{n} = A.$$

2) Chứng minh rằng tồn tại một số dương $B$ sao cho với mọi $n$:

$$\sum_{k=1}^{n} \frac{1}{x_k^4} < B.$$

**Lời giải.**

1) Ta có với $k = 0, 1, \dots$:

$$x_{k+1}^3 = x_k^3 + 3 + \frac{3}{x_k^3} + \frac{1}{x_k^6}. \qquad (1)$$

Từ $(1)$ suy ra

$$x_{k+1}^3 > x_k^3 + 3.$$

Viết các bất đẳng thức này cho $k$ từ $0$ đến $n - 1$, rồi cộng lại thì được

$$x_n^3 > x_0^3 + 3n \quad (n \ge 1). \qquad (2)$$

Nhờ $(2)$, từ $(1)$ suy ra với $k \ge 1$:

$$x_{k+1}^3 < x_k^3 + 3 + \frac{3}{x_0^3 + 3k} + \frac{1}{(x_0^3 + 3k)^2} < x_k^3 + 3 + \frac{1}{k} + \frac{1}{9k^2}.$$

Viết các bất đẳng thức này cho $k$ từ $1$ đến $n - 1$, rồi cộng lại thì được

$$x_n^3 < x_1^3 + 3(n - 1) + \sum_{k=1}^{n-1} \frac{1}{k} + \frac{1}{9}\sum_{k=1}^{n-1} \frac{1}{k^2} < x_1^3 + 3n + \sum_{k=1}^{n} \frac{1}{k} + \frac{1}{9}\sum_{k=1}^{n} \frac{1}{k^2}. \qquad (3)$$

Để ý rằng

$$\sum_{k=1}^{n} \frac{1}{k^2} < 1 + \frac{1}{1 \cdot 2} + \frac{1}{2 \cdot 3} + \dots + \frac{1}{(n - 1)n} = 1 + \left(1 - \frac{1}{2}\right) + \left(\frac{1}{2} - \frac{1}{3}\right) + \dots + \left(\frac{1}{n - 1} - \frac{1}{n}\right) = 2 - \frac{1}{n} < 2, \qquad (4)$$

và theo bất đẳng thức Cô-si – Bu-nhi-a-cốp-xki

$$\left(\sum_{k=1}^{n} \frac{1}{k}\right)^2 \le n\sum_{k=1}^{n} \frac{1}{k^2} < 2n,$$

do đó

$$\sum_{k=1}^{n} \frac{1}{k} < \sqrt{2n}. \qquad (5)$$

Nhờ $(4)$ và $(5)$, từ $(2)$ và $(3)$ suy ra

$$\frac{x_0^3}{n} + 3 < \frac{x_n^3}{n} < \frac{x_1^3}{n} + 3 + \sqrt{\frac{2}{n}} + \frac{2}{9n}.$$

Cho $n \to \infty$, ta thấy rằng

$$\lim_{n \to \infty} \frac{x_n^3}{n} = 3.$$

Vậy $\alpha = 3$ và $A = 3$.

2) Để ý rằng $a = x_0 < x_1 < \dots < x_n < \dots$. Ta có với $k = 0, 1, \dots$:

$$\frac{1}{x_k} - \frac{1}{x_{k+1}} = \frac{x_{k+1} - x_k}{x_k x_{k+1}} = \frac{1}{x_k^3 x_{k+1}} > \frac{1}{x_{k+1}^4}.$$

Viết các bất đẳng thức này cho $k = 0, 1, \dots, n - 1$, rồi cộng lại thì được

$$\frac{1}{x_0} - \frac{1}{x_n} > \sum_{k=1}^{n} \frac{1}{x_k^4},$$

do đó

$$\sum_{k=1}^{n} \frac{1}{x_k^4} < \frac{1}{x_0} = \frac{1}{a}.$$

*Nhận xét:* Bạn Trần Nam Dũng (Đà Nẵng) có lời giải tốt nhất (dùng hàm $\ln n$ ở phần 1 thay cho ước lượng $(5)$).

## Bài 7/130

**Đề bài.** Tìm tất cả các hàm $f(x)$, xác định với mọi $x$ và thỏa mãn điều kiện

$$f(x + y) + f(x - y) = 2f(x)\cos y \quad \text{với mọi } x \text{ và } y.$$

**Lời giải.** Cho $x$ và $y$ lần lượt các giá trị $x = t - \frac{\pi}{2},\ y = \frac{\pi}{2}$; $x = \frac{\pi}{2},\ y = t - \frac{\pi}{2}$; $x = 0,\ y = t - \pi$, thì từ hệ thức đã cho suy ra:

$$\begin{aligned}
f(t) + f(t - \pi) &= 2f\left(t - \frac{\pi}{2}\right)\cos\frac{\pi}{2} = 0, \\
f(t) + f(\pi - t) &= 2f\left(\frac{\pi}{2}\right)\cos\left(t - \frac{\pi}{2}\right) = 2f\left(\frac{\pi}{2}\right)\sin t, \\
f(t - \pi) + f(\pi - t) &= 2f(0)\cos(t - \pi) = -2f(0)\cos t.
\end{aligned}$$

Cộng hai hệ thức đầu và để ý đến hệ thức thứ ba, thì được

$$f(t) = f(0)\cos t + f\left(\frac{\pi}{2}\right)\sin t.$$

Từ đó suy ra rằng dạng tổng quát của các hàm phải tìm là $f(x) = A\cos x + B\sin x$, trong đó $A, B$ là hai số tùy ý.

*Nhận xét:* Các bạn Nguyễn Kim Hưng và Trần Nam Dũng (Đà Nẵng) có lời giải đúng.

*Phan Đức Chính*

## Bài 8/130

**Đề bài.** Cho $n$ số thực tùy ý $a_1, a_2, \dots, a_n$. Chứng minh rằng hàm số

$$f(x) = a_n\cos nx + \dots + a_1\cos x$$

không thể chỉ nhận các giá trị dương.

**Lời giải.** Đặt $S(x) = \sum_{k=1}^{n} \cos kx$. Với điều kiện $\sin\frac{x}{2} \ne 0$, ta có

$$\begin{aligned}
S(x) &= \sum_{k=1}^{n} \frac{2\cos kx \sin\frac{x}{2}}{2\sin\frac{x}{2}} \\
&= \sum_{k=1}^{n} \frac{\sin\left(k + \frac{1}{2}\right)x - \sin\left(k - \frac{1}{2}\right)x}{2\sin\frac{x}{2}} \\
&= \frac{\sin\left(n + \frac{1}{2}\right)x - \sin\frac{x}{2}}{2\sin\frac{x}{2}}.
\end{aligned}$$

Ta chọn $x_m = \frac{2m\pi}{n + 1}$ ($m = 1, 2, \dots, n$) thì có $S(x_m) = -1$.

Chú ý rằng $k x_m = m x_k$ với mọi $k, m = 1, 2, \dots, n$. Ta có

$$\begin{aligned}
\sum_{m=1}^{n} f(x_m) &= \sum_{m=1}^{n} \sum_{k=1}^{n} a_k \cos k x_m \\
&= \sum_{k=1}^{n} \left(\sum_{m=1}^{n} \cos m x_k\right) a_k = \sum_{k=1}^{n} S(x_k) \cdot a_k \\
&= \sum_{k=1}^{n} (-a_k) = -\sum_{k=1}^{n} a_k.
\end{aligned}$$

Nếu $f(x)$ chỉ nhận các giá trị dương thì

$$\sum_{m=1}^{n} f(x_m) > 0 \implies -\sum_{k=1}^{n} a_k > 0.$$

Nhưng $f(0) = \sum_{k=1}^{n} a_k$, do đó $f(0) < 0$: mâu thuẫn! Vậy $f(x)$ không thể chỉ nhận các giá trị dương.

## Bài 9/130

**Đề bài.** Trong mặt phẳng cho bốn điểm $A, B, C, D$ trong đó không có ba điểm nào thẳng hàng. Gọi $A_1, A_2, A_3$ lần lượt là hình chiếu của $A$ trên các đường thẳng $CD, DB, BC$; $B_1, B_2, B_3$ lần lượt là hình chiếu của $B$ trên các đường thẳng $DC, CA, AD$; $C_1, C_2, C_3$ lần lượt là hình chiếu của $C$ trên các đường thẳng $AB, BD, DA$; $D_1, D_2, D_3$ lần lượt là hình chiếu của $D$ trên các đường thẳng $BA, AC, CB$.

Chứng minh rằng:

$$A_1 B_1 C_1 D_1 \sim A_2 B_2 C_2 D_2 \sim A_3 B_3 C_3 D_3.$$

**Lời giải.** Dễ dàng chứng minh được các tứ giác $A_i B_i C_i D_i$ ($i = 1, 2, 3$) đều đồng dạng với tứ giác $ABCD$ bằng cách sau:

- Nếu $ABCD$ là tứ giác lồi thì chứng minh $\triangle A_i B_i C_i \sim \triangle ABC$, $\triangle A_i B_i D_i \sim \triangle ABD$.
- Nếu $ABCD$ không là tứ giác lồi, chẳng hạn $D$ nằm trong $\triangle ABC$, thì chứng minh $\triangle A_i B_i D_i \sim \triangle ABD$, $\triangle A_i C_i D_i \sim \triangle ACD$.

Từ đó suy ra điều phải chứng minh.

*Nhận xét:* Các bạn Huỳnh Đức Thắng, Huỳnh Hữu Phúc (Qui Nhơn) có lời giải tốt. Nhiều bạn mắc sai lầm chỉ chứng minh các tứ giác có các góc bằng nhau rồi kết luận chúng đồng dạng (như vậy thì mọi hình chữ nhật đều đồng dạng với nhau (?)), hoặc chỉ chứng minh các cạnh tỉ lệ rồi kết luận đồng dạng.

## Bài 10/130

**Đề bài.** Giải phương trình

$$\sqrt{x^2 - 2\sqrt{3x} - 2} + \sqrt{x^2 - 3\sqrt{3x} + 4} = 3.$$

**Lời giải.**

*Cách 1 (của Nguyễn Thanh Hà – 12C Lý Thường Kiệt, Hà Nội).*

Điều kiện để phương trình có nghĩa: $x \ge 0$. Phương trình đã cho được biến đổi như sau:

$$\begin{aligned}
\sqrt{x^2 - 3\sqrt{3x} + 4} &= 3 - \sqrt{x^2 - 2\sqrt{3x} - 2} \\
6\sqrt{x^2 - 2\sqrt{3x} - 2} &= \sqrt{3x} + 3 \\
36\left(x^2 - 2\sqrt{3x} - 2\right) &= 3x + 9 + 6\sqrt{3x} \\
12x^2 - 108 - (x - 3) - 26\sqrt{3}\left(\sqrt{x} - \sqrt{3}\right) &= 0 \\
12(x + 3)\left(\sqrt{x} + \sqrt{3}\right)\left(\sqrt{x} - \sqrt{3}\right) - \left(\sqrt{x} + \sqrt{3}\right)\left(\sqrt{x} - \sqrt{3}\right) - 26\sqrt{3}\left(\sqrt{x} - \sqrt{3}\right) &= 0 \\
\left(\sqrt{x} - \sqrt{3}\right)\left(12x\sqrt{x} + 12\sqrt{3}x + 35\sqrt{x} + 9\sqrt{3}\right) &= 0.
\end{aligned}$$

1) $\sqrt{x} - \sqrt{3} = 0$, ta có $x = 3$; thử lại ta thấy $x = 3$ là nghiệm của phương trình.

2) $12x\sqrt{x} + 12\sqrt{3}x + 35\sqrt{x} + 9\sqrt{3} = 0$. Vì vế trái $\ge 9\sqrt{3}$ nên phương trình này vô nghiệm.

*Cách 2 (của Huyền Thắng Trung – 11A Nguyễn Văn Trỗi, Can Lộc, Nghệ Tĩnh).*

Trước hết ta thấy $x = 3$ là nghiệm của phương trình đã cho. Ta chứng minh nghiệm đó là duy nhất.

- Nếu $x > 3$ thì $x^2 > 3\sqrt{3x} \implies \sqrt{x^2 - 3\sqrt{3x} + 4} > 2$, và $x^2 - 2\sqrt{3x} - 2 = x^2 - 3\sqrt{3x} + \sqrt{3x} - 2 > 1 \implies \sqrt{x^2 - 2\sqrt{3x} - 2} > 1$. Vậy vế trái của phương trình lớn hơn $3$, tức là lớn hơn vế phải.
- Nếu $x < 3$ thì $\sqrt{x^2 - 3\sqrt{3x} + 4} < 2$ và $\sqrt{x^2 - 2\sqrt{3x} - 2} < 1$, vậy vế trái phương trình nhỏ hơn vế phải.

Các bạn khác giải bằng cách đặt ẩn phụ cũng có những lời giải tốt.

*P.H.*

---

*Ghi chú của Tòa soạn:* Do số báo 130 xuất bản muộn nên khi chuẩn bị in số 133, Tòa soạn chưa nhận đủ các bài giải gửi về; vì vậy có thể còn nhiều bạn có lời giải tốt nhưng gửi đến chậm nên chưa được nêu tên.
