---
layout: thtt_article
title: "Khai thác bài toán gốc"
slug: "09-khai-thac-bai-toan-goc"
section: "Khai thác bài toán thế nào?"
author: "Hoàng Trọng Tài (GV THCS Mỹ Lộc, Can Lộc, Hà Tĩnh)"
issue: 535
month: 1
year: 2022
magazine_pages: "40–42"
pages: "40–42"
lang: vi
permalink: /thtt/535/09-khai-thac-bai-toan-goc/
---

Trong giải toán việc nắm chắc "bài toán gốc" là rất quan trọng, nó giúp các em học sinh hình thành kỹ năng giải toán rất linh hoạt và giải quyết được rất nhiều bài toán khó.

**Bài toán gốc.** *Cho $a, b, c$ khác $0$ và thỏa mãn $\dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c} = \dfrac{1}{a + b + c}$. Chứng minh rằng $(a + b)(b + c)(c + a) = 0$.*

**Lời giải.** Ta có:
$$\frac{1}{a} + \frac{1}{b} + \frac{1}{c} = \frac{1}{a + b + c} \Rightarrow \left(\frac{1}{a} + \frac{1}{b}\right) + \left(\frac{1}{c} - \frac{1}{a + b + c}\right) = 0$$
$$\Rightarrow \frac{a + b}{ab} + \frac{a + b}{c(a + b + c)} = 0 \Rightarrow (a + b)\left[\frac{1}{ab} + \frac{1}{c(a + b + c)}\right] = 0$$
$$\Rightarrow (a + b)(ac + bc + c^2 + ab) = 0 \Rightarrow (a + b)[a(b + c) + c(b + c)] = 0 \Rightarrow (a + b)(b + c)(c + a) = 0.$$

Chúng ta sẽ sử dụng bài toán gốc này để giải các bài toán sau một cách dễ dàng!

**Bài toán 1.** *Chứng minh rằng nếu có $x + y + z = 2021$ và $\dfrac{1}{x} + \dfrac{1}{y} + \dfrac{1}{z} = \dfrac{1}{2021}$ thì tồn tại một trong ba số $x, y, z$ bằng $2021$.*

