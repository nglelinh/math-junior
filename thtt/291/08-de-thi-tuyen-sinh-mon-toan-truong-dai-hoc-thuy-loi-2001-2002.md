---
layout: thtt_article
title: "Đề thi tuyển sinh môn toán trường Đại học Thủy lợi năm học 2001–2002"
slug: "08-de-thi-tuyen-sinh-mon-toan-truong-dai-hoc-thuy-loi-2001-2002"
section: "Các kì thi toán"
author: "Phó Đức Anh, Trịnh Tuân, Phạm Xuân Đồng (GV toán ĐH Thủy Lợi, Hà Nội)"
issue: 291
month: "09"
year: 2001
magazine_pages: "8–9"
pages: "8–9"
lang: vi
permalink: /thtt/291/08-de-thi-tuyen-sinh-mon-toan-truong-dai-hoc-thuy-loi-2001-2002/
---

## Đề thi

**Câu I.** Cho hàm số $y = x^4 - 4x^2 + m \quad (C)$.

1) Khảo sát hàm số với $m = 3$.
2) Giả sử đồ thị $(C)$ cắt trục hoành tại $4$ điểm phân biệt. Hãy xác định $m$ sao cho hình phẳng giới hạn bởi đồ thị $(C)$ và trục hoành có diện tích phần phía trên và phần phía dưới trục hoành bằng nhau.

**Câu II.**

1) Giải hệ phương trình:
$$\begin{cases} 2x + y = \dfrac{3}{x^2} \\ 2y + x = \dfrac{3}{y^2}. \end{cases}$$

2) Giải phương trình:
$$2^{x - 1} - 2^{x^2 - x} = (x - 1)^2.$$

**Câu III.**

1) Giải phương trình lượng giác:
$$\sin\left(\frac{3\pi}{10} - \frac{x}{2}\right) = \frac{1}{2}\sin\left(\frac{\pi}{10} + \frac{3x}{2}\right).$$

2) Cho tam giác $ABC$ có độ dài các cạnh là $a, b, c$ và diện tích $S$ thỏa mãn:
$$S = (c + a - b)(c + b - a).$$
Chứng minh rằng: $\tan C = \dfrac{8}{15}$.

**Câu IV.**

1) Tính:
$$\lim_{x \to 0} \frac{\sqrt{1 + 2x} - \sqrt[3]{1 + 3x}}{x^2}.$$

2) Tính:
$$I = \int_0^{\pi/4} \ln(1 + \tan x)\,dx.$$

**Câu V.** Trong không gian với hệ tọa độ trực chuẩn $(Oxyz)$:

1) Lập phương trình tổng quát của mặt phẳng đi qua các điểm $M(0; 0; 1)$, $N(3; 0; 0)$ và tạo với mặt phẳng $(Oxy)$ một góc $\dfrac{\pi}{3}$.
2) Cho $3$ điểm $A(a; 0; 0)$, $B(0; b; 0)$, $C(0; 0; c)$ với $a, b, c$ là ba số dương, thay đổi và luôn thỏa mãn $a^2 + b^2 + c^2 = 3$. Xác định $a, b, c$ sao cho khoảng cách từ điểm $O(0; 0; 0)$ đến mặt phẳng $(ABC)$ đạt giá trị lớn nhất.

## Hướng dẫn giải

**Câu I.**

1) Bạn đọc tự giải.
2) Gọi $x_1, x_2$ ($0 < x_1 < x_2$) là các nghiệm dương của
$$x^4 - 4x^2 + m = 0 \qquad (1)$$
Gọi diện tích giới hạn bởi $(C)$ ở phía trên (hoặc ở phía dưới) trục hoành với $x \ge 0$ là $S_1$ (hoặc $S_2$). Do $(C)$ nhận $Oy$ làm trục đối xứng nên chỉ cần tìm $m$ để $S_1 = S_2$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/291/figures/fig-291-04-dh-thuy-loi-dien-tich.svg' | relative_url }}" alt="Đồ thị hàm số y = x^4 - 4x^2 + m với hai miền diện tích S1 và S2">
  <figcaption>Hai miền diện tích $S_1$ và $S_2$ của đồ thị $(C)$ với $x \ge 0$</figcaption>
</figure>

$$\begin{aligned}
S_1 = S_2 &\iff \int_0^{x_1} |x^4 - 4x^2 + m|\,dx = \int_{x_1}^{x_2} |x^4 - 4x^2 + m|\,dx \\
&\iff \int_0^{x_2} (x^4 - 4x^2 + m)\,dx = 0 \\
&\iff x_2\left(\frac{x_2^4}{5} - \frac{4x_2^2}{3} + m\right) = 0 \\
&\iff 3x_2^4 - 20x_2^2 + 15m = 0 \quad (\text{do } x_2 > 0). \qquad (2)
\end{aligned}$$
Từ $(2)$ và $x_2$ thỏa mãn $(1)$ suy ra $m = \dfrac{20}{9}$.

**Câu II.**

1) Với $x, y \ne 0$ hệ đã cho viết dưới dạng sau:
$$\begin{cases} 2x^3 + yx^2 = 3 \\ 2y^3 + xy^2 = 3. \end{cases}$$
Trừ từng vế của hệ ta được:
$$(x - y)(2x^2 + 2y^2 + 3xy) = 0 \qquad (*)$$
Do $2x^2 + 2y^2 + 3xy = 2\left(x + \dfrac{3y}{4}\right)^2 + \dfrac{7}{8}y^2 > 0$ vì $x, y \ne 0$ nên từ $(*)$ suy ra $x = y \ne 0$. Thay vào hệ đã cho có $x = 1$ và $y = 1$. Thử lại đúng.

