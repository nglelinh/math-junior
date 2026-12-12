---
layout: thtt_article
title: "Đề thi tuyển sinh môn Toán vào Học viện Kĩ thuật Quân sự năm 2000"
slug: "06-de-thi-tuyen-sinh-hoc-vien-ki-thuat-quan-su-2000"
section: "Các kì thi toán"
author: "Hướng dẫn giải: P.T.L"
issue: 287
month: "05"
year: 2001
magazine_pages: "6–7"
pages: "6–7"
lang: vi
permalink: /thtt/287/06-de-thi-tuyen-sinh-hoc-vien-ki-thuat-quan-su-2000/
---

## Đề thi

**Câu 1.**
1) Khảo sát và vẽ đồ thị hàm số
$$y = \frac{x^2 + 4x + 5}{x + 2}.$$
Tìm các điểm trên đồ thị có khoảng cách đến đường thẳng $y + 3x + 6 = 0$ là nhỏ nhất.

2) Tính diện tích hình phẳng được giới hạn bởi các đường:
$$y = \frac{1}{\sin^2 x},\quad y = \frac{1}{\cos^2 x},\quad x = \frac{\pi}{6},\quad x = \frac{\pi}{3}.$$

**Câu 2.**
1) Giải phương trình:
$$x - 2\sqrt{x - 1} - (x - 1)\sqrt{x} + \sqrt{x^2 - x} = 0.$$

2) Tìm $a$ để bất phương trình $x^2 + |x - a| < 3$ có nghiệm âm ($a$ là tham số).

**Câu 3.** Cho phương trình:
$$\cos 2x = m(\cos^2 x)\sqrt{1 + \tan x} \quad \text{($m$ là tham số)}.$$
1) Giải phương trình với $m = 1$.
2) Tìm $m$ để phương trình có nghiệm trong đoạn $\left[0, \dfrac{\pi}{3}\right]$.

**Câu 4.** Cho $2$ đường thẳng:
$$(d_1): \frac{x}{1} = \frac{y - 2}{-1} = \frac{z + 4}{2},\qquad (d_2): \frac{x + 8}{2} = \frac{y - 6}{1} = \frac{z - 10}{-1}.$$
1) Viết phương trình đường thẳng $(d)$ song song với $Ox$ và cắt $(d_1)$ tại $M$, cắt $(d_2)$ tại $N$. Tìm tọa độ $M, N$.
2) $A$ là điểm trên $(d_1)$, $B$ là điểm trên $(d_2)$, $AB$ vuông góc với cả $(d_1)$ và $(d_2)$. Viết phương trình mặt cầu đường kính $AB$.

**Câu 5a.** *(Dùng cho thí sinh theo chương trình chưa phân ban)*
Tìm $m$ để hệ
$$\begin{cases} xy + x + y = m + 2 \\ x^2 y + y^2 x = m + 1 \end{cases}$$
có nghiệm duy nhất.

**Câu 5b.** *(Dùng cho thí sinh theo chương trình phân ban)*
1) Một đồn cảnh sát khu vực có $9$ người. Trong ngày cần cử $3$ người làm nhiệm vụ ở địa điểm $A$, $2$ người ở địa điểm $B$, còn $4$ người thường trực tại đồn. Hỏi có bao nhiêu cách phân công.
2) Khai triển đa thức $P(x) = (1 + 2x)^{12}$ thành dạng $a_0 + a_1 x^1 + a_2 x^2 + \dots + a_{12} x^{12}$. Tìm $\max(a_1, a_2, \dots, a_{12})$.

## Hướng dẫn giải

**Câu 1.**
1) Bạn đọc tự giải phần khảo sát.

