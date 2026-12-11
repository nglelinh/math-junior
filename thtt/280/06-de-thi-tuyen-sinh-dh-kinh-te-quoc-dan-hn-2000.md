---
layout: thtt_article
title: "Đề thi tuyển sinh môn Toán trường ĐH Kinh tế Quốc dân HN năm 2000"
slug: "06-de-thi-tuyen-sinh-dh-kinh-te-quoc-dan-hn-2000"
section: "Thi tuyển sinh vào Đại học"
author: "Nguyễn Phú Trường (Hà Nội)"
issue: 280
month: "10"
year: 2000
magazine_pages: "7–9"
pages: "7–9"
lang: vi
permalink: /thtt/280/06-de-thi-tuyen-sinh-dh-kinh-te-quoc-dan-hn-2000/
---

## Đề thi

### A. Phần chung cho tất cả các thí sinh

**Câu I.**
1. Hãy xác định các khoảng tăng, giảm, các điểm cực đại và cực tiểu của hàm số $f(x) = xe^{-3x}$.
2. Hãy tìm phương trình của tất cả các tiếp tuyến với đồ thị của hàm số $y(x) = \dfrac{x^3 + 1}{x}$, biết rằng mỗi một trong các tiếp tuyến đó cùng với các trục tọa độ giới hạn một tam giác có diện tích bằng $\dfrac{1}{2}$.

**Câu II.**
1. Giải bất phương trình:
$$\left(\sqrt{x^2 - 4x + 3} + 1\right)\log_5\frac{x}{5} + \frac{1}{x}\left(\sqrt{8x - 2x^2 - 6} + 1\right) \le 0.$$
2. Giải phương trình: $\sqrt{5x - 1} - \sqrt{3x - 2} - \sqrt{x - 1} = 0$.

**Câu III.** Giải phương trình:
$$2\sin\left(3x + \frac{\pi}{4}\right) = \sqrt{1 + 8\sin 2x \cos^2 2x}.$$

**Câu IV.**
1. Cho tứ diện $ABCD$ có các cạnh thỏa mãn hệ thức:
$$AB^2 + CD^2 = AC^2 + BD^2 = AD^2 + BC^2.$$
Chứng minh rằng trong $4$ mặt của tứ diện phải có ít nhất một mặt là tam giác có cả ba góc đều nhọn.
2. Tìm giá trị lớn nhất của hàm số $f(x) = \dfrac{x}{2} + \sin^2 x$ trên đoạn $\left[-\dfrac{\pi}{2}, \dfrac{\pi}{2}\right]$.

### B. Phần dành cho thí sinh theo chương trình không phân ban

**Câu Va.**
1. Tìm họ các nguyên hàm của hàm số $f(x) = \sin^4 2x$.
2. Tìm tập hợp tất cả các điểm $P$ trong không gian cách đều ba điểm $A(1, 1, 1)$; $B(-1, 2, 0)$, $C(2, -3, 2)$.

### C. Phần dành cho thí sinh theo chương trình phân ban

**Câu Vb.**
1. Chứng minh:
$$2^{n-1} C_n^1 + 2^{n-1} C_n^2 + 3\cdot 2^{n-3} C_n^3 + 4\cdot 2^{n-4} C_n^4 + \dots + n C_n^n = n \cdot 3^{n-1}$$
(lưu ý số hạng thứ hai là $2 \cdot 2^{n-2} C_n^2 = 2^{n-1} C_n^2$), trong đó $C_n^k$ là tổ hợp chập $k$ của $n$ phần tử.
2. Parabol $y^2 = 2x$ chia hình phẳng giới hạn bởi đường tròn $x^2 + y^2 = 8$ thành hai phần. Tính diện tích của mỗi phần đó.

## Hướng dẫn giải

