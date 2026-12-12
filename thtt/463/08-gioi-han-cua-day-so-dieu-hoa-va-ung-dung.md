---
layout: thtt_article
title: "Giới hạn của dãy số điều hòa và ứng dụng"
slug: "08-gioi-han-cua-day-so-dieu-hoa-va-ung-dung"
section: "Tìm hiểu sâu thêm Toán học sơ cấp"
author: "Kiều Đình Minh (GV THPT chuyên Hùng Vương, Phú Thọ)"
issue: 463
month: "01"
year: 2016
magazine_pages: "13–15"
pages: "13–15"
lang: vi
permalink: /thtt/463/08-gioi-han-cua-day-so-dieu-hoa-va-ung-dung/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/463/photos/header-timhieusauthem.webp' | relative_url }}" alt="Tìm hiểu sâu thêm Toán học sơ cấp">
</figure>

Dãy số điều hoà là dãy số với số hạng tổng quát $H_n = 1 + \dfrac{1}{2} + \dfrac{1}{3} + \dots + \dfrac{1}{n}$, $n = 1, 2, 3, \dots$. Đây là một dãy số rất nổi tiếng và quan trọng. Bài viết này chúng tôi xin được trình bày một số các tình huống áp dụng tính chất phân kỳ của dãy điều hoà trong giải toán. Chúng ta bắt đầu bằng bài toán sau:

**Bài toán 1.** *Chứng minh rằng*

$$\lim_{n \to +\infty}\left(1 + \frac{1}{2} + \frac{1}{3} + \dots + \frac{1}{n}\right) = +\infty.$$

Có khoảng gần 50 chứng minh cho kết quả này. Tuy nhiên chủ yếu theo các hướng đánh giá trội, so sánh diện tích hình phẳng qua tích phân hay sử dụng hằng số Euler. Chúng tôi xin giới thiệu hai cách cơ bản sau.

**Lời giải 1.** Xét dãy con $\{H_{2^k}\}_{k=0}^\infty$:

$$\begin{aligned}
H_1 &= 1 = 1 + 0\left(\frac{1}{2}\right);\quad H_2 = 1 + \frac{1}{2} = 1 + 1\left(\frac{1}{2}\right); \\
H_4 &= 1 + \frac{1}{2} + \left(\frac{1}{3} + \frac{1}{4}\right) > 1 + \frac{1}{2} + \left(\frac{1}{4} + \frac{1}{4}\right) = 1 + 2\left(\frac{1}{2}\right); \\
H_8 &= 1 + \frac{1}{2} + \left(\frac{1}{3} + \frac{1}{4}\right) + \left(\frac{1}{5} + \frac{1}{6} + \frac{1}{7} + \frac{1}{8}\right) \\
    &> 1 + \frac{1}{2} + \left(\frac{1}{4} + \frac{1}{4}\right) + \left(\frac{1}{8} + \frac{1}{8} + \frac{1}{8} + \frac{1}{8}\right) = 1 + 3\left(\frac{1}{2}\right).
\end{aligned}$$

Tổng quát, $H_{2^k} \ge 1 + k\left(\dfrac{1}{2}\right)$. Do dãy con $\{H_{2^k}\}_{k=0}^\infty$ không bị chặn nên dãy $\{H_n\}_{n=1}^\infty$ phân kỳ.

Lập luận tương tự, ta có thể chỉ ra với số nguyên dương tuỳ ý $M$ thì $H_{M^k} \ge 1 + k\left(\dfrac{M - 1}{M}\right)$, $k = 0, 1, \dots$

**Lời giải 2.** Sử dụng kết quả:

$$1 + \frac{1}{2} + \frac{1}{3} + \dots + \frac{1}{n} > \ln(n + 1),\quad \forall n \in \mathbb{N}^*.$$

Có nhiều cách chứng minh bất đẳng thức này. Sau đây chúng tôi giới thiệu hai cách chứng minh cơ bản nhất.

- *Cách chứng minh thứ nhất:* Sử dụng bất đẳng thức $\ln(1 + x) < x,\; \forall x > 0$, ta có:

$$1 + \frac{1}{2} + \frac{1}{3} + \dots + \frac{1}{n} > \ln(1 + 1) + \ln\left(1 + \frac{1}{2}\right) + \dots + \ln\left(1 + \frac{1}{n}\right) = \ln(n + 1).$$

