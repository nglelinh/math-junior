---
layout: thtt_article
title: "Vài nét thú vị về bất đẳng thức có giả thiết abc = 1"
slug: "09-vai-net-thu-vi-ve-bat-dang-thuc-co-gia-thiet-abc-bang-1"
section: "Bạn đọc tìm tòi"
author: "Đoàn Thị Nhài (SV Đại học Y Hà Nội) – Đỗ Minh Khá (SV Đại học Quốc gia Hà Nội)"
issue: 555
month: 9
year: 2023
magazine_pages: "40–42"
pages: "40–42"
lang: vi
permalink: /thtt/555/09-vai-net-thu-vi-ve-bat-dang-thuc-co-gia-thiet-abc-bang-1/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/555/photos/sec-ban-doc-tim-toi.webp' | relative_url }}" alt="Chuyên mục Bạn đọc tìm tòi">
</figure>

*Lời tựa.* Bất đẳng thức vốn là một kho tàng ẩn chứa những điều bí ẩn đối với các bạn yêu toán. Hôm nay, chúng tôi muốn chia sẻ cùng bạn đọc một cách tiếp cận bài toán bất đẳng thức với điều kiện $abc = 1$ dựa trên kết quả của hai bài toán cơ bản sau.

**Bài toán 1.** *Với $abc = 1$ và $a, b, c > 0$. Chứng minh rằng:*
*a) $\dfrac{1}{ab + a + 1} + \dfrac{1}{bc + b + 1} + \dfrac{1}{ca + c + 1} = 1$;*
*b) $\dfrac{1}{ab + b + 1} + \dfrac{1}{bc + c + 1} + \dfrac{1}{ca + a + 1} = 1$.*

**Chứng minh.**
a) Vì $abc = 1$ nên:
$$\frac{1}{ab + a + 1} + \frac{1}{bc + b + 1} + \frac{1}{ca + c + 1} = \frac{1}{ab + a + 1} + \frac{a}{abc + ab + a} + \frac{ab}{ab \cdot ca + abc + ab} = \frac{1 + a + ab}{ab + a + 1} = 1.$$
b) Tương tự:
$$\frac{1}{ab + b + 1} + \frac{1}{bc + c + 1} + \frac{1}{ca + a + 1} = \frac{1}{ab + b + 1} + \frac{ab}{ab^2 c + abc + ab} + \frac{b}{cab + ab + b} = \frac{1 + b + ab}{ab + b + 1} = 1.$$

**Bài toán 2.** *Với $a_1, a_2, \dots, a_n > 0$ thì:*
$$\frac{1}{a_1 + a_2 + \dots + a_n} \le \frac{1}{n^2}\left(\frac{1}{a_1} + \frac{1}{a_2} + \dots + \frac{1}{a_n}\right).$$
*Dấu "$=$" xảy ra $\Leftrightarrow a_1 = a_2 = \dots = a_n$.*

**Chứng minh.** Theo bất đẳng thức Cauchy cho $n$ số dương, $\left(\dfrac{1}{a_1} + \dots + \dfrac{1}{a_n}\right)(a_1 + \dots + a_n) \ge n\sqrt[n]{\dfrac{1}{a_1\dots a_n} } \cdot n\sqrt[n]{a_1\dots a_n} = n^2$, suy ra đpcm.

## Các bài toán áp dụng

**Bài toán áp dụng số 1.** *Với $a, b, c > 0$ và $abc = 1$. Chứng minh rằng:*
*a) $\dfrac{1}{\sqrt{ab} + \sqrt{a} + 1} + \dfrac{1}{\sqrt{bc} + \sqrt{b} + 1} + \dfrac{1}{\sqrt{ca} + \sqrt{c} + 1} = 1$;*
*b) $\dfrac{1}{2a + b + 3} + \dfrac{1}{2b + c + 3} + \dfrac{1}{2c + a + 3} \le \dfrac{1}{2}$.*

**Lời giải.**
a) Đặt $a = x^2,\ b = y^2,\ c = z^2\ (x, y, z > 0) \Rightarrow xyz = 1$. Áp dụng Bài toán 1a cho $x, y, z$ có ngay đpcm.
b) Theo bất đẳng thức Cauchy: $a + b \ge 2\sqrt{ab},\ a + 1 \ge 2\sqrt{a} \Rightarrow 2a + b + 3 \ge 2(\sqrt{ab} + \sqrt{a} + 1)$. Do đó:
$$\sum \frac{1}{2a + b + 3} \le \frac{1}{2}\sum \frac{1}{\sqrt{ab} + \sqrt{a} + 1} = \frac{1}{2}.$$

*Nhận xét 1.* Tương tự từ Bài toán 1b ta cũng có $\sum \dfrac{1}{\sqrt{ab} + \sqrt{b} + 1} = 1$ và $\sum \dfrac{1}{a + 2b + 3} \le \dfrac{1}{2}$.

**Bài toán áp dụng số 2.** *Với $a, b, c > 0$ và $abc = 1$. Chứng minh rằng:*
$$\frac{1}{2a + b + 4} + \frac{1}{2b + c + 4} + \frac{1}{2c + a + 4} \le \frac{3}{7}.$$

