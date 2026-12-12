---
layout: thtt_article
title: "Đề thi tuyển sinh môn Toán trường Đại học Thủy sản năm 2001"
slug: "07-de-thi-tuyen-sinh-mon-toan-dh-thuy-san-nam-2001"
section: "Các kì thi toán"
author: "Hướng dẫn giải: Mai Thắng (GV ĐH Thủy sản Nha Trang)"
issue: 295
month: "01"
year: 2002
magazine_pages: "10–11"
pages: "10–11"
lang: vi
permalink: /thtt/295/07-de-thi-tuyen-sinh-mon-toan-dh-thuy-san-nam-2001/
---

## Đề thi

**Câu I.**
1) Khảo sát hàm số: $y = (x + 1)^2 (x - 2)$.
2) Cho đường thẳng $\Delta$ đi qua điểm $M(2; 0)$ và có hệ số góc là $k$. Hãy xác định tất cả các giá trị của $k$ để đường thẳng $\Delta$ cắt đồ thị của hàm số sau tại bốn điểm phân biệt:
$$y = |x|^3 - 3|x| - 2.$$

**Câu II.** Giải các phương trình:
1) $\sqrt{x + 2 + 2\sqrt{x + 1}} + \sqrt{x + 2 - 2\sqrt{x + 1}} = \dfrac{x + 5}{2}$.
2) $\dfrac{\cos x(\cos x + 2\sin x) + 3\sin x(\sin x + \sqrt{2})}{\sin 2x - 1} = 1$.

**Câu III.**
1) Giải và biện luận phương trình sau theo tham số $a$:
$$\sqrt{a + 2^x} + \sqrt{a - 2^x} = a.$$
2) Giải phương trình:
$$\sqrt{(\log_2 \sqrt{2x} + \log_x \sqrt{2x})\log_2 x^2} + \sqrt{\left(\log_2 \sqrt{\frac{x}{2}} + \log_x \sqrt{\frac{2}{x}}\right)\log_2 x^2} = 2.$$

**Câu IV.** Cho tứ diện $SPQR$ với $SP \perp SQ$, $SQ \perp SR$, $SR \perp SP$. Gọi $A, B, C$ theo thứ tự là trung điểm của các đoạn $PQ, QR, RP$.
1) Chứng minh rằng các mặt của khối tứ diện $SABC$ là các tam giác bằng nhau.
2) Tính thể tích của khối tứ diện $SABC$ khi cho $SP = a, SQ = b, SR = c$.

**Câu V.** Tính tích phân:
$$I = \int_0^{\pi/8} \frac{\cos 2x}{\sin 2x + \cos 2x}\,dx.$$

## Hướng dẫn giải

**Câu I.**

1) Bạn đọc tự giải.

2) Từ đồ thị $y = f(x) = (x + 1)^2(x - 2) = x^3 - 3x - 2$ ta suy ra được đồ thị:
$$y = |x|^3 - 3|x| - 2 = \begin{cases} x^3 - 3x - 2 & \text{với } x \ge 0 \\ -x^3 + 3x - 2 & \text{với } x < 0. \end{cases}$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/295/figures/fig-07-cau1-dothi.svg' | relative_url }}" alt="Đồ thị hàm số y = |x|^3 - 3|x| - 2 và đường thẳng Delta">
</figure>

- Đường thẳng $\Delta$ đi qua điểm $M(2; 0)$ với hệ số góc $k$ có phương trình là: $y = k(x - 2)$.
- Từ hình vẽ ta thấy đường thẳng $\Delta$ cắt đồ thị $y = f(|x|)$ tại bốn điểm phân biệt khi và chỉ khi:
$$k_{MA} < k < k_{MN}$$
trong đó $k_{MA}$ là hệ số góc của đường thẳng $MA$ với $A(0; -2)$ nên $k_{MA} = \dfrac{0 + 2}{2 - 0} = 1$.

$k_{MN}$ là hệ số góc của đường thẳng $MN$ được xác định khi $\Delta$ tiếp xúc với nhánh trái của đồ thị hàm $y = f(|x|)$ tại điểm $N(x_0; y_0)$ với $x_0 < 0$:
$$\begin{cases} -x_0^3 + 3x_0 - 2 = k_{MN}(x_0 - 2) \\ -3x_0^2 + 3 = k_{MN}. \end{cases}$$
Giải ra được:
$$\begin{cases} x_0 = 1 - \sqrt{3} \\ k_{MN} = 3(2\sqrt{3} - 3). \end{cases}$$
*Kết luận:* $1 < k < 3(2\sqrt{3} - 3)$.

**Câu II.**

1) Phương trình (1) $\iff$
$$\begin{aligned}
&\sqrt{(\sqrt{x + 1} + 1)^2} + \sqrt{(\sqrt{x + 1} - 1)^2} = \frac{x + 5}{2} \\
\iff{}& \sqrt{x + 1} + 1 + |\sqrt{x + 1} - 1| = \frac{x + 5}{2} \\
\iff{}& \big(|\sqrt{x + 1} - 1| - 1\big)^2 = 0 \iff |\sqrt{x + 1} - 1| = 1.
\end{aligned}$$
Giải ra dẫn đến kết luận: Nghiệm của (1) là $x = -1$ hoặc $x = 3$.

