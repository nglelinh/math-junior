---
layout: thtt_article
title: "Giải phương trình bậc bốn x⁴ + ax³ + bx² + cx + d = 0"
slug: "06-giai-phuong-trinh-bac-bon"
section: "Tìm hiểu sâu thêm toán học phổ thông"
author: "Quốc Trinh"
issue: 111
month: "11–12"
year: 1979
magazine_pages: "13–16"
lang: vi
permalink: /thtt/111/06-giai-phuong-trinh-bac-bon/
---

Trong chương trình đại số hiện nay ở trường phổ thông các bạn chỉ học một loại phương trình bậc bốn đặc biệt. Đó là phương trình trùng phương.

Sau đây xin giới thiệu với các bạn vài cách giải phương trình bậc bốn dạng:

$$x^4 + ax^3 + bx^2 + cx + d = 0,$$

trong đó $a, b, c, d$ là các số thực khác không.

### §1. Biến đổi hợp lý và sáng tạo

Với các phương trình bậc bốn, trong một số trường hợp cụ thể, nếu bạn có *cách nhìn sáng tạo*, biết biến đổi hợp lý và sáng tạo, bạn có thể giải được chúng không khó khăn gì.

**Ví dụ 1.** *Giải phương trình:*

$$(x^2 - a)^2 - 6x^2 + 4x + 2a = 0 \qquad (1)$$

Phương trình (1) được viết thành:

$$\begin{aligned}
x^4 - 2ax^2 + a^2 - 6x^2 + 4x + 2a &= 0 \\
\text{hay} \quad x^4 - (2a + 6)x^2 + 4x + a^2 + 2a &= 0 \qquad (2)
\end{aligned}$$

Phương trình (2) là phương trình bậc bốn đối với $x$ mà bạn không được học cách giải.

Nhưng ta lại có thể viết phương trình (1) dưới dạng:

$$a^2 - 2(x^2 - 1)a + x^4 - 6x^2 + 4x = 0 \qquad (3)$$

và *xem (3) là phương trình bậc hai đối với $a$.*

Với cách nhìn này, *ta tìm được $a$ theo $x$:*

$$\begin{aligned}
a_{1,2} &= x^2 - 1 \pm \sqrt{x^4 - 2x^2 + 1 - x^4 + 6x^2 - 4x} \\
&= x^2 - 1 \pm \sqrt{4x^2 - 4x + 1} \\
&= x^2 - 1 \pm (2x - 1).
\end{aligned}$$

Giải các phương trình bậc hai đối với $x$:

$$\begin{aligned}
x^2 + 2x - a - 2 &= 0 && (4) \\
x^2 - 2x - a &= 0 && (5)
\end{aligned}$$

ta tìm được các nghiệm của (1) theo $a$.

- Điều kiện để (4) có nghiệm là $3 + a \ge 0$ và các nghiệm của (4) là $x_{1,2} = -1 \pm \sqrt{3 + a}$.
- Điều kiện để (5) có nghiệm là $1 + a \ge 0$ và các nghiệm của (5) là $x_{3,4} = 1 \pm \sqrt{1 + a}$.

*Tổng kết:*

| $a$ | $a < -3$ | $a = -3$ | $-3 < a < -1$ | $a = -1$ | $a > -1$ |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Phương trình (4)** | Vô nghiệm | $1$ nghiệm | $2$ nghiệm | $2$ nghiệm | $2$ nghiệm |
| **Phương trình (5)** | Vô nghiệm | Vô nghiệm | Vô nghiệm | $1$ nghiệm | $2$ nghiệm |
| **Phương trình (1)** | Vô nghiệm | $1$ nghiệm | $2$ nghiệm | $3$ nghiệm | $4$ nghiệm |

---

**Ví dụ 2.** *Giải phương trình:*

$$x^4 - x^3 - 5x^2 + 4x + 4 = 0 \qquad (1)$$

Phương trình (1) được viết dưới dạng:

$$\begin{aligned}
x^4 - x^3 - x^2 - (4x^2 - 4x - 4) &= 0 \\
x^2(x^2 - x - 1) - 4(x^2 - x - 1) &= 0 \\
(x^2 - 4)(x^2 - x - 1) &= 0.
\end{aligned}$$

Vậy (1) có $4$ nghiệm là:

