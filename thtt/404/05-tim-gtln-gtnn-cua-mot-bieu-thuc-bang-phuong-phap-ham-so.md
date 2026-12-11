---
layout: thtt_article
title: "Tìm giá trị lớn nhất, nhỏ nhất của một biểu thức bằng phương pháp hàm số"
slug: "05-tim-gtln-gtnn-cua-mot-bieu-thuc-bang-phuong-phap-ham-so"
section: "Chuẩn bị thi vào đại học"
author: "Huỳnh Duy Thủy (GV THPT Tăng Bạt Hổ, Hoài Nhơn, Bình Định)"
issue: 404
month: "02"
year: 2011
magazine_pages: "5–7"
pages: "5–7"
lang: vi
permalink: /thtt/404/05-tim-gtln-gtnn-cua-mot-bieu-thuc-bang-phuong-phap-ham-so/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/404/photos/header-dai-hoc.webp' | relative_url }}" alt="Chuẩn bị cho kì thi tốt nghiệp THPT và thi vào Đại học">
</figure>

*Bài toán tìm giá trị lớn nhất, giá trị nhỏ nhất của một biểu thức là một trong những nội dung trong các kì thi tuyển sinh vào Đại học và Cao đẳng. Trong bài viết này chúng tôi đề cập đến cách sử dụng tính chất của hàm số để giải quyết dạng toán trên. Phương pháp này khá mạnh, hiệu quả, chặt chẽ và có đường lối.*

Để giải bài toán trên bằng phương pháp hàm số thông thường ta thực hiện theo đường lối sau:
- Biến đổi các số hạng chứa trong biểu thức về cùng một đại lượng giống nhau.
- Đưa vào một biến mới $t$, bằng cách đặt $t$ bằng đại lượng đã biến đổi được ở trên.
- Tìm điều kiện ràng buộc cho biến $t$, giả sử tìm được $t \in D$.
- Xét hàm số $f$ theo biến $t$. Khi đó ta hình thành được bài toán tương đương sau: *Tìm giá trị lớn nhất, giá trị nhỏ nhất của hàm số $f(t)$ với $t \in D$.*
- Lúc này ta sử dụng đạo hàm để tìm giá trị lớn nhất, giá trị nhỏ nhất của hàm số $f(t)$ với $t \in D$.

*Nhận xét.* Điểm mấu chốt trong cách giải này là xây dựng hàm số $f(t)$ với $t \in D$. Trường hợp ta không thể xây dựng trực tiếp hàm số $f(t)$, $t \in D$ thỏa mãn $P = f(t)$, ta đi tìm hàm số $f(t)$ thỏa mãn $P \ge f(t)$ (đối với bài toán tìm giá trị nhỏ nhất) hoặc $P \le f(t)$ (đối với bài toán tìm giá trị lớn nhất). Sau đây là một số thí dụ minh họa.

### Thí dụ 1

*Cho các số thực dương $a, b$ thay đổi và thỏa mãn điều kiện $a + b = 1$. Tìm giá trị nhỏ nhất của biểu thức $F = \dfrac{1}{a^3 + b^3} + \dfrac{1}{ab}$.*

**Lời giải.** Ta có $a^3 + b^3 = (a + b)^3 - 3ab(a + b) = 1 - 3ab$. Do đó $F = \dfrac{1}{1 - 3ab} + \dfrac{1}{ab}$.

Đặt $t = ab$. Từ $(a + b)^2 \ge 4ab$, suy ra $ab \le \dfrac{1}{4}$. Do đó $0 < t \le \dfrac{1}{4}$. Khi đó $F = f(t) = \dfrac{1}{1 - 3t} + \dfrac{1}{t}$, với $t \in \left(0; \dfrac{1}{4}\right]$. Ta có

$$f'(t) = \frac{3}{(1 - 3t)^2} - \frac{1}{t^2}; \qquad f' = 0 \Leftrightarrow \frac{3}{(1 - 3t)^2} - \frac{1}{t^2} = 0 \Leftrightarrow t = \frac{3 + \sqrt{3}}{6} \text{ hoặc } t = \frac{3 - \sqrt{3}}{6}.$$

Bảng biến thiên trên $\left(0; \dfrac{1}{4}\right]$: $f'(t) < 0$ trên $\left(0; \dfrac{3 - \sqrt{3}}{6}\right)$, $f'\left(\dfrac{3 - \sqrt{3}}{6}\right) = 0$, $f'(t) > 0$ trên $\left(\dfrac{3 - \sqrt{3}}{6}; \dfrac{1}{4}\right]$; $f(t)$ giảm từ $+\infty$ xuống $4 + 2\sqrt{3}$ rồi tăng lên $8$.