- *Cách chứng minh thứ hai:* Xét hàm số $y = \dfrac{1}{x}$ trong đoạn $[1; n + 1]$. Gọi $S$ là diện tích hình thang cong được giới hạn bởi các đường $x = 1, x = n + 1, y = 0, y = \dfrac{1}{x}$. Khi đó:

$$S = \int_1^{n+1} \frac{dx}{x} = \ln x \Big|_1^{n+1} = \ln(n + 1). \quad (1)$$

Gọi $A_i$ là các điểm với toạ độ $\left(i; \dfrac{1}{i}\right)$, $i = 2, 3, \dots, n$. Kí hiệu $A_1(1; 0)$, $A_{n+1}(n + 1; 0)$. Gọi $B_i\left(i; \dfrac{1}{i - 1}\right)$, $i = 2, 3, \dots, n + 1$ và $B_1(1; 1)$. Gọi $S_1$ là diện tích của đa giác $A_1 B_1 B_2 A_2 B_3 A_3 \dots B_n A_n B_{n+1} A_{n+1}$. Khi đó:

$$S_1 = 1 + \frac{1}{2} + \frac{1}{3} + \dots + \frac{1}{n}. \quad (2)$$

Do hàm số $y = \dfrac{1}{x}$ nghịch biến trên $[1; n + 1]$ nên $S_1 > S$. Do đó từ $(1), (2)$ suy ra điều phải chứng minh.

**Bài toán 2.** *Chứng minh tồn tại giới hạn* $\displaystyle\lim_{n \to +\infty}(H_n - \ln n) = \gamma$.

**Lời giải.** Đặt $a_n = H_n - \ln(n + 1)$, $b_n = H_n - \ln n$ thì $(a_n)$ tăng vì:

$$a_n \ge a_{n-1} \Leftrightarrow \frac{1}{n} + \ln n - \ln(n + 1) \ge 0 \Leftrightarrow \frac{1}{n} \ge \ln\frac{n + 1}{n} \Leftrightarrow e \ge \left(1 + \frac{1}{n}\right)^n,$$

bất đẳng thức này đúng. Tương tự thì $(b_n)$ giảm. Mặt khác $a_n < b_n$ và $\lim_{n \to +\infty}(a_n - b_n) = \lim_{n \to +\infty}\left(\ln\dfrac{n}{n + 1}\right) = 0$. Do đó tồn tại $\lim_{n \to +\infty} a_n = \lim_{n \to +\infty} b_n = \gamma$.

Như vậy thì $1 + \dfrac{1}{2} + \dots + \dfrac{1}{n} = \gamma + \ln n + \varepsilon_n$, $\varepsilon_n \to 0$ khi $n \to +\infty$ và $\gamma$ được gọi là hằng số Euler. Chú ý rằng $\gamma = \lim(H_n - \ln n) = 0,5772156649\dots$ Cho đến nay người ta vẫn chưa biết rằng $\gamma$ là số hữu tỷ hay số vô tỷ. Tuy nhiên thì hằng số này có vai trò rất quan trọng trong toán học.

**Bài toán 3.** *Tìm giới hạn*

$$\lim_{n \to +\infty}\left(\frac{1}{n + 1} + \frac{1}{n + 2} + \dots + \frac{1}{2n}\right).$$

**Lời giải.** Ta có:

$$\frac{1}{n + 1} + \frac{1}{n + 2} + \dots + \frac{1}{2n} = H_{2n} - H_n = (\gamma + \ln 2n + \varepsilon_{2n}) - (\gamma + \ln n + \varepsilon_n) = \ln\frac{2n}{n} + (\varepsilon_{2n} - \varepsilon_n) \to \ln 2.$$

Vậy $\displaystyle\lim_{n \to +\infty}\left(\dfrac{1}{n + 1} + \dfrac{1}{n + 2} + \dots + \dfrac{1}{2n}\right) = \ln 2$.

**Bài toán 4.** *Tính giới hạn* $\displaystyle\lim_{n \to +\infty}\sqrt[n]{1 + \dfrac{1}{2} + \dots + \dfrac{1}{n}}$.

**Lời giải.** Ta có $\displaystyle\lim_{n \to +\infty}\sqrt[n]{1 + \dfrac{1}{2} + \dots + \dfrac{1}{n}} = \lim_{n \to +\infty}\sqrt[n]{\ln n + \gamma + \varepsilon_n}$.

Lại có $\sqrt[n]{\gamma} < \sqrt[n]{\ln n + \gamma + \varepsilon_n} < \sqrt[n]{n + \gamma + \varepsilon_n}$.