Giả sử $M$ thuộc đồ thị và $x_M = x_0$ thì $y_M = \dfrac{x_0^2 + 4x_0 + 5}{x_0 + 2}$. Khoảng cách từ $M$ tới đường thẳng $y + 3x + 6 = 0$ là:
$$\begin{aligned}
d &= \frac{1}{\sqrt{10}} \left|\frac{4x_0^2 + 16x_0 + 17}{x_0 + 2}\right| = \frac{1}{\sqrt{10}} \left|4(x_0 + 2) + \frac{1}{x_0 + 2}\right| \\
&= \frac{1}{\sqrt{10}} \left[4|x_0 + 2| + \frac{1}{|x_0 + 2|}\right] \ge \frac{4}{\sqrt{10}}.
\end{aligned}$$
Đẳng thức xảy ra $\iff 4|x_0 + 2| = \dfrac{1}{|x_0 + 2|} \iff \left[\begin{aligned} x_0 &= -\frac{3}{2} \\ x_0 &= -\frac{5}{2} \end{aligned}\right.$.

Từ đó $d = \dfrac{4}{\sqrt{10}} \iff M_1\left(-\dfrac{3}{2}; \dfrac{5}{2}\right)$; $M_2\left(-\dfrac{5}{2}; -\dfrac{5}{2}\right)$.

2) Dễ dàng có:
$$\begin{aligned}
S &= \int_{\pi/6}^{\pi/4} \left[\frac{1}{\sin^2 x} - \frac{1}{\cos^2 x}\right] dx + \int_{\pi/4}^{\pi/3} \left[\frac{1}{\cos^2 x} - \frac{1}{\sin^2 x}\right] dx \\
&= \left.(-\cot x - \tan x)\right|_{\pi/6}^{\pi/4} + \left.(\tan x + \cot x)\right|_{\pi/4}^{\pi/3} = 4\left(\frac{2\sqrt{3}}{3} - 1\right) \text{ (đvdt)}.
\end{aligned}$$

**Câu 2.**
1) Với điều kiện $x \ge 1$ ta có:
$$(\sqrt{x - 1} - 1)\left(\sqrt{x - 1} - 1 - \sqrt{x(x - 1)}\right) = 0 \iff \sqrt{x - 1} = 1 \;\;(1) \quad \text{hoặc} \quad \sqrt{x - 1} - 1 - \sqrt{x(x - 1)} = 0 \;\;(2).$$
Ta có $(1) \iff x = 2$.
Mặt khác $(2) \iff x - 1 = 1 + x(x - 1) + 2\sqrt{x(x - 1)} \iff (x - 1)^2 + 2\sqrt{x(x - 1)} + 1 = 0$ vô nghiệm.
Do đó phương trình có nghiệm duy nhất $x = 2$.

2) Viết bất phương trình về dạng $x^2 + |x - a| - 3 < 0$.
Xét
$$f(x) = x^2 + |x - a| - 3 = \begin{cases} x^2 + x - a - 3 & \text{với } x \ge a \\ x^2 - x + a - 3 & \text{với } x < a \end{cases}$$
$$f'(x) = \begin{cases} 2x + 1 & \text{với } x \ge a \\ 2x - 1 & \text{với } x < a \end{cases}$$
So sánh $a$ với $\pm\dfrac{1}{2}$ và $0$, chia từng trường hợp để xét $f(x)$ và từ đó dẫn đến kết quả $-\dfrac{13}{4} < a < 3$.

**Câu 3.**
1) Đặt $t = \tan x$ dẫn đến:
$$\sqrt{1 + t} = 1 - t^2 \iff \left[\begin{aligned} t &= -1 \\ t &= 0 \\ t &= \frac{1 - \sqrt{5}}{2} \end{aligned}\right.$$
Từ đó: $x = -\dfrac{\pi}{4} + k\pi$; $x = k\pi$; $x = \arctan\left(\dfrac{1 - \sqrt{5}}{2}\right) + k\pi$ ($k \in \mathbb{Z}$).

2) Đặt $t = \tan x$ thì $x \in \left[0; \dfrac{\pi}{3}\right] \iff t \in \left[0; \sqrt{3}\right]$. Đưa phương trình về dạng
$$f(t) = \frac{1 - t^2}{\sqrt{1 + t}} = m.$$
Ta có: $f'(t) = \dfrac{-3t^2 - 4t - 1}{2(t + 1)\sqrt{t + 1}} < 0$ với $t \in \left[0; \sqrt{3}\right]$.
Do đó: $f(\sqrt{3}) \le m \le f(0) \iff \dfrac{-2}{\sqrt{1 + \sqrt{3}}} \le m \le 1$.

