---
layout: thtt_article
title: "Sử dụng tính chất của lũy thừa để giải phương trình, hệ phương trình (Kỳ 1)"
slug: "09-su-dung-tinh-chat-cua-luy-thua-giai-pt-hpt-ky-1"
section: "Phương pháp giải toán"
author: "Vũ Hồng Phong (GV THPT Tiên Du số 1, Tiên Du, Bắc Ninh)"
issue: 533
month: 11
year: 2021
magazine_pages: "37–40"
pages: "37–40"
lang: vi
permalink: /thtt/533/09-su-dung-tinh-chat-cua-luy-thua-giai-pt-hpt-ky-1/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/533/photos/sec-ppgt.webp' | relative_url }}" alt="Chuyên mục Phương pháp giải toán">
</figure>

Xin nhắc lại một số tính chất của lũy thừa đã biết:

**Tính chất 1.** Cho $n$ là số nguyên dương.
1. Với $a, b$ là số thực ta có: $a > b \Leftrightarrow a^{2n-1} > b^{2n-1}$.
2. Với $a, b$ là số thực không âm ta có: $a > b \Leftrightarrow a^{2n} > b^{2n}$.
3. Với $a, b$ là số thực không dương ta có: $a > b \Leftrightarrow a^{2n} < b^{2n}$.
4. Cho $a$ là số thực dương, $b$ là số thực ta có:
   - $-a < b < a \Leftrightarrow b^{2n} < a^{2n}$.
   - $a < -b$ hoặc $b > a \Leftrightarrow b^{2n} > a^{2n}$.

**Tính chất 2.** Với $n$ là số nguyên dương và $a, b$ là số thực ta có:
$$(a + b)^n = C_n^0 a^n + C_n^1 a^{n-1}b + \dots + C_n^k a^{n-k}b^k + \dots + C_n^n b^n$$
(công thức nhị thức Newton).

Sau đây là một số thí dụ có vận dụng các tính chất này.

**Thí dụ 1.** *Giải phương trình:*
$$(x^2 + \sqrt[3]{2}x - 1)^9 + (x^4 + 2x^3 - 2)^5 = 9 \quad (1).$$

**Lời giải.** Ta có:
$$\begin{aligned}
\text{VT}(1) &= \bigl((x - 1)(x + 1) + \sqrt[3]{2}(x - 1) + \sqrt[3]{2}\bigr)^9 + (x^4 + 2x^3 - 3 + 1)^5 \\
&= \bigl[(x - 1)(x + 1 + \sqrt[3]{2}) + \sqrt[3]{2}\bigr]^9 + \bigl[(x - 1)(x^3 + 3x^2 + 3x + 3) + 1\bigr]^5 \\
&= \bigl[(x - 1)(x + 1 + \sqrt[3]{2}) + \sqrt[3]{2}\bigr]^9 + \bigl[(x - 1)((x + 1)^3 + 2) + 1\bigr]^5.
\end{aligned}$$
- Với $(x - 1)(x + 1 + \sqrt[3]{2}) > 0$ thì $(x - 1)((x + 1)^3 + 2) > 0$. Theo tính chất 1:
  $$\bigl[(x - 1)(x + 1 + \sqrt[3]{2}) + \sqrt[3]{2}\bigr]^9 > (\sqrt[3]{2})^9 = 8;\qquad \bigl[(x - 1)((x + 1)^3 + 2) + 1\bigr]^5 > 1^5 = 1.$$
  Suy ra $\text{VT}(1) > 9$.
- Với $(x - 1)(x + 1 + \sqrt[3]{2}) < 0$ thì $(x - 1)[(x + 1)^3 + 2] < 0$. Theo tính chất 1 suy ra $\text{VT}(1) < 9$.
- Với $(x - 1)(x + 1 + \sqrt[3]{2}) = 0 \Leftrightarrow x = 1$ hoặc $x = -1 - \sqrt[3]{2}$, khi này $\text{VT}(1) = 9$.

Vậy phương trình đã cho có đúng $2$ nghiệm $x = 1;\ x = -1 - \sqrt[3]{2}$.

