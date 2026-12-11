---
layout: thtt_article
title: "Đa thức đối xứng và ứng dụng"
slug: "01-da-thuc-doi-xung-va-ung-dung"
section: "Dành cho các bạn Trung học cơ sở"
author: "Lê Quang Trung (CĐSP Minh Hải)"
issue: 240
month: "06"
year: 1997
magazine_pages: "1–2"
pages: "1–2"
lang: vi
permalink: /thtt/240/01-da-thuc-doi-xung-va-ung-dung/
---

Trong chương trình toán ở THCS, khái niệm đa thức đã được trình bày song còn rất sơ lược, chưa được vận dụng nhiều vào giải quyết các bài toán. Trong bài này tôi xin giới thiệu vài nét về đa thức đối xứng và các ứng dụng của nó, chủ yếu là các đa thức 2 ẩn và 3 ẩn.

## I – Tóm lược lí thuyết

### 1. Định nghĩa
Một đa thức 3 ẩn $x, y, z$ được gọi là *đa thức đối xứng* nếu nó không thay đổi giá trị khi ta thay thế một cách tùy ý các ẩn $x, y, z$ cho nhau.

**Ví dụ 1.**
- Các đa thức sau là các đa thức đối xứng:
  $$x + y,\quad xy,\quad x^2y + xy^2,\quad x^2 + y^2,\quad x^3 + y^3,\ \dots,\quad x^2 + y^2 + z^2,\quad x^3 + y^3 + z^3 - 3xyz.$$
- Các đa thức sau không phải là đa thức đối xứng:
  $$x - y,\quad x^2 - y^2,\quad x^3 - 3y^2 + 2xy,\ \dots$$

### 2. Đa thức đối xứng cơ bản
a) Đa thức 2 ẩn có 2 đa thức đối xứng cơ bản:
$$\delta_1 = x + y,\qquad \delta_2 = xy.$$

b) Đa thức 3 ẩn có 3 đa thức đối xứng cơ bản:
$$\delta_1 = x + y + z,\qquad \delta_2 = xy + xz + yz,\qquad \delta_3 = xyz.$$

### 3. Biểu diễn đa thức đối xứng qua các đa thức đối xứng cơ bản
a) Đối với đa thức 2 ẩn việc biểu diễn không khó khăn lắm, chẳng hạn:
$$x^2y + xy^2 = xy(x + y) = \delta_1\delta_2,\qquad x^2 + y^2 = (x + y)^2 - 2xy = \delta_1^2 - 2\delta_2,$$
$$x^3 + y^3 = (x + y)^3 - 3xy(x + y) = \delta_1^3 - 3\delta_1\delta_2,\ \dots$$

b) Đối với đa thức 3 ẩn việc biểu diễn khó khăn hơn, nhưng ta có thể dùng phương pháp hệ số bất định như sau:

- Trước hết ta coi một đa thức 3 ẩn viết dưới dạng đầy đủ là:
  $$f(x, y, z) = t_1 x^{a_1} y^{b_1} z^{c_1} + t_2 x^{a_2} y^{b_2} z^{c_2} + \dots + t_m x^{a_m} y^{b_m} z^{c_m}.$$
  Hạng tử $t_i x^{a_i} y^{b_i} z^{c_i}$ có bộ số mũ là $(a_i, b_i, c_i)$.

  *Ví dụ 1:* $f(x, y, z) = x^3 + y^3 + z^3 - 3xyz = x^3 y^0 z^0 + x^0 y^3 z^0 + x^0 y^0 z^3 - 3xyz$.

- **Phương pháp biểu diễn:**
  - Chọn hạng tử cao nhất giả sử là $t_i x^{a_i} y^{b_i} z^{c_i}$ có bộ số mũ là $(a_i, b_i, c_i)$.
  - Viết tất cả các bộ số mũ $(d_i, m_i, n_i)$ thỏa mãn $d_i + m_i + n_i = a_i + b_i + c_i$ và $d_i \ge m_i \ge n_i$.
  - Giả sử:
    $$f(x, y, z) = k_1 \delta_1^{d_1 - m_1} \delta_2^{m_1 - n_1} \delta_3^{n_1} + k_2 \delta_1^{d_2 - m_2} \delta_2^{m_2 - n_2} \delta_3^{n_2} + \dots + k_t \delta_1^{d_t - m_t} \delta_2^{m_t - n_t} \delta_3^{n_t}.$$
  - Cho $x, y, z$ những giá trị tùy ý ta tìm được $k_1, k_2, \dots, k_t$.

