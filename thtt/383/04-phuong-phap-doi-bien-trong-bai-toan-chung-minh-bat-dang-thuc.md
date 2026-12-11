---
layout: thtt_article
title: "Phương pháp đổi biến trong bài toán chứng minh bất đẳng thức"
slug: "04-phuong-phap-doi-bien-trong-bai-toan-chung-minh-bat-dang-thuc"
section: "Chuẩn bị thi vào đại học"
author: "Nguyễn Minh Nhiên (GV THPT Quế Võ Số 1, Bắc Ninh)"
issue: 383
month: "05"
year: 2009
magazine_pages: "6–8"
pages: "6–8"
lang: vi
permalink: /thtt/383/04-phuong-phap-doi-bien-trong-bai-toan-chung-minh-bat-dang-thuc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/383/photos/header-chuan-bi-dh.webp' | relative_url }}" alt="Chuyên mục Chuẩn bị cho kì thi tốt nghiệp THPT và thi vào Đại học">
</figure>

Trong các đề thi tuyển sinh vào đại học những năm gần đây, bài toán chứng minh bất đẳng thức hoặc tìm giá trị lớn nhất, nhỏ nhất khá phổ biến. Một kĩ năng quan trọng để giải những bài toán dạng này là đổi biến số để đưa bài toán ban đầu về bài toán đơn giản hơn. Chúng tôi xin giới thiệu kĩ năng này để bạn đọc cùng trao đổi.

### Thí dụ 1

*Cho hai số thực $x, y$ thỏa mãn $x^2 + y^2 = 2$. Tìm giá trị lớn nhất và nhỏ nhất của $M = 2(x^3 + y^3) - 3xy$. (Đề thi Cao đẳng 2008)*

**Lời giải.** Rõ ràng các biểu thức tham gia trong bài toán gợi cho ta liên hệ đến hệ đối xứng loại 1, từ đó định hướng đặt $S = x + y$; $P = xy$ (với $S^2 \ge 4P$).

Từ giả thiết ta có $S^2 - 2P = 2$ nên $P = \dfrac{S^2 - 2}{2} \le \dfrac{S^2}{2}$, dẫn đến $|S| \le 2$.

Từ đó

$$M = 2(S^3 - 3SP) - 3P = -S^3 - \frac{3}{2}S^2 + 6S + 3.$$

Xét hàm số $f(S) = -S^3 - \dfrac{3}{2}S^2 + 6S + 3$, khi đó $f'(S) = -3S^2 - 3S + 6 = 0 \Leftrightarrow S = 1$ hoặc $S = -2$.

Từ đó tìm được $\max M = f(1) = \dfrac{13}{2} \Leftrightarrow S = 1$ và $P = -\dfrac{1}{2}$ hay $(x; y) = \left(\dfrac{1 + \sqrt{3}}{2}; \dfrac{1 - \sqrt{3}}{2}\right)$ hoặc $(x; y) = \left(\dfrac{1 - \sqrt{3}}{2}; \dfrac{1 + \sqrt{3}}{2}\right)$.

$$\min M = f(-2) = -7 \Leftrightarrow \begin{cases} S = -2 \\ P = 1 \end{cases} \Leftrightarrow \begin{cases} x = -1 \\ y = -1. \end{cases} \quad \square$$

### Thí dụ 2

*Cho hai số thực $x, y$ thay đổi thỏa mãn $x^2 + y^2 = 1$. Tìm giá trị lớn nhất và nhỏ nhất của*

$$P = \frac{2(x^2 + 6xy)}{1 + 2xy + 2y^2}. \qquad \text{(Đề thi Đại học khối B năm 2008)}$$

**Lời giải.** Đặt $x = \cos t$, $y = \sin t$ ($t \in [0; 2\pi]$) ta được

$$P = \frac{2(\cos^2 t + 6\sin t\cos t)}{1 + 2\sin t\cos t + 2\sin^2 t} = \frac{\cos 2t + 6\sin 2t + 1}{2 + \sin 2t - \cos 2t}$$

