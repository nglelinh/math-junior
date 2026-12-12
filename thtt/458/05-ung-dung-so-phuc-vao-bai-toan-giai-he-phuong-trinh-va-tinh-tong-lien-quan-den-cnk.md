---
layout: thtt_article
title: "Ứng dụng số phức vào bài toán giải hệ phương trình và tính tổng liên quan đến C_n^k"
slug: "05-ung-dung-so-phuc-vao-bai-toan-giai-he-phuong-trinh-va-tinh-tong-lien-quan-den-cnk"
section: "Diễn đàn phương pháp giải toán"
author: "Trần Đình Nam"
issue: 458
month: "08"
year: 2015
magazine_pages: "11–13, tiếp tr. 27"
pages: "11–13, 27"
lang: vi
permalink: /thtt/458/05-ung-dung-so-phuc-vao-bai-toan-giai-he-phuong-trinh-va-tinh-tong-lien-quan-den-cnk/
---

*Trần Đình Nam (GV THPT Yên Dũng Số 3, Yên Dũng, Bắc Giang)*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/458/photos/banner-ppgt.webp' | relative_url }}" alt="Diễn đàn phương pháp giải toán — THTT Số 458">
  <figcaption>Chuyên mục Diễn đàn phương pháp giải toán</figcaption>
</figure>

### I. GIẢI HỆ PHƯƠNG TRÌNH BẰNG SỐ PHỨC

#### 1. Kiến thức cơ bản

- Nếu cho số phức $z = x + iy$ thì:
  - Số phức liên hợp là $\bar{z} = x - iy$.
  - Bình phương của số phức $z$ là: $z^2 = x^2 - y^2 + 2xy \cdot i$.
  - Lập phương của số phức $z$ là: $z^3 = x^3 - 3xy^2 + (3x^2y - y^3)i$.
  - Lũy thừa bậc bốn của số phức $z$ là: $z^4 = x^4 - 6x^2y^2 + y^4 + 4(x^3y - xy^3)i$.
  - Nghịch đảo của số phức $z$ là: $\dfrac{1}{z} = \dfrac{x - yi}{x^2 + y^2}$. Dẫn đến $\dfrac{i}{z} = \dfrac{y + xi}{x^2 + y^2}$.
  - Ta có mô đun của số phức $z$ là $|z| = \sqrt{x^2 + y^2} = \sqrt{z \cdot \bar{z}}$.
- Cho hai số phức $z_1 = x_1 + y_1i$ và $z_2 = x_2 + y_2i$. Ta có: $z_1 = z_2 \Leftrightarrow \begin{cases} x_1 = x_2 \\ y_1 = y_2. \end{cases}$
- Để giải HPT $\begin{cases} f(x; y) = 0 \\ g(x; y) = 0 \end{cases}$ bằng phương pháp sử dụng số phức ta có thể nhân vào hai vế của một trong hai PT trong hệ với $i$ rồi cộng (trừ) thích hợp để xuất hiện những số hạng $z, z^2, z^3, \dfrac{1}{z}, \dfrac{i}{z}, \dots$, từ đó tìm được nghiệm của hệ.

#### 2. Một số thí dụ

**Thí dụ 1.** *Giải HPT trên tập số thực:*

$$\begin{cases} x^3 - 3xy^2 + x + 1 = y^2 + 2xy - x^2 & (1) \\ y^3 - 3x^2y - y - 1 = x^2 + 2xy - y^2 & (2) \end{cases} \qquad \text{(I).}$$

**Lời giải.** Nhân vào hai vế của PT (1) với đơn vị ảo $i$ ta được PT: $i(x^3 - 3xy^2 + x + 1) = (y^2 + 2xy - x^2)i$ (3).

Từ PT (2) và PT (3), ta có

$$y^3 + 3(ix)^2 y + 3(ix)y^2 + (ix)^3 - (y + ix) - (1 + i) = x^2 + 2xy - y^2 - y^2 i - 2xyi + x^2 i$$

