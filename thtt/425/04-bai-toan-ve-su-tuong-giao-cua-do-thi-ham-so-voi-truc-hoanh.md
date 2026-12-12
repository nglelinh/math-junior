---
layout: thtt_article
title: "Bài toán về sự tương giao của đồ thị hàm số với trục hoành"
slug: "04-bai-toan-ve-su-tuong-giao-cua-do-thi-ham-so-voi-truc-hoanh"
section: "Chuẩn bị thi vào đại học"
author: "Nguyễn Trường Sơn (GV THPT Yên Mô A, Ninh Bình)"
issue: 425
month: "11"
year: 2012
magazine_pages: "5–8"
pages: "5–8"
lang: vi
permalink: /thtt/425/04-bai-toan-ve-su-tuong-giao-cua-do-thi-ham-so-voi-truc-hoanh/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/425/photos/header-daihoc.webp' | relative_url }}" alt="Chuẩn bị cho kì thi tốt nghiệp THPT và thi vào Đại học">
</figure>

Bài toán về sự tương giao của đồ thị hàm số với trục hoành là một bài toán cơ bản, thường hay xuất hiện trong các kì thi Đại học, Cao đẳng. Chính vì vậy, bài viết này hi vọng sẽ là một tài liệu giúp ích một phần cho các bạn khi ôn luyện chuẩn bị cho kì thi Đại học, Cao đẳng sắp tới.

## 1. Sự tương giao của đồ thị hàm số phân thức với trục hoành

Việc tìm giao điểm của đồ thị hàm phân thức, cụ thể trong chương trình là hàm hữu tỉ bậc nhất trên bậc nhất, với trục hoành là tương đối đơn giản. Chính vì thế, bài toán về sự tương giao của đồ thị hàm số này với trục hoành thường kết hợp với một số câu hỏi phụ khác. Sau đây là một số thí dụ.

**Thí dụ 1.** *Cho hàm số $y = \dfrac{(3m+1)x - m^2 + m}{x + m}$ ($m \ne 0$). Với giá trị nào của $m$ thì tiếp tuyến tại giao điểm của đồ thị hàm số với trục hoành sẽ song song với đường thẳng $\Delta: y = x + 12$. Viết phương trình các tiếp tuyến ấy.*

**Lời giải.** Tập xác định của hàm số là $D = \mathbb{R} \setminus \{-m\}$.

Ta có $y' = \dfrac{4m^2}{(x + m)^2} > 0, \forall x \ne -m$.

Hoành độ giao điểm của đồ thị hàm số với trục hoành là nghiệm của phương trình

$$\frac{(3m+1)x - m^2 + m}{x + m} = 0 \Leftrightarrow \begin{cases} (3m+1)x - m^2 + m = 0 \\ x \ne -m. \end{cases}$$

Dễ dàng suy ra $m \ne -\dfrac{1}{3}$ và $x = \dfrac{m^2 - m}{3m + 1}$.

Hệ số góc của tiếp tuyến tại điểm có hoành độ $x_0 = \dfrac{m^2 - m}{3m + 1}$ là $k = y'(x_0) = \dfrac{(3m + 1)^2}{4m^2}$.

Do tiếp tuyến song song với đường thẳng $\Delta$ nên

