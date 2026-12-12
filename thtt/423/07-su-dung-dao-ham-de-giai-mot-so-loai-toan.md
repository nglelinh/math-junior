---
layout: thtt_article
title: "Sử dụng đạo hàm để giải một số loại toán"
slug: "07-su-dung-dao-ham-de-giai-mot-so-loai-toan"
section: "Chuẩn bị thi vào đại học"
author: "Lê Hồ Quý (GV THPT Duy Tân, Kon Tum)"
issue: 423
month: "09"
year: 2012
magazine_pages: "9–11"
pages: "9–11"
lang: vi
permalink: /thtt/423/07-su-dung-dao-ham-de-giai-mot-so-loai-toan/
---

Khi giải các bài toán xét sự tồn tại nghiệm của phương trình (PT), bất phương trình (BPT), hệ phương trình (HPT); tìm giá trị lớn nhất và nhỏ nhất của hàm số; tìm giới hạn của hàm số; chứng minh bất đẳng thức..., chúng ta có thể áp dụng phép tính đạo hàm như là một công cụ hữu hiệu.

## 1. Giải và biện luận phương trình, bất phương trình, hệ phương trình

Đối với các bài toán về nghiệm của PT, BPT mà tham số độc lập với ẩn hoặc biến đổi PT, BPT, đặt ẩn phụ để được điều đó thì ta có thể sử dụng phương pháp đạo hàm để giải. Lược đồ chung của phương pháp này như sau:

- Biến đổi PT (BPT) về dạng $f(x) = g(m)$ (hoặc $f(x) \ge g(m)$; hoặc $f(x) \le g(m)$).
- Khảo sát sự biến thiên của hàm số $y = f(x)$ trên tập xác định $D$ của nó.
- Xác định $\max\limits_{x \in D} f(x)$; $\min\limits_{x \in D} f(x)$.
- Từ bảng biến thiên, ta suy ra các giá trị của $m$ cần tìm.

**Thí dụ 1** *(Khối A – 2008).* *Tìm các giá trị của tham số $m$ để phương trình sau có đúng hai nghiệm thực phân biệt:*

$$\sqrt[4]{2x} + \sqrt{2x} + 2\sqrt[4]{6-x} + 2\sqrt{6-x} = m \quad (m \in \mathbb{R}).$$

**Lời giải.** Điều kiện $0 \le x \le 6$. Gọi vế trái của PT là $f(x)$, $x \in [0; 6]$. Ta có

$$f'(x) = \frac{1}{2}\left(\frac{1}{\sqrt[4]{(2x)^3}} - \frac{1}{\sqrt[4]{(6-x)^3}}\right) + \left(\frac{1}{\sqrt{2x}} - \frac{1}{\sqrt{6-x}}\right), \quad x \in (0; 6).$$

Đặt $u(x) = \dfrac{1}{\sqrt[4]{(2x)^3}} - \dfrac{1}{\sqrt[4]{(6-x)^3}}$, $v(x) = \dfrac{1}{\sqrt{2x}} - \dfrac{1}{\sqrt{6-x}}$, ta thấy $u(2) = v(2) = 0$ nên $f'(2) = 0$.

Mặt khác $u(x), v(x)$ cùng dương trên khoảng $(0; 2)$ và cùng âm trên khoảng $(2; 6)$. Ta có bảng biến thiên:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/423/figures/fig-05-dao-ham-bbt.svg' | relative_url }}" alt="Bảng biến thiên hàm số f(x) trong Thí dụ 1">
  <figcaption>Bảng biến thiên của $f(x)$ trên $[0; 6]$</figcaption>
</figure>

Do đó PT có đúng hai nghiệm khi và chỉ khi $2\sqrt{6} + 2\sqrt[4]{6} \le m < 3\sqrt{2} + 6$. $\blacksquare$

> **Lưu ý.** Cho hàm số $y = f(x)$ liên tục trên tập $I$.
> - PT $f(x) = m$ có nghiệm $x \in I \Leftrightarrow \min\limits_{x \in I} f(x) \le m \le \max\limits_{x \in I} f(x)$.
> - BPT $f(x) \le m$ có nghiệm $x \in I \Leftrightarrow \min\limits_{x \in I} f(x) \le m$.
> - BPT $f(x) \ge m$ có nghiệm $x \in I \Leftrightarrow \max\limits_{x \in I} f(x) \ge m$.

