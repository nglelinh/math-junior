---
layout: thtt_article
title: "Phương pháp lượng giác hóa"
slug: "08-phuong-phap-luong-giac-hoa"
section: "Phương pháp giải toán"
author: "Đặng Thanh Hải, Trần Tuyết Thanh (GV Học viện PKKQ, Sơn Tây – Hà Nội)"
issue: 381
month: "03"
year: 2009
magazine_pages: "12–14"
pages: "12–14"
lang: vi
permalink: /thtt/381/08-phuong-phap-luong-giac-hoa/
---

Phương pháp lượng giác hóa có thể áp dụng để giải nhiều dạng bài toán đại số và giải tích khác nhau như: giải phương trình, hệ phương trình, tìm miền giá trị của hàm số, chứng minh bất đẳng thức, tìm giá trị lớn nhất và giá trị nhỏ nhất của hàm số hoặc biểu thức đại số. Nội dung của phương pháp là tìm cách đổi biến lượng giác phù hợp với giả thiết để đưa biểu thức phức tạp về biểu thức lượng giác đơn giản hơn. Bài viết trình bày ứng dụng của phương pháp này cho một số bài toán giá trị lớn nhất, giá trị nhỏ nhất trong kì thi tuyển sinh Đại học và Cao đẳng năm 2008.

### Bài toán 1

*Cho hai số thực $x, y$ thay đổi và thỏa mãn hệ thức $x^2 + y^2 = 1$. Tìm giá trị lớn nhất và giá trị nhỏ nhất của biểu thức*

$$P = \frac{2(x^2 + 6xy)}{1 + 2xy + 2y^2}.$$

*(Đề thi tuyển sinh Đại học, Cao đẳng năm 2008 – Khối B)*

**Lời giải.** Do $x^2 + y^2 = 1$ nên tồn tại góc $\alpha$ sao cho $x = \cos\alpha$, $y = \sin\alpha$. Lúc đó

$$P = \frac{2(\cos^2\alpha + 6\cos\alpha\sin\alpha)}{1 + 2\cos\alpha\sin\alpha + 2\sin^2\alpha} = \frac{1 + \cos 2\alpha + 6\sin 2\alpha}{2 + \sin 2\alpha - \cos 2\alpha}$$

$$\iff (2 + \sin 2\alpha - \cos 2\alpha)P = 1 + \cos 2\alpha + 6\sin 2\alpha \iff (1 + P)\cos 2\alpha + (6 - P)\sin 2\alpha = 2P - 1. \qquad (1)$$

Phương trình $(1)$ có nghiệm theo $\alpha$ khi và chỉ khi

$$(1 + P)^2 + (6 - P)^2 \ge (2P - 1)^2 \iff 2P^2 + 6P - 36 \le 0 \iff -6 \le P \le 3.$$

- Với $P = 3$, từ $(1)$ suy ra $4\cos 2\alpha + 3\sin 2\alpha = 5 \iff \dfrac{4}{5}\cos 2\alpha + \dfrac{3}{5}\sin 2\alpha = 1$ $(2)$. Đặt $\cos\varphi = \dfrac{4}{5}$, $\sin\varphi = \dfrac{3}{5}$ $\left(0 < \varphi < \dfrac{\pi}{2}\right)$. Từ $(2)$ có $\cos(2\alpha - \varphi) = 1 \iff \alpha = \dfrac{\varphi}{2} + k\pi$ ($k \in \mathbb{Z}$). Do đó

$$\begin{cases} x = \cos\!\left(\dfrac{\varphi}{2} + k\pi\right) = (-1)^k \cos\dfrac{\varphi}{2} \\ y = \sin\!\left(\dfrac{\varphi}{2} + k\pi\right) = (-1)^k \sin\dfrac{\varphi}{2} \end{cases} \iff (x; y) = \left(\frac{3}{\sqrt{10}}; \frac{1}{\sqrt{10}}\right) \text{ (}k\text{ chẵn)} \quad \text{hoặc} \quad \left(-\frac{3}{\sqrt{10}}; -\frac{1}{\sqrt{10}}\right) \text{ (}k\text{ lẻ)}.$$