**Ví dụ 2.** Biểu diễn đa thức $f(x, y, z) = x^3 + y^3 + z^3$ qua các đa thức đối xứng cơ bản.

- Hạng tử cao nhất là $x^3$ có bộ số mũ $(3, 0, 0)$.
- Viết tất cả các bộ số mũ: $(3, 0, 0)$, $(2, 1, 0)$, $(1, 1, 1)$.
- Giả sử:
  $$f(x, y, z) = k_1 \delta_1^{3-0}\delta_2^{0-0}\delta_3^0 + k_2 \delta_1^{2-1}\delta_2^{1-0}\delta_3^0 + k_3 \delta_1^{1-1}\delta_2^{1-1}\delta_3^1 = k_1 \delta_1^3 + k_2 \delta_1 \delta_2 + k_3 \delta_3.$$
- Cho $x = 1, y = -2, z = 1$ ta được $\delta_1 = 0, \delta_2 = -3, \delta_3 = -2$, suy ra $k_3 = 3$.
- Cho $x = 1, y = 1, z = 0$ ta được $\delta_1 = 2, \delta_2 = 1, \delta_3 = 0$, suy ra $8k_1 + 2k_2 = 2$.
- Cho $x = 1, y = 1, z = 1$ ta được $\delta_1 = 3, \delta_2 = 3, \delta_3 = 1$, suy ra $27k_1 + 9k_2 + 3 = 3$.

Từ đó suy ra $k_1 = 1$, $k_2 = -3$. Vậy:
$$f(x, y, z) = \delta_1^3 - 3\delta_1\delta_2 + 3\delta_3.$$

## II – Ứng dụng

### 1. Phân tích đa thức thành nhân tử

**Ví dụ 3.** Phân tích đa thức $f(x, y) = x^3 + 3x^3y + 2x^2y + 3x^2y^2 + 2xy^2 + 3xy^3 + y^3$ thành nhân tử.

Ta có:
$$\begin{aligned}
f(x, y) &= (x^3 + y^3) + 3xy(x^2 + y^2) + 2xy(x + y) + 3x^2y^2 \\
&= \delta_1^3 - 3\delta_1\delta_2 + 3\delta_2(\delta_1^2 - 2\delta_2) + 2\delta_1\delta_2 + 3\delta_2^2 \\
&= \delta_1^3 - \delta_1\delta_2 + 3\delta_1^2\delta_2 - 3\delta_2^2 \\
&= (\delta_1 + 3\delta_2)(\delta_1^2 - \delta_2) = (x + y + 3xy)(x^2 + y^2 + xy).
\end{aligned}$$

### 2. Giải hệ phương trình

**Ví dụ 4.** Giải hệ phương trình:
$$\begin{cases} x^3 + y^3 + 2xy = 12 \\ x + y = 2 \end{cases} \tag{1}$$

Đặt $\begin{cases} x + y = \delta_1 \\ xy = \delta_2 \end{cases}$ thì:
$$(1) \iff \begin{cases} \delta_1^3 - 3\delta_1\delta_2 + 2\delta_2 = 12 \\ \delta_1 = 2 \end{cases} \iff \begin{cases} \delta_1 = 2 \\ \delta_2 = -1. \end{cases}$$

Vậy ta có hệ $\begin{cases} x + y = 2 \\ xy = -1 \end{cases}$ có các nghiệm là:
$$\begin{cases} x_1 = 1 + \sqrt{2} \\ y_1 = 1 - \sqrt{2} \end{cases} \quad \text{hoặc} \quad \begin{cases} x_2 = 1 - \sqrt{2} \\ y_2 = 1 + \sqrt{2}. \end{cases}$$

### 3. Giải phương trình căn thức

**Ví dụ 5.** Giải phương trình $\sqrt[4]{x - 2} + \sqrt[4]{3 - x} = 1$.

