---
layout: thtt_article
title: "Ứng dụng về tính chất của dãy tỉ số bằng nhau"
slug: 01-ung-dung-ve-tinh-chat-cua-day-ti-so-bang-nhau
section: "Dành cho Trung học cơ sở"
author: "Vũ Hữu Chín (GV THCS Hồng Bàng, Hải Phòng)"
issue: 470
month: "08"
year: 2016
magazine_pages: "1–3"
pages: [3, 4, 5]
lang: vi
permalink: /thtt/470/01-ung-dung-ve-tinh-chat-cua-day-ti-so-bang-nhau/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/470/photos/header-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho Trung học cơ sở">
</figure>

*Các bài toán về tính chất dãy tỉ số bằng nhau, học sinh được học ở năm học lớp 7. Các bài toán về dãy tỉ số bằng nhau được ứng dụng nhiều trong việc giải các bài toán thực tế. Việc lựa chọn cách giải tùy thuộc vào giả thiết của từng bài toán giúp cho học sinh biết cách làm các bài toán tương tự, đồng thời củng cố các kiến thức cơ bản mà học sinh đã được học.*

Tính chất của dãy tỉ số bằng nhau là:

Cho $n$ tỉ số bằng nhau: $\dfrac{a_1}{b_1} = \dfrac{a_2}{b_2} = \dfrac{a_3}{b_3} = \dots = \dfrac{a_n}{b_n}$ thì

$$\frac{a_k}{b_k} = \frac{a_1 + a_2 + a_3 + \dots + a_n}{b_1 + b_2 + b_3 + \dots + b_n} = \frac{x_1 a_1 + x_2 a_2 + x_3 a_3 + \dots + x_n a_n}{x_1 b_1 + x_2 b_2 + x_3 b_3 + \dots + x_n b_n},$$

$n \in \mathbb{N},\; n \ge 2,\; x_i \ne 0,\; i, k \in \{1, 2, 3, \dots, n\}$.

## Dạng 1. Vận dụng tính chất dãy tỉ số bằng nhau để tìm các giá trị

### Bài toán 1.1
Cho $x, y, z$ thỏa mãn $\dfrac{2}{x} = \dfrac{3}{y} = \dfrac{1}{z}$. Tìm $x, y, z$ trong các trường hợp:

a) $2x - 3y + 4z = 5$.  
b) $x^2 y^2 z^2 = 36$.

**Lời giải.**

a) *Cách 1.* Từ $\dfrac{2}{x} = \dfrac{3}{y} = \dfrac{1}{z} \Rightarrow \dfrac{x}{2} = \dfrac{y}{3} = \dfrac{z}{1}$.

Đặt $\dfrac{x}{2} = \dfrac{y}{3} = \dfrac{z}{1} = k \Rightarrow x = 2k,\; y = 3k,\; z = k$.

Thay vào $2x - 3y + 4z = 5$, suy ra:

$$2 \cdot 2k - 3 \cdot 3k + 4k = 5 \Leftrightarrow k = -5.$$

Do đó: $x = -10,\; y = -15,\; z = -5$.

*Cách 2.* Áp dụng tính chất dãy tỉ số bằng nhau có

$$\frac{2}{x} = \frac{3}{y} = \frac{1}{z} = \frac{4}{2x} = \frac{9}{3y} = \frac{4}{4z} = \frac{4 - 9 + 4}{2x - 3y + 4z} = \frac{-1}{5}.$$

Suy ra: $x = -10,\; y = -15,\; z = -5$.

b) *Cách 1.* Từ $\dfrac{2}{x} = \dfrac{3}{y} = \dfrac{1}{z} \Rightarrow \dfrac{x}{2} = \dfrac{y}{3} = \dfrac{z}{1}$.

Đặt $\dfrac{x}{2} = \dfrac{y}{3} = \dfrac{z}{1} = k \Rightarrow x = 2k,\; y = 3k,\; z = k$.

Thay vào $x^2 y^2 z^2 = 36$ ta được:

$$(2k)^2 (3k)^2 k^2 = 36 \Leftrightarrow k^6 = 1 \Leftrightarrow k = \pm 1.$$

