---
layout: thtt_article
title: "Phương pháp tìm giá trị nhỏ nhất của tập hợp các giá trị lớn nhất của hàm số"
slug: "09-phuong-phap-tim-gia-tri-nho-nhat-cua-tap-hop-cac-gia-tri-lon-nhat-cua-ham-so"
section: "Dành cho các bạn chuẩn bị thi vào đại học"
author: "Phạm Quốc Phong (Hà Tĩnh)"
issue: 256
month: "10"
year: 1998
magazine_pages: "21–22, 15"
pages: "21–22, 15"
lang: vi
permalink: /thtt/256/09-phuong-phap-tim-gia-tri-nho-nhat-cua-tap-hop-cac-gia-tri-lon-nhat-cua-ham-so/
---

Các bài toán về giá trị lớn nhất và nhỏ nhất của hàm số rất phong phú về nội dung và phương pháp giải. Trong bài báo này, chúng tôi đề cập đến bài toán:

*Tìm giá trị nhỏ nhất của tập hợp các giá trị lớn nhất của hàm số $y = |f(x)|$, trong đó $f(x)$ có chứa tham số.*

Đây là bài toán mà trên các tài liệu hiện lưu hành ta thấy:
- Các "mẫu" hàm số đưa ra xét chưa nhiều.
- Một số lời giải chỉ dừng lại ở mức độ "mô tả" kết quả (Đề 141, câu I, Bộ đề TSĐH).

Dưới đây, chúng tôi trình bày một định lí và một bài toán (thí dụ 3) để làm cơ sở cho phương pháp giải loại toán này.

Cho hàm số $y = f(k, x)$ xác định trên $D = [a, b] \subset \mathbb{R}$ trong đó $x$ là ẩn, $k$ là tham số.

Giả sử tồn tại $M = \max_D f(k, x)$, $m = \min_D f(k, x)$. Kí hiệu $u_i$ là tập giá trị của hàm số $y = f(k, x)$ ứng với $k = i$, $U = \{u_i\}$.

Ta có định lí sau:

## Định lí

Nếu hàm số $y = f(k, x)$ liên tục trên $D$ thỏa mãn hai điều kiện:
1. $M - m = 2c^2$ (trong đó $c$ là hằng số),
2. $U \supset [-c^2;\, c^2]$,

thì giá trị lớn nhất của hàm số $y = |f(k, x)|$ trên $D$ đạt nhỏ nhất khi $M + m = 0$.

**Chứng minh.** Giả sử $\alpha = \max_D |f(k, x)|$ tồn tại. Khi đó $\alpha = \max\{|M|, |m|\}$.

Vì $y = f(k, x)$ liên tục trên $D$, nên theo định lí về giá trị trung gian của hàm số liên tục thì tồn tại $x_0 \in D$ sao cho $f(x_0) = \dfrac{1}{2}(M + m)$.

Khi đó:
$$\begin{cases} M = f(x_0) + c^2 \\ m = f(x_0) - c^2 \end{cases} \implies \begin{cases} |M| = |f(x_0) + c^2| \\ |m| = |f(x_0) - c^2|. \end{cases}$$

Do đó:
$$\begin{aligned}
f(x_0) > 0 &\implies |M| > c^2 \implies \alpha > c^2, \tag{1} \\
f(x_0) < 0 &\implies |m| > c^2 \implies \alpha > c^2, \tag{2} \\
f(x_0) = 0 &\implies |M| = |m| = c^2 \implies \alpha = c^2. \tag{3}
\end{aligned}$$

Từ $(1), (2), (3)$ suy ra $\min \alpha = c^2$ khi và chỉ khi $f(x_0) = 0$ $(4)$.

Theo điều kiện (2): $U \supset [-c^2;\, c^2]$, suy ra tồn tại $x_0 \in D$ sao cho $f(x_0) = 0$ $(5)$.

Do đó, từ $(4)$ và $(5)$ suy ra giá trị nhỏ nhất của $\max_D |f(k, x)|$ đạt được khi $M + m = 0$ (đpcm).

## Các thí dụ

### Thí dụ 1
Cho hàm số $y = x + \sqrt{1 - x^2} - a$, trong đó $a$ là tham số. Tìm điều kiện của $a$ để giá trị lớn nhất của $y = |f(x)| = |x + \sqrt{1 - x^2} - a|$ đạt giá trị nhỏ nhất.

