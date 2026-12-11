---
layout: thtt_article
title: "Hàm số tuần hoàn"
slug: "05-ham-so-tuan-hoan"
section: "Tìm hiểu sâu thêm toán học phổ thông"
author: "Tạ Văn Tự"
issue: 113
month: "3–4"
year: 1980
magazine_pages: "9–12"
lang: vi
permalink: /thtt/113/05-ham-so-tuan-hoan/
---

Những kiến thức về hàm số tuần hoàn có vai trò quan trọng trong các bài toán kinh tế, kỹ thuật,... và đặc biệt trong khảo sát hàm số ở chương trình phổ thông. Các hàm số cần khảo sát về tính chất tuần hoàn thường có dạng là tổng của các hàm số lượng giác $\sin$ hoặc $\cos$, nên một vấn đề được đặt ra là: Hãy tìm điều kiện cần và đủ để tổng các hàm số lượng giác là hàm số tuần hoàn và hãy chỉ ra thuật toán tìm chu kỳ của hàm tổng đó.

Để tiện cho việc trình bày, chúng ta cùng làm quen với một vài khái niệm.

### Các định nghĩa và bổ đề

**Định nghĩa 1.** Cho $n$ số $a_i > 0$; $i = 1, \dots, n$; gọi $\mathbb{Q}$ là tập các số hữu tỷ. Khi đó, ta nói các số $a_i$ là *thông ước với nhau* nếu $a_i / a_j \in \mathbb{Q}$ với mọi $i, j = 1, \dots, n$.

**Định nghĩa 2.** Cho $n$ số $a_i > 0$; $i = 1, \dots, n$. Gọi $\mathbb{N}$ là tập các số tự nhiên. Số được gọi là *bội số chung* của các số $a_i$, ký hiệu là $\operatorname{BSC}\{a_1, \dots, a_n\}$, nếu $\operatorname{BSC}\{a_1, \dots, a_n\} / a_i \in \mathbb{N}$ với mọi $i = 1, \dots, n$.

**Định nghĩa 3.** Cho $n$ số $a_i > 0$; $i = 1, \dots, n$. Số được gọi là *bội số chung nhỏ nhất* của các số $a_i$, ký hiệu là $\operatorname{BSCNN}\{a_1, \dots, a_n\}$, nếu nó thỏa mãn hai điều kiện sau:

a) $\operatorname{BSCNN}\{a_1, \dots, a_n\} / a_i \in \mathbb{N}$ với mọi $i = 1, \dots, n$.  
b) $\operatorname{BSCNN}\{a_1, \dots, a_n\} \le \operatorname{BSC}\{a_1, \dots, a_n\}$ với $\operatorname{BSC}\{a_1, \dots, a_n\}$ là bội số chung bất kỳ của các số $a_i$.

**Nhận xét.** Từ các định nghĩa trên, dễ dàng thấy rằng, nếu tồn tại $\operatorname{BSC}$ của $a_i > 0$; $i = 1, \dots, n$ thì có vô số $\operatorname{BSC}$ và tồn tại duy nhất $\operatorname{BSCNN}$ của chúng. $\operatorname{BSC}$ của $a_i > 0$ là tồn tại khi và chỉ khi $a_i$ thông ước với nhau. Thực vậy: ta có $\operatorname{BSC}\{a_1, \dots, a_n\} = n_i a_i = n_j a_j$ với mọi $i, j = 1, \dots, n$; $n_i, n_j \in \mathbb{N} \iff a_i / a_j = n_j / n_i \in \mathbb{Q}$.

Nói riêng, khi $a_i$ là các số tự nhiên thì tồn tại $\operatorname{BSC}$ và khái niệm $\operatorname{BSC}$, $\operatorname{BSCNN}$ vừa định nghĩa ở trên trùng với khái niệm $\operatorname{BSC}$, $\operatorname{BSCNN}$ quen thuộc ở sách giáo khoa số học phổ thông.

Bằng phương pháp quy nạp ta có ngay kết quả sau:

**Bổ đề.**

$$\begin{aligned}
\sin^{(p)}(ax + t) &= a^p \sin\!\left(ax + t + p \cdot \frac{\pi}{2}\right), \\
\cos^{(p)}(ax + t) &= a^p \cos\!\left(ax + t + p \cdot \frac{\pi}{2}\right)
\end{aligned}$$