2) Ta nhận thấy $x - 1 \le x^2 - x \; (\forall x) \implies 2^{x - 1} \le 2^{x^2 - x} \implies 2^{x - 1} - 2^{x^2 - x} \le 0$.
Mặt khác $(x - 1)^2 \ge 0$. Do đó chỉ xảy ra
$$\begin{cases} (x - 1)^2 = 0 \\ 2^{x - 1} - 2^{x^2 - x} = 0 \end{cases} \iff x = 1 \text{ là nghiệm}.$$

**Câu III.**

1) Đặt $t = \dfrac{3\pi}{10} - \dfrac{x}{2}$ thì phương trình trở thành
$$\sin t = \frac{1}{2}\sin 3t \iff \sin t(4\sin^2 t - 1) = 0$$
$$\iff \left[\begin{aligned} \sin t &= 0 \\ \cos 2t &= \frac{1}{2} \end{aligned}\right. \iff \left[\begin{aligned} t &= k\pi \\ t &= \pm\frac{\pi}{6} + k\pi \end{aligned}\right. \quad (k \in \mathbb{Z})$$
$$\iff \left[\begin{aligned} x &= \frac{3\pi}{5} + 2m\pi \\ x &= \frac{14\pi}{15} + 2m\pi \\ x &= \frac{4\pi}{15} + 2m\pi \end{aligned}\right. \quad (m \in \mathbb{Z}).$$

2) Ta có $S = c^2 - (a - b)^2 \quad (1)$.
Thay $S = \dfrac{1}{2}ab\sin C$, $c^2 = a^2 + b^2 - 2ab\cos C$ thì
$$(1) \iff \sin C = 4(1 - \cos C) \iff \tan\frac{C}{2} = \frac{1}{4}$$
$$\implies \tan C = \frac{2\tan\dfrac{C}{2}}{1 - \tan^2\dfrac{C}{2}} = \frac{8}{15}.$$

**Câu IV.**

1) Nhân với biểu thức liên hợp để tìm các giới hạn thành phần được:
$$\lim_{x \to 0}\frac{\sqrt{1 + 2x} - (1 + x)}{x^2} = -\frac{1}{2} \quad \text{và} \quad \lim_{x \to 0}\frac{1 + x - \sqrt[3]{1 + 3x}}{x^2} = 1.$$
Từ đó:
$$\lim_{x \to 0}\frac{\sqrt{1 + 2x} - \sqrt[3]{1 + 3x}}{x^2} = \lim_{x \to 0}\frac{\sqrt{1 + 2x} - (1 + x)}{x^2} + \lim_{x \to 0}\frac{(1 + x) - \sqrt[3]{1 + 3x}}{x^2} = -\frac{1}{2} + 1 = \frac{1}{2}.$$

2) Đặt $x = \dfrac{\pi}{4} - t$:
$$\begin{aligned}
I &= -\int_{\pi/4}^0 \ln\left[1 + \tan\left(\frac{\pi}{4} - t\right)\right] dt \\
&= \int_0^{\pi/4} \ln\left(\frac{2}{1 + \tan t}\right) dt = \int_0^{\pi/4} [\ln 2 - \ln(1 + \tan t)]\,dt \\
&= \frac{\pi}{4}\ln 2 - I \implies I = \frac{\pi}{8}\ln 2.
\end{aligned}$$

**Câu V.**

1) Phương trình mặt phẳng $(P)$ có dạng $Ax + By + Cz + D = 0$.
$(P)$ qua $M, N$ nên
$$\begin{cases} C + D = 0 \\ 3A + D = 0 \end{cases} \implies \begin{cases} D = -3A \\ C = 3A \end{cases}$$
$$\implies Ax + By + 3Az - 3A = 0. \qquad (*)$$
Mặt khác $(P)$ tạo với $(Oxy)$ góc $\dfrac{\pi}{3}$:
$$\implies \cos\frac{\pi}{3} = \frac{|3A|}{\sqrt{10A^2 + B^2}} \implies B = \pm A\sqrt{26}.$$
Thay vào $(*)$ được $Ax \pm A\sqrt{26}\,y + 3Az - 3A = 0$. Phương trình mặt phẳng $(P)$ có dạng:
$$x \pm \sqrt{26}\,y + 3z - 3 = 0.$$

2) Phương trình mặt phẳng $(ABC)$ có dạng:
$$\frac{x}{a} + \frac{y}{b} + \frac{z}{c} = 1 \implies bcx + acy + abz - abc = 0.$$
Giả sử $h$ là khoảng cách từ $O$ đến $(ABC)$:
$$h = \frac{|-abc|}{\sqrt{a^2b^2 + a^2c^2 + b^2c^2}} \implies \frac{1}{h^2} = \frac{1}{a^2} + \frac{1}{b^2} + \frac{1}{c^2}.$$
Từ đó:
$$3 \cdot \frac{1}{h^2} = \left(\frac{1}{a^2} + \frac{1}{b^2} + \frac{1}{c^2}\right)(a^2 + b^2 + c^2) \ge 9 \implies h \le \frac{1}{\sqrt{3}}.$$
Đẳng thức xảy ra khi $a = b = c = 1$. Vậy $h_{\max} = \dfrac{1}{\sqrt{3}}$.