**Thí dụ 2.** *Giải phương trình:*
$$\left(x^2 + 3x + \frac{1}{x} + 2\right)^{33} + \left(x^2 + x - \frac{1}{x} + 2\right)^{33} = 3^{33} - 1 \quad (1).$$

**Lời giải.** ĐK: $x \ne 0$. Khi đó:
$$\text{VT}(1) = \left[1 + x + \frac{1}{x} + (1 + x)^2\right]^{33} + \left[1 - x - \frac{1}{x} + (1 + x)^2\right]^{33}.$$
Do $(1 + x)^2 \ge 0$ nên theo tính chất 1 ta có:
$$\text{VT}(1) \ge \left(1 + x + \frac{1}{x}\right)^{33} + \left(1 - x - \frac{1}{x}\right)^{33} \quad (4).$$
Áp dụng BĐT Cauchy ta có $\left|x + \dfrac{1}{x}\right| = |x| + \dfrac{1}{|x|} \ge 2$. Đặt $t = x + \dfrac{1}{x}$ ta có $t^{2n} \ge 2^{2n}\ (5)$. Áp dụng công thức nhị thức Newton:
$$(1 + t)^{33} + (1 - t)^{33} = 2\bigl(C_{33}^0 + C_{33}^2 t^2 + \dots + C_{33}^{32} t^{32}\bigr) \quad (6).$$
Từ $(5)$ suy ra $2(C_{33}^0 + C_{33}^2 t^2 + \dots + C_{33}^{32} t^{32}) \ge 2(C_{33}^0 + C_{33}^2 2^2 + \dots + C_{33}^{32} 2^{32}) = 3^{33} - 1\ (7)$ (thay $t = 2$ vào $(6)$).
Từ $(4), (6), (7)$ suy ra $\text{VT}(1) \ge \text{VP}(1)$. Đẳng thức xảy ra $\Leftrightarrow \begin{cases} (1 + x)^2 = 0 \\ \left|x + \dfrac{1}{x}\right| = 2 \end{cases} \Leftrightarrow x = -1$.
Vậy phương trình đã cho có đúng $1$ nghiệm $x = -1$.

**Thí dụ 3.** *Giải phương trình:*
$$(2x^2 + x - 7)^{21} + (x^2 - x - 3)^{21} = x^2 + 3^{21} - 5 \quad (1).$$

**Lời giải.** Ta có $\text{VT}(1) = \bigl[2(x^2 - 4) + 1 + x\bigr]^{21} + \bigl[(x^2 - 4) + 1 - x\bigr]^{21}$.
Áp dụng nhị thức Newton: $P(x) = (1 + x)^{21} + (1 - x)^{21} = 2(C_{21}^0 + C_{21}^2 x^2 + \dots + C_{21}^{20} x^{20})\ (*)$. Thay $x = 2$ vào $(*)$ được $3^{21} - 1 = 2(C_{21}^0 + C_{21}^2 2^2 + \dots + C_{21}^{20} 2^{20})$.
- Với $x^2 > 4$: $\text{VT}(1) > P(x) > 2(C_{21}^0 + \dots + C_{21}^{20} 2^{20}) + 2C_{21}^2(x^2 - 4) = 3^{21} - 1 + 420(x^2 - 4) > 3^{21} - 1 + (x^2 - 4) = \text{VP}(1)$.
- Với $x^2 < 4$: $\text{VT}(1) < P(x) < 3^{21} - 1 + 420(x^2 - 4) < 3^{21} - 1 + (x^2 - 4) = \text{VP}(1)$.
- Với $x = \pm 2$ thì $\text{VT}(1) = \text{VP}(1)$. Vậy PT $(1)$ có đúng $2$ nghiệm $x = \pm 2$.

**Thí dụ 4.** *Giải phương trình:*
$$\left(\sqrt{4 - x^2} - 1\right)^{44} + (3 - x)^{44} = \left(\frac{x}{2}\right)^{44} + 5^{44} \quad (1).$$

