---
layout: thtt_article
title: "Phương trình bậc ba không có nghiệm hữu tỷ và các ứng dụng"
slug: "phuong-trinh-bac-3-khong-co-nghiem-huu-ty-va-cac-ung-dung"
section: "Phương pháp giải toán"
author: "Lê Lễ (GV THPT chuyên Lê Quý Đôn, Ninh Thuận)"
issue: 565
month: 7
year: 2024
magazine_pages: "38–42"
pages: "38–42"
lang: vi
permalink: /thtt/565/phuong-trinh-bac-3-khong-co-nghiem-huu-ty-va-cac-ung-dung/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/565/photos/sec-phuong-phap.webp' | relative_url }}" alt="Chuyên mục Phương pháp giải toán">
</figure>

Bài viết này gồm hai phần: Phần 1 đưa ra sáu kết quả của phương trình bậc ba không có nghiệm hữu tỷ; Phần 2 nêu các ứng dụng của phương trình bậc ba trong các bài toán bất đẳng thức và phương trình.

### PHẦN 1. MỘT SỐ KẾT QUẢ CỦA PHƯƠNG TRÌNH BẬC BA KHÔNG CÓ NGHIỆM HỮU TỶ

Không mất tổng quát, ta có thể giả sử phương trình bậc ba có dạng $x^3 + ax^2 + bx + c = 0 \ (1)$.

**1.1.** Sử dụng tịnh tiến biến $x = t + \alpha$. Khi đó $(1)$ trở thành $t^3 + (3\alpha + a)t^2 + (3\alpha^2 + 2a\alpha + b)t + (\alpha^3 + a\alpha^2 + b\alpha + c) = 0$. Chọn $\alpha = -\dfrac{a}{3}$ để khử số hạng bậc hai.

**Kết quả 1.** $x^3 + ax^2 + bx + c = 0 \ (1) \xrightarrow{x = t - a/3} t^3 + pt + q = 0 \ (2)$.

**1.2.** Sử dụng phép vị tự biến $t = \beta y$. Khi $\begin{cases} t^3 + pt + q = 0 \ (2) \\ p < 0 \end{cases}$, chọn $\dfrac{\beta^3}{4} = \dfrac{p\beta}{-3}$ hay $\beta = 2\sqrt{\dfrac{-p}{3}}$ để lượng giác hóa.

**Kết quả 2.** $\begin{cases} t^3 + pt + q = 0 \ (2) \\ p < 0 \end{cases} \xrightarrow{t = 2\sqrt{-p/3}\,y} 4y^3 - 3y = m \ (3)$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/565/figures/fig-08-1.svg' | relative_url }}" alt="Đồ thị hàm số f(y) = 4y^3 - 3y và đường thẳng f = m">
  <figcaption>Đồ thị hàm số $f(y) = 4y^3 - 3y$ và đường thẳng $f = m$</figcaption>
</figure>

**1.3.** Khi $\begin{cases} 4y^3 - 3y = m \ (3) \\ |m| < 1 \end{cases}$ thì $(3)$ có $3$ nghiệm phân biệt thuộc $(-1; 1)$. Đặt $y = \cos\alpha$, $(3)$ trở thành $4\cos^3\alpha - 3\cos\alpha = m \Leftrightarrow \cos 3\alpha = \cos\beta$ (với $\cos\beta = m$).

**Kết quả 3.** $\begin{cases} 4y^3 - 3y = m \ (3) \\ |m| < 1 \end{cases} \xrightarrow{y = \cos\alpha} y_1 = \cos\dfrac{\beta}{3},\ y_{2,3} = \cos\dfrac{\beta \pm 2\pi}{3}$.

*Nhận xét.* Phương trình $(3)$ có $3$ nghiệm thực khi và chỉ khi $|m| \le 1$.

