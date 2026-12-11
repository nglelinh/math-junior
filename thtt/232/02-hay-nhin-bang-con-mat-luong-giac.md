---
layout: thtt_article
title: "Hãy nhìn bằng \"con mắt lượng giác\""
slug: "02-hay-nhin-bang-con-mat-luong-giac"
section: "Dành cho các bạn chuẩn bị thi vào đại học"
author: "Phạm Bảo (Hà Nội)"
issue: 232
month: "10"
year: 1996
magazine_pages: "2, 16, Bìa 3"
pages: "2, 16, Bìa 3"
lang: vi
permalink: /thtt/232/02-hay-nhin-bang-con-mat-luong-giac/
---

Ta đã biết các hàm số lượng giác có những tính chất riêng và các phép biến đổi riêng. Chẳng hạn hàm số $\sin x$, $\cos x$ có tập giá trị $|\sin x| \le 1$, $|\cos x| \le 1$ với mọi $x$; hàm số $\tan x$ có tập giá trị là tập các số thực. Các hàm số đó thỏa mãn các hệ thức và các phép biến đổi như:
$$\sin^2 x + \cos^2 x = 1; \qquad \sin(x + y) = \sin x\cos y + \sin y\cos x;$$
$$1 + \tan^2 x = \frac{1}{\cos^2 x}; \qquad \tan 2x = \frac{2\tan x}{1 - \tan^2 x};$$
$$\cos x\cos y = \frac{1}{2}\big[\cos(x + y) + \cos(x - y)\big], \quad \text{v.v...}$$

Vì thế khi gặp một số bài toán đại số, nếu biết nhìn bằng "con mắt lượng giác" có thể ta sẽ tìm được những cách giải ngắn gọn và có hiệu quả hơn. Các ví dụ sau đây sẽ thể hiện cách nhìn đó.

### Ví dụ 1

*Chứng minh rằng phương trình*
$$x^4 - 6x^2 + 1 = 0 \tag{1}$$
*có các nghiệm là $\tan\dfrac{\pi}{8},\; \tan\dfrac{3\pi}{8},\; \tan\dfrac{5\pi}{8},\; \tan\dfrac{7\pi}{8}$.*

**Giải.** Đặt $x = \tan\alpha$ thì $(1)$ trở thành:
$$\tan^4\alpha - 6\tan^2\alpha + 1 = 0 \implies (\tan^2\alpha + 1)^2 - 8\tan^2\alpha = 0$$
$$\implies \frac{1}{\cos^4\alpha} - 8\frac{\sin^2\alpha}{\cos^2\alpha} = 0 \implies 1 - 8\sin^2\alpha\cos^2\alpha = 0$$
(vì $\cos\alpha \ne 0$), hay $1 - 2\sin^2 2\alpha = \cos 4\alpha = 0$.

Suy ra:
$$4\alpha = \frac{\pi}{2} + k\pi \implies \alpha = \frac{\pi}{8} + \frac{k\pi}{4}.$$

Lấy $k = 0; 1; 2; 3$ ta có các nghiệm đã cho.

### Ví dụ 2

*Giải hệ phương trình:*
$$\begin{cases}
2x + x^2 y = y \\
2y + y^2 z = z \\
2z + z^2 x = x.
\end{cases} \tag{2}$$

**Giải.** Từ các phương trình của hệ $(2)$ rõ ràng $x, y, z \ne \pm 1$. Do đó ta có:
$$\begin{cases}
y = \dfrac{2x}{1 - x^2} \\
z = \dfrac{2y}{1 - y^2} \\
x = \dfrac{2z}{1 - z^2}.
\end{cases}$$

Đặt $x = \tan\alpha$ thì từ các phương trình của hệ trên ta có $y = \tan 2\alpha$, $z = \tan 4\alpha$, $x = \tan 8\alpha$, và cuối cùng ta có phương trình:
$$\tan 8\alpha = \tan\alpha \implies \alpha = \frac{n\pi}{7}$$
với $n = 0; 1; 2; 3; 4; 5; 6$. Dễ dàng thấy các nghiệm này thỏa mãn các điều kiện $x, y, z \ne \pm 1$.

### Ví dụ 3