**Lời giải.** ĐK: $-2 \le x \le 2$. Suy ra $x + 2 \ge 0$ và $x + 3 > 0$. Ta có:
$$-(x + 3) \le \sqrt{4 - x^2} - 1 \le 1 \le 1 + x + 2 = x + 3.$$
Theo tính chất 1 có $\left(\sqrt{4 - x^2} - 1\right)^{44} \le (3 + x)^{44}$, suy ra $\text{VT}(1) \le (3 + x)^{44} + (3 - x)^{44}\ (2)$.
Áp dụng công thức nhị thức Newton:
$$(3 + x)^{44} + (3 - x)^{44} = 2\bigl(3^{44} C_{44}^0 + 3^{42} C_{44}^2 x^2 + \dots + C_{44}^{44} x^{44}\bigr) \quad (3).$$
Thay $x = 2$ vào $(3)$ được $5^{44} + 1 = 2(3^{44} C_{44}^0 + 3^{42} C_{44}^2 2^2 + \dots + C_{44}^{44} 2^{44})$. Do $0 \le x^2 \le 4$:
$$\begin{aligned}
2(3^{44} C_{44}^0 + 3^{42} C_{44}^2 x^2 + \dots + C_{44}^{44} x^{44}) &\le 2(3^{44} C_{44}^0 + \dots + 3^2 C_{44}^{42} 2^{42}) + 2C_{44}^{44} x^{44} \\
&= 2x^{44} + 5^{44} - 2^{45} + 1 = 2^{45}\left(\left(\frac{x}{2}\right)^{44} - 1\right) + 5^{44} + 1 \quad (4).
\end{aligned}$$
Vì $0 \le \left(\dfrac{x}{2}\right)^2 \le 1 \Rightarrow \left(\dfrac{x}{2}\right)^{44} - 1 \le 0 \Rightarrow 2^{45}\left(\left(\dfrac{x}{2}\right)^{44} - 1\right) \le \left(\dfrac{x}{2}\right)^{44} - 1\ (5)$.
Từ $(2), (3), (4), (5)$ suy ra $\text{VT}(1) \le \left(\dfrac{x}{2}\right)^{44} + 5^{44} = \text{VP}(1)$. Đẳng thức xảy ra $\Leftrightarrow x = -2$. Vậy PT $(1)$ có đúng $1$ nghiệm $x = -2$.

**Thí dụ 5.** *Giải hệ phương trình:*
$$\begin{cases} (2x - 3y)^{12} + (3x - 2y)^{12} = 5^6(x^{12} + y^{12}) \\[6pt] \dfrac{33 - \bigl(x^2 - 1 + 2x\sqrt{x^2 + 1}\bigr)^5}{1 + \bigl(4x^2 - 3xy + y^2 + 3 + 3x\sqrt{x^2 + 1}\bigr)^6} = 1 \end{cases}.$$

**Lời giải.** Phương trình thứ nhất của hệ tương đương với:
$$\bigl(4x^2 - 12xy + 4y^2 + 5y^2\bigr)^6 + \bigl(5x^2 + 4x^2 - 12xy + 4y^2\bigr)^6 = 5^6(x^{12} + y^{12}) \quad (*).$$
- Nếu $4x^2 - 12xy + 4y^2 > 0$: theo tính chất 1 suy ra $\text{VT}(*) > 5^6 y^{12} + 5^6 x^{12} = \text{VP}(*)$.
- Nếu $4x^2 - 12xy + 4y^2 < 0$: tương tự $\text{VT}(*) < \text{VP}(*)$.
- Do đó $4x^2 - 12xy + 4y^2 = 0 \Leftrightarrow y^2 - 3xy + x^2 = 0 \Leftrightarrow y = \dfrac{3 \pm \sqrt{5}}{2}x$.

