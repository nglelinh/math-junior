---
layout: thtt_article
title: "Hệ đối xứng hai ẩn kiểu II"
slug: "07-he-doi-xung-hai-an-kieu-ii"
section: "Dành cho các bạn chuẩn bị thi vào đại học"
author: "Lê Thống Nhất"
issue: 199
month: "1"
year: 1994
magazine_pages: "12–13"
pages: "12–13"
lang: vi
permalink: /thtt/199/07-he-doi-xung-hai-an-kieu-ii/
---

Một số loại hệ phương trình thường gặp trong các kì thi vào Đại học và Cao đẳng chưa được trình bày chính thức ở sách giáo khoa. Một trong những loại ấy là *hệ đối xứng hai ẩn kiểu II*.

**Định nghĩa:** Hệ phương trình hai ẩn gọi là *hệ đối xứng kiểu II* nếu đổi vị trí hai ẩn trong hệ thì phương trình này trở thành phương trình kia.

**Đặc điểm 1:** Nếu hệ có nghiệm $(x_0, y_0)$ thì hệ cũng có nghiệm $(y_0, x_0)$. Do đó nếu hệ có nghiệm duy nhất thì nghiệm có dạng $(x_0, x_0)$.

**Đặc điểm 2:** Nếu trừ từng vế của hai phương trình trong hệ thì ta được phương trình thỏa mãn khi giá trị hai ẩn bằng nhau. Từ đó dẫn tới việc có thể đưa phương trình này về dạng tích.

Dựa vào các đặc điểm trên, các bạn có thể xét được những hệ loại này.

### Thí dụ 1

Tìm $a$ để hệ
$$\begin{cases} y^2 = x^3 - 4x^2 + ax \\ x^2 = y^3 - 4y^2 + ay \end{cases}$$
có nghiệm duy nhất. *(Đề 133 – Bộ đề thi Toán Bộ GD–ĐT).*

**Giải:** Trừ từng vế của hai phương trình ta có:
$$(x - y)\left[x^2 + xy + y^2 - 3(x + y) + a\right] = 0.$$

Hệ đã cho tương đương với tuyển:
$$\begin{cases} x - y = 0 \\ x^2 = y^3 - 4y^2 + ay \end{cases} \text{(I)} \qquad \text{hoặc} \qquad \begin{cases} x^2 + xy + y^2 - 3(x + y) + a = 0 \\ x^2 = y^3 - 4y^2 + ay \end{cases} \text{(II)}.$$

Xét (I): do $x = y$ nên $x^2 = x^3 - 4x^2 + ax \Leftrightarrow x(x^2 - 5x + a) = 0$. Hệ (I) luôn có nghiệm $x = y = 0$. Nếu phương trình $x^2 - 5x + a = 0$ có nghiệm thì hệ sẽ có quá một nghiệm; vậy phương trình này cần vô nghiệm, tức là $a > \dfrac{25}{4}$.

Với $a > \dfrac{25}{4}$, xét hệ (II): phương trình $x^2 + xy + y^2 - 3(x + y) + a = 0$ tương đương với
$$x^2 + x(y - 3) + y^2 - 3y + a = 0$$
có $\Delta_x = -3(y - 1)^2 + 12 - 4a < 0$, nên hệ (II) vô nghiệm, hệ ban đầu có nghiệm duy nhất $x = y = 0$.

**Tóm lại:** Hệ có nghiệm duy nhất $\Leftrightarrow a > \dfrac{25}{4}$.

### Thí dụ 2

Tìm $m$ để hệ
$$\begin{cases} 2x + \sqrt{y - 1} = m \\ 2y + \sqrt{x - 1} = m \end{cases}$$
có nghiệm. *(Đề 34 – Bộ đề thi Toán Bộ GD–ĐT).*

**Giải:** Đặt $u = \sqrt{x - 1} \ge 0$ thì $x = u^2 + 1$ và $v = \sqrt{y - 1} \ge 0$ thì $y = v^2 + 1$. Hệ trở thành:
$$\begin{cases} 2u^2 + 2 + v = m \\ 2v^2 + 2 + u = m. \end{cases}$$

