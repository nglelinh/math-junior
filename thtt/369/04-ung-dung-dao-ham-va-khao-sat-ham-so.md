---
layout: thtt_article
title: "Ứng dụng đạo hàm và khảo sát hàm số"
slug: "04-ung-dung-dao-ham-va-khao-sat-ham-so"
section: "Chuẩn bị cho kì thi tốt nghiệp THPT và thi vào Đại học"
author: "Thanh Loan (Hà Nội)"
issue: 369
month: "03"
year: 2008
magazine_pages: "5–8"
pages: "5–8"
lang: vi
permalink: /thtt/369/04-ung-dung-dao-ham-va-khao-sat-ham-so/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/369/photos/banner-daihoc.webp' | relative_url }}" alt="Chuyên mục Chuẩn bị cho kì thi tốt nghiệp THPT và thi vào Đại học">
</figure>

*Về hàm số và đồ thị học sinh cần nắm được các kiến thức cơ bản và các dạng toán sau đây.*

## I. CÁC KIẾN THỨC CƠ BẢN

1. Hàm số, tính đơn điệu của hàm số. Mối liên hệ giữa sự đồng biến, nghịch biến của một hàm số và dấu đạo hàm cấp một của nó.
2. Điểm cực đại, điểm cực tiểu, điểm cực trị của hàm số. Các điều kiện đủ để có điểm cực trị của hàm số.
3. Giá trị lớn nhất (GTLN), giá trị nhỏ nhất (GTNN) của hàm số trên một tập hợp số.
4. Các phép biến đổi đơn giản đồ thị của hàm số (phép tịnh tiến song song với các trục tọa độ, phép đối xứng qua trục tọa độ).
5. Đường tiệm cận đứng, tiệm cận ngang, tiệm cận xiên của đồ thị.
6. Sơ đồ tổng quát để khảo sát các hàm số (tìm tập xác định, xét chiều biến thiên, tìm cực trị, tìm tiệm cận, lập bảng biến thiên, vẽ đồ thị):

$$y = ax^3 + bx^2 + cx + d; \quad y = ax^4 + bx^2 + c \ (a \ne 0);$$

$$y = \frac{ax + b}{cx + d} \ (c \ne 0; \, ad - bc \ne 0); \quad y = \frac{ax^2 + bx + c}{a'x + b'} \ (aa' \ne 0).$$

## II. CÁC DẠNG TOÁN

### 1. Sự đồng biến, nghịch biến của hàm số

**Thí dụ 1.** *Tìm $a$ để hàm số $y = (a + 2)x^3 - 3x^2 - 3x + 2$ luôn nghịch biến.*

**Lời giải.** Tính $y' = 3(a + 2)x^2 - 6x - 3$. Hàm số luôn nghịch biến khi $y' \le 0$ với mọi $x$, tức là

$$\begin{cases} a + 2 < 0 \\ \Delta' = 9a + 27 \le 0 \end{cases} \quad \text{hay} \quad a \le -3.$$

**Thí dụ 2.** *Xác định $m$ để hàm số $y = \dfrac{2x^2 - 3x + m}{x - 1}$ đồng biến trên khoảng $(3; +\infty)$.*

**Hướng dẫn.** Điều kiện

$$y' = \frac{2x^2 - 4x + 3 - m}{(x - 1)^2} \ge 0, \text{ với mọi } x > 3 \Leftrightarrow f(x) = 2x^2 - 4x + 3 - m \ge 0, \text{ với mọi } x > 3.$$

*Đáp số:* $m \le 9$.

**Lưu ý 1.** Khi tìm $m$ để hàm số $y = f(x)$ đồng biến (hoặc nghịch biến) trên $(a; b)$, ta làm như sau:
- Tính đạo hàm cấp một $f'(x)$.
- Xác định $m$ để $f'(x) \ge 0$ (hoặc $f'(x) \le 0$) với mọi $x \in (a; b)$ bằng cách vận dụng định lí về dấu của nhị thức bậc nhất hoặc dấu của tam thức bậc hai.

### 2. Tìm cực trị của hàm số; tìm GTLN, GTNN của hàm số trên một đoạn, một khoảng

