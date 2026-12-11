---
layout: thtt_article
title: "Một cách học toán"
slug: "01-mot-cach-hoc-toan"
section: "Dành cho Trung học Cơ sở"
author: "Nguyễn Đức Tấn – Trần Quốc Luật (TP. Hồ Chí Minh)"
issue: 576
month: 6
year: 2025
magazine_pages: "1–4"
lang: vi
permalink: /thtt/576/01-mot-cach-hoc-toan/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/576/photos/sec-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho Trung học Cơ sở">
</figure>

Sau khi tìm được lời giải của một bài toán, chớ vội dừng lại mà hãy tiếp tục suy nghĩ nhiều lần giúp chúng ta thiết lập hoặc giải quyết được những bài toán mới, hay và khó. Bài viết này chúng tôi sẽ cùng bạn đọc tìm tòi, khai thác từ bài toán sau.

**Bài toán A.** *Tính giá trị của biểu thức*
$$A = \frac{1}{\sqrt{1}+\sqrt{2}} + \frac{1}{\sqrt{2}+\sqrt{3}} + \frac{1}{\sqrt{3}+\sqrt{4}} + \dots + \frac{1}{\sqrt{288}+\sqrt{289}}.$$

**Lời giải.** Ta có:
$$\begin{aligned}
A &= \frac{1}{\sqrt{1}+\sqrt{2}} + \frac{1}{\sqrt{2}+\sqrt{3}} + \frac{1}{\sqrt{3}+\sqrt{4}} + \dots + \frac{1}{\sqrt{288}+\sqrt{289}} \\
&= \frac{\sqrt{2}-\sqrt{1}}{2-1} + \frac{\sqrt{3}-\sqrt{2}}{3-2} + \frac{\sqrt{4}-\sqrt{3}}{4-3} + \dots + \frac{\sqrt{289}-\sqrt{288}}{289-288} \\
&= \sqrt{2}-\sqrt{1} + \sqrt{3}-\sqrt{2} + \sqrt{4}-\sqrt{3} + \dots + \sqrt{289}-\sqrt{288} \\
&= -\sqrt{1} + \sqrt{289} = -1 + 17 = 16.
\end{aligned}$$

Chắc hẳn các bạn cũng nhận ra bài toán tổng quát của bài toán A.

**Bài toán 1.** *Cho $n \in \mathbb{N}^*,\; n \ge 2$. Tính giá trị của biểu thức*
$$A_n = \frac{1}{\sqrt{1}+\sqrt{2}} + \frac{1}{\sqrt{2}+\sqrt{3}} + \frac{1}{\sqrt{3}+\sqrt{4}} + \dots + \frac{1}{\sqrt{n-1}+\sqrt{n}}.$$

**Lời giải.** Ta có:
$$\begin{aligned}
A_n &= \frac{1}{\sqrt{1}+\sqrt{2}} + \frac{1}{\sqrt{2}+\sqrt{3}} + \frac{1}{\sqrt{3}+\sqrt{4}} + \dots + \frac{1}{\sqrt{n-1}+\sqrt{n}} \\
&= \sqrt{2}-\sqrt{1} + \sqrt{3}-\sqrt{2} + \sqrt{4}-\sqrt{3} + \dots + \sqrt{n}-\sqrt{n-1} \\
&= \sqrt{n} - 1.
\end{aligned}$$

Từ đây, ta có bài toán mới sau:

**Bài toán 2.** *Tìm các số nguyên dương $n$ sao cho*
$$\frac{1}{\sqrt{1}+\sqrt{2}} + \frac{1}{\sqrt{2}+\sqrt{3}} + \frac{1}{\sqrt{3}+\sqrt{4}} + \dots + \frac{1}{\sqrt{n-1}+\sqrt{n}}$$
*là một số nguyên.*

- Hơn thế nữa, nếu chúng ta có $a_2 - a_1 = a_3 - a_2 = \dots = a_n - a_{n-1} = d$ thì
$$\frac{1}{\sqrt{a_1}+\sqrt{a_2}} + \frac{1}{\sqrt{a_2}+\sqrt{a_3}} + \frac{1}{\sqrt{a_3}+\sqrt{a_4}} + \dots + \frac{1}{\sqrt{a_{n-1}}+\sqrt{a_n}} = \frac{1}{d}\left(\sqrt{a_n} - \sqrt{a_1}\right).$$

