---
layout: thtt_article
title: "Sử dụng tính chất của các phần tử thuộc đoạn [0 ; 1], [-1 ; 1] để giải toán"
slug: "04-su-dung-tinh-chat-cua-cac-phan-tu-thuoc-doan-0-1-va-tru-1-1-de-giai-toan"
section: "Phương pháp giải toán"
author: "Nguyễn Lưu (GV THPT chuyên Hà Tĩnh)"
issue: 373
month: "07"
year: 2008
magazine_pages: "8–10"
pages: "8–10"
lang: vi
permalink: /thtt/373/04-su-dung-tinh-chat-cua-cac-phan-tu-thuoc-doan-0-1-va-tru-1-1-de-giai-toan/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/373/photos/banner-phuong-phap-giai-toan.webp' | relative_url }}" alt="Chuyên mục Phương pháp giải toán">
</figure>

*Mỗi bài toán có thể có nhiều cách giải khác nhau, nếu chúng ta biết khai thác giả thiết một cách tường tận thì có thể tìm ra những lời giải hay. Tuy nhiên với các bài toán khó thì việc tìm ra được một lời giải hay một phương pháp giải chung cho cả lớp bài toán đó lại càng phức tạp. Đối với một số bài toán với giả thiết đã cho nếu ta chuẩn hóa các biến số, đưa các biến số này về các biến số mới, lấy giá trị trong $[0 ; 1]$ hoặc $[-1 ; 1]$ thì ta nhận được các bài toán đơn giản hơn rất nhiều. Để làm được điều đó chúng ta cần một số tính chất cơ bản sau đây.*

- a) Nếu $0 \le x \le 1$ thì $x \ge x^2 \ge x^3 \ge \dots \ge x^n$, $n \in \mathbb{N}^*$.
- b) Nếu $-1 \le x \le 1$ thì $|x| \ge x^2 \ge x^4 \ge x^6 \ge \dots \ge x^{2k}$, $k \in \mathbb{N}^*$.
- c) Nếu $x_1^{2k} + x_2^{2k} + \dots + x_n^{2k} = 1$, $k \in \mathbb{N}^*$, $n \in \mathbb{N}^*$ thì $|x_i| \le 1$, với mọi $i = 1, 2, \dots, n$.
- d) Nếu $x_1^{2k} + x_2^{2k} + \dots + x_n^{2k} = t^{2k}$ ($k, n \in \mathbb{N}^*, t \ne 0$) thì $\left|\dfrac{x_i}{t}\right| \le 1$, với mọi $i = 1, 2, \dots, n$.
- e) Nếu $-1 \le x, y \le 1$ thì có thể đặt $x = \sin\alpha$, $y = \cos\alpha$.

*Sau đây là một số thí dụ minh họa.*

### Thí dụ 1

*Cho $x^2 + y^2 + z^2 = k$, $k > 0$ cho trước. Tìm giá trị lớn nhất (GTLN) của biểu thức*

$$A = k(xy + yz + zx) + \frac{1}{2}\bigl(x^2(y - z)^2 + y^2(z - x)^2 + z^2(x - y)^2\bigr).$$

**Lời giải.** Đặt $\dfrac{x}{\sqrt{k}} = a$, $\dfrac{y}{\sqrt{k}} = b$, $\dfrac{z}{\sqrt{k}} = c$ ta đưa bài toán về dạng:

*Cho $a^2 + b^2 + c^2 = 1$. Tìm GTLN của biểu thức*

$$A = k^2\left(ab + bc + ca + \frac{1}{2}\bigl(a^2(b - c)^2 + b^2(c - a)^2 + c^2(a - b)^2\bigr)\right).$$

Từ giả thiết, liên hệ tới tính chất c) suy ra $a^2 \le 1; b^2 \le 1; c^2 \le 1$. Do đó

$$A \le k^2\left(ab + bc + ca + \frac{1}{2}\bigl((b - c)^2 + (c - a)^2 + (a - b)^2\bigr)\right) = k^2.$$

Vậy $A$ đạt GTLN là $k^2$ khi $x = y = z = \pm\sqrt{\dfrac{k}{3}}$. $\square$

### Thí dụ 2

*Cho $a, b, c \in [0 ; 2]$ và $a + b + c = 3$. Chứng minh rằng $a^2 + b^2 + c^2 \le 5$.*

