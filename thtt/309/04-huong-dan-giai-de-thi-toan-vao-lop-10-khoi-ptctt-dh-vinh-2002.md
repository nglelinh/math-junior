---
layout: thtt_article
title: "Hướng dẫn giải đề thi Toán vào lớp 10 khối PTCTT Đại học Vinh năm 2002"
slug: "04-huong-dan-giai-de-thi-toan-vao-lop-10-khoi-ptctt-dh-vinh-2002"
section: "Các kì thi toán"
author: "Mai Văn Tư (Hướng dẫn giải)"
issue: 309
month: "03"
year: 2003
magazine_pages: "3–4"
pages: "3–4"
lang: vi
permalink: /thtt/309/04-huong-dan-giai-de-thi-toan-vao-lop-10-khoi-ptctt-dh-vinh-2002/
---

*(Đề thi đã đăng trên THTT số 308 tháng 2/2003)*

**Câu I.** Xét $2004$ số dạng:
$$a_n = 20022002\ldots 2002 \quad (1 \le n \le 2004)$$
gồm $n$ số $2002$ viết liên tiếp nhau.

Theo nguyên lí Đirichlê, tồn tại $2$ số $a_k, a_t$ mà $(a_k - a_t) \;\vdots\; 2003$ ($1 \le t < k \le 2004$) với $a_k - a_t = 10^{4t} \cdot a_{k-t}$. Do $(10^{4t}, 2003) = 1 \implies a_{k-t} \;\vdots\; 2003$ (đpcm).

**Câu II.** Đặt $t = x + 15$. Khi đó PT đã cho có dạng:
$$(t - 4)(t - 5)(t - 6) - 8(t - 15) = 0 \iff t(t^2 - 15t + 66) = 0 \iff t = 0 \iff x = -15.$$

**Câu III.** *Nhận xét.*

1) Từ điều kiện đề bài có:
$$\frac{1}{a} + \frac{1}{b} + \frac{1}{c} = 1. \qquad (1)$$

2) Với mọi $x, y > 0$, ta có:
$$\frac{1}{x + y} \le \frac{1}{4}\left(\frac{1}{x} + \frac{1}{y}\right). \qquad (2)$$
Đẳng thức xảy ra $\iff x = y$. Áp dụng $(2)$ ta có:
$$\frac{1}{a + 2b + 3c} = \frac{1}{(a + c) + 2(b + c)} \le \frac{1}{4}\left(\frac{1}{a + c} + \frac{1}{2(b + c)}\right) \le \frac{1}{16a} + \frac{1}{16c} + \frac{1}{32b} + \frac{1}{32c} = \frac{1}{16a} + \frac{1}{32b} + \frac{3}{32c}.$$

Dấu đẳng thức xảy ra $\iff a + c = 2(b + c)$, $a = c$ và $b = c \iff c = 0$ (mâu thuẫn). Vậy:
$$\frac{1}{a + 2b + 3c} < \frac{1}{16a} + \frac{1}{32b} + \frac{3}{32c}.$$

Tương tự:
$$\frac{1}{2a + 3b + c} < \frac{1}{32a} + \frac{3}{32b} + \frac{1}{16c},$$
$$\frac{1}{3a + b + 2c} < \frac{3}{32a} + \frac{1}{16b} + \frac{1}{32c}.$$

Đặt vế trái của BĐT đề bài là $P$, từ trên có:
$$P < \left(\frac{1}{16} + \frac{1}{32} + \frac{3}{32}\right)\left(\frac{1}{a} + \frac{1}{b} + \frac{1}{c}\right) = \frac{3}{16} \quad \text{theo NX 1.}$$

**LTS:** Có thể đánh giá BĐT ở đề bài một cách tốt hơn theo hai cách sau:

*Cách 1.* Vẫn sử dụng BĐT $(2)$: với $x, y, z > 0$ ta có:
$$\frac{1}{x + y + z} \le \frac{1}{4}\left(\frac{1}{x + y} + \frac{1}{z}\right) \le \frac{1}{16}\left(\frac{1}{x} + \frac{1}{y}\right) + \frac{1}{4z} = \frac{1}{16x} + \frac{1}{16y} + \frac{1}{4z}.$$
Khi đó:
$$\frac{1}{a + 2b + 3c} \le \frac{1}{16a} + \frac{1}{32b} + \frac{1}{12c}; \quad \frac{1}{c + 2a + 3b} \le \frac{1}{16c} + \frac{1}{32a} + \frac{1}{12b}; \quad \frac{1}{b + 2c + 3a} \le \frac{1}{16b} + \frac{1}{32c} + \frac{1}{12a}.$$
Vậy $P < \left(\dfrac{1}{16} + \dfrac{1}{32} + \dfrac{1}{12}\right)\left(\dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c}\right)$. Từ $(1)$ có $P < \dfrac{17}{96}$ $\left(\dfrac{17}{96} < \dfrac{3}{16}\right)$.

