---
layout: thtt_article
title: "Sử dụng phương pháp phân chia để giải toán về cực trị của hàm số"
slug: "05-su-dung-phuong-phap-phan-chia-de-giai-toan-ve-cuc-tri-cua-ham-so"
section: "Tìm hiểu sâu thêm toán học sơ cấp"
author: "Đặng Thanh Hải (GV Học viện Phòng không Không quân, Sơn Tây, Hà Tây)"
issue: 318
month: "12"
year: 2003
magazine_pages: "4–6"
pages: "4–6"
lang: vi
permalink: /thtt/318/05-su-dung-phuong-phap-phan-chia-de-giai-toan-ve-cuc-tri-cua-ham-so/
---

Trong THTT số 298 (4/2002) đã trình bày một số phương pháp cơ bản để giải các bài toán về cực trị của hàm số. Bài viết này xin giới thiệu tiếp với các bạn một cách khác khá hiệu quả khi giải các bài toán về cực trị của hàm số, đó là *phương pháp phân chia*.

Có hai kiểu phân chia: theo tập xác định và theo hàm số.

### 1. Phân chia tập xác định của hàm số

Việc tìm cực trị của hàm $f(x)$ trên tập $D \subset \mathbb{R}$ nhiều khi rất khó khăn, chẳng hạn như tính chất của $f(x)$ thay đổi không có quy luật khi $x$ biến thiên trên tập $D$, trong trường hợp này ta tìm cách phân chia tập xác định $D$ thành các tập con rời nhau sao cho việc tìm cực trị của hàm trên mỗi tập con dễ dàng hơn. Trong bài này ta kí hiệu giá trị lớn nhất của $f(x)$ là $M = \max f(x)$ và giá trị nhỏ nhất của $f(x)$ là $m = \min f(x)$ trên tập xác định tương ứng.

**Mệnh đề 1.** *Cho hàm $f(x)$ xác định trên tập $D$. Giả sử $D = D_1 \cup D_2$ với $D_1 \cap D_2 = \varnothing$ và tồn tại $M_1 = \max_{D_1} f(x)$, $M_2 = \max_{D_2} f(x)$ (hoặc $m_1 = \min_{D_1} f(x)$, $m_2 = \min_{D_2} f(x)$). Khi đó $M = \max\{M_1, M_2\}$ (hoặc có $m = \min\{m_1, m_2\}$).*

*Chứng minh.* Do $M_1 = \max_{D_1} f(x)$ thì $f(x) \le M_1$ ($\forall x \in D_1$) và tồn tại $x_1 \in D_1$ để $f(x_1) = M_1$. Do $M_2 = \max_{D_2} f(x)$ thì $f(x) \le M_2$ ($\forall x \in D_2$) và tồn tại $x_2 \in D_2$ để $f(x_2) = M_2$.

- Nếu $M_1 \ge M_2$ thì $f(x) \le M_1$ với mọi $x \in D$ hay $M = \max_D f(x) = M_1$ $(1)$.
- Nếu $M_2 \ge M_1$ thì $f(x) \le M_2$ với mọi $x \in D$ hay $M = \max_D f(x) = M_2$ $(2)$.

Từ $(1)$ và $(2)$ thì $M = \max_D f(x) = \max\{M_1, M_2\}$.

*Chú ý.*
a) Nếu tồn tại $M_1$ và $M_2$ thì tồn tại $M$ và $M = \max\{M_1, M_2\}$, còn nếu không tồn tại $M_1$ (hoặc $M_2$) thì không tồn tại $M$.
b) Mệnh đề 1 vẫn đúng khi phân chia tập $D$ thành nhiều tập con hoặc xét hàm nhiều biến.

Trường hợp $m = \min_D f(x)$ thì chứng minh và kết luận tương tự.

### 2. Phân chia hàm $f(x)$ thành tổng các hàm đơn giản

Khi tìm cực trị của hàm $f(x)$ trên tập $D \subset \mathbb{R}$ mà tính chất của hàm $f(x)$ thay đổi trên cả tập $D$ và thay đổi cả trên các tập con của tập $D$ thì không sử dụng được phương pháp trên, lúc đó ta tìm cách tách hàm $f(x)$ thành tổng các hàm đơn giản hơn sao cho dễ tìm cực trị của các hàm thành phần.