- Với $k = 1$, suy ra: $x = 2,\; y = 3,\; z = 1$.
- Với $k = -1$, suy ra: $x = -2,\; y = -3,\; z = -1$.

Vậy các bộ $(x; y; z)$ là $(2; 3; 1), (-2; -3; -1)$.

*Cách 2.* Từ $\dfrac{2}{x} = \dfrac{3}{y} = \dfrac{1}{z} \Rightarrow \dfrac{4}{x^2} = \dfrac{9}{y^2} = \dfrac{1}{z^2}$

$$\Rightarrow \left(\frac{4}{x^2}\right)^3 = \frac{4}{x^2} \cdot \frac{9}{y^2} \cdot \frac{1}{z^2} = \frac{36}{x^2 \cdot y^2 \cdot z^2} = \frac{36}{36} = 1.$$

Suy ra $\left(\dfrac{4}{x^2}\right)^3 = 1 \Leftrightarrow \dfrac{4}{x^2} = 1 \Leftrightarrow x = \pm 2$.

- Với $x = 2$, suy ra $y = 3,\; z = 1$.
- Với $x = -2$, suy ra $y = -3,\; z = -1$.

*Nhận xét.* Trong phần a), phần b) cách 1 đặt dãy tỉ số bằng nhau bằng $k$, rồi rút $x, y, z$ theo $k$. Sau đó thay vào đề bài. Trong cách 2 sử dụng tính chất của dãy tỉ số bằng nhau thì sẽ nhanh hơn.

---

### Bài toán 1.2
Tìm cặp số $x, y$ thỏa mãn:

$$\frac{5x + 3}{9} = \frac{3y - 8}{5} = \frac{5x + 9y - 21}{8x}.$$

**Lời giải.**

*Cách 1.*

- Xét $5x + 9y - 21 = 0$, thì $x = -\dfrac{3}{5},\; y = \dfrac{8}{3}$ thỏa mãn đề bài.
- Xét $5x + 9y - 21 \ne 0$, thì $x \ne -\dfrac{3}{5},\; y \ne \dfrac{8}{3}$. Theo tính chất dãy tỉ số bằng nhau:

$$\frac{5x + 3}{9} = \frac{3y - 8}{5} = \frac{9y - 24}{15} = \frac{5x + 9y - 21}{24} = \frac{5x + 9y - 21}{8x}.$$

Suy ra: $x = 3,\; y = 6$. Vậy các cặp $(x; y)$ là: $\left(-\dfrac{3}{5}; \dfrac{8}{3}\right), (3; 6)$.

*Cách 2.* Đặt $\dfrac{5x + 3}{9} = \dfrac{3y - 8}{5} = \dfrac{5x + 9y - 21}{8x} = k$.

Suy ra: $5x = 9k - 3,\; 3y = 5k + 8,\; 5x + 9y - 21 = 8kx \Rightarrow 8k(x - 3) = 0 \Rightarrow k = 0$ hoặc $x = 3$.

- Với $k = 0$, suy ra $(x; y) = \left(-\dfrac{3}{5}; \dfrac{8}{3}\right)$.
- Với $x = 3$, suy ra $(x; y) = (3; 6)$.

Vậy các cặp $(x; y)$ là: $\left(-\dfrac{3}{5}; \dfrac{8}{3}\right), (3; 6)$.

*Nhận xét.* Trong cách giải 1, áp dụng tính chất của dãy tỉ số bằng nhau dễ xảy ra sai sót là xét thiếu trường hợp. Cách giải 2 đã khắc phục được khả năng xét thiếu trường hợp.

---

### Bài toán 1.3
Tìm $x, y, z$ biết:

$$\frac{x}{y + z + 1} = \frac{y}{x + z + 1} = \frac{z}{x + y - 2} = x + y + z.$$

**Lời giải.** Xét $x = 0$, từ đề bài suy ra $y = z = 0$. Bộ $(x; y; z)$ là $(0; 0; 0)$ thỏa mãn.

Xét $x \ne 0 \Rightarrow y, z, x + y + z \ne 0$. Theo tính chất dãy tỉ số bằng nhau, ta có:

$$\frac{x}{y + z + 1} = \frac{y}{x + z + 1} = \frac{z}{x + y - 2} = x + y + z = \frac{x + y + z}{(y + z + 1) + (x + z + 1) + (x + y - 2)} = \frac{x + y + z}{2(x + y + z)} = \frac{1}{2}$$

(vì $x + y + z \ne 0$).

Do đó $x + y + z = 0{,}5$, thay kết quả này vào đề bài ta được:

$$\frac{x}{0{,}5 - x + 1} = \frac{y}{0{,}5 - y + 1} = \frac{z}{0{,}5 - z - 2} = 0{,}5$$

$$\Leftrightarrow \frac{x}{1{,}5 - x} = \frac{y}{1{,}5 - y} = \frac{z}{-1{,}5 - z} = 0{,}5.$$

Vậy bộ $(x, y, z)$ là: $(0; 0; 0),\; \left(\dfrac{1}{2}; \dfrac{1}{2}; -\dfrac{1}{2}\right)$.

*Nhận xét.* Trong lời giải trên xét trường hợp $x = 0$, từ đó tìm được bộ giá trị $(x; y; z)$. Sau đó xét trường hợp $x \ne 0$. Trong quá trình giải bài toán 1.3, một số em hay xét thiếu trường hợp $x = 0$.

---

### Bài toán 1.4
Cho $\dfrac{1}{x} + \dfrac{1}{y} + \dfrac{1}{z} = 3$ và $2x = -3y = 4z$. Tìm $x, y, z$.

**Lời giải.**

*Cách 1.* Từ $2x = -3y = 4z$

$$\Leftrightarrow \frac{2}{\frac{1}{x}} = \frac{-3}{\frac{1}{y}} = \frac{4}{\frac{1}{z}} = \frac{2 - 3 + 4}{\frac{1}{x} + \frac{1}{y} + \frac{1}{z}} = \frac{3}{3} = 1.$$

Suy ra: $2x = 1 \Rightarrow x = \dfrac{1}{2}$; $-3y = 1 \Rightarrow y = -\dfrac{1}{3}$; $4z = 1 \Rightarrow z = \dfrac{1}{4}$.

Vậy bộ $(x, y, z)$ là $\left(\dfrac{1}{2}; \dfrac{-1}{3}; \dfrac{1}{4}\right)$.

*Cách 2.* Đặt $2x = -3y = 4z = \dfrac{1}{k}$ $\Rightarrow \dfrac{1}{x} = 2k,\; \dfrac{1}{y} = -3k,\; \dfrac{1}{z} = 4k$. Thay vào $\dfrac{1}{x} + \dfrac{1}{y} + \dfrac{1}{z} = 3$, suy ra $2k - 3k + 4k = 3 \Leftrightarrow k = 1$.

Suy ra: $x = \dfrac{1}{2},\; y = \dfrac{-1}{3},\; z = \dfrac{1}{4}$.

*Nhận xét.* Trong cách giải 1 cần xuất hiện dãy tỉ số bằng nhau phù hợp để kết hợp với điều kiện đề bài. Từ đó vận dụng tính chất dãy tỉ số bằng nhau để giải bài toán. Cách giải 2 đặt dãy tỉ số bằng nhau bằng $\dfrac{1}{k}$, từ đó biểu diễn $x, y, z$ theo $k$ để giải bài toán.

---

### Bài toán 1.5
Tìm các số $x, y, z$ thỏa mãn:

$$\frac{xy}{2y + 4x} = \frac{yz}{4z + 6y} = \frac{zx}{6x + 2z} = \frac{x^2 + y^2 + z^2}{2^2 + 4^2 + 6^2}.$$

**Lời giải.**

- Xét $x = 0$, từ đề bài suy ra $y = z = 0$. Suy ra $2y + 4x = 0$ (vô lí).
- Do đó $x, y, z \ne 0$, từ đề bài suy ra

$$\frac{2y + 4x}{xy} = \frac{4z + 6y}{yz} = \frac{6x + 2z}{zx} = \frac{2^2 + 4^2 + 6^2}{x^2 + y^2 + z^2}$$

$$\Leftrightarrow \frac{2}{x} + \frac{4}{y} = \frac{4}{y} + \frac{6}{z} = \frac{6}{z} + \frac{2}{x} = \frac{2^2 + 4^2 + 6^2}{x^2 + y^2 + z^2}. \tag{1}$$