*Cách 2.* Áp dụng BĐT Bunhiacôpxki và $(1)$ ta có:
$$\left[(\sqrt{a})^2 + (\sqrt{2b})^2 + (\sqrt{3c})^2\right]\left[\frac{1}{(\sqrt{a})^2} + \frac{1}{(\sqrt{b})^2} + \frac{1}{(\sqrt{c})^2}\right] \ge (1 + \sqrt{2} + \sqrt{3})^2, \quad \forall a, b, c > 0$$
$$\iff \frac{1}{a + 2b + 3c} \le \frac{1}{(1 + \sqrt{2} + \sqrt{3})^2}.$$
Đổi vai trò của $a, b, c$ cuối cùng được $P < \dfrac{3}{(1 + \sqrt{2} + \sqrt{3})^2} < \dfrac{3}{17{,}19} < \dfrac{3}{17}$.

**Câu IV.**
$$\begin{aligned}
\text{PT} &\iff \sqrt[3]{x - m}\left(\sqrt[3]{x - m} - \sqrt[3]{x + m}\right) + m\left(\sqrt[3]{x - m} - \sqrt[3]{x + m}\right)\sqrt[3]{x + m} = 0 \\
&\iff \left(\sqrt[3]{x - m} - \sqrt[3]{x + m}\right)\left(\sqrt[3]{x - m} + m\sqrt[3]{x + m}\right) = 0 \\
&\iff \begin{cases} \sqrt[3]{x - m} - \sqrt[3]{x + m} = 0 & (1) \\ \text{hoặc } \sqrt[3]{x - m} + m\sqrt[3]{x + m} = 0 & (2) \end{cases}
\end{aligned}$$

PT $(2) \iff \sqrt[3]{x - m} = -m\sqrt[3]{x + m} \iff (1 + m^3)x = m(1 - m^3)$ \qquad $(3)$.

Giải các PT $(1), (3)$ và tổng hợp kết quả được:
- Với $m = 0$ thì PT đã cho nhận mọi $x \in \mathbb{R}$ làm nghiệm.
- Với $m = -1$ thì PT đã cho vô nghiệm.
- Với $m \ne 0$ và $m \ne -1$ thì PT đã cho có 1 nghiệm $x = \dfrac{m(1 - m^3)}{1 + m^3}$.

**Câu V.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/309/figures/fig-vinh-cau5.svg' | relative_url }}" alt="Hình vẽ Câu V đề thi Đại học Vinh 2002">
  <figcaption>Hình minh họa Câu V</figcaption>
</figure>

Vì $\triangle ANB$ vuông tại $N$ với đường cao $NF$ nên $AN^2 = AF \cdot AB$ $(1)$.

$\triangle AMC$ vuông tại $M$ với đường cao $ME$ nên $AM^2 = AE \cdot AC$ $(2)$.

Từ $\triangle AEB \backsim \triangle AFC$ có $\dfrac{AE}{AB} = \dfrac{AF}{AC}$ $(3)$.

Từ $(1), (2), (3)$ suy ra $AM = AN$ (đpcm).

**Câu VI.** *Nhận xét:* $n^5 - n = n(n - 1)(n + 1)(n^2 + 1)$ là chẵn và chia hết cho $5$ nên nó có tận cùng bằng $0$ ($\forall n \in \mathbb{N}$). Mà $n^{4k+1} - n = n(n^{4k} - 1)$ chia hết cho $n(n^4 - 1) = n^5 - n$ nên $n^{4k+1} - n$ cũng có tận cùng là $0$.

Vậy $(2^1 - 2) + (3^5 - 3) + (4^9 - 4) + \dots + (502^{2001} - 502)$ tận cùng là $0$.

Vậy chữ số tận cùng của $S$ chính là chữ số tận cùng của tổng:
$$T = 2 + 3 + \dots + 501 + 502 = \frac{501 \cdot 504}{2} = 501 \cdot 252.$$
Vậy $2$ là chữ số tận cùng của $T$ và cũng là của $S$.

**Câu VII.**

a) Đặt $y = a - bx^2$ thì từ PT đã cho có hệ:
$$\begin{cases} x = a - by^2 \\ y = a - bx^2 \end{cases} \iff \begin{cases} x - y = b(x^2 - y^2) \\ x = a - by^2 \end{cases} \iff \begin{cases} (x - y)(1 - bx - by) = 0 \\ x = a - by^2. \end{cases}$$

Có các trường hợp sau:
$$(\text{I}) \begin{cases} x - y = 0 \\ x = a - by^2 \end{cases} \qquad (\text{II}) \begin{cases} bx + by = 1 \\ x = a - by^2. \end{cases}$$

