---
layout: thtt_article
title: "Đề thi chọn học sinh giỏi toán quốc gia THPT năm học 2000–2001 — Bảng B"
slug: "10-de-thi-chon-hoc-sinh-gioi-toan-quoc-gia-thpt-2000-2001-bang-b"
section: "Các kì thi toán"
author: "Nguyễn Khắc Minh (Vụ Trung học Phổ thông)"
issue: 292
month: "10"
year: 2001
magazine_pages: "22–23, 11"
pages: "22–23, 11"
lang: vi
permalink: /thtt/292/10-de-thi-chon-hoc-sinh-gioi-toan-quoc-gia-thpt-2000-2001-bang-b/
---

## Đề thi

### Ngày thi thứ nhất (12/3/2001)

**Bài 1.** Giải hệ phương trình:
$$\begin{cases} \sqrt{7x + y} + \sqrt{2x + y} = 5 \\ \sqrt{2x + y} + x - y = 2. \end{cases}$$

**Bài 2.** Trong mặt phẳng cho hai đường tròn $(O_1), (O_2)$ cắt nhau tại hai điểm $A, B$ và $P_1 P_2$ là một tiếp tuyến chung của hai đường tròn đó ($P_1 \in (O_1), P_2 \in (O_2)$). Gọi $Q_1$ và $Q_2$ tương ứng là hình chiếu vuông góc của $P_1$ và $P_2$ trên đường thẳng $O_1 O_2$. Đường thẳng $AQ_1$ cắt $(O_1)$ tại điểm thứ hai $M_1$, đường thẳng $AQ_2$ cắt $(O_2)$ tại điểm thứ hai $M_2$. Hãy chứng minh ba điểm $M_1, B, M_2$ thẳng hàng.

**Bài 3.** Cho số thực $a$. Cho dãy số $\{x_n\}$, $n \in \mathbb{N}$, được xác định bởi: $x_0 = a$ và $x_{n+1} = x_n + \sin x_n$ với mọi $n \in \mathbb{N}$. Chứng minh rằng dãy $\{x_n\}$ có giới hạn hữu hạn khi $n \to \infty$. Hãy tính giới hạn đó theo $a$.

### Ngày thi thứ hai (13/3/2001)

**Bài 4.** Cho dãy số $\{x_n\}$, $n \in \mathbb{N}^*$, được xác định như sau:
$$x_1 = \frac{2}{3} \quad \text{và} \quad x_{n+1} = \frac{x_n}{2(2n + 1)x_n + 1} \quad \text{với mọi } n \in \mathbb{N}^*.$$
Hãy tính tổng của $2001$ số hạng đầu tiên của dãy $\{x_n\}$.

**Bài 5.** Xét các số thực dương $x, y, z$ thỏa mãn hệ điều kiện sau:
$$\begin{cases} \dfrac{2}{5} \le z \le \min\{x, y\} & (1) \\ xz \ge \dfrac{4}{15} & (2) \\ yz \ge \dfrac{1}{5}. & (3) \end{cases}$$
Hãy tìm giá trị lớn nhất của biểu thức: $P(x, y, z) = \dfrac{1}{x} + \dfrac{2}{y} + \dfrac{3}{z}$.

**Bài 6.** Cho bảng ô vuông kích thước $2000 \times 2001$ (bảng gồm $2000$ hàng và $2001$ cột). Hãy tìm số nguyên dương $k$ lớn nhất sao cho ta có thể tô màu $k$ ô vuông con của bảng thỏa mãn điều kiện: hai ô vuông con nào được tô màu cũng không có đỉnh chung.

## Đáp án