**1.4.** Khi $\begin{cases} 4y^3 - 3y = m \ (3) \\ |m| > 1 \end{cases}$ thì $(3)$ có nghiệm duy nhất nằm ngoài đoạn $[-1; 1]$. Đặt $y = \dfrac{1}{2}\left(u + \dfrac{1}{u}\right)$, $(3)$ trở thành $\left(u + \dfrac{1}{u}\right)^3 - 3\left(u + \dfrac{1}{u}\right) = 2m \Leftrightarrow (u^3)^2 - 2mu^3 + 1 = 0$.
Do $\Delta' = m^2 - 1 > 0$ nên có hai nghiệm $u_1 = \sqrt[3]{m - \sqrt{m^2 - 1}}$, $u_2 = \sqrt[3]{m + \sqrt{m^2 - 1}}$ với $u_1 u_2 = 1$, nên cho cùng một nghiệm $y$.

**Kết quả 4.** Với $|m| > 1$, phương trình $4y^3 - 3y = m$ có nghiệm duy nhất:
$$y = \frac{1}{2}\left(\sqrt[3]{m - \sqrt{m^2 - 1}} + \frac{1}{\sqrt[3]{m - \sqrt{m^2 - 1}}}\right).$$

**1.5.** Khi $\begin{cases} t^3 + pt + q = 0 \ (2) \\ p > 0 \end{cases}$ thì vế trái đồng biến trên $\mathbb{R}$ nên $(2)$ có nghiệm duy nhất.

**Kết quả 5.** $\begin{cases} t^3 + pt + q = 0 \ (2) \\ p > 0 \end{cases} \xrightarrow{t = 2\sqrt{p/3}\,y} 4y^3 + 3y = m \ (4)$.

**1.6.** Đặt $y = \dfrac{1}{2}\left(u - \dfrac{1}{u}\right)$, $(4)$ trở thành $(u^3)^2 - 2mu^3 - 1 = 0$, với $\Delta' = m^2 + 1 > 0$, hai nghiệm $u_1 = \sqrt[3]{m - \sqrt{m^2 + 1}}$, $u_2 = \sqrt[3]{m + \sqrt{m^2 + 1}}$ thỏa mãn $u_1 u_2 = -1$.

**Kết quả 6.** Phương trình $4y^3 + 3y = m$ có nghiệm duy nhất:
$$y = \frac{1}{2}\left(\sqrt[3]{m - \sqrt{m^2 + 1}} - \frac{1}{\sqrt[3]{m - \sqrt{m^2 + 1}}}\right).$$

### PHẦN 2. CÁC ỨNG DỤNG

**Bài 1.** *Giải phương trình $8x^3 + 24x^2 + 6x - 10 - 3\sqrt{6} = 0$.*

**Lời giải.** Viết lại $x^3 + 3x^2 + \dfrac{3}{4}x - \dfrac{10 + 3\sqrt{6}}{8} = 0$. Đặt $x = y - 1 \Rightarrow y^3 - \dfrac{9}{4}y - \dfrac{3\sqrt{6}}{8} = 0$.
Đặt $y = 2\sqrt{\dfrac{9}{4\cdot 3}}\,t = \sqrt{3}\,t \Rightarrow 4t^3 - 3t = \dfrac{\sqrt{2}}{2}$. Đặt $t = \cos\alpha \Rightarrow \cos 3\alpha = \cos\dfrac{\pi}{4} \Rightarrow t_1 = \cos\dfrac{\pi}{12}, t_2 = \cos\dfrac{3\pi}{4}, t_3 = \cos\dfrac{7\pi}{12}$.
Vậy phương trình có $3$ nghiệm: $x_1 = \sqrt{3}\cos\dfrac{\pi}{12} - 1$, $x_2 = \sqrt{3}\cos\dfrac{3\pi}{4} - 1$, $x_3 = \sqrt{3}\cos\dfrac{7\pi}{12} - 1$.

---

**Bài 2.** *Giải phương trình $x^3 - 3x^2 + 4x + 11 = 0$.*

**Lời giải.** Đặt $x = t + 1 \Rightarrow t^3 + t + 13 = 0$. Đặt $t = 2\sqrt{\dfrac{1}{3}}\,y \Rightarrow 8y^3 + 6y + 39\sqrt{3} = 0$.
Đặt $y = \dfrac{1}{2}\left(u - \dfrac{1}{u}\right) \Rightarrow u^3 - \dfrac{1}{u^3} + 39\sqrt{3} = 0 \Leftrightarrow u^6 + 39\sqrt{3}\,u^3 - 1 = 0 \Leftrightarrow u^3 = \dfrac{-39\sqrt{3} + \sqrt{4567}}{2}$.
Vậy phương trình có nghiệm:
$$x = 1 + \frac{1}{\sqrt{3}}\left[\sqrt[3]{\frac{-39\sqrt{3} + \sqrt{4567}}{2}} - \sqrt[3]{\frac{2}{-39\sqrt{3} + \sqrt{4567}}}\right].$$