- Xét hệ $(\text{I})$: Nếu $b = 0$ thì $x = a$. Nếu $b \ne 0$ thì hệ $(\text{I})$ có nghiệm $\iff$ PT $bx^2 + x - a = 0$ có nghiệm $\iff ab \ge -\dfrac{1}{4}$ và nghiệm là $x_{1,2} = \dfrac{-1 \pm \sqrt{4ab + 1}}{2b}$.
- Xét hệ $(\text{II})$: Nếu $b = 0$, hệ vô nghiệm. Nếu $b \ne 0$, thì hệ $(\text{II})$ có nghiệm $\iff$ PT $bx^2 - x + \dfrac{1}{b} - a = 0$ có nghiệm $\iff ab \ge \dfrac{3}{4}$ và nghiệm là $x_{3,4} = \dfrac{1 \pm \sqrt{4ab - 3}}{2b}$.

Các bạn tự tổng hợp lại các kết quả trên.

b) Từ giả thiết $f(x) + f\left(\dfrac{1}{1 - x}\right) = x$ $(1)$, thay $x$ bởi $\dfrac{1}{1 - x}$ ta có:
$$f\left(\frac{1}{1 - x}\right) + f\left(\frac{x - 1}{x}\right) = \frac{1}{1 - x}. \qquad (2)$$
Thay $x$ bởi $\dfrac{x - 1}{x}$ ta được:
$$f(x) + f\left(\frac{x - 1}{x}\right) = \frac{x - 1}{x}. \qquad (3)$$
Cộng theo từng vế ba phương trình $(1), (2), (3)$ *(tính $(1) + (3) - (2)$)*, ta tìm được:
$$f(x) = \frac{1}{2}\left(x + \frac{x - 1}{x} - \frac{1}{1 - x}\right) = \frac{-x^3 + x - 1}{2x(1 - x)}.$$

**Câu VIII.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/309/figures/fig-vinh-cau8.svg' | relative_url }}" alt="Hình vẽ Câu VIII a đề thi Đại học Vinh 2002">
  <figcaption>Hình minh họa Câu VIII a</figcaption>
</figure>

a) Qua $A$ kẻ $AD$ song song với $BC$ cắt $CP$ ở $D$. Khi đó:
$$\frac{AB'}{B'M} = \frac{AD}{MC} = \frac{3AD}{2BC} = \frac{3}{2} \cdot \frac{AP}{PB} = \frac{3}{4} \implies \frac{AB'}{AM} = \frac{3}{7}. \qquad (1)$$

Qua $N$ kẻ $NQ \parallel BC$ cắt $AM$ tại $Q$ ta có:
$$\frac{MC'}{C'Q} = \frac{BM}{QN} = \frac{3BC}{3 \cdot 2MC} = \frac{3}{4} \implies \frac{MC'}{MQ} = \frac{3}{7},$$
do đó $\dfrac{MC'}{AM} = \dfrac{1}{7}$ $(2)$. Từ $(1), (2)$ có $\dfrac{B'C'}{AM} = \dfrac{3}{7}$ nên $AB' = B'C'$. Tương tự $CA' = A'B'$. Từ đó có:
$$S_{A'B'C'} = \frac{3}{4} S_{A'B'M} = \frac{3}{4} \cdot \frac{1}{2} S_{CB'M} = \frac{3}{4} \cdot \frac{1}{2} \cdot \frac{4}{7} S_{CAM} = \frac{1}{7} S_{ABC}.$$

b) Kí hiệu các đỉnh liên tiếp của đa giác đều $2001$ cạnh là $A_1, A_2, A_3, \ldots, A_{2001}$. Mỗi đa giác đều có đỉnh là đỉnh của đa giác đều $2001$ cạnh thì số cạnh (đỉnh) của nó phải là ước của $2001$.

Ta có $2001 = 3 \cdot 23 \cdot 29$.

Do đó: có $1$ đa giác đều $2001$ cạnh, có $3$ đa giác đều $667$ cạnh là $A_1A_4\ldots A_{1999}$, $A_2A_5\ldots A_{2000}$, $A_3A_6\ldots A_{2001}$. Tương tự có $23$ đa giác đều $87$ cạnh, có $29$ đa giác đều $69$ cạnh, có $69$ đa giác đều $29$ cạnh, có $87$ đa giác đều $23$ cạnh, có $667$ đa giác đều $3$ cạnh.

Vậy có tất cả là $1 + 3 + 23 + 29 + 69 + 87 + 667 = 879$ đa giác đều có đỉnh là đỉnh của đa giác đều đã cho.

*Hướng dẫn giải: Mai Văn Tư*