**Câu I.**
1. TXĐ: $\forall x \in \mathbb{R}$. Ta có $f'(x) = e^{-3x} - 3xe^{-3x} = e^{-3x}(1 - 3x)$. $f'(x) > 0$ trên $(-\infty; 1/3)$ và $f'(x) < 0$ trên $(1/3; +\infty)$, đạt cực đại tại $x = \dfrac{1}{3}$ với $f(1/3) = \dfrac{1}{3e}$, không có cực tiểu.
2. Phương trình tiếp tuyến tại điểm có hoành độ $x_0$:
$$y = y'(x_0)(x - x_0) + y(x_0). \qquad (1)$$
Với $y(x_0) = \dfrac{x_0^3 + 1}{x_0}$, $y'(x_0) = \dfrac{2x_0^3 - 1}{x_0^2}$, thay vào $(1)$ và rút gọn ta được:
$$y = \frac{2x_0^3 - 1}{x_0^2}x + \frac{2 - x_0^3}{x_0} \qquad (x_0 \ne 0). \qquad (2)$$
Giao điểm của $(2)$ với các trục tọa độ là $A\left(0, \dfrac{2 - x_0^3}{x_0}\right)$; $B\left(\dfrac{x_0(x_0^3 - 2)}{2x_0^3 - 1}, 0\right)$ ($2x_0^3 \ne 1$). Tam giác $OAB$ có diện tích:
$$S = \frac{1}{2}|y_A|\cdot|x_B| = \frac{1}{2}\left|\frac{(x_0^3 - 2)^2}{2x_0^3 - 1}\right| = \frac{1}{2} \iff (x_0^3 - 2)^2 = |2x_0^3 - 1|.$$
- $(x_0^3 - 2)^2 = 2x_0^3 - 1 \iff x_0 = 1$, $x_0 = \sqrt[3]{5}$.
- $(x_0^3 - 2)^2 = -(2x_0^3 - 1) \iff$ vô nghiệm.

Vậy hai tiếp tuyến thỏa mãn đề bài là: $y = x + 1$ tại $x_0 = 1$, và $y = \dfrac{9}{\sqrt[3]{25}}x - \dfrac{3}{\sqrt[3]{5}}$ tại $x_0 = \sqrt[3]{5}$.

**Câu II.**
1. TXĐ: $\begin{cases} x^2 - 4x + 3 \ge 0 \\ 8x - 2x^2 - 6 \ge 0 \\ x > 0 \end{cases} \iff x = 1$ hoặc $x = 3$.
   - Với $x = 1$: thay vào $(3)$ thỏa mãn.
   - Với $x = 3$: thay vào $(3)$ được $\log_5\dfrac{3}{5} + \dfrac{1}{3} = \log_5\dfrac{3}{\sqrt[3]{25}} \le 0$: không thỏa mãn do $\log_5\dfrac{3}{\sqrt[3]{25}} > \log_5 1 = 0$.
   Vậy chỉ có $1$ nghiệm là $x = 1$.
2. Bạn đọc tự giải. Đáp số $x = 2$.