Suy ra $\dfrac{2}{x} = \dfrac{4}{y} = \dfrac{6}{z} \Leftrightarrow \dfrac{1}{x} = \dfrac{2}{y} = \dfrac{3}{z}$.

Từ $(1)$ suy ra $2 \cdot \dfrac{2}{x} = 2 \cdot \dfrac{4}{y} = 2 \cdot \dfrac{6}{z} = \dfrac{2^2(1^2 + 2^2 + 3^2)}{x^2 + y^2 + z^2}$

$$\Leftrightarrow \frac{1}{x} = \frac{2}{y} = \frac{3}{z} = \frac{1^2 + 2^2 + 3^2}{x^2 + y^2 + z^2}. \tag{2}$$

Đặt $\dfrac{1}{x} = \dfrac{2}{y} = \dfrac{3}{z} = k$

$$\Rightarrow k^2 = \frac{1^2}{x^2} = \frac{2^2}{y^2} = \frac{3^2}{z^2} = \frac{1^2 + 2^2 + 3^2}{x^2 + y^2 + z^2}.$$

Thay vào $(2)$ suy ra:

$$k = k^2 \Leftrightarrow k(k - 1) = 0 \Leftrightarrow k - 1 = 0 \overset{\text{do } k \ne 0}{\Longleftrightarrow} k = 1.$$

Suy ra $x = 1,\; y = 2,\; z = 3$.

*Nhận xét.* Trong lời giải bài toán trên cần xét trường hợp $x = 0$ và $x \ne 0$, từ đó xuất hiện dãy tỉ số bằng nhau đơn giản hơn. Vận dụng tính chất dãy tỉ số bằng nhau để giải bài toán.

## Dạng 2. Tính giá trị biểu thức

### Bài toán 2.1
Cho tỉ lệ thức:

$$\frac{x + y}{x + z} = \frac{x - y}{x - z} \quad (x \ne \pm z;\; x \ne 0;\; z \ne 0).$$

Tính $M = \dfrac{2014y^2 + 2015yz + 2016z^2}{2015y^2 + 2016yz + 2017z^2}$.

**Lời giải.** Từ tỉ lệ thức

$$k = \frac{x + y}{x + z} = \frac{x - y}{x - z} = \frac{(x + y) + (x - y)}{(x + z) + (x - z)} = \frac{2x}{2x} = 1.$$

$\Rightarrow x + y = x + z \Rightarrow y = z$. Do đó

$$M = \frac{2014y^2 + 2015yy + 2016y^2}{2015y^2 + 2016yy + 2017y^2} = \frac{6045y^2}{6048y^2} = \frac{2015}{2016}.$$

*Nhận xét.* Trong bài toán trên có thể thay đề bài bằng việc tính giá trị biểu thức $M$ bằng việc so sánh $M$ với $1$.

---

### Bài toán 2.2
Cho $x = \dfrac{a + b}{c} = \dfrac{b + c}{a} = \dfrac{c + a}{b}$ $(a, b, c \ne 0)$. Tính $A = (x^2 - x + 1)^{10}$.

**Lời giải.**

- Xét $a + b + c = 0$, nên $a + b = -c$.

Suy ra $x = \dfrac{a + b}{c} = \dfrac{-c}{c} = -1$.

Do đó $A = (1^2 + 1 + 1)^{10} = 3^{10} = 59049$.

- Xét $a + b + c \ne 0$. Theo tính chất dãy tỉ số bằng nhau, ta có:

$$x = \frac{a + b}{c} = \frac{b + c}{a} = \frac{c + a}{b} = \frac{(a + b) + (b + c) + (c + a)}{c + a + b} = \frac{2(a + b + c)}{a + b + c} = 2.$$

Suy ra $A = (2^2 - 2 + 1)^{10} = 3^{10} = 59049$.

Vậy trong mọi trường hợp đều có $A = 59049$.

*Nhận xét.* Trong khi giải bài toán trên nếu áp dụng tính chất của dãy tỉ số bằng nhau phải xét đủ các trường hợp.

---

### Bài toán 2.3
Cho dãy tỉ số bằng nhau:

$$\frac{2x + y + z + t}{x} = \frac{x + 2y + z + t}{y} = \frac{x + y + 2z + t}{z} = \frac{x + y + z + 2t}{t}.$$

Tính giá trị biểu thức:

$$P = \frac{x + y}{z + t} + \frac{y + z}{t + x} + \frac{z + t}{x + y} + \frac{t + x}{y + z}.$$

**Lời giải.**

*Cách 1.* Từ giả thiết, ta có

$$\frac{x + y + z + t}{x} = \frac{x + y + z + t}{y} = \frac{x + y + z + t}{z} = \frac{x + y + z + t}{t}.$$

- Nếu $x + y + z + t \ne 0$ thì $x = y = z = t$, khi đó $P = 1 + 1 + 1 + 1 = 4$.
- Nếu $x + y + z + t = 0$ thì $x + y = -(z + t)$; $y + z = -(t + x)$; $z + t = -(x + y)$; $t + x = -(y + z)$. Khi đó $P = (-1) + (-1) + (-1) + (-1) = -4$.

Vậy $P = 4$ hoặc $P = -4$.

*Cách 2.* Đặt

$$\frac{2x + y + z + t}{x} = \frac{x + 2y + z + t}{y} = \frac{x + y + 2z + t}{z} = \frac{x + y + z + 2t}{t} = k.$$

Suy ra $2x + y + z + t = kx$; $x + 2y + z + t = ky$; $x + y + 2z + t = kz$; $x + y + z + 2t = kt$.

Cộng các đẳng thức có:

$$5(x + y + z + t) = k(x + y + z + t) \Leftrightarrow (x + y + z + t)(k - 5) = 0.$$

- Nếu $x + y + z + t \ne 0$ thì $k = 5$, suy ra $x + y + z + t = 4x = 4y = 4z = 4t \Leftrightarrow x = y = z = t$, khi đó $P = 1 + 1 + 1 + 1 = 4$.
- Nếu $x + y + z + t = 0$ thì $x + y = -(z + t)$; $y + z = -(t + x)$; $z + t = -(x + y)$; $t + x = -(y + z)$. Khi đó $P = (-1) + (-1) + (-1) + (-1) = -4$.

Vậy $P = 4$ hoặc $P = -4$.

*Nhận xét.* Bài toán trên đưa ra 2 cách giải. Trong cách giải 1 vận dụng tính chất dãy tỉ số bằng nhau, cần chú ý xét đủ các trường hợp.

---

### Bài toán 2.4
Cho $x, y, z > 0$ và dãy tỉ số bằng nhau:

$$\frac{2y + z - x}{x} = \frac{2z - y + x}{y} = \frac{2x + y - z}{z}.$$

Tính $P = \dfrac{(3x - 2y)(3y - 2z)(3z - 2x)}{(3x - z)(3y - x)(3z - y)}$.

**Lời giải.** Từ giả thiết

$$\frac{2y + z - x}{x} = \frac{2z - y + x}{y} = \frac{2x + y - z}{z} = \frac{2x + 2y + 2z}{x + y + z} = \frac{y + 3z}{x + y} = \frac{x + 3y}{x + z} = \frac{z + 3x}{y + z} = 2$$

$$\Rightarrow \begin{cases} y + 3z = 2x + 2y \\ x + 3y = 2x + 2z \\ z + 3x = 2y + 2z \end{cases} \Leftrightarrow \begin{cases} y = 3z - 2x \\ x = 3y - 2z \\ z = 3x - 2y \end{cases} \Leftrightarrow \begin{cases} 2x = 3z - y \\ 2z = 3y - x \\ 2y = 3x - z \end{cases}$$

$$\Rightarrow P = \frac{(3x - 2y)(3y - 2z)(3z - 2x)}{(3x - z)(3y - x)(3z - y)} = \frac{x \cdot z \cdot y}{2y \cdot 2z \cdot 2x} = \frac{1}{8}.$$

*Nhận xét.* Trong quá trình giải bài toán trên cần vận dụng tính chất dãy tỉ số bằng nhau một cách phù hợp khi kết hợp 2 hoặc 3 tỉ số bằng nhau.

*(Kỳ sau đăng tiếp)*
