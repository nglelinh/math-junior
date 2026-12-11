---
layout: thtt_article
title: "Khảo sát hàm số để chứng minh bất đẳng thức nhiều biến"
slug: "04-khao-sat-ham-so-de-chung-minh-bat-dang-thuc-nhieu-bien"
section: "Chuẩn bị thi vào đại học"
author: "Võ Hữu Hà (GV trường THPT Cẩm Xuyên, Hà Tĩnh)"
issue: 408
month: "06"
year: 2011
magazine_pages: "5–7"
pages: "5–7"
lang: vi
permalink: /thtt/408/04-khao-sat-ham-so-de-chung-minh-bat-dang-thuc-nhieu-bien/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/408/photos/header-dh.webp' | relative_url }}" alt="Chuẩn bị cho kì thi tốt nghiệp THPT và thi vào Đại học">
</figure>

### 1. Nội dung phương pháp

Xét bài toán chứng minh bất đẳng thức dạng: cho $a_1, a_2, \dots, a_n \in D$ thỏa mãn

$$g(a_1) + g(a_2) + \dots + g(a_n) \ge \;(\text{hoặc } \le)\; n g(\alpha) \quad (\alpha \in D),$$

chứng minh rằng $f(a_1) + f(a_2) + \dots + f(a_n) \ge n f(\alpha)$ (hoặc $\le n f(\alpha)$).

Ta xét hàm phụ $h(t) = f(t) - m g(t)$ với $t \in D$, trong đó tham số $m$ được chọn sao cho $h'(\alpha) = 0$, tức là

$$m = \frac{f'(\alpha)}{g'(\alpha)}.$$

Nếu $h(t)$ đạt cực tiểu (hoặc cực đại) trên $D$ tại $t_0 = \alpha$ thì $f(t) - m g(t) \ge f(\alpha) - m g(\alpha)$ (hoặc $\le$), thay $t = a_i$ rồi cộng theo vế sẽ thu được điều phải chứng minh. Đẳng thức xảy ra khi và chỉ khi $a_1 = a_2 = \dots = a_n = \alpha$.

### 2. Một số bài toán minh họa

**Bài toán 1.** *Cho $x, y, z > 0$ thỏa mãn $x + y + z \le 1$. Chứng minh rằng*

$$\sqrt{x^2 + \frac{1}{x^2}} + \sqrt{y^2 + \frac{1}{y^2}} + \sqrt{z^2 + \frac{1}{z^2}} \ge \sqrt{82}.$$

*Phân tích.* Chọn $g(t) = t$, $f(t) = \sqrt{t^2 + \dfrac{1}{t^2}}$, $n = 3$, $\alpha = \dfrac{1}{3}$. Khi đó $m = \dfrac{f'(1/3)}{g'(1/3)} = -\dfrac{40\sqrt{82}}{41}$.

**Lời giải.** Ta có $x, y, z \in (0; 1)$. Xét hàm số $h(t) = \sqrt{t^2 + \dfrac{1}{t^2}} + \dfrac{40\sqrt{82}}{41}t$ trên $(0; 1)$. Đạo hàm:

$$h'(t) = \frac{t^4 - 1}{t^2\sqrt{t^4 + 1}} + \frac{40\sqrt{82}}{41} = 0 \Leftrightarrow t = \frac{1}{3} \in (0; 1).$$

Trên $(0; 1/3)$, $h'(t) < 0$; trên $(1/3; 1)$, $h'(t) > 0$. Do đó $h(t) \ge h\left(\dfrac{1}{3}\right) = \dfrac{27\sqrt{82}}{41}$, tức là

$$\sqrt{t^2 + \frac{1}{t^2}} \ge -\frac{40\sqrt{82}}{41}t + \frac{27\sqrt{82}}{41}, \quad \forall t \in (0; 1).$$

Thay $t$ bởi $x, y, z$ và cộng theo vế:

$$\sum \sqrt{x^2 + \frac{1}{x^2}} \ge -\frac{40\sqrt{82}}{41}(x + y + z) + \frac{81\sqrt{82}}{41} \ge \sqrt{82}. \quad \blacksquare$$

