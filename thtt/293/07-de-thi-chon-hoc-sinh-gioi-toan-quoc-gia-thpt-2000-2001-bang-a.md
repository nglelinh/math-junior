---
layout: thtt_article
title: "Đề thi chọn học sinh giỏi Toán quốc gia THPT năm học 2000–2001 – Bảng A"
slug: "07-de-thi-chon-hoc-sinh-gioi-toan-quoc-gia-thpt-2000-2001-bang-a"
section: "Các kì thi toán"
author: "Nguyễn Khắc Minh (Vụ Trung học Phổ thông)"
issue: 293
month: "11"
year: 2001
magazine_pages: "10–11, 22"
pages: "10–11, 22"
lang: vi
permalink: /thtt/293/07-de-thi-chon-hoc-sinh-gioi-toan-quoc-gia-thpt-2000-2001-bang-a/
---

## Đề thi

### Ngày thi thứ nhất (12/3/2001)

**Bài 1.** Trong mặt phẳng cho hai đường tròn $(O_1), (O_2)$ cắt nhau tại hai điểm $A, B$ và $P_1P_2$ là một tiếp tuyến chung của hai đường tròn đó ($P_1 \in (O_1), P_2 \in (O_2)$). Gọi $M_1$ và $M_2$ tương ứng là hình chiếu vuông góc của $P_1$ và $P_2$ trên đường thẳng $O_1O_2$. Đường thẳng $AM_1$ cắt $(O_1)$ tại điểm thứ hai $N_1$, đường thẳng $AM_2$ cắt $(O_2)$ tại điểm thứ hai $N_2$. Hãy chứng minh ba điểm $N_1, B, N_2$ thẳng hàng.
*($(O)$ kí hiệu đường tròn tâm $O$).*

**Bài 2.** Cho số nguyên dương $n$ và cho hai số nguyên nguyên tố cùng nhau $a, b$ lớn hơn $1$. Giả sử $p, q$ là hai ước lẻ lớn hơn $1$ của $a^{6^n} + b^{6^n}$. Hãy tìm số dư trong phép chia $p^{6^n} + q^{6^n}$ cho $6 \cdot (12)^n$.

**Bài 3.** Với mỗi cặp số thực $(a, b)$, xét dãy số $\{x_n\}, n \in \mathbb{N}$, được xác định bởi:
$$x_0 = a \quad \text{và} \quad x_{n+1} = x_n + b \sin x_n \quad \text{với mọi } n \in \mathbb{N}.$$
1) Cho $b = 1$. Chứng minh rằng với mọi số thực $a$, dãy $\{x_n\}$ có giới hạn hữu hạn khi $n \to \infty$. Hãy tính giới hạn đó theo $a$.
2) Chứng minh rằng với mỗi số thực $b > 2$ cho trước, tồn tại số thực $a$ sao cho dãy $\{x_n\}$ tương ứng không có giới hạn hữu hạn khi $n \to \infty$.
*($\mathbb{N}$ là tập hợp các số tự nhiên).*

### Ngày thi thứ hai (13/3/2001)

**Bài 4.** Xét các số thực dương $x, y, z$ thỏa mãn hệ điều kiện sau:
$$\begin{cases}
\dfrac{1}{\sqrt{2}} \le z < \min\{x\sqrt{2},\; y\sqrt{3}\} \\
x + z\sqrt{3} \ge \sqrt{6} \\
y\sqrt{3} + z\sqrt{10} \ge 2\sqrt{5}
\end{cases}$$
Hãy tìm giá trị lớn nhất của biểu thức:
$$P(x, y, z) = \frac{1}{x^2} + \frac{2}{y^2} + \frac{3}{z^2}.$$

**Bài 5.** Cho hàm số $g(x) = \dfrac{2x}{1 + x^2}$. Hãy tìm tất cả các hàm số $f(x)$ xác định, liên tục trên khoảng $(-1; 1)$ và thỏa mãn hệ thức:
$$(1 - x^2)f(g(x)) = (1 + x^2)^2 f(x) \quad \text{với mọi } x \in (-1; 1).$$

**Bài 6.** Cho số nguyên $n \ge 1$. Xét hoán vị $(a_1, a_2, \dots, a_{2n})$ của $2n$ số nguyên dương đầu tiên sao cho các số $|a_{i+1} - a_i|$, $i = 1, 2, \dots, 2n-1$, đôi một khác nhau. Chứng minh rằng $a_1 - a_{2n} = n$ khi và chỉ khi $1 \le a_{2k} \le n$ với mọi $k = 1, 2, \dots, n$.