Từ đó chúng ta có nhiều bài toán mới, chẳng hạn:

**Bài toán 3.** *Tính giá trị của biểu thức*
$$B = \frac{1}{\sqrt{100}+\sqrt{103}} + \frac{1}{\sqrt{103}+\sqrt{106}} + \frac{1}{\sqrt{106}+\sqrt{109}} + \dots + \frac{1}{\sqrt{358}+\sqrt{361}}.$$

**Lời giải.** Ta có:
$$\begin{aligned}
B &= \frac{1}{\sqrt{100}+\sqrt{103}} + \frac{1}{\sqrt{103}+\sqrt{106}} + \frac{1}{\sqrt{106}+\sqrt{109}} + \dots + \frac{1}{\sqrt{358}+\sqrt{361}} \\
&= \frac{\sqrt{103}-\sqrt{100}}{103-100} + \frac{\sqrt{106}-\sqrt{103}}{106-103} + \frac{\sqrt{109}-\sqrt{106}}{109-106} + \dots + \frac{\sqrt{361}-\sqrt{358}}{361-358} \\
&= \frac{1}{3}\left(\sqrt{103}-\sqrt{100} + \sqrt{106}-\sqrt{103} + \sqrt{109}-\sqrt{106} + \dots + \sqrt{361}-\sqrt{358}\right) \\
&= \frac{1}{3}\left(-\sqrt{100}+\sqrt{361}\right) = \frac{1}{3}(-10 + 19) = 3.
\end{aligned}$$

Từ $\dfrac{1}{\sqrt{a_1}+\sqrt{a_2}} = \dfrac{\sqrt{a_2}-\sqrt{a_1}}{a_2 - a_1}$ cho ta nghĩ đến
$$\frac{1}{\sqrt{a_2}-\sqrt{a_1}} = \frac{\sqrt{a_2}+\sqrt{a_1}}{a_2 - a_1}.$$

Từ đó ta có nhiều bài toán mới nữa, chẳng hạn:

**Bài toán 4.** *Tính giá trị của biểu thức*
$$C = \frac{1}{\sqrt{103}-\sqrt{100}} - \frac{1}{\sqrt{106}-\sqrt{103}} + \frac{1}{\sqrt{109}-\sqrt{106}} - \dots - \frac{1}{\sqrt{358}-\sqrt{355}} + \frac{1}{\sqrt{361}-\sqrt{358}}.$$

**Lời giải.** Ta có:
$$\begin{aligned}
C &= \frac{1}{\sqrt{103}-\sqrt{100}} - \frac{1}{\sqrt{106}-\sqrt{103}} + \frac{1}{\sqrt{109}-\sqrt{106}} - \dots - \frac{1}{\sqrt{358}-\sqrt{355}} + \frac{1}{\sqrt{361}-\sqrt{358}} \\
&= \frac{\sqrt{103}+\sqrt{100}}{103-100} - \frac{\sqrt{106}+\sqrt{103}}{106-103} + \frac{\sqrt{109}+\sqrt{106}}{109-106} - \dots - \frac{\sqrt{358}+\sqrt{355}}{358-355} + \frac{\sqrt{361}+\sqrt{358}}{361-358} \\
&= \frac{1}{3}\left(\sqrt{103}+\sqrt{100}-\sqrt{106}-\sqrt{103}+\sqrt{109}+\sqrt{106}-\dots-\sqrt{358}-\sqrt{355}+\sqrt{361}+\sqrt{358}\right) \\
&= \frac{1}{3}\left(\sqrt{100}+\sqrt{361}\right) = \frac{1}{3}(10 + 19) = \frac{29}{3}.
\end{aligned}$$

**Bài toán 5.** *Tính giá trị của biểu thức*
$$D = \frac{1}{(\sqrt{1}+\sqrt{2})\sqrt{1\cdot 2}} + \frac{1}{(\sqrt{2}+\sqrt{3})\sqrt{2\cdot 3}} + \frac{1}{(\sqrt{3}+\sqrt{4})\sqrt{3\cdot 4}} + \dots + \frac{1}{(\sqrt{99}+\sqrt{100})\sqrt{99\cdot 100}}.$$