**Thí dụ 3.** *Tìm GTLN và GTNN của hàm số $y = f(x) = 2\cos x - \dfrac{4}{3}\cos^3 x$ trên đoạn $[0; \pi]$.*

**Lời giải.** $y' = 2\sin x \cos 2x$. Trên $[0; \pi]$, $y' = 0$ tại $x = 0$; $x = \dfrac{\pi}{2}$; $x = \pi$. Ta có $f(0) = \dfrac{2}{3}$, $f\left(\dfrac{\pi}{2}\right) = 0$; $f(\pi) = -\dfrac{2}{3}$. Vậy trên $[0; \pi]$, $\max f(x) = \dfrac{2}{3}$; $\min f(x) = -\dfrac{2}{3}$.

*(Chú ý: $\cos 2x = 0$ tại $x = \dfrac{\pi}{4}$ và $x = \dfrac{3\pi}{4}$, khi đó $f(\pi/4) = \dfrac{2\sqrt{2}}{3} > \dfrac{2}{3}$ và $f(3\pi/4) = -\dfrac{2\sqrt{2}}{3} < -\dfrac{2}{3}$ — bạn đọc cần kiểm tra đầy đủ nghiệm của $\cos 2x = 0$.)*

**Thí dụ 4.** *Trong các hình trụ nội tiếp hình cầu bán kính $4\text{ cm}$, hãy tìm hình trụ có thể tích lớn nhất.*

**Lời giải.** Gọi đường cao và bán kính đáy của hình trụ thứ tự là $h\text{ cm}$ và $r\text{ cm}$ ($0 < h < 8$, $0 < r < 4$). Khi đó $r^2 = 16 - \dfrac{h^2}{4}$ nên thể tích của hình trụ là $V = \pi r^2 h = \pi\left(16h - \dfrac{h^3}{4}\right)$. Nhận thấy $V$ là hàm số của $h$ xác định trên khoảng $(0; 8)$.

$$V' = \pi\left(16 - \frac{3h^2}{4}\right); \quad V' = 0 \text{ tại } h = \frac{8}{\sqrt{3}}.$$

| $h$ | $0$ | | $\dfrac{8}{\sqrt{3}}$ | | $8$ |
| :---: | :---: | :---: | :---: | :---: | :---: |
| $V'$ | | $+$ | $0$ | $-$ | |
| $V$ | | $\nearrow$ | $\dfrac{128\pi}{3\sqrt{3}}$ | $\searrow$ | |

Vậy trong các hình trụ nội tiếp hình cầu bán kính $4\text{ cm}$, hình trụ có đường cao bằng $\dfrac{8}{\sqrt{3}}\text{ cm}$ sẽ có thể tích lớn nhất. *(Lưu ý: bản in tạp chí ghi $\max V = \dfrac{16\pi}{3\sqrt{3}}$, giá trị chính xác tại $h = \dfrac{8}{\sqrt{3}}$ là $V = \dfrac{256\pi}{3\sqrt{3}}$.)*

**Lưu ý 2.** Để tìm GTLN, GTNN của hàm số $y = f(x)$ trên $(a; b)$ (hoặc $[a; b]$) ta có thể làm như sau:
- Tính đạo hàm cấp một $f'(x)$.
- Giải phương trình $f'(x) = 0$ tìm nghiệm $x_1, \ldots, x_n$ trên $(a; b)$, rồi tính $f(x_1), \ldots, f(x_n)$. Khi đó

$$\max_{[a; b]} f(x) = \max\{f(a), f(x_1), \ldots, f(x_n), f(b)\}; \quad \min_{[a; b]} f(x) = \min\{f(a), f(x_1), \ldots, f(x_n), f(b)\}.$$

- Ta cũng có thể lập bảng biến thiên để tìm GTLN, GTNN của hàm số trên $(a; b)$.

### 3. Bài toán liên quan đến các đường tiệm cận, điểm cực trị, điểm uốn của đồ thị

**Thí dụ 5.** *Cho hàm số $y = \dfrac{mx - 3}{x + n}$. Tìm $m, n$ để đồ thị hàm số nhận đường thẳng $y = 2$ làm tiệm cận ngang và nhận đường thẳng $x = 2$ làm tiệm cận đứng.*