**Lời giải.** Đây là bài toán có thể giải bằng nhiều cách như biến đổi tương đương sử dụng các hằng đẳng thức, sau đó sử dụng các bất đẳng thức cơ bản để đánh giá, hoặc sử dụng phương pháp quy về một biến rồi dùng đạo hàm. Sau đây ta sẽ sử dụng phương pháp đã nêu để giải.

Rõ ràng với giả thiết như trên thì ba biến $a, b, c$ đều thuộc đoạn $[0 ; 2]$. Ta có thể đưa bài toán về bài toán mới với ba biến thuộc đoạn $[-1 ; 1]$ như sau:

Đặt $a = 1 + x, b = 1 + y, c = 1 + z$, thế thì $|x| \le 1, |y| \le 1, |z| \le 1$ và $x + y + z = 0$ $(*)$.

Ta có $a^2 + b^2 + c^2 = (1 + x)^2 + (1 + y)^2 + (1 + z)^2 = 3 + 2(x + y + z) + x^2 + y^2 + z^2 = 3 + x^2 + y^2 + z^2$.

Bài toán trên trở thành: *Chứng minh rằng với các điều kiện $(*)$ thì $x^2 + y^2 + z^2 \le 2$.*

Vai trò các số $x, y, z$ như nhau nên có thể giả thiết $-1 \le x \le y \le z \le 1$. Vì $x^2 + y^2 + z^2 \le |x| + |y| + |z|$ $(1)$ nên khi xét dấu của $x, y, z$ chỉ có thể xảy ra các trường hợp sau:

1) $-1 \le x \le y \le z \le 0$. Thế thì $|x| + |y| + |z| = -(x + y + z) = 0$.
2) $-1 \le x \le y \le 0 < z \le 1$. Thế thì $|x| + |y| + |z| = -x - y + z = -(x + y + z) + 2z = 2z \le 2$.
3) $-1 \le x \le 0 < y \le z \le 1$. Thế thì $|x| + |y| + |z| = -x + y + z = -2x + (x + y + z) = -2x \le 2$.
4) $0 < x \le y \le z \le 1$. Trường hợp này không thể xảy ra, vì $x + y + z = 0$.

Như vậy ta luôn có $|x| + |y| + |z| \le 2$, kết hợp với $(1)$ ta có bất đẳng thức cần chứng minh. $\square$

Qua việc giải bài toán trên ta thấy với điều kiện của các biến đã cho thuộc các đoạn rộng hơn và chứa các đoạn $[0 ; 1]$ hoặc $[-1 ; 1]$ ta có thể chuẩn hóa để đưa bài toán về xét các biến trên các đoạn $[0 ; 1]$ hoặc $[-1 ; 1]$.

### Thí dụ 3

*Tam giác $ABC$ có độ dài ba cạnh thỏa mãn hệ thức $a^{2008} = b^{2008} + c^{2008}$. Chứng minh rằng tam giác $ABC$ có ba góc nhọn.*

**Lời giải.**

*Cách 1.* Từ đẳng thức đã cho và để ý đến tính chất d) ta có ngay cách giải:

Từ $a^{2008} = b^{2008} + c^{2008}$ suy ra $a > b$ và $a > c$. Suy ra $0 < \dfrac{b}{a} < 1$; $0 < \dfrac{c}{a} < 1$.

Hệ thức đã cho ở đề bài tương đương với

$$1 = \left(\frac{b}{a}\right)^{2008} + \left(\frac{c}{a}\right)^{2008} < \left(\frac{b}{a}\right)^2 + \left(\frac{c}{a}\right)^2.$$

Từ đó có $b^2 + c^2 > a^2$. Từ định lí côsin cho $\triangle ABC$ ta thấy $\cos A > 0$ nên góc $A$ nhọn. Vì $a$ là cạnh lớn nhất nên $A$ là góc lớn nhất, suy ra đpcm.

*Cách 2.* Sử dụng nhị thức Newton. Biến đổi $a^{2008} = b^{2008} + c^{2008} \Leftrightarrow (a^2)^{1004} = (b^2 + c^2)^{1004} - M$ với $M > 0$. Từ đó suy ra $a^2 < b^2 + c^2$. $\square$