$$\frac{(3m + 1)^2}{4m^2} = 1 \Rightarrow 5m^2 + 6m + 1 = 0 \Leftrightarrow \left[\begin{array}{l} m = -1 \\ m = -\dfrac{1}{5} \end{array}\right.$$

(thỏa mãn $m \ne 0, m \ne -\dfrac{1}{3}$). Vậy $m \in \left\{-1; -\dfrac{1}{5}\right\}$ thỏa mãn yêu cầu bài toán. $\square$

**Thí dụ 2.** *Cho hàm số $y = \dfrac{x + m}{x + 1}$ ($m \ne 1$) có đồ thị $(C)$. Giả sử $k$ là hệ số góc của tiếp tuyến tại giao điểm của trục hoành với đồ thị $(C)$, $k_1$ là hệ số góc của tiếp tuyến tại điểm có hoành độ $x = 1$. Tìm tất cả các giá trị của tham số $m$ sao cho $|k + k_1|$ đạt giá trị nhỏ nhất.*

**Lời giải.** Tập xác định $D = \mathbb{R} \setminus \{-1\}$.

Ta có $y' = \dfrac{1 - m}{(x + 1)^2}$.

Hoành độ giao điểm của đồ thị hàm số với trục hoành là $x = -m$.

Hệ số góc của tiếp tuyến tại điểm có hoành độ $x = -m$ là $k = \dfrac{1}{1 - m}$.

Hệ số góc của tiếp tuyến tại điểm có hoành độ $x = 1$ là $k_1 = \dfrac{1 - m}{4}$. Ta có

$$|k + k_1| = \left|\frac{1}{1 - m} + \frac{1 - m}{4}\right| = \left|\frac{1}{1 - m}\right| + \left|\frac{1 - m}{4}\right| \ge 1, \quad \forall m \ne 1.$$

Đẳng thức xảy ra khi và chỉ khi

$$\frac{1}{1 - m} = \frac{1 - m}{4} \Leftrightarrow \left[\begin{array}{l} 1 - m = 2 \\ 1 - m = -2 \end{array}\right. \Leftrightarrow \left[\begin{array}{l} m = -1 \\ m = 3. \end{array}\right.$$

Vậy $|k + k_1|$ đạt giá trị nhỏ nhất bằng $1$ khi $m \in \{-1; 3\}$. $\square$

## 2. Sự tương giao của đồ thị hàm đa thức với trục hoành

**Thí dụ 3.** *Cho hàm số $y = x^3 - mx^2 + (m + 2)x + 2m - 12$ có đồ thị $(C)$. Tìm tất cả các giá trị của $m$ biết đồ thị $(C)$ cắt trục hoành tại ba điểm phân biệt:*

*a) có hoành độ $x_1, x_2, x_3$ thỏa mãn $x_1^3 + x_2^3 + x_3^3 = 26$.*

*b) có hoành độ dương.*

*c) có hoành độ nhỏ hơn $3$.*

*d) có hoành độ lập thành một cấp số cộng.*

**Lời giải.** Hàm số xác định trên $\mathbb{R}$. Phương trình hoành độ giao điểm giữa đồ thị $(C)$ và trục hoành là

$$(x - 2)\bigl(x^2 + (2 - m)x - m + 6\bigr) = 0 \tag{1}$$

$$\Leftrightarrow \left[\begin{array}{l} x = 2 \\ x^2 + (2 - m)x - m + 6 = 0. \tag{2} \end{array}\right.$$

Đồ thị $(C)$ cắt trục hoành tại ba điểm phân biệt khi và chỉ khi PT (1) có ba nghiệm phân biệt $\Leftrightarrow$ PT (2) có hai nghiệm phân biệt $x_1, x_2$ khác $2$

$$\Leftrightarrow \begin{cases} \Delta > 0 \\ 4 + 2(2 - m) - m + 6 \ne 0 \end{cases} \Leftrightarrow \begin{cases} m^2 - 20 > 0 \\ m \ne \dfrac{14}{3} \end{cases}$$

$$\Leftrightarrow m \in (-\infty; -2\sqrt{5}) \cup \left(2\sqrt{5}; \frac{14}{3}\right) \cup \left(\frac{14}{3}; +\infty\right). \tag{*}$$

Giả sử $A(2; 0), B(x_1; 0), C(x_2; 0)$ là các điểm mà đồ thị $(C)$ cắt trục hoành.

Theo định lí Viète ta có $\begin{cases} x_1 + x_2 = m - 2 \\ x_1 x_2 = 6 - m. \end{cases}$

a) Ta có $x_1^3 + x_2^3 + x_3^3 = 26 \Leftrightarrow x_1^3 + x_2^3 = 18 \Leftrightarrow (x_1 + x_2)^3 - 3(x_1 + x_2)x_1x_2 = 18$

$$\Leftrightarrow (m - 2)^3 - 3(m - 2)(6 - m) = 18 \Leftrightarrow (m - 5)(m^2 + 2m - 2) = 0 \Leftrightarrow \left[\begin{array}{l} m = 5 \\ m = -1 \pm \sqrt{3}. \end{array}\right.$$

Kết hợp với điều kiện $(*)$ ta có $m = 5$ thỏa mãn yêu cầu đề bài.

b) Hoành độ các điểm này dương khi và chỉ khi