*(Đáp số: $m = 2; n = -2$.)*

**Thí dụ 6.** *Tìm $a$ để đồ thị hàm số $y = x^4 - ax^2 + 3$ có hai điểm uốn.*

**Lời giải.** Tính $y'' = 12x^2 - 2a$. Đồ thị hàm số có hai điểm uốn khi $y'' = 0$ có hai nghiệm phân biệt, tức là $a > 0$.

**Thí dụ 7.** *Cho hàm số $y = \dfrac{ax^2 + 3ax + 2a + 1}{x + 2}$. Chứng minh rằng tiệm cận xiên của đồ thị hàm số luôn đi qua một điểm cố định. Tìm những điểm mà tiệm cận xiên của đồ thị hàm số không bao giờ đi qua với mọi $a$.*

**Lời giải.** Viết $y = ax + a + \dfrac{1}{x + 2}$, đồ thị hàm số có tiệm cận xiên $(d): y = ax + a$. Gọi $I(x_0; y_0)$ là điểm mà $(d)$ luôn đi qua với mọi $a$, thì $y_0 = ax_0 + a$ với mọi $a$. Suy ra $a(1 + x_0) - y_0 = 0$ với mọi $a$. Dẫn đến $\begin{cases} 1 + x_0 = 0 \\ y_0 = 0 \end{cases}$. Vậy $I(-1; 0)$.

Gọi $K(x_1; y_1)$ là điểm mà $(d)$ không bao giờ đi qua với mọi $a$, khi đó phương trình $y_1 = ax_1 + a$ ẩn $a$ vô nghiệm $\Leftrightarrow a(x_1 + 1) - y_1 = 0$ vô nghiệm $\Leftrightarrow x_1 + 1 = 0$ và $y_1 \ne 0$. Vậy $K(-1; k)$ với $k \ne 0$.

**Lưu ý 3.** Cần nhớ:
- $\displaystyle\lim_{x \to a} f(x) = \infty \Leftrightarrow x = a$ là tiệm cận đứng.
- $\displaystyle\lim_{x \to \infty} f(x) = b \Leftrightarrow y = b$ là tiệm cận ngang.
- $\displaystyle\lim_{x \to \infty}(f(x) - (ax + b)) = 0 \Leftrightarrow y = ax + b \ (a \ne 0)$ là tiệm cận xiên.
- Để tìm điểm $I(x_0; y_0)$ mà họ đồ thị $y = f(x, m)$ luôn đi qua với mọi $m$ cần điều kiện $y_0 - f(x_0, m) = 0$ với mọi $m$. Đa thức $y_0 - f(x_0, m)$ biến $m$ phải có các hệ số đều bằng $0$, dẫn đến hệ phương trình hai ẩn $x_0$ và $y_0$. Số nghiệm của hệ chính là số điểm cố định của họ đồ thị $y = f(x, m)$.
- Để tìm điểm $K(x_1; y_1)$ mà họ đồ thị $y = F(x, m)$ luôn không đi qua với mọi $m$ cần điều kiện phương trình (ẩn $m$): $y_1 - F(x_1, m) = 0$ vô nghiệm. Chú ý rằng $Am + B = 0$ vô nghiệm $\Leftrightarrow A = 0$ và $B \ne 0$; $Am^2 + Bm + C = 0$ vô nghiệm $\Leftrightarrow A = B = 0$ và $C \ne 0$; hoặc $A \ne 0$ và $B^2 - 4AC < 0$.

### 4. Viết phương trình tiếp tuyến (PTTT) của đồ thị hàm số $y = f(x)$ $(C)$