## Đáp án

**Bài 1.** Xem Lời giải Bài 2 Bảng B *(T/c TH & TT số 292, tháng 10/2001)*.

**Bài 2.** Ta có các nhận xét sau:

- **Nhận xét 1:** *Nếu $d$ là ước nguyên tố lẻ của $a^{6^n} + b^{6^n}$ thì $d \equiv 1 \pmod{2^{n+1}}$.*

  *Chứng minh:* Đặt $a^{6^n} + b^{6^n} = kd$, $k \in \mathbb{N}^*$. Viết $d$ dưới dạng $d = 2^m \cdot v + 1$, trong đó $m \in \mathbb{N}^*$ và $v$ là số nguyên dương lẻ. Giả sử $m \le n$.
  Vì $(a, b) = 1$ nên $(a, d) = (b, d) = 1$. Do đó, theo định lí Phecma nhỏ ta có:
  $$\left(a^{3^n \cdot 2^{n-m}}\right)^{d-1} \equiv \left(b^{3^n \cdot 2^{n-m}}\right)^{d-1} \equiv 1 \pmod{d}$$
  hay
  $$\left(a^{6^n}\right)^v \equiv \left(b^{6^n}\right)^v \equiv 1 \pmod{d}. \qquad (1)$$
  Mặt khác:
  $$\left(a^{6^n}\right)^v = \left(kd - b^{6^n}\right)^v = td - \left(b^{6^n}\right)^v \equiv -\left(b^{6^n}\right)^v \pmod{d}.$$
  Kết hợp với (1) suy ra: $\left(b^{6^n}\right)^v \equiv -\left(b^{6^n}\right)^v \equiv 1 \pmod{d}$. Mâu thuẫn nhận được cho thấy điều giả sử ban đầu là sai, nghĩa là ta phải có $m \ge n + 1$. Từ đó suy ra $d \equiv 1 \pmod{2^{n+1}}$.

- **Nhận xét 2:** *Nếu $x \equiv 1 \pmod{c^k}$ thì $x^{c^m} \equiv 1 \pmod{c^{m+k}}$.*

  *Chứng minh:* Từ giả thiết suy ra $x = t \cdot c^k + 1$. Do đó:
  $$x^{c^m} = (t \cdot c^k + 1)^{c^m} = s \cdot c^{m+k} + 1 \equiv 1 \pmod{c^{m+k}}.$$

Trở lại bài toán. Vì $p, q$ là các ước lẻ của $a^{6^n} + b^{6^n}$ nên từ Nhận xét 1 suy ra $p^{3^n} \equiv q^{3^n} \equiv 1 \pmod{2^{n+1}}$. Do đó, theo Nhận xét 2, ta có:
$$p^{6^n} \equiv q^{6^n} \equiv 1 \pmod{2^{n+1}}. \qquad (2)$$
Vì $(a, b) = 1$ nên $a^{6^n} + b^{6^n} \not\equiv 0 \pmod{3}$. Dẫn tới $(p, 3) = (q, 3) = 1$. Suy ra $p^{2^n} \equiv q^{2^n} \equiv 1 \pmod{3}$. Do đó, theo Nhận xét 2, ta có:
$$p^{6^n} \equiv q^{6^n} \equiv 1 \pmod{3^{n+1}}. \qquad (3)$$
Từ (2) và (3), do $(2, 3) = 1$, ta được $p^{6^n} \equiv q^{6^n} \equiv 1 \pmod{6 \cdot (12)^n}$. Vì vậy:
$$p^{6^n} + q^{6^n} \equiv 2 \pmod{6 \cdot (12)^n}.$$

**Bài 3.**
1) Xem lời giải Bài 3 Bảng B *(T/c TH & TT số 292, tháng 10/2001)*.
2) Xét hàm số $g(x) = \dfrac{\sin x}{x}$. Ta có: $g(x)$ liên tục trên $(0; \pi]$, $g(\pi) = 0$ và $\lim_{x \to 0} g(x) = 1$. Vì vậy, từ $0 < 2/b < 1$ (do $b > 2$) suy ra $\exists a_0 \in (0; \pi)$ sao cho $2a_0 = b \sin a_0$.

Chọn $a = \pi - a_0$. Dễ thấy, dãy $\{x_n\}$ tương ứng là dãy tuần hoàn chu kỳ $2$; và vì thế nó không có giới hạn hữu hạn khi $n \to \infty$.