Vậy $\min f(t) = 4 + 2\sqrt{3}$, đạt tại $t = \dfrac{3 - \sqrt{3}}{6}$. Do đó $\min F = 4 + 2\sqrt{3}$ tại

$$a = \frac{1}{2}\left(1 + \sqrt{\frac{2\sqrt{3} - 3}{3}}\right);\; b = \frac{1}{2}\left(1 - \sqrt{\frac{2\sqrt{3} - 3}{3}}\right)$$

hoặc

$$a = \frac{1}{2}\left(1 - \sqrt{\frac{2\sqrt{3} - 3}{3}}\right);\; b = \frac{1}{2}\left(1 + \sqrt{\frac{2\sqrt{3} - 3}{3}}\right). \quad \blacksquare$$

### Thí dụ 2

*Tìm giá trị nhỏ nhất của biểu thức $A = \dfrac{x}{\sqrt{1 - x}} + \dfrac{y}{\sqrt{1 - y}}$, trong đó $x, y$ là các số thực dương thỏa mãn điều kiện $x + y = 1$.*

**Lời giải.** Từ giả thiết có $0 < x < 1; 0 < y < 1$. Áp dụng BĐT $\dfrac{a}{\sqrt{b}} + \dfrac{b}{\sqrt{a}} \ge \sqrt{a} + \sqrt{b}$ (với $a > 0, b > 0$), ta có

$$A = \frac{x}{\sqrt{1 - x}} + \frac{1 - x}{\sqrt{x}} \ge \sqrt{x} + \sqrt{1 - x}.$$

Xét hàm số $f(x) = \sqrt{x} + \sqrt{1 - x}$, $\forall x \in (0; 1)$.

$$f'(x) = \frac{1}{2\sqrt{x}} - \frac{1}{2\sqrt{1 - x}} = \frac{\sqrt{1 - x} - \sqrt{x}}{2\sqrt{x}\sqrt{1 - x}}; \qquad f'(x) = 0 \Leftrightarrow x = \frac{1}{2}.$$

*(Lưu ý: với $f(x) = \sqrt{x} + \sqrt{1 - x}$ thì trên $(0; 1)$ hàm đạt cực đại tại $x = \frac{1}{2}$ với giá trị $\sqrt{2}$, còn $A$ đạt GTNN bằng $\sqrt{2}$ tại $x = y = \frac{1}{2}$; bài gốc ghi đánh giá trực tiếp và kết luận $\min A = \sqrt{2}$ đạt được khi $x = y = \dfrac{1}{2}$.)* $\blacksquare$

### Thí dụ 3

*Cho $x, y$ là các số thực thay đổi. Tìm giá trị nhỏ nhất của biểu thức*

$$A = \sqrt{(x - 1)^2 + y^2} + \sqrt{(x + 1)^2 + y^2} + |y - 2|.$$

**Lời giải.** Ta có bất đẳng thức $\sqrt{a^2 + b^2} + \sqrt{c^2 + d^2} \ge \sqrt{(a + c)^2 + (b + d)^2}$ $(*)$. Đẳng thức xảy ra khi và chỉ khi $ad - bc = 0$.

Áp dụng BĐT $(*)$, ta có

$$\sqrt{(x - 1)^2 + y^2} + \sqrt{(x + 1)^2 + y^2} = \sqrt{(1 - x)^2 + y^2} + \sqrt{(x + 1)^2 + y^2} \ge \sqrt{(1 - x + x + 1)^2 + (y + y)^2} = \sqrt{4 + 4y^2} = 2\sqrt{1 + y^2}.$$

Đẳng thức xảy ra khi $1 - x = x + 1 \Leftrightarrow x = 0$. Từ đó $A \ge 2\sqrt{1 + y^2} + |y - 2|$. Xét hàm số $f(y) = 2\sqrt{1 + y^2} + |y - 2|$.
- Trường hợp $y - 2 < 0 \Leftrightarrow y < 2$: $f(y) = 2\sqrt{1 + y^2} + 2 - y$. Ta có $f'(y) = \dfrac{2y}{\sqrt{1 + y^2}} - 1 = \dfrac{2y - \sqrt{1 + y^2}}{\sqrt{1 + y^2}}$; $f'(y) = 0 \Leftrightarrow y = \dfrac{1}{\sqrt{3}}$. Lập bảng biến thiên của hàm số $f(y)$ trên $(-\infty; 2)$, ta thấy $f(y) \ge f\left(\dfrac{1}{\sqrt{3}}\right) = 2 + \sqrt{3}$.
- Trường hợp $y - 2 \ge 0 \Leftrightarrow y \ge 2$: Ta có $f(y) \ge 2\sqrt{1 + y^2} \ge 2\sqrt{1 + 2^2} > 2 + \sqrt{3}$.