nên $P(2 + \sin 2t - \cos 2t) = \cos 2t + 6\sin 2t + 1 \Leftrightarrow (P - 6)\sin 2t - (P + 1)\cos 2t = 1 - 2P$.

Phương trình ẩn $t$ có nghiệm khi và chỉ khi

$$(P - 6)^2 + (P + 1)^2 \ge (1 - 2P)^2 \Leftrightarrow P^2 + 3P - 18 \le 0 \Leftrightarrow -6 \le P \le 3.$$

Do đó $\max P = 3$ và $\min P = -6$, phần còn lại xin dành cho độc giả. $\square$

*Lưu ý.* Đây chính là phương pháp lượng giác hóa. Ta có thể nhận biết dạng này khi gặp các biểu thức lượng giác dạng: $\sin^2 x + \cos^2 x = 1$; $1 + \tan^2 x = \dfrac{1}{\cos^2 x}$; $\dots$ Từ đó có thể nghĩ đến các hướng đặt sau:
- $x^2 + y^2 = a^2$ thì đặt $x = a\cos t, y = a\sin t$ (hoặc $x = a\sin t, y = a\cos t$), $t \in [0; 2\pi]$;
- $|x| \le a$ thì đặt $x = a\cos t$, $t \in [0; \pi]$;
- $x \in \mathbb{R}$ thì đặt $x = \tan t$, $t \in \left(-\dfrac{\pi}{2}; \dfrac{\pi}{2}\right)$;
- $|x| \ge a$ hoặc bài toán chứa biểu thức $\sqrt{x^2 - a^2}$ thì đặt $x = \dfrac{a}{\cos t}$, $t \in \left[0; \dfrac{\pi}{2}\right) \cup \left[\pi; \dfrac{3\pi}{2}\right)$.

Khi đó, bài toán sẽ đưa về việc tìm giá trị nhỏ nhất, lớn nhất của hàm số lượng giác đơn giản hoặc sử dụng điều kiện có nghiệm của PT bậc nhất đối với $\sin nx$ và $\cos nx$.

### Thí dụ 3

*Cho các số $x, y, z \in (0; 1)$ thỏa mãn $xyz = (1 - x)(1 - y)(1 - z)$. Chứng minh rằng $x^2 + y^2 + z^2 \ge \dfrac{3}{4}$.*

**Lời giải.** Ta có $xyz = 1 - (x + y + z) + (xy + yz + zx) - xyz \Leftrightarrow xy + yz + zx = 2xyz - 1 + (x + y + z)$, mà $(x + y + z)^2 = x^2 + y^2 + z^2 + 2(xy + yz + zx)$, nên

$$x^2 + y^2 + z^2 = 2 - 2(x + y + z) + (x + y + z)^2 - 4xyz.$$

Áp dụng BĐT Cauchy ta được $xyz \le \left(\dfrac{x + y + z}{3}\right)^3$, suy ra

$$x^2 + y^2 + z^2 \ge 2 - 2(x + y + z) + (x + y + z)^2 - 4\left(\frac{x + y + z}{3}\right)^3.$$

Đặt $t = x + y + z$ ($0 < t < 3$) ta có

$$x^2 + y^2 + z^2 \ge 2 - 2t + t^2 - \frac{4t^3}{27}.$$

Đến đây có thể khảo sát và tìm được giá trị nhỏ nhất của hàm $f(t) = 2 - 2t + t^2 - \dfrac{4t^3}{27}$ là $\dfrac{3}{4}$, đạt được khi và chỉ khi $x = y = z = \dfrac{1}{2}$. $\square$

Trong một số bài toán, việc đánh giá trực tiếp đưa về một biến như trên gặp khó khăn. Khi đó, ta có thể nghĩ đến việc chuyển các biến ban đầu sang biến mới sau đó sử dụng các BĐT cơ bản như Cauchy, Bunyakovski để đánh giá.

### Thí dụ 4

*Cho $a, b, c$ là độ dài ba cạnh của một tam giác. Chứng minh rằng*

$$P = \frac{4a}{b + c - a} + \frac{9b}{c + a - b} + \frac{16c}{a + b - c} \ge 26.$$

