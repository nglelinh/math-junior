---
layout: thtt_article
title: "Ứng dụng phương pháp xấp xỉ đều một hàm số bởi hàm đa thức trong bài toán ước lượng cực trị trên đoạn"
slug: 08-ung-dung-phuong-phap-xap-xi-deu-mot-ham-so-boi-ham-da-thuc
section: "Tìm hiểu sâu thêm Toán học sơ cấp"
author: "Phạm Bắc Phú (GV THPT chuyên Lê Hồng Phong, Nam Định)"
issue: 493
month: "07"
year: 2018
magazine_pages: "20–23"
pages: [22, 23, 24, 25]
lang: vi
permalink: /thtt/493/08-ung-dung-phuong-phap-xap-xi-deu-mot-ham-so-boi-ham-da-thuc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/493/photos/header-tim-hieu-sau.webp' | relative_url }}" alt="Chuyên mục Tìm hiểu sâu thêm Toán học sơ cấp">
</figure>

**Đặt vấn đề.** Trong thực tế nhiều khi ta phải tìm hiểu và dự đoán các quy luật của sự việc (giả định là sự việc tồn tại quy luật nào đó). Theo quan điểm hàm, công việc này có thể là: Căn cứ trên sự việc đã xảy ra ta có lượng hữu hạn các cặp quan hệ $(x_i; y_i)$ mà $x_i \in [a; b], \forall i = \overline{1, n}$; để dự báo cặp quan hệ $(\alpha; \beta)$ cho tương lai, ta cần xây dựng hàm $y = f(x)$ mà $y_i = f(x_i), \forall i = \overline{1, n}$ đồng thời $\beta = f(\alpha)$. Bài toán ta vừa đặt ra được gọi là bài toán nội suy hàm $f(x)$ với $n$ mốc nội suy $x_1, x_2, \dots, x_n$ (về mặt hình học, đây là bài toán dựng đường cong đi qua $n$ điểm cho trước của mặt phẳng). Nói chung nghiệm $f(x)$ không duy nhất và người ta đi giải quyết hai khâu: Lựa chọn các mốc quan sát (mốc nội suy) $(x_i; y_i)$; tìm hàm đa thức $P_m(x)$ bậc $m$ sao cho độ sai lệch giữa $f(x)$ và $P_m(x)$ trên đoạn $[a; b]$ là ít nhất, nghĩa là $\max\limits_{[a; b]} |f(x) - P_m(x)| \to \min \quad (*)$. Nếu có $P_m(x)$ thỏa mãn $(*)$ và $P_m(x_i) = y_i, \forall i = \overline{1, n}$ thì $P_m(x)$ gọi là đa thức xấp xỉ đều tốt nhất của $f(x)$ trên đoạn $[a; b]$.

Sau đây bài viết giới thiệu với bạn đọc một số kết quả về xấp xỉ đều $f(x)$ bởi đa thức và ứng dụng trong giải toán ước lượng cực trị trên đoạn.

## A. Xấp xỉ $f(x)$ bằng hằng số

**Bài toán tổng quát 1.** *Cho hàm số $f(x)$ liên tục trên đoạn $[a; b]$. Tìm số thực $A$ sao cho $\max\limits_{[a; b]} |f(x) - A| \to \min$.*

**Lời giải.** Từ tính liên tục của $f(x)$ trên đoạn $[a; b]$ suy ra tồn tại các số $L, m, M$ cho bởi:

$$L = \max_{[a; b]} |f(x) - A|, \quad m = \min_{[a; b]} f(x) = f(x_1), \quad M = \max_{[a; b]} f(x) = f(x_2) \quad \text{với } x_1, x_2 \in [a; b].$$

- Ta có: $\begin{cases} L \ge |f(x_2) - A| = |M - A| \\ L \ge |f(x_1) - A| = |m - A|, \end{cases}$ suy ra:

$$2L \ge |M - A| + |A - m| \ge |M - A + A - m| = M - m \Rightarrow L \ge \frac{M - m}{2}. \qquad (1)$$

