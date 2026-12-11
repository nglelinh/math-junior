---
layout: thtt_article
title: "Tính giá trị của biểu thức nhiều biến có điều kiện"
slug: "03-tinh-gia-tri-cua-bieu-thuc-nhieu-bien-co-dieu-kien"
section: "Dành cho Trung học cơ sở"
author: "Phan Mạnh Hà (GV THPT Nam Yên Thành, Nghệ An)"
issue: 400
month: "10"
year: 2010
magazine_pages: "2–3, 12"
pages: "2–3, 12"
lang: vi
permalink: /thtt/400/03-tinh-gia-tri-cua-bieu-thuc-nhieu-bien-co-dieu-kien/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/400/photos/header-thcs.webp' | relative_url }}" alt="Dành cho Trung học cơ sở">
</figure>

Để xác định giá trị của biểu thức nhiều biến có điều kiện, ta có thể sử dụng phương pháp phân tích từ điều kiện đã cho, phương pháp hệ số bất định hay phương pháp hình học. Sau đây là một số thí dụ minh họa.

### 1. Phương pháp phân tích

**Thí dụ 1.** *Cho các số thực dương $x, y$ thỏa mãn $7x^2 - 13xy - 2y^2 = 0 \quad (1)$. Tính giá trị biểu thức $A = \dfrac{2x - 6y}{7x + 4y}$.*

**Lời giải.** Ta có $(1) \Leftrightarrow (7x + y)(x - 2y) = 0 \Leftrightarrow x = 2y$ (do $x, y > 0$). Thay vào biểu thức $A$, thu được

$$A = \frac{2 \cdot 2y - 6y}{7 \cdot 2y + 4y} = \frac{-2y}{18y} = -\frac{1}{9}. \quad \text{Vậy } A = -\frac{1}{9}. \quad \square$$

**Thí dụ 2.** *Cho các số thực dương $x, y$ thỏa mãn $\begin{cases} \dfrac{2010}{x} + 1 = \dfrac{2010}{y} \\ x + 2y = 2345 \end{cases} (2)$. Tính giá trị biểu thức $B = \dfrac{x}{y}$.*

**Lời giải.** Đặt $a = \dfrac{2010}{x}$, $b = \dfrac{2010}{y}$ với $a, b > 0$. Từ $(2)$ suy ra

$$\begin{cases} a + 1 = b \\ \dfrac{1}{a} + \dfrac{2}{b} = \dfrac{7}{6} \end{cases} \Rightarrow \frac{1}{a} + \frac{2}{a + 1} = \frac{7}{6} \Leftrightarrow 7a^2 - 11a - 6 = 0 \Leftrightarrow a = 2 \text{ (do } a > 0\text{)}.$$

Vậy $B = \dfrac{x}{y} = \dfrac{b}{a} = \dfrac{3}{2}$. $\square$

**Thí dụ 3.** *Cho các số thực khác không $x, y, z, t$ thỏa mãn*