**Bài 1.** Điều kiện có nghĩa: $\min\{7x, 2x\} \ge -y$. Đặt $\sqrt{7x + y} = a$ và $\sqrt{2x + y} = b$, ta có hệ:
$$\begin{cases} a + b = 5 & (1) \\ b + x - y = 2. & (2) \end{cases}$$
Nhận thấy $a^2 - b^2 = 5x$. Kết hợp với $(1)$ suy ra $b = \dfrac{5 - x}{2}$. Thế vào $(2)$ được $\dfrac{5 - x}{2} + x - y = 2 \iff x = 2y - 1$ (3). Thế $(3)$ vào $(2)$ ta có:
$$\sqrt{5y - 2} + y - 1 = 2 \iff \sqrt{5y - 2} = 3 - y \iff (y \le 3 \text{ và } y^2 - 11y + 11 = 0) \iff y = \frac{11 - \sqrt{77}}{2}.$$
Thế vào $(3)$ được $x = 10 - \sqrt{77}$. Thử lại thỏa mãn. Vậy hệ có nghiệm duy nhất $x = 10 - \sqrt{77}$, $y = \dfrac{11 - \sqrt{77}}{2}$.

**Bài 2.** Gọi $R_1, R_2$ là bán kính của $(O_1), (O_2)$.
- *Trường hợp 1:* $R_1 = R_2$. Khi đó $Q_1 \equiv O_1$ và $Q_2 \equiv O_2$, dẫn tới $\angle M_1 BA = \angle M_2 BA = 90^\circ$, nên $M_1, B, M_2$ thẳng hàng.
- *Trường hợp 2:* $R_1 \ne R_2$, giả sử $R_1 > R_2$. Khi đó $Q_1$ nằm trong đoạn $O_1 O_2$ và $Q_2$ nằm trên tia đối của tia $O_2 O_1$, dẫn tới:
$$\angle M_1 BA + \angle M_2 BA = 180^\circ - \frac{1}{2}\angle M_1 O_1 A + \frac{1}{2}\angle M_2 O_2 A. \qquad (4)$$
Gọi $S = P_1 P_2 \cap O_1 O_2$. $S$ là tâm phép vị tự $V_S$ biến $(O_1)$ thành $(O_2)$. Gọi $A_1$ là giao điểm thứ hai của $SA$ và $(O_1)$. Ta có $V_S: A_1 \to A, O_1 \to O_2, Q_1 \to Q_2$ nên $\angle O_1 A_1 Q_1 = \angle O_2 A Q_2$ (5). Dễ thấy $SO_1 \cdot SQ_1 = SA \cdot SA_1 = SP_1^2$, nên $A, Q_1, O_1, A_1$ đồng viên $\implies \angle O_1 A_1 Q_1 = \angle O_1 A Q_1$. Kết hợp với $(5)$ suy ra $\angle O_1 A Q_1 = \angle O_2 A Q_2$, do đó $\angle M_1 O_1 A = \angle M_2 O_2 A$ (6). Từ $(4)$ và $(6)$ suy ra $\angle M_1 BA + \angle M_2 BA = 180^\circ$, nên $M_1, B, M_2$ thẳng hàng (đpcm).

**Bài 3.**
- *Trường hợp 1:* $a = k\pi$ ($k \in \mathbb{Z}$). Khi đó $x_n = a\;\forall n \in \mathbb{N} \implies \lim x_n = a$ (7).
- *Trường hợp 2:* $a \ne k\pi$. Xét $f(x) = x + \sin x$: $f'(x) = 1 + \cos x \ge 0\;\forall x \in \mathbb{R}$, nên $f$ đồng biến trên $\mathbb{R}$ và $\{x_n\}$ đơn điệu.
  - i) $a \in (2k\pi; (2k + 1)\pi)$: $\sin a > 0 \implies x_0 < x_1$, dãy tăng; quy nạp $x_n \in (2k\pi; (2k + 1)\pi)\;\forall n$. Dãy tăng và bị chặn trên nên hội tụ về $b = (2k + 1)\pi$ (vì $\sin b = 0$).
  - ii) $a \in ((2k - 1)\pi; 2k\pi)$: $\sin a < 0 \implies x_0 > x_1$, dãy giảm và bị chặn dưới bởi $(2k - 1)\pi$, hội tụ về $b = (2k - 1)\pi$.