$$\begin{cases} x_1 + x_2 > 0 \\ x_1 x_2 > 0 \end{cases} \Leftrightarrow \begin{cases} m - 2 > 0 \\ 6 - m > 0 \end{cases} \Leftrightarrow 2 < m < 6.$$

Kết hợp với điều kiện $(*)$ suy ra $m \in \left(2\sqrt{5}; \dfrac{14}{3}\right) \cup \left(\dfrac{14}{3}; 6\right)$.

c) Hoành độ các điểm này nhỏ hơn $3$ khi và chỉ khi

$$\begin{cases} x_1 - 3 + x_2 - 3 < 0 \\ (x_1 - 3)(x_2 - 3) > 0 \end{cases} \Leftrightarrow \begin{cases} m - 2 - 6 < 0 \\ 6 - m - 3(m - 2) + 9 > 0 \end{cases} \Leftrightarrow m < \frac{21}{4}.$$

Kết hợp với điều kiện $(*)$ suy ra $m \in (-\infty; -2\sqrt{5}) \cup \left(2\sqrt{5}; \dfrac{14}{3}\right) \cup \left(\dfrac{14}{3}; \dfrac{21}{4}\right)$.

d) *Điều kiện cần.* Giả sử $(C)$ cắt trục hoành tại ba điểm phân biệt có hoành độ lần lượt là $a, b, c$. Khi đó

$$x^3 - mx^2 + (m + 2)x + 2m - 12 = (x - a)(x - b)(x - c), \quad \forall x \in \mathbb{R}$$

$$\Leftrightarrow \begin{cases} a + b + c = m \\ ab + bc + ca = m + 2 \\ abc = 12 - 2m. \end{cases}$$

$a, b, c$ theo thứ tự lập thành cấp số cộng khi $2b = a + c$. Do $a + b + c = m$ nên $b = \dfrac{m}{3}$. Khi đó

$$\frac{m^3}{27} - \frac{m^3}{9} + (m + 2)\frac{m}{3} + 2m - 12 = 0 \Leftrightarrow m = 6 \text{ hoặc } m = -6 \text{ hoặc } m = \frac{9}{2}.$$

*Điều kiện đủ.*
- Với $m = 6$, tìm được $a = 0; b = 2; c = 4$.
- Với $m = -6$, tìm được $a = -6; b = -2; c = 2$.
- Với $m = \dfrac{9}{2}$, tìm được $a = 1; b = \dfrac{3}{2}; c = 2$.

Tất cả các giá trị trên đều thỏa mãn yêu cầu bài toán. Như vậy $m \in \left\{-6; \dfrac{9}{2}; 6\right\}$. $\square$

*Lưu ý.* Ở thí dụ 3 bắt buộc phải thử lại các giá trị đã tìm được của $m$ sau khi xét điều kiện cần.

**Thí dụ 4.** *Cho hàm số $y = x^3 + mx^2 + 4$ có đồ thị $(C_m)$. Tìm $m$ để đồ thị hàm số $(C_m)$ cắt trục hoành tại một điểm duy nhất.*

**Lời giải.**

*Cách 1.* Phương trình hoành độ giao điểm của đồ thị $(C_m)$ với trục hoành là

$$x^3 + mx^2 + 4 = 0 \Leftrightarrow -m = x + \frac{4}{x^2}$$

($x = 0$ không là nghiệm của phương trình).

Xét hàm số $g(x) = x + \dfrac{4}{x^2}$ với $x \in \mathbb{R} \setminus \{0\}$. Ta có $g'(x) = 1 - \dfrac{8}{x^3}$ và $g'(x) = 0 \Leftrightarrow x = 2$.

Bảng biến thiên:

| $x$ | $-\infty$ | | $0$ | | $2$ | | $+\infty$ |
|---|---|---|---|---|---|---|---|
| $g'(x)$ | | $-$ | $\parallel$ | $-$ | $0$ | $+$ | |
| $g(x)$ | $+\infty$ | $\searrow$ | $-\infty \parallel +\infty$ | $\searrow$ | $3$ | $\nearrow$ | $+\infty$ |

