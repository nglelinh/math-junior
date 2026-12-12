---
layout: thtt_article
title: "Nhiều cách giải cho một bài toán — Bài toán 8 (IMO 1984) & Bài toán 10"
slug: 13-nhieu-cach-giai-cho-mot-bai-toan
section: "Nhiều cách giải cho một bài toán"
author: "Nguyễn Trọng Thọ, Lê Thị Hồng Hà, Lê Mai, Thái Nhật Phượng"
issue: 487
month: "01"
year: 2018
magazine_pages: "43–44"
pages: [45, 46]
lang: vi
permalink: /thtt/487/13-nhieu-cach-giai-cho-mot-bai-toan/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/487/photos/header-nhieu-cach-giai.webp' | relative_url }}" alt="Chuyên mục Nhiều cách giải cho một bài toán">
</figure>

## Bài toán 8 (IMO 1984)

*Cho $a, b, c$ là các số không âm thỏa mãn $a + b + c = 1$. Chứng minh rằng:*

$$0 \le ab + bc + ca - 2abc \le \frac{7}{27}.$$

### Cách giải 1
Từ giả thiết ta có $a, b, c \in [0; 1]$

$$\Rightarrow ab + bc + ca - 2abc \ge 3\sqrt[3]{ab \cdot bc \cdot ca} - 2abc.$$

Rõ ràng $0 \le abc \le 1$ nên $\sqrt[3]{(abc)^2} \ge abc$. Suy ra:

$$ab + bc + ca - 2abc \ge 3abc - 2abc = abc \ge 0. \qquad (1)$$

Đẳng thức xảy ra khi $(a; b; c) = (0; 0; 1)$ và các bộ hoán vị của nó.

Ta có: $f(bc) = ab + bc + ca - 2abc = a(b + c) + bc(1 - 2a) = a(1 - a) + (1 - 2a)bc$ với $0 \le bc \le \left(\dfrac{b+c}{2}\right)^2 = \left(\dfrac{1-a}{2}\right)^2$. Vì đồ thị hàm số $y = f(bc)$ là một đoạn thẳng với $0 \le bc \le \left(\dfrac{1-a}{2}\right)^2$ mà

$$f(0) = a(1 - a) \le \left(\frac{a + 1 - a}{2}\right)^2 = \frac{1}{4} < \frac{7}{27}$$

và

$$f\left(\left(\frac{1-a}{2}\right)^2\right) = \frac{7}{27} - \frac{1}{4}\left(2a + \frac{1}{3}\right)\left(a - \frac{1}{3}\right)^2 \le \frac{7}{27}.$$

Do đó: $f(bc) \le \dfrac{7}{27}$. Đẳng thức xảy ra khi và chỉ khi $a = b = c = \dfrac{1}{3}$. $\qquad (2)$

Từ $(1)$ và $(2) \Rightarrow 0 \le ab + bc + ca - 2abc \le \dfrac{7}{27}$.

### Cách giải 2
Ta sẽ chứng minh:

$$ab + bc + ca - 2abc \le \frac{7}{27}.$$

Không mất tính tổng quát giả sử $a \ge b \ge c \Rightarrow 0 \le c \le \dfrac{1}{3}$. Khi đó: $M = ab + bc + ca - 2abc$ hay $M = ab(1 - 2c) + c(1 - c)$ (do $a + b + c = 1$)

$$\Rightarrow M \le \left(\frac{a+b}{2}\right)^2(1 - 2c) + c(1 - c)$$

$$\Rightarrow M \le \left(\frac{1-c}{2}\right)^2(1 - 2c) + c(1 - c)$$

$$\Rightarrow M \le -\frac{1}{2}c^3 + \frac{1}{4}c^2 + \frac{1}{4} = f(c).$$

Ta có: $f'(c) = -\dfrac{c}{2}(3c - 1) = 0 \Leftrightarrow \left[\begin{array}{l} c = 0 \\ c = \dfrac{1}{3}. \end{array}\right.$