**Mệnh đề 2.** *Giả sử $f(x) = f_1(x) + f_2(x)$ xác định trên cùng tập $D$ và tồn tại $M = f(x_0) = \max_D f(x)$, $M_1 = f_1(x_1) = \max_D f_1(x)$, $M_2 = f_2(x_2) = \max_D f_2(x)$ (hoặc $m = f(x_3) = \min_D f(x)$, $m_1 = f_1(x_4) = \min_D f_1(x)$, $m_2 = f_2(x_5) = \min_D f_2(x)$). Khi đó $M \le M_1 + M_2$ và nếu $x_1 = x_2$ thì $M = M_1 + M_2$ (hoặc $m \ge m_1 + m_2$ và nếu $x_4 = x_5$ thì $m = m_1 + m_2$).*

*Chứng minh.* Theo giả thiết $f_1(x_0) \le f_1(x_1) = M_1$ và $f_2(x_0) \le f_2(x_2) = M_2$ nên
$$M = f(x_0) = f_1(x_0) + f_2(x_0) \le M_1 + M_2 \qquad (3)$$
Nếu $x_1 = x_2$ thì
$$M_1 + M_2 = f_1(x_1) + f_2(x_1) \le \max_D f(x) = M \qquad (4)$$
Từ $(3)$, $(4)$ có $M = M_1 + M_2$.

*Chú ý.* Điều kiện $x_1 = x_2$ (hoặc $x_4 = x_5$) chỉ là điều kiện đủ mà không phải là điều kiện cần. Chẳng hạn: hàm số $f(x) = -x^2 + 2x - 1$, $f_1(x) = -x^2$, $f_2(x) = 2x - 1$ cùng xác định trên tập $D = [-1, 2]$. Dễ thấy $M_1 = f_1(0) = 0$, $M_2 = f_2(2) = 3$ và $M = f(1) = 0 < M_1 + M_2 = 3$. Có $m_1 = f_1(2) = -4$, $m_2 = f_2(-1) = -3$ và $m = f(-1) = -4 > m_1 + m_2 = -7$.

Sau đây là một số bài toán minh họa:

---

**Bài toán 1.** *Tìm giá trị lớn nhất của biểu thức $F(x, y) = x^{2002} \cdot y(4 - x - y)$, trong đó các số thực $x, y$ thỏa mãn điều kiện: $x \ge 0$, $y \ge 0$, $x + y \le 6$.*

*Lời giải.* Gọi $D = \{x \ge 0, y \ge 0, x + y \le 6\}$,
$$D_1 = \{x \ge 0, y \ge 0, 4 \le x + y \le 6\}, \qquad D_2 = \{x \ge 0, y \ge 0, x + y < 4\}$$
thì $D = D_1 \cup D_2$, $D_1 \cap D_2 = \varnothing$.

- Với mọi cặp $(x, y) \in D_1$ ta có: $4 - x - y \le 0$ và $x \ge 0$, $y \ge 0$, suy ra $F \le 0$. Đẳng thức xảy ra chẳng hạn với cặp $(x, y) = (0, 4) \in D_1 \Rightarrow \max_{D_1} F = 0$ $(1)$.
- Với mọi cặp $(x, y) \in D_2$ ta có $x \ge 0$, $y \ge 0$, $4 - x - y > 0$. Áp dụng bất đẳng thức Cô-si cho $2004$ số không âm ta có:
$$\begin{aligned}
F &= 2002^{2002} \underbrace{\left(\frac{x}{2002}\right) \cdots \left(\frac{x}{2002}\right)}_{2002 \text{ lần}} y(4 - x - y) \\
&\le 2002^{2002} \left(\frac{2002 \cdot \frac{x}{2002} + y + 4 - x - y}{2004}\right)^{2004} = \frac{2002^{2002}}{501^{2004}}.
\end{aligned}$$
Đẳng thức xảy ra $\Leftrightarrow \dfrac{x}{2002} = y = 4 - x - y \Leftrightarrow (x, y) = \left(\dfrac{2002}{501}, \dfrac{1}{501}\right) \in D_2 \Rightarrow \max_{D_2} F = \dfrac{2002^{2002}}{501^{2004}}$ $(2)$.