Mặt khác $\displaystyle\lim_{n \to +\infty}\sqrt[n]{\gamma} = \lim_{n \to +\infty}\sqrt[n]{n + \gamma + \varepsilon_n} = 1$. Do đó $\displaystyle\lim_{n \to +\infty}\sqrt[n]{1 + \dfrac{1}{2} + \dots + \dfrac{1}{n}} = 1$.

**Bài toán 5.** *Cho dãy $(u_n): u_n = \displaystyle\sum_{k=1}^n \dfrac{(-1)^{k-1}}{k}$, $n = 1, 2, \dots$. Chứng minh rằng dãy số có giới hạn hữu hạn và tìm giới hạn đó.*

**Lời giải.** Ta có:

$$u_{2m} = \sum_{k=1}^{2m} \frac{(-1)^{k-1}}{k} = \sum_{k=1}^{2m}\frac{1}{k} - 2\sum_{k=1}^{m}\frac{1}{2k} = \sum_{k=1}^{2m}\frac{1}{k} - \sum_{k=1}^{m}\frac{1}{k} = \sum_{k=1}^{m}\frac{1}{m + k}.$$

Áp dụng kết quả bài toán 3 thì $\lim_{m \to \infty} u_{2m} = \ln 2$.

Mặt khác $u_{2m+1} = \displaystyle\sum_{k=1}^{2m+1}\dfrac{(-1)^{k-1}}{k} = \sum_{k=1}^{2m}\dfrac{(-1)^{k-1}}{k} + \dfrac{1}{2m + 1} = u_{2m} + \dfrac{1}{2m + 1}$, suy ra $\lim_{m \to +\infty} u_{2m+1} = \lim_{m \to +\infty} u_{2m} = \ln 2 \Rightarrow \lim_{n \to +\infty} u_n = \ln 2$.

**Bài toán 6.** *Cho dãy số $(a_n)$, với $a_n = \dfrac{1}{1^2} + \dfrac{1}{1^2 + 2^2} + \dots + \dfrac{1}{1^2 + 2^2 + \dots + n^2}$, $n \ge 1$. Chứng minh rằng dãy $(a_n)$ hội tụ và tìm giới hạn.*

**Lời giải.** Ta có $a_{n+1} - a_n = \dfrac{1}{1^2 + 2^2 + \dots + (n + 1)^2} > 0,\; \forall n \ge 1$, suy ra dãy $(a_n)$ tăng $(1)$. Theo bất đẳng thức Bunyakovsky ta lại có:

$$\begin{aligned}
a_n &< \frac{1}{1} + \frac{1}{\dfrac{(1 + 2)^2}{2}} + \dots + \frac{1}{\dfrac{(1 + 2 + \dots + n)^2}{n}} = \frac{1}{1} + \frac{2}{9} + \dots + \frac{4n}{(n(n + 1))^2} \\
    &< \frac{1}{1} + \frac{4}{2 \cdot 3} + \dots + \frac{4}{n(n + 1)} = 1 + 4\left(\frac{1}{2} - \frac{1}{3} + \dots + \frac{1}{n} - \frac{1}{n + 1}\right) = 1 + 4\left(\frac{1}{2} - \frac{1}{n + 1}\right) < 3.
\end{aligned}$$

Như vậy dãy $(a_n)$ bị chặn trên bởi $3$ $(2)$. Từ $(1)$ và $(2)$ suy ra dãy $(a_n)$ có giới hạn hữu hạn.

Ta có:

$$\begin{aligned}
\lim_{n \to +\infty} a_n &= \lim_{n \to +\infty} \sum_{k=1}^n \frac{6}{k(k + 1)(2k + 1)} = \lim_{n \to +\infty} \sum_{k=1}^n \left(\frac{6}{k} + \frac{6}{k + 1} - \frac{24}{2k + 1}\right) \\
&= \lim_{n \to +\infty} \sum_{k=1}^n \left(\frac{12}{2k} - \frac{12}{2k + 1}\right) + \lim_{n \to +\infty} \sum_{k=1}^n \left(\frac{12}{2k + 2} - \frac{12}{2k + 1}\right) \\
&= 12 \lim_{n \to +\infty} \sum_{k=2}^n \frac{(-1)^k}{k} + 12 \lim_{n \to +\infty} \sum_{k=3}^n \frac{(-1)^k}{k} \\
&= 24 \lim_{n \to +\infty} \sum_{k=1}^n \frac{(-1)^k}{k} + 18 = 18 - 24\ln 2.
\end{aligned}$$