*Nhận xét.* Có thể chọn $g(t) = \dfrac{1}{t}$ và xét $h(t) = \sqrt{t^2 + \dfrac{1}{t^2}} - \dfrac{40\sqrt{82}}{9 \cdot 41} \cdot \dfrac{1}{t}$ để chứng minh BĐT mạnh hơn với điều kiện $xy + yz + zx \ge 9xyz$.

**Bài toán 2.** *Cho $a, b, c > 0$ thỏa mãn $a^2 + b^2 + c^2 = 1$. Chứng minh rằng*

$$\frac{1}{1 - a} + \frac{1}{1 - b} + \frac{1}{1 - c} \ge \frac{3\sqrt{3} + 9}{2}.$$

*Phân tích.* Chọn $g(t) = t^2$, $f(t) = \dfrac{1}{1 - t}$, $\alpha = \dfrac{1}{\sqrt{3}}$, ta có $m = \dfrac{f'(\alpha)}{g'(\alpha)} = \dfrac{9 + 6\sqrt{3}}{4}$.

**Lời giải.** Với $a, b, c \in (0; 1)$, xét $h(t) = \dfrac{1}{1 - t} - \dfrac{9 + 6\sqrt{3}}{4}t^2$ trên $(0; 1)$.

$$h'(t) = \frac{1}{(1 - t)^2} - \frac{9 + 6\sqrt{3}}{2}t = 0 \Leftrightarrow 3\sqrt{3}t^3 - 6\sqrt{3}t^2 + 3\sqrt{3}t - 4 + 2\sqrt{3} = 0$$

có các nghiệm $t_1 = \dfrac{6\sqrt{3} - 3 - \sqrt{36\sqrt{3} - 27}}{6\sqrt{3}} \in (0; 1)$, $t_2 = \dfrac{\sqrt{3}}{3} \in (0; 1)$ và $t_3 > 1$.

Lập bảng biến thiên trên $(0; 1)$: $h$ tăng trên $(0; t_1)$ từ $h(0) = 1$, giảm trên $(t_1; t_2)$ xuống $h(t_2) = \dfrac{3}{4}$, rồi tăng trên $(t_2; 1)$. Suy ra $h(t) \ge \dfrac{3}{4}$ với mọi $t \in (0; 1)$, hay

$$\frac{1}{1 - t} \ge \frac{9 + 6\sqrt{3}}{4}t^2 + \frac{3}{4}, \quad \forall t \in (0; 1).$$

Thay $t$ bởi $a, b, c$ rồi cộng lại được $\sum \dfrac{1}{1 - a} \ge \dfrac{9 + 6\sqrt{3}}{4}(a^2 + b^2 + c^2) + \dfrac{9}{4} = \dfrac{9 + 3\sqrt{3}}{2}$. $\blacksquare$

*Nhận xét.* Cả phương pháp hàm lồi lẫn phương pháp tiếp tuyến thông thường đều không xử lí trực tiếp được bài toán 2.

**Bài toán 3.** *Cho $a, b, c > 0$ thỏa mãn $abc = 1$. Chứng minh rằng*

$$\frac{a}{\sqrt{1 + a}} + \frac{b}{\sqrt{1 + b}} + \frac{c}{\sqrt{1 + c}} \ge \frac{3\sqrt{2}}{2}.$$

**Lời giải.** Đặt $x = \ln a, y = \ln b, z = \ln c$ thì $x + y + z = 0$. BĐT trở thành

$$\frac{e^x}{\sqrt{1 + e^x}} + \frac{e^y}{\sqrt{1 + e^y}} + \frac{e^z}{\sqrt{1 + e^z}} \ge \frac{3\sqrt{2}}{2}.$$

Xét $h(t) = \dfrac{e^t}{\sqrt{1 + e^t}} - \dfrac{3\sqrt{2}}{8}t$ trên $\mathbb{R}$. Đạo hàm $h'(t) = \dfrac{e^{2t} + 2e^t}{2\sqrt{(1 + e^t)^3}} - \dfrac{3\sqrt{2}}{8} = 0 \Leftrightarrow t = 0$.