Đẳng thức trong $(1)$ xảy ra khi và chỉ khi

$$\begin{cases} (M - A)(A - m) \ge 0 \\ |M - A| = |m - A| = \dfrac{M - m}{2} \end{cases} \Rightarrow A = \frac{M + m}{2}.$$

- Ngược lại, khi $A = \dfrac{M + m}{2}$, $\forall x \in [a; b]$ có:

$$m - \frac{M + m}{2} \le f(x) - A \le M - \frac{M + m}{2} \Leftrightarrow |f(x) - A| \le \frac{M - m}{2}.$$

Dấu bằng xảy ra chẳng hạn khi $x \in \{x_1; x_2\}$. Do đó $\max\limits_{[a; b]} |f(x) - A| = \dfrac{M - m}{2}$.

Vậy $\max\limits_{[a; b]} |f(x) - A|$ đạt giá trị nhỏ nhất khi và chỉ khi $A = \dfrac{M + m}{2}$.

*Nhận xét.* Trong lời giải trên, thực chất ta đã dùng hai mốc nội suy là $x_1, x_2$.

**Thí dụ 1.** *Tìm số thực $a$ để giá trị lớn nhất của biểu thức $|x + \sqrt{1 - x^2} - a|$ là nhỏ nhất.*

**Hướng giải.** Đặt $f(x) = x + \sqrt{1 - x^2}$ thì $f(x)$ liên tục trên tập xác định là đoạn $[-1; 1]$.

- Việc tìm GTLN, GTNN của $f(x)$ xin dành cho bạn đọc, kết quả như sau:
  $$m = \min_{[-1; 1]} f(x) = f(-1) = -1, \qquad M = \max_{[-1; 1]} f(x) = f\left(\frac{1}{\sqrt{2}}\right) = \sqrt{2}.$$
- Sử dụng kết quả của Bài toán tổng quát 1 có đáp số $a = \dfrac{\sqrt{2} - 1}{2}$.

## B. Xấp xỉ $f(x)$ bằng nhị thức bậc nhất

**Bài toán tổng quát 2.** *Cho hàm số $f(x)$ liên tục trên đoạn $[a; b]$. Tìm các số thực $\alpha$ và $\beta$ sao cho $\max\limits_{[a; b]} |f(x) - (\alpha x + \beta)| \to \min$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/493/figures/hinh-13-xap-xi-tuyen-tinh.svg' | relative_url }}" alt="Đồ thị xấp xỉ tuyến tính đều của hàm lồi trên đoạn [a; b]">
</figure>

Nếu $f(x)$ là hàm tuyến tính thì xấp xỉ đều tốt nhất của $f(x)$ là chính nó. Bây giờ ta xét $f(x)$ không tuyến tính, $f(x)$ là hàm lồi (hoặc lõm) và có đạo hàm trên $[a; b]$, có kết quả là đường thẳng $y = \alpha x + \beta$ song song và cách đều các đường thẳng $AB$ và $\Delta$ với $\Delta$ là một tiếp tuyến song song với dây cung $AB$ của đồ thị $(C): y = f(x)$, ở đó $A, B$ thuộc đồ thị $(C)$ có hoành độ lần lượt là $a, b$.

Như vậy $\alpha$ là hệ số góc của đường thẳng $AB$ hay $\alpha = \dfrac{f(b) - f(a)}{b - a}$.

$c$ là nghiệm trên đoạn $[a; b]$ của phương trình $f'(c) = \alpha$; $\beta = \dfrac{f(a) + f(c) - (a + c)\alpha}{2}$.

Ta có thể mở rộng kết quả trên cho trường hợp đồ thị $(C)$ trên đoạn $[a; b]$ nằm hoàn toàn về một phía của dây cung $AB$, khi đó $c$ là hoành độ tiếp điểm ứng với tiếp tuyến có phương $AB$ và ở xa $AB$ nhất. Các mốc nội suy được xét ở đây là $a, c, b$.