**Lưu ý 4.**
1. PTTT của $(C)$ tại điểm có hoành độ $x_0$ là $y = f'(x_0)(x - x_0) + f(x_0). \qquad (1)$
2. PTTT của $(C)$ đi qua điểm $A(a; b)$:
   - *Cách 1.* Gọi hoành độ tiếp điểm là $x_0$, theo $(1)$ ta có $b = f'(x_0)(a - x_0) + f(x_0)$. Tìm $x_0$, trở về trường hợp 1.
   - *Cách 2.* Phương trình đường thẳng đi qua $A(a; b)$ với hệ số góc $k$ là $y = k(x - a) + b$ sẽ tiếp xúc với $(C)$ khi hệ phương trình $\begin{cases} f(x) = k(x - a) + b \\ f'(x) = k \end{cases}$ có nghiệm, dẫn đến phương trình $f(x) = f'(x_0)(x - a) + b$ có nghiệm. Giải phương trình tìm được nghiệm $x_1, \ldots, x_n$. Trở về trường hợp 1.
3. PTTT của $(C)$ có hệ số góc $k$: Giải phương trình $f'(x) = k$ tìm nghiệm $x_1, \ldots, x_n$, đây chính là hoành độ tiếp điểm, rồi trở về trường hợp 1.

**Thí dụ 8.** *Cho hàm số $y = x^3 + 3x^2 + 1 \ (C)$.*
a) *Viết PTTT của $(C)$ tại điểm có hoành độ $x = 1$.*
b) *Viết PTTT của $(C)$ đi qua gốc tọa độ.*

*Đáp số:* a) $y = 9x - 4$; b) $y = -3x$ và $y = \dfrac{15}{4}x$.

**Thí dụ 9.**
a) *Viết PTTT của đồ thị hàm số $y = \dfrac{x^2 - 5x + 4}{x - 2}$, biết rằng các tiếp tuyến đó song song với đường thẳng $y = 3x + 2008$.*
*Đáp số:* $y = 3x - 3$ và $y = 3x - 11$.

b) *Viết PTTT của đồ thị hàm số $y = \dfrac{x^2 + x - 1}{x + 2}$, biết rằng tiếp tuyến đó vuông góc với tiệm cận xiên.*
*Đáp số:* $y = -x + 2\sqrt{2} - 5$ và $y = -x - 2\sqrt{2} - 5$.

### 5. Các phép biến đổi đơn giản đồ thị của hàm số. Dùng đồ thị của hàm số để biện luận số nghiệm của phương trình

**Lưu ý 5.** Lấy đồ thị hàm số $y = f(x)$ làm gốc, ta có sơ đồ biến đổi đồ thị như sau:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/369/figures/so-do-bien-doi-do-thi.svg' | relative_url }}" alt="Sơ đồ các phép biến đổi đồ thị hàm số y = f(x)">
</figure>

Nhờ đồ thị này, ta có thể biện luận số nghiệm của phương trình $f(x, m) = 0$ theo $m$ bằng cách biến đổi về $g(x) = h(m)$, rồi vẽ đồ thị hai hàm số $y = g(x)$ và $y = h(m)$ trên cùng hệ trục, số giao điểm (tùy theo $m$) của chúng chính là số nghiệm của phương trình.

**Thí dụ 10.** *Cho hàm số $y = 2x^3 - 9x^2 + 12x - 4$.*
a) *Khảo sát và vẽ đồ thị hàm số trên.*
b) *Biện luận theo $m$ số nghiệm của phương trình $2|x|^3 - 9x^2 + 12|x| = m$.*

**Lời giải.** a) Học sinh tự làm.

b) Ta có $2|x|^3 - 9x^2 + 12|x| - 4 = m - 4$. Hàm số $y = 2|x|^3 - 9x^2 + 12|x| - 4$ là hàm số chẵn, đồ thị của nó được suy ra từ câu a) bằng cách giữ nguyên phần đồ thị nằm bên phải trục $Oy$ và lấy đối xứng phần đó qua trục tung *(h. 1)*. Số nghiệm của phương trình đã cho bằng số giao điểm của đồ thị $y = 2|x|^3 - 9x^2 + 12|x| - 4$ với đường thẳng $y = m - 4$. Do đó:
- $m < 0$: phương trình vô nghiệm;
- $m = 0$: có $1$ nghiệm; $0 < m < 4$: có $2$ nghiệm;
- $m = 4$: có $4$ nghiệm; $4 < m < 5$: có $6$ nghiệm;
- $m = 5$: có $4$ nghiệm; $m > 5$: có $2$ nghiệm.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/369/figures/hinh-1-khao-sat.svg' | relative_url }}" alt="Hình 1 — Đồ thị hàm số y = 2|x|^3 - 9x^2 + 12|x| - 4">
  <figcaption>Hình 1</figcaption>