**Câu 4.**
1) Đường thẳng $d_1$ có véctơ chỉ phương $\vec{u}_1 = (1; -1; 2)$ và đi qua $T_1(0; 2; -4)$, đường thẳng $d_2$ có véctơ chỉ phương $\vec{u}_2 = (2; 1; -1)$ và đi qua $T_2(-8; 6; 10)$.

Phương trình tham số của $d_1, d_2$:
$$(d_1): \begin{cases} x = t_1 \\ y = 2 - t_1 \\ z = -4 + 2t_1 \end{cases} \qquad (d_2): \begin{cases} x = -8 + 2t_2 \\ y = 6 + t_2 \\ z = 10 - t_2 \end{cases}$$

Vì $d \parallel Ox$ nên $d$ có phương trình: $\begin{cases} x = \alpha \\ y = y_0 \\ z = z_0 \end{cases}$.

Tọa độ giao điểm $M$ thỏa mãn $\begin{cases} \alpha_1 = t_1 \\ y_0 = 2 - t_1 \\ z_0 = -4 + 2t_1 \end{cases}$. Tọa độ $N$ thỏa mãn $\begin{cases} \alpha_2 = -8 + 2t_2 \\ y_0 = 6 + t_2 \\ z_0 = 10 - t_2 \end{cases}$.

Từ đó ta có: $\begin{cases} 2 - t_1 = 6 + t_2 \\ -4 + 2t_1 = 10 - t_2 \end{cases} \iff \begin{cases} t_1 = 18 \\ t_2 = -22 \end{cases}$.

Do đó: $M(18; -16; 32)$ và $N(-52; -16; 32)$.

Phương trình $d$ là $\begin{cases} x = 18 + 70t \\ y = -16 \\ z = 32 \end{cases}$.

2) $A(t_1, 2 - t_1, -4 + 2t_1)$; $B(-8 + 2t_2, 6 + t_2, 10 - t_2)$. Ta có $\overrightarrow{AB} = (-8 + 2t_2 - t_1,\, 4 + t_2 + t_1,\, 14 - t_2 - 2t_1)$.
Vì $\overrightarrow{AB} \perp \vec{u}_1$ và $\overrightarrow{AB} \perp \vec{u}_2$ nên:
$$\begin{cases} 6t_1 + t_2 = 16 \\ t_1 + 6t_2 = 26 \end{cases} \iff \begin{cases} t_1 = 2 \\ t_2 = 4 \end{cases}.$$
Từ đó: $A(2; 0; 0)$ và $B(0; 10; 6)$. Ta có tâm mặt cầu là $I(1; 5; 3)$.
Phương trình mặt cầu là: $(x - 1)^2 + (y - 5)^2 + (z - 3)^2 = 35$.

**Câu 5a.** $\begin{cases} S = m + 1 \\ P = 1 \end{cases}$ hoặc $\begin{cases} S = 1 \\ P = m + 1 \end{cases}$ với $S = x + y$; $P = xy$.

Một con đường khác, nếu lưu ý hệ đối xứng thì $(x_0; y_0)$ là nghiệm $\Rightarrow (y_0; x_0)$ cũng là nghiệm. Nếu nghiệm duy nhất thì $x_0 = y_0$. Thay vào hệ dẫn tới $m = 1$; $m = -\dfrac{3}{4}$. Thử lại ta có $m = 1$; $m = -\dfrac{3}{4}$ thỏa mãn.

**Câu 5b.**
1) Dễ dàng chọn người cho $2$ địa điểm nào đó trước, số còn lại ở địa điểm còn lại. Các bạn sẽ có số cách bố trí trong ngày là:
$$C_9^3 \cdot C_6^2 \quad \text{hoặc} \quad C_9^4 \cdot C_5^2 \quad \text{hoặc} \quad C_9^2 \cdot C_7^4.$$
Kết quả là: $1260$ cách.

2) Ta có $P(x) = (1 + 2x)^{12} = \sum_{i=0}^{12} a_i x^i$ với $a_k = C_{12}^k \cdot 2^k$.

Nhận xét: $a_k < a_{k+1} \iff k < \dfrac{23}{3} \Rightarrow \max(a_1, a_2, \dots, a_{12}) = a_8 = C_{12}^8 \cdot 2^8 = 126720$.

*Hướng dẫn giải:* **P.T.L**