$$x_1 = -2;\quad x_2 = 2;\quad x_3 = (1 - \sqrt{5})/2;\quad x_4 = (1 + \sqrt{5})/2.$$

---

**Ví dụ 3.** *Giải phương trình:*

$$32x^4 - 48x^3 - 10x^2 + 21x + 5 = 0 \qquad (1)$$

Ta viết (1) dưới dạng:

$$2(16x^4 - 24x^3 + 9x^2) - 7(4x^2 - 3x) + 5 = 0$$

và đặt $y = 4x^2 - 3x$ thì (1) được biến đổi thành:

$$2y^2 - 7y + 5 = 0.$$

Từ đó $y_1 = 1$ và $y_2 = 5/2$.

Giải tiếp các phương trình bậc hai đối với $x$ sau đây (sau khi thay $y_1 = 1$ và $y_2 = 5/2$ vào $y = 4x^2 - 3x$):

$$4x^2 - 3x - 1 = 0 \qquad \text{và} \qquad 8x^2 - 6x - 5 = 0,$$

ta sẽ được các nghiệm của (1).

---

**Ví dụ 4.** *Giải phương trình:*

$$2x^4 + 3x^3 - 16x^2 + 3x + 2 = 0 \qquad (1)$$

Đây là phương trình bậc bốn (và là *phương trình đối xứng* vì các hệ số của những số hạng cách đều các số hạng đầu và cuối bằng nhau).

Với phương trình này ta giải như sau:

Chia hai vế của phương trình cho $x^2$ (khác không) thì (1) tương đương với:

$$2x^2 + 3x - 16 + \frac{3}{x} + \frac{2}{x^2} = 0$$

hay:

$$2\left(x^2 + \frac{1}{x^2}\right) + 3\left(x + \frac{1}{x}\right) - 16 = 0.$$

Đặt $x + 1/x = y$ thì $(x + 1/x)^2 = y^2$ hay $x^2 + 1/x^2 = y^2 - 2$.

Phương trình (1) được biến đổi thành:

$$2(y^2 - 2) + 3y - 16 = 0 \quad \text{hay} \quad 2y^2 + 3y - 20 = 0.$$

Phương trình này có nghiệm là $y_1 = -4$, $y_2 = 5/2$.

Vì vậy $x + 1/x = -4$ và $x + 1/x = 5/2$, tức là $x^2 + 4x + 1 = 0$ và $2x^2 - 5x + 2 = 0$.

Từ đó ta tìm được các nghiệm của (1) là:

$$x_{1,2} = -2 \pm \sqrt{3},\qquad x_3 = 1/2,\qquad x_4 = 2.$$

Như vậy, với các ví dụ 2, 3 và 4 ta giải được phương trình bậc bốn nhờ biết biến đổi sáng tạo vế trái của phương trình để dẫn tới việc giải các phương trình tích và phương trình quen thuộc.

---

### §2. Phương pháp hệ số bất định

Có thể giải phương trình bậc bốn nói trên bằng cách phân tích vế trái của phương trình thành các nhân tử *bằng phương pháp hệ số bất định*.

**Ví dụ 5.** *Giải phương trình:*

$$x^4 - 4x^3 - 10x^2 + 37x - 14 = 0 \qquad (1)$$

Ta thử phân tích vế trái của phương trình ra hai nhân tử bậc hai $x^2 + px + q$ và $x^2 + rx + s$, trong đó $p, q, r, s$ là các hệ số nguyên chưa xác định.

Ta có:

$$x^4 - 4x^3 - 10x^2 + 37x - 14 = (x^2 + px + q)(x^2 + rx + s) \qquad (2)$$

Đồng nhất các hệ số của những số hạng cùng bậc ở hai vế của đồng nhất thức ta có hệ phương trình sau:

$$\begin{cases}
p + r = -4 \\
s + q + pr = -10 \\
ps + qr = 37 \\
qs = -14
\end{cases}$$

Nhờ phương trình cuối cùng của hệ ta đoán nhận các giá trị nguyên tương ứng có thể lấy được của $q$ và $s$ như sau:

| $q$ | $1$ | $2$ | $7$ | $14$ | $-1$ | $-2$ | $-7$ | $-14$ |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| $s$ | $-14$ | $-7$ | $-2$ | $-1$ | $14$ | $7$ | $2$ | $1$ |