Hàm $h(t)$ giảm trên $(-\infty; 0)$ và tăng trên $(0; +\infty)$, nên $h(t) \ge h(0) = \dfrac{\sqrt{2}}{2} \; \forall t \in \mathbb{R}$, tức $\dfrac{e^t}{\sqrt{1 + e^t}} \ge \dfrac{3\sqrt{2}}{8}t + \dfrac{\sqrt{2}}{2}$. Thay $t = x, y, z$ và cộng lại thu được đpcm. Đẳng thức xảy ra khi $a = b = c = 1$. $\blacksquare$

**Bài toán 4 (USAMO 2003).** *Cho các số dương $a, b, c$. Chứng minh rằng*

$$\frac{(2a + b + c)^2}{2a^2 + (b + c)^2} + \frac{(2b + c + a)^2}{2b^2 + (c + a)^2} + \frac{(2c + a + b)^2}{2c^2 + (a + b)^2} \le 8.$$

**Lời giải.** Chuẩn hóa: đặt $x = \dfrac{3a}{a + b + c}$, $y = \dfrac{3b}{a + b + c}$, $z = \dfrac{3c}{a + b + c}$ thì $x, y, z \in (0; 3)$ và $x + y + z = 3$. BĐT trở thành

$$\frac{x^2 + 6x + 9}{3x^2 - 6x + 9} + \frac{y^2 + 6y + 9}{3y^2 - 6y + 9} + \frac{z^2 + 6z + 9}{3z^2 - 6z + 9} \le 8.$$

Xét $h(t) = \dfrac{t^2 + 6t + 9}{3t^2 - 6t + 9} - 11t$ với $t \in (0; 3)$ (lưu ý: theo chuẩn hệ số tiếp tuyến tại $t=1$, $f'(1) = \frac{4}{3}$, trên bản in tạp chí ghi hệ số $11$ nên đạo hàm $h'(t) = \dfrac{-19t^2 + 16t + 3}{(t^2 - 2t + 3)^2} = 0 \Leftrightarrow t = 1$ trên $(0; 3)$ — chính xác là đạo hàm của $\frac{3(t^2+6t+9)}{3t^2-6t+9}$ hay $f(t)$ nhân $3$; ta ghi đúng theo bài báo: $h(t) \le h(1) = -\dfrac{25}{3}$). Suy ra

$$\frac{t^2 + 6t + 9}{3t^2 - 6t + 9} \le 11t - \frac{25}{3}.$$

Thay $t$ bởi $x, y, z$ rồi cộng theo vế ta được vế trái $\le 11(x + y + z) - 25 = 8$. $\blacksquare$

### Bài tập tự luyện

1. Cho $x, y > 0$ thỏa mãn $x + y = 1$. Tìm GTNN của $A = \dfrac{x}{\sqrt{1 - x}} + \dfrac{y}{\sqrt{1 - y}}$.
2. Cho $a, b, c > 0$ thỏa mãn $a^2 + b^2 + c^2 = 3$. Chứng minh $\dfrac{1}{2 - a} + \dfrac{1}{2 - b} + \dfrac{1}{2 - c} \ge 3$.
3. Cho $a, b, c > 0$ thỏa mãn $a + b + c = 3$. Chứng minh $\dfrac{1}{a^2} + \dfrac{1}{b^2} + \dfrac{1}{c^2} \ge a^2 + b^2 + c^2$.
4. Cho $a, b, c > 0$. Chứng minh $\dfrac{(b + c - a)^2}{(b + c)^2 + a^2} + \dfrac{(c + a - b)^2}{(c + a)^2 + b^2} + \dfrac{(a + b - c)^2}{(a + b)^2 + c^2} \ge \dfrac{3}{5}$.
5. Cho $a, b, c > 0$ thỏa mãn $a + b + c = 1$. Chứng minh $\dfrac{a}{1 + a^2} + \dfrac{b}{1 + b^2} + \dfrac{c}{1 + c^2} \le \dfrac{9}{10}$.
6. Cho $a, b, c > 0$ thỏa mãn $abc = 1$. Chứng minh $\dfrac{1}{a^2 - a + 1} + \dfrac{1}{b^2 - b + 1} + \dfrac{1}{c^2 - c + 1} \ge 1$.
