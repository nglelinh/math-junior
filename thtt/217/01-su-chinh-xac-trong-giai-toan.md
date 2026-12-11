---
layout: thtt_article
title: "Sự chính xác trong giải toán"
slug: "01-su-chinh-xac-trong-giai-toan"
section: "Dành cho các bạn Trung học cơ sở"
author: "Vũ Hữu Bình (Hà Nội)"
issue: 217
month: "7"
year: 1995
magazine_pages: "1"
pages: "1"
lang: vi
permalink: /thtt/217/01-su-chinh-xac-trong-giai-toan/
---

### 1. Một sai lầm dễ mắc

Chúng ta đã quá quen thuộc khi viết $2$ thành $\sqrt{2}\cdot\sqrt{2}$, viết $3$ thành $\sqrt{3}\cdot\sqrt{3}$. Nhưng hãy cẩn thận: không phải lúc nào cũng viết được $a$ thành $\sqrt{a}\cdot\sqrt{a}$. Chỉ có điều đó với $a \ge 0$, nhưng với $a < 0$ thì $a = -\sqrt{-a}\cdot\sqrt{-a}$.

Trong chương trình Đại số lớp 9, đã có hằng đẳng thức $\sqrt{A^2} = |A|$ nhưng nhiều học sinh lớp 9 vẫn mắc sai lầm khi giải bài toán sau:

**Bài toán.** Rút gọn biểu thức

$$M = \frac{x + 3 + 2\sqrt{x^2 - 9}}{2x - 6 + \sqrt{x^2 - 9}} \qquad (1)$$

Đa số các bạn biến đổi như dưới đây:

$$M = \frac{\sqrt{x+3}\cdot\sqrt{x+3} + 2\sqrt{(x+3)(x-3)}}{2\sqrt{x-3}\cdot\sqrt{x-3} + \sqrt{(x+3)(x-3)}} = \frac{\sqrt{x+3}\left(\sqrt{x+3} + 2\sqrt{x-3}\right)}{\sqrt{x-3}\left(2\sqrt{x-3} + \sqrt{x+3}\right)} = \sqrt{\frac{x+3}{x-3}} \qquad (2)$$

Cách giải trên hiển nhiên không đúng. Thật vậy với $x = -5$ chẳng hạn thì biểu thức $M$ có nghĩa ($M = \dfrac{-5 + 3 + 2\cdot 4}{2(-5) - 6 + 4} = \dfrac{6}{-12} = -\dfrac{1}{2}$) nhưng $\sqrt{x+3}$ lại không có nghĩa.

Biểu thức rút gọn $M = \sqrt{\dfrac{x+3}{x-3}}$ cũng không đúng với $x = -5$, khi đó $M = -\dfrac{1}{2}$ nhưng

$$\sqrt{\frac{x+3}{x-3}} = \sqrt{\frac{-5+3}{-5-3}} = \sqrt{\frac{1}{4}} = \frac{1}{2} \quad (!)$$

Vì sao có sai lầm trên? Ta biết rằng tập xác định của biểu thức $M$ là:

$$\left[\begin{aligned} &x > 3 \\ &x \le -3 \end{aligned}\right.$$

Lời giải trên chỉ đúng với $x > 3$. Còn phải xét trường hợp $x \le -3$.

### 2. Lời giải đúng

- **Trường hợp $x > 3$:** Giải như trên.
- **Trường hợp $x \le -3$:** Ta có $3 - x > -3 - x \ge 0$, do đó:

$$M = \frac{-\sqrt{-x-3}\cdot\sqrt{-x-3} + 2\sqrt{-x-3}\cdot\sqrt{3-x}}{-2\sqrt{3-x}\cdot\sqrt{3-x} + \sqrt{-x-3}\cdot\sqrt{3-x}} = \frac{\sqrt{-x-3}\left(-\sqrt{-x-3} + 2\sqrt{3-x}\right)}{-\sqrt{3-x}\left(2\sqrt{3-x} - \sqrt{-x-3}\right)}$$

$$= -\frac{\sqrt{-x-3}}{\sqrt{3-x}} = -\sqrt{\frac{-x-3}{3-x}} = -\sqrt{\frac{x+3}{x-3}} \qquad (3)$$

Cả hai kết quả (2) và (3) có thể viết chung được dưới dạng $\dfrac{\sqrt{x^2 - 9}}{x - 3}$.

### 3. Một lời giải khác

Nhân cả tử và mẫu của $M$ với biểu thức liên hợp của mẫu:

$$\begin{aligned}
M &= \frac{\left(x + 3 + 2\sqrt{x^2 - 9}\right)\left[2(x - 3) - \sqrt{x^2 - 9}\right]}{\left[2(x - 3) + \sqrt{x^2 - 9}\right]\left[2(x - 3) - \sqrt{x^2 - 9}\right]} \\
&= \frac{2(x^2 - 9) - (x + 3)\sqrt{x^2 - 9} + 4(x - 3)\sqrt{x^2 - 9} - 2(x^2 - 9)}{4(x - 3)^2 - (x^2 - 9)} \\
&= \frac{(4x - 12 - x - 3)\sqrt{x^2 - 9}}{(x - 3)(4x - 12 - x - 3)} = \frac{3(x - 5)\sqrt{x^2 - 9}}{3(x - 5)(x - 3)} = \frac{\sqrt{x^2 - 9}}{x - 3}.
\end{aligned}$$

Lời giải này khá gọn, tuy nhiên phải nêu điều kiện rút gọn là $x \ne 5$.

Số $5$ ở đâu ra? Đó chính là giá trị của $x$ làm cho biểu thức liên hợp đem nhân vào bằng $0$. Như thế, sau khi đặt điều kiện $x \ne 5$, ta phải xét trường hợp $x = 5$. Với $x = 5$ thì $M = 2$. Do biểu thức kết quả $\dfrac{\sqrt{x^2 - 9}}{x - 3}$ cũng có giá trị bằng $2$ khi $x = 5$ nên đáp số $\dfrac{\sqrt{x^2 - 9}}{x - 3}$ là đáp số chung cho cả hai trường hợp $x \ne 5$ và $x = 5$.

### 4. Đôi lời kết luận

Một bài toán đơn giản, nhưng trình bày lời giải cho chặt chẽ, chính xác lại không đơn giản chút nào!

Sự chính xác trong giải toán, đó là một trong những vẻ đẹp muôn thuở của toán học.

Để luyện tập, các bạn hãy rút gọn các biểu thức sau:

$$A = \frac{x^2 + 5x + 6 + x\sqrt{9 - x^2}}{3x - x^2 + (x + 2)\sqrt{9 - x^2}}, \qquad B = \frac{(x^2 + x - 2) + (x + 1)\sqrt{x^2 - 4}}{(x^2 - x - 2) + (x - 1)\sqrt{x^2 - 4}}.$$