với $a \ne 0$ và ký hiệu $\sin^{(p)}, \cos^{(p)}$ là đạo hàm cấp $p$.

### Mệnh đề 1 (Tiêu chuẩn tuần hoàn của tổng lượng giác)

**Mệnh đề 1.** *Xét hàm số*

$$f(x) = \sum_{i=1}^n A_i \sin a_i x + \sum_{j=1}^m B_j \cos b_j x + b \tag{1}$$

*với $n, m \in \mathbb{N}$; $A_i \ne 0$ ($i = 1, \dots, n$); $B_j \ne 0$ ($j = 1, \dots, m$); các số $a_i > 0$ khác nhau và các số $b_j > 0$ khác nhau. Khi đó:*

a) *$f(x)$ tuần hoàn $\iff$ các số $a_1, a_2, \dots, a_n, b_1, \dots, b_m$ thông ước với nhau.*  
b) *$T_0 = \operatorname{BSCNN}\left\{\frac{2\pi}{a_1}, \dots, \frac{2\pi}{a_n}, \frac{2\pi}{b_1}, \dots, \frac{2\pi}{b_m}\right\}$ là chu kỳ của $f(x)$ nếu $f(x)$ tuần hoàn.*

**Chứng minh.**

**a) Đủ:** Vì $a_1, \dots, a_n, b_1, \dots, b_m$ dương, thông ước với nhau nên $1/a_1, \dots, 1/a_n, 1/b_1, \dots, 1/b_m$ dương và thông ước với nhau. Theo nhận xét trên, rõ ràng tồn tại $\operatorname{BSC}\{1/a_1, \dots, 1/a_n, 1/b_1, \dots, 1/b_m\}$ nên theo định nghĩa 2 ta có:

$$\left. \begin{aligned}
a_i \cdot \operatorname{BSC}\{1/a_1, \dots, 1/a_n, 1/b_1, \dots, 1/b_m\} &= n_i \in \mathbb{N}; \quad i = 1, 2, \dots, n \\
\text{và } b_j \cdot \operatorname{BSC}\{1/a_1, \dots, 1/b_m\} &= m_j \in \mathbb{N}; \quad j = 1, \dots, m
\end{aligned} \right\} \tag{2}$$

Lấy $T = 2\pi \cdot \operatorname{BSC}\{1/a_1, \dots, 1/a_n, 1/b_1, \dots, 1/b_m\}$, từ (2) ta có:

$$\left. \begin{aligned}
a_i T &= 2\pi n_i; \quad i = 1, \dots, n \\
b_j T &= 2\pi m_j; \quad j = 1, \dots, m
\end{aligned} \right\} \tag{3}$$

Xét $f(x + T) = \sum_{i=1}^n A_i \sin(a_i x + a_i T) + \sum_{j=1}^m B_j \cos(b_j x + b_j T) + b$.

Từ (3) ta có

$$\begin{aligned}
f(x + T) &= \sum_{i=1}^n A_i \sin(a_i x + 2\pi n_i) + \sum_{j=1}^m B_j \cos(b_j x + 2\pi m_j) + b \\
&= \sum_{i=1}^n A_i \sin a_i x + \sum_{j=1}^m B_j \cos b_j x + b = f(x)
\end{aligned}$$

với mọi $x$. Vậy $f(x)$ là hàm số tuần hoàn.

**Cần:** Từ $f(x)$ tuần hoàn suy ra tồn tại $T > 0$ sao cho

$$\sum_{i=1}^n A_i \sin a_i x + \sum_{j=1}^m B_j \cos b_j x + b = \sum_{i=1}^n A_i \sin a_i(x + T) + \sum_{j=1}^m B_j \cos b_j(x + T) + b.$$

Lấy đạo hàm theo $x$ ở hai vế tới cấp $p$ với $0 \le p \le \max\{2n - 2, 2m - 1\}$ và theo bổ đề ta có

$$\begin{aligned}
&\sum_{i=1}^n A_i a_i^p \sin\!\left(a_i x + p\frac{\pi}{2}\right) + \sum_{j=1}^m B_j b_j^p \cos\!\left(b_j x + p\frac{\pi}{2}\right) \\
={}& \sum_{i=1}^n A_i a_i^p \sin\!\left(a_i x + a_i T + p\frac{\pi}{2}\right) + \sum_{j=1}^m B_j b_j^p \cos\!\left(b_j x + b_j T + p\frac{\pi}{2}\right).
\end{aligned}$$