Do $u, v \ge 0$ nên điều kiện cần để hệ có nghiệm là $m \ge 2$. Với $m \ge 2$, xét hệ trên ta có $(u - v)(2u + 2v - 1) = 0$ (nhờ trừ từng vế của hai phương trình). Hệ tương đương với tuyển mà trong đó có hệ
$$\begin{cases} u - v = 0 \\ 2u^2 + 2 + v = m. \end{cases} \tag{I}$$

Do $u = v$ nên $2v^2 + v + 2 - m = 0$. Ta có $P = \dfrac{c}{a} = \dfrac{2 - m}{2} \le 0$ nên phương trình luôn có nghiệm $v \ge 0$. Suy ra hệ ban đầu có nghiệm.

**Tóm lại:** Hệ có nghiệm $\Leftrightarrow m \ge 2$. *(Ở lời giải trên ta không cần xét hệ còn lại của tuyển. Vì sao?)*

### Thí dụ 3

Giải hệ:
$$\begin{cases} x = \dfrac{2y}{1 - y^2} \\[8pt] y = \dfrac{2x}{1 - x^2}. \end{cases}$$

**Giải:** Ta có $x \ne \pm 1$ và $y \ne \pm 1$. Đặt $x = \tan u$ và $y = \tan v$ với $u, v \in \left(-\dfrac{\pi}{2}, \dfrac{\pi}{2}\right)$ và $u, v \ne \pm\dfrac{\pi}{4}$. Hệ trở thành:
$$\begin{cases} \tan u = \tan 2v \\ \tan v = \tan 2u \end{cases} \Leftrightarrow \begin{cases} u = 2v + k\pi \\ v = 2u + n\pi \end{cases} \quad (k, n \in \mathbb{Z}).$$

Suy ra $u = -(2n + k)\dfrac{\pi}{3}$ và $v = -(2k + n)\dfrac{\pi}{3}$. Nhưng $u, v \in \left(-\dfrac{\pi}{2}, \dfrac{\pi}{2}\right)$ nên $k + n = 0$ và $k, n \in \left(-\dfrac{3}{2}, \dfrac{3}{2}\right)$. Do đó $(k, n) \in \{(0, 0), (1, -1), (-1, 1)\}$ hay $(u, v) \in \left\{(0, 0), \left(-\dfrac{\pi}{3}, \dfrac{\pi}{3}\right), \left(\dfrac{\pi}{3}, -\dfrac{\pi}{3}\right)\right\}$.

Từ đó hệ có ba nghiệm: $(x, y) \in \left\{(0, 0),\; (-\sqrt{3}, \sqrt{3}),\; (\sqrt{3}, -\sqrt{3})\right\}$.

*Chú ý:* Hệ trên có thể giải trực tiếp không cần lượng giác hóa.

### Thí dụ 4

Chứng tỏ rằng với $a \ne 0$ thì hệ
$$\begin{cases} 2x^2 = y + \dfrac{a^2}{y} \\[8pt] 2y^2 = x + \dfrac{a^2}{x} \end{cases}$$
có nghiệm duy nhất. *(Đề 106 – Bộ đề thi Toán Bộ GD–ĐT).*

**Giải:** Thấy ngay $x, y > 0$. Khử mẫu, ta có hệ:
$$\begin{cases} 2x^2 y = y^2 + a^2 \\ 2y^2 x = x^2 + a^2 \end{cases} \Leftrightarrow \begin{cases} (x - y)(2xy + x + y) = 0 \\ 2x^2 y = y^2 + a^2. \end{cases}$$

Do $x, y > 0$ nên $2xy + x + y > 0$. Hệ trên tương đương với
$$\begin{cases} x - y = 0 \\ 2x^3 - x^2 - a^2 = 0. \end{cases}$$

Xét $f(x) = 2x^3 - x^2 - a^2$ có $f'(x) = 6x^2 - 2x$ nên bảng biến thiên $f(x)$ là:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/199/figures/fig-12-he-doi-xung-bbt.svg' | relative_url }}" alt="Bảng biến thiên hàm số f(x) = 2x^3 - x^2 - a^2">
  <figcaption>Bảng biến thiên của $f(x) = 2x^3 - x^2 - a^2$</figcaption>