---

**Bài 3 (TH&TT số 467).** *Cho ba số thực $x, y, z$ thỏa mãn $\begin{cases} x + y + z = 3 \\ xy + yz + zx = -9 \end{cases}$. Tìm giá trị lớn nhất, nhỏ nhất của $f = xyz$.*

**Lời giải.** $x, y, z$ là $3$ nghiệm thực của $t^3 - 3t^2 - 9t - f = 0$. Đặt $t = u + 1 \Rightarrow u^3 - 12u - f - 11 = 0$. Đặt $u = 4v \Rightarrow 4v^3 - 3v = \dfrac{f + 11}{16}$.
Phương trình có $3$ nghiệm thực khi và chỉ khi $\left|\dfrac{f + 11}{16}\right| \le 1 \Leftrightarrow -27 \le f \le 5$.
- $\min f = -27$ khi $(x; y; z) = (-3; 3; 3)$ và các hoán vị.
- $\max f = 5$ khi $(x; y; z) = (-1; -1; 5)$ và các hoán vị.

---

**Bài 4.** *Cho ba số thực $x, y, z$ thỏa mãn $\begin{cases} x + y + z = 0 \\ x^2 + y^2 + z^2 = 2 \end{cases}$. Tìm GTLN, GTNN của $P = x^3 + y^3 + z^3$.*

**Lời giải.** Ta có $xy + yz + zx = -1$ và $P = x^3 + y^3 + z^3 = 3xyz = 3f$ với $f = xyz$. Do đó $x, y, z$ là $3$ nghiệm thực của $t^3 - t - f = 0$.
Đặt $t = \dfrac{2\sqrt{3}}{3}u \Rightarrow 4u^3 - 3u = \dfrac{3\sqrt{3}}{2}f$. Phương trình có $3$ nghiệm thực khi $\left|\dfrac{3\sqrt{3}f}{2}\right| \le 1 \Leftrightarrow -\dfrac{2\sqrt{3}}{9} \le f \le \dfrac{2\sqrt{3}}{9}$.
- $\min P = -\dfrac{2\sqrt{3}}{3}$ khi $(x; y; z) = \left(\dfrac{\sqrt{3}}{3}; \dfrac{-2\sqrt{3}}{3}; \dfrac{\sqrt{3}}{3}\right)$ và các hoán vị.
- $\max P = \dfrac{2\sqrt{3}}{3}$ khi $(x; y; z) = \left(\dfrac{2\sqrt{3}}{3}; \dfrac{-\sqrt{3}}{3}; \dfrac{-\sqrt{3}}{3}\right)$ và các hoán vị.

---

**Bài 5 (TH&TT số 417).** *Cho $x, y, z \in \mathbb{R}$ thỏa mãn $x + y + z = 0$ và $x^2 + y^2 + z^2 = 1$. Chứng minh $P = x^2 y^2 z^2 \le \dfrac{1}{54}$.*

**Lời giải.** Có $xy + yz + zx = -\dfrac{1}{2}$ nên $x, y, z$ là $3$ nghiệm thực của $t^3 - \dfrac{1}{2}t - f = 0$ (với $f = xyz$). Đặt $t = \dfrac{\sqrt{6}}{3}u \Rightarrow 4u^3 - 3u = 3\sqrt{6}f$. Điều kiện có $3$ nghiệm thực là $|3\sqrt{6}f| \le 1 \Leftrightarrow P = f^2 \le \dfrac{1}{54}$.

---

**Bài 6 (TH&TT số 464).** *Cho $a, b, c \in \mathbb{R}$ thỏa mãn $a^2 + b^2 + c^2 = 8$ và $ab + bc + ca = -4$. Tìm GTLN, GTNN của $P = \dfrac{a^3 + b^3 + c^3}{a^4 + b^4 + c^4}$.*