*Phương trình sau đây có bao nhiêu nghiệm nằm trong khoảng $(0, 1)$:*
$$8x(1 - 2x^2)(8x^4 - 8x^2 + 1) = 1. \tag{3}$$

**Giải.** Đặt $x = \sin\alpha$ với $0 < \alpha < \dfrac{\pi}{2}$, phương trình $(3)$ sẽ là:
$$8\sin\alpha\cos 2\alpha(8\sin^4\alpha - 8\sin^2\alpha + 1) = 1$$
hay:
$$8\sin\alpha\cos 2\alpha\big[8\sin^2\alpha(\sin^2\alpha - 1) + 1\big] = 1$$
$$8\sin\alpha\cos 2\alpha(1 - 2\sin^2 2\alpha) = 1$$
$$8\sin\alpha\cos 2\alpha\cos 4\alpha = 1. \tag{3'}$$

Vì $0 < \alpha < \dfrac{\pi}{2}$ nên nhân $2$ vế của $(3')$ với $\cos\alpha$ và biến đổi theo công thức cung nhân đôi ta được:
$$\sin 8\alpha = \cos\alpha \implies \sin 8\alpha = \sin\left(\frac{\pi}{2} - \alpha\right)$$
$$\iff \begin{cases}
8\alpha = \dfrac{\pi}{2} - \alpha + 2k\pi \implies \alpha = \dfrac{\pi}{18} + \dfrac{2k\pi}{9} & (k \in \mathbb{Z}) \\[6pt]
8\alpha = \dfrac{\pi}{2} + \alpha + 2n\pi \implies \alpha = \dfrac{\pi}{14} + \dfrac{2n\pi}{7} & (n \in \mathbb{Z}).
\end{cases}$$

Nhưng vì $0 < \alpha < \dfrac{\pi}{2}$ nên $k = 0; 1$ và $n = 0; 1$. Vậy phương trình $(3)$ có $4$ nghiệm nằm trong khoảng $(0, 1)$.

### Ví dụ 4

*Chứng minh rằng với mọi $x, y$:*
$$-\frac{1}{4} \le \frac{(x^2 - y^2)(1 - x^2 y^2)}{(1 + x^2)^2(1 + y^2)^2} \le \frac{1}{4}. \tag{4}$$

**Giải.** Đặt $x = \tan\alpha$, $y = \tan\beta$ $\left(-\dfrac{\pi}{2} < \alpha, \beta < \dfrac{\pi}{2}\right)$ thì biểu thức:
$$\begin{aligned}
A &= \frac{(x^2 - y^2)(1 - x^2 y^2)}{(1 + x^2)^2(1 + y^2)^2} = \frac{(\tan^2\alpha - \tan^2\beta)(1 - \tan^2\alpha\tan^2\beta)}{(1 + \tan^2\alpha)^2(1 + \tan^2\beta)^2} \\
&= (\sin^2\alpha\cos^2\beta - \sin^2\beta\cos^2\alpha)(\cos^2\alpha\cos^2\beta - \sin^2\alpha\sin^2\beta) \\
&= \sin(\alpha + \beta)\sin(\alpha - \beta)\cos(\alpha + \beta)\cos(\alpha - \beta) \\
&= \frac{1}{4}\sin 2(\alpha + \beta)\sin 2(\alpha - \beta).
\end{aligned}$$

$A$ đạt được giá trị lớn nhất khi:
$$\begin{cases} \sin 2(\alpha + \beta) = 1 \\ \sin 2(\alpha - \beta) = 1 \end{cases} \quad \text{hoặc} \quad \begin{cases} \sin 2(\alpha + \beta) = -1 \\ \sin 2(\alpha - \beta) = -1. \end{cases}$$
Giải ra ta được $\alpha = \pm\dfrac{\pi}{4};\; \beta = 0$, tức $x = \pm 1;\; y = 0$.

$A$ đạt giá trị nhỏ nhất khi:
$$\begin{cases} \sin 2(\alpha + \beta) = 1 \\ \sin 2(\alpha - \beta) = -1 \end{cases} \quad \text{hoặc} \quad \begin{cases} \sin 2(\alpha + \beta) = -1 \\ \sin 2(\alpha - \beta) = 1, \end{cases}$$
tức $\alpha = 0;\; \beta = \pm\dfrac{\pi}{4} \implies x = 0;\; y = \pm 1$.

Bất đẳng thức $(4)$ đã được chứng minh.

### Ví dụ 5

*Cho hàm số $y = 4x^3 + mx$. Xác định $m$ để $|y| \le 1$ khi $|x| \le 1$.*

**Giải.** Vì $|x| \le 1$ nên đặt $x = \cos\alpha$ với $\alpha \in [0, \pi]$ thì $y = 4\cos^3\alpha + m\cos\alpha$. Do $|y| \le 1$ với mọi $\alpha$ trong đoạn $[0, \pi]$ ta có thể tìm $m$ bằng cách:

- Cho $\alpha = 0$ ta có $|y| = |4 + m| \le 1 \implies -5 \le m \le -3$.
- Cho $\alpha = \dfrac{\pi}{3}$ ta có $|y| = \left|\dfrac{1 + m}{2}\right| \le 1 \implies -3 \le m \le 1$.

Từ đó $m = -3$. Đảo lại nếu $m = -3$ thì từ $y = 4x^3 - 3x$ ta đặt $x = \cos\alpha \implies |x| \le 1$ và $y = 4\cos^3\alpha - 3\cos\alpha = \cos 3\alpha$ nên $|y| \le 1$.

### Ví dụ 6

*Giả sử $\rho(x, y) = \dfrac{|x - y|}{\sqrt{1 + x^2}\sqrt{1 + y^2}}$, hãy chứng minh rằng với mọi số thực $a, b, c$ ta có:*
$$\rho(a, c) \le \rho(a, b) + \rho(b, c). \tag{6}$$

**Giải.** Ta cũng đặt $x = \tan\alpha$, $y = \tan\beta$ thì:
$$\rho(x, y) = \frac{|\tan\alpha - \tan\beta|}{\sqrt{1 + \tan^2\alpha}\sqrt{1 + \tan^2\beta}} = |\sin(\alpha - \beta)|.$$

Để chứng minh $(6)$, đặt $a = \tan\alpha_1$, $b = \tan\alpha_2$, $c = \tan\alpha_3$ với $\alpha_i \in \left(-\dfrac{\pi}{2}, \dfrac{\pi}{2}\right)$. Khi đó ta phải chứng minh:
$$|\sin(\alpha_1 - \alpha_3)| \le |\sin(\alpha_1 - \alpha_2)| + |\sin(\alpha_2 - \alpha_3)|.$$

Quả vậy, từ $|\sin(\alpha + \beta)| = |\sin\alpha\cos\beta + \sin\beta\cos\alpha|$ ta suy ra $|\sin(\alpha + \beta)| \le |\sin\alpha| + |\sin\beta|$ (vì $|\cos\beta|, |\cos\alpha| \le 1$). Do vậy:
$$|\sin(\alpha_1 - \alpha_3)| = |\sin(\alpha_1 - \alpha_2 + \alpha_2 - \alpha_3)| \le |\sin(\alpha_1 - \alpha_2)| + |\sin(\alpha_2 - \alpha_3)|.$$

**Minh họa hình học:** Trên vòng tròn đường kính $OH = 1$, tại $H$ dựng tiếp tuyến $Ht$ và lấy $H$ làm gốc, chiều dương là chiều từ dưới lên (xem Hình 1). Trên $Ht$ lấy các điểm $A, B, C$ sao cho $\overline{HA} = a = \tan\alpha_1$, $\overline{HB} = b = \tan\alpha_2$, $\overline{HC} = c = \tan\alpha_3$. Các đường thẳng $OA, OB, OC$ cắt vòng tròn lần lượt tại $M, N, P$. Theo định lí hàm số sin ta có:
$$MP = |\sin(\alpha_1 - \alpha_3)|, \qquad MN = |\sin(\alpha_1 - \alpha_2)|, \qquad NP = |\sin(\alpha_2 - \alpha_3)|.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/232/figures/fig-03-luong-giac-h1.svg' | relative_url }}" alt="Hình 1 — Minh họa hình học bất đẳng thức tam giác cho hàm khoảng cách ρ(x,y)">
  <figcaption>Hình 1</figcaption>
</figure>

Rõ ràng ta có $MP \le MN + NP$. Bất đẳng thức thành đẳng thức khi $N$ trùng với $M$, hoặc $N$ trùng với $P$, tức $b = a$ hoặc $b = c$ ở $(6)$.

### Ví dụ 7

*Chứng minh rằng với mọi số $a, b, c, x, y, z$ ta có:*
$$ax + by + cz + \sqrt{(a^2 + b^2 + c^2)(x^2 + y^2 + z^2)} \ge \frac{2}{3}(a + b + c)(x + y + z).$$

**Giải.** Quan sát các biểu thức trên ta nghĩ ngay đến tích vô hướng. Xét các vectơ $\vec{u}(a, b, c)$, $\vec{v}(x, y, z)$, $\vec{w}(1, 1, 1)$ thì $|\vec{u}| = \sqrt{a^2 + b^2 + c^2}$, $|\vec{v}| = \sqrt{x^2 + y^2 + z^2}$, $|\vec{w}| = \sqrt{3}$. Do đó chia $2$ vế của bất đẳng thức trên cho $|\vec{u}| \cdot |\vec{v}|$ ta được:
$$\frac{\vec{u}\cdot\vec{v}}{|\vec{u}|\,|\vec{v}|} + 1 \ge 2 \cdot \frac{\vec{u}\cdot\vec{w}}{|\vec{u}|\,|\vec{w}|} \cdot \frac{\vec{v}\cdot\vec{w}}{|\vec{v}|\,|\vec{w}|}.$$

Gọi $\alpha$ là góc làm bởi $\vec{u}$ và $\vec{v}$; $\beta = (\vec{u}, \vec{w})$, $\gamma = (\vec{v}, \vec{w})$, ta phải chứng minh:
$$\cos\alpha + 1 \ge 2\cos\beta\cos\gamma.$$

Từ một điểm $O$ bất kì kẻ các vectơ $\vec{u}, \vec{v}, \vec{w}$ làm thành một góc tam diện có các góc $\alpha, \beta, \gamma$ (xem Hình 2).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/232/figures/fig-04-luong-giac-h2.svg' | relative_url }}" alt="Hình 2 — Góc tam diện tạo bởi ba vectơ u(a,b,c), v(x,y,z), w(1,1,1)">
  <figcaption>Hình 2</figcaption>
</figure>

Ta có $\alpha \le \beta + \gamma$, do đó $\cos\alpha \ge \cos(\beta + \gamma)$ và:
$$\cos\alpha + 1 \ge \cos(\beta + \gamma) + \cos(\beta - \gamma) = 2\cos\beta\cos\gamma.$$

Bất đẳng thức thành đẳng thức khi và chỉ khi $\beta = \gamma$ và $\alpha = 2\gamma$. Hai đường thẳng mang $\vec{u}$ và $\vec{v}$ đối xứng nhau qua đường thẳng có phương trình $x = y = z$ (tức đường thẳng mang vectơ $\vec{w}$).

---

### Bài tập thử nghiệm

Qua các ví dụ trên rõ ràng ta thấy "sự hiệu quả" của phương pháp lượng giác. Sau đây là những bài tập để thử nghiệm:

1. Chứng minh rằng từ bốn số cho trước luôn có thể chọn ra hai số $x, y$ sao cho:
$$0 \le \frac{x - y}{1 + xy} \le 1.$$
*(Đề số 12 câu $\text{II}_2$, Bộ đề thi Tuyển sinh vào đại học)*

2. Giải phương trình:
$$x^2 + a^2 = y^2 + b^2 = (x - b)^2 + (y - a)^2.$$
*(Đề số 111 câu $\text{III}_2$, Bộ đề thi Tuyển sinh vào đại học)*

3. Tìm giá trị lớn nhất và nhỏ nhất của:
$$A = \frac{(x + y)(1 - xy)}{(1 + x^2)(1 + y^2)}.$$

4. Giải bất phương trình:
$$\frac{1}{x} + \frac{1}{\sqrt{1 - x^2}} \ge \frac{35}{12}.$$

5. Cho hệ:
$$\begin{cases}
x^2 + y^2 = 4 \\
z^2 + v^2 = 9 \\
xv + yz \ge 6.
\end{cases}$$
Tìm $x, y, z, v$ để $xz$ có giá trị lớn nhất.