**Lời giải.** Ta có:
$$\begin{aligned}
D &= \frac{1}{(\sqrt{1}+\sqrt{2})\sqrt{1\cdot 2}} + \frac{1}{(\sqrt{2}+\sqrt{3})\sqrt{2\cdot 3}} + \frac{1}{(\sqrt{3}+\sqrt{4})\sqrt{3\cdot 4}} + \dots + \frac{1}{(\sqrt{99}+\sqrt{100})\sqrt{99\cdot 100}} \\
&= \frac{\sqrt{2}-\sqrt{1}}{\sqrt{1\cdot 2}} + \frac{\sqrt{3}-\sqrt{2}}{\sqrt{2\cdot 3}} + \frac{\sqrt{4}-\sqrt{3}}{\sqrt{3\cdot 4}} + \dots + \frac{\sqrt{100}-\sqrt{99}}{\sqrt{99\cdot 100}} \\
&= \frac{1}{\sqrt{1}} - \frac{1}{\sqrt{2}} + \frac{1}{\sqrt{2}} - \frac{1}{\sqrt{3}} + \frac{1}{\sqrt{3}} - \frac{1}{\sqrt{4}} + \dots + \frac{1}{\sqrt{99}} - \frac{1}{\sqrt{100}} \\
&= 1 - \frac{1}{10} = \frac{9}{10}.
\end{aligned}$$

- Ta cũng biết $\dfrac{1}{\sqrt[3]{a_1^2}+\sqrt[3]{a_1}\sqrt[3]{a_2}+\sqrt[3]{a_2^2}} = \dfrac{\sqrt[3]{a_2}-\sqrt[3]{a_1}}{a_2 - a_1}$, từ đó ta có bài toán sau:

**Bài toán 6.** *Tính*
$$E = \frac{1}{1+\sqrt[3]{2}+\sqrt[3]{4}} + \frac{1}{\sqrt[3]{4}+\sqrt[3]{6}+\sqrt[3]{9}} + \frac{1}{\sqrt[3]{9}+\sqrt[3]{12}+\sqrt[3]{16}} + \dots + \frac{1}{\sqrt[3]{342^2}+\sqrt[3]{342\cdot 343}+\sqrt[3]{343^2}}.$$

**Lời giải.** Ta có:
$$\begin{aligned}
E &= \frac{1}{1+\sqrt[3]{2}+\sqrt[3]{4}} + \frac{1}{\sqrt[3]{4}+\sqrt[3]{6}+\sqrt[3]{9}} + \frac{1}{\sqrt[3]{9}+\sqrt[3]{12}+\sqrt[3]{16}} + \dots + \frac{1}{\sqrt[3]{342^2}+\sqrt[3]{342\cdot 343}+\sqrt[3]{343^2}} \\
&= \frac{\sqrt[3]{2}-\sqrt[3]{1}}{2-1} + \frac{\sqrt[3]{3}-\sqrt[3]{2}}{3-2} + \frac{\sqrt[3]{4}-\sqrt[3]{3}}{4-3} + \dots + \frac{\sqrt[3]{343}-\sqrt[3]{342}}{343-342} \\
&= \sqrt[3]{343} - \sqrt[3]{1} = 6.
\end{aligned}$$

**Bài toán 7.** *Chứng minh $F < \dfrac{\sqrt{2}-1}{2}$ với*
$$F = \frac{1}{(\sqrt{1}+2\sqrt{2}+\sqrt{3})(2+\sqrt{1\cdot 3})} + \frac{1}{(\sqrt{2}+2\sqrt{3}+\sqrt{4})(3+\sqrt{2\cdot 4})} + \dots + \frac{1}{(\sqrt{100}+2\sqrt{101}+\sqrt{102})(101+\sqrt{100\cdot 102})}.$$