- Với $P = -6$, từ $(1)$ suy ra $-5\cos 2\alpha + 12\sin 2\alpha = -13 \iff \dfrac{5}{13}\cos 2\alpha - \dfrac{12}{13}\sin 2\alpha = 1$ $(3)$. Đặt $\cos\theta = \dfrac{5}{13}$, $\sin\theta = \dfrac{12}{13}$ $\left(0 < \theta < \dfrac{\pi}{2}\right)$. Từ $(3)$ có $\cos(2\alpha + \theta) = 1 \iff \alpha = -\dfrac{\theta}{2} + k\pi$ ($k \in \mathbb{Z}$), suy ra

$$(x; y) = \left(\frac{3}{\sqrt{13}}; -\frac{2}{\sqrt{13}}\right) \text{ (}k\text{ chẵn)} \quad \text{hoặc} \quad \left(-\frac{3}{\sqrt{13}}; \frac{2}{\sqrt{13}}\right) \text{ (}k\text{ lẻ)}.$$

Vậy $\min P = -6$ và $\max P = 3$. $\square$

### Bài toán 2

*Cho $x, y$ là hai số thực không âm thay đổi. Tìm giá trị lớn nhất và giá trị nhỏ nhất của biểu thức*

$$P = \frac{(x - y)(1 - xy)}{(1 + x)^2 (1 + y)^2}.$$

*(Đề thi tuyển sinh Đại học, Cao đẳng năm 2008 – Khối D)*

**Lời giải.** Đặt $x = \tan\alpha$, $y = \tan\beta$ với $0 \le \alpha, \beta < \dfrac{\pi}{2}$. Khi đó

$$\begin{aligned}
P &= \frac{(\tan\alpha - \tan\beta)(1 - \tan\alpha\tan\beta)}{(1 + \tan\alpha)^2(1 + \tan\beta)^2} = \frac{(\sin\alpha\cos\beta - \cos\alpha\sin\beta)(\cos\alpha\cos\beta - \sin\alpha\sin\beta)}{(\sin\alpha + \cos\alpha)^2(\sin\beta + \cos\beta)^2} \\
&= \frac{\sin(\alpha - \beta)\cos(\alpha + \beta)}{(1 + \sin 2\alpha)(1 + \sin 2\beta)} = \frac{1}{2} \cdot \frac{\sin 2\alpha - \sin 2\beta}{(1 + \sin 2\alpha)(1 + \sin 2\beta)} = \frac{1}{2}\left(\frac{1}{1 + \sin 2\beta} - \frac{1}{1 + \sin 2\alpha}\right).
\end{aligned}$$

Do $0 \le 2\alpha, 2\beta < \pi$ nên $0 \le \sin 2\alpha \le 1$, $0 \le \sin 2\beta \le 1$, suy ra $-\dfrac{1}{4} \le P \le \dfrac{1}{4}$.

- $P = \dfrac{1}{4} \iff \begin{cases} \sin 2\beta = 0 \\ \sin 2\alpha = 1 \end{cases} \iff \begin{cases} \beta = 0 \\ \alpha = \frac{\pi}{4} \end{cases} \implies \begin{cases} x = 1 \\ y = 0. \end{cases}$
- $P = -\dfrac{1}{4} \iff \begin{cases} \sin 2\beta = 1 \\ \sin 2\alpha = 0 \end{cases} \iff \begin{cases} \beta = \frac{\pi}{4} \\ \alpha = 0 \end{cases} \implies \begin{cases} x = 0 \\ y = 1. \end{cases}$

Vậy $\min P = -\dfrac{1}{4}$, $\max P = \dfrac{1}{4}$. $\square$

### Bài toán 3

*Cho hai số thực $x, y$ thay đổi và thỏa mãn hệ thức $x^2 + y^2 = 2$. Tìm giá trị lớn nhất và giá trị nhỏ nhất của biểu thức $P = 2(x^3 + y^3) - 3xy$.*

*(Đề thi tuyển sinh Cao đẳng năm 2008 – Khối A, B, D)*