Dựa vào bảng biến thiên, đồ thị $(C_m)$ cắt trục hoành tại một điểm duy nhất khi và chỉ khi $-m < 3 \Leftrightarrow m > -3$. $\square$

*Cách 2.* Đồ thị $(C_m)$ cắt trục hoành tại một điểm duy nhất trong mỗi trường hợp sau đây.

- Hàm số $f(x) = x^3 + mx^2 + 4$ không có cực trị, trong trường hợp này hàm số đồng biến trên $\mathbb{R}$, tức là $f'(x) = 3x^2 + 2mx \ge 0,\; \forall x \in \mathbb{R} \Leftrightarrow m = 0$.
- Hàm số $f(x)$ có hai cực trị cùng dấu. Ta có $f'(x) = 0 \Leftrightarrow 3x^2 + 2mx = 0 \Leftrightarrow \left[\begin{array}{l} x = 0 \\ x = -\dfrac{2m}{3}. \end{array}\right.$

Để cho $f(x)$ có hai cực trị cùng dấu thì

$$m \ne 0;\quad f(0)f\left(-\frac{2m}{3}\right) = 4\left(-\frac{8m^3}{27} + \frac{4m^3}{9} + 4\right) > 0 \Leftrightarrow m > -3 \text{ và } m \ne 0.$$

Kết hợp cả hai trường hợp suy ra $m > -3$ thỏa mãn yêu cầu bài toán. $\square$

*Lưu ý.* Hàm số $y = f(x) = ax^3 + bx^2 + cx + d$ ($a \ne 0$) có đồ thị $(C)$. Dùng tính chất của hàm số liên tục thì $(C)$ luôn cắt trục hoành.

- Đồ thị $(C)$ cắt trục hoành tại ba điểm phân biệt khi và chỉ khi hàm số có hai cực trị trái dấu nhau.
- Đồ thị $(C)$ cắt trục hoành tại đúng hai điểm khi và chỉ khi đồ thị hàm số có hai cực trị và một trong hai điểm cực trị đó nằm trên trục hoành.
- Đồ thị $(C)$ cắt trục hoành tại đúng một điểm khi và chỉ khi hàm số không có cực trị hoặc hàm số có hai cực trị cùng dấu nhau.

Bây giờ chúng ta xét hàm số $y = f(x) = ax^4 + bx^2 + c$ ($a \ne 0$) có đồ thị $(C)$. Số giao điểm của đồ thị $(C)$ với trục hoành chính là số nghiệm của phương trình

$$ax^4 + bx^2 + c = 0. \tag{3}$$

Đặt $t = x^2$ ($t \ge 0$), phương trình (3) có dạng

$$at^2 + bt + c = 0. \tag{4}$$

Bằng cách xét tính chất các nghiệm của PT (4) ta có thể tìm được các yêu cầu về tính chất các nghiệm của (3).

**Thí dụ 5.** *Cho hàm số $y = x^4 - 2(m + 1)x^2 + 2m + 1$ có đồ thị $(C_m)$. Tìm $m$ để đồ thị $(C_m)$ cắt trục $Ox$ theo thứ tự tại bốn điểm $A, B, C, D$ sao cho*

*a) $AB = BC = CD$.*

*b) Tam giác $ACK$ có diện tích bằng $4$, biết rằng $K(3; -2)$.*

**Lời giải.** Phương trình hoành độ giao điểm của $(C_m)$ và $Ox$ là $x^4 - 2(m + 1)x^2 + 2m + 1 = 0$.

Đặt $t = x^2$ ($t \ge 0$), phương trình trở thành

$$t^2 - 2(m + 1)t + 2m + 1 = 0. \tag{5}$$

Đồ thị $(C_m)$ theo thứ tự cắt trục $Ox$ tại bốn điểm phân biệt $A, B, C, D$ khi và chỉ khi PT (5) có hai nghiệm dương phân biệt. Khi đó

$$\begin{cases} \Delta > 0 \\ S > 0 \\ P > 0 \end{cases} \Leftrightarrow \begin{cases} m^2 > 0 \\ 2(m + 1) > 0 \\ 2m + 1 > 0 \end{cases} \Leftrightarrow \begin{cases} m \ne 0 \\ m > -\dfrac{1}{2}. \end{cases} \tag{*}$$