Từ hai trường hợp đã xét ta luôn có $A \ge 2 + \sqrt{3}$, $\forall x, y \in \mathbb{R}$.

*Kết luận.* $\min A = 2 + \sqrt{3}$, đạt tại $(x; y) = \left(0; \dfrac{1}{\sqrt{3}}\right)$. $\blacksquare$

*Lưu ý.* Để xây dựng được hàm số $f(y)$ ta có thể thực hiện theo cách khác: trong mặt phẳng tọa độ $Oxy$, xét các điểm $M(x - 1; -y)$, $N(x + 1; y)$. Từ $OM + ON \ge MN$, ta được $\sqrt{(x - 1)^2 + y^2} + \sqrt{(x + 1)^2 + y^2} \ge \sqrt{4 + 4y^2} = 2\sqrt{1 + y^2}$. Từ đó $A \ge 2\sqrt{1 + y^2} + |y - 2|$. $\blacksquare$

### Thí dụ 4

*Cho $a, b, c$ là các số thực đôi một khác nhau thuộc đoạn $[0; 2]$. Tìm giá trị nhỏ nhất của biểu thức*

$$P = \frac{1}{(a - b)^2} + \frac{1}{(b - c)^2} + \frac{1}{(c - a)^2}.$$

**Lời giải.** Không mất tính tổng quát, giả sử $0 \le a < b < c \le 2$.
- Từ $0 < c - a \le 2$, suy ra $\dfrac{1}{(c - a)^2} \ge \dfrac{1}{4}$ $(1)$.
- Từ $0 < c - b \le 2 - b$, suy ra $\dfrac{1}{(b - c)^2} \ge \dfrac{1}{(2 - b)^2}$ $(2)$.
- Từ $0 < b - a \le b$, suy ra $\dfrac{1}{(a - b)^2} \ge \dfrac{1}{b^2}$ $(3)$.

Từ $(1), (2)$ và $(3)$ suy ra $P \ge \dfrac{1}{b^2} + \dfrac{1}{(2 - b)^2} + \dfrac{1}{4}$, $\forall b \in (0; 2)$. Xét hàm số $f(b) = \dfrac{1}{b^2} + \dfrac{1}{(2 - b)^2} + \dfrac{1}{4}$ với $b \in (0; 2)$. Ta có $f'(b) = -\dfrac{2}{b^3} + \dfrac{2}{(2 - b)^3}$, $f'(b) = 0 \Leftrightarrow b = 1$. Lập bảng biến thiên của hàm $f(b)$ trên $(0; 2)$ ta thấy $f(b) \ge \dfrac{9}{4}$, suy ra $P \ge \dfrac{9}{4}$.

Vậy $\min P = \dfrac{9}{4}$, đạt được khi và chỉ khi $(a; b; c) = (0; 1; 2)$ và các hoán vị của nó. $\blacksquare$

### Thí dụ 5

*Giả sử $a, b, c$ là độ dài ba cạnh của tam giác, có chu vi bằng $3$. Tìm giá trị nhỏ nhất của biểu thức $T = 3(a^2 + b^2 + c^2) + 4abc$.*

**Lời giải.** Không mất tính tổng quát, ta giả sử $0 < a \le b \le c$. Vì $a + b + c = 3$, nên $a + b = 3 - c$ và $c \ge 1$. Mặt khác $a + b > c$ nên $3 - c > c \Leftrightarrow c < \dfrac{3}{2}$. Như vậy $1 \le c < \dfrac{3}{2}$.

Ta có $T = 3(a^2 + b^2) + 3c^2 + 4abc = 3(a + b)^2 - 6ab + 3c^2 + 4abc = 3(3 - c)^2 + 3c^2 - 2(3 - 2c)ab$.

Vì $c < \dfrac{3}{2}$ nên $3 - 2c > 0$. Mặt khác $\left(\dfrac{a + b}{2}\right)^2 \ge ab \Leftrightarrow \left(\dfrac{3 - c}{2}\right)^2 \ge ab$. Do đó

