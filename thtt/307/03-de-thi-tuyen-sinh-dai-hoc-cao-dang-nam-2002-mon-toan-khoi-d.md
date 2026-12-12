---
layout: thtt_article
title: "Đề thi tuyển sinh Đại học, Cao đẳng năm 2002 — Môn Toán – Khối D"
slug: "03-de-thi-tuyen-sinh-dai-hoc-cao-dang-nam-2002-mon-toan-khoi-d"
section: "Các kì thi toán"
author: "Đặng Thanh Hải (GV Học viện Phòng không Không quân Sơn Tây)"
issue: 307
month: "01"
year: 2003
magazine_pages: "3–5"
pages: "3–5"
lang: vi
permalink: /thtt/307/03-de-thi-tuyen-sinh-dai-hoc-cao-dang-nam-2002-mon-toan-khoi-d/
---

*(Thời gian làm bài: 180 phút)*

## Đề thi

**Câu I.** Cho hàm số:
$$y = \frac{(2m - 1)x - m^2}{x - 1} \qquad (1)$$
($m$ là tham số).

1) Khảo sát sự biến thiên và vẽ đồ thị $(C)$ của hàm số $(1)$ ứng với $m = -1$.
2) Tính diện tích hình phẳng giới hạn bởi đường cong $(C)$ và hai trục tọa độ.
3) Tìm $m$ để đồ thị của hàm số $(1)$ tiếp xúc với đường thẳng $y = x$.

**Câu II.**
1) Giải bất phương trình:
$$(x^2 - 3x)\sqrt{2x^2 - 3x - 2} \ge 0.$$
2) Giải hệ phương trình:
$$\begin{cases} 2^{3x} = 5y^2 - 4y & (1) \\ \dfrac{4^x + 2^{x+1}}{2^x + 2} = y. & (2) \end{cases}$$

**Câu III.** Tìm $x$ thuộc đoạn $[0; 14]$ nghiệm đúng phương trình:
$$\cos 3x - 4\cos 2x + 3\cos x - 4 = 0. \qquad (*)$$

**Câu IV.**
1) Cho hình tứ diện $ABCD$ có cạnh $AD$ vuông góc với mặt phẳng $(ABC)$; $AC = AD = 4\text{cm}$; $AB = 3\text{cm}$; $BC = 5\text{cm}$. Tính khoảng cách từ điểm $A$ tới mặt phẳng $(BCD)$.
2) Trong không gian với hệ tọa độ Đêcac vuông góc $Oxyz$, cho mặt phẳng $(P): 2x - y + 2 = 0$ và đường thẳng $d_m$:
$$\begin{cases} (2m + 1)x + (1 - m)y + m - 1 = 0 \\ mx + (2m + 1)z + 4m + 2 = 0 \end{cases} \quad (m \text{ là tham số}).$$
Xác định $m$ để đường thẳng $d_m$ song song với mặt phẳng $(P)$.

**Câu V.** *(dành cho thí sinh thi đại học).*
1) Tìm số nguyên dương $n$ sao cho:
$$C_n^0 + 2C_n^1 + 4C_n^2 + \dots + 2^n C_n^n = 243.$$
2) Trong mặt phẳng với hệ tọa độ Đêcac vuông góc $Oxy$, cho elip $(E)$ có phương trình $\dfrac{x^2}{16} + \dfrac{y^2}{9} = 1$. Xét điểm $M$ chuyển động trên tia $Ox$ và điểm $N$ chuyển động trên tia $Oy$ sao cho đường thẳng $MN$ luôn tiếp xúc với $(E)$. Xác định tọa độ của $M, N$ để đoạn $MN$ có độ dài nhỏ nhất. Tính giá trị nhỏ nhất đó.

## Hướng dẫn giải

**Câu I.**
1) Khi $m = -1 \implies y = \dfrac{-3x - 1}{x - 1}$. Đồ thị như hình vẽ. *(Các bạn tự giải).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/307/figures/khoi-d-do-thi.svg' | relative_url }}" alt="Đồ thị hàm số y = (-3x - 1)/(x - 1)">
  <figcaption>Đồ thị hàm số $y = \dfrac{-3x - 1}{x - 1}$ (Câu I.1)</figcaption>
