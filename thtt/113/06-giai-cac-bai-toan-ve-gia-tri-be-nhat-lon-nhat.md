---
layout: thtt_article
title: "Giải các bài toán về giá trị bé nhất, lớn nhất (trong đại số và lượng giác)"
slug: "06-giai-cac-bai-toan-ve-gia-tri-be-nhat-lon-nhat"
section: "Tìm hiểu sâu thêm toán học phổ thông"
author: "Nguyễn Đức Thuần"
issue: 113
month: "3–4"
year: 1980
magazine_pages: "12–16"
lang: vi
permalink: /thtt/113/06-giai-cac-bai-toan-ve-gia-tri-be-nhat-lon-nhat/
---

Có một phương pháp để giải các bài toán về giá trị bé nhất, lớn nhất là phương pháp đạo hàm. Dùng phương pháp đạo hàm thì ta tìm được giá trị cực tiểu và giá trị cực đại của hàm số. Giá trị cực tiểu bé nhất so với tất cả các giá trị cực tiểu của hàm số trong một khoảng nào đó được gọi là *giá trị bé nhất* của hàm số trong khoảng đó. Giá trị cực đại lớn nhất so với tất cả các giá trị cực đại của hàm số trong một khoảng nào đó, được gọi là *giá trị lớn nhất* của hàm số trong khoảng đó. Vì vậy, dùng phương pháp đạo hàm, sau khi tìm được cực trị của hàm số, còn phải chứng minh nó hoặc là giá trị lớn nhất hoặc là giá trị bé nhất trong một khoảng xác định nào đó.

Sau đây là một vài phương pháp không dùng đạo hàm để tìm giá trị bé nhất hoặc giá trị lớn nhất của hàm số:

1. Phương pháp dựa vào lũy thừa bậc chẵn.
2. Phương pháp dựa vào tam thức bậc hai hoặc miền giá trị của hàm số.
3. Phương pháp dựa vào bất đẳng thức.
4. Phương pháp dựa vào hàm số lồi, hàm số lõm.
5. Phương pháp lượng giác.

Nhưng, ta không nên quá nhấn mạnh về phương pháp này hay phương pháp khác. Vấn đề cơ bản là giải được các bài toán về giá trị bé nhất, lớn nhất. Có khi, người ta còn kết hợp với phương pháp đồ thị để tìm giá trị bé nhất, lớn nhất của hàm số (xem ví dụ 9 trong bài này). Dưới đây, trình bày các ví dụ với lời giải tóm tắt để minh họa cho các phương pháp đã nêu trên.

### I. Phương pháp dựa vào lũy thừa bậc chẵn

**Ví dụ 1.** *Tìm giá trị bé nhất và giá trị lớn nhất của $S = x^6 + y^6$ biết rằng $x^2 + y^2 = 1$.*

**Giải.** Vì $x^2 + y^2 = 1$ nên $y^2 = 1 - x^2$. Do đó $S = x^6 + (1 - x^2)^3$. Suy ra:

$$S = 3\left(x^2 - \frac{1}{2}\right)^2 + \frac{1}{4}.$$

Vì $\left(x^2 - \frac{1}{2}\right)^2 \ge 0$ nên $S_{\min} = \frac{1}{4}$ tại $x = \pm\frac{\sqrt{2}}{2}$.

Mặt khác, vì $1 - x^2 \ge 0$ nên $(x + 1)(x - 1) \le 0$. Suy ra, ta có $-1 \le x \le 1$. Do đó khi $x = \pm 1$ hoặc $x = 0$ thì có $S_{\max} = 3\left(\frac{1}{2}\right)^2 + \frac{1}{4} = 1$.

**Ví dụ 2.** *Tìm giá trị bé nhất của $S = 2x^2 + 2xy + y^2 - 2x + 2y + 2$.*

**Giải.** Vì $S = (x + y + 1)^2 + (x - 2)^2 - 3$ nên $S$ có giá trị bé nhất khi $x - 2 = 0$ và $x + y + 1 = 0$. Suy ra $x = 2, y = -3$. Do đó, ta có $S_{\min} = -3$.

### II. Phương pháp dựa vào tam thức bậc hai hoặc miền giá trị hàm số

**Ví dụ 3.** *Tìm giá trị lớn nhất và giá trị bé nhất của $u = x^2 + y^2$ với điều kiện*