Thay $y^2 - 3xy + x^2 = 0$ vào PT thứ hai ta được:
$$\bigl(x^2 - 1 + 2x\sqrt{x^2 + 1}\bigr)^5 + \bigl(3x^2 + 3 + 3x\sqrt{x^2 + 1}\bigr)^6 = 32 \quad (*)$$
$$\Leftrightarrow \Bigl[\sqrt{x^2 + 1}\bigl(\sqrt{x^2 + 1} + 2x\bigr) - 2\Bigr]^5 + \Bigl[\bigl(\sqrt{x^2 + 1} + x\bigr)\bigl(\sqrt{x^2 + 1} + 2x\bigr) + 2\Bigr]^6 = 32.$$
Ta có $\sqrt{x^2 + 1} + x > 0$ và $3x^2 + 3 + 3x\sqrt{x^2 + 1} > 0$.
- Nếu $\sqrt{x^2 + 1} + 2x > 0$ thì $\text{VT} > (-2)^5 + 2^6 = 32$.
- Nếu $\sqrt{x^2 + 1} + 2x < 0$ thì $\text{VT} < (-2)^5 + 2^6 = 32$.
- Vậy $\sqrt{x^2 + 1} + 2x = 0 \Leftrightarrow \begin{cases} x \le 0 \\ x^2 = \dfrac{1}{3} \end{cases} \Leftrightarrow x = -\dfrac{\sqrt{3}}{3}$, suy ra $y = \dfrac{-3\sqrt{3} \pm \sqrt{15}}{6}$.

Vậy hệ PT có $2$ nghiệm $(x; y)$ là $\left(-\dfrac{\sqrt{3}}{3}; \dfrac{-3\sqrt{3} \pm \sqrt{15}}{6}\right)$.

*Một số tính chất khác xin được trình bày ở số tiếp theo.*

## Bài tập

Giải các phương trình:
1. $\bigl(3 + x + \sqrt{1 - x^2}\bigr)^{21} = \bigl(2 + x + \sqrt{1 - x^2}\bigr)^{19} + 2^{21} - 1$.
2. $\bigl(2 + x + \sqrt{1 - x^2}\bigr)^{12} = 1 + 220\bigl(1 + x + \sqrt{1 - x^2}\bigr)^9$.
3. $\bigl(1 + \sqrt{x} + \sqrt{4 - x}\bigr)^{44} + \bigl(1 - \sqrt{x} - \sqrt{4 - x}\bigr)^{44} = 2^{88} + 2^{44}$.
4. $\dfrac{(3x^4 - 1)^7 + (3x^4 + 1)^7}{x^6 + 21x^4 + 35x^2 + 7} = 2x$.
5. $(x^2 - x - 2)^5 + (2x^2 + x - 5)^5 = 152$.
6. $(3x^2 + x - 5)^7 + (2x^2 - x - 3)^7 = 478$.
7. $\bigl(x + \sqrt{x^2 + 1}\bigr)^8 + \bigl(x^2 + 1 + x\sqrt{x^2 + 1}\bigr)^8 = 337$.
8. $\left(\dfrac{(x + 1)^3}{x^2 + 1}\right)^9 + (x^3 - 1)^9 + (3x - 1)^9 = 3^9$.
9. $(3x^2 + x - 5)^7 + (2x^2 - x - 3)^7 = 14x^6 + 366$.
10. $(3x^2 + x - 2)^{23} + (2x^2 - x - 1)^{23} = x^{20} + 2^{23} - 1$.
11. $\dfrac{\bigl(\sqrt[3]{24x^2 + 18x + 9} - x - 1\bigr)^5 + \bigl(\sqrt[3]{12x^2 + 2} - 3x\bigr)^5}{5x^4 + 10x^2 + 1} = 2$.
12. $\bigl(\sqrt{4 - x^2} - 1\bigr)^{44} + (3 - x)^{44} = \dfrac{x^2}{4} + 5^{44}$.
13. $\bigl(\sqrt{1 - x^2} - 1\bigr)^{22} + (2 - x)^{22} = x^{22} + 3^{22}$.
14. $(x^5 - 4x^3 + 12)^3 + (x + 2)^3 = \dfrac{756}{x^9}$.

*(Kỳ sau đăng tiếp)*