</figure>

2) Gọi $S$ là diện tích hình phẳng phải tìm:
$$S = \int_{-1/3}^{0} \left(\frac{-3x - 1}{x - 1}\right) dx = \int_{-1/3}^{0} \left[-3 - \frac{4}{x - 1}\right] dx = 4\ln\frac{4}{3} - 1 \text{ (đvdt)}.$$

3) Đồ thị hàm số $(1)$ tiếp xúc với đường thẳng $y = x \iff$ hệ PT sau có nghiệm:
$$\begin{cases} \dfrac{(2m - 1)x - m^2}{x - 1} = x & (2) \\ \dfrac{m^2 - 2m + 1}{(x - 1)^2} = 1 & (3) \end{cases} \iff \begin{cases} x \ne 1 \\ (x - m)^2 = 0 \\ (x - 1)^2 = (m - 1)^2 \end{cases} \iff x = m \ne 1.$$
Vậy mọi $m \ne 1$ là các giá trị cần tìm.

*Lưu ý:* Câu (3) có thể phát biểu dưới dạng: Chứng minh rằng đồ thị hàm số $y = \dfrac{(2m - 1)x - m^2}{x - 1}$ luôn tiếp xúc với một đường thẳng cố định với mọi $m \ne 1$.

*Bài luyện tập 1.* Chứng minh rằng đồ thị hàm số $y = \dfrac{(m - 1)x + m}{x - m}$ luôn tiếp xúc với một đường thẳng cố định với mọi $m \ne 0$.