**Thí dụ 2.** *Tìm các số thực $\alpha$ và $\beta$ sao cho $\max\limits_{[0; 1]} |x^3 - (\alpha x + \beta)|$ đạt giá trị nhỏ nhất.*

**Phân tích.**

- Đồ thị $(C)$ của hàm số $y = x^3$ trên đoạn $[0; 1]$ nằm bên dưới dây cung $AB$ với $A(0; 0)$ và $B(1; 1)$.
- Đường thẳng $AB$ có phương trình: $y = x$.
- Giải ĐK: $\begin{cases} (x^3)' = 1 \\ 0 < x < 1 \end{cases}$ được nghiệm $x = c = \dfrac{1}{\sqrt{3}}$, tiếp tuyến song song với $AB$ trên cung $AB$ là $\Delta: y = x - \dfrac{2}{3\sqrt{3}}$.
- Đường thẳng $y = \alpha x + \beta$ song song cách đều $AB$ và $\Delta$ nên tìm được $\alpha x + \beta \equiv \dfrac{1}{2}\left[x + \left(x - \dfrac{2}{3\sqrt{3}}\right)\right]$ hay $\alpha = 1, \beta = -\dfrac{1}{3\sqrt{3}}$.

Sau đây ta trình bày lời giải sơ cấp cho Thí dụ này với các mốc nội suy là $0, \dfrac{1}{\sqrt{3}}, 1$.

**Lời giải.** Hàm số $F(x) = x^3 - (\alpha x + \beta)$ liên tục trên $[0; 1]$ nên tồn tại $L = \max\limits_{[0; 1]} |x^3 - (\alpha x + \beta)|$.

- Ta có: $\begin{cases} L \ge |F(0)| = |-\beta| \\[4pt] L \ge \left|F\left(\dfrac{1}{\sqrt{3}}\right)\right| = \left|\dfrac{1}{3\sqrt{3}} - \dfrac{\alpha}{\sqrt{3}} - \beta\right| \\[6pt] L \ge |F(1)| = |1 - \alpha - \beta|. \end{cases}$

Sử dụng BĐT về dấu giá trị tuyệt đối suy ra:

$$2\sqrt{3}L \ge (\sqrt{3} - 1)|F(0)| + \sqrt{3}\left|F\left(\frac{1}{\sqrt{3}}\right)\right| + |F(1)|$$

$$\ge \left|(\sqrt{3} - 1)(-\beta) + \sqrt{3}\left(-\frac{1}{3\sqrt{3}} + \frac{\alpha}{\sqrt{3}} + \beta\right) + 1 - \alpha - \beta\right| \Rightarrow 2\sqrt{3}L \ge \left|\frac{2}{3}\right| \Rightarrow L \ge \frac{1}{3\sqrt{3}}. \qquad (2)$$

Dấu bằng trong $(2)$ xảy ra khi và chỉ khi

$$\begin{cases} |-\beta| = \dfrac{1}{3\sqrt{3}} \\[6pt] \left|\dfrac{1}{3\sqrt{3}} - \dfrac{\alpha}{\sqrt{3}} - \beta\right| = \dfrac{1}{3\sqrt{3}} \\[6pt] |1 - \alpha - \beta| = \dfrac{1}{3\sqrt{3}} \end{cases} \Leftrightarrow \begin{cases} \alpha = 1 \\[4pt] \beta = -\dfrac{1}{3\sqrt{3}}. \end{cases}$$

- Ngược lại, ta chỉ ra khi $\alpha = 1, \beta = -\dfrac{1}{3\sqrt{3}}$ thì $L = \max\limits_{[0; 1]} |F(x)| = \dfrac{1}{3\sqrt{3}}$.

Thật vậy, $F(x) = x(x^2 - 1) + \dfrac{1}{3\sqrt{3}} \le \dfrac{1}{3\sqrt{3}}, \forall x \in [0; 1]$.

Lại có với mọi $x \in [0; 1]$ thì:

$$F(x) + \frac{1}{3\sqrt{3}} = x^3 + \frac{1}{3\sqrt{3}} + \frac{1}{3\sqrt{3}} - x \ge 3\sqrt[3]{x^3\cdot\frac{1}{3\sqrt{3}}\cdot\frac{1}{3\sqrt{3}}} - x = 0.$$

Từ đó suy ra $\forall x \in [0; 1]: -\dfrac{1}{3\sqrt{3}} \le F(x) \le \dfrac{1}{3\sqrt{3}}$ hay $|F(x)| \le \dfrac{1}{3\sqrt{3}}$. Khi $x \in \left\{0; \dfrac{1}{\sqrt{3}}; 1\right\}$ thì $|F(x)| = \dfrac{1}{3\sqrt{3}}$.

Vậy $L = \max\limits_{[0; 1]} |F(x)| = \dfrac{1}{3\sqrt{3}}$ và $\alpha = 1, \beta = -\dfrac{1}{3\sqrt{3}}$.

## C. Sử dụng đa thức Chebyshev

**Định nghĩa.** *Cho số tự nhiên $n$, đa thức $T_n(x) = \cos(n \arccos x)$ với $x \in [-1; 1]$, gọi là đa thức Chebyshev bậc $n$.*

Có thể dễ dàng chỉ ra một số trường hợp ban đầu sau:

$$T_0(x) = 1, \quad T_1(x) = x, \quad T_2(x) = 2x^2 - 1, \quad T_3(x) = 4x^3 - 3x, \quad T_4(x) = 8x^4 - 8x^2 + 1, \quad T_5(x) = 16x^5 - 20x^3 + 5x, \dots$$

Người ta chứng minh được một số tính chất sau:

**Tính chất 1.** *$\max\limits_{[-1; 1]} |T_n(x)| = 1$, hơn nữa khi $n \in \mathbb{N}^*$, giá trị lớn nhất này đạt được tại $n + 1$ điểm $t_k = \cos\dfrac{k\pi}{n}$ ($k = \overline{0, n}$) và $T_n(t_k) = (-1)^k$.*

**Tính chất 2.** *Với mọi đa thức $P(x)$ bậc $n$ có hệ số của $x^n$ bằng $1$, ta có:*

$$\max_{[-1; 1]} |P(x)| \ge \max_{[-1; 1]} \left|\frac{T_n(x)}{2^{n-1}}\right| = \frac{1}{2^{n-1}}.$$

Dựa trên hai tính chất này có thể giúp ta chỉ ra được các mốc nội suy cần thiết trong bài toán và ở những trường hợp đơn giản có thể chỉ được ngay đáp số. Sau đây ta xét một số thí dụ minh họa:

**Thí dụ 3.** *Xét các số thực $a, b, c, d$ tùy ý, hãy tìm giá trị nhỏ nhất của biểu thức $\max\limits_{[-1; 1]} |x^4 + ax^3 + bx^2 + cx + d|$. Với giá trị nào của $a, b, c, d$ thì xảy ra giá trị nhỏ nhất đó.*

**Phân tích.** Theo tính chất 2, ta có giá trị nhỏ nhất cần tìm là $\dfrac{1}{8}$, điều này xảy ra khi $x^4 + ax^3 + bx^2 + cx + d \equiv \dfrac{T_4(x)}{8}$ hay $a = c = 0, b = -1, d = \dfrac{1}{8}$. Các mốc nội suy sử dụng là $x_k = \cos\dfrac{k\pi}{4}$ ($k = \overline{0, 4}$).

**Lời giải.** Đặt $F(x) = |x^4 + ax^3 + bx^2 + cx + d|$ và gọi $L = \max\limits_{[-1; 1]} F(x)$.

- Ta có:

$$\begin{cases}
L \ge F(-1) = |1 - a + b - c + d| & (3) \\[4pt]
L \ge F\left(-\dfrac{1}{\sqrt{2}}\right) = \left|\dfrac{1}{4} - \dfrac{a}{2\sqrt{2}} + \dfrac{b}{2} - \dfrac{c}{\sqrt{2}} + d\right| & (4) \\[6pt]
L \ge F(0) = |d| & (5) \\[4pt]
L \ge F\left(\dfrac{1}{\sqrt{2}}\right) = \left|\dfrac{1}{4} + \dfrac{a}{2\sqrt{2}} + \dfrac{b}{2} + \dfrac{c}{\sqrt{2}} + d\right| & (6) \\[6pt]
L \ge F(1) = |1 + a + b + c + d| & (7)
\end{cases}$$

Ta sử dụng bất đẳng thức chứa dấu giá trị tuyệt đối để tìm giá trị nhỏ nhất của $L$.

Từ $(3)$ và $(7)$ có $2L \ge |1 - a + b - c + d + 1 + a + b + c + d| \Rightarrow L \ge |1 + b + d| \quad (8)$.

Từ $(4)$ và $(6)$ có

$$2L \ge \left|\frac{1}{4} - \frac{a}{2\sqrt{2}} + \frac{b}{2} - \frac{c}{\sqrt{2}} + d + \frac{1}{4} + \frac{a}{2\sqrt{2}} + \frac{b}{2} + \frac{c}{\sqrt{2}} + d\right| \Rightarrow L \ge \left|\frac{1}{4} + \frac{b}{2} + d\right| \quad (9).$$

Từ $(5)$, $(8)$, $(9)$ suy ra:

$$4L \ge |d| + |1 + b + d| + 2\left|\frac{1}{4} + \frac{b}{2} + d\right| \ge \left|-d - 1 - b - d + \frac{1}{2} + b + 2d\right| = \frac{1}{2}.$$

Vậy có $L \ge \dfrac{1}{8}$. Dấu bằng xảy ra khi và chỉ khi:

$$\begin{cases}
|d| = |1 + b + d| = \left|\dfrac{1}{4} + \dfrac{b}{2} + d\right| = \dfrac{1}{8} & (10) \\[6pt]
|1 - a + b - c + d| = |1 + a + b + c + d| = \left|\dfrac{1}{4} + \dfrac{a}{2\sqrt{2}} + \dfrac{b}{2} + \dfrac{c}{\sqrt{2}} + d\right| = \left|\dfrac{1}{4} - \dfrac{a}{2\sqrt{2}} + \dfrac{b}{2} - \dfrac{c}{\sqrt{2}} + d\right| = \dfrac{1}{8} & (11)
\end{cases}$$

Giải $(10)$ ta được $d = \dfrac{1}{8}, b = -1$. Thay vào $(11)$ giải được $a = c = 0$.

- Thử lại, với $a = c = 0, d = \dfrac{1}{8}, b = -1$ thì $F(x) = \dfrac{1}{8}|1 - 8x^2(1 - x^2)|$. Với $x \in [-1; 1]$, ta đặt $x = \cos t$ thì

$$F(x) = \frac{1}{8}|1 - 8\cos^2 t(1 - \cos^2 t)| = \frac{1}{8}|1 - 8\cos^2 t\sin^2 t| = \frac{|\cos 4t|}{8},$$

điều này chứng tỏ $\max\limits_{[-1; 1]} F(x) = \max\limits_{\mathbb{R}} \dfrac{|\cos 4t|}{8} = \dfrac{1}{8}$.

*Kết luận:* Giá trị nhỏ nhất của biểu thức $\max\limits_{[-1; 1]} |x^4 + ax^3 + bx^2 + cx + d|$ là $\dfrac{1}{8}$, đạt được khi và chỉ khi $(a; b; c; d) = \left(0; -1; 0; \dfrac{1}{8}\right)$.

**Thí dụ 4.** *Tìm các số thực $a, b, c$ sao cho biểu thức $\max\limits_{[0; 1]} |x^3 + ax^2 + bx + c|$ đạt giá trị nhỏ nhất.*