Cho $x = -T/2$ ta có

$$\begin{aligned}
&\sum_{i=1}^n A_i a_i^p \sin\!\left(-\frac{a_i T}{2} + p\frac{\pi}{2}\right) + \sum_{j=1}^m B_j b_j^p \cos\!\left(-\frac{b_j T}{2} + p\frac{\pi}{2}\right) \\
={}& \sum_{i=1}^n A_i a_i^p \sin\!\left(\frac{a_i T}{2} + p\frac{\pi}{2}\right) + \sum_{j=1}^m B_j b_j^p \cos\!\left(\frac{b_j T}{2} + p\frac{\pi}{2}\right).
\end{aligned} \tag{4}$$

Mặt khác có

$$\begin{aligned}
\cos\!\left(-\frac{b_j T}{2} + p\frac{\pi}{2}\right) &= \cos\!\left(\frac{b_j T}{2} - p\frac{\pi}{2}\right) = (-1)^p \cos\!\left(\frac{b_j T}{2} + p\frac{\pi}{2}\right), \\
\sin\!\left(-\frac{a_i T}{2} + p\frac{\pi}{2}\right) &= -\sin\!\left(\frac{a_i T}{2} - p\frac{\pi}{2}\right) = (-1)^{p+1} \sin\!\left(\frac{a_i T}{2} + p\frac{\pi}{2}\right).
\end{aligned}$$

Do đó với $p = 2k$ chẵn, ta có

$$\cos\!\left(-\frac{b_j T}{2} + p\frac{\pi}{2}\right) = \cos\!\left(\frac{b_j T}{2} + p\frac{\pi}{2}\right), \qquad \sin\!\left(-\frac{a_i T}{2} + p\frac{\pi}{2}\right) = -\sin\!\left(\frac{a_i T}{2} + p\frac{\pi}{2}\right).$$

Kết hợp với (4) ta có

$$\sum_{i=1}^n A_i a_i^p \sin\!\left(\frac{a_i T}{2} + k\pi\right) = 0 \quad \text{hay} \quad \sum_{i=1}^n A_i a_i^p \sin\!\left(\frac{a_i T}{2}\right) = 0$$

vì $\sin(a_i T/2 + k\pi) = \sin(a_i T/2)\cos k\pi = (-1)^k \sin(a_i T/2)$. Từ đó, cho $p = 0, 2, \dots, 2n - 2$ ta có hệ phương trình $n$ ẩn:

$$\begin{cases}
\sum_{i=1}^n A_i \sin(a_i T/2) = 0 \\
\sum_{i=1}^n A_i a_i^2 \sin(a_i T/2) = 0 \\
\dots \\
\sum_{i=1}^n A_i a_i^{2(n-1)} \sin(a_i T/2) = 0.
\end{cases} \tag{I}$$

Tương tự, với $p = 2k + 1$ lẻ, từ (4) ta có

$$\sum_{j=1}^m B_j b_j^p \cos\!\left[\frac{b_j T}{2} + (2k + 1)\frac{\pi}{2}\right] = 0 \quad \text{hay} \quad \sum_{j=1}^m B_j b_j^p \sin\!\left(\frac{b_j T}{2}\right) = 0$$

vì $\cos[b_j T/2 + (2k + 1)\pi/2] = -\sin(b_j T/2)\sin[(2k + 1)\pi/2] = (-1)^{k+1}\sin(b_j T/2)$.

Từ đó cho $p = 1, 3, \dots, 2m - 1$ ta có hệ phương trình $m$ ẩn:

$$\begin{cases}
\sum_{j=1}^m B_j b_j \sin(b_j T/2) = 0 \\
\dots \\
\sum_{j=1}^m B_j b_j^{2m-1} \sin(b_j T/2) = 0.
\end{cases} \tag{II}$$

Dùng phương pháp cộng đại số để giải các hệ phương trình tuyến tính thuần nhất (I) và (II), với chú ý $A_i \ne 0, B_j \ne 0$, các số $a_i$ khác nhau và các số $b_j$ khác nhau ta có nghiệm

$$\sin(a_i T/2) = 0 \;\; \forall i = 1, 2, \dots, n; \qquad \sin(b_j T/2) = 0 \;\; \forall j = 1, 2, \dots, m.$$

