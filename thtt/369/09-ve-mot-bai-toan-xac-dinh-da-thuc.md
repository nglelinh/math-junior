---
layout: thtt_article
title: "Về một bài toán xác định đa thức"
slug: "09-ve-mot-bai-toan-xac-dinh-da-thuc"
section: "Tìm hiểu sâu thêm Toán học sơ cấp"
author: "Nguyễn Hữu Tâm (GV THPT chuyên Lê Quý Đôn, Bình Định)"
issue: 369
month: "03"
year: 2008
magazine_pages: "14–15"
pages: "14–15"
lang: vi
permalink: /thtt/369/09-ve-mot-bai-toan-xac-dinh-da-thuc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/369/photos/banner-toansocap.webp' | relative_url }}" alt="Chuyên mục Tìm hiểu sâu thêm Toán học sơ cấp">
</figure>

Mở đầu bài viết này ta xét các thí dụ sau:

**Thí dụ 1.** *Xác định tam thức bậc hai $f(x) = Ax^2 + Bx + C \ (A \ne 0)$ với đạo hàm cấp một $f'(x) = 2Ax + B$ sao cho $f(0) = 1$, $f(-1) = 0$, $f'(-1) = 2$.*

**Lời giải.** Từ giả thiết ta dễ dàng tìm được $A = -1$, $B = 0$ và $C = 1$. Do đó $f(x) = -x^2 + 1$. Dễ thấy $f(x)$ thỏa mãn các điều kiện của bài toán. Vậy tam thức cần tìm là $f(x) = -x^2 + 1$. $\square$

**Thí dụ 2.** *Xác định đa thức $f(x)$ có bậc không vượt quá $3$ sao cho $f(0) = 1$, $f'(0) = -1$, $f(2) = 2$, $f'(2) = 0$.*

Lời giải của thí dụ này dành cho bạn đọc.

Trên đây là hai thí dụ đơn giản về bài toán xác định đa thức khi biết giá trị của đa thức và giá trị của đạo hàm cấp một tại hai điểm. Bây giờ ta xét bài toán sau.

**Bài toán 1.** *Cho $x_1, x_2$ là hai số thực phân biệt. Xác định đa thức $f(x)$ có bậc không vượt quá $2$ sao cho $f(x_1) = a_{01}$, $f(x_2) = a_{02}$, $f'(x_2) = a_{12}$.*

**Lời giải.** Giả sử $f(x) = Ax^2 + Bx + C$, theo giả thiết ta có $Ax_1^2 + Bx_1 + C = a_{01}$, $Ax_2^2 + Bx_2 + C = a_{02}$, $2Ax_2 + B = a_{12}$.

Giải hệ này ta thu được

$$\begin{cases} A = \dfrac{a_{01} - a_{02}}{(x_1 - x_2)^2} + \dfrac{a_{12}}{x_2 - x_1} \\[8pt] B = \dfrac{a_{02}(x_1 + x_2) - 2a_{01}x_2}{(x_1 - x_2)^2} + \dfrac{a_{02} - a_{12}(x_1 + x_2)}{x_2 - x_1} \\[8pt] C = \dfrac{(a_{01}x_2 - a_{02}x_1)x_2}{(x_1 - x_2)^2} + \dfrac{(a_{12}x_2 - a_{02}x_1)x_1}{x_2 - x_1}. \end{cases} \qquad (1)$$

Với $A, B, C$ xác định ở $(1)$ thử lại thấy $f(x) = Ax^2 + Bx + C$ là đa thức thỏa mãn các điều kiện bài toán. Ta chứng minh đa thức này là nghiệm duy nhất của bài toán.

Thật vậy, giả sử tồn tại đa thức $g(x)$ có bậc không vượt quá $2$ và cũng thỏa mãn điều kiện của bài toán. Khi đó đa thức $P(x) = f(x) - g(x)$ cũng có bậc không vượt quá $2$ và thỏa mãn $P(x_1) = P(x_2) = P'(x_2) = 0$.