| $c$ | $0$ | | $\dfrac{1}{3}$ |
| :---: | :---: | :---: | :---: |
| $f'(c)$ | $0$ | $+$ | $0$ |
| $f(c)$ | $\dfrac{1}{4}$ | $\nearrow$ | $\dfrac{7}{27}$ |

Dựa vào bảng biến thiên ta suy ra $M \le \dfrac{7}{27}$. Đẳng thức xảy ra khi $a = b = c = \dfrac{1}{3}$.

### Cách giải 3
Trước hết ta chứng minh BĐT sau:

$$(x + y - z)(y + z - x)(z + x - y) \le xyz \qquad (3)$$

với $x, y, z$ là các số không âm. Thật vậy:
- Nếu có một thừa số trong tích ở vế trái âm thì BĐT $(3)$ đúng.
- Nếu có hai thừa số nào đó trong tích ở vế trái âm, chẳng hạn:

$$\begin{cases} x + y - z < 0 \\ x + z - y < 0 \end{cases} \Rightarrow 2x < 0 \Rightarrow x < 0 \text{ (vô lí)}.$$

- Nếu cả ba thừa số ở vế trái đều dương thì áp dụng BĐT Cauchy ta có:

$$(m + n)(n + p)(p + m) \ge 8mnp, \text{ với } m, n, p > 0.$$

Đặt $m = x + y - z;\; n = y + z - x;\; p = z + x - y$ ta suy ra ngay bất đẳng thức $(3)$.

Áp dụng BĐT $(3)$ ta có:

$$\begin{aligned}
(b + c - a)(a + c - b)(a + b - c) &\le abc \\
\Leftrightarrow (1 - 2a)(1 - 2b)(1 - 2c) &\le abc \\
\Leftrightarrow 1 - 2(a + b + c) + 4(ab + bc + ca) - 8abc &\le abc \\
\Leftrightarrow ab + bc + ca - 2abc &\le \frac{1}{4}(1 + abc) \le \frac{1}{4}\left[1 + \left(\frac{a + b + c}{3}\right)^3\right] = \frac{7}{27}.
\end{aligned}$$

*Nguyễn Trọng Thọ (GV THCS Nguyễn Trãi, Nghi Xuân, Hà Tĩnh)*
*Lê Thị Hồng Hà (Trường THPT chuyên Đại học Vinh, Nghệ An)*

**Nhận xét.** Hai bạn *Vũ Thúy An*, 10 Toán 1, THPT chuyên Lê Hồng Phong, **Nam Định** và *Bùi Sang Minh*, 11A1, THPT Đông Thụy Anh, **Thái Bình** cũng đã đưa ra $3$ cách giải tương tự như $3$ cách giải trên của hai tác giả *Nguyễn Trọng Thọ*, *Lê Thị Hồng Hà*. Ngoài ra, hai bạn *Bùi Thị Thu Trang*, *Nguyễn Thị Hương Giang*, 10 Toán 1, THPT chuyên Hưng Yên, **Hưng Yên** cũng đóng góp một lời giải giống cách $3$ trên. Xin hoan nghênh tất cả các bạn.

*Lê Mai (Hà Nội)*

## Bài toán 10

*Mời các bạn gửi lời giải Bài toán 10 sau đây về Tòa soạn TH&TT trước ngày 28.2.2018.*

**Bài toán 10.** *Cho tam giác $ABC$ nội tiếp đường tròn $(O)$. Các tia phân giác trong của các góc $\widehat{A}, \widehat{B}, \widehat{C}$ cắt $(O)$ lần lượt tại $D, E, F$ ($D \neq A, E \neq B, F \neq C$). Chứng minh rằng:*

$$AD + BE + CF > AB + BC + CA.$$

*Thái Nhật Phượng (GV THCS Nguyễn Văn Trỗi, Cam Nghĩa, Cam Ranh, Khánh Hòa)*