</figure>

Vì $a \ne 0$ nên $f(0) = -a^2 < 0$. Suy ra phương trình $f(x) = 0$ chỉ có một nghiệm $x > \dfrac{1}{3}$, tức hệ đã cho có nghiệm duy nhất.

### Thí dụ 5

Tìm $a$ để hệ
$$\begin{cases} \dfrac{x}{y} + \sin x = a \\[8pt] \dfrac{y}{x} + \sin y = a \end{cases}$$
có duy nhất một nghiệm thỏa mãn $0 < x \le 2\pi$, $0 < y \le 2\pi$.

**Giải:**
- *Điều kiện cần:* Giả sử hệ có nghiệm $(x_0, y_0)$ thì hệ cũng có nghiệm $(y_0, x_0)$. Nếu hệ có nghiệm duy nhất trong $(0, 2\pi]$ thì nghiệm đó là $x = y = x_0 \in (0, 2\pi]$. Thay điều đó vào hệ ta có $\sin x_0 = a - 1$. Do $x_0$ là duy nhất trong $(0, 2\pi]$ nên $a - 1 = \pm 1$, tức là $a = 0$ hoặc $a = 2$.
- *Điều kiện đủ:*
  - Xét $a = 0$ ta có hệ $\begin{cases} \dfrac{x}{y} + \sin x = 0 \\ \dfrac{y}{x} + \sin y = 0. \end{cases}$ Nếu $x > y > 0$ thì $\dfrac{x}{y} > 1 \Rightarrow \dfrac{x}{y} + \sin x > 0$, vô lí. Tương tự nếu $0 < x < y$ thì $\dfrac{y}{x} + \sin y > 0$, vô lí. Vậy $x = y$. Thay vào hệ ta có $1 + \sin x = 0 \Leftrightarrow x = \dfrac{3\pi}{2}$, hệ có nghiệm duy nhất trong $(0, 2\pi]$ là $x = y = \dfrac{3\pi}{2}$. Suy ra $a = 0$ thỏa mãn.
  - Xét $a = 2$ ta có hệ $\begin{cases} \dfrac{x}{y} + \sin x = 2 \\ \dfrac{y}{x} + \sin y = 2. \end{cases}$ Nếu $x > y > 0$ thì $\dfrac{y}{x} < 1 \Rightarrow \dfrac{y}{x} + \sin y < 2$, không thỏa mãn. Tương tự nếu $y > x > 0$ cũng không thỏa mãn, vậy $x = y$. Thay vào hệ và giải với $x, y \in (0, 2\pi]$ ta có nghiệm duy nhất $x = y = \dfrac{\pi}{2}$. Do đó $a = 2$ thỏa mãn.

**Tóm lại:** $a = 0$ hoặc $a = 2$.

### Bài tập đề nghị

Các bạn hãy thử rèn luyện qua các bài tập đề nghị dưới đây:

1. Giải hệ:
   - a) $\begin{cases} 2x^2 = y + \dfrac{1}{y} \\ 2y^2 = x + \dfrac{1}{x} \end{cases}$
   - b) $\begin{cases} x\sqrt{1 - y^2} = \dfrac{1}{4} \\ y\sqrt{1 - x^2} = \dfrac{1}{4} \end{cases}$
2. Tìm $m$ để hệ có nghiệm:
   - a) $\begin{cases} x + \sqrt{y - 3} = m \\ y + \sqrt{x - 3} = m \end{cases}$
   - b) $\begin{cases} \sin 2x + m\tan y = m \\ \tan 2y + m\sin x = m \end{cases}$
3. Chứng minh hệ $\begin{cases} x = \dfrac{1 - y^2}{1 + y^2} \\ y = \dfrac{1 - x^2}{1 + x^2} \end{cases}$ có đúng ba nghiệm.
4. Bằng cách đưa về hệ đối xứng kiểu II (đặt $y = \sqrt[3]{3x - 2}$), hãy giải phương trình:
   $$x^3 + 2 = 3\sqrt[3]{3x - 2}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/199/photos/minh-hoa-trau-xuan.webp' | relative_url }}" alt="Tranh khắc gỗ minh họa Xuân 1994">
</figure>