Theo như cách xác định của đa thức $f(x)$ ứng với trường hợp $a_{01} = a_{02} = a_{12} = 0$ ta suy ra $P(x) \equiv 0$ với mọi $x \in \mathbb{R}$. Do đó $f(x) = g(x)$.

Vậy đa thức $f(x)$ với các hệ số xác định ở $(1)$ là nghiệm duy nhất của bài toán. $\square$

Tương tự, ta có bài toán tổng quát của thí dụ 2.

**Bài toán 2.** *Cho $x_1, x_2$ là hai số thực phân biệt. Xác định đa thức $f(x)$ có bậc không vượt quá $3$ sao cho $f(x_1) = a_{01}$, $f(x_2) = a_{02}$, $f'(x_1) = a_{11}$, $f'(x_2) = a_{12}$.*

Hai bài toán trên đều là trường hợp riêng của bài toán tổng quát sau đây.

**Bài toán 3.** *Cho $x_i, a_{ki} \in \mathbb{R}$, với $i = 1, 2, \ldots, n$, $k = 0, 1, \ldots, p_i - 1$ và $x_i \ne x_j, \forall i \ne j$, trong đó $p_1 + p_2 + \cdots + p_n = N$. Xác định đa thức $H(x)$ có bậc không vượt quá $N - 1$ thỏa mãn điều kiện $H^{(k)}(x_i) = a_{ki}$, với mọi $i = 1, 2, \ldots, n$; mọi $k = 0, 1, \ldots, p_i - 1$.*

Đây là bài toán nội suy Hermite, là trường hợp tổng quát của nội suy Lagrange và nội suy Taylor. Các bạn có thể tìm hiểu sâu hơn về bài toán này trong sách *"Các bài toán nội suy và áp dụng"* của tác giả Nguyễn Văn Mậu.

Bây giờ ta xét bài toán 1 và đưa ra một vài thí dụ áp dụng. Để ý rằng đây là trường hợp riêng của bài toán 3 khi $n = 2$ và $p_1 + p_2 = 1 + 2 = 3$.

**Nhận xét.** Trong bài toán 1, với các hệ số $A, B, C$ xác định ở $(1)$, đa thức $f(x)$ tìm được có thể viết lại dưới dạng sau:

$$f(x) = \frac{a_{01}}{(x_1 - x_2)^2}(x - x_2)^2 + a_{02}(x - x_1)\left(\frac{1}{x_2 - x_1} - \frac{x - x_2}{(x_2 - x_1)^2}\right) + a_{12}(x - x_2)(x - x_1)\frac{1}{x_2 - x_1}. \qquad (2)$$