**Câu III.**
$$2\sin\left(3x + \frac{\pi}{4}\right) = \sqrt{1 + 8\sin 2x \cos^2 2x} \qquad (4)$$
$$\iff \begin{cases} \sin\left(3x + \dfrac{\pi}{4}\right) \ge 0 & (5) \\ 4\sin^2\left(3x + \dfrac{\pi}{4}\right) = 1 + 8\sin 2x \cos^2 2x. & (6) \end{cases}$$
Ta có:
$$(6) \iff 2\left[1 - \cos\left(6x + \frac{\pi}{2}\right)\right] = 1 + 8\sin 2x \cos^2 2x \iff 2(1 + \sin 6x) = 1 + 8\sin 2x(1 - \sin^2 2x)$$
$$\iff 2(1 + 3\sin 2x - 4\sin^3 2x) = 1 + 8\sin 2x - 8\sin^3 2x \iff \sin 2x = \frac{1}{2}$$
$$\iff \left[\begin{aligned} &x = \frac{\pi}{12} + k\pi \\ &x = \frac{5\pi}{12} + k\pi \end{aligned}\right. \quad (k \in \mathbb{Z}).$$
Kiểm tra điều kiện $(5)$ dẫn đến phương trình có các nghiệm là: $x = \dfrac{\pi}{12} + 2n\pi$, $x = \dfrac{5\pi}{12} + (2m + 1)\pi$ ($m, n \in \mathbb{Z}$).

**Câu IV.**
1. Từ giả thiết suy ra rằng tại một đỉnh nào đó nếu có một góc phẳng $\ge 90^\circ$ thì hai góc còn lại cũng $\ge 90^\circ$ (do đó nếu có một góc phẳng $< 90^\circ$ thì hai góc còn lại cũng $< 90^\circ$). Thật vậy giả sử $\angle BAC \ge 90^\circ$, khi đó $BC^2 \ge AB^2 + AC^2$ $(7)$. Theo giả thiết ta có $CD^2 + AB^2 = BC^2 + AD^2$ $(8)$ và $BD^2 + AC^2 = BC^2 + AD^2$ $(9)$. Từ $(7), (8)$ suy ra $CD^2 \ge AC^2 + AD^2 \implies \angle CAD \ge 90^\circ$; tương tự $\angle BAD \ge 90^\circ$. Từ đây bằng phản chứng suy ra tứ diện phải có ít nhất một mặt là tam giác nhọn.
2. Với $x \in \left[-\dfrac{\pi}{2}, \dfrac{\pi}{2}\right]$ ta luôn có $\dfrac{x}{2} \le \dfrac{\pi}{4}$, $\sin^2 x \le 1 \implies f(x) = \dfrac{x}{2} + \sin^2 x \le \dfrac{\pi}{4} + 1$, dấu bằng xảy ra khi $x = \dfrac{\pi}{2}$. Vậy $\max f(x) = \dfrac{\pi}{4} + 1$.

**Câu Va.**
1. $\displaystyle \int \sin^4 2x\,dx = \int \frac{1}{4}(1 - \cos 4x)^2\,dx = \int\left(\frac{3}{8} - \frac{1}{2}\cos 4x + \frac{1}{8}\cos 8x\right)dx = \frac{3}{8}x - \frac{1}{8}\sin 4x + \frac{1}{64}\sin 8x + C$.
2. Điểm $P(x, y, z)$ cách đều $3$ điểm $A, B, C$ khi và chỉ khi
$$\begin{cases} AP^2 = BP^2 \\ AP^2 = CP^2 \end{cases} \iff \begin{cases} 2x - y + z + 1 = 0 \\ x - 4y + z - 7 = 0. \end{cases}$$
Vậy tập hợp các điểm $P$ là giao tuyến của $2$ mặt phẳng có phương trình trên.

**Câu Vb.**
1. Ta có $(1 + x)^n = C_n^0 + C_n^1 x + C_n^2 x^2 + \dots + C_n^n x^n$. Đạo hàm $2$ vế ta được $n(1 + x)^{n-1} = C_n^1 + 2C_n^2 x + 3C_n^3 x^2 + \dots + n C_n^n x^{n-1}$. Thay $x = \dfrac{1}{2}$ rồi nhân $2$ vế với $2^{n-1}$ sẽ được đpcm.
2. Đường tròn và parabol đã cho cắt nhau tại hai điểm $A(2, 2)$, $A'(2, -2)$, đường tròn cắt trục hoành tại hai điểm $N'(-2\sqrt{2}, 0)$, $N(2\sqrt{2}, 0)$. Cả đường tròn và parabol đều nhận trục hoành làm trục đối xứng.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/280/figures/fig-06-parabol-duong-tron.svg' | relative_url }}" alt="Parabol y^2 = 2x cắt đường tròn x^2 + y^2 = 8">
</figure>

Diện tích $S_1$ của phần $OANA'O$ được tính theo công thức:
$$S_1 = 2\left(\int_0^2 \sqrt{2x}\,dx + \int_2^{2\sqrt{2}} \sqrt{8 - x^2}\,dx\right).$$
Ta có $I = \displaystyle\int_0^2 \sqrt{2x}\,dx = \sqrt{2}\cdot\frac{2}{3}x\sqrt{x}\Big|_0^2 = \frac{8}{3}$. Đặt $K = \displaystyle\int_2^{2\sqrt{2}} \sqrt{8 - x^2}\,dx$; bằng phép đổi biến $x = 2\sqrt{2}\sin t$ ta được:
$$K = \int_{\pi/4}^{\pi/2} 8\cos^2 t\,dt = \int_{\pi/4}^{\pi/2} 4(1 + \cos 2t)\,dt = 4\left(t + \frac{1}{2}\sin 2t\right)\Big|_{\pi/4}^{\pi/2} = \pi - 2.$$
Vậy $S_1 = 2(I + K) = 2\left(\dfrac{8}{3} + \pi - 2\right) = 2\pi + \dfrac{4}{3}$. Diện tích phần còn lại của hình tròn là $S_2 = \pi(2\sqrt{2})^2 - S_1 = 6\pi - \dfrac{4}{3}$.

---

**Tin ngắn *(tr. 9)* — Đoàn đại biểu giáo dục Thái Lan thăm Tạp chí Toán học và Tuổi trẻ:** Sáng 12.9.2000 tại trụ sở NXB Giáo dục (81 Trần Hưng Đạo, Hà Nội), đoàn đại biểu Hội đồng Quốc gia Giáo dục Thái Lan (TS Sippanondha Ketudat, TS Thongchai Chewprecha, TS Chinnapat Bhumirat, bà Suchata Jinachitra, TS Usanee Phothisuk, ông Sompong Rujirawat...) đã gặp gỡ, trao đổi với lãnh đạo NXB Giáo dục (ông Ngô Trần Ái, PGS Vũ Dương Thụy), GS Nguyễn Cảnh Toàn và tập thể cán bộ, biên tập viên Tạp chí Toán học và Tuổi trẻ. *(VKT)*