**Bài toán 7.** *Giả sử $x_n \in (0; 1)$ là nghiệm của phương trình $\dfrac{1}{x} + \dfrac{1}{x - 1} + \dots + \dfrac{1}{x - n} = 0$. Chứng minh dãy $(x_n)$ hội tụ. Tìm giới hạn đó.*

**Lời giải.** Đặt $f_n(x) = \dfrac{1}{x} + \dfrac{1}{x - 1} + \dots + \dfrac{1}{x - n}$, thì $f_n(x_n) = 0$. Ta thấy $0 < x_n < 1$ nên:

$$f_{n+1}(x_n) = f_n(x_n) + \frac{1}{x_n - n - 1} = \frac{1}{x_n - n - 1} < 0.$$

Trong khi đó $f_{n+1}(0^+) > 0$. Theo tính chất của hàm liên tục, trên khoảng $(0; x_n)$ có ít nhất một nghiệm của $f_{n+1}(x)$, nghiệm đó chính là $x_{n+1}$. Suy ra $x_{n+1} < x_n$, tức là dãy $(x_n)$ giảm. Do dãy này bị chặn dưới bởi $0$ nên nó hội tụ. Ta chứng minh giới hạn đó bằng $0$.

Giả sử $\lim x_n = a > 0$. Khi đó, do dãy $(x_n)$ giảm nên ta có $x_n \ge a,\; \forall n$. Do $1 + \dfrac{1}{2} + \dfrac{1}{3} + \dots + \dfrac{1}{n} \to +\infty$ khi $n \to +\infty$ nên tồn tại $N$ sao cho với mọi $n \ge N$ ta có $1 + \dfrac{1}{2} + \dfrac{1}{3} + \dots + \dfrac{1}{n} > \dfrac{1}{a}$. Khi đó với $n \ge N$ thì:

$$0 = \frac{1}{x_n} + \frac{1}{x_n - 1} + \dots + \frac{1}{x_n - n} < \frac{1}{x_n} + \frac{1}{-1} + \frac{1}{-2} + \dots + \frac{1}{-n} < \frac{1}{a} - \frac{1}{a} = 0.$$

Mâu thuẫn này chứng tỏ phải có $\lim x_n = 0$.

**Bài toán 8.** *Tồn tại hay không hai đa thức $f(x), g(x) \in \mathbb{R}[x]$ thoả mãn $\dfrac{f(x)}{g(x)} = 1 + \dfrac{1}{2} + \dfrac{1}{3} + \dots + \dfrac{1}{n}$, $n \in \mathbb{N}^*$.*

**Lời giải.** Giả sử tồn tại hai đa thức $f(x), g(x) \in \mathbb{R}[x]$ thoả mãn yêu cầu bài toán. Vì $\displaystyle\lim_{n \to +\infty}\left(1 + \dfrac{1}{2} + \dfrac{1}{3} + \dots + \dfrac{1}{n}\right) = +\infty$ nên $\displaystyle\lim_{x \to +\infty}\dfrac{f(x)}{g(x)} = +\infty$, suy ra $\deg f > \deg g$. Gọi $a_0, b_0$ lần lượt là hệ số dẫn đầu của $f(x), g(x)$ thì:

$$\lim_{x \to +\infty} \frac{f(x)}{xg(x)} = \left[\begin{aligned} &+\infty \\ &\frac{a_0}{b_0}. \end{aligned}\right. \quad (1)$$

Mặt khác với $N > 0$ tuỳ ý, ta có:

$$\begin{aligned}
0 &\le \lim_{n \to +\infty} \frac{1}{n}\left(1 + \frac{1}{2} + \dots + \frac{1}{N} + \frac{1}{N + 1} + \dots + \frac{1}{n}\right) \\
  &= \lim_{n \to +\infty} \frac{1}{n}\left[\left(1 + \frac{1}{2} + \dots + \frac{1}{N}\right) + \left(\frac{1}{N + 1} + \dots + \frac{1}{n}\right)\right] \\
  &\le \lim_{n \to +\infty} \frac{1}{n}\left(1 + \frac{1}{2} + \dots + \frac{1}{N}\right) + \lim_{n \to +\infty}\frac{1}{n}\left(\frac{1}{N + 1} + \dots + \frac{1}{n}\right) \\
  &\le 0 + \lim_{n \to +\infty}\frac{n - N}{n(N + 1)} \le \frac{1}{N}.
\end{aligned}$$

Do đó $\displaystyle\lim_{n \to +\infty}\dfrac{1}{n}\left(1 + \dfrac{1}{2} + \dots + \dfrac{1}{n}\right) = 0$. $\quad (2)$

Từ $(1)$ và $(2)$ suy ra mâu thuẫn. Vậy không tồn tại đa thức $f(x), g(x) \in \mathbb{R}[x]$ thoả mãn yêu cầu bài toán.

## Bài tập tự luyện

1. Tính giới hạn $\displaystyle\lim_{n \to +\infty}\left(\dfrac{1}{n + 1} + \dfrac{1}{n + 2} + \dots + \dfrac{1}{kn}\right)$, $k \in \mathbb{N}^*$.
2. Tính giới hạn $\displaystyle\lim_{n \to +\infty}\left(\dfrac{1}{2n + 1} + \dfrac{1}{2n + 3} + \dots + \dfrac{1}{4n - 1}\right)$.
3. Cho $m \in \mathbb{N}^*$, chứng minh dãy $(u_n)_{n \ge 1}$ xác định bởi $u_n = \displaystyle\sum_{k=0}^{mn}\dfrac{1}{n + k}$, $n = 1, 2, \dots$ hội tụ.
4. Xét sự hội tụ của dãy $u_1 = 1 + \dfrac{1}{3},\; u_2 = 1 + \dfrac{1}{3} + \dfrac{1}{5} + \dfrac{1}{7},\; u_n = 1 + \dfrac{1}{3} + \dfrac{1}{5} + \dots + \dfrac{1}{2^{n+1} - 1}$, $n = 1, 2, \dots$
5. Cho dãy số $(a_n)$ có giới hạn $\lim_{n \to +\infty} a_n = a$. Chứng minh rằng $\displaystyle\lim_{n \to +\infty}\left(\dfrac{a_1}{n + 1} + \dfrac{a_2}{n + 2} + \dots + \dfrac{a_n}{2n}\right) = a\ln 2$.
6. *(Olympic 30/4/2015)* Cho dãy số $u_n = \dfrac{e^{\frac{1}{n+1}}}{n + 1} + \dfrac{e^{\frac{1}{n+2}}}{n + 2} + \dots + \dfrac{e^{\frac{1}{2n}}}{2n}$, $\forall n \ge 1$. Tìm giới hạn $\lim_{n \to +\infty} u_n$.
7. *(PTNK TST 2015)* Cho dãy $(x_n): x_n = \dfrac{1}{n\cos n}$, $n \ge 1$. Tìm giới hạn $\displaystyle\lim_{n \to +\infty}\dfrac{x_1 + x_3 + \dots + x_{2n-1}}{x_2 + x_4 + \dots + x_{2n}}$.
8. Cho dãy $u_n = 1 - \dfrac{1}{2} + \dfrac{1}{3} + \dots + \dfrac{(-1)^{n+1}}{n} - \ln n$. Tính giới hạn $\displaystyle\lim_{n \to +\infty}\left(\sum_{i=1}^n u_i\right)$.
9. Dãy số $(x_n)$ thoả mãn điều kiện $|x_n - x_m| > \dfrac{1}{n}$, $\forall n, m \in \mathbb{N}^*;\; n < m$. Chứng minh dãy đã cho không bị chặn.
10. Chứng minh rằng dãy $(R_n)$ xác định bởi $R_n = 1 + \dfrac{1}{2} + \dots + \dfrac{1}{n} - \ln\left(n + \dfrac{1}{2} + \dfrac{1}{24n}\right)$ hội tụ tới $\gamma$.

## Mừng xuân yêu Tạp chí

> Hoa Đào, hoa Mai tỏa sắc hương  
> Báo hiệu xuân về Tạp chí ơi  
> Mừng xuân mới với khí thế mới  
> Mừng Tạp chí sang tuổi năm ba  
> Với nội dung phong phú, đa dạng  
> Mỗi chuyên mục có niềm vui riêng  
> Diễn đàn, ta vững trên bục giảng  
> Thử sức, ta có nhiều đề hay  
> Trang sai lầm, ta không chủ quan  
> Đề ra kỳ này hay giải bài kỳ trước  
> Luôn cháy bỏng nhiệt huyết trong tôi  
> Ta nâng niu có tờ báo toán  
> Ta hạnh phúc báo đăng tên mình  
> Trời đất ban tặng ta mùa xuân  
> Tạp chí tạo nguồn ta cảm hứng  
> Cùng nhau chia lửa để vươn lên.
>
> — *Nguyễn Quang Thi (GV, THPT Bảo Lộc, Lâm Đồng)*