Từ $(1)$, $(2)$ và theo Mệnh đề 1 có:
$$\max_D F = \frac{2002^{2002}}{501^{2004}} \quad \text{khi } x = \frac{2002}{501}, \ y = \frac{1}{501}.$$

**Bài toán 2.** *Tìm giá trị nhỏ nhất của hàm số $f(x) = |x - 2001| + |x - 2002|$ trên $\mathbb{R}$.*

*Lời giải.* Gọi $D_1 = [2002, +\infty)$, $D_2 = (2001, 2002)$, $D_3 = (-\infty, 2001]$ thì $\mathbb{R} = D_1 \cup D_2 \cup D_3$ với $D_1 \cap D_2 = \varnothing$, $D_2 \cap D_3 = \varnothing$, $D_3 \cap D_1 = \varnothing$.

- Với $x \in D_1$ thì $f(x) = x - 2001 + x - 2002 = 2x - 4003$, $\min_{D_1} f(x) = 1$ khi $x = 2002$ $(1)$.
- Với $x \in D_2$ thì $f(x) = x - 2001 + 2002 - x = 1$, $\min_{D_2} f(x) = 1$ với $\forall x \in (2001, 2002)$ $(2)$.
- Với $x \in D_3$ thì $f(x) = 2001 - x + 2002 - x = 4003 - 2x$, $\min_{D_3} f(x) = 1$ khi $x = 2001$ $(3)$.

Từ $(1)$, $(2)$, $(3)$ và theo Mệnh đề 1 có $\min_{\mathbb{R}} f(x) = 1$ với $x \in [2001, 2002]$.

**Bài toán 3.** *Tìm giá trị nhỏ nhất của biểu thức $A = x(y + z) + z(x + y)$, trong đó các số thực $x, y, z$ thỏa mãn điều kiện $x^2 + y^2 + z^2 = 1$.* *(Đề thi chọn đội tuyển tỉnh Hà Tây dự thi học sinh giỏi quốc gia năm 2002)*

*Lời giải.* Gọi $D = \{x, y, z \in \mathbb{R} : x^2 + y^2 + z^2 = 1\}$, $A_1 = xy + yz + zx$, $A_2 = zx$ thì $A = A_1 + A_2$.

- Hiển nhiên ta có: $(x + y + z)^2 \ge 0 \Rightarrow x^2 + y^2 + z^2 + 2A_1 \ge 0 \Rightarrow A_1 \ge -\dfrac{1}{2}$ $(1)$.
Đẳng thức xảy ra $\Leftrightarrow \begin{cases} x + y + z = 0 \\ x^2 + y^2 + z^2 = 1 \end{cases}$ $(2)$.
- Áp dụng BĐT Cô-si cho $2$ số không âm ta có:
$$|A_2| = |z||x| \le \frac{1}{2}(|z|^2 + |x|^2) = \frac{1}{2}(1 - y^2) \le \frac{1}{2} \Rightarrow -\frac{1}{2} \le A_2 \le \frac{1}{2} \Rightarrow A_2 \ge -\frac{1}{2} \qquad (3)$$
Đẳng thức xảy ra $\Leftrightarrow \begin{cases} y = 0 \\ x = -z \\ x^2 + y^2 + z^2 = 1 \end{cases}$ $(4)$.
- Tồn tại $(x, y, z)$ đồng thời thỏa mãn $(2)$ và $(4)$ là: $(x, y, z) = \left(\dfrac{1}{\sqrt{2}}, 0, -\dfrac{1}{\sqrt{2}}\right) \in D \Rightarrow \min_D A_1 = -\dfrac{1}{2}$, $\min_D A_2 = -\dfrac{1}{2}$.

Theo Mệnh đề 2 ta có:
$$\min_D A = \min_D A_1 + \min_D A_2 = -\frac{1}{2} - \frac{1}{2} = -1.$$