**Giải.** Tập xác định $D = [-1;\, 1]$.
$$f'(x) = 1 - \frac{x}{\sqrt{1 - x^2}}; \qquad f'(x) = 0 \iff x = \frac{1}{\sqrt{2}}.$$

Ta có bảng xét dấu của $f'(x)$ và bảng biến thiên của $f(x)$:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/256/figures/fig-09-bbt-vd1.svg' | relative_url }}" alt="Bảng biến thiên của hàm số trong Thí dụ 1">
  <figcaption>Bảng biến thiên của $f(x) = x + \sqrt{1 - x^2} - a$ trên $[-1;\, 1]$</figcaption>
</figure>

Tại $x = \dfrac{1}{\sqrt{2}}$, hàm số đạt cực đại và $y_{\text{cđ}} = f\!\left(\dfrac{1}{\sqrt{2}}\right) = \sqrt{2} - a \Rightarrow M = y_{\text{cđ}} = \sqrt{2} - a$.

Ta có:
$$\begin{cases} f(-1) = -1 - a \\ f(1) = 1 - a \end{cases} \implies m = \min_{[-1;\, 1]} f(x) = f(-1) = -1 - a.$$

Ta có $y = f(x)$ liên tục trên $[-1, 1]$ và $M - m = \sqrt{2} + 1$. Khi $a$ thay đổi, hiển nhiên $U \supset \left[-\dfrac{1 + \sqrt{2}}{2},\; \dfrac{1 + \sqrt{2}}{2}\right]$.

Áp dụng định lí trên, ta có: Giá trị nhỏ nhất của $\max_{[-1;\, 1]} |f(x)| = \dfrac{1 + \sqrt{2}}{2}$, đạt được khi:
$$M + m = 0 \iff a = \frac{\sqrt{2} - 1}{2}.$$
*(Lưu ý: bản in gốc ghi nhầm mẫu số là $\sqrt{2}$ ở hai biểu thức cuối; với $M - m = \sqrt{2} + 1$ thì $c^2 = \dfrac{\sqrt{2}+1}{2}$ và $M + m = \sqrt{2} - 1 - 2a = 0 \iff a = \dfrac{\sqrt{2}-1}{2}$.)*

### Thí dụ 2
Tìm $a$ để giá trị lớn nhất trên $[0, 2]$ của hàm số $y = |x^3 - 3x + a|$ là nhỏ nhất.

**Giải.** Xét hàm số $f(x) = x^3 - 3x + a$.

Khi đó $f(x)$ liên tục trên $\mathbb{R}$ nên $f(x)$ liên tục trên $[0;\, 2]$.
$$f'(x) = 3(x^2 - 1); \qquad f'(x) = 0 \iff x = 1 \quad (\text{vì } x \in [0;\, 2]).$$

Ta có bảng biến thiên:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/256/figures/fig-09-bbt-vd2.svg' | relative_url }}" alt="Bảng biến thiên của hàm số trong Thí dụ 2">
  <figcaption>Bảng biến thiên của $f(x) = x^3 - 3x + a$ trên $[0;\, 2]$</figcaption>
</figure>

Do đó $m = \min_{[0;\, 2]} f(x) = y_{\text{CT}} = a - 2$, $M = \max_{[0;\, 2]} f(x) = \max\{f(0), f(2)\} = a + 2$.

Vì:
1) $M - m = 4$,
2) Khi $a$ thay đổi thì $U \supset [-2;\, 2]$,

theo định lí, ta có $\max_{[0;\, 2]} |f(x)|$ đạt nhỏ nhất khi $M + m = 0 \iff a = 0$. Khi đó $\max_{[0;\, 2]} |f(x)| = \dfrac{4}{2} = 2$.

---

Trên đây là các bài toán thỏa mãn điều kiện $M - m$ là hằng số. Đối với các bài toán $M - m$ thay đổi, vấn đề được giải quyết như thế nào? Sau đây là một thí dụ:

### Thí dụ 3
Chứng minh rằng giá trị lớn nhất trên $[a, b]$ của hàm số $y = |x^2 + px + q|$ đạt được giá trị nhỏ nhất khi và chỉ khi $p + a + b = 0$.

**Giải.** Đặt $x = t + \dfrac{a + b}{2}$. Thế thì:
$$x_1 = a \iff t_1 = -\frac{b - a}{2}; \qquad x_2 = b \iff t_2 = \frac{b - a}{2}.$$

Hàm số đã cho trở thành:
$$f(t) = t^2 + (p + a + b)t + \frac{(a + b)^2}{4} + \frac{p(a + b)}{2} + q.$$