**Bài toán 4.** *Cho tam thức bậc hai $f(x) = ax^2 + bx + c, \, a \ne 0$ sao cho với mọi $x \in [0; 1]$ thì $\max\{|f(x)|, |f'(x)|\} \le 2$. Chứng minh rằng*

$$|a| \le \frac{6}{(\cos\alpha - \cos\beta)^2}, \quad \text{với mọi } \alpha, \beta \in \left(0; \frac{\pi}{2}\right), \, \alpha \ne \beta.$$

**Lời giải.** Áp dụng bài toán 1 cho đa thức $ax^2 + bx + c$, sau đó so sánh hệ số của $x^2$ ta suy ra

$$a = \frac{ax_1^2 + bx_1 + c}{(x_1 - x_2)^2} + \frac{2ax_2 + b}{x_2 - x_1} - \frac{ax_2^2 + bx_2 + c}{(x_1 - x_2)^2}.$$

Từ đó

$$|a| \le \left|\frac{ax_1^2 + bx_1 + c}{(x_1 - x_2)^2}\right| + \left|\frac{2ax_2 + b}{x_2 - x_1}\right| + \left|\frac{ax_2^2 + bx_2 + c}{(x_1 - x_2)^2}\right| \le \frac{2}{(x_1 - x_2)^2} + \frac{2}{|x_2 - x_1|} + \frac{2}{(x_1 - x_2)^2}, \quad \forall x_1, x_2 \in [0; 1].$$

Vậy $|a| \le \dfrac{6}{(\cos\alpha - \cos\beta)^2}$, với mọi $\alpha, \beta \in \left(0; \dfrac{\pi}{2}\right)$, $\alpha \ne \beta$ ($x_1 = \cos\alpha$, $x_2 = \cos\beta$). $\square$

**Bài toán 5.** *Cho $f(x)$ là đa thức có bậc không vượt quá $2$ và $x_1, x_2$ là hai số thực tùy ý khác nhau. Giả sử*

$$\frac{f(x)}{(x - x_1)(x - x_2)^2} = \frac{A}{x - x_1} + \frac{B}{x - x_2} + \frac{C}{(x - x_2)^2}.$$

*Chứng minh $A = \dfrac{f(x_1)}{(x_1 - x_2)^2}$, $B = \dfrac{f'(x_2)}{x_2 - x_1} - \dfrac{f(x_2)}{(x_2 - x_1)^2}$, $C = \dfrac{f(x_2)}{x_2 - x_1}$.*

*(Ghi chú: trong bản in có hoán đổi ký hiệu $B$ và $C$ ở đề bài; theo công thức phân tích $(2)$ dưới đây ta có $B = \dfrac{f'(x_2)}{x_2 - x_1} - \dfrac{f(x_2)}{(x_2 - x_1)^2}$ và $C = \dfrac{f(x_2)}{x_2 - x_1}$.)*

**Lời giải.** Từ công thức $(2)$ ta suy ra

$$\frac{f(x)}{(x - x_1)(x - x_2)^2} = \frac{a_{01}}{(x_1 - x_2)^2(x - x_1)} + \frac{a_{02}}{(x_2 - x_1)(x - x_2)^2} + \frac{a_{12}}{(x_2 - x_1)(x - x_2)} - \frac{a_{02}}{(x_2 - x_1)^2(x - x_2)}.$$

Từ đó thay $a_{01} = f(x_1)$, $a_{02} = f(x_2)$, $a_{12} = f'(x_2)$ ta được điều cần chứng minh. $\square$

**Nhận xét.** Trong các thí dụ trên ta chỉ mới xét bài toán 1 và chỉ xét hệ số của $x^2$. Nếu xét hệ số của $x$ hoặc hệ số tự do với những đa thức bậc không vượt quá $2$ khác nhau ta sẽ thu được rất nhiều bài toán mới khá thú vị. Sau đây là một số bài tập để các bạn rèn luyện.

### Bài tập

**Bài tập 1.** Cho tam thức bậc hai $f(x) = ax^2 + bx + c, \, a \ne 0$ thỏa mãn các điều kiện

$$\begin{cases} |f(x)| \le (\sqrt{3} - \sqrt{2})^2 \\ |f'(x)| \le \sqrt{3} - \sqrt{2} \end{cases}$$

*(với mọi $x \in [0; 1]$).* Chứng minh rằng:
a) $|a| \le 3$;
b) $|c| \le 1 + 3\sqrt{6}$.

**Bài tập 2.** Cho $a, b, c$ phân biệt thỏa mãn $ab + bc + ca = 1$. Chứng minh rằng

$$\frac{3a^2 - 1}{(a - b)^3(a - c)^3} + \frac{3b^2 - 1}{(b - a)^3(b - c)^3} + \frac{3c^2 - 1}{(c - a)^3(c - b)^3} = 0.$$

**Bài tập 3.** Cho các số $a, b, c$ theo thứ tự lập thành cấp số cộng có công sai $d$ và thỏa điều kiện

$$2(5c - 6)bc^2 - (b + c)a^3 - 2b^3(3b + c) = c^3 - 16b^3 - 6b^2 c = 1.$$

Chứng minh rằng $d$ là nghiệm phương trình $2t^4 - t - 1 = 0$.