**Bài toán 4.** *Chứng minh rằng*
$$\frac{8}{(x_1 + x_2)(y_1 + y_2) - (z_1 + z_2)^2} \le \frac{1}{x_1 y_1 - z_1^2} + \frac{1}{x_2 y_2 - z_2^2},$$
*trong đó các số thực $x_1, x_2, y_1, y_2, z_1, z_2$ thỏa mãn các điều kiện $x_1 > 0$, $x_2 > 0$, $x_1 y_1 - z_1^2 > 0$, $x_2 y_2 - z_2^2 > 0$.* *(Đề thi Toán Quốc tế 1969)*

*Lời giải.* Đặt $f_1(x) = x_1 x^2 - 2z_1 x + y_1$, $f_2(x) = x_2 x^2 - 2z_2 x + y_2$ thì
$$f(x) = f_1(x) + f_2(x) = (x_1 + x_2)x^2 - 2(z_1 + z_2)x + (y_1 + y_2) \quad (x \in \mathbb{R}).$$
Do $f(x)$, $f_1(x)$, $f_2(x)$ là các hàm đa thức bậc $2$ với hệ số của $x^2$ là dương (theo giả thiết) nên dễ thấy
$$\min_{\mathbb{R}} f_1(x) = f_1\left(\frac{z_1}{x_1}\right), \quad \min_{\mathbb{R}} f_2(x) = f_2\left(\frac{z_2}{x_2}\right), \quad \min_{\mathbb{R}} f(x) = f\left(\frac{z_1 + z_2}{x_1 + x_2}\right).$$
Áp dụng Mệnh đề 2 ta có:
$$\begin{aligned}
\min_{\mathbb{R}} f(x) &\ge \min_{\mathbb{R}} f_1(x) + \min_{\mathbb{R}} f_2(x) \\
\Leftrightarrow f\left(\frac{z_1 + z_2}{x_1 + x_2}\right) &\ge f_1\left(\frac{z_1}{x_1}\right) + f_2\left(\frac{z_2}{x_2}\right) \\
\Leftrightarrow \frac{(x_1 + x_2)(y_1 + y_2) - (z_1 + z_2)^2}{x_1 + x_2} &\ge \frac{x_1 y_1 - z_1^2}{x_1} + \frac{x_2 y_2 - z_2^2}{x_2} \qquad (1)
\end{aligned}$$
(vế phải dương theo giả thiết).

Áp dụng BĐT Cô-si cho hai số dương ta có:
$$(x_1 + x_2)\left(\frac{x_1 y_1 - z_1^2}{x_1} + \frac{x_2 y_2 - z_2^2}{x_2}\right) \ge 4\sqrt{x_1 x_2}\sqrt{\frac{(x_1 y_1 - z_1^2)(x_2 y_2 - z_2^2)}{x_1 x_2}} = 4\sqrt{(x_1 y_1 - z_1^2)(x_2 y_2 - z_2^2)} \qquad (2)$$
Từ $(1)$ và $(2)$ có
$$\frac{8}{(x_1 + x_2)(y_1 + y_2) - (z_1 + z_2)^2} \le \frac{2}{\sqrt{x_1 y_1 - z_1^2}\cdot\sqrt{x_2 y_2 - z_2^2}} \le \frac{1}{x_1 y_1 - z_1^2} + \frac{1}{x_2 y_2 - z_2^2} \quad (\text{đpcm}).$$
(BĐT cuối cùng suy ra từ $\dfrac{2}{\sqrt{a}\sqrt{b}} \le \dfrac{a + b}{ab}$.)

Để kết thúc mời các bạn giải các bài toán sau:

**Bài toán 5.** Cho các số thực $a_i \in [-1, 1]$ ($i = 1, 2, \dots, 2002$) thỏa mãn điều kiện $a_1 + a_2 + \dots + a_{2002} = 1999$. Hãy tìm giá trị lớn nhất của biểu thức $A = a_1^2 + a_2^2 + \dots + a_{2002}^2$.

**Bài toán 6.** Tìm giá trị nhỏ nhất của hàm số sau trên $\mathbb{R}$:
$$f(x) = \frac{1}{\sqrt{2}}\sin\left(3x - \frac{\pi}{4}\right) + \frac{3}{\sqrt{2}}\cos\left(x - \frac{\pi}{4}\right) + \frac{4}{\sin^2 2x}.$$