$$\Leftrightarrow (y + ix)^3 - (y + ix) - (1 + i) = (x - yi)^2 + i(x - yi)^2.$$

Đặt $z = x + iy, z \in \mathbb{C}$ thay vào PT trên ta được

$$(i\bar{z})^3 - i\bar{z} - (1 + i) = (1 + i)(\bar{z})^2 \Leftrightarrow (1 + (\bar{z})^2)(i\bar{z} + 1 + i) = 0 \Leftrightarrow \bar{z} = i,\; \bar{z} = -i,\; \bar{z} = -1 + i.$$

- Với $\bar{z} = i \Rightarrow x - iy = i \Leftrightarrow \begin{cases} x = 0 \\ y = -1. \end{cases}$
- Với $\bar{z} = -i \Rightarrow x - iy = -i \Leftrightarrow \begin{cases} x = 0 \\ y = 1. \end{cases}$
- Với $\bar{z} = -1 + i \Rightarrow x - iy = -1 + i \Leftrightarrow \begin{cases} x = -1 \\ y = -1. \end{cases}$

Vậy HPT có các nghiệm $(x; y) = (0; -1)$, $(x; y) = (0; 1)$ và $(x; y) = (-1; -1)$.

*Nhận xét.* Ta có thể sử dụng phương pháp biến đổi về tích để giải hệ (I) như sau:

$$\text{(I)} \Leftrightarrow \begin{cases} (x + 1)(x^2 - y^2 + 1) = 2xy(y + 1) \\ (y + 1)(y^2 - x^2 - 1) = 2xy(x + 1). \end{cases}$$

Bằng cách xét các trường hợp: $x = -1$; $y = -1$; $x = 0$; $y = 0$; $(x; y) \ne (0; 1)$, $(x; y) \ne (-1; -1)$ và $(x; y) \ne (0; -1)$ ta cũng tìm được nghiệm của hệ (I) như cách giải trên.

**Thí dụ 2.** *Giải HPT trên tập số thực*

$$\begin{cases} x + \dfrac{3x - y}{x^2 + y^2} = 3 & (1) \\[6pt] y - \dfrac{x + 3y}{x^2 + y^2} = 0 & (2). \end{cases}$$

**Lời giải.** ĐK: $x^2 + y^2 \ne 0$. Ta có: $(2) \Leftrightarrow \left(y - \dfrac{x + 3y}{x^2 + y^2}\right)i = 0$ (3).

Từ (1) và (3), ta có: $x + iy - \dfrac{y + ix}{x^2 + y^2} + 3\dfrac{x - iy}{x^2 + y^2} = 3$.

Đặt $z = x + iy$ và thay vào PT trên ta được:

$$z - \frac{i\bar{z}}{|z|^2} + 3\frac{\bar{z}}{|z|^2} = 3 \tag{4}$$

Do $x^2 + y^2 \ne 0$ nên $z \ne 0$. Nhân cả hai vế của PT (4) với $z$ ta được: $z^2 - 3z - i + 3 = 0$ (5). PT (5) có biệt thức $\Delta = -3 + 4i = (2i + 1)^2$ nên có nghiệm: $z = 2 + i$ và $z = 1 - i$.

- Với $z = 2 + i$ suy ra $\begin{cases} x = 2 \\ y = 1. \end{cases}$
- Với $z = 1 - i$ suy ra $\begin{cases} x = 1 \\ y = -1. \end{cases}$

Vậy HPT có hai nghiệm $(x; y)$ là: $(2; 1)$ và $(1; -1)$.

**Thí dụ 3.** *Giải HPT trên tập số thực*

$$\begin{cases} \sqrt{3x}\left(1 + \dfrac{1}{x + y}\right) = 2 & (1) \\[6pt] \sqrt{7y}\left(1 - \dfrac{1}{x + y}\right) = 4\sqrt{2} & (2) \end{cases} \qquad \text{(I).}$$