2) Phương trình có nghiệm $x = -\dfrac{\pi}{4} + 2k\pi$ ($k \in \mathbb{Z}$).

**Câu III.**

1) *Cách 1.* Khi $a \le 0$ thì phương trình (1) vô nghiệm.

Khi $a > 0$, bình phương hai vế được:
$$\begin{aligned}
(1) &\iff \begin{cases} 2^x \le a \\ 2\sqrt{a^2 - (2^x)^2} = a^2 - 2a \end{cases} \\
&\iff \begin{cases} 2^x \le a;\; a(a - 2) \ge 0 \\ 4[a^2 - (2^x)^2] = a^4 - 4a^3 + 4a^2 \end{cases} \\
&\iff \begin{cases} 2^x \le a;\; a \ge 2 \\ (2^x)^2 = \dfrac{a^3}{4}(4 - a) \end{cases} \\
&\iff \begin{cases} 2 \le a < 4 \\ x = \log_2 \left[\dfrac{a}{2}\sqrt{a(4 - a)}\right]. \end{cases}
\end{aligned}$$
*Kết luận:*
1. Nếu $a = 2$: (1) có nghiệm $x = 1$.
2. Nếu $2 < a < 4$: (1) có nghiệm $x = \log_2 \left[\dfrac{a}{2}\sqrt{a(4 - a)}\right]$.
3. Nếu $a < 2$ hoặc $a \ge 4$: (1) vô nghiệm.

*Cách 2.* Khi $a > 0$ phương trình (1) có điều kiện $0 < 2^x \le a \iff 0 < \dfrac{2^x}{a} \le 1$, đặt $2^x = a\cos\varphi$, $\varphi \in \left[0; \dfrac{\pi}{2}\right)$ đưa về xét phương trình:
$$\sqrt{a(1 + \cos\varphi)} + \sqrt{a(1 - \cos\varphi)} = a \iff \cos\left(\frac{\varphi}{2} - \frac{\pi}{4}\right) = \frac{\sqrt{a}}{2}.$$

*Cách 3.* Đặt $U = \sqrt{a + 2^x} > 0$, $\forall x, \forall a > 0$; $V = \sqrt{a - 2^x} \ge 0$, $\forall x, \forall a > 0$ đưa về xét hệ:
$$\begin{cases} U + V = a \\ U^2 + V^2 = 2a. \end{cases}$$

2) Phương trình (2) có điều kiện: $0 < x \ne 1$. Lúc đó:
$$\begin{aligned}
(2) &\iff \sqrt{(\log_2 x + \log_x 2 + 2)\log_2 x} + \sqrt{(\log_2 x + \log_x 2 - 2)\log_2 x} = 2 \\
&\iff \sqrt{(\log_2 x + 1)^2} + \sqrt{(\log_2 x - 1)^2} = 2 \\
&\iff |\log_2 x + 1| + |1 - \log_2 x| = (\log_2 x + 1) + (1 - \log_2 x) \\
&\iff -1 \le \log_2 x \le 1 \iff \begin{cases} \dfrac{1}{2} \le x \le 2 \\ x \ne 1. \end{cases}
\end{aligned}$$
*Kết luận:* Nghiệm của (2) là $\dfrac{1}{2} \le x < 1$ hoặc $1 < x \le 2$.

**Câu IV.**

1) Do $SA$ là đường trung tuyến trong tam giác vuông $SPQ$ và $CB$ là đường trung bình của tam giác $PQR$ nên $SA = \dfrac{1}{2}PQ = BC$.

Tương tự: $SB = CA$, $SC = AB$. Từ các đẳng thức trên suy ra các mặt của khối tứ diện $SABC$ là các tam giác bằng nhau.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/295/figures/fig-07-cau4-tudien.svg' | relative_url }}" alt="Khối tứ diện SPQR và tứ diện SABC">
</figure>

2) Gọi $SH$ là đường cao của hai hình chóp $SABC$ và $SPQR$, ta có:
$$V_{SABC} = \frac{1}{3}\operatorname{dt}(\triangle ABC)\cdot SH = \frac{1}{3}\cdot\frac{1}{4}\operatorname{dt}(\triangle PQR)\cdot SH = \frac{1}{4}V_{SPQR} = \frac{1}{24}SP\cdot SQ\cdot SR = \frac{abc}{24}.$$
*(Có thể giải bằng phương pháp tọa độ.)*

**Câu V.**
$$\begin{aligned}
I &= \int_0^{\pi/8} \frac{\cos 2x}{\sin 2x + \cos 2x}\,dx = \frac{1}{2}\int_0^{\pi/8} \frac{(\cos 2x + \sin 2x) + (\cos 2x - \sin 2x)}{\cos 2x + \sin 2x}\,dx \\
&= \frac{1}{2}\int_0^{\pi/8} dx + \frac{1}{4}\int_0^{\pi/8} \frac{d(\cos 2x + \sin 2x)}{\cos 2x + \sin 2x} \\
&= \left.\frac{x}{2}\right|_0^{\pi/8} + \left.\frac{1}{4}\ln|\cos 2x + \sin 2x|\right|_0^{\pi/8} = \frac{1}{4}\left(\frac{\pi}{4} + \ln\sqrt{2}\right).
\end{aligned}$$