**Lời giải.** Đặt $x = b + c - a$, $y = c + a - b$, $z = a + b - c$ ($x > 0, y > 0, z > 0$). Khi đó $a = \dfrac{y + z}{2}$, $b = \dfrac{z + x}{2}$, $c = \dfrac{x + y}{2}$. Ta có

$$2P = \frac{4(y + z)}{x} + \frac{9(z + x)}{y} + \frac{16(x + y)}{z} = \left(\frac{4y}{x} + \frac{9x}{y}\right) + \left(\frac{4z}{x} + \frac{16x}{z}\right) + \left(\frac{9z}{y} + \frac{16y}{z}\right).$$

Áp dụng BĐT Cauchy ta được

$$2P \ge 2\sqrt{\frac{4y}{x} \cdot \frac{9x}{y}} + 2\sqrt{\frac{4z}{x} \cdot \frac{16x}{z}} + 2\sqrt{\frac{9z}{y} \cdot \frac{16y}{z}} = 52.$$

Phần dấu bằng xảy ra dành cho bạn đọc. $\square$

### Thí dụ 5

*Cho $a, b, c$ là các số dương thỏa mãn $abc = 1$. Tìm giá trị nhỏ nhất của*

$$M = \frac{bc}{a^2b + a^2c} + \frac{ca}{b^2c + b^2a} + \frac{ab}{c^2a + c^2b}.$$

**Lời giải.** Đặt $x = bc$, $y = ca$, $z = ab$ ($x > 0, y > 0, z > 0$) thì $xyz = 1$ và

$$M = \frac{x^2}{y + z} + \frac{y^2}{z + x} + \frac{z^2}{x + y}.$$

Áp dụng BĐT Cauchy ta có

$$\frac{x^2}{y + z} + \frac{y + z}{4} \ge 2\sqrt{\frac{x^2}{y + z} \cdot \frac{y + z}{4}} = x \qquad (1)$$

Tương tự

$$\frac{y^2}{z + x} + \frac{z + x}{4} \ge y \qquad (2)$$

$$\frac{z^2}{x + y} + \frac{x + y}{4} \ge z \qquad (3)$$

Cộng theo vế các BĐT $(1), (2), (3)$ ta được

$$M \ge \frac{x + y + z}{2} \ge \frac{3\sqrt[3]{xyz}}{2} = \frac{3}{2}.$$

Đẳng thức xảy ra khi và chỉ khi $x = y = z = 1$, khi đó $a = b = c = 1$. $\square$

### Thí dụ 6

*Cho $a, b, c$ là các số dương thỏa mãn $ab + bc + ca = abc$. Chứng minh rằng*

$$\sqrt{a + bc} + \sqrt{b + ca} + \sqrt{c + ab} \ge \sqrt{abc} + \sqrt{a} + \sqrt{b} + \sqrt{c} \qquad (1)$$

**Lời giải.** Ta có $ab + bc + ca = abc \Leftrightarrow \dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c} = 1$ và

$$(1) \Leftrightarrow \sqrt{\frac{1}{a} + \frac{1}{bc}} + \sqrt{\frac{1}{b} + \frac{1}{ca}} + \sqrt{\frac{1}{c} + \frac{1}{ab}} \ge 1 + \sqrt{\frac{1}{bc}} + \sqrt{\frac{1}{ca}} + \sqrt{\frac{1}{ab}}.$$

Đặt $x = \dfrac{1}{a}$, $y = \dfrac{1}{b}$, $z = \dfrac{1}{c}$ thì $x + y + z = 1$. Ta phải chứng minh

$$\sqrt{x + yz} - \sqrt{yz} + \sqrt{y + zx} - \sqrt{zx} + \sqrt{z + xy} - \sqrt{xy} \ge 1 \qquad (2)$$

Thật vậy $x + yz = yz + 1 - y - z = (1 - y)(1 - z) = (x + y)(x + z)$. Từ đó ta thấy