Đặt $\sqrt[4]{x - 2} = u$, $\sqrt[4]{3 - x} = v$, ta có $u, v \ge 0$. Khi đó ta có hệ:
$$\begin{cases} u + v = 1 \\ u^4 + v^4 = 1 \end{cases} \iff \begin{cases} \delta_1 = 1 \\ (\delta_1^2 - 2\delta_2)^2 - 2\delta_2^2 = 1 \end{cases} \iff \left[\begin{array}{l} \begin{cases} \delta_1 = 1 \\ \delta_2 = 0 \end{cases} \\ \begin{cases} \delta_1 = 1 \\ \delta_2 = 2 \end{cases} \text{ (loại)}. \end{array}\right.$$

Từ $\begin{cases} \delta_1 = 1 \\ \delta_2 = 0 \end{cases}$ ta có $\begin{cases} u = 1 \\ v = 0 \end{cases}$ hoặc $\begin{cases} u = 0 \\ v = 1 \end{cases}$.
- Nếu $\begin{cases} u = 1 \\ v = 0 \end{cases}$ thì phương trình có nghiệm $x = 3$.
- Nếu $\begin{cases} u = 0 \\ v = 1 \end{cases}$ thì phương trình có nghiệm $x = 2$.

### 4. Lập phương trình bậc 2

**Ví dụ 6.** Lập phương trình bậc 2: $x^2 + px + q = 0$ có 2 nghiệm $x_1 = y_1^4 + 2y_2^2$, $x_2 = y_2^4 + 2y_1^2$, trong đó $y_1, y_2$ là nghiệm của phương trình $y^2 + 3y + 1 = 0$.

Theo Vi-ét:
$$\begin{cases} \delta_1 = y_1 + y_2 = -3 \\ \delta_2 = y_1 y_2 = 1. \end{cases}$$

Ta có:
$$\begin{aligned}
x_1 + x_2 &= (y_1^4 + y_2^4) + 2(y_1^2 + y_2^2) \\
&= (\delta_1^2 - 2\delta_2)^2 - 2\delta_2^2 + 2(\delta_1^2 - \delta_2) = 63, \\
x_1 x_2 &= y_1^4 y_2^4 + 4y_1^2 y_2^2 + 2(y_1^6 + y_2^6) \\
&= \delta_2^4 + 4\delta_2^2 + 2(\delta_1^6 - 6\delta_1^4\delta_2 + 9\delta_1^2\delta_2^2 - 2\delta_2^3) = 649.
\end{aligned}$$

Vậy phương trình bậc 2 cần tìm là:
$$x^2 - 63x + 649 = 0.$$

*(Chú thích biên tập: trong bản in gốc viết $y_1^2 + y_2^2 = \delta_1^2 - \delta_2$ nên tính ra $x_1 + x_2 = 63$; thực tế $y_1^2 + y_2^2 = \delta_1^2 - 2\delta_2 = 7$, do đó $x_1 + x_2 = 47 + 2 \cdot 7 = 61$ và phương trình chính xác là $x^2 - 61x + 649 = 0$.)*

### 5. Chứng minh các hằng đẳng thức

**Ví dụ 7.** Cho $x + y = 1$, $x^3 + y^3 = a$, $x^5 + y^5 = b$. Chứng minh rằng $5a(a + 1) = 9b + 1$.

Ta có $x^3 + y^3 = (x + y)^3 - 3xy(x + y) = \delta_1^3 - 3\delta_1\delta_2$, suy ra $\delta_2 = \dfrac{1 - a}{3}$.

Mặt khác:
$$\begin{aligned}
b &= x^5 + y^5 = x^5 + y^5 + x^2y^3 + x^3y^2 - x^2y^3 - x^3y^2 \\
&= x^2(x^3 + y^3) + y^2(x^3 + y^3) - x^2y^2(x + y) \\
&= (x^2 + y^2)(x^3 + y^3) - x^2y^2(x + y) \\
&= (\delta_1^2 - 2\delta_2)(\delta_1^3 - 3\delta_1\delta_2) - \delta_1\delta_2^2 \\
&= (1 - 2\delta_2)(1 - 3\delta_2) - \delta_2^2 = 1 + 5\delta_2^2 - 5\delta_2 = \frac{5a^2 + 5a - 1}{9}.
\end{aligned}$$

Vậy $9b = 5a^2 + 5a - 1$ hay $9b + 1 = 5a(a + 1)$.

### 6. Tìm nghiệm nguyên của các phương trình đối xứng

**Ví dụ 8.** Tìm các số nguyên dương thỏa mãn phương trình $x^3 + y^3 + 1 = 3xy$.

Đặt $\delta_1 = x + y$, $\delta_2 = xy$, ta có:
$$\delta_1^3 - 3\delta_1\delta_2 + 1 = 3\delta_2 \iff (\delta_1 + 1)(\delta_1^2 - \delta_1 + 1 - 3\delta_2) = 0.$$

Vì $x, y > 0$ nên $\delta_1 = x + y > 0$, do đó $\delta_1 + 1 \ne 0$. Vậy $\delta_1^2 - \delta_1 + 1 - 3\delta_2 = 0$, suy ra $\delta_2 = \dfrac{1}{3}(\delta_1^2 - \delta_1 + 1)$.

Như vậy ta phải tìm $x, y$ nguyên dương sao cho $\begin{cases} x + y = \delta_1 \\ xy = \dfrac{1}{3}(\delta_1^2 - \delta_1 + 1). \end{cases}$

Xét phương trình bậc 2:
$$z^2 - \delta_1 z + \frac{1}{3}(\delta_1^2 - \delta_1 + 1) = 0.$$

Có $\Delta = -\dfrac{1}{3}(\delta_1 - 2)^2$. Ta thấy $\Delta < 0$ nếu $\delta_1 \ne 2$. Vậy ta phải có $\delta_1 = x + y = 2$. Khi đó $x = y = \dfrac{\delta_1}{2} = 1$.

### 7. Chứng minh các bất đẳng thức

Ta luôn có:
$$(x - y)^2 + (y - z)^2 + (z - x)^2 \ge 0 \iff 2(x^2 + y^2 + z^2) - 2(xy + xz + yz) \ge 0 \iff 2(\delta_1^2 - 2\delta_2) - 2\delta_2 \ge 0 \iff \delta_1^2 \ge 3\delta_2.$$

Từ bất đẳng thức này ta chứng minh được các bất đẳng thức khác.

**Ví dụ 9.** Chứng minh các bất đẳng thức:
a) $(ab + ac + bc)^2 \ge 3abc(a + b + c)\ \forall a, b, c \in \mathbb{R}$.
b) $(a + b + c)(ab + ac + bc) \ge 9abc\ \forall a, b, c \in \mathbb{R}^+$.