**Lời giải.** Từ giả thiết suy ra $\left(\dfrac{x}{\sqrt{2}}\right)^2 + \left(\dfrac{y}{\sqrt{2}}\right)^2 = 1$, nên tồn tại $\alpha$ sao cho $x = \sqrt{2}\cos\alpha$, $y = \sqrt{2}\sin\alpha$. Lúc đó

$$P = 4\sqrt{2}(\cos^3\alpha + \sin^3\alpha) - 6\cos\alpha\sin\alpha = 4\sqrt{2}(\cos\alpha + \sin\alpha)(1 - \cos\alpha\sin\alpha) - 6\cos\alpha\sin\alpha.$$

Đặt $t = \cos\alpha + \sin\alpha$ ($|t| \le \sqrt{2}$) $\Rightarrow \cos\alpha\sin\alpha = \dfrac{t^2 - 1}{2}$. Ta có

$$P = 4\sqrt{2}t\left(1 - \frac{t^2 - 1}{2}\right) - 3(t^2 - 1) = -2\sqrt{2}t^3 - 3t^2 + 6\sqrt{2}t + 3.$$

Suy ra $P' = -6\sqrt{2}t^2 - 6t + 6\sqrt{2}$; $P' = 0 \iff t = -\sqrt{2}$ hoặc $t = \dfrac{1}{\sqrt{2}}$ (đều thỏa mãn $|t| \le \sqrt{2}$). Ta có bảng biến thiên:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/381/figures/08-bang-bien-thien.svg' | relative_url }}" alt="Bảng biến thiên của hàm số P(t) trên đoạn [-√2, √2]">
  <figcaption>Bảng biến thiên của $P(t)$</figcaption>
</figure>

Từ bảng biến thiên suy ra:

- $\max P = \dfrac{13}{2} \iff t = \dfrac{1}{\sqrt{2}} \iff \cos\!\left(\alpha - \dfrac{\pi}{4}\right) = \dfrac{1}{2} \iff \alpha = \dfrac{\pi}{4} \pm \dfrac{\pi}{3} + 2k\pi$ ($k \in \mathbb{Z}$), tức

$$(x; y) = \left(\frac{1 - \sqrt{3}}{2}; \frac{1 + \sqrt{3}}{2}\right) \quad \text{hoặc} \quad (x; y) = \left(\frac{1 + \sqrt{3}}{2}; \frac{1 - \sqrt{3}}{2}\right).$$

- $\min P = -7 \iff t = -\sqrt{2} \iff \cos\!\left(\alpha - \dfrac{\pi}{4}\right) = -1 \iff \alpha = \dfrac{\pi}{4} + (2k + 1)\pi$, tức $x = -1, y = -1$. $\square$

### Bài tập luyện tập

Để luyện tập, mời các bạn giải các bài toán sau bằng phương pháp lượng giác hóa:

1. Cho các số thực $x, y, z, t$ thỏa mãn $\begin{cases} x^2 + y^2 = 9 \\ z^2 + t^2 = 16 \\ xt + yz \ge 12. \end{cases}$ Hãy tìm giá trị lớn nhất của biểu thức $P = x + z$.
2. Tìm giá trị lớn nhất và giá trị nhỏ nhất của biểu thức $P = \dfrac{1 + x^6}{(1 + x^2)^3}$.
3. Tìm giá trị lớn nhất và giá trị nhỏ nhất của biểu thức $P = \dfrac{3\sqrt{x + 3} + 4\sqrt{1 - x} + 1}{4\sqrt{x + 3} + 3\sqrt{1 - x} + 1}$.
4. Các số thực $a, b, c$ thỏa mãn điều kiện $abc + a + c = b$. Tìm giá trị lớn nhất và giá trị nhỏ nhất của biểu thức $P = \dfrac{1}{1 + a^2} + \dfrac{1}{1 + b^2} + \dfrac{1}{1 + c^2}$.
5. Trong các nghiệm thực $x, y$ của bất phương trình $\log_{x^2 + y^2}(x + y) \ge 1$, hãy tìm nghiệm sao cho biểu thức $P = x + 2y$ đạt giá trị lớn nhất.