Từ đó, với mọi $i$ có $n_i \in \mathbb{N}$ (do $T > 0, a_i > 0$) sao cho $a_i T/2 = n_i \pi$ hay

$$T = \frac{2\pi n_i}{a_i} \tag{7}$$

và với mọi $j$ có $m_j \in \mathbb{N}$ sao cho

$$T = \frac{2\pi m_j}{b_j}. \tag{8}$$

Từ (7) và (8), rõ ràng $a_1, a_2, \dots, a_n, b_1, b_2, \dots, b_m$ thông ước với nhau.

**b)** Nếu $f(x)$ tuần hoàn thì theo phần a) ta có (7) và (8). Do vậy theo định nghĩa 2 ta có

$$T = \operatorname{BSC}\left\{\frac{2\pi}{a_1}, \dots, \frac{2\pi}{a_n}, \frac{2\pi}{b_1}, \dots, \frac{2\pi}{b_m}\right\}.$$

Mặt khác nếu $T = \operatorname{BSC}\left\{\frac{2\pi}{a_1}, \dots, \frac{2\pi}{b_m}\right\}$ nghĩa là $T$ có dạng (7), (8) thì

$$\begin{aligned}
f(x + T) &= \sum_{i=1}^n A_i \sin\!\left(a_i x + a_i \frac{2\pi n_i}{a_i}\right) + \sum_{j=1}^m B_j \cos\!\left(b_j x + b_j \frac{2\pi m_j}{b_j}\right) + b \\
&= \sum_{i=1}^n A_i \sin a_i x + \sum_{j=1}^m B_j \cos b_j x + b = f(x).
\end{aligned} \tag{9}$$

Như vậy

$$T = \operatorname{BSC}\left\{\frac{2\pi}{a_1}, \dots, \frac{2\pi}{a_n}, \frac{2\pi}{b_1}, \dots, \frac{2\pi}{b_m}\right\} \iff f(x + T) = f(x) \text{ với mọi } x, T > 0.$$

Nói riêng

$$f(x + T_0) = f(x) \quad \text{với mọi } x. \tag{10}$$

Mặt khác, với mọi $S$ sao cho $0 < S < T_0$ ta phải có $f(x + S) \ne f(x)$ với ít nhất một $x$ (11), vì nếu không thì theo (9) và định nghĩa $\operatorname{BSCNN}$ ta có $T_0 \le S$.

Vậy từ (10) và (11) ta có $T_0$ là chu kỳ của $f(x)$ (đ.p.c.m.).

**Nhận xét.** Mệnh đề 1 vẫn đúng khi $n = 0$ ($m \ge 1$) tức là:

$$f(x) = \sum_{j=1}^m B_j \cos b_j x + b \tag{12}$$

hoặc $m = 0$ ($n \ge 1$) tức là:

$$f(x) = \sum_{i=1}^n A_i \sin a_i x + b. \tag{13}$$

Điều này thu được bằng cách lặp lại cách chứng minh mệnh đề 1 với chú ý là: ứng với $f(x)$ dạng (12) ta không phải giải hệ (I) còn ứng với $f(x)$ dạng (13) ta không phải giải hệ (II).

### Mệnh đề 2 (Thuật toán tính BSCNN và chu kỳ)

Mệnh đề 1 cho ta tiêu chuẩn cần và đủ đơn giản nhận biết các hàm $f(x)$ dạng (1), (12), (13) có phải tuần hoàn hay không. Mệnh đề dưới đây chỉ ra thuật toán xác định chu kỳ rất đơn giản bằng cách tính $\operatorname{BSCNN}$ của các số tự nhiên.

Cho các số $a_i > 0$; $i = 1, \dots, n$ thông ước với nhau, ta có: $a_i = n_i \cdot a_1$ với mọi $i = 1, \dots, n$; $n_i \in \mathbb{Q}$. Vì $n_i \in \mathbb{Q}$ dương nên có $q_i, p_i \in \mathbb{N}$ sao cho $n_i = p_i / q_i$ là phân số tối giản (14). Khi đó ta có:

**Mệnh đề 2.**

$$\operatorname{BSCNN}\{a_1, \dots, a_n\} = a_1 \cdot \operatorname{BSCNN}\{p_1, p_2, \dots, p_n\}.$$

**Chứng minh.** Theo định nghĩa $\operatorname{BSC}$ và (14), ta có