$$(x^2 - y^2 + 1)^2 + 4x^2 y^2 - x^2 - y^2 = 0. \tag{1}$$

**Giải.** Ta biến đổi (1):

$$(x^2 + y^2)^2 - 3(x^2 + y^2) + 1 = -4x^2.$$

Do đó $u^2 - 3u + 1 \le 0$. Suy ra

$$\frac{3 - \sqrt{5}}{2} \le u \le \frac{3 + \sqrt{5}}{2}.$$

Vậy $u_{\max} = \frac{3 + \sqrt{5}}{2}$; $u_{\min} = \frac{3 - \sqrt{5}}{2}$.

**Ví dụ 4.** *Nếu $x$ nhận giá trị thực bất kỳ tìm giá trị lớn nhất và nhỏ nhất của*

$$u = \frac{3x - 2}{4x - x^2 - 6}. \tag{1}$$

**Giải.** Vì $4x - x^2 - 6$ có biệt số âm nên (1) tương đương với:

$$ux^2 + (3 - 4u)x + 6u - 2 = 0.$$

Đây là phương trình bậc hai đối với $x$. Để $x$ nhận giá trị thực bất kỳ thì điều kiện cần và đủ là:

$$\Delta = (3 - 4u)^2 - 4u(6u - 2) \ge 0.$$

Suy ra $8u^2 + 16u - 9 \le 0$. Do đó

$$-1 - \frac{\sqrt{34}}{4} \le u \le -1 + \frac{\sqrt{34}}{4}.$$

**Ví dụ 5.** *Tìm giá trị lớn nhất và giá trị bé nhất của hàm số $y = 3\sin x + \cos 2x$.*

**Giải.** Ta có

$$y = -2\sin^2 x + 3\sin x + 1 = -2\left[\left(\sin x - \frac{3}{4}\right)^2 - \frac{17}{16}\right].$$

Do đó $y$ lớn nhất khi $\left(\sin x - \frac{3}{4}\right)^2$ nhỏ nhất, tức là khi $\sin x = \frac{3}{4}$:

$$y_{\max} = -2\left(0 - \frac{17}{16}\right) = \frac{17}{8}.$$

Mặt khác $\left(\sin x - \frac{3}{4}\right)^2$ nhận giá trị lớn nhất khi $\sin x = -1$. Lúc đó $y$ nhận giá trị bé nhất:

$$y_{\min} = -2\left[\left(-1 - \frac{3}{4}\right)^2 - \frac{17}{16}\right] = -4.$$

### III. Phương pháp dựa vào bất đẳng thức

**Ví dụ 6.** *Biết rằng $x + y + z = 1$ và $x, y, z > 0$, tìm giá trị lớn nhất của $S = xyz(x + y)(y + z)(z + x)$.*

**Giải.** Ta biến đổi: $S = z(x + y) \cdot x(y + z) \cdot y(z + x)$.

Vận dụng bất đẳng thức Côsi với hai số dương $z$ và $(x + y)$, ta có:

$$z + (x + y) \ge 2\sqrt{z(x + y)}. \tag{1}$$

Tương tự:

$$x + (y + z) \ge 2\sqrt{x(y + z)}, \tag{2}$$

$$y + (z + x) \ge 2\sqrt{y(z + x)}. \tag{3}$$

Nhân vế với vế (1), (2) và (3) ta có:

$$1 \ge 8\sqrt{xyz(x + y)(y + z)(z + x)}.$$

Do đó: $S = xyz(x + y)(y + z)(z + x) \le \frac{1}{64}$. Vậy $S_{\max} = \frac{1}{64}$.

**Ví dụ 7.** *Với $n$ là số tự nhiên, tìm giá trị bé nhất của:*

$$S = \left(\frac{1 + \sin^2 x}{\sin^2 x}\right)^n + \left(\frac{1 + \cos^2 x}{\cos^2 x}\right)^n.$$

**Giải.** Hai số hạng của $S$ đều dương, áp dụng bất đẳng thức Côsi, ta có:

$$S \ge 2\sqrt{\left(\frac{1 + \sin^2 x}{\sin^2 x}\right)^n \left(\frac{1 + \cos^2 x}{\cos^2 x}\right)^n} \implies S \ge 2\sqrt{\left(\frac{8}{\sin^2 2x} + 1\right)^n}.$$