Bài toán đã cho dẫn tới việc chứng minh: Giá trị lớn nhất trên đoạn $\left[-\dfrac{b - a}{2},\; \dfrac{b - a}{2}\right]$ của hàm số $|f(t)|$ đạt giá trị nhỏ nhất khi và chỉ khi $p + a + b = 0$.

Ta có:
$$\begin{aligned}
f(0) &= \frac{(a + b)^2}{4} + \frac{p(a + b)}{2} + q, \\
f(t_1) &= \frac{(b - a)^2}{4} - \frac{(p + a + b)(b - a)}{2} + q, \\
f(t_2) &= \frac{(b - a)^2}{4} + \frac{(p + a + b)(b - a)}{2} + q.
\end{aligned}$$

Suy ra:
$$\begin{cases}
f(t_1) - f(0) = -ab - \dfrac{(p + a + b)(b - a)}{2} \\
f(t_2) - f(0) = -ab + \dfrac{(p + a + b)(b - a)}{2}
\end{cases}
\implies
\begin{cases}
|f(t_1) - f(0)| = \left|ab + \dfrac{(p + a + b)(b - a)}{2}\right| \tag{6} \\
|f(t_2) - f(0)| = \left|-ab + \dfrac{(p + a + b)(b - a)}{2}\right|. \tag{7}
\end{cases}$$

Trong hai số $ab$ và $-ab$, có một số không âm. Giả sử $ab \ge 0$. Khi đó:
- nếu $p + a + b > 0 \xrightarrow{(6)} |f(t_1)| + |f(0)| > ab$, $(8)$
- nếu $p + a + b < 0 \xrightarrow{(7)} |f(t_2)| + |f(0)| > ab$, $(9)$
- nếu $p + a + b = 0 \implies |f(t_1)| + |f(0)| = |f(t_2)| + |f(0)| = |ab|$. $(10)$

Giả sử $\alpha$ là giá trị nhỏ nhất (nếu có) của $\max_{\left[-\frac{b-a}{2},\, \frac{b-a}{2}\right]} |f(t)|$. Từ $(8), (9), (10)$ suy ra: giá trị nhỏ nhất $\alpha$ tồn tại chỉ khi $p + a + b = 0$ (khi đó $\alpha = \dfrac{|ab|}{2}$).

Bây giờ giả sử có $p + a + b = 0$. Khi đó:
$$f(t) = t^2 + \frac{(a + b)^2}{4} + \frac{p(a + b)}{2} + q.$$

Dễ dàng thấy hàm $f(t)$ thỏa mãn các điều kiện của định lí và $M - m = \dfrac{(b - a)^2}{4}$, nên $\min\left\{\max_{\left[-\frac{b-a}{2},\, \frac{b-a}{2}\right]} |f(t)|\right\} = \dfrac{(b - a)^2}{8}$ *(trong bản in gốc tác giả viết $M - m = ab$ và $\alpha = \dfrac{|ab|}{2}$)*.

Vậy điều kiện cần và đủ để tập các giá trị lớn nhất của hàm $y = |x^2 + px + q|$ trên $[a, b]$ đạt giá trị nhỏ nhất là $p + a + b = 0$.

## Bài tập đề nghị

Cuối cùng, đề nghị các bạn áp dụng định lí và các phương pháp lập luận trên để giải các bài toán sau đây:

- **Bài toán 1.** Tìm $a$ sao cho giá trị lớn nhất của hàm số $y = |-2x^2 + x + a|$ trên đoạn $[-1;\, 1]$ là nhỏ nhất.
- **Bài toán 2.** Tìm $a$ để giá trị lớn nhất trên $[-1, 0]$ của hàm số $y = \left|\dfrac{x^2 + (a + 1)x + 1 - a}{x - 1}\right|$ là nhỏ nhất.
- **Bài toán 3.** Tìm giá trị nhỏ nhất của tập các giá trị lớn nhất của hàm $y = |x^2 + px + q|$ trên $[-1;\, 1]$.
- **Bài toán 4.** Tìm mối liên hệ giữa $a, b, c$ để tập các giá trị lớn nhất của hàm số $y = |ax^2 + bx + c|$ đạt giá trị nhỏ nhất.

> **Đính chính** *(trang 15)*: Số 8 (254), trang 17, cột phải, dòng 16 xin sửa lại là: *"dương $(a, b)$ sao cho $a^2 b + a + b$ chia hết cho $ab^2 + b + 7$"*. Thành thật xin lỗi tác giả và bạn đọc.