**Phân tích.** Để sử dụng hai tính chất đã nêu của đa thức $T_3(x)$ ta cần chuyển phạm vi của biến từ đoạn $[0; 1]$ về đoạn $[-1; 1]$. Điều này có thể giải quyết nhờ phép thế $y = 2x - 1$. Khi đó bài toán $\max\limits_{[0; 1]} |x^3 + ax^2 + bx + c| \to \min$ chuyển thành bài toán sau:

$$\max_{[-1; 1]} \frac{1}{8}\big|y^3 + (2a + 3)y^2 + (4a + 4b + 3)y + (1 + 2a + 4b + 8c)\big| \to \min.$$

Như vậy có đáp số: $y^3 + (2a + 3)y^2 + (4a + 4b + 3)y + (1 + 2a + 4b + 8c) \equiv T_3(y)$, từ đó tìm ra $(a; b; c) = \left(-\dfrac{3}{2}; \dfrac{9}{16}; -\dfrac{1}{32}\right)$. Cần lưu ý rằng lời giải không nhất thiết phải trình bày theo phép thế trên, thực tế phép thế trên giúp ta chỉ ra các mốc nội suy là $y_k = \cos\dfrac{k\pi}{3}$ ($k = \overline{0, 3}$) nên các mốc nội suy ứng với biến $x$ là $0; \dfrac{1}{4}; \dfrac{3}{4}; 1$.

Trong trường hợp tổng quát, bài toán $\max\limits_{[a; b]} |F(x)| \to \min$ qua phép thế $y = \dfrac{2x - a - b}{b - a}$ đưa về bài toán $\max\limits_{[-1; 1]} |G(y)| \to \min$. Nếu $F(x)$ là đa thức bậc $n$ thì các mốc nội suy được chọn là

$$x_k = \frac{b - a}{2}\cos\left(\frac{k\pi}{n}\right) + \frac{b + a}{2} \quad (k = \overline{0, n}).$$

Trên đây là một vài điều quanh bài toán ước lượng cực trị dạng $\max\limits_{[a; b]} |F(x)| \to \min$, còn nhiều vấn đề khác do sự đa dạng của hàm $F(x)$, rất mong sự tìm tòi và trao đổi thêm của bạn đọc. Dưới đây là một số bài tập tự luyện:

## Bài tập

1. Tìm số thực $m$ sao cho:
   a) $\max\limits_{\mathbb{R}} \left|\dfrac{2x}{1 + x^2} + m\right| \to \min$.
   b) $\max\limits_{[-1; 0]} \left|\dfrac{x^2 + (m + 1)x + 1 - m}{x - 1}\right| \to \min$.
   c) $\max\limits_{\mathbb{R}} \left|\dfrac{(m - 1)\sin x - (m + 1)\cos x + 3m + 1}{\sin x - \cos x + 3}\right| \to \min$.
2. Tìm các số thực $a, b$ sao cho:
   a) $\max\limits_{[2; 6]} \left|\sqrt{x^2 - 4x + 13} - ax - b\right| \to \min$.
   b) $\max\limits_{[-1; 1]} \left|\dfrac{9}{4}\cdot\dfrac{5^x + 5^{-x} - 2}{5^x + 5^{-x} + 2} + \dfrac{3}{2}(a - b)\dfrac{5^x - 1}{5^x + 1} + 2a + b\right| \to \min$.
   c) $\max\limits_{\left[0; \frac{\pi}{2}\right]} |\sin x + ax + b| \to \min$.
   d) $\max\limits_{[1; e]} |\ln x + ax + b| \to \min$.
3. Tìm các số thực $a, b, c$ sao cho:
   a) $\max\limits_{[-1; 1]} |x^2 + ax + b| \to \min$.
   b) $\max\limits_{[-1; 1]} |x^3 + ax^2 + bx + c| \to \min$.
   c) $\max\limits_{[-1; 1]} |8x^4 + ax^2 + b| \to \min$.
4. Tìm các số thực $a, b$ biết:
   a) $|2x^2 + ax + b| \le 1, \forall x \in [-1; 1]$.
   b) $|4x^3 + ax + b| \le 1, \forall x \in [-1; 1]$.
