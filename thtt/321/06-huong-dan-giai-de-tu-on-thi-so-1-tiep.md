---
layout: thtt_article
title: "Hướng dẫn giải đề tự ôn thi số 1 (Tiếp theo số báo tháng 2–2004)"
slug: "06-huong-dan-giai-de-tu-on-thi-so-1-tiep"
section: "Chuẩn bị thi vào Đại học"
author: "Đặng Vũ Hà"
issue: 321
month: "03"
year: 2004
magazine_pages: "4–6"
pages: "4–6"
lang: vi
permalink: /thtt/321/06-huong-dan-giai-de-tu-on-thi-so-1-tiep/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/321/photos/banner-chuan-bi-dai-hoc.webp' | relative_url }}" alt="Chuyên mục Chuẩn bị thi vào Đại học">
</figure>

**Câu III.**

1) Không mất tính tổng quát giả sử $A \ge B \ge C \Rightarrow \begin{cases} \sin A \ge \sin B \ge \sin C > 0 \\ \cos A \le \cos B \le \cos C. \end{cases}$

Do $4\sin\dfrac{A - B}{2} \cdot \sin\dfrac{B - C}{2} \cdot \sin\dfrac{C - A}{2} = \sin(C - B) + \sin(B - A) + \sin(A - C)$ nên sử dụng $\sin(x + y) + \sin(x - y)$ thì vế phải ở giả thiết bài toán là:
$$2(\sin B \cos A + \sin A \cos C + \sin C \cos B).$$

Giả thiết đã cho trở thành:
$$\sin A(\cos A - \cos C) + \sin B(\cos B - \cos A) + \sin C(\cos C - \cos B) = 0 \qquad (1)$$

Vì $\begin{cases} \cos C - \cos B \ge 0 \\ \cos B - \cos A \ge 0 \end{cases}$ nên:
$$\begin{aligned}
&\sin A(\cos A - \cos C) + \sin B(\cos B - \cos A) + \sin C(\cos C - \cos B) \\
&\le \sin A(\cos A - \cos C) + \sin A(\cos B - \cos A) + \sin A(\cos C - \cos B) = 0 \qquad (2)
\end{aligned}$$

Từ $(1), (2)$ suy ra $\cos A = \cos B = \cos C$ hay $\triangle ABC$ đều (đpcm).

2) ĐK $\cos\dfrac{y}{2} \neq 0 \Leftrightarrow y \neq (2k + 1)\pi \ (k \in \mathbb{Z})$.

Nhân theo từng vế các PT của hệ ta được:
$$\begin{aligned}
&3\left(\operatorname{tg}^2\frac{y}{2} - 4\sin^2 x\right) = 12\sin(y - x)\sin(y + x) \\
&\Leftrightarrow \operatorname{tg}^2\frac{y}{2} - 4\sin^2 x = 2(1 - 2\sin^2 x - \cos 2y) \\
&\Leftrightarrow \operatorname{tg}^2\frac{y}{2} = 4\sin^2 y \qquad (1)
\end{aligned}$$

Đặt $t = \operatorname{tg}^2\dfrac{y}{2} \ge 0$ thì $(1)$ trở thành $t = \dfrac{16t}{(1 + t)^2}$.

PT này có các nghiệm $t = 0, t = 3$.

- Nếu $\operatorname{tg}\dfrac{y}{2} = 0$ thì hệ đã cho có nghiệm $(x, y) = (l\pi, 2k\pi) \ (k, l \in \mathbb{Z})$.
- Nếu $\operatorname{tg}\dfrac{y}{2} = \sqrt{3}$ thì hệ đã cho có nghiệm $(x, y) = \left(\alpha + 2l\pi, \dfrac{2\pi}{3} + 2k\pi\right)$; trong đó $\alpha \in \left(-\dfrac{\pi}{2}, 0\right)$ và $\cos\alpha = 1/7, \sin\alpha = -4\sqrt{3}/7$.
- Nếu $\operatorname{tg}\dfrac{y}{2} = -\sqrt{3}$ thì hệ đã cho có nghiệm $(x, y) = \left(-\alpha + 2l\pi, -\dfrac{2\pi}{3} + 2k\pi\right)$, trong đó $\alpha \in \left(-\dfrac{\pi}{2}, 0\right)$, $\cos\alpha = 1/7, \sin\alpha = -4\sqrt{3}/7$.