Thử lần lượt các giá trị trên của $q$ và $s$, với $q = 2, s = -7$ phương trình thứ hai và thứ ba của hệ trên cho ta hệ phương trình mới:

$$\begin{cases} pr = -5 \\ -7p + 2r = 37 \end{cases}$$

mà khử $p$ đi thì được:

$$2r^2 - 37r + 35 = 0.$$

Phương trình này cho nghiệm nguyên của $r$ là $1$. Nhờ thế ta suy ra $p = -5$.

Thay các giá trị $p, q, s, r$ vừa tìm được vào (2) thì có:

$$x^4 - 4x^3 - 10x^2 + 37x - 14 = (x^2 - 5x + 2)(x^2 + x - 7).$$

Phương trình (1) tương đương với:

$$(x^2 - 5x + 2)(x^2 + x - 7) = 0.$$

Giải phương trình tích này ta được các nghiệm sau của (1):

$$(5 \pm \sqrt{17})/2;\qquad (-1 \pm \sqrt{29})/2.$$

---

### §3. Công thức nghiệm phương trình bậc bốn

Sau đây ta sẽ tìm công thức nghiệm của phương trình bậc bốn:

$$f(x) = x^4 + ax^3 + bx^2 + cx + d = 0$$

trong đó $a, b, c, d$ là các số thực.

Dụng ý của ta là phân tích đa thức $x^4 + ax^3 + bx^2 + cx + d$ thành hai nhân tử bậc hai.

Dùng ẩn phụ $h$, ta biến đổi như sau:

$$\begin{aligned}
f(x) &= \left(x^2 + \frac{1}{2}ax + \frac{1}{2}h\right)^2 + bx^2 + cx + d - \frac{1}{4}a^2 x^2 - \frac{1}{4}h^2 - hx^2 - \frac{1}{2}ahx \\
f(x) &= \left(x^2 + \frac{1}{2}ax + \frac{1}{2}h\right)^2 - \left[\left(h + \frac{1}{4}a^2 - b\right)x^2 + \left(\frac{1}{2}ah - c\right)x + \left(\frac{1}{4}h^2 - d\right)\right] \qquad (2)
\end{aligned}$$

Tam thức trong dấu móc vuông có dạng $Ax^2 + Bx + C$.

$Ax^2 + Bx + C$ có thể viết dưới dạng $Ax^2 + Bx + C = (px + q)^2$ khi và chỉ khi $B^2 - 4AC = 0$.

Từ đó ta có khả năng tính được một nghiệm thực của phương trình có ẩn phụ $h$.

Thật vậy, từ $B^2 - 4AC = 0$ hay $4AC - B^2 = 0$, ta có:

$$4\left(h + \frac{1}{4}a^2 - b\right)\left(\frac{1}{4}h^2 - d\right) - \left(\frac{1}{2}ah - c\right)^2 = 0 \qquad (3)$$

Đây là phương trình bậc ba đối với $h$ nên luôn có ít nhất một nghiệm thực[^1].

Giả sử nghiệm đó là $h = t$.

Thế thì (2) được viết dưới dạng:

$$f(x) = \left(x^2 + \frac{1}{2}ax + \frac{1}{2}t\right)^2 - (px + q)^2 \qquad (4)$$

Vậy:

$$f(x) = \left(x^2 + \frac{1}{2}ax + \frac{1}{2}t + px + q\right)\left(x^2 + \frac{1}{2}ax + \frac{1}{2}t - px - q\right) = 0.$$

Từ đó:

$$x^2 + \left(\frac{1}{2}a + p\right)x + \frac{1}{2}t + q = 0$$

hoặc

$$x^2 + \left(\frac{1}{2}a - p\right)x + \frac{1}{2}t - q = 0.$$

Giải hai phương trình bậc hai này ta được tập hợp nghiệm của (1):

$$\begin{aligned}
x_{1,2} &= -\frac{1}{2}\left(\frac{1}{2}a + p\right) \pm \frac{1}{2}\sqrt{\left(\frac{1}{2}a + p\right)^2 - 4q - 2t} \\
x_{3,4} &= -\frac{1}{2}\left(\frac{1}{2}a - p\right) \pm \frac{1}{2}\sqrt{\left(\frac{1}{2}a - p\right)^2 + 4q - 2t}.
\end{aligned}$$