**Lời giải.** Ta có $(a+b+c)^2 = 8 + 2(-4) = 0 \Rightarrow a + b + c = 0$; $a^2b^2 + b^2c^2 + c^2a^2 = (-4)^2 - 0 = 16 \Rightarrow a^4 + b^4 + c^4 = 8^2 - 2\cdot 16 = 32$; $a^3 + b^3 + c^3 = 3abc$. Vậy $P = \dfrac{3}{32}abc$.
Đặt $abc = f$ thì $a, b, c$ là $3$ nghiệm thực của $t^3 - 4t - f = 0$. Đặt $t = \dfrac{4\sqrt{3}}{3}u \Rightarrow 4u^3 - 3u = \dfrac{3\sqrt{3}}{16}f$. Điều kiện có $3$ nghiệm thực là $\left|\dfrac{3\sqrt{3}f}{16}\right| \le 1 \Leftrightarrow -\dfrac{16\sqrt{3}}{9} \le f \le \dfrac{16\sqrt{3}}{9}$.
- $\min P = -\dfrac{\sqrt{3}}{6}$ tại $(a; b; c) = \left(\dfrac{2\sqrt{3}}{3}; \dfrac{-4\sqrt{3}}{3}; \dfrac{2\sqrt{3}}{3}\right)$ và các hoán vị.
- $\max P = \dfrac{\sqrt{3}}{6}$ tại $(a; b; c) = \left(\dfrac{4\sqrt{3}}{3}; \dfrac{-2\sqrt{3}}{3}; \dfrac{-2\sqrt{3}}{3}\right)$ và các hoán vị.

---

**Bài 7.** *Giải phương trình $8x^3 - 4x - 1 = \sqrt[3]{6x + 1}$.*

**Lời giải.** Viết lại $(2x)^3 + 2x = (\sqrt[3]{6x+1})^3 + \sqrt[3]{6x+1}$. Vì $f(t) = t^3 + t$ đồng biến trên $\mathbb{R}$ nên $\sqrt[3]{6x+1} = 2x \Leftrightarrow 4x^3 - 3x = \dfrac{1}{2}$. Đặt $x = \cos\alpha \Rightarrow \cos 3\alpha = \cos\dfrac{\pi}{3}$, thu được $3$ nghiệm $x_1 = \cos\dfrac{\pi}{9}, x_2 = \cos\dfrac{5\pi}{9}, x_3 = \cos\dfrac{7\pi}{9}$.

---

**Bài 8.** *Cho số thực $x$ thỏa mãn $(3 + 2\sqrt{2})^x = (\sqrt{2} - 1)^x + 3$. Chứng minh $(\sqrt{2} + 1)^x = 2\cos\dfrac{\pi}{9}$.*

**Lời giải.** Viết lại $(\sqrt{2} + 1)^{3x} - 3(\sqrt{2} + 1)^x - 1 = 0$. Đặt $t = (\sqrt{2} + 1)^x > 0 \Rightarrow t^3 - 3t - 1 = 0$. Đặt $t = 2u \Rightarrow 4u^3 - 3u = \dfrac{1}{2} \Rightarrow u_1 = \cos\dfrac{\pi}{9} > 0$, còn $u_2 = \cos\dfrac{5\pi}{9} < 0$, $u_3 = \cos\dfrac{7\pi}{9} < 0$. Vậy $(\sqrt{2} + 1)^x = 2\cos\dfrac{\pi}{9}$.

---

**Bài 9.** *Giải phương trình $(8\sin^3 x + 1)^3 - 162\sin x + 27 = 0$.*

**Lời giải.** Viết lại $8\sin^3 x + 1 = \sqrt[3]{162\sin x - 27} \Leftrightarrow (6\sin x)^3 + 27\cdot 6\sin x = (\sqrt[3]{162\sin x - 27})^3 + 27\sqrt[3]{162\sin x - 27} \Leftrightarrow 6\sin x = \sqrt[3]{162\sin x - 27} \Leftrightarrow 4\sin^3 x - 3\sin x = -\dfrac{1}{2}$ (tính toán chi tiết dành cho bạn đọc).

### BÀI TẬP