---

**Thí dụ 2.** *Tìm tất cả các giá trị của tham số $m$ để bất phương trình sau có nghiệm:*

$$x^3 + 3x^2 - 1 \le m(\sqrt{x} - \sqrt{x-1})^3.$$

**Lời giải.** Điều kiện $x \ge 1$. BPT đã cho tương đương với

$$\frac{x^3 + 3x^2 - 1}{(\sqrt{x} - \sqrt{x-1})^3} \le m \Leftrightarrow (x^3 + 3x^2 - 1)(\sqrt{x} + \sqrt{x-1})^3 \le m.$$

Xét hàm số $f(x) = (x^3 + 3x^2 - 1)(\sqrt{x} + \sqrt{x-1})^3$ có $f'(x) > 0$ với mọi $x \ge 1$ nên hàm số $f(x)$ đồng biến trên $[1; +\infty)$. Từ đó BPT $f(x) \le m$ có nghiệm $\Leftrightarrow m \ge \min\limits_{x \in [1; +\infty)} f(x) = f(1) = 3$.

> **Lưu ý.** Khi gặp hệ PT dạng
> $$\begin{cases} f(x) = f(y) & (1) \\ g(x, y) = 0 & (2) \end{cases}$$
> ta có thể tìm lời giải theo hai hướng sau:
> - *Hướng 1.* Biến đổi (1) về dạng $f(x) - f(y) = 0$, sau đó tìm cách đưa về PT tích.
> - *Hướng 2.* Xét hàm số $y = f(t)$ (thường là hàm số liên tục trên tập xác định của nó). Nếu hàm số $y = f(t)$ đơn điệu thì từ (1), ta suy ra $x = y$. Lúc đó, bài toán quy về giải hoặc biện luận PT (2) theo ẩn $x$. Nếu hàm số $y = f(t)$ có một cực trị tại $t = t_0$ thì nó thay đổi chiều biến thiên một lần khi qua $t_0$. Từ (1) suy ra $x = y$ hoặc $x, y$ nằm về hai phía của $t_0$.

---

**Thí dụ 3** *(Khối A – 2012).* *Giải hệ phương trình*

$$\begin{cases} x^3 - 3x^2 - 9x + 22 = y^3 + 3y^2 - 9y \\ x^2 + y^2 - x + y = \dfrac{1}{2} \end{cases} \quad (x, y \in \mathbb{R}).$$

**Lời giải.** Hệ đã cho được viết lại dưới dạng

$$\begin{cases} (x-1)^3 - 12(x-1) = (y+1)^3 - 12(y+1) & (1) \\ \left(x - \dfrac{1}{2}\right)^2 + \left(y + \dfrac{1}{2}\right)^2 = 1. & (2) \end{cases}$$

Từ (2) suy ra $\left|x - \dfrac{1}{2}\right| \le 1$; $\left|y + \dfrac{1}{2}\right| \le 1 \Leftrightarrow -\dfrac{3}{2} \le x - 1 \le \dfrac{1}{2}$; $-\dfrac{1}{2} \le y + 1 \le \dfrac{3}{2}$.

Xét hàm số $f(t) = t^3 - 12t$ trên $\left[-\dfrac{3}{2}; \dfrac{3}{2}\right]$. Ta có $f'(t) = 3(t^2 - 4) < 0, \; \forall t \in (-2; 2)$. Suy ra $f(t)$ là hàm nghịch biến trên $\left[-\dfrac{3}{2}; \dfrac{3}{2}\right]$.

Do đó (1) $\Leftrightarrow x - 1 = y + 1 \Leftrightarrow y = x - 2 \quad (3)$.

Thay (3) vào (2) và thu gọn, ta được

$$4x^2 - 8x + 3 = 0 \Leftrightarrow x = \frac{1}{2} \quad \text{hoặc} \quad x = \frac{3}{2}.$$

Vậy hệ đã cho có hai nghiệm $(x; y)$ là $\left(\dfrac{1}{2}; -\dfrac{3}{2}\right)$ hoặc $\left(\dfrac{3}{2}; -\dfrac{1}{2}\right)$. $\blacksquare$

## 2. Tìm giá trị lớn nhất và giá trị nhỏ nhất của hàm số

Để tìm giá trị lớn nhất và nhỏ nhất của một hàm số xét trên miền $D$ bằng phương pháp đạo hàm, ta tiến hành như sau:

- Sử dụng định lí về dấu tam thức bậc hai và dấu của nhị thức bậc nhất lập bảng biến thiên của hàm số trên miền $D$ đã cho.
- Dựa vào bảng biến thiên và so sánh các giá trị đặc biệt để suy ra đáp số của bài toán.

**Thí dụ 4.** *Tìm giá trị lớn nhất và nhỏ nhất của hàm số $y = \sqrt{2-x} + \sqrt{x+1} - \sqrt{2 + x - x^2}$.*

**Lời giải.** Tập xác định $D = [-1; 2]$. Đặt $t = \sqrt{2-x} + \sqrt{x+1} \; (\sqrt{3} \le t \le \sqrt{6})$, ta có

$$t^2 = 3 + 2\sqrt{(2-x)(x+1)} \Rightarrow \sqrt{2 + x - x^2} = \frac{t^2 - 3}{2}.$$

Khi đó

$$y = g(t) = t - \frac{t^2 - 3}{2} = -\frac{1}{2}t^2 + t + \frac{3}{2}, \quad \forall t \in [\sqrt{3}; \sqrt{6}].$$

Bài toán quy về tìm giá trị lớn nhất và nhỏ nhất của hàm số $y = g(t) = -\dfrac{1}{2}t^2 + t + \dfrac{3}{2}$ trên đoạn $[\sqrt{3}; \sqrt{6}]$.

Ta có $g'(t) = 1 - t < 0, \; \forall t \in [\sqrt{3}; \sqrt{6}]$, suy ra hàm số $g(t)$ luôn nghịch biến trên đoạn $[\sqrt{3}; \sqrt{6}]$.

Do đó $\max\limits_{t \in [\sqrt{3}; \sqrt{6}]} g(t) = g(\sqrt{3}) = \sqrt{3}$; $\min\limits_{t \in [\sqrt{3}; \sqrt{6}]} g(t) = g(\sqrt{6}) = \sqrt{6} - \dfrac{3}{2}$.

Vậy $\max\limits_{x \in [-1; 2]} y = \sqrt{3}$; $\min\limits_{x \in [-1; 2]} y = \sqrt{6} - \dfrac{3}{2}$. $\blacksquare$

*Lưu ý.* Trong bài toán tìm giá trị lớn nhất và nhỏ nhất của hàm số $y = f(x)$, khi đặt ẩn phụ $t = g(x)$, ta phải tìm điều kiện của ẩn phụ đó bằng cách tìm tập giá trị của hàm số $g(x)$.

## 3. Tìm giới hạn của hàm số

Để tìm $\lim\limits_{x \to x_0} f(x)$ nhờ định nghĩa đạo hàm, ta có thể tiến hành các bước sau:

- Chọn hàm số $g(x)$ thích hợp và khảo sát tính có đạo hàm của nó.
- Biểu diễn hàm $f(x)$ dưới dạng tỉ số giữa số gia của hàm số $g(x)$ và số gia của đối số tại điểm $x = x_0$. Khi đó $\lim\limits_{x \to x_0} f(x) = g'(x_0)$.
- Tính $g'(x_0)$ và đó chính là giới hạn cần tìm.

**Thí dụ 5.** *Tính giới hạn*

$$I = \lim_{x \to 1} \frac{\sqrt{5-x} - \sqrt[3]{x^2+7}}{x^2 - 1}.$$

**Lời giải.** Đặt $g(x) = \sqrt{5-x} - \sqrt[3]{x^2+7} \Rightarrow g(1) = 0$.

Ta có $g'(x) = \dfrac{-1}{2\sqrt{5-x}} - \dfrac{2x}{3\sqrt[3]{(x^2+7)^2}} \Rightarrow g'(1) = -\dfrac{5}{12}$.

Do đó