**Câu IV.**

1) Giả sử $A_i\left(x_i, \dfrac{a}{x_i}\right)$ ($x_i \neq 0$); $i = 1, 2, \dots, 6$, khi đó $\overrightarrow{A_1 A_2} = \left(x_2 - x_1, \dfrac{a}{x_2} - \dfrac{a}{x_1}\right)$, $\overrightarrow{A_4 A_5} = \left(x_5 - x_4, \dfrac{a}{x_5} - \dfrac{a}{x_4}\right)$.

Ta có:
$$A_1 A_2 \parallel A_4 A_5 \Leftrightarrow \frac{x_5 - x_4}{x_2 - x_1} = \frac{\dfrac{a}{x_5} - \dfrac{a}{x_4}}{\dfrac{a}{x_2} - \dfrac{a}{x_1}} \Leftrightarrow x_1 x_2 = x_4 x_5 \qquad (1)$$

Tương tự:
$$A_2 A_3 \parallel A_5 A_6 \Leftrightarrow x_2 x_3 = x_5 x_6 \qquad (2)$$
$$A_3 A_4 \parallel A_1 A_6 \Leftrightarrow x_3 x_4 = x_1 x_6 \qquad (3)$$

Từ $(1), (2), (3)$ có $A_1 A_2 \parallel A_4 A_5$; $A_2 A_3 \parallel A_5 A_6$ khi $x_4 x_5 x_2 x_3 = x_1 x_2 x_5 x_6 \Leftrightarrow x_3 x_4 = x_1 x_6$ hay $A_3 A_4 \parallel A_1 A_6$ (đpcm).

2) Giả sử $h_a, h_b, h_c, h_d$ là độ dài các đường cao của tứ diện kẻ từ các đỉnh $A, B, C, D$; $V$ là thể tích tứ diện $ABCD$. Dựng $BK \perp CD$ thì:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/321/figures/de-tu-on-thi-1-tu-dien-abcd.svg' | relative_url }}" alt="Tứ diện ABCD với đường cao ha và BK vuông góc CD">
  <figcaption>Tứ diện $ABCD$ với đường cao $h_a$ và $BK \perp CD$</figcaption>
</figure>

$$V = \frac{1}{3} h_a \cdot \operatorname{dt}(BCD) = \frac{1}{6} h_a \cdot CD \cdot BK \ge \frac{1}{6} h_a \cdot h_c \cdot h_d \qquad (1)$$

Tương tự:
$$V \ge \frac{1}{6} h_b \cdot h_c \cdot h_d \qquad (2)$$
$$V \ge \frac{1}{6} h_c \cdot h_d \cdot h_a \qquad (3)$$
$$V \ge \frac{1}{6} h_d \cdot h_a \cdot h_b \qquad (4)$$

Từ $(1), (2), (3), (4)$ suy ra $V^4 > \dfrac{1}{6^4}(h_a h_b h_c h_d)^3$ (các đẳng thức ở $(1), (2), (3), (4)$ không xảy ra đồng thời) hay:
$$V > \frac{1}{6}\sqrt[4]{(h_a h_b h_c h_d)^3} \qquad (5)$$

Mặt khác:
$$\frac{1}{r} = \frac{1}{h_a} + \frac{1}{h_b} + \frac{1}{h_c} + \frac{1}{h_d} \ge \frac{4}{\sqrt[4]{h_a h_b h_c h_d}} \text{ hay } h_a h_b h_c h_d \ge 4^4 \cdot r^4 \qquad (6)$$