$$\sqrt{x + yz} - \sqrt{yz} = \frac{x}{\sqrt{x + yz} + \sqrt{yz}} = \frac{x}{\sqrt{(x + y)(x + z)} + \sqrt{yz}} \ge \frac{x}{\dfrac{x + y + x + z}{2} + \dfrac{y + z}{2}} = x$$

(theo BĐT Cauchy). Tương tự $\sqrt{y + zx} - \sqrt{zx} \ge y$; $\sqrt{z + xy} - \sqrt{xy} \ge z$.

Cộng theo vế các BĐT trên ta được BĐT $(2)$. Đẳng thức xảy ra khi và chỉ khi $x = y = z$ hay $a = b = c = 3$. $\square$

### Thí dụ 7

*Cho $x, y, z > 0$ thỏa mãn $x + y + z = 1$. Chứng minh rằng $\dfrac{1}{x} + \dfrac{4}{y} + \dfrac{9}{z} \ge 36$.*

**Lời giải.** Đặt $x = \dfrac{a}{a + b + c}$; $y = \dfrac{b}{a + b + c}$; $z = \dfrac{c}{a + b + c}$ ($a > 0, b > 0, c > 0$). Khi đó, ta phải chứng minh

$$\frac{a + b + c}{a} + 4\cdot\frac{a + b + c}{b} + 9\cdot\frac{a + b + c}{c} \ge 36 \Leftrightarrow \frac{b}{a} + \frac{c}{a} + 4\cdot\frac{a}{b} + 4\cdot\frac{c}{b} + 9\cdot\frac{a}{c} + 9\cdot\frac{b}{c} \ge 22.$$

Thật vậy, áp dụng BĐT Cauchy, ta có

$$\left(\frac{b}{a} + 4\cdot\frac{a}{b}\right) + \left(\frac{c}{a} + 9\cdot\frac{a}{c}\right) + \left(4\cdot\frac{c}{b} + 9\cdot\frac{b}{c}\right) \ge 2\sqrt{\frac{b}{a}\cdot 4\cdot\frac{a}{b}} + 2\sqrt{\frac{c}{a}\cdot 9\cdot\frac{a}{c}} + 2\sqrt{4\cdot\frac{c}{b}\cdot 9\cdot\frac{b}{c}} = 22.$$

Đẳng thức xảy ra khi và chỉ khi $(x; y; z) = \left(\dfrac{1}{6}; \dfrac{1}{3}; \dfrac{1}{2}\right)$. $\square$

### Bài tập

1. Cho $x, y$ là các số thực dương. Tìm giá trị nhỏ nhất của biểu thức

$$M = \frac{x^3}{y^3} + \frac{y^3}{x^3} - \left(\frac{x^2}{y^2} + \frac{y^2}{x^2}\right) + \frac{x}{y} + \frac{y}{x}.$$

2. Cho $x, y, z$ là các số thực dương. Tìm giá trị nhỏ nhất của biểu thức

$$A = \frac{x^3 + 2}{3y + 4z} + \frac{y^3 + 2}{3z + 4x} + \frac{z^3 + 2}{3x + 4y}.$$

3. Cho $x, y$ là các số thực không âm. Tìm giá trị lớn nhất, nhỏ nhất của biểu thức

$$P = \frac{(x - y)(1 - xy)}{(1 + x)^2(1 + y)^2}.$$

4. Tìm giá trị nhỏ nhất của biểu thức $Q = \dfrac{x}{1 - x^2} + \dfrac{y}{1 - y^2} + \dfrac{z}{1 - z^2}$, trong đó $x, y, z$ là các số dương thỏa mãn $xy + yz + zx = 1$.

5. Cho $a, b, c$ dương thỏa mãn $a + b + c = abc$. Chứng minh rằng

$$\sqrt{1 + \frac{1}{a^2}} + \sqrt{1 + \frac{1}{b^2}} + \sqrt{1 + \frac{1}{c^2}} \ge 2\sqrt{3}.$$

6. Cho $a, b, c$ là các số thực dương thỏa mãn $abc = 1$. Chứng minh rằng

$$\frac{1}{a^3(b + c)} + \frac{1}{b^3(c + a)} + \frac{1}{c^3(a + b)} \ge \frac{3}{2}.$$