**Lời giải.** Từ $x + y + z = 2021$ và $\dfrac{1}{x} + \dfrac{1}{y} + \dfrac{1}{z} = \dfrac{1}{2021}$, suy ra: $\dfrac{1}{x} + \dfrac{1}{y} + \dfrac{1}{z} = \dfrac{1}{x + y + z} \Rightarrow (x + y)(y + z)(z + x) = 0$ (theo kết quả bài toán gốc)
$$\Rightarrow \left[\begin{array}{l} x + y = 0 \\ y + z = 0 \\ z + x = 0 \end{array}\right. \Rightarrow \left[\begin{array}{l} z = 2021 \\ x = 2021 \\ y = 2021 \end{array}\right. \quad (\text{vì } x + y + z = 2021).$$

Vậy tồn tại một trong ba số $x, y, z$ bằng $2021$.

**Bài toán 2.** *Cho $a, b, c$ khác $0$ thỏa mãn: $(a + b + c)\left(\dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c}\right) = 1$. Tính $Q = (a^{2017} + b^{2017})(b^{2019} + c^{2019})(c^{2021} + a^{2021})$.*

**Lời giải.** Từ $(a + b + c)\left(\dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c}\right) = 1 \Rightarrow \dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c} = \dfrac{1}{a + b + c} \Rightarrow (a + b)(b + c)(c + a) = 0$ (theo kết quả bài toán gốc)
$$\Rightarrow \left[\begin{array}{l} a + b = 0 \\ b + c = 0 \\ c + a = 0 \end{array}\right. \Rightarrow \left[\begin{array}{l} a = -b \\ b = -c \\ c = -a \end{array}\right..$$

- Với $a = -b \Rightarrow a^{2017} + b^{2017} = 0 \Rightarrow Q = 0$.
- Với $b = -c \Rightarrow b^{2019} + c^{2019} = 0 \Rightarrow Q = 0$.
- Với $c = -a \Rightarrow c^{2021} + a^{2021} = 0 \Rightarrow Q = 0$.

Vậy $Q = 0$.

**Bài toán 3.** *Cho $3$ số $a, b, c$ thỏa mãn: $\dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c} = \dfrac{1}{a + b + c}$. Chứng minh rằng:*
$$\frac{1}{a^{2021}} + \frac{1}{b^{2021}} + \frac{1}{c^{2021}} = \frac{1}{a^{2021} + b^{2021} + c^{2021}}.$$

**Lời giải.** Từ $\dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c} = \dfrac{1}{a + b + c}\ (1) \Rightarrow (a + b)(b + c)(c + a) = 0$ (theo kết quả bài toán gốc)
$$\Rightarrow \left[\begin{array}{l} a + b = 0 \\ b + c = 0 \\ c + a = 0 \end{array}\right. \Rightarrow \left[\begin{array}{l} a = -b \\ b = -c \\ c = -a \end{array}\right. \quad (2).$$

Do vai trò của $a, b, c$ ở $(1)$ là như nhau nên từ $(2)$ ta có thể giả sử $a = -b$. Khi đó ta có: $\dfrac{1}{a^{2021}} + \dfrac{1}{b^{2021}} + \dfrac{1}{c^{2021}} = \dfrac{1}{c^{2021}}$ và $\dfrac{1}{a^{2021} + b^{2021} + c^{2021}} = \dfrac{1}{c^{2021}}$. Do đó: $\dfrac{1}{a^{2021}} + \dfrac{1}{b^{2021}} + \dfrac{1}{c^{2021}} = \dfrac{1}{a^{2021} + b^{2021} + c^{2021}}$.

**Bài toán 4.** *Tính giá trị của biểu thức $P = a^{2021} + b^{2021} + c^{2021}$, trong đó $a, b, c$ khác $0$ thỏa mãn điều kiện:*
$$\begin{cases} \dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c} = \dfrac{1}{a + b + c} & (1) \\ a^3 + b^3 + c^3 = 2021^3 & (2) \end{cases}.$$

**Lời giải.** Từ $(1)$ suy ra: $(a + b)(b + c)(c + a) = 0$ (theo kết quả bài toán gốc) $\Rightarrow a = -b$ hoặc $b = -c$ hoặc $c = -a\ (*)$. Do vai trò của $a, b, c$ trong điều kiện $(1)$ và $(2)$ là như nhau nên từ $(*)$ ta có thể giả sử $a = -b$. Khi đó từ $(2)$ suy ra: $c^3 = 2021^3 \Rightarrow c = 2021$. Vậy $P = a^{2021} + b^{2021} + c^{2021} = c^{2021} = 2021^{2021}$.

**Bài toán 5.** *Cho $x, y, z$ khác $0$ thỏa mãn điều kiện*
$$\begin{cases} x + y + z = 3 & (1) \\ \dfrac{1}{x} + \dfrac{1}{y} + \dfrac{1}{z} = \dfrac{1}{3} & (2) \\ 2x^2 + y = 1 & (3) \end{cases}.$$
*Tìm $x, y, z$.*

**Lời giải.** Từ $(1)$ và $(2)$ suy ra: $\dfrac{1}{x} + \dfrac{1}{y} + \dfrac{1}{z} = \dfrac{1}{x + y + z} \Rightarrow (x + y)(y + z)(z + x) = 0$ (theo kết quả bài toán gốc) $\Rightarrow x = -y$ hoặc $y = -z$ hoặc $z = -x$.

- Với $x = -y$. Từ $(3)$ suy ra: $2y^2 + y = 1 \Rightarrow y^2 + y + y^2 - 1 = 0 \Rightarrow y(y + 1) + (y + 1)(y - 1) = 0 \Rightarrow (y + 1)(2y - 1) = 0 \Rightarrow y = -1$ (khi đó $x = 1, z = 3$) hoặc $y = \dfrac{1}{2}$ (khi đó $x = -\dfrac{1}{2}, z = 3$, vì $x + y + z = 3$).
- Với $y = -z$. Từ $(1)$ suy ra $x = 3$. Từ $(3)$ suy ra: $y = 1 - 2x^2 = 1 - 2 \cdot 3^2 = -17 \Rightarrow z = 17$.
- Với $z = -x$. Từ $(1)$ suy ra: $y = 3$. Từ $(3)$ suy ra: $x^2 = \dfrac{1 - y}{2} = \dfrac{1 - 3}{2} = -1 < 0 \Rightarrow$ không tồn tại $x$.

Vậy $(x; y; z) \in \left\{(1; -1; 3),\, \left(-\dfrac{1}{2}; \dfrac{1}{2}; 3\right),\, (3; -17; 17)\right\}$.

**Bài toán 6.** *Cho $x, y, z$ đôi một khác nhau và $x > 0,\, y \ne 0,\, z \ne 0$ thỏa mãn: $\dfrac{1}{x} + \dfrac{1}{y} - \dfrac{1}{z} = \dfrac{1}{x + y - z}$. Chứng minh rằng $y < 0$.*

**Lời giải.** Áp dụng kết quả bài toán gốc với $a = x,\, b = y,\, c = -z$ ta có:
$$\frac{1}{x} + \frac{1}{y} - \frac{1}{z} = \frac{1}{x + y - z} \Rightarrow \frac{1}{x} + \frac{1}{y} + \frac{1}{-z} = \frac{1}{x + y + (-z)} \Rightarrow (x + y)(y - z)(-z + x) = 0 \Rightarrow (x + y)(y - z)(x - z) = 0 \quad (1).$$

Vì $x, y, z$ đôi một khác nhau $\Rightarrow y - z \ne 0,\, x - z \ne 0$, nên từ $(1)$ suy ra: $x + y = 0 \Rightarrow y = -x$. Mà $x > 0$ nên $y < 0$.

**Bài toán 7.** *Giải phương trình $\dfrac{1}{4x - 2022} + \dfrac{1}{5x + 2020} + \dfrac{1}{6x - 2021} = \dfrac{1}{15x - 2023}\ (*)$.*

**Lời giải.** ĐK: $x$ khác $\dfrac{1011}{2},\, -404,\, \dfrac{2021}{6},\, \dfrac{2023}{15}\ (**)$.

Đặt $\begin{cases} 4x - 2022 = a \\ 5x + 2020 = b \\ 6x - 2021 = c \end{cases}$. Khi đó $(*)$ có dạng: $\dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c} = \dfrac{1}{a + b + c}$. Áp dụng bài toán gốc ta có:
$$(a + b)(b + c)(c + a) = 0 \Leftrightarrow \left[\begin{array}{l} a + b = 0 \\ b + c = 0 \\ c + a = 0 \end{array}\right. \Rightarrow \left[\begin{array}{l} 9x - 2 = 0 \\ 11x - 1 = 0 \\ 10x - 4043 = 0 \end{array}\right. \Leftrightarrow \left[\begin{array}{l} x = \dfrac{2}{9} \\ x = \dfrac{1}{11} \\ x = 404{,}3 \end{array}\right.$$
(thỏa mãn ĐK $(**)$). Vậy phương trình đã cho có ba nghiệm: $x = \dfrac{2}{9},\, x = \dfrac{1}{11},\, x = 404{,}3$.

Với bài toán gốc và hệ thống bài tập vận dụng trên đây mong rằng các em sẽ có một tư duy mới trong học toán và giải toán. Chúc các em thành công!

## Bài tập tự luyện

1. Cho $3$ số $x, y, z$ khác $0$ thỏa mãn: $\begin{cases} x + y + z = 2021 \\ \dfrac{1}{x} + \dfrac{1}{y} + \dfrac{1}{z} = \dfrac{1}{2021} \end{cases}$. Chứng minh rằng trong $3$ số $x, y, z$ tồn tại hai số đối nhau.
2. Cho $a, b, c$ khác $0$ thỏa mãn: $\dfrac{1}{a} + \dfrac{1}{3b} + \dfrac{1}{5c} = \dfrac{1}{a + 3b + 5c}$. Chứng minh rằng $(a + 3b)(3b + 5c)(5c + a) = 0$.
3. Cho $a, b, c$ khác $0$ thỏa mãn: $\left(\dfrac{1}{a} - \dfrac{1}{b} + \dfrac{3}{c}\right)(3a - 3b + c) = 3$. Chứng minh rằng $(a - b)(c - 3b)(c + 3a) = 0$.
4. Cho $3$ số $x, y, z$ khác $0$ thỏa mãn: $x < y < z$ và $\dfrac{1}{x} - \dfrac{1}{y} + \dfrac{1}{z} = \dfrac{1}{x - y + z}$. Chứng minh rằng: $\dfrac{1}{x^{2021}} - \dfrac{1}{y} + \dfrac{1}{z^{2021}} = \dfrac{1}{x^{2021} - y + z^{2021}}$.
5. Cho $\dfrac{1}{a} - \dfrac{1}{b} + \dfrac{1}{c} = \dfrac{1}{a - b + c}$ với $a, b, c$ khác $0$ và đôi một khác nhau. Tính $A = a^{2021} + c^{2021} + 2021$.
6. Cho $x, y, z$ khác $0$ thỏa mãn điều kiện: $\begin{cases} x + y + z = -\dfrac{1}{2} \\ \dfrac{1}{x} + \dfrac{1}{y} + \dfrac{1}{z} = -2 \\ x^2 + 2y = -1 \end{cases}$. Tìm $x, y, z$.