$$a_1 \cdot \operatorname{BSCNN}\{p_1, \dots, p_n\} = a_1 \cdot p_i m_i = a_1 n_i \cdot m_i q_i = a_i \cdot (m_i q_i) \quad \forall i = 1, \dots, n.$$

Chú ý $m_i, q_i \in \mathbb{N}$ nên $m_i q_i \in \mathbb{N}$. Do vậy $a_1 \cdot \operatorname{BSCNN}\{p_1, \dots, p_n\}$ là $\operatorname{BSC}$ của $a_1, \dots, a_n$. Từ đó theo định nghĩa $\operatorname{BSCNN}$, ta có

$$a_1 \cdot \operatorname{BSCNN}\{p_1, \dots, p_n\} \ge \operatorname{BSCNN}\{a_1, \dots, a_n\}.$$

Ngược lại:

$$a_1 k_1 = \operatorname{BSCNN}\{a_1, \dots, a_n\} = a_i \cdot k_i = a_1 \cdot n_i k_i \quad \text{với } k_i \in \mathbb{N} \tag{15}$$

$$\Rightarrow k_1 = n_i \cdot k_i \Rightarrow n_i k_i \in \mathbb{N} \text{ vì } k_1 \in \mathbb{N}.$$

Theo (14) $\Rightarrow (p_i k_i / q_i) \in \mathbb{N}$. Vì $p_i / q_i$ là phân số tối giản, nên $k_i$ chia hết cho $q_i$.

Do vậy đặt $m_i = k_i / q_i \Rightarrow m_i \in \mathbb{N}$. Từ (15) ta có

$$\operatorname{BSCNN}\{a_1, \dots, a_n\} = a_1 \cdot p_i m_i \Rightarrow \frac{1}{a_1}\operatorname{BSCNN}\{a_1, \dots, a_n\}$$

là $\operatorname{BSC}$ của $\{p_1, \dots, p_n\}$, nên

$$\frac{1}{a_1}\operatorname{BSCNN}\{a_1, \dots, a_n\} \ge \operatorname{BSCNN}\{p_1, \dots, p_n\} \quad (\text{đ.p.c.m.}).$$

Suy trực tiếp mệnh đề 2 ta có kết quả sau:

**Hệ quả.**

$$T_0 = \operatorname{BSCNN}\left\{\frac{2\pi}{a_1}, \dots, \frac{2\pi}{a_n}\right\} = \frac{2\pi}{a_1} \cdot \operatorname{BSCNN}\{q_1, \dots, q_n\}.$$

### Các ví dụ minh họa và mở rộng

Sau đây là vài ví dụ tiêu biểu, đơn giản minh họa cho các kết quả trên.

**Ví dụ 1.** *Hãy xét tính tuần hoàn và tìm chu kỳ của các hàm số sau:*

a) $\sin 1964\pi x - \cos(\pi x / 1979)$.  
b) $\sin x - \sin(x/2) + \sin(x/3) - \dots + \sin(x/9) - \sin(x/10)$.  
c) $\sum_{i=1}^n (-1)^i \cos\sqrt{i} x$ với $n \ge 2$.

**Giải.**

a) Tuần hoàn và chu kỳ

$$T_0 = \operatorname{BSCNN}\left\{\frac{2\pi}{1964\pi}, \frac{2\pi \cdot 1979}{\pi}\right\} = \frac{2}{1964}\operatorname{BSCNN}\{1, 1979 \cdot 1964\} = 2 \cdot 1979 = 3958.$$

*(Chú thích: bản in gốc in nhầm kết quả phép nhân $2 \cdot 1979$ thành $1358$.)*

b) Tuần hoàn và chu kỳ

$$T_0 = \operatorname{BSCNN}\{2\pi, 4\pi, \dots, 20\pi\} = 2\pi \cdot \operatorname{BSCNN}\{1, 2, \dots, 10\} = 2\pi \cdot 2^3 \cdot 3^2 \cdot 5 \cdot 7 = 5040\pi.$$

c) Không tuần hoàn vì $b_1 / b_2 = 1 / \sqrt{2} \notin \mathbb{Q}$ (so sánh dạng (12)).

**Ví dụ 2.** *Xét tính tuần hoàn và tìm chu kỳ:*

a) $\cos x \cdot \cos\sqrt{2}\, x$.  
b) $\sin^3(x/\sqrt{2}) \cdot \cos^2(\sqrt{2}\, x)$.