Từ $(5), (6)$ suy ra $V > \dfrac{1}{6}(4r)^3 = \dfrac{32}{3} r^3$ (đpcm).

**Câu V.**

1) Tính $I = \displaystyle\int_0^x \frac{t^2 \cdot e^t}{(t+2)^2}\,dt$. Sử dụng PP tích phân từng phần, đặt $u = t^2 \cdot e^t$, $\dfrac{dt}{(t+2)^2} = dv \Rightarrow du = t \cdot e^t (t+2)\,dt$; $v = -\dfrac{1}{t+2}$.

Do đó:
$$\begin{aligned}
I &= \left. uv \right|_0^x - \int_0^x v\,du = -\frac{x^2 \cdot e^x}{x+2} + \int_0^x t \cdot e^t\,dt \\
&= -\frac{x^2 \cdot e^x}{x+2} + \left.(t e^t - e^t)\right|_0^x \\
&= e^x\left(x - 1 - \frac{x^2}{x+2}\right) + 1.
\end{aligned}$$

Từ giả thiết bài ra ta có $e^x\left(x - 1 - \dfrac{x^2}{x+2}\right) = 0 \Leftrightarrow (x - 1)(x + 2) - x^2 = 0 \Leftrightarrow x = 2$.

2) Phân tích số $4$ thành tổng các số nguyên dương ta được các khả năng $4 = 3 + 1 = 2 + 2 = 2 + 1 + 1 = 1 + 1 + 1 + 1$.

Xảy ra 5 khả năng sau:

- *Khả năng 1.* Số tự nhiên có 1 chữ số 4, 2003 chữ số 0. Do chữ số đầu tiên bên trái khác 0 nên nó phải là 4, các chữ số còn lại là chữ số 0. Trong khả năng này có $1$ số cần tìm.
- *Khả năng 2.* Số tự nhiên có 1 chữ số 3 và 1 chữ số 1, 2002 chữ số 0.
  - Nếu chữ số 3 đứng đầu (bên trái) thì chữ số 1 đứng ở một trong 2003 vị trí còn lại, suy ra có $C_{2003}^1 = 2003$ số thỏa mãn điều kiện trên.
  - Tương tự nếu chữ số 1 đứng đầu (bên trái) ta cũng có $C_{2003}^1 = 2003$ số thỏa mãn.
- *Khả năng 3.* Số tự nhiên có 2 chữ số 2 và 2002 chữ số 0 thì chữ số đầu tiên bên trái phải là số 2, chữ số 2 còn lại có thể đứng ở một trong 2003 vị trí còn lại. Vậy có $C_{2003}^1$ số cần tìm.
- *Khả năng 4.* Số tự nhiên có 1 chữ số 2, 2 chữ số 1 và 2001 chữ số 0.
  - Nếu chữ số 2 đứng đầu (bên trái) của số cần tìm, thì hai chữ số 1 có thể đứng ở hai trong 2003 vị trí còn lại. Suy ra có $C_{2003}^2 = 2005003$ số cần tìm.
  - Nếu chữ số 1 đứng đầu thì chữ số 2 và chữ số 1 còn lại có thể đứng ở hai trong 2003 vị trí còn lại suy ra có $A_{2003}^2 = 4010006$ số thỏa mãn.
- *Khả năng 5.* Số tự nhiên có 4 chữ số 1 và 2000 chữ số 0. Chữ số đầu tiên phải là chữ số 1 nên 3 chữ số 1 còn lại có thể đứng ở ba trong 2003 vị trí. Suy ra có $C_{2003}^3 = 1337337001$ số thỏa mãn.

Theo nguyên lí cộng, suy ra có:
$$1 + C_{2003}^1 + C_{2003}^1 + C_{2003}^1 + C_{2003}^2 + A_{2003}^2 + C_{2003}^3 = 1343358020$$
số thỏa mãn bài ra.

*ĐẶNG VŨ HÀ*