Khi $\sin^2 2x = 1$, suy ra $x = \frac{\pi}{4} + \frac{k\pi}{2}$ thì $S$ nhận giá trị bé nhất

$$S = 2\sqrt{9^n} = 2 \cdot 3^n.$$

**Ví dụ 8.** *Tìm giá trị lớn nhất của hàm số $y = \frac{3\sin^2 x(1 - 4\sin^2 x)}{\cos^4 x}$ ($0 < x < \frac{\pi}{6}$).*

**Giải.** Ta biến đổi:

$$y = \frac{3\sin^2 x}{\cos^2 x} \cdot \frac{1 - 4\sin^2 x}{\cos^2 x}.$$

Với $0 < x < \frac{\pi}{6}$ thì $1 - 4\sin^2 x > 0$. Do đó hai nhân tử trong biểu thức $y$ đều dương. Hơn nữa, dễ thấy rằng tổng của chúng bằng $1$. Do đó, tích của chúng, tức $y$, có giá trị lớn nhất khi chúng bằng nhau. Suy ra $3\sin^2 x = 1 - 4\sin^2 x$, rút được $\sin^2 x = \frac{1}{7}$ và $\cos^2 x = \frac{6}{7} \Rightarrow \cos^4 x = \frac{36}{49}$. Thay vào biểu thức của $y$, ta có $y_{\max} = \frac{1}{4}$.

**Ví dụ 9.** *Với giá trị nào của $x$ thì hàm số sau đây có giá trị bé nhất:*

$$z = \lg^2 x + \frac{1}{\lg^2 x + 2}.$$

**Giải.** Đầu tiên, ta thấy rằng $x$ phải là số dương, vì nếu không thì không có lôgarit. Đặt $\lg^2 x + 2 = y$, do đó $y \ge 2$. Ta có $z = y + \frac{1}{y} - 2$. Áp dụng bất đẳng thức Côsi với hai số dương $y$ và $\frac{1}{y}$, ta viết được $y + \frac{1}{y} \ge 2\sqrt{y \cdot \frac{1}{y}}$. Do đó:

$$y + \frac{1}{y} - 2 \ge 2\sqrt{y \cdot \frac{1}{y}} - 2 = 0.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/113/figures/fig-06-vd9.svg' | relative_url }}" alt="Đồ thị hàm số z = y + 1/y - 2 minh họa Ví dụ 9">
  <figcaption>Đồ thị hàm số $z = y + \frac{1}{y} - 2$ (Ví dụ 9)</figcaption>
</figure>

Dấu bằng xảy ra khi $y = \frac{1}{y} \Rightarrow y = \pm 1$. Cả hai giá trị này đều không thỏa mãn điều kiện $y \ge 2$. Nếu vẽ đồ thị hàm số $z = y + \frac{1}{y} - 2$, ta thấy rằng với $y \ge 2$ thì $z$ đạt giá trị bé nhất khi $y = 2$. Tuy nhiên, với đồ thị ta coi như còn ở mức độ trực giác. Ta phải chứng minh rằng $z$ là hàm số tăng với $y \ge 2$. Muốn thế, ta chứng minh rằng, nếu $2 \le a < b$ thì $a + \frac{1}{a} < b + \frac{1}{b}$. Thực vậy, dễ dàng suy ra $(b - a)\left(1 - \frac{1}{ab}\right) > 0$. Vì $b > a$ và $ab > 1$ nên điều ta vừa viết là luôn luôn có. Như vậy, hàm số $z = y + \frac{1}{y} - 2$ đạt giá trị bé nhất với $y = 2$, có nghĩa là:

$$z_{\min} = 2 + \frac{1}{2} - 2 = \frac{1}{2}.$$

Ta có $\lg^2 x + 2 = y = 2$, suy ra $\lg^2 x = 0 \Rightarrow x = 1$.

### IV. Phương pháp dựa vào tính chất hàm lồi, lõm

**Định nghĩa 1.** Hàm số $y = f(x)$ xác định trong khoảng $(a, b)$ được gọi là *hàm lồi* trong khoảng đó, nếu đối với $x_1, x_2$ bất kỳ thuộc $(a, b)$, ta có:

$$f(x_1) + f(x_2) \le 2 f\!\left(\frac{x_1 + x_2}{2}\right).$$

Suy ra:

$$f(x_1) + f(x_2) + \dots + f(x_n) \le n \cdot f\!\left(\frac{x_1 + x_2 + \dots + x_n}{n}\right).$$

**Định nghĩa 2.** Hàm số $y = f(x)$ xác định trong khoảng $(a, b)$ được gọi là *hàm lõm* trong khoảng đó, nếu như $x_1, x_2$ bất kỳ thuộc $(a, b)$, ta có:

$$f(x_1) + f(x_2) \ge 2 f\!\left(\frac{x_1 + x_2}{2}\right).$$

Suy ra:

$$f(x_1) + f(x_2) + \dots + f(x_n) \ge n \cdot f\!\left(\frac{x_1 + x_2 + \dots + x_n}{n}\right).$$

*(Chú thích thuật ngữ: theo quy ước trong sách giáo khoa Việt Nam thời kỳ này, hàm lồi ứng với $f'' \le 0$ và hàm lõm ứng với $f'' \ge 0$.)*

**Ví dụ 10.** *Tìm giá trị lớn nhất của $S = \sin A + \sin B + \sin C$, biết rằng $A, B, C$ là $3$ góc của một tam giác.*

**Giải.** Hàm số $y = \sin x$ trong khoảng $0 < x < \pi$ dễ dàng chứng minh được là hàm số lồi. Do đó ta có:

$$\sin A + \sin B + \sin C \le 3\sin\frac{A + B + C}{3} = \frac{3\sqrt{3}}{2}.$$

Vậy $S_{\max} = \frac{3\sqrt{3}}{2}$ khi $A = B = C = \frac{\pi}{3}$.

**Ví dụ 11.** *$A, B, C$ là $3$ góc của một tam giác, tìm giá trị bé nhất của*

$$S = \frac{1}{\sin^2(A/2)} + \frac{1}{\sin^2(B/2)} + \frac{1}{\sin^2(C/2)}.$$

**Giải.** Vì $x_1$ và $x_2$ thuộc khoảng $0 < x < \pi$ nên $\sin x_1$ và $\sin x_2$ đều dương. Áp dụng bất đẳng thức Côsi, với hai số dương $\frac{1}{\sin x_1}$ và $\frac{1}{\sin x_2}$, ta có:

$$\frac{1}{\sin x_1} + \frac{1}{\sin x_2} \ge \frac{2}{\sqrt{\sin x_1 \cdot \sin x_2}}.$$

Lại áp dụng bất đẳng thức Côsi cho hai số dương $\sin x_1$ và $\sin x_2$, ta có:

$$\sqrt{\sin x_1 \cdot \sin x_2} \le \frac{\sin x_1 + \sin x_2}{2}$$

do đó:

$$\frac{1}{\sin x_1 \cdot \sin x_2} \ge \frac{4}{(\sin x_1 + \sin x_2)^2}.$$

Mặt khác, trong khoảng $0 < x < \pi$, $y = \sin x$ là hàm số lồi, nên

$$\sin x_1 + \sin x_2 \le 2\sin\frac{x_1 + x_2}{2}.$$

Do đó:

$$\frac{4}{\sin x_1 + \sin x_2} \ge \frac{2}{\sin\frac{x_1 + x_2}{2}} \implies \frac{1}{\sin x_1} + \frac{1}{\sin x_2} \ge \frac{2}{\sin\frac{x_1 + x_2}{2}}. \tag{1}$$

Từ định nghĩa của bất đẳng thức, ta dễ dàng chứng minh được $a^2 + b^2 \ge (a + b)^2 / 2$. Áp dụng bất đẳng thức này, ta có:

$$\frac{1}{\sin^2 x_1} + \frac{1}{\sin^2 x_2} \ge \frac{\left(\frac{1}{\sin x_1} + \frac{1}{\sin x_2}\right)^2}{2}.$$

Vì hai vế của (1) đều dương, nên:

$$\left(\frac{1}{\sin x_1} + \frac{1}{\sin x_2}\right)^2 \ge \frac{4}{\sin^2\frac{x_1 + x_2}{2}}.$$

Vậy:

$$\frac{1}{\sin^2 x_1} + \frac{1}{\sin^2 x_2} \ge \frac{2}{\sin^2\frac{x_1 + x_2}{2}}.$$

Điều này chứng tỏ rằng hàm số $f(x) = \frac{1}{\sin^2 x}$ là hàm số lõm trong khoảng $0 < x < \pi$.

Vì thế, ta có:

$$S \ge \frac{3}{\sin^2\frac{A + B + C}{6}} = 12.$$

Do đó $S_{\min} = 12$ (khi đó $A = B = C = \frac{\pi}{3}$).

*Chú ý:* Nếu không dùng định nghĩa hàm số lồi, lõm, ta giải như sau. Trước hết, ta chứng minh rằng:

$$\sin\frac{A}{2}\sin\frac{B}{2}\sin\frac{C}{2} \le \frac{1}{8} \quad (A, B, C \text{ là ba góc của một tam giác}).$$

Gọi vế trái của bất đẳng thức cần chứng minh là $t$. Như thế, ta có:

$$t = \frac{1}{2}\left(\cos\frac{A - B}{2} - \cos\frac{A + B}{2}\right)\cos\frac{A + B}{2}.$$

Đặt $\cos\frac{A + B}{2} = x$. Sau khi biến đổi, ta có:

$$\begin{aligned}
t &= -\frac{1}{2}\left(x^2 - 2x \cdot \frac{1}{2}\cos\frac{A - B}{2} + \frac{1}{4}\cos^2\frac{A - B}{2}\right) + \frac{1}{8}\cos^2\frac{A - B}{2} \\
&= \frac{1}{8}\cos^2\frac{A - B}{2} - \frac{1}{2}\left(x - \frac{1}{2}\cos\frac{A - B}{2}\right)^2.
\end{aligned}$$

Do đó: $t \le \frac{1}{8}\cos^2\frac{A - B}{2} \le \frac{1}{8}$.

Như vậy: $\left(\sin\frac{A}{2}\sin\frac{B}{2}\sin\frac{C}{2}\right)^2 \le \left(\frac{1}{8}\right)^2$. Suy ra

$$\frac{1}{\sin^2\frac{A}{2}\sin^2\frac{B}{2}\sin^2\frac{C}{2}} \ge 64.$$

Áp dụng bất đẳng thức Côsi với ba số dương, ta có:

$$S \ge 3\sqrt[3]{\frac{1}{\sin^2\frac{A}{2}\sin^2\frac{B}{2}\sin^2\frac{C}{2}}} \ge 3\sqrt[3]{64} = 12.$$

Vậy $S_{\min} = 12$.

### V. Phương pháp lượng giác

**Ví dụ 12.** *Tìm giá trị bé nhất và giá trị lớn nhất của $S = x + y$ biết rằng $x^2 + y^2 = 1$.*

**Giải.** Vì $x$ và $y$ thỏa mãn điều kiện $x^2 + y^2 = 1$ nên có thể tìm được góc $\alpha$ sao cho $x = \cos\alpha$, $y = \sin\alpha$. Nếu thế, ta có:

$$x + y = \cos\alpha + \sin\alpha = \sqrt{2}\sin\!\left(\alpha + \frac{\pi}{4}\right),$$

mà $-1 \le \sin\!\left(\alpha + \frac{\pi}{4}\right) \le 1$, nên: $-\sqrt{2} \le \sqrt{2}\sin\!\left(\alpha + \frac{\pi}{4}\right) \le \sqrt{2}$ với mọi $\alpha$. Như vậy, ta kết luận được $S_{\min} = -\sqrt{2}$; $S_{\max} = \sqrt{2}$.

*Chú ý:* Ta có thể giải bằng phương pháp lượng giác ví dụ 1 của bài này.

**Ví dụ 13.** *Tìm giá trị bé nhất và giá trị lớn nhất của hàm số $y = \frac{x}{x^2 + 1}$ với $-1 \le x \le 1$.*

**Giải.** Ta đặt $x = \operatorname{tg} t$, $-\frac{\pi}{4} \le t \le \frac{\pi}{4}$. Như thế, ta có:

$$y = \frac{\operatorname{tg} t}{\operatorname{tg}^2 t + 1} = \operatorname{tg} t \cdot \cos^2 t = \sin t \cos t = \frac{\sin 2t}{2}.$$