**Câu II.**
1) Đk: $2x^2 - 3x - 2 \ge 0 \iff \left[\begin{array}{l} x \ge 2 \\ x \le -1/2. \end{array}\right.$

Khi đó BPT $\iff \left[\begin{array}{l} 2x^2 - 3x - 2 = 0 \\ \begin{cases} 2x^2 - 3x - 2 > 0 \\ x^2 - 3x \ge 0. \end{cases} \end{array}\right.$

Vậy BPT có nghiệm: $\left[\begin{array}{l} x = 2 \\ x \ge 3 \\ x \le -1/2. \end{array}\right.$

*Nhận xét.* Đây là bài toán cơ bản, không khó song nếu không cẩn thận trong biến đổi tương đương thì dẫn đến thiếu nghiệm $x = 2$. Chú ý phép biến đổi sau:
$$\begin{cases} a \cdot b \ge 0 \\ a \ge 0 \end{cases} \iff \left[\begin{array}{l} a = 0 \\ \begin{cases} a > 0 \\ b \ge 0. \end{cases} \end{array}\right.$$

*Bài luyện tập 2.* Giải bất phương trình: $(e^x - e)\sqrt{x^3 - 3x^2 + 2} \ge 0$.

2) Từ $(2)$ có $y = \dfrac{2^x(2^x + 2)}{2^x + 2} = 2^x > 0$. Thế vào $(1)$ được:
$$y^3 = 5y^2 - 4y \implies y(y^2 - 5y + 4) = 0 \implies y^2 - 5y + 4 = 0 \text{ (do } y > 0\text{)} \implies \left[\begin{array}{l} y = 1 \\ y = 4. \end{array}\right.$$
- Với $y = 1 \implies 2^x = 1 \implies x = 0$.
- Với $y = 4 \implies 2^x = 4 \implies x = 2$.

Vậy hệ PT có 2 nghiệm $(x, y)$ là $(0, 1), (2, 4)$.

**Câu III.** PT $(*)$:
$$\begin{aligned}
&\iff 4\cos^3 x - 3\cos x - 4(2\cos^2 x - 1) + 3\cos x - 4 = 0 \\
&\iff 4\cos^3 x - 8\cos^2 x = 0 \iff 4\cos^2 x(\cos x - 2) = 0 \\
&\iff \cos x = 0 \iff x = \frac{\pi}{2} + k\pi \quad (k \in \mathbb{Z}).
\end{aligned}$$
Từ $0 \le x \le 14$ có $0 \le \dfrac{\pi}{2} + k\pi \le 14 \iff -\dfrac{1}{2} \le k \le \dfrac{14}{\pi} - \dfrac{1}{2} < 4$.

Thay $k$ bởi $0, 1, 2, 3$ ta được nghiệm $x$ là $\dfrac{\pi}{2}, \dfrac{3\pi}{2}, \dfrac{5\pi}{2}, \dfrac{7\pi}{2}$.

**Câu IV.**
1) *Cách 1 (PP tọa độ).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/307/figures/khoi-d-tu-dien.svg' | relative_url }}" alt="Hình tứ diện ABCD và hệ tọa độ Axyz">
  <figcaption>Hình tứ diện $ABCD$ (Câu IV.1)</figcaption>
</figure>

- Từ giả thiết có $AB^2 + AC^2 = 25 = BC^2 \implies \triangle ABC$ vuông tại $A \implies$ góc tam diện đỉnh $A$ vuông. Chọn hệ tọa độ $Axyz$ với $A(0, 0, 0)$, $B(3, 0, 0)$, $C(0, 4, 0)$, $D(0, 0, 4) \implies \text{mp}(BCD)$ có phương trình:
$$\frac{x}{3} + \frac{y}{4} + \frac{z}{4} = 1 \quad \text{hay} \quad 4x + 3y + 3z - 12 = 0.$$
- Gọi $d$ là khoảng cách từ điểm $A$ đến $\text{mp}(BCD)$ thì
$$d = \frac{|-12|}{\sqrt{16 + 9 + 9}} = \frac{6}{17}\sqrt{34} \text{ (cm)}.$$

*Cách 2 (PP tổng hợp).* Trong $\text{mp}(BCD)$ hạ $DH \perp BC$, vì $DA \perp \text{mp}(ABC) \implies AH \perp BC$ (định lí 3 đường vuông góc).
$$AH = \frac{AB \cdot AC}{BC} = \frac{12}{5} \text{ (cm)}; \qquad DH = \sqrt{DA^2 + AH^2} = \frac{\sqrt{544}}{5} \text{ (cm)}$$
$$\implies \text{dt}(BCD) = \frac{1}{2} BC \cdot DH = 2\sqrt{34} \text{ (cm}^2\text{)} \implies V_{ABCD} = \frac{1}{3} d \cdot \text{dt}(BCD) = \frac{2}{3} d\sqrt{34} \text{ (cm}^3\text{)}. \quad (1)$$
Lại có $V_{ABCD} = \dfrac{1}{6} AD \cdot AB \cdot AC = 8 \text{ (cm}^3\text{)}. \quad (2)$

Từ $(1), (2) \implies \dfrac{2}{3} d\sqrt{34} = 8 \implies d = \dfrac{6}{17}\sqrt{34} \text{ (cm)}$.

2) Đường thẳng $d_m$ có vectơ chỉ phương:
$$\vec{u} = \left( \begin{vmatrix} 1-m & 0 \\ 0 & 2m+1 \end{vmatrix}, \begin{vmatrix} 0 & 2m+1 \\ 2m+1 & m \end{vmatrix}, \begin{vmatrix} 2m+1 & 1-m \\ m & 0 \end{vmatrix} \right)$$
$$\vec{u} = \left((1 - m)(2m + 1),\; -(2m + 1)^2,\; -m(1 - m)\right).$$
Mặt phẳng $(P)$ có vectơ pháp tuyến $\vec{n} = (2, -1, 0)$. Để $d_m \parallel \text{mp}(P)$ thì $\vec{u} \perp \vec{n}$:
$$\implies 2(1 - m)(2m + 1) + (2m + 1)^2 = 0 \implies (2m + 1)[2(1 - m) + 2m + 1] = 0 \implies 3(2m + 1) = 0 \implies m = -\frac{1}{2}.$$
Khi $m = -\dfrac{1}{2}$, $d_m$ có PT: $\begin{cases} y - 1 = 0 \\ x = 0. \end{cases}$ Nhận thấy $d_m \not\subset \text{mp}(P) \implies d_m \parallel \text{mp}(P)$. Thử lại ta thấy $m = -\dfrac{1}{2}$ là giá trị cần tìm.

*Lưu ý.* Từ điều kiện $\vec{u} \perp \vec{n}$ ta chưa khẳng định được $d_m \parallel \text{mp}(P)$ vì $\vec{u} \perp \vec{n} \implies \left[\begin{array}{l} d_m \subset \text{mp}(P) \\ d_m \parallel \text{mp}(P). \end{array}\right.$ Vì vậy ta cần phải kiểm tra xem $d_m$ có thuộc mặt phẳng $(P)$ hay không?

*Cách 2.* $d_m \parallel \text{mp}(P) \iff$ hệ phương trình sau vô nghiệm:
$$\begin{cases} (2m + 1)x + (1 - m)y + m - 1 = 0 & (2) \\ mx + (2m + 1)z + 4m + 2 = 0 & (3) \\ 2x - y + 2 = 0. & (4) \end{cases}$$
Từ $(2), (4) \implies x = \dfrac{m - 1}{3}$. Thế vào $(3)$ ta được:
$$(2m + 1)z = -4m - 2 - \frac{m(m - 1)}{3}. \qquad (5)$$
Hệ phương trình $(2), (3), (4)$ vô nghiệm $\iff$ phương trình $(5)$ vô nghiệm $\iff \begin{cases} 2m + 1 = 0 \\ -4m - 2 - \dfrac{m(m - 1)}{3} \ne 0 \end{cases} \iff m = -\dfrac{1}{2}$.

Vậy $m = -\dfrac{1}{2}$ là giá trị cần tìm.

**Câu V.**
1) Theo công thức khai triển nhị thức Niu-tơn có:
$$(x + 1)^n = C_n^0 + C_n^1 x + C_n^2 x^2 + \dots + C_n^n x^n.$$
Cho $x = 2$ được $C_n^0 + 2C_n^1 + 4C_n^2 + \dots + 2^n C_n^n = 3^n$.

Kết hợp với điều kiện của bài toán có $3^n = 243 \implies n = 5$.

*Bài luyện tập 3.* Tìm số nguyên dương $n$ sao cho:
$$C_n^1 3^{n-1} + 2C_n^2 3^{n-2} + 3C_n^3 3^{n-3} + \dots + nC_n^n = 256.$$

2) Gọi $M(a, 0) \in Ox$, $N(0, b) \in Oy$ ($a > 4, b > 3$).
- Đường thẳng $MN$ có PT: $\dfrac{x}{a} + \dfrac{y}{b} = 1$ hay $bx + ay - ab = 0$. Do $MN$ tiếp xúc với $(E)$ nên:
$$a^2 b^2 = 16b^2 + 9a^2 \iff \frac{16}{a^2} + \frac{9}{b^2} = 1. \qquad (1)$$
- Áp dụng bất đẳng thức Bu-nhi-a-cốp-xki ta có:
$$a^2 + b^2 = (a^2 + b^2)\left(\frac{16}{a^2} + \frac{9}{b^2}\right) \ge \left(a \cdot \frac{4}{a} + b \cdot \frac{3}{b}\right)^2 = 49 \implies MN = \sqrt{a^2 + b^2} \ge 7.$$
Đẳng thức xảy ra $\iff a = \sqrt{28}$ và $b = \sqrt{21}$ (thỏa mãn $a > 4, b > 3$).
- Vậy $M(\sqrt{28}, 0)$, $N(0, \sqrt{21})$ là các điểm cần tìm và khi đó $\min MN = 7$.

*Nhận xét.* Đây là bài toán cơ bản liên quan đến tiếp tuyến của đường elip có sử dụng và biến đổi điều kiện tiếp xúc giữa elip với đường thẳng một cách hợp lí để đi đến yêu cầu của bài toán.

*Bài luyện tập 4.* Trong tất cả các hình chữ nhật ngoại tiếp elip $\dfrac{x^2}{a^2} + \dfrac{y^2}{b^2} = 1$ ($a > 0, b > 0$ cho trước). Hãy tìm hình chữ nhật có:
a) Diện tích lớn nhất?
b) Diện tích nhỏ nhất?