**Lời giải.** Ta có:
$$\begin{aligned}
\frac{1}{\left(\sqrt{n(n+2)}+n+1\right)\left(\sqrt{n+2}+2\sqrt{n+1}+\sqrt{n}\right)} &= \frac{n+1-\sqrt{n(n+2)}}{\sqrt{n+2}+2\sqrt{n+1}+\sqrt{n}} \\
&= \frac{4(n+1)-\left(\sqrt{n+2}+\sqrt{n}\right)^2}{2\left(\sqrt{n+2}+2\sqrt{n+1}+\sqrt{n}\right)} \\
&= \frac{-\sqrt{n}+2\sqrt{n+1}-\sqrt{n+2}}{2}.
\end{aligned}$$
Suy ra:
$$\begin{aligned}
F &= \frac{-\sqrt{1}+2\sqrt{2}-\sqrt{3}}{2} + \frac{-\sqrt{2}+2\sqrt{3}-\sqrt{4}}{2} + \dots + \frac{-\sqrt{100}+2\sqrt{101}-\sqrt{102}}{2} \\
&= \frac{\sqrt{2}-1}{2} - \frac{\sqrt{102}-\sqrt{101}}{2} < \frac{\sqrt{2}-1}{2}.
\end{aligned}$$

**Bài toán 8.** *Tính*
$$G = \frac{1}{\sqrt{1+\sqrt{1^2-1}}} + \frac{1}{\sqrt{2+\sqrt{2^2-1}}} + \dots + \frac{1}{\sqrt{100+\sqrt{100^2-1}}}.$$

**Lời giải.** Ta có:
$$\frac{1}{\sqrt{n+\sqrt{n^2-1}}} = \frac{\sqrt{2}}{\sqrt{\left(\sqrt{n+1}+\sqrt{n-1}\right)^2}} = \frac{\sqrt{2}}{\sqrt{n+1}+\sqrt{n-1}} = \frac{\sqrt{n+1}-\sqrt{n-1}}{\sqrt{2}} \quad \text{với } n \in \mathbb{N}^*.$$
Suy ra:
$$G = \frac{\sqrt{2}-\sqrt{0} + \dots + \sqrt{101}-\sqrt{99}}{\sqrt{2}} = \frac{\sqrt{101}+9}{\sqrt{2}}.$$

**Bài toán 9.** *Tính*
$$H = \frac{4+\sqrt{1\cdot 3}}{\sqrt{1}+\sqrt{3}} + \frac{8+\sqrt{3\cdot 5}}{\sqrt{3}+\sqrt{5}} + \frac{12+\sqrt{5\cdot 7}}{\sqrt{5}+\sqrt{7}} + \dots + \frac{48+\sqrt{23\cdot 25}}{\sqrt{23}+\sqrt{25}}.$$

**Lời giải.** Ta có:
$$\frac{2n+2+\sqrt{n}\cdot\sqrt{n+2}}{\sqrt{n}+\sqrt{n+2}} = \frac{(\sqrt{n+2})^3 - (\sqrt{n})^3}{2} \quad \text{với } n \in \mathbb{N}^*.$$
Suy ra:
$$H = \frac{(\sqrt{3})^3 - (\sqrt{1})^3 + \dots + (\sqrt{25})^3 - (\sqrt{23})^3}{2} = 62.$$

- Ta có:
$$\begin{aligned}
\frac{1}{\sqrt{2}} + \frac{1}{\sqrt{3}} + \frac{1}{\sqrt{4}} + \dots + \frac{1}{\sqrt{289}} &= 2\left(\frac{1}{\sqrt{2}+\sqrt{2}} + \frac{1}{\sqrt{3}+\sqrt{3}} + \frac{1}{\sqrt{4}+\sqrt{4}} + \dots + \frac{1}{\sqrt{289}+\sqrt{289}}\right) \\
&< 2\left(\frac{1}{\sqrt{1}+\sqrt{2}} + \frac{1}{\sqrt{2}+\sqrt{3}} + \frac{1}{\sqrt{3}+\sqrt{4}} + \dots + \frac{1}{\sqrt{288}+\sqrt{289}}\right) \\
&= 2 \cdot 16 = 32.
\end{aligned}$$

Từ đó, chúng ta có bài toán bất đẳng thức sau:

**Bài toán 10.** *Chứng minh*
$$I = \frac{1}{\sqrt{2}} + \frac{1}{\sqrt{3}} + \frac{1}{\sqrt{4}} + \dots + \frac{1}{\sqrt{289}} < 32.$$