Từ đó $y_{\min} = -\frac{1}{2}$ khi $\sin 2t = -1$, tức $\frac{2\operatorname{tg} t}{\operatorname{tg}^2 t + 1} = -1 \iff (\operatorname{tg} t + 1)^2 = 0 \Rightarrow x = -1$. Và $y_{\max} = \frac{1}{2}$ khi $\sin 2t = 1$ và suy ra khi ấy $x = 1$.

### Bài tập tự luyện

Các bạn hãy giải các bài tập sau:

1. Tìm giá trị bé nhất, lớn nhất của các hàm số sau đây:
   - a) $y = x^4 - 4x^2 + 5$.
   - b) $y = \cos^4 x + \sin^4 x$.
   - c) $y = \cos^6 x + \sin^6 x$.
   - d) $y = x\sqrt{1 - 4x^2}$.

2. Hãy tìm giá trị bé nhất, lớn nhất của các biểu thức sau đây:
   - a) $S = x^2 - y^2$ với điều kiện $x^4 + y^4 - x^2 y^2 - 4x^2 + 4y^2 + 3 = 0$.
   - b) $S = x + y + 1$ với điều kiện $x^2 + 2xy + 7(x + y) + 10 + 2y^2 = 0$.
   - c) $S = \sin x + \cos x$ với điều kiện $4\sin x \cos x + \sin^2 x - 3(\sin x + \cos x) + 3 = 0$.
   - d) $S = 4 / \sqrt{x^2 + 3x + 5}$.
   - e) $S = (-2x + 3) / (x^2 + 6x + 10)$.
   - f) $S = (2x - 1) / (2x - x^2 - 4)$.
   - g) $S = (x^2 + 2x + 3) / (x^2 + 2x + 2)$.

3. Tìm giá trị bé nhất, lớn nhất của các hàm số sau đây:
   - a) $y = \log_2^4 x + 12\log_2^2 x \cdot \log_2(8/x)$ với $1 \le x \le 64$.
   - b) $y = (x - 1)(x - 2)(x - 5)(x - 6) + 9$.
   - c) $y = (x - 1)(x - 2)(x - 3)(x - 4)$.
   - d) $y = \frac{1}{\cos^4 x} - \operatorname{tg}^4 x$.
   - e) $y = 3\sin^2 x + 4\sin x \cos x - 5\cos^2 x + 2$.
   - f) $y = \frac{3}{\sin^4 x} - 2\operatorname{ctg}^4 x$.

4. Tìm giá trị bé nhất, lớn nhất của các hàm số sau đây:
   - a) $y = (\sin x + \cos x)^3 + \frac{1}{\sin^2 x \cdot \cos^2 x}$.
   - b) $y = \frac{1}{\cos^4 x} + \frac{1}{\sin^4 x} + \sin^4 x + \cos^4 x$.
   - c) $y = 2x + \frac{25}{8(x + 1)}$.
   - d) $y = 3^{x-1} + 3^{-x+1}$.
   - e) $y = \sin^2 x + \frac{1}{\sin^2 x + 2}$.
   - f) $y = \cos^2 x + \frac{1}{\cos^2 x + 2}$.
   - g) $y = \frac{2 \cdot 5^{\lg x}}{x^{2\lg 5} + 1}$.
   - h) $y = \frac{1 + x^4}{(1 + x^2)^2}$.
   - i) $y = \frac{(x + 1)^2}{x^2 + 1}$.
   - k) $y = \sqrt{1 - x} + \sqrt{1 + x}$.

5. Tìm giá trị bé nhất, lớn nhất của các hàm số sau đây:
   - a) $y = \frac{1}{\sin(\pi/3 + x)} + \frac{1}{\sin(\pi/3 - x)}$ với $0 \le x < \frac{\pi}{3}$.
   - b) $y = \frac{(a + x)(b + x)}{cx}$.
   - c) $y = \sin^3 x + 2\sqrt{2} - \sin^2 x - 2$.
   - d) $y = \cos A + \cos B + \cos C$ (biết rằng $A, B, C$ là các góc nhọn trong tam giác).
   - e) $y = \frac{1}{\sin(A/2)} + \frac{1}{\sin(B/2)} + \frac{1}{\sin(C/2)}$ (biết $A, B, C$ là các góc trong tam giác).