$$I = \lim_{x \to 1} \frac{\dfrac{\sqrt{5-x} - \sqrt[3]{x^2+7}}{x-1}}{x+1} = \frac{\lim\limits_{x \to 1} \dfrac{g(x) - g(1)}{x-1}}{\lim\limits_{x \to 1} (x+1)} = \frac{g'(1)}{2} = -\frac{5}{24}. \quad \blacksquare$$

## 4. Chứng minh bất đẳng thức

Phương pháp sử dụng đạo hàm để chứng minh bất đẳng thức dựa trên mối liên hệ giữa tính đơn điệu của hàm số với đạo hàm của nó. Để sử dụng phương pháp này, điều quan trọng là tương ứng với mỗi bất đẳng thức cần chứng minh, ta cần xây dựng một hàm số, rồi nghiên cứu tính đơn điệu của nó trên các đoạn thích hợp.

**Thí dụ 6** *(Khối A – 2003).* *Cho $x, y, z$ là ba số dương và $x + y + z \le 1$. Chứng minh rằng*

$$\sqrt{x^2 + \frac{1}{x^2}} + \sqrt{y^2 + \frac{1}{y^2}} + \sqrt{z^2 + \frac{1}{z^2}} \ge \sqrt{82}.$$

**Lời giải.** Gọi $P$ là vế trái của bất đẳng thức. Đặt $\vec{u} = \left(x; \dfrac{1}{x}\right)$, $\vec{v} = \left(y; \dfrac{1}{y}\right)$, $\vec{w} = \left(z; \dfrac{1}{z}\right)$ thì

$$P = |\vec{u}| + |\vec{v}| + |\vec{w}| \ge |\vec{u} + \vec{v} + \vec{w}|$$

hay

$$P = \sqrt{x^2 + \frac{1}{x^2}} + \sqrt{y^2 + \frac{1}{y^2}} + \sqrt{z^2 + \frac{1}{z^2}} \ge \sqrt{(x+y+z)^2 + \left(\frac{1}{x} + \frac{1}{y} + \frac{1}{z}\right)^2}.$$

Mặt khác $x + y + z \ge 3\sqrt[3]{xyz}$; $\dfrac{1}{x} + \dfrac{1}{y} + \dfrac{1}{z} \ge 3\sqrt[3]{\dfrac{1}{xyz}}$.

Do đó $P \ge \sqrt{9t + \dfrac{9}{t}}$, với $t = (\sqrt[3]{xyz})^2$, trong đó $0 < t \le \left(\dfrac{x+y+z}{3}\right)^2 \le \dfrac{1}{9}$.

Xét hàm số $g(t) = 9t + \dfrac{9}{t}$ trên $\left(0; \dfrac{1}{9}\right]$, ta có $g'(t) = 9 - \dfrac{9}{t^2} < 0, \; \forall t \in \left(0; \dfrac{1}{9}\right]$, nên hàm số $g(t)$ nghịch biến trên $\left(0; \dfrac{1}{9}\right]$. Vậy với $t \in \left(0; \dfrac{1}{9}\right]$ ta có $g(t) \ge g\!\left(\dfrac{1}{9}\right) = 82$ hay $P \ge \sqrt{g(t)} \ge \sqrt{82}$.

Đẳng thức xảy ra khi và chỉ khi $x = y = z = \dfrac{1}{3}$. $\blacksquare$

## Bài tập

1. Tìm các giá trị của tham số $m$ để phương trình sau có nghiệm:
   $$x\sqrt{x} + \sqrt{x+12} = m(\sqrt{5-x} + \sqrt{4-x}).$$
2. Tìm các giá trị của tham số $m$ để bất phương trình sau nghiệm đúng với mọi $x \in [-3; 6]$:
   $$\sqrt{x+3} + \sqrt{6-x} - m^2 + m - 1 \le \sqrt{18 + 3x - x^2}.$$
3. Giải hệ phương trình
   $$\begin{cases} x^3 y - y^4 = 28 \\ x^2 y + 2xy^2 + y^3 = 18\sqrt{2}. \end{cases}$$
4. Tìm giá trị lớn nhất và nhỏ nhất của các hàm số:
   a) $y = \sqrt{2x+1} + \sqrt{1-2x} + 2\sqrt{1 - 4x^2}$;
   b) $y = \sin x + \cos x - \sin 2x - 2$.
5. Tìm các giới hạn:
   a) $\lim\limits_{x \to 0} \dfrac{\sqrt{1+2x} - \sqrt[3]{1+3x}}{x^2}$;
   b) $\lim\limits_{x \to 0} \dfrac{e^{-2x^2} - \sqrt[3]{1+x^2}}{\ln(1+x)}$.
6. Cho các số thực dương $x, y, z$ thỏa mãn các điều kiện $x + y + z = 4$ và $xyz = 3$. Chứng minh rằng
   $$183 - 165\sqrt{5} \le x^4 + y^4 + z^4 \le 18.$$