**Bài 4.** Từ điều kiện thứ nhất của đề bài suy ra:
$$\sqrt{2} \ge \frac{1}{z} > \frac{\sqrt{2}}{x} \implies \frac{1}{z^2} \le 2 \quad \text{và} \quad \frac{z^2}{x^2} < \frac{1}{2}.$$
Từ điều kiện thứ 2 của đề bài suy ra:
$$x^2 + 3z^2 \ge 3 \implies \frac{2}{3} + \frac{2z^2}{x^2} \ge \frac{2}{x^2}.$$
Do đó:
$$\frac{1}{x^2} + \frac{1}{z^2} = \frac{2}{x^2} + \frac{1}{z^2} - \frac{1}{x^2} \le \frac{2}{3} + \frac{2z^2}{x^2} + \frac{1}{z^2}\left(1 - \frac{z^2}{x^2}\right) \le \frac{2}{3} + \frac{2z^2}{x^2} + 2\left(1 - \frac{z^2}{x^2}\right) = \frac{8}{3}. \qquad (4)$$
Bằng cách tương tự, từ điều kiện thứ 1 và thứ 3 của đề bài ta chứng minh được:
$$\frac{1}{y^2} + \frac{1}{z^2} \le \frac{13}{5}. \qquad (5)$$
Từ (4) và (5) suy ra:
$$P(x, y, z) = \frac{1}{x^2} + \frac{1}{z^2} + 2\left(\frac{1}{y^2} + \frac{1}{z^2}\right) \le \frac{8}{3} + \frac{26}{5} = \frac{118}{15}.$$
Hơn nữa, từ các chứng minh trên dễ thấy:
$$P(x, y, z) = \frac{118}{15} \iff x = \frac{\sqrt{3}}{\sqrt{2}};\; y = \frac{\sqrt{5}}{\sqrt{3}} \text{ và } z = \frac{1}{\sqrt{2}}.$$
Dễ thấy các giá trị $x, y, z$ nêu trên thỏa mãn tất cả các điều kiện của đề bài. Vì vậy:
$$\max P(x, y, z) = \frac{118}{15}, \quad \text{đạt được khi và chỉ khi } x = \frac{\sqrt{3}}{\sqrt{2}};\; y = \frac{\sqrt{5}}{\sqrt{3}} \text{ và } z = \frac{1}{\sqrt{2}}.$$

**Bài 5.** Viết lại hệ thức của đề bài dưới dạng:
$$\frac{(1 - x^2)^2}{(1 + x^2)^2} f(g(x)) = (1 - x^2)f(x) \quad \forall x \in (-1; 1). \qquad (6)$$
Đặt $\varphi(x) = (1 - x^2)f(x)$, $x \in (-1; 1)$. Khi đó, $f(x)$ liên tục trên $(-1; 1)$ và thỏa mãn (6) khi và chỉ khi $\varphi(x)$ liên tục trên $(-1; 1)$ và thỏa mãn hệ thức:
$$\varphi(g(x)) = \varphi(x) \quad \forall x \in (-1; 1). \qquad (7)$$
Dễ thấy $u(x) = \dfrac{1 - x}{1 + x}$, $x \in (0; +\infty)$, là một song ánh từ $(0; +\infty)$ đến $(-1; 1)$. Do vậy có thể viết lại (7) dưới dạng $\varphi\left(g\left(\dfrac{1-x}{1+x}\right)\right) = \varphi\left(\dfrac{1-x}{1+x}\right)$ $\forall x \in (0; +\infty)$, hay:
$$\varphi\left(\frac{1 - x^2}{1 + x^2}\right) = \varphi\left(\frac{1 - x}{1 + x}\right) \quad \forall x \in (0; +\infty). \qquad (8)$$
Xét hàm số $h(x) = \varphi\left(\dfrac{1 - x}{1 + x}\right)$, $x \in (0; +\infty)$. Khi đó, $\varphi(x)$ liên tục trên $(-1; 1)$ và thỏa mãn (8) khi và chỉ khi $h(x)$ liên tục trên $(0; +\infty)$ và thỏa mãn hệ thức:
$$h(x^2) = h(x) \quad \forall x \in (0; +\infty). \qquad (9)$$
Từ (9), bằng phương pháp qui nạp theo $n \in \mathbb{N}$, dễ dàng chứng minh được:
$$h(x) = h\left(\sqrt[2^n]{x}\right) \quad \forall x \in (0; +\infty),\; \forall n \in \mathbb{N}.$$
Từ đó, do $\lim_{n \to +\infty} \sqrt[2^n]{x} = 1$ và do $h(x)$ liên tục trên $(0; +\infty)$, suy ra $h(x) = h(1)$ $\forall x \in (0; +\infty)$. Dẫn tới $\varphi(x) \equiv \text{const}$ $\forall x \in (-1; 1)$. Vì vậy:
$$f(x) = \frac{a}{1 - x^2} \quad \forall x \in (-1; 1),$$
trong đó $a \in \mathbb{R}$ tùy ý.