$$T \ge 3(3 - c)^2 + 3c^2 - 2(3 - 2c)\left(\frac{3 - c}{2}\right)^2 \Leftrightarrow T \ge c^3 - \frac{3}{2}c^2 + \frac{27}{2}.$$

Xét hàm số $f(c) = c^3 - \dfrac{3}{2}c^2 + \dfrac{27}{2}$, với $1 \le c < \dfrac{3}{2}$. Lập bảng biến thiên của hàm $f(c)$ trên $\left[1; \dfrac{3}{2}\right)$, ta được $f(c) \ge f(1) = 13$ hay $T \ge 13$.

Vậy $\min T = 13$, đạt được khi $a = b = c = 1$. $\blacksquare$

### Thí dụ 6

*Các số thực không âm $a, b, c$ thỏa mãn điều kiện $a + b + c = 3$. Tìm giá trị lớn nhất của biểu thức $P = (a^2 - ab + b^2)(b^2 - bc + c^2)(c^2 - ca + a^2)$.*

**Lời giải.** Không mất tính tổng quát, ta giả sử $0 \le a \le b \le c \le 3$. Suy ra

$$\begin{cases} a(a - b) \le 0 \\ a(a - c) \le 0 \end{cases} \Leftrightarrow \begin{cases} a^2 - ab + b^2 \le b^2 \\ a^2 - ac + c^2 \le c^2. \end{cases}$$

Do đó $P \le b^2c^2(b^2 - bc + c^2) = b^2c^2\bigl((b + c)^2 - 3bc\bigr)$. Từ $a + b + c = 3$ và $0 \le a \le b \le c \le 3$ ta có $b + c \le 3 \Leftrightarrow 2\sqrt{bc} \le b + c \le 3 \Leftrightarrow 0 \le bc \le \dfrac{9}{4}$. Do đó $P \le b^2c^2(9 - 3bc) = 9b^2c^2 - 3b^3c^3$.

Đặt $t = bc$, điều kiện $0 \le t \le \dfrac{9}{4}$. Khi đó $P \le 9t^2 - 3t^3$. Xét hàm số $f(t) = 9t^2 - 3t^3$ với $t \in \left[0; \dfrac{9}{4}\right]$. Lập bảng biến thiên của hàm $f(t)$ trên $\left[0; \dfrac{9}{4}\right]$ ta được $f(t) \le 12 \Rightarrow P \le 12$.

*Kết luận.* $\max P = 12$ đạt tại $(a; b; c) = (0; 1; 2)$ và các hoán vị của $(a; b; c)$. $\blacksquare$

---

### BÀI TẬP

1. Tìm giá trị nhỏ nhất của biểu thức $P = \dfrac{a}{b^2 + c^2} + \dfrac{b}{a^2 + c^2} + \dfrac{c}{a^2 + b^2}$, trong đó $a, b, c$ là các số dương thỏa mãn điều kiện $a^2 + b^2 + c^2 = 1$.
2. Xét các tam giác $ABC$ nhọn. Tìm giá trị nhỏ nhất của biểu thức $P = \dfrac{\sin A + \sin B + \sin C}{\cos A + \cos B + \cos C}$.
3. Xét các tam giác $ABC$. Tìm giá trị nhỏ nhất của biểu thức $P = \cos A + \cos B + \cos C + \dfrac{4}{\sin\frac{A}{2}\sin\frac{B}{2}\sin\frac{C}{2}}$.
4. Tìm giá trị lớn nhất của biểu thức $P = \sqrt{x} + \sqrt{1 - x} + \sqrt[4]{x} + \sqrt[4]{1 - x}$ trong đó $x$ là số thực thỏa mãn điều kiện $0 \le x \le 1$.
5. Tìm giá trị lớn nhất và nhỏ nhất của biểu thức $P = x^4 + y^4 - x^2y^2$ trong đó $x, y$ là các số thực thỏa mãn điều kiện $x^2 + y^2 - xy = 1$.
6. Tìm giá trị nhỏ nhất của biểu thức $P = x^2 + \dfrac{1}{x^2} + y^2 + \dfrac{1}{y^2}$ trong đó $x, y$ là các số thực dương thỏa mãn điều kiện $x^2 + y^2 = x\sqrt{1 - y^2} + y\sqrt{1 - x^2}$.
7. Tìm giá trị lớn nhất và nhỏ nhất của hàm số $y = \dfrac{3 + 2\sin x}{\sqrt{1 + \cos x} + \sqrt{1 - \cos x}}$ trên đoạn $\left[-\dfrac{\pi}{2}; \dfrac{\pi}{2}\right]$.
