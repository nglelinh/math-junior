---
layout: thtt_article
title: "Chuẩn hoá trong chứng minh bất đẳng thức đối xứng thuần nhất"
slug: "01-chuan-hoa-trong-chung-minh-bat-dang-thuc-doi-xung-thuan-nhat"
section: "Dành cho Trung học cơ sở"
author: "Thái Nhật Phượng (GV THCS Nguyễn Văn Trỗi, Cam Nghĩa – Cam Ranh – Khánh Hoà)"
issue: 443
month: "05"
year: 2014
magazine_pages: "1–2"
pages: "1–2"
lang: vi
permalink: /thtt/443/01-chuan-hoa-trong-chung-minh-bat-dang-thuc-doi-xung-thuan-nhat/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/443/photos/header-thcs.webp' | relative_url }}" alt="Dành cho Trung học cơ sở">
</figure>

Trước hết ta nhắc lại bất đẳng thức (BĐT) đối xứng thuần nhất tức là bất đẳng thức vừa đối xứng vừa thuần nhất:

- Một bất đẳng thức được gọi là BĐT đối xứng nếu hoán vị hai biến bất kì thì BĐT đó không đổi (các biến có vai trò như nhau).
- Một bất đẳng thức được gọi là BĐT thuần nhất nếu nhân mỗi biến với một số $t > 0$ thì BĐT đó không đổi.

Để chứng minh BĐT đối xứng thuần nhất ta có thể chuẩn hoá (chọn một giá trị nào đó cho một biểu thức đối xứng) rồi đi chứng minh BĐT đối xứng có điều kiện.

Sau đây là một số bài toán minh hoạ:

**Bài toán 1.** *Chứng minh rằng*

$$x^4 + y^4 + 4x^2y^2 \ge 3xy(x^2 + y^2) \tag{1}$$

**Lời giải.** BĐT (1) đối xứng vì hoán vị $x$ và $y$ thì (1) không đổi và BĐT (1) thuần nhất vì thay $x, y$ lần lượt bằng $tx, ty$ ($t > 0$) thì (1) không đổi. Từ đó ta có thể giả sử $x^2 + y^2 = 1$.

Suy ra $xy \le \frac{1}{2}$. BĐT (1) trở thành:

$$(x^2 + y^2)^2 + 2x^2y^2 \ge 3xy \Leftrightarrow 2x^2y^2 - 3xy + 1 \ge 0 \Leftrightarrow (2xy - 1)(xy - 1) \ge 0$$

(BĐT này đúng vì $xy \le \frac{1}{2}$).

Vậy BĐT (1) đúng. Đẳng thức xảy ra $\Leftrightarrow x = y$. $\blacksquare$

**Bài toán 2.** *Chứng minh rằng*

$$3(x^4 + y^4 + z^4) \ge (x + y + z)(x^3 + y^3 + z^3) \tag{2a}$$

**Lời giải.** BĐT (2a) đối xứng thuần nhất, ta có thể giả sử rằng $x + y + z = 3$.

Khi đó BĐT (2a)

$$\Leftrightarrow x^4 + y^4 + z^4 \ge x^3 + y^3 + z^3 \tag{2b}$$

Ta có:

$$x^4 - x^3 - x + 1 = x^3(x - 1) - (x - 1) = (x - 1)^2(x^2 + x + 1) \ge 0$$

$\Rightarrow x^4 \ge x^3 + x - 1$. Tương tự $y^4 \ge y^3 + y - 1$, $z^4 \ge z^3 + z - 1$.

Cộng ba BĐT cùng chiều và kết hợp với $x + y + z = 3$ ta được BĐT (2b).

Suy ra BĐT (2a) được chứng minh. Đẳng thức xảy ra $\Leftrightarrow x = y = z$. $\blacksquare$

**Bài toán 3.** *Với $x, y, z \ge 0$, chứng minh rằng*

$$\sqrt{\frac{xy + yz + zx}{3}} \le \sqrt[3]{\frac{(x + y)(y + z)(z + x)}{8}} \tag{3}$$

**Lời giải.** BĐT (3) đối xứng thuần nhất, ta có thể giả sử $xy + yz + zx = 3$.

Khi đó $x + y + z \ge 3$ và $xyz \le 1$. Ta có:

$$(x + y)(y + z)(z + x) = (x + y + z)(xy + yz + zx) - xyz \ge 3 \cdot 3 - 1 = 8.$$

Suy ra

$$\sqrt{\frac{xy + yz + zx}{3}} = 1 \le \sqrt[3]{\frac{(x + y)(y + z)(z + x)}{8}}.$$