**Lời giải.** Áp dụng Bài toán 2 cho $7$ số hạng (gồm $6$ số $2a + b + 3$ và số $6$):
$$\frac{1}{2a + b + 4} = \frac{6}{6(2a + b + 3) + 6} \le \frac{6}{7^2}\left(\frac{6}{2a + b + 3} + \frac{1}{6}\right) = \frac{6^2}{7^2}\cdot\frac{1}{2a + b + 3} + \frac{1}{7^2}.$$
Cộng ba bất đẳng thức tương tự và dùng Bài toán áp dụng 1b:
$$\text{VT} \le \frac{36}{49}\cdot\frac{1}{2} + \frac{3}{49} = \frac{21}{49} = \frac{3}{7}.$$

**Bài toán áp dụng số 3.** *Với $a, b, c > 0$ và $abc = 1$. Chứng minh rằng:*
$$\frac{1}{3a + 2b + c} + \frac{1}{3b + 2c + a} + \frac{1}{3c + 2a + b} \le \frac{1}{2}.$$

**Lời giải.** Theo Cauchy, $a + b + c \ge 3\sqrt[3]{abc} = 3 \Rightarrow 3a + 2b + c = (2a + b) + (a + b + c) \ge 2a + b + 3$. Suy ra $\dfrac{1}{3a + 2b + c} \le \dfrac{1}{2a + b + 3}$. Cộng tương tự và dùng Bài toán áp dụng 1b có đpcm.

**Bài toán áp dụng số 4.** *Với $a, b, c > 0$ và $abc = 1$. Chứng minh rằng:*
$$\frac{1}{2a + 5b + 2c + 9} + \frac{1}{2b + 5c + 2a + 9} + \frac{1}{2c + 5a + 2b + 9} \le \frac{1}{6}.$$

**Lời giải.** Sử dụng Bài toán 2:
$$\frac{1}{2a + 5b + 2c + 9} = \frac{1}{(2a + b + 3) + (2b + c + 3) + (2b + c + 3)} \le \frac{1}{9}\left(\frac{1}{2a + b + 3} + \frac{2}{2b + c + 3}\right).$$
Cộng vòng quanh và áp dụng Bài toán áp dụng 1b ta được $\text{VT} \le \dfrac{3}{9}\cdot\dfrac{1}{2} = \dfrac{1}{6}$.

**Bài toán áp dụng số 5.** *Với $a, b, c > 0$ và $abc = 1$. Chứng minh rằng:*
$$\frac{1}{\sqrt{3a + 4b + 2c} } + \frac{1}{\sqrt{3b + 4c + 2a} } + \frac{1}{\sqrt{3c + 4a + 2b} } \le 1.$$

**Lời giải.** Áp dụng Cauchy:
$$\frac{1}{\sqrt{3a + 4b + 2c} } = 3 \cdot \frac{1}{3} \cdot \frac{1}{\sqrt{3a + 4b + 2c} } \le \frac{3}{2}\left(\frac{1}{9} + \frac{1}{3a + 4b + 2c}\right) = \frac{1}{6} + \frac{3}{2}\cdot\frac{1}{3a + 4b + 2c}.$$
Ta lại có $3a + 4b + 2c = (a + 2b) + 2(a + b + c) \ge a + 2b + 6$, và theo Bài toán 2:
$$\frac{1}{a + 2b + 6} = \frac{2}{(a + 2b + 3) + (a + 2b + 3) + 6} \le \frac{2}{9}\left(\frac{2}{a + 2b + 3} + \frac{1}{6}\right) = \frac{4}{9}\cdot\frac{1}{a + 2b + 3} + \frac{1}{27}.$$
Suy ra $\dfrac{1}{\sqrt{3a + 4b + 2c} } \le \dfrac{2}{3}\cdot\dfrac{1}{a + 2b + 3} + \dfrac{2}{9}$. Cộng tương tự và áp dụng Nhận xét 1 có $\text{VT} \le \dfrac{2}{3}\cdot\dfrac{1}{2} + \dfrac{6}{9} = 1$.

## Một số bài tập vận dụng

Với $a, b, c > 0$ thỏa mãn $ab + bc + ca = \dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c}$ (tức $abc = 1$), chứng minh rằng:

a) $\dfrac{1}{5a + 4b + 3c + 12} + \dfrac{1}{5b + 4c + 3a + 12} + \dfrac{1}{5c + 4a + 3b + 12} \le \dfrac{1}{8}$.

b) $\dfrac{1}{a^3 + 2b^3 + 3} + \dfrac{1}{b^3 + 2c^3 + 3} + \dfrac{1}{c^3 + 2a^3 + 3} \le \dfrac{1}{2}$.

c) $\dfrac{1}{(a + 1)(b + 3) + 1} + \dfrac{1}{(b + 1)(c + 3) + 1} + \dfrac{1}{(c + 1)(a + 3) + 1} \le \dfrac{1}{3}$.

d) $\sqrt{\dfrac{1}{7a + 10b + c + 18} } + \sqrt{\dfrac{1}{7b + 10c + a + 18} } + \sqrt{\dfrac{1}{7c + 10a + b + 18} } \le \dfrac{1}{2}$.