**Giải.**

a) Ta có

$$\cos x \cos\sqrt{2}\, x = \frac{1}{2}\cos(1 + \sqrt{2})x + \frac{1}{2}\cos(1 - \sqrt{2})x$$

nên không tuần hoàn vì $(1 - \sqrt{2}) / (1 + \sqrt{2}) = 2\sqrt{2} - 3$ là số vô tỷ.

b) Theo công thức $\sin 3\alpha = 3\sin\alpha - 4\sin^3\alpha$ ta có:

$$\begin{aligned}
\sin^3\!\left(\frac{x}{\sqrt{2}}\right)\cos^2(\sqrt{2}\, x) &= \left[\frac{3}{4}\sin\!\left(\frac{x}{\sqrt{2}}\right) - \frac{1}{4}\sin\!\left(\frac{3x}{\sqrt{2}}\right)\right]\left[\frac{1}{2}\cos(2\sqrt{2}\, x) + \frac{1}{2}\right] \\
&= \frac{3}{8}\sin\!\left(\frac{x}{\sqrt{2}}\right)\cos 2\sqrt{2}\, x + \frac{3}{8}\sin\!\left(\frac{x}{\sqrt{2}}\right) \\
&\quad - \frac{1}{8}\sin\!\left(\frac{3x}{\sqrt{2}}\right)\cos 2\sqrt{2}\, x - \frac{1}{8}\sin\!\left(\frac{3x}{\sqrt{2}}\right) \\
&= \frac{3}{16}\left[\sin\!\left(\frac{5\sqrt{2}}{2}x\right) - \sin\!\left(\frac{3\sqrt{2}}{2}x\right)\right] + \frac{3}{8}\sin\!\left(\frac{x}{\sqrt{2}}\right) \\
&\quad - \frac{1}{16}\left[\sin\!\left(\frac{7\sqrt{2}}{2}x\right) - \sin\!\left(\frac{\sqrt{2}}{2}x\right)\right] - \frac{1}{8}\sin\!\left(\frac{3x}{\sqrt{2}}\right) \\
&= \frac{3}{16}\sin\!\left(\frac{5\sqrt{2}}{2}x\right) - \frac{5}{16}\sin\!\left(\frac{3\sqrt{2}}{2}x\right) \\
&\quad - \frac{1}{16}\sin\!\left(\frac{7\sqrt{2}}{2}x\right) + \frac{7}{16}\sin\!\left(\frac{\sqrt{2}}{2}x\right).
\end{aligned}$$

Vậy là hàm số tuần hoàn (theo mệnh đề 1) và chu kỳ

$$\begin{aligned}
T_0 &= \operatorname{BSCNN}\left\{\frac{4\pi}{5\sqrt{2}}, \frac{4\pi}{3\sqrt{2}}, \frac{4\pi}{7\sqrt{2}}, \frac{4\pi}{\sqrt{2}}\right\} \\
&= \frac{4\pi}{5\sqrt{2}} \operatorname{BSCNN}\left\{1, \frac{5}{3}, \frac{5}{7}, 5\right\} \\
&= \frac{4\pi}{5\sqrt{2}} \operatorname{BSCNN}\{1, 5, 5, 5\} = \frac{4\pi}{5\sqrt{2}} \cdot 5 = 2\sqrt{2}\,\pi.
\end{aligned}$$

Từ phương pháp giải ở ví dụ 2 ta có kết quả sau:

**Mệnh đề 3.** *Hàm số*

$$f(x) = \prod_{i=1}^n \sin^{n_i} a_i x \cdot \prod_{j=1}^m \cos^{m_j} b_j x$$

*($n_i, m_j$ là các số hữu tỷ dương; $a_i > 0, b_j > 0$) là tuần hoàn khi và chỉ khi $a_1, \dots, a_n, b_1, \dots, b_m$ thông ước với nhau.*

Cuối cùng, vấn đề xét tính tuần hoàn và tìm chu kỳ của hàm $f(x) = \sum_{i=1}^n a_i f_i(x)$, với $f_i(x)$ là hàm tuần hoàn có chu kỳ, $a_i \ne 0$ ($i = 1, \dots, n$), tuy không có kết quả đẹp như mệnh đề 1 nhưng cũng có những kết quả lý thú. Lời giải trọn vẹn xin dành cho các bạn.