Tóm lại với mọi $a \in \mathbb{R}$, dãy hội tụ và $\lim_{n \to \infty} x_n = \left(2\lfloor a / 2\pi \rfloor + \operatorname{sign}(\{a / 2\pi\})\right)\pi$.

**Bài 4.** Dễ thấy $x_n > 0\;\forall n \in \mathbb{N}^*$. Đặt $u_n = \dfrac{2}{x_n}$. Từ công thức đề bài có $u_1 = 3$ và $u_{n+1} = 4(2n + 1) + u_n\;\forall n \in \mathbb{N}^*$. Suy ra $u_n = (2n - 1)(2n + 1)\;\forall n \in \mathbb{N}^*$. Do đó:
$$x_n = \frac{2}{u_n} = \frac{2}{(2n - 1)(2n + 1)} = \frac{1}{2n - 1} - \frac{1}{2n + 1}.$$
Vì vậy $x_1 + x_2 + \dots + x_{2001} = 1 - \dfrac{1}{4003} = \dfrac{4002}{4003}$.

**Bài 5.** Từ điều kiện $(1)$ có $x \ge z \ge \dfrac{2}{5}$ (12). Từ $(2)$ suy ra $\dfrac{1}{xz} \le \dfrac{15}{4} \implies \dfrac{1}{\sqrt{x}} \le \dfrac{\sqrt{15}}{2}\sqrt{z}$ (13). Từ $(12), (13)$ và BĐT Côsi:
$$\frac{1}{x} + \frac{1}{z} = \frac{2}{x} + \frac{1}{z}\left(1 - \frac{z}{x}\right) \le \frac{2}{\sqrt{x}}\cdot\frac{\sqrt{15}}{2}\sqrt{z} + \frac{5}{2}\left(1 - \frac{z}{x}\right) \le \frac{3}{2} + \frac{5z}{2x} + \frac{5}{2}\left(1 - \frac{z}{x}\right) = 4. \qquad (15)$$
Tương tự, từ $(1)$ và $(3)$ chứng minh được $\dfrac{1}{y} + \dfrac{1}{z} \le \dfrac{9}{2}$ (16). Từ $(15)$ và $(16)$ suy ra:
$$P(x, y, z) = \frac{1}{x} + \frac{2}{y} + \frac{3}{z} = \left(\frac{1}{x} + \frac{1}{z}\right) + 2\left(\frac{1}{y} + \frac{1}{z}\right) \le 4 + 9 = 13.$$
Đẳng thức xảy ra tại $x = \dfrac{2}{3}, y = \dfrac{1}{2}, z = \dfrac{2}{5}$ (thỏa mãn). Vậy $\max P(x, y, z) = 13$.

**Bài 6.** Kí hiệu $(i, j)$ là ô ở hàng $i$ (từ trên xuống), cột $j$ (từ trái sang phải), và $k(T)$ là số ô tô màu ở cách tô $T$. Với cách tô $T$ thỏa mãn đề bài, nếu ô $(i, j)$ được tô màu ($1 \le i \le 1999$) thì ô $(i + 1, j)$ và hai ô kề nó trong cùng hàng đều không được tô màu. Do đó ta có thể biến đổi $T$ thành $T'$ bằng cách xóa màu mọi ô $(i, j)$ có $i \equiv 1 \pmod{2}$ và đồng thời tô màu ô $(i + 1, j)$: ta vẫn được cách tô hợp lệ $T'$ với $k(T') = k(T)$ mà mọi hàng lẻ $2i - 1$ đều không có ô nào được tô màu.

Trong mỗi hàng chẵn $2i$ ($i = 1, \dots, 1000$) có tối đa $1001$ ô không có đỉnh chung được tô màu, nên $k(T) = k(T') \le 1001 \cdot 10^3$. Đẳng thức đạt được khi tô tất cả các ô $(2i, 2j - 1)$ với $i = 1, \dots, 10^3$ và $j = 1, \dots, 1001$. Vậy số nguyên dương $k$ lớn nhất cần tìm là $k = 1001 \cdot 10^3 = 1\,001\,000$.