*Nhận xét.* Hệ trong Thí dụ 3 có dạng giống như hệ trong Thí dụ 2 nhưng đã được tịnh tiến lên với hệ số khác không. Để giải được bằng phương pháp sử dụng số phức ta phải đặt ẩn phụ để đưa về hệ dạng trong Thí dụ 2.

**Lời giải.** ĐK: $\begin{cases} x \ge 0, y \ge 0 \\ x + y \ne 0. \end{cases}$

Đặt $a = \sqrt{3x}, b = \sqrt{7y}$ với $a \ge 0, b \ge 0$. Thế vào hệ (I) ta được:

$$\begin{cases} a + \dfrac{21a}{7a^2 + 3b^2} = 2 \\[6pt] b - \dfrac{21b}{7a^2 + 3b^2} = 4\sqrt{2} \end{cases} \Leftrightarrow \begin{cases} a\sqrt{7} + \dfrac{21\sqrt{7}\,a}{7a^2 + 3b^2} = 2\sqrt{7} & (3) \\[6pt] bi\sqrt{3} - \dfrac{21\sqrt{3}\,bi}{7a^2 + 3b^2} = 4\sqrt{6}\,i & (4). \end{cases}$$

Từ PT (3) và PT (4) ta có:

$$a\sqrt{7} + bi\sqrt{3} + 21 \cdot \frac{\sqrt{7}\,a - \sqrt{3}\,bi}{7a^2 + 3b^2} = 2\sqrt{7} + 4\sqrt{6}\,i \tag{5}$$

Đặt $z = \sqrt{7}\,a + i\sqrt{3}\,b$ thế vào PT (5) ta được

$$z + 21\frac{\bar{z}}{|z|^2} = 2\sqrt{7} + 4\sqrt{6}\,i \Leftrightarrow z^2 - 2(\sqrt{7} + 2i\sqrt{6})z + 21 = 0 \tag{6}$$

PT (6) có biệt thức $\Delta' = -38 + 4\sqrt{42}\,i = (i\sqrt{42} + 2)^2$ nên có hai nghiệm là $z = 2 + \sqrt{7} + i(2\sqrt{6} + \sqrt{42})$ và $z = -2 + \sqrt{7} + i(2\sqrt{6} - \sqrt{42})$.

- Với $z = 2 + \sqrt{7} + i(2\sqrt{6} + \sqrt{42})$ suy ra $\begin{cases} a\sqrt{7} = \sqrt{7} + 2 \\ b\sqrt{3} = 2\sqrt{6} + \sqrt{42} \end{cases}$ (thỏa mãn ĐK, từ đó tìm $x, y$).
- Với $z = -2 + \sqrt{7} + i(2\sqrt{6} - \sqrt{42})$ suy ra $b\sqrt{3} = 2\sqrt{6} - \sqrt{42} < 0$ (không thỏa mãn ĐK, loại).

#### 3. Một số bài tập vận dụng

Giải các hệ sau trên tập hợp số thực:

**1.** $\begin{cases} x^3 - 3xy^2 - x + 1 = x^2 - 2xy - y^2 \\ y^3 - 3x^2y + y - 1 = y^2 - 2xy - x^2. \end{cases}$

**2.** $\begin{cases} x^3 - 3xy^2 = -1 \\ y^3 - 3x^2y = -\sqrt{3}. \end{cases}$

**3.** $\begin{cases} x^4 - 6x^2y^2 + y^4 = \sqrt{3} \\ x^3y - xy^3 = \dfrac{1}{4}. \end{cases}$

**4.** $\begin{cases} x + \dfrac{5x + 7\sqrt{5}\,y}{x^2 + y^2} = 7 \\[6pt] y + \dfrac{-5y + 7\sqrt{5}\,x}{x^2 + y^2} = 0. \end{cases}$

**5.** $\begin{cases} \sqrt{x}\left(1 - \dfrac{12}{y + 3x}\right) = 2 \\[6pt] \sqrt{y}\left(1 + \dfrac{12}{y + 3x}\right) = 6. \end{cases}$