*Giải.*
a) Từ $\delta_1^2 \ge 3\delta_2$ hay $(x + y + z)^2 \ge 3(xy + xz + yz)$, đặt $x = ab, y = ac, z = bc$ ta được:
$$(ab + ac + bc)^2 \ge 3(a^2bc + ab^2c + abc^2) = 3abc(a + b + c).$$

b) Bất đẳng thức cần chứng minh tương đương với $\delta_1 \cdot \delta_2 \ge 9\delta_3$. Vì $a, b, c$ dương nên $\delta_1, \delta_2, \delta_3 > 0$. Từ các bất đẳng thức $\delta_1^2 \ge 3\delta_2$ và $\delta_2^2 \ge 3\delta_1\delta_3$, ta có:
$$\delta_1^2 \delta_2^2 \ge 9\delta_1\delta_2\delta_3 \implies \delta_1\delta_2 \ge 9\delta_3.$$

## III – Một số bài tập

1. Phân tích đa thức $2x^4 - x^3y + 3x^2y^2 - xy^3 + 2y^4$ thành nhân tử.
2. Giải hệ phương trình:
   a) $\begin{cases} x^3 + y^3 = 5 \\ xy^2 + x^2y = 1 \end{cases}$
   b) $\begin{cases} x^3 + y^3 + x^2y + xy^2 = 13 \\ x^4y^2 + x^2y^4 = 468. \end{cases}$
3. Giải phương trình:
   $$\sqrt[5]{\frac{1}{2} + x} + \sqrt[5]{\frac{1}{2} - x} = 1;\qquad \sqrt[4]{629 - x} + \sqrt[4]{77 + x} = 8.$$
4. Lập phương trình bậc 2: $x^2 + px + q = 0$ có các nghiệm $x_1 = y_1^6 - 2y_2^2$, $x_2 = y_2^6 - 2y_1^2$, trong đó $y_1, y_2$ là nghiệm của phương trình $y^2 + 2y - 4 = 0$.
5. Chứng minh hằng đẳng thức:
   $$(x + y)^4 + x^4 + y^4 = 2(x^2 + xy + y^2)^2.$$
6. Tìm nghiệm nguyên dương của phương trình:
   $$x + y = x^2 - xy + y^2.$$
7. Chứng minh các bất đẳng thức:
   a) $a^2 + b^2 + 1 \ge ab + a + b\ \forall a, b \in \mathbb{R}$.
   b) $(\sqrt{a} + \sqrt{b})^8 \ge 64ab(a + b)^2\ \forall a \ge 0, b \ge 0$.