Dễ thấy các hàm số $f(x)$ xác định ở trên thỏa mãn tất cả các yêu cầu của đề bài, và vì thế chúng là tất cả các hàm số cần tìm.

**Bài 6.**
a) *Điều kiện đủ.* Vì $1 \le a_{2k} \le n$ $\forall k = 1, 2, \dots, n$ nên:
$$\begin{aligned}
T &= \sum_{i=1}^{2n-1} |a_{i+1} - a_i| = a_1 - a_2 + a_3 - a_2 + \dots + a_{2n-1} - a_{2n} \\
&= 2(a_1 + a_3 + \dots + a_{2n-1}) - 2(a_2 + a_4 + \dots + a_{2n}) + a_{2n} - a_1 \\
&= 2[(n+1) + (n+2) + \dots + 2n] - 2(1 + 2 + \dots + n) + a_{2n} - a_1 \\
&= 2n^2 + a_{2n} - a_1. \qquad (10)
\end{aligned}$$
Mặt khác, dễ thấy $1 \le |a_{i+1} - a_i| \le 2n - 1$ ($\forall i = 1, 2, \dots, 2n-1$) và do $|a_{i+1} - a_i|$ đôi một khác nhau nên:
$$T = 1 + 2 + \dots + (2n-1) = 2n^2 - n. \qquad (11)$$
Từ (10) và (11) ta được $a_1 - a_{2n} = n$ (đpcm).

b) *Điều kiện cần.* Từ các giả thiết ta có:
$$T_0 = \sum_{i=1}^{2n-1} |a_{i+1} - a_i| + a_1 - a_{2n} = n(2n - 1) + n = 2n^2. \qquad (12)$$
Mặt khác, sau khi khai triển dấu giá trị tuyệt đối ở các số hạng của $T_0$ ta có thể viết $T_0$ dưới dạng $T_0 = \sum_{i=1}^{2n} \delta_i a_i$, trong đó $\delta_i \in \{-2, 0, 2\}$ $\forall i = 1, 2, \dots, 2n$.

Dễ thấy dãy $\delta_1, \delta_2, \dots, \delta_{2n}$ có các tính chất sau:
i) $\delta_1 + \delta_2 + \dots + \delta_{2n} = 0$;
ii) Nếu trong dãy $\delta_1, \delta_2, \dots, \delta_{2n}$ ta xóa đi tất cả các số $0$ và đồng thời giữ nguyên vị trí của các số khác $0$ thì sẽ nhận được một dãy mà ở đó các số $-2$ và $2$ nằm xen kẽ nhau.

Kí hiệu $b_1, b_2, \dots, b_n$ (tương ứng $t_1, t_2, \dots, t_n$) lần lượt, theo thứ tự xuất hiện trong hoán vị $(a_1, a_2, \dots, a_{2n})$, là các số không vượt quá $n$ (tương ứng, vượt quá $n$) trong hoán vị ấy. Từ i) ta được:
$$T_0 = \sum_{i=1}^{2n} \delta_i(a_i - n) \le 2\sum_{i=1}^n (t_i - n) - 2\sum_{i=1}^n (b_i - n) = 2\sum_{i=1}^n t_i - 2\sum_{i=1}^n b_i = 2n^2 = T_0 \quad (\text{theo (12)}).$$
Từ đó suy ra ta phải có $\delta_i = 2$ với mọi $i$ mà $a_i > n$ và đồng thời $\delta_i = -2$ với mọi $i$ mà $a_i \le n$ $(*)$.

Do $a_1 - a_{2n} = n$ nên $a_{2n} \le n$. Suy ra $\delta_{2n} = -2$. Vì thế, theo ii), ta có $\delta_{2k} = -2$ $\forall k = 1, 2, \dots, n$. Do vậy, theo $(*)$, ta phải có:
$$1 \le a_{2k} \le n \quad \forall k = 1, 2, \dots, n \quad (\text{đpcm}).$$