**Ví dụ 6.** *Giải phương trình:*

$$x^4 - x^3 - 7x^2 + x + 6 = 0.$$

Dựa vào công thức (3) ta xác định được $h$:

$$4\left(h + \frac{29}{4}\right)\left(\frac{1}{4}h^2 - 6\right) - \left(-\frac{1}{2}h - 1\right)^2 = 0$$

tức:

$$h^3 + 7h^2 - 25h - 175 = 0.$$

Ta tìm được một nghiệm thực $h$ của phương trình này là $h = 5$.

Dựa vào (3) và với $h = t = 5, a = -1, b = -7, c = 1, d = 6$ thì tính được:

$$p = 7/2,\qquad q = -1/2.$$

Phương trình đã cho sẽ được diễn đạt theo (4) là:

$$\left(x^2 - \frac{1}{2}x + \frac{5}{2}\right)^2 - \left(\frac{7}{2}x - \frac{1}{2}\right)^2 = 0.$$

Từ đó ta giải phương trình tích:

$$\left(x^2 - \frac{1}{2}x + \frac{5}{2} + \frac{7}{2}x - \frac{1}{2}\right)\left(x^2 - \frac{1}{2}x + \frac{5}{2} - \frac{7}{2}x + \frac{1}{2}\right) = 0$$

thì được tập hợp nghiệm của phương trình đã cho là:

$$\{-1;\; -2;\; 3;\; 1\}.$$

---

### §4. Giải phương trình bậc bốn bằng đồ thị

Ta lại còn có thể giải phương trình bậc bốn bằng *cách sử dụng đồ thị*.

Thật vậy, để giải phương trình bậc bốn:

$$x^4 + ax^3 + bx^2 + cx + d = 0 \qquad (1)$$

bằng đồ thị, ta hãy đặt $x^2 = y - mx$.

Phương trình (1) trở thành:

$$y^2 - 2mxy + m^2x^2 + axy - amx^2 + bx^2 + cx + d = 0.$$

Để khử được các số hạng có $xy$ trong phương trình này thì phải có:

$$-2m + a = 0 \quad \text{tức} \quad m = a/2.$$

Vậy nếu đặt $x^2 = y - mx$ mà $m = a/2$, tức $x^2 = y - (a/2)x$, thì (1) trở thành:

$$y^2 + (a^2/4)x^2 - (a^2/2)x^2 + bx^2 + cx + d = 0 \qquad (2)$$

Thay $x^2$ bởi $y - (a/2)x$ và biến đổi thì (2) trở thành:

$$x^2 + y^2 + (a/2 + a^3/8 - ab/2 + c)x + (b - a^2/4 - 1)y + d = 0.$$

Vậy phương trình (1) tương đương với hệ phương trình:

$$\begin{cases}
y = x^2 + (a/2)x & (3) \\
x^2 + y^2 + (a/2 + a^3/8 - ab/2 + c)x + (b - a^2/4 - 1)y + d = 0 & (4)
\end{cases}$$

Do đó hoành độ các giao điểm của parabol, đồ thị của (3) và của đường tròn, đồ thị của (4), là nghiệm của phương trình (1) đã cho.

Nếu ta đặt $my = x^2 + (a/2)x$ ($m \neq 0$) thì lúc ấy nghiệm của phương trình (1) lại là hoành độ các giao điểm của hai parabol:

$$y = (1/m)x^2 + (a/2m)x$$

và

$$x = \frac{m^2 y^2}{ab/2 - a^3/8 - c} + \frac{m(b - a^2/4)y}{ab/2 - a^3/8 - c} + \frac{d}{ab/2 - a^3/8 - c}.$$

---

Bạn hãy vận dụng các phương pháp trên giải các phương trình bậc bốn sau:

1. $x^4 + 4x^3 + 3x^2 + 2x - 1 = 0$,
2. $x^4 + 2x^3 + 5x^2 + 4x - 12 = 0$,
3. $6x^4 + 5x^3 - 38x^2 + 5x + 6 = 0$,
4. $x^4 + 5x^3 - 12x^2 + 5x + 1 = 0$,
5. $x^4 + 2x^3 - 2x^2 + 6x - 15 = 0$.

[^1]: Xem Quốc Trinh — *Giải phương trình bậc ba* — báo *Toán học và Tuổi trẻ* số 107.