**6.** $\begin{cases} (6 - x)(x^2 + y^2) = 6x + 8y \\ (3 - y)(x^2 + y^2) = 8x - 6y. \end{cases}$

---

### II. TÍNH TỔNG LIÊN QUAN ĐẾN $C_n^k$ BẰNG SỐ PHỨC

#### 1. Kiến thức cơ bản

- **Khai triển nhị thức Newton:**
  - Với mọi $x \in \mathbb{R}$ và với mọi $n \in \mathbb{N}^*$ ta có: $(1 + x)^n = C_n^0 + xC_n^1 + x^2C_n^2 + \dots + x^nC_n^n$.
  - Với mọi $x \in \mathbb{R}$ và với mọi $n \in \mathbb{N}^*, n \ge 2$ ta có: $n(1 + x)^{n-1} = C_n^1 + 2xC_n^2 + 3x^2C_n^3 + \dots + nx^{n-1}C_n^n$.
  - Với mọi $x \in \mathbb{R}$ và với mọi $n \in \mathbb{N}^*, n \ge 3$ ta có: $n(n - 1)(1 + x)^{n-2} = 1 \cdot 2C_n^2 + 2 \cdot 3xC_n^3 + \dots + (n - 1)nx^{n-2}C_n^n$.
  - Với $n \in \mathbb{N}^*$: $C_n^0 + C_n^1 + \dots + C_n^n = 2^n$; $C_{2n}^0 + C_{2n}^2 + \dots + C_{2n}^{2n} = C_{2n}^1 + C_{2n}^3 + \dots + C_{2n}^{2n-1}$.
- **Một số tính chất của số phức:**
  - Cho hai số phức $z_1 = x_1 + y_1i; z_2 = x_2 + y_2i$. Ta có: $z_1 = z_2 \Leftrightarrow \begin{cases} x_1 = x_2 \\ y_1 = y_2. \end{cases}$
  - Công thức Moa-vrơ: Cho số phức $z = r(\cos\varphi + i\sin\varphi) \Rightarrow z^n = r^n(\cos n\varphi + i\sin n\varphi)$.
  - PT $z^3 - 1 = 0$ có các nghiệm trên tập số phức là $z = -\dfrac{1}{2} + \dfrac{\sqrt{3}}{2}i$, $z = -\dfrac{1}{2} - \dfrac{\sqrt{3}}{2}i$ và $z = 1$. Các nghiệm này chính là các căn bậc 3 phức của đơn vị.
  - Nếu $\varepsilon = -\dfrac{1}{2} - \dfrac{\sqrt{3}}{2}i$ thì: a) $\varepsilon^2 = -\dfrac{1}{2} + \dfrac{\sqrt{3}}{2}i$; b) $\varepsilon + \varepsilon^2 = -1$; c) $\varepsilon^3 = 1; \varepsilon^{3k} = 1; \varepsilon^{3k+1} = \varepsilon; \varepsilon^{3k+2} = \varepsilon^2$ với $k$ là số nguyên dương.
  - Nếu $i$ là đơn vị ảo thì: $i^{4n} = 1, i^{4n+1} = i, i^{4n+2} = -1, i^{4n+3} = -i, \forall n \in \mathbb{N}^*$.
- **Dấu hiệu sử dụng số phức để tính tổng liên quan đến $C_n^k$:** Ta sử dụng số phức để tính tổng của các $C_n^k$ khi tổng này có một trong những đặc điểm sau: Các dấu trong tổng xen kẽ đều nhau; Chỉ số trên $k$ luôn lẻ, hoặc luôn chẵn.

#### 2. Một số thí dụ

**Thí dụ 1.** *Tính các tổng sau:*

$$A = C_{2015}^0 - C_{2015}^2 + C_{2015}^4 - C_{2015}^6 + \dots + C_{2015}^{2012} - C_{2015}^{2014}, \qquad B = C_{2015}^1 - C_{2015}^3 + C_{2015}^5 - C_{2015}^7 + \dots + C_{2015}^{2013} - C_{2015}^{2015}.$$