Tiếp tục ta còn có:
$$\begin{aligned}
I &= \frac{1}{\sqrt{2}} + \frac{1}{\sqrt{3}} + \frac{1}{\sqrt{4}} + \dots + \frac{1}{\sqrt{289}} \\
&= 2\left(\frac{1}{\sqrt{2}+\sqrt{2}} + \frac{1}{\sqrt{3}+\sqrt{3}} + \frac{1}{\sqrt{4}+\sqrt{4}} + \dots + \frac{1}{\sqrt{289}+\sqrt{289}}\right) \\
&> 2\left(\frac{1}{\sqrt{2}+\sqrt{3}} + \frac{1}{\sqrt{3}+\sqrt{4}} + \frac{1}{\sqrt{4}+\sqrt{5}} + \dots + \frac{1}{\sqrt{289}+\sqrt{290}}\right) \\
&= 2\left(\sqrt{3}-\sqrt{2} + \sqrt{4}-\sqrt{3} + \dots + \sqrt{290}-\sqrt{289}\right) \\
&= 2\left(-\sqrt{2}+\sqrt{290}\right) > 2\left(-\sqrt{2{,}25}+\sqrt{289}\right) = 2(-1{,}5 + 17) = 31.
\end{aligned}$$

Như vậy: $31 < \dfrac{1}{\sqrt{2}} + \dfrac{1}{\sqrt{3}} + \dfrac{1}{\sqrt{4}} + \dots + \dfrac{1}{\sqrt{289}} < 32$.

Do $31, 32$ là hai số tự nhiên liên tiếp nên chúng ta có hai bài toán hay như sau:

**Bài toán 11.** *Chứng minh*
$$I = \frac{1}{\sqrt{2}} + \frac{1}{\sqrt{3}} + \frac{1}{\sqrt{4}} + \dots + \frac{1}{\sqrt{289}}$$
*không thể là số nguyên.*

**Bài toán 12.** *Cho $I = \dfrac{1}{\sqrt{2}} + \dfrac{1}{\sqrt{3}} + \dfrac{1}{\sqrt{4}} + \dots + \dfrac{1}{\sqrt{289}}$. Tìm $[I]$.*

- Chúng ta cùng đến với các bài toán BĐT hay sau:

**Bài toán 13.** *Chứng minh*
$$J = \frac{1}{2\sqrt{1}} + \frac{1}{3\sqrt{2}} + \frac{1}{4\sqrt{3}} + \dots + \frac{1}{2024\sqrt{2023}} < 2.$$

**Lời giải.** Ta có: $\dfrac{1}{(n+1)\sqrt{n}} = \dfrac{\sqrt{n}}{(n+1)n} = \dfrac{\sqrt{n}}{n} - \dfrac{\sqrt{n}}{n+1}$. Suy ra:
$$\begin{aligned}
J &= \frac{1}{2\sqrt{1}} + \frac{1}{3\sqrt{2}} + \frac{1}{4\sqrt{3}} + \dots + \frac{1}{2024\sqrt{2023}} \\
&= \frac{\sqrt{1}}{1} - \frac{\sqrt{1}}{2} + \frac{\sqrt{2}}{2} - \frac{\sqrt{2}}{3} + \frac{\sqrt{3}}{3} - \frac{\sqrt{3}}{4} + \dots + \frac{\sqrt{2023}}{2023} - \frac{\sqrt{2023}}{2024} \\
&= 1 + \frac{\sqrt{2}-\sqrt{1}}{2} + \frac{\sqrt{3}-\sqrt{2}}{3} + \dots + \frac{\sqrt{2023}-\sqrt{2022}}{2023} - \frac{\sqrt{2023}}{2024} \\
&< 1 + \frac{\sqrt{2}-\sqrt{1}}{\sqrt{1\cdot 2}} + \frac{\sqrt{3}-\sqrt{2}}{\sqrt{2\cdot 3}} + \dots + \frac{\sqrt{2023}-\sqrt{2022}}{\sqrt{2022\cdot 2023}} \\
&= 1 + \frac{1}{\sqrt{1}} - \frac{1}{\sqrt{2}} + \frac{1}{\sqrt{2}} - \frac{1}{\sqrt{3}} + \dots + \frac{1}{\sqrt{2022}} - \frac{1}{\sqrt{2023}} \\
&= 2 - \frac{1}{\sqrt{2023}} < 2.
\end{aligned}$$