Sử dụng các phương pháp giải trên ta có thể giải bài toán tổng quát hơn: *Tam giác $ABC$ có độ dài ba cạnh thỏa mãn hệ thức $a^n = b^n + c^n$, $n \in \mathbb{N}, n \ge 3$. Chứng minh rằng tam giác $ABC$ có ba góc nhọn.*

### Thí dụ 4

*Chứng minh rằng*

$$\sqrt[2009]{a^{2009} + b^{2009} + c^{2009}} \le \sqrt[2008]{a^{2008} + b^{2008} + c^{2008}}$$

*với mọi $a, b, c \in \mathbb{R}$.*

**Lời giải.** Đây là một bài toán hay về chứng minh bất đẳng thức. Nếu để ý tới tổng các lũy thừa đồng bậc dưới dấu căn làm ta liên tưởng ngay đến tính chất c), d) đã nêu ở trên. Từ đó ta có cách giải sau:

Đặt $\sqrt[2008]{a^{2008} + b^{2008} + c^{2008}} = t \ge 0$ $(1)$.

- Nếu $t = 0$ thì $a = b = c = 0$, xảy ra đẳng thức đúng.
- Nếu $t > 0$ thì từ $(1)$ ta có $\left(\dfrac{a}{t}\right)^{2008} + \left(\dfrac{b}{t}\right)^{2008} + \left(\dfrac{c}{t}\right)^{2008} = 1$.

Suy ra $\left|\dfrac{a}{t}\right| \le 1$; $\left|\dfrac{b}{t}\right| \le 1$; $\left|\dfrac{c}{t}\right| \le 1$ và có

$$\left(\frac{a}{t}\right)^{2009} + \left(\frac{b}{t}\right)^{2009} + \left(\frac{c}{t}\right)^{2009} \le \left(\frac{a}{t}\right)^{2008} + \left(\frac{b}{t}\right)^{2008} + \left(\frac{c}{t}\right)^{2008} = 1.$$

Hay $a^{2009} + b^{2009} + c^{2009} \le t^{2009} \Leftrightarrow \sqrt[2009]{a^{2009} + b^{2009} + c^{2009}} \le \sqrt[2008]{a^{2008} + b^{2008} + c^{2008}}$. $\square$

Ta có thể đưa ra bài toán tổng quát hơn: *Chứng minh bất đẳng thức*

$$\sqrt[2k+1]{a_1^{2k+1} + a_2^{2k+1} + \dots + a_n^{2k+1}} \le \sqrt[2k]{a_1^{2k} + a_2^{2k} + \dots + a_n^{2k}}$$

*với mọi $k, n \in \mathbb{N}^*$, $a_i \in \mathbb{R}$, $i = 1, 2, \dots, n$.*

### Thí dụ 5

*Giải hệ phương trình*

$$\begin{cases} x^3 + y^3 = 27 \\ x^4 + y^4 = 81. \end{cases}$$

**Lời giải.** Đặt $x = 3x_1$; $y = 3y_1$, hệ trên có dạng

$$\begin{cases} x_1^3 + y_1^3 = 1 \\ x_1^4 + y_1^4 = 1. \end{cases}$$

Từ PT thứ hai của hệ suy ra $x_1^4 \le 1, y_1^4 \le 1 \Rightarrow |x_1| \le 1 ; |y_1| \le 1$ $(*)$.

Mặt khác từ PT thứ nhất của hệ ta có $x_1^3 = 1 - y_1^3$. Kết hợp với $(*)$ suy ra $0 \le x_1 \le 1$, tương tự $0 \le y_1 \le 1$. Tiếp tục trừ theo vế của hai PT cho nhau ta có $x_1^3(1 - x_1) + y_1^3(1 - y_1) = 0$.

Suy ra $x_1 = 0; y_1 = 1$ hoặc $x_1 = 1; y_1 = 0$. Từ đó hệ đã cho có các nghiệm $(x ; y)$ là $(0 ; 3)$ và $(3 ; 0)$. $\square$

Rõ ràng đây là hệ đối xứng loại I, nếu giải bằng phương pháp thông thường, sử dụng định lí Viète thì khá phức tạp. Với cách giải trên ta có thể đưa ra *bài toán tổng quát hơn*:

*Giải hệ phương trình* $\begin{cases} x^{2k-1} + y^{2k-1} = a^{2k-1} \\ x^{2k} + y^{2k} = a^{2k} \end{cases}$, $k \in \mathbb{N}^*, a \ne 0$ *cho trước.*