**Lời giải.** Xét khai triển: $(1 + x)^{2015} = C_{2015}^0 + xC_{2015}^1 + x^2C_{2015}^2 + \dots + x^{2014}C_{2015}^{2014} + x^{2015}C_{2015}^{2015}$.

Cho $x = i$ ta có:

$$(1 + i)^{2015} = (C_{2015}^0 - C_{2015}^2 + C_{2015}^4 - C_{2015}^6 + \dots + C_{2015}^{2012} - C_{2015}^{2014}) + (C_{2015}^1 - C_{2015}^3 + C_{2015}^5 - C_{2015}^7 + \dots + C_{2015}^{2013} - C_{2015}^{2015})i \tag{1}$$

Mặt khác:

$$(1 + i)^{2015} = (\sqrt{2})^{2015}\left(\cos\frac{\pi}{4} + i\sin\frac{\pi}{4}\right)^{2015} = (\sqrt{2})^{2015}\left(\cos\frac{2015\pi}{4} + i\sin\frac{2015\pi}{4}\right) = (\sqrt{2})^{2015}\left(\frac{\sqrt{2}}{2} - i\frac{\sqrt{2}}{2}\right) = 2^{1007} - 2^{1007}i \tag{2}$$

So sánh phần thực và phần ảo của $(1 + i)^{2015}$ trong hai cách tính trên ta được:

$$A = 2^{1007} \quad \text{và} \quad B = -2^{1007}.$$

**Thí dụ 2.** *Tính tổng $C = C_{2015}^0 + C_{2015}^4 + C_{2015}^8 + \dots + C_{2015}^{2012}$.*

**Lời giải.** Xét khai triển $(1 + x)^{2015} = C_{2015}^0 + xC_{2015}^1 + x^2C_{2015}^2 + \dots + x^{2015}C_{2015}^{2015}$ (\*).

Thay $x = 1$ vào đẳng thức (\*) ta được $2^{2015} = C_{2015}^0 + C_{2015}^1 + C_{2015}^2 + \dots + C_{2015}^{2015}$ (1).

Thay $x = -1$ vào đẳng thức (\*) ta được $C_{2015}^0 - C_{2015}^1 + C_{2015}^2 - C_{2015}^3 + \dots - C_{2015}^{2015} = 0 \Leftrightarrow C_{2015}^0 + C_{2015}^2 + \dots + C_{2015}^{2014} = C_{2015}^1 + C_{2015}^3 + \dots + C_{2015}^{2015}$ (2).

Theo thí dụ 1 ta có: $C_{2015}^0 - C_{2015}^2 + C_{2015}^4 - \dots - C_{2015}^{2014} = 2^{1007}$ (3).

Từ (1), (2) và (3) ta có $2C = 2(C_{2015}^0 + C_{2015}^4 + C_{2015}^8 + \dots + C_{2015}^{2012}) = 2^{1007} + 2^{2014}$. Vậy $C = 2^{1006} + 2^{2013}$.

**Thí dụ 3.** *Tính tổng $D = \dfrac{1}{2^{50}}\left(C_{50}^0 - 3C_{50}^2 + 3^2C_{50}^4 - \dots + 3^{24}C_{50}^{48} - 3^{25}C_{50}^{50}\right)$.*

**Lời giải.** Xét khai triển:

$$\begin{aligned}
\left(-\frac{1}{2} + \frac{\sqrt{3}}{2}i\right)^{50} &= \frac{1}{2^{50}}\left[C_{50}^0 - (i\sqrt{3})C_{50}^1 + (i\sqrt{3})^2 C_{50}^2 + \dots - (i\sqrt{3})^{49} C_{50}^{49} + (i\sqrt{3})^{50} C_{50}^{50}\right] \\
&= \frac{1}{2^{50}}\left[C_{50}^0 - (\sqrt{3})^2 C_{50}^2 + (\sqrt{3})^4 C_{50}^4 - \dots - (\sqrt{3})^{46} C_{50}^{46} + (\sqrt{3})^{48} C_{50}^{48} - (\sqrt{3})^{50} C_{50}^{50}\right] \\
&\quad + \frac{1}{2^{50}}\left[-\sqrt{3}\,C_{50}^1 + (\sqrt{3})^3 C_{50}^3 - (\sqrt{3})^5 C_{50}^5 + \dots + (\sqrt{3})^{47} C_{50}^{47} - (\sqrt{3})^{49} C_{50}^{49}\right]i.
\end{aligned}$$

Mặt khác: $\left(-\dfrac{1}{2} + \dfrac{\sqrt{3}}{2}i\right)^{50} = \left(\cos\dfrac{2\pi}{3} + i\sin\dfrac{2\pi}{3}\right)^{50} = \cos\dfrac{100\pi}{3} + i\sin\dfrac{100\pi}{3} = -\dfrac{1}{2} - i\dfrac{\sqrt{3}}{2}$.

So sánh phần thực của số phức $\left(-\dfrac{1}{2} + \dfrac{\sqrt{3}}{2}i\right)^{50}$ trong hai cách tính trên ta được:

$$D = \frac{1}{2^{50}}\left(C_{50}^0 - 3C_{50}^2 + 3^2C_{50}^4 - \dots - 3^{23}C_{50}^{46} + 3^{24}C_{50}^{48} - 3^{25}C_{50}^{50}\right) = -\frac{1}{2}.$$

**Thí dụ 4.** *Tính tổng $E = C_{2015}^0 + C_{2015}^3 + C_{2015}^6 + \dots + C_{2015}^{3k} + \dots + C_{2015}^{2013}$.*

**Lời giải.** Xét khai triển: $(1 + x)^{2015} = C_{2015}^0 + xC_{2015}^1 + x^2C_{2015}^2 + \dots + x^{2015}C_{2015}^{2015}$ (\*).

Thay $x = 1$ vào đẳng thức (\*) ta được $2^{2015} = C_{2015}^0 + C_{2015}^1 + C_{2015}^2 + \dots + C_{2015}^{2015}$ (1).

Thay $x = \varepsilon = -\dfrac{1}{2} - \dfrac{\sqrt{3}}{2}i$ vào đẳng thức (\*) ta được

$$(1 + \varepsilon)^{2015} = (C_{2015}^0 + C_{2015}^3 + \dots + C_{2015}^{2013}) + \varepsilon(C_{2015}^1 + C_{2015}^4 + \dots + C_{2015}^{2014}) + \varepsilon^2(C_{2015}^2 + C_{2015}^5 + \dots + C_{2015}^{2015}) \tag{2}$$

Thay $x = \varepsilon^2$ vào đẳng thức (\*) ta được:

$$(1 + \varepsilon^2)^{2015} = (C_{2015}^0 + C_{2015}^3 + \dots + C_{2015}^{2013}) + \varepsilon^2(C_{2015}^1 + C_{2015}^4 + \dots + C_{2015}^{2014}) + \varepsilon(C_{2015}^2 + C_{2015}^5 + \dots + C_{2015}^{2015}).$$

Cộng vế theo vế (1), (2) và (3) ta được:

$$3E = 2^{2015} + (1 + \varepsilon)^{2015} + (1 + \varepsilon^2)^{2015} = 2^{2015} + \left(\frac{1}{2} - \frac{\sqrt{3}}{2}i\right)^{2015} + \left(\frac{1}{2} + \frac{\sqrt{3}}{2}i\right)^{2015} = 2^{2015} + 1.$$

Vậy $E = \dfrac{2^{2015} + 1}{3}$.

**Thí dụ 5.** *Tính tổng $F = C_{2015}^0 + 3C_{2015}^3 + 6C_{2015}^6 + \dots + 3kC_{2015}^{3k} + \dots + 2013C_{2015}^{2013}$.*