**Bài toán 14.** *Chứng minh*
$$K = \frac{1}{\sqrt[3]{1}\sqrt[3]{2}} + \frac{1}{\sqrt[3]{2}\sqrt[3]{3}} + \dots + \frac{1}{\sqrt[3]{342}\sqrt[3]{343}} > 18.$$

**Lời giải.** Do $\sqrt[3]{a^2} + \sqrt[3]{a}\cdot\sqrt[3]{b} + \sqrt[3]{b^2} = \left(\sqrt[3]{a}-\sqrt[3]{b}\right)^2 + 3\sqrt[3]{a}\cdot\sqrt[3]{b} > 3\sqrt[3]{a}\cdot\sqrt[3]{b}$ khi $a \ne b$ nên ta có:
$$\begin{aligned}
\frac{K}{3} &= \frac{1}{3\sqrt[3]{1}\sqrt[3]{2}} + \frac{1}{3\sqrt[3]{2}\sqrt[3]{3}} + \dots + \frac{1}{3\sqrt[3]{342}\sqrt[3]{343}} \\
&> \frac{1}{1+\sqrt[3]{2}+\sqrt[3]{4}} + \frac{1}{\sqrt[3]{4}+\sqrt[3]{6}+\sqrt[3]{9}} + \frac{1}{\sqrt[3]{9}+\sqrt[3]{12}+\sqrt[3]{16}} + \dots + \frac{1}{\sqrt[3]{342^2}+\sqrt[3]{342\cdot 343}+\sqrt[3]{343^2}} \\
&= E = 6.
\end{aligned}$$
Suy ra $K > 18$.

**Bài toán 15.** *Chứng minh rằng*
$$L = \frac{1}{2(\sqrt{1}+2\sqrt{2}+\sqrt{3})} + \frac{1}{3(\sqrt{2}+2\sqrt{3}+\sqrt{4})} + \dots + \frac{1}{101(\sqrt{100}+2\sqrt{101}+\sqrt{102})} < \sqrt{2} - 1.$$

**Lời giải.** Do $\sqrt{n(n+2)} < n+1$ nên ta có:
$$\begin{aligned}
\frac{L}{2} &= \frac{1}{(2+2)(\sqrt{1}+2\sqrt{2}+\sqrt{3})} + \frac{1}{(3+3)(\sqrt{2}+2\sqrt{3}+\sqrt{4})} + \dots + \frac{1}{(101+101)(\sqrt{100}+2\sqrt{101}+\sqrt{102})} \\
&< \frac{1}{(2+\sqrt{1\cdot 3})(\sqrt{1}+2\sqrt{2}+\sqrt{3})} + \frac{1}{(3+\sqrt{2\cdot 4})(\sqrt{2}+2\sqrt{3}+\sqrt{4})} + \dots + \frac{1}{(101+\sqrt{100\cdot 102})(\sqrt{100}+2\sqrt{101}+\sqrt{102})} \\
&= F < \frac{\sqrt{2}-1}{2}.
\end{aligned}$$
Suy ra $L < \sqrt{2} - 1$.

**Bài toán 16.** *Chứng minh*
$$M = \frac{1}{\sqrt[3]{1^4}} + \frac{1}{\sqrt[3]{2^4}} + \frac{1}{\sqrt[3]{3^4}} + \dots + \frac{1}{\sqrt[3]{n^4}} < 4.$$