Đẳng thức xảy ra $\Leftrightarrow x = y = z$. $\blacksquare$

**Bài toán 4.** *Cho $x > 0, y > 0$. Chứng minh rằng*

$$\frac{x^4 + y^4}{(x + y)^4} + \frac{\sqrt{xy}}{x + y} \ge \frac{5}{8} \tag{4}$$

**Lời giải.** BĐT (4) đối xứng thuần nhất, ta có thể giả sử $x + y = 1$, suy ra $\sqrt{xy} \le \frac{1}{2}$.

Khi đó BĐT (4) $\Leftrightarrow x^4 + y^4 + \sqrt{xy} \ge \frac{5}{8}$

$$\Leftrightarrow (1 - 2t^2)^2 - 2t^4 + t \ge \frac{5}{8} \quad \left(\text{với } t = \sqrt{xy} \text{ và } 0 < t \le \frac{1}{2}\right)$$

$$\Leftrightarrow 16t^4 - 32t^2 + 8t + 3 \ge 0$$

$$\Leftrightarrow (4t^2 - 3)(4t^2 - 1) + 8t(1 - 2t) \ge 0$$

(BĐT này luôn đúng với $0 < t \le \frac{1}{2}$). Vậy BĐT (4) đúng.

Đẳng thức xảy ra $\Leftrightarrow x = y$. $\blacksquare$

**Bài toán 5.** *Cho $x, y, z > 0$. Chứng minh rằng*

$$\frac{x(y + z)}{x^2 + (y + z)^2} + \frac{y(z + x)}{y^2 + (z + x)^2} + \frac{z(x + y)}{z^2 + (x + y)^2} \le \frac{6}{5} \tag{5}$$

**Lời giải.** BĐT (5) đối xứng thuần nhất, ta có thể giả sử rằng $x + y + z = 1$.

Ta có:

$$1 - 2x + 2x^2 = 1 - 2x(1 - x) \ge 1 - \frac{(x + 1)^2}{4} = \frac{(1 - x)(3 + x)}{4}.$$

Suy ra:

$$\frac{x(1 - x)}{1 - 2x + 2x^2} \le \frac{4x}{3 + x} = 4 - \frac{12}{3 + x}.$$

Tương tự $\frac{y(1 - y)}{1 - 2y + 2y^2} \le 4 - \frac{12}{3 + y}$, $\frac{z(1 - z)}{1 - 2z + 2z^2} \le 4 - \frac{12}{3 + z}$.

Từ đó BĐT (5) có

$$\begin{aligned}
\text{VT (5)} &= \frac{x(1 - x)}{1 - 2x + 2x^2} + \frac{y(1 - y)}{1 - 2y + 2y^2} + \frac{z(1 - z)}{1 - 2z + 2z^2} \\
&\le 12 - 12\left(\frac{1}{3 + x} + \frac{1}{3 + y} + \frac{1}{3 + z}\right) \\
&\le 12 - 12 \cdot \frac{(1 + 1 + 1)^2}{3 + x + 3 + y + 3 + z} \\
&= 12\left(1 - \frac{9}{10}\right) = \frac{6}{5} \quad (\text{đpcm}).
\end{aligned}$$

Đẳng thức xảy ra $\Leftrightarrow x = y = z$. $\blacksquare$

## Bài tập

Với $x, y, z > 0$. Chứng minh các BĐT sau đây:

1. $\dfrac{x^3 + y^3}{2} \ge \left(\dfrac{x + y}{2}\right)^3$.
2. $3(x^3 + y^3 + z^3) \ge (x + y + z)(x^2 + y^2 + z^2)$.
3. $\dfrac{x^3}{yz} + \dfrac{y^3}{zx} + \dfrac{z^3}{xy} \ge x + y + z$.
4. $x^2(y + z) + y^2(z + x) + z^2(x + y) \le 2(x^3 + y^3 + z^3)$.
5. $x^2(y + z) + y^2(z + x) + z^2(x + y) \ge (xy + yz + zx)\sqrt[3]{(x + y)(y + z)(z + x)}$.
6. $\dfrac{(2x + y + z)^2}{2x^2 + (y + z)^2} + \dfrac{(2y + z + x)^2}{2y^2 + (z + x)^2} + \dfrac{(2z + x + y)^2}{2z^2 + (x + y)^2} \le 8$.
7. $\dfrac{(y + z - x)^2}{(y + z)^2 + x^2} + \dfrac{(z + x - y)^2}{(z + x)^2 + y^2} + \dfrac{(x + y - z)^2}{(x + y)^2 + z^2} \ge \dfrac{3}{5}$.