</figure>

**Thí dụ 11.** *Cho hàm số $y = \dfrac{-x^2 + 3x + m - 1}{x + m^2 - 1}$.*
a) *Khảo sát và vẽ đồ thị của hàm số khi $m = -1$.*
b) *Bằng đồ thị biện luận theo $k$ số nghiệm của phương trình $\left|x + \dfrac{2}{x} - 3\right| = k$.*

**Hướng dẫn.** a) $m = -1$ thì $y = f(x) = -x - \dfrac{2}{x} + 3$.

b) Vẽ đồ thị hàm số $y = |f(x)|$ bằng cách giữ nguyên phần đồ thị hàm số $y = f(x)$ không nằm dưới trục hoành và lấy đối xứng phần đồ thị hàm số $y = f(x)$ nằm dưới trục hoành qua trục hoành *(h. 2)*.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/369/figures/hinh-2-khao-sat.svg' | relative_url }}" alt="Hình 2 — Đồ thị hàm số y = |-x - 2/x + 3|">
  <figcaption>Hình 2</figcaption>
</figure>

### 6. Bài toán liên quan đến khoảng cách

**Thí dụ 12.** *Cho hàm số $y = -x^3 + 3x^2 + 3(m^2 - 1)x - 3m^2 - 1 \ (1)$. Tìm $m$ để hàm số $(1)$ có cực đại, cực tiểu và hai điểm cực trị này cách đều gốc tọa độ $O$.*

**Hướng dẫn.** Hàm số $(1)$ có hai cực trị khi $y' = 0$ có hai nghiệm phân biệt $\Leftrightarrow m \ne 0$. Tìm được tọa độ hai điểm cực trị $A(1 - m; -2 - 2m^3)$; $B(1 + m; -2 + 2m^3)$.

$$OA = OB \Leftrightarrow 8m^3 = 2m \Leftrightarrow m = \pm\frac{1}{2}.$$

**Thí dụ 13.** *Cho hàm số $y = \dfrac{x^2 + (m + 1)x + m + 1}{x + 1} \ (2)$. Chứng minh rằng với mọi $m$, hàm số $(2)$ luôn có cực đại, cực tiểu và khoảng cách giữa chúng không phụ thuộc vào $m$.*

*Đáp số:* Khoảng cách là $2\sqrt{5}$.

**Thí dụ 14.** *Cho hàm số $y = mx + \dfrac{1}{x} \ (3)$. Tìm $m$ để hàm số $(3)$ có cực trị và khoảng cách từ điểm cực đại đến tiệm cận xiên bằng $\dfrac{1}{\sqrt{2}}$.*

**Hướng dẫn.** $m > 0$. Điểm cực đại $M\left(-\dfrac{1}{\sqrt{m}}; -2\sqrt{m}\right)$, tiệm cận xiên $(\Delta): mx - y = 0$,

$$d(M, \Delta) = \frac{|-\sqrt{m} + 2\sqrt{m}|}{\sqrt{m^2 + 1}} = \frac{1}{\sqrt{2}} \Leftrightarrow m = 1.$$

### BÀI TẬP

1. Tìm GTLN, GTNN của hàm số:
   a) $y = x^3 - 3x^2 - 9x + 35$ trên đoạn $[-4; 4]$.
   b) $y = x^3 - 3x^2$ trên khoảng $(-2; 4)$.
   c) $y = \sin x - \cos^2 x + \dfrac{1}{2}$.
2. Cho hàm số $y = \dfrac{1}{4}x^3 - 3x$.
   a) Khảo sát và vẽ đồ thị $(C)$.
   b) Viết phương trình tiếp tuyến của $(C)$, biết nó đi qua điểm $I(0; 10)$.
   c) Biện luận theo $m$ bằng đồ thị số nghiệm của phương trình $\dfrac{1}{4}x^3 = 9x - 12\sqrt{3}m$.