**Lời giải.** Với $n \in \mathbb{N},\; n \ge 2$, ta sẽ chứng minh
$$\frac{1}{\sqrt[3]{n^4}} < 3\left(\frac{1}{\sqrt[3]{n-1}} - \frac{1}{\sqrt[3]{n}}\right) \quad (1).$$
Thật vậy:
$$(1) \iff 3\left(\sqrt[3]{n} - \sqrt[3]{n-1}\right) > \frac{\sqrt[3]{n-1}}{n} \iff \frac{3}{\sqrt[3]{n^2}+\sqrt[3]{n}\cdot\sqrt[3]{n-1}+\sqrt[3]{(n-1)^2}} > \frac{\sqrt[3]{n-1}}{n}.$$
BĐT cuối đúng do
$$\frac{3}{\sqrt[3]{n^2}+\sqrt[3]{n}\cdot\sqrt[3]{n-1}+\sqrt[3]{(n-1)^2}} > \frac{1}{\sqrt[3]{n^2}} > \frac{\sqrt[3]{n-1}}{n}.$$
Do vậy:
$$M < \frac{1}{\sqrt[3]{1^4}} + 3\left(\frac{1}{\sqrt[3]{1}} - \frac{1}{\sqrt[3]{2}}\right) + 3\left(\frac{1}{\sqrt[3]{2}} - \frac{1}{\sqrt[3]{3}}\right) + \dots + 3\left(\frac{1}{\sqrt[3]{n-1}} - \frac{1}{\sqrt[3]{n}}\right) = 4 - \frac{3}{\sqrt[3]{n}} < 4.$$

**Bài toán 17.** *Cho $u_1 = 2;\; u_{n+1} = u_n + \dfrac{1}{u_n^2}$ với $n \in \mathbb{N}^*$. Chứng minh $\dfrac{1}{u_1^4} + \dfrac{1}{u_2^4} + \dots + \dfrac{1}{u_n^4} < 4$ với $n \in \mathbb{N}^*,\; n \ge 2$.*

**Hướng dẫn.** Dùng phương pháp quy nạp toán học để chứng minh $u_n > \sqrt[3]{n}$ với $n \in \mathbb{N}^*$. Sau đó sử dụng kết quả trong Bài toán 16.

**Bài toán 18.** *Tìm $[N]$ với*
$$N = \frac{1}{\sqrt{1^3}} + \frac{1}{\sqrt{2^3}} + \dots + \frac{1}{\sqrt{2024^3}}.$$

**Lời giải.** Ta có:
$$\frac{1}{\sqrt{n}} - \frac{1}{\sqrt{n+1}} < \frac{1}{2\sqrt{n^3}} < \frac{1}{\sqrt{n-1}} - \frac{1}{\sqrt{n}}$$
với mọi $n \in \mathbb{N},\; n \ge 2$. Suy ra:
$$N = \frac{1}{\sqrt{1^3}} + \frac{1}{\sqrt{2^3}} + \dots + \frac{1}{\sqrt{2024^3}} < 1 + 2\left(\frac{1}{\sqrt{1}} - \frac{1}{\sqrt{2}} + \dots + \frac{1}{\sqrt{2023}} - \frac{1}{\sqrt{2024}}\right) < 3$$
và
$$N > 1 + 2\left(\frac{1}{\sqrt{2}} - \frac{1}{\sqrt{3}} + \dots + \frac{1}{\sqrt{2024}} - \frac{1}{\sqrt{2025}}\right) = 1 + \sqrt{2} - \frac{2}{\sqrt{2025}} > 2.$$
Do vậy $[N] = 2$.

- Nếu $a_1, a_2, \dots, a_{289}$ là các số nguyên dương khác nhau thì
$$\frac{1}{\sqrt{a_1}} + \frac{1}{\sqrt{a_2}} + \dots + \frac{1}{\sqrt{a_{289}}} \le \frac{1}{\sqrt{1}} + \frac{1}{\sqrt{2}} + \dots + \frac{1}{\sqrt{289}} < 33.$$

Từ đó ta có bài toán sau:

**Bài toán 19.** *Cho $a_1, a_2, \dots, a_{289}$ là các số nguyên dương thỏa mãn $\dfrac{1}{\sqrt{a_1}} + \dfrac{1}{\sqrt{a_2}} + \dots + \dfrac{1}{\sqrt{a_{289}}} = 33$. Chứng minh trong $289$ số $a_1, a_2, \dots, a_{289}$ có ít nhất hai số bằng nhau.*

**Bài toán 20.** *Tìm số nguyên dương lớn nhất $n$ sao cho ta luôn có*
$$\frac{1}{\sqrt{a_1}} + \frac{1}{\sqrt{a_2}} + \dots + \frac{1}{\sqrt{a_{289}}} > n$$
*với $a_1, a_2, \dots, a_{289}$ là các số nguyên dương khác nhau bất kỳ.*