**Bài 1.** Giải các phương trình:
1) $x^3 - 3x^2 + 4x + 11 = 0$; 2) $x^3 + 3x^2 + 2x - 1 = 0$; 3) $x^3 - x^2 - 2x + 1 = 0$; 4) $x^3 + 6x + 4 = 0$; 5) $4x^3 - 3x = 3$; 6) $x^3 + 2x^2 + 3x + 1 = 0$; 7) $2x^3 + 5x^2 + 4x + 2 = 0$; 8) $x^3 - 5x^2 + 4x + 1 = 0$; 9) $8x^3 + 24x^2 + 6x - 10 - 3\sqrt{6} = 0$; 10) $x^3 + 6x^2 + 8x + 9 = 0$; 11) $8x^3 - 6x - 1 = 0$; 12) $x^3 - 3\sqrt{3}x^2 - 3x + \sqrt{3} = 0$; 13) $x^3 + 6x^2 + 10x + 13 = 2\sqrt[3]{4x - 1}$; 14) $8x^3 + 12x^2 + 7x + 5 = 2\sqrt[3]{3x - 2}$; 15) $162x + 27\sqrt{3} = (8x^3 - \sqrt{3})^3$; 16) $(x^3 + 9x - 45)^3 + 81(x^3 + 9x - 45) = 1215 + 81x$; 17) $x^3 + 1 = 3\sqrt[3]{3x - 1}$; 18) $(8\sin^3 x + 1)^3 - 162\sin x + 27 = 0$; 19) $(4x^3 - x + 3)^3 = x^3 + \dfrac{3}{2}$; 20) $\sqrt[3]{x + 3} = x^3 - 3$; 21) $\sqrt[3]{x - 9} = x^3 - 9x^2 + 27x - 21$; 22) $(4x^3 - x + 3)^3 - x^3 = \dfrac{3}{2}$; 23) $x^3 - 2x + 7 = \sqrt[3]{3x^2 + 6x - 5}$; 24) $3x^3 - 6x^2 - 3x - 17 = 3\sqrt[3]{9(-3x^2 + 21x + 5)}$.

**Bài 2.** Cho $x, y, z > 0$ thỏa mãn $x + y + z = 4$, $xy + yz + zx = 5$. Tìm GTNN, GTLN của $P = (x^3 + y^3 + z^3)\left(\dfrac{1}{x} + \dfrac{1}{y} + \dfrac{1}{z}\right)$.

**Bài 3.** Cho $a, b, c \in \mathbb{R}$ thỏa mãn $a^2 + b^2 + c^2 = 6$ và $ab + bc + ac = -3$. Tìm GTLN của $P = a^6 + b^6 + c^6$.

**Bài 4.** Cho $a, b, c \in \mathbb{R}$ thỏa mãn $a + b + c = 0$, $a^2 + b^2 + c^2 = 1$. Tìm GTLN của $P = a^5 + b^5 + c^5$.

**Bài 5.** Cho $a, b, c > 0$ thỏa mãn $a + b + c = 3$, $a^2 + b^2 + c^2 = 4$. Tìm GTNN, GTLN của $P = a^2 b^2 c^2$, $Q = \dfrac{a}{b}$.

**Bài 6.** Cho $a, b, c > 0$ thỏa mãn $a + b + c = 6$, $a^2 + b^2 + c^2 = 14$. Tìm GTLN, GTNN của $P = \dfrac{4a + b}{c}$.

**Bài 7.** Cho $x, y, z \in \mathbb{R}$ thỏa mãn $x^2 + xy + y^2 = 3$, $y^2 + yz + z^2 = 16$. Tìm GTLN của $P = xy + yz + zx$.

**Bài 8.** Cho $x, y, z \in \mathbb{R}$ thỏa mãn $x^2 + y^2 + z^2 = 5$, $x - y + z = 3$. Tìm GTLN, GTNN của $P = \dfrac{x + y - 2}{z + 2}$.

**Bài 9 (British Mathematical Olympiad 1996).** Cho $x, y, z \in \mathbb{R}$ thỏa mãn $x + y + z = 0$, $x^2 + y^2 + z^2 = 6$. Tìm GTLN của $P = x^2 y + y^2 z + z^2 x$.