### Thí dụ 6

*Trong các nghiệm của hệ*

$$\begin{cases} x^2 + y^2 = 9 \\ z^2 + t^2 = 16 \\ xt + yz \ge 12 \end{cases}$$

*tìm nghiệm sao cho tổng $x + z$ đạt giá trị lớn nhất.*

**Lời giải.** Từ hai PT đầu của hệ, vì có tổng các bình phương làm cho ta nghĩ đến việc chuẩn hóa đưa bài toán về xét các biến trên đoạn $[0 ; 1]; [-1 ; 1]$. Hệ đã cho tương đương với hệ

$$\begin{cases} \left(\dfrac{x}{3}\right)^2 + \left(\dfrac{y}{3}\right)^2 = 1 \\ \left(\dfrac{z}{4}\right)^2 + \left(\dfrac{t}{4}\right)^2 = 1 \\ \dfrac{x}{3}\cdot\dfrac{t}{4} + \dfrac{y}{3}\cdot\dfrac{z}{4} \ge 1. \end{cases}$$

Từ đó $\left|\dfrac{x}{3}\right| \le 1$; $\left|\dfrac{y}{3}\right| \le 1$; $\left|\dfrac{z}{4}\right| \le 1$; $\left|\dfrac{t}{4}\right| \le 1$.

Đặt $\dfrac{x}{3} = \sin\alpha$; $\dfrac{y}{3} = \cos\alpha$; $\dfrac{z}{4} = \sin\beta$; $\dfrac{t}{4} = \cos\beta$.

Thay vào bất phương trình thứ ba của hệ ta có $\sin\alpha\cos\beta + \cos\alpha\sin\beta \ge 1$, hay $\sin(\alpha + \beta) \ge 1$.

Từ đó suy ra $\sin(\alpha + \beta) = 1 \Leftrightarrow \alpha + \beta = \dfrac{\pi}{2} + 2k\pi, k \in \mathbb{Z}$.

Mặt khác

$$x + z = 3\sin\alpha + 4\sin\beta = 3\sin\alpha + 4\sin\left(\frac{\pi}{2} - \alpha + 2k\pi\right) = 3\sin\alpha + 4\cos\alpha \le \sqrt{3^2 + 4^2}\sin(\alpha + \varphi) \le 5.$$

Vậy $x + z$ đạt GTLN bằng $5$ khi $\tan\alpha = \dfrac{3}{4}$, khi đó $\cos\alpha = \pm\dfrac{4}{5}$, $\sin\alpha = \pm\dfrac{3}{5}$.

Từ đó ta nhận được $(x ; y ; z ; t) = \left(\dfrac{9}{5} ; \dfrac{12}{5} ; \dfrac{16}{5} ; \dfrac{12}{5}\right)$ hoặc $(x ; y ; z ; t) = \left(-\dfrac{9}{5} ; -\dfrac{12}{5} ; -\dfrac{16}{5} ; -\dfrac{12}{5}\right)$ *(trường hợp dấu trừ cho $x+z = -5$, GTLN ứng với bộ dương)*. $\square$

Bài toán trên có thể giải trực tiếp bằng cách sử dụng bất đẳng thức Bunyakovski.

## Bài tập đề nghị

1. Giải hệ phương trình $\begin{cases} x^3 - 3x = y^3 - 3y \\ x^{2008} + y^{2008} = 1. \end{cases}$
2. Cho $a, b, c > 0$ và $a + b + c = 3$. Tìm GTLN của biểu thức $Q = 6(ab + bc + ca) + a(b - c)^2 + b(c - a)^2 + c(a - b)^2$.
3. Cho $a + b + c = 0$ và $a, b, c \in [-1 ; 1]$. Tìm GTLN của biểu thức $P = a^{2004} + b^{2006} + c^{2008}$.
4. Cho $x$ và $y$ là hai số thay đổi thỏa mãn $x^2 + y^2 = 4$. Tìm GTNN của biểu thức $R = x\sqrt{2 + y} + y\sqrt{2 + x}$.
5. Cho $x, y, z \in [0 ; 1]$ và $x + y + z \ge 2$. Tìm GTNN của biểu thức $S = (1 + x)(1 + y)(1 + z)$.