**Lời giải.** Xét khai triển: $(1 + x)^{2015} = C_{2015}^0 + xC_{2015}^1 + x^2C_{2015}^2 + \dots + x^{2015}C_{2015}^{2015}$ (\*).

Đạo hàm hai vế ta được: $2015(1 + x)^{2014} = C_{2015}^1 + 2xC_{2015}^2 + \dots + 2015x^{2014}C_{2015}^{2015}$.

Nhân hai vế với $x$ ta được:

$$2015x(1 + x)^{2014} = xC_{2015}^1 + 2x^2C_{2015}^2 + \dots + 2015x^{2015}C_{2015}^{2015} \tag{**}$$

Thay $x = 1$ vào (\*\*) ta được: $2015 \cdot 2^{2014} = C_{2015}^1 + 2C_{2015}^2 + \dots + 2015C_{2015}^{2015}$ (1).

Thay $x = \varepsilon = -\dfrac{1}{2} - \dfrac{\sqrt{3}}{2}i$ vào (\*\*) ta được:

$$2015\varepsilon(1 + \varepsilon)^{2014} = \varepsilon(C_{2015}^1 + 4C_{2015}^4 + \dots + 2014C_{2015}^{2014}) + \varepsilon^2(2C_{2015}^2 + 5C_{2015}^5 + \dots + 2015C_{2015}^{2015}) + (3C_{2015}^3 + 6C_{2015}^6 + \dots + 2013C_{2015}^{2013}) \tag{2}$$

Thay $x = \varepsilon^2$ vào (\*\*) ta được:

$$2015\varepsilon^2(1 + \varepsilon^2)^{2014} = \varepsilon(2C_{2015}^2 + 5C_{2015}^5 + \dots + 2015C_{2015}^{2015}) + \varepsilon^2(C_{2015}^1 + 4C_{2015}^4 + 7C_{2015}^7 + \dots + 2014C_{2015}^{2014}) + (3C_{2015}^3 + 6C_{2015}^6 + \dots + 2013C_{2015}^{2013}) \tag{3}$$

Cộng vế theo vế của các đẳng thức (1), (2), (3) ta được:

$$2015\left[2^{2014} + \varepsilon(1 + \varepsilon)^{2014} + \varepsilon^2(1 + \varepsilon^2)^{2014}\right] = 3(F - C_{2015}^0).$$

Mặt khác: $\varepsilon + 1 = -\varepsilon^2$, $1 + \varepsilon^2 = -\varepsilon$. Dẫn đến $(1 + \varepsilon)^{2014} = \varepsilon^2$, $(1 + \varepsilon^2)^{2014} = \varepsilon$. Vậy

$$F = \frac{2015 \cdot 2^{2014} + 4033}{3}.$$

#### 3. Bài tập vận dụng

Tính các tổng sau:

1. $S_1 = C_{2015}^0 - 3C_{2015}^2 + 5C_{2015}^4 - 7C_{2015}^6 + \dots - 2015C_{2015}^{2014}$.
2. $S_2 = 2C_{2015}^1 - 4C_{2015}^3 + 6C_{2015}^5 - 8C_{2015}^7 + \dots - 2016C_{2015}^{2015}$.
3. $S_3 = C_{40}^0 + 4C_{40}^3 + 7C_{40}^6 + 10C_{40}^9 + \dots + 40C_{40}^{39}$.
4. $S_4 = 1C_{2015}^1 - 3^2C_{2015}^3 + 5^2C_{2015}^5 - 7^2C_{2015}^7 + \dots - 2015^2C_{2015}^{2015}$.
5. $S_5 = 2^2C_{2015}^2 - 4^2C_{2015}^4 + 6^2C_{2015}^6 - 8^2C_{2015}^8 + \dots + 2014^2C_{2015}^{2014}$.
6. $S_6 = C_{2015}^1 + C_{2015}^5 + C_{2015}^9 + \dots + C_{2015}^{2013}$.