Gọi $t_1, t_2$ ($t_1 < t_2$) là hai nghiệm của PT (5). Khi đó $A(-\sqrt{t_2}; 0)$, $B(-\sqrt{t_1}; 0)$, $C(\sqrt{t_1}; 0)$, $D(\sqrt{t_2}; 0)$.

a) Ta có $AB = BC = CD \Leftrightarrow \sqrt{t_2} - \sqrt{t_1} = 2\sqrt{t_1} \Leftrightarrow t_2 = 9t_1$.

Theo định lí Viète ta có

$$\begin{cases} t_1 + t_2 = 2(m + 1) \\ t_1 t_2 = 2m + 1 \end{cases} \Rightarrow \begin{cases} 10t_1 = 2(m + 1) \\ 9t_1^2 = 2m + 1. \end{cases}$$

Suy ra $9(m + 1)^2 = 25(2m + 1) \Leftrightarrow \left[\begin{array}{l} m = 4 \\ m = -\dfrac{4}{9}. \end{array}\right.$

Kết hợp với điều kiện $(*)$ ta có $m \in \left\{-\dfrac{4}{9}; 4\right\}$ là các giá trị cần tìm.

b) Khoảng cách từ $K$ tới đường thẳng $AC$ là $d(K; AC) = |y_K| = 2$ và $AC = \sqrt{t_1} + \sqrt{t_2}$. Do đó

$$\begin{aligned}
S_{ACK} &= \frac{1}{2} AC \cdot d(K; AC) \Leftrightarrow 4 = \sqrt{t_1} + \sqrt{t_2} \\
&\Leftrightarrow t_1 + t_2 + 2\sqrt{t_1 t_2} = 16 \Rightarrow \sqrt{2m + 1} = 7 - m \\
&\Leftrightarrow \begin{cases} m \le 7 \\ m^2 - 16m + 48 = 0 \end{cases} \Leftrightarrow m = 4. \quad \square
\end{aligned}$$

## Bài tập

1. Cho hàm số $y = (x - 1)(x^2 + mx + m)$ (1). Tìm $m$ để đồ thị hàm số (1) cắt trục hoành tại ba điểm phân biệt.

2. Cho hàm số $y = x^3 - 2x^2 + (1 - m)x + m$. Tìm $m$ để đồ thị hàm số cắt trục hoành tại ba điểm phân biệt có hoành độ $x_1, x_2, x_3$ thỏa mãn điều kiện $x_1^2 + x_2^2 + x_3^2 < 4$.

3. Cho hàm số $y = x^3 - 3mx^2 + 4$ có đồ thị $(C_m)$. Tìm $m$ để đồ thị $(C_m)$ cắt trục hoành tại ba điểm phân biệt và các nghiệm đều nhỏ hơn $4$.

4. Cho hàm số $y = x^3 + 3mx^2 - 3x - 3m + 2$ có đồ thị $(C_m)$. Tìm $m$ để đồ thị $(C_m)$ cắt trục hoành tại ba điểm phân biệt có hoành độ $x_1, x_2, x_3$ sao cho $S = x_1^2 + x_2^2 + x_3^2$ đạt giá trị nhỏ nhất.

5. Tìm $m$ để đồ thị hàm số $y = -x^4 + 4mx^2 - 4m$ cắt trục hoành theo thứ tự tại bốn điểm phân biệt $A, B, C, D$ sao cho $AD = 2BC$.

6. Tìm $m$ để đồ thị các hàm số sau cắt trục hoành tại ba (hoặc bốn) điểm phân biệt có hoành độ lập thành cấp số cộng:
   a) $y = x^3 + 3mx^2 + 2m(m - 4)x + 9m^2 - m$;
   b) $y = x^4 - 2(m + 1)x^2 + 2m + 1$.

7. Chứng minh rằng nếu phương trình $x^3 - 3x^2 + 1 = 0$ có ba nghiệm phân biệt $x_1, x_2, x_3$ với $x_1 < x_2 < x_3$, thì

$$\begin{cases} |x_1| < x_2 \\ (2 - x_1)(2 + x_2)(2 + x_3) > 27. \end{cases}$$