$$\begin{cases} 5x = 3y = \dfrac{5}{2}z & (3) \\ \dfrac{t}{x} - \dfrac{t}{y} + \dfrac{t}{z} = \dfrac{9}{10} & (3') \end{cases}$$

*Tính giá trị biểu thức $C = \dfrac{t^2}{xy} + \dfrac{t^2}{yz} + \dfrac{t^2}{zx}$.*

**Lời giải.** Từ $(3)$, ta có $y = \dfrac{5}{3}x$, $z = 2x$. Từ $(3')$, suy ra $\dfrac{t}{x} - \dfrac{t}{\frac{5}{3}x} + \dfrac{t}{2x} = \dfrac{9}{10} \Rightarrow t = x$. Từ đó

$$C = \frac{x^2}{xy} + \frac{x^2}{yz} + \frac{x^2}{zx} = \frac{x}{y} + \frac{x}{y}\cdot\frac{x}{z} + \frac{x}{z} = \frac{3}{5} + \frac{3}{5}\cdot\frac{1}{2} + \frac{1}{2} = \frac{7}{5}. \quad \square$$

### 2. Phương pháp hệ số bất định

**Thí dụ 4.** *Cho các số thực $x, y, z$ thỏa mãn $\begin{cases} (x - y)(x + y) = z^2 \\ 4y^2 = 5 + 7z^2 \end{cases} (4)$. Tính giá trị biểu thức $D = 2x^2 + 10y^2 - 23z^2$.*

**Lời giải.** Ta có $(4) \Leftrightarrow \begin{cases} x^2 - y^2 - z^2 = 0 \\ 4y^2 - 7z^2 = 5. \end{cases}$

Giả sử $a, b$ là các số thực thỏa mãn

$$a(x^2 - y^2 - z^2) + b(4y^2 - 7z^2) = 2x^2 + 10y^2 - 23z^2 \Leftrightarrow ax^2 + (4b - a)y^2 - (7b + a)z^2 = 2x^2 + 10y^2 - 23z^2$$

$$\Leftrightarrow \begin{cases} a = 2 \\ 4b - a = 10 \\ 7b + a = 23 \end{cases} \Leftrightarrow \begin{cases} a = 2 \\ b = 3. \end{cases}$$

Vậy $D = 2(x^2 - y^2 - z^2) + 3(4y^2 - 7z^2) = 2 \cdot 0 + 3 \cdot 5 = 15$. $\square$

**Thí dụ 5.** *Cho các số thực dương $x, y, z, t$ thỏa mãn $\begin{cases} \dfrac{t}{x + 2y + 2z} = 1 \\ \dfrac{t}{z - 3x} = \dfrac{1}{2} \end{cases} (5)$. Tính giá trị biểu thức $E = \dfrac{t}{x + 8y + 9z}$.*

**Lời giải.** $(5) \Leftrightarrow \begin{cases} \dfrac{x}{t} + 2\cdot\dfrac{y}{t} + 2\cdot\dfrac{z}{t} = 1 \\ -3\cdot\dfrac{x}{t} + \dfrac{z}{t} = 2. \end{cases}$ Ta thấy $\dfrac{1}{E} = \dfrac{x}{t} + 8\cdot\dfrac{y}{t} + 9\cdot\dfrac{z}{t}$.

Giả sử $a, b$ là các số thực thỏa mãn

$$a\left(\frac{x}{t} + 2\cdot\frac{y}{t} + 2\cdot\frac{z}{t}\right) + b\left(-3\cdot\frac{x}{t} + \frac{z}{t}\right) = \frac{x}{t} + 8\cdot\frac{y}{t} + 9\cdot\frac{z}{t}$$

$$\Leftrightarrow \begin{cases} a - 3b = 1 \\ 2a = 8 \\ 2a + b = 9 \end{cases} \Leftrightarrow \begin{cases} a = 4 \\ b = 1 \end{cases} \Rightarrow \frac{1}{E} = 4 \cdot 1 + 1 \cdot 2 = 6.$$

Vậy $E = \dfrac{1}{6}$. $\square$

### 3. Phương pháp hình học

**Thí dụ 6.** *Cho các số thực dương $x, y, z$ thỏa mãn $\begin{cases} x^2 + y^2 = 9 \\ y^2 + z^2 = 16 \\ y^2 = xz \end{cases} (6)$. Tính giá trị biểu thức $G = xy + yz$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/400/figures/03-hinh-1.svg' | relative_url }}" alt="Hình 1 — Tam giác vuông ABC với BA=3, BC=4">
  <figcaption>Hình 1</figcaption>
</figure>

**Lời giải.** (Hình 1). Xét tam giác $ABC$ vuông tại $B$ có $BC = 4$, $BA = 3$ và đường cao $BD$. Đặt $BD = y$, $DA = x$ và $DC = z$. Ta thấy $x, y, z$ thỏa mãn hệ điều kiện $(6)$. Từ đó

$$G = xy + yz = (x + z)y = 2S_{ABC} = 3 \cdot 4 = 12. \quad \text{Vậy } G = 12. \quad \square$$

**Thí dụ 7.** *Cho các số thực $x, y, z$ với $y > 0$ thỏa mãn $\begin{cases} x + y^2 = \dfrac{29}{4} \\ y^2 - z = 2 \\ y^2 = \sqrt{x - 1}\cdot\sqrt{2 - z} \end{cases} (7)$. Tính giá trị biểu thức $H = y(\sqrt{x - 1} + \sqrt{2 - z})$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/400/figures/03-hinh-2.svg' | relative_url }}" alt="Hình 2 — Tam giác vuông ABC với AB=5/2, BC=2">
  <figcaption>Hình 2</figcaption>
</figure>

**Lời giải.** (Hình 2). Từ $(7)$ suy ra $x > 1$ và $z < 2$. Ta viết hệ $(7)$ dưới dạng

$$\begin{cases} (\sqrt{x - 1})^2 + y^2 = \dfrac{25}{4} \\ y^2 + (\sqrt{2 - z})^2 = 4 \\ y^2 = \sqrt{x - 1}\cdot\sqrt{2 - z}. \end{cases}$$

Xét tam giác $ABC$ vuông tại $B$, đường cao $BD$ với $AB = \dfrac{5}{2}$, $BC = 2$. Đặt $BD = y$, $AD = \sqrt{x - 1}$, $CD = \sqrt{2 - z}$. Rõ ràng $x, y, z$ thỏa mãn hệ trên. Từ đó $H = y(\sqrt{x - 1} + \sqrt{2 - z}) = 2S_{ABC} = 2\cdot\dfrac{1}{2}\cdot\dfrac{5}{2}\cdot 2 = 5$. Vậy $H = 5$. $\square$

**Thí dụ 8.** *Cho các số thực dương $x, y, z$ thỏa mãn $\begin{cases} y^2 + z^2 = 50 \\ x^2 + xy + \dfrac{y^2}{2} = 169 \\ x^2 + xz + \dfrac{z^2}{2} = 144 \end{cases} (8)$. Tính giá trị biểu thức $K = xy + yz + zx$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/400/figures/03-hinh-3.svg' | relative_url }}" alt="Hình 3 — Tam giác vuông ABC với AC=5, BC=12, AB=13">
  <figcaption>Hình 3</figcaption>
</figure>

**Lời giải.** (Hình 3, tiếp trang 12). Ta viết lại hệ $(8)$ dưới dạng

$$\begin{cases} \dfrac{y^2}{2} + \dfrac{z^2}{2} = 5^2 \\ x^2 + xy + \dfrac{y^2}{2} = 13^2 \\ x^2 + xz + \dfrac{z^2}{2} = 12^2. \end{cases}$$

Xét tam giác $ABC$ vuông tại $C$ với $AB = 13$, $AC = 5$, $BC = 12$. Gọi $O$ là điểm nằm trong tam giác $ABC$ thỏa mãn $\widehat{AOC} = 90^\circ$; $\widehat{BOC} = 135^\circ$. Đặt $OB = x$; $OA = \dfrac{y}{\sqrt{2}}$ và $OC = \dfrac{z}{\sqrt{2}}$. Ta kiểm tra được $x, y, z$ thỏa mãn hệ điều kiện trên.

Ta có $S_{AOB} = \dfrac{1}{4}xy$; $S_{AOC} = \dfrac{1}{4}yz$; $S_{BOC} = \dfrac{1}{4}zx$. Từ đó suy ra

$$K = xy + yz + zx = 4(S_{AOB} + S_{AOC} + S_{BOC}) = 4S_{ABC} = 4 \cdot \frac{1}{2} \cdot 5 \cdot 12 = 120. \quad \text{Vậy } K = 120. \quad \square$$

### Bài tập luyện tập

1. Cho các số thực dương $x, y, z$ và $x > y$ thỏa mãn $\begin{cases} \dfrac{z}{x} + \dfrac{z}{y} = 6 \\ \dfrac{z}{x + y} = \dfrac{4}{3}. \end{cases}$ Hãy tính giá trị của $M = \dfrac{z}{x - y}$. *(ĐS. $M = 4$).*

2. Cho các số thực dương $x, y, z, t, s$ thỏa mãn $\begin{cases} \dfrac{s}{x + y + z} = \dfrac{1}{4} \\ \dfrac{2s}{x + 2y - t} = \dfrac{1}{3} \\ \dfrac{s}{2x - y - z + t} = 1. \end{cases}$ Hãy tính giá trị của $N = \dfrac{7x - 4z + t}{s}$. *(ĐS. $N = 11$).*

3. Cho các số thực dương $x, y, z$ thỏa mãn $\begin{cases} x^2 + xy + \dfrac{y^2}{3} = 25 \\ \dfrac{y^2}{3} + z^2 = 9 \\ z^2 + xz + x^2 = 16. \end{cases}$ Hãy tính giá trị của $P = xy + 2yz + 3xz$. *(ĐS. $P = 24\sqrt{3}$).*
