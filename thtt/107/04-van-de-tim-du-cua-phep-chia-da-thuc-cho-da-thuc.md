---
layout: thtt_article
title: "Vấn đề tìm dư của phép chia đa thức cho đa thức"
slug: "04-van-de-tim-du-cua-phep-chia-da-thuc-cho-da-thuc"
section: "Tìm hiểu sâu thêm toán học phổ thông"
author: "Đào Đình Hải"
issue: 107
month: "3–4"
year: 1979
magazine_pages: "5–6"
lang: vi
permalink: /thtt/107/04-van-de-tim-du-cua-phep-chia-da-thuc-cho-da-thuc/
---

Ở phổ thông, đã nhiều lần các bạn gặp bài toán chia đa thức cho đa thức. Bài toán là đơn giản nếu đa thức bị chia có bậc không lớn lắm. Nhưng nếu đa thức bị chia có bậc khá lớn thì bạn sẽ gặp không ít khó khăn. Bài báo này nhằm trao đổi với các bạn con đường khác, tiện lợi hơn trong những trường hợp như vậy.

Trước hết, các bạn hãy làm quen với định lý:

*«Với mọi đa thức $f(x)$ và $g(x)$ ($g(x) \ne 0$), bao giờ cũng tồn tại duy nhất hai đa thức $q(x)$ và $r(x)$ sao cho*

$$f(x) = g(x)q(x) + r(x).\text{»} \tag{*}$$

Đa thức $f(x)$ là đa thức bị chia, $g(x)$ là đa thức chia, $q(x)$ là đa thức thương và $r(x)$ là đa thức dư.

Điểm chú ý là $\text{bậc } r(x) < \text{bậc } g(x)$ hoặc $r(x) = 0$. Trong trường hợp thứ hai ta nói $f(x)$ chia hết cho $g(x)$.

Giả sử bậc của $g(x)$ bằng $n$. Như vậy bậc của $r(x) < n$:

$$r(x) = a_1 x^{n-1} + a_2 x^{n-2} + \dots + a_n.$$

Ở đây không nhất thiết buộc $a_1 \ne 0$. Xét các trường hợp:

### 1) Trường hợp $g(x)$ có $n$ nghiệm thực phân biệt

Giả sử $x_1, x_2, \dots, x_n$ là $n$ nghiệm thực phân biệt của $g(x)$. Thay $x_1, x_2, \dots, x_n$ vào (*) ta có hệ:

$$\text{(I)} \quad \begin{cases}
a_1 x_1^{n-1} + a_2 x_1^{n-2} + \dots + a_{n-1} x_1 + a_n = f(x_1) & (1) \\
a_1 x_2^{n-1} + a_2 x_2^{n-2} + \dots + a_{n-1} x_2 + a_n = f(x_2) & (2) \\
\cdots \cdots \cdots \cdots \cdots \cdots \cdots \cdots \cdots \cdots \cdots \cdots \\
a_1 x_n^{n-1} + a_2 x_n^{n-2} + \dots + a_{n-1} x_n + a_n = f(x_n). & (n)
\end{cases}$$

Giải hệ phương trình này, ta tìm được $a_1, a_2, \dots, a_n$ và do đó tìm được $r(x)$.

**Ví dụ 1.** Tìm dư của phép chia

$$(x^{100} - x^{50} + 2x^{25} - 4) : (x^2 - 1).$$

*Giải.* Đa thức $x^2 - 1$ có hai nghiệm $x_1 = 1$, $x_2 = -1$. Gọi $ax + b$ là đa thức dư. Thay $x = 1$ và $x = -1$ vào đa thức bị chia, có $-2$ và $-6$, do đó ta có hệ:

$$\begin{cases}
a + b = -2 \\
-a + b = -6.
\end{cases}$$

Giải ra ta có $a = 2$, $b = -4$. Vậy đa thức dư là $2x - 4$.

**Ví dụ 2.** Tìm $\alpha$ và $\beta$ sao cho $x^{10} + \alpha x^2 + \beta x + 1$ chia hết cho $x^2 - 1$.

*Giải.* Giả sử $x^{10} + \alpha x^2 + \beta x + 1$ chia hết cho $x^2 - 1$. Vì $x^2 - 1$ có hai nghiệm là $x_1 = 1$, $x_2 = -1$ nên ta có:

$$\begin{cases}
\alpha + \beta + 2 = 0 \\
\alpha - \beta + 2 = 0.
\end{cases}$$

Giải ra ta có $\alpha = -2$, $\beta = 0$. Như vậy, đa thức bị chia là $x^{10} - 2x^2 + 1 = x^2(x^8 - 1) - (x^2 - 1)$ chia hết cho $x^2 - 1$.

### 2) Trường hợp $g(x)$ có $n$ nghiệm phân biệt trong đó có cả nghiệm phức

Ta vẫn giải hệ (I) với các hệ số là số phức.

**Ví dụ 3.** Tìm số dư của phép chia

$$(x^{101} + 3x^{15} - x - 1) : (x^2 + 1).$$

*Giải.* Nghiệm của đa thức $x^2 + 1$ là $x = \pm i$. Đa thức dư có dạng $ax + b$. Do đó:

$$\begin{cases}
ia + b = -3i - 1 \\
-ia + b = 3i - 1.
\end{cases}$$

Giải ra ta có $a = -3$, $b = -1$. Vậy đa thức dư là $-3x - 1$.

**Ví dụ 4.** Tìm dư của phép chia $(x^{1959} - 1)$ cho $(x^2 + 1)(x^2 + x + 1)$.

*Giải.* Đa thức $x^2 + 1$ có nghiệm là $x = \pm i$, đa thức $x^2 + x + 1$ có nghiệm viết dưới dạng lượng giác là $x_1 = \cos 120^\circ + i\sin 120^\circ$ và $x_2 = \cos 240^\circ + i\sin 240^\circ$. Gọi đa thức dư là $ax^3 + bx^2 + dx + e$.

Dùng công thức Moa-vrơ, ta có $x_1^2 = x_2$, $x_2^2 = x_1$ và $x_1^3 = x_2^3 = 1$. Vậy ta có $x_1^{1959} = x_2^{1959} = 1$; $i^{1959} = -i$, $(-i)^{1959} = i$. Như vậy ta có hệ:

$$\begin{cases}
-ia - b + id + e = -i - 1 & \text{(i)} \\
ia - b - id + e = i - 1 & \text{(ii)} \\
a + bx_2 + dx_1 + e = 0 & \text{(iii)} \\
a + bx_1 + dx_2 + e = 0. & \text{(iv)}
\end{cases}$$

Cộng, trừ từng vế của (i) và (ii) ta được:

$$e - b = -1 \quad \text{và} \quad a - d = 1.$$

Cộng, trừ từng vế của (iii) và (iv) và chú ý rằng $x_1 + x_2 = -1$, $x_2 - x_1 = -i\sqrt{3}$, $x_1 - x_2 = i\sqrt{3}$, ta được:

$$2a - b - d + 2e = 0 \quad \text{và} \quad b - d = 0.$$

Như vậy hệ trên tương đương với:

$$\begin{cases}
e - b = -1 \\
a - d = 1 \\
2a - b - d + 2e = 0 \\
b - d = 0.
\end{cases}$$

Giải hệ này ta có $a = 1$, $b = d = 0$, $e = -1$. Vậy đa thức dư là $x^3 - 1$.

### 3) Trường hợp $g(x)$ có nghiệm bội

Giả sử $x = x_1$ là nghiệm bội cấp $m$ ($m \le n$) của đa thức $g(x)$. Đầu tiên ta có $r(x_1) = f(x_1)$.

Bằng việc lấy đạo hàm liên tục từ cấp $1$ đến cấp $m - 1$ cả hai vế của (*) và với mỗi lần lấy đạo hàm, ta lại thay $x_1$ vào hai vế, ta thu được:

$$\begin{cases}
r'(x_1) = f'(x_1) & (2') \\
r''(x_1) = f''(x_1) & (3') \\
\cdots \cdots \cdots \cdots \cdots \\
r^{(m-1)}(x_1) = f^{(m-1)}(x_1). & (m')
\end{cases}$$

Như vậy, nếu $x_1 = x_2 = \dots = x_m$ thì trong hệ (I) ta thay các phương trình $(2), (3), \dots, (m)$ bằng các phương trình $(2'), (3'), \dots, (m')$. Giải hệ này ta tìm được hệ số của $r(x)$.

**Ví dụ 5.** Chứng minh rằng

$$\bigl[x(x^{n-1} - na^{n-1}) + a^n(n - 1)\bigr] \;\vdots\; (x - a)^2$$

($n$ là số tự nhiên).

*Giải.* Gọi đa thức dư là $\alpha x + \beta$. Ta có:

$$f(a) = a(a^{n-1} - na^{n-1}) + a^n(n - 1) = a^n - na^n + na^n - a^n = 0.$$

Vậy:

$$\alpha a + \beta = 0. \tag{a}$$

Lại có:

$$f'(x) = n x^{n-1} - n a^{n-1} \Rightarrow f'(a) = 0.$$

Vậy:

$$\alpha = 0. \tag{b}$$

Từ (a) và (b) rút ra $\alpha = \beta = 0$ (đpcm).

**Ví dụ 6.** Chứng minh rằng với mọi $n$ tự nhiên:

$$\bigl[(1 - x^n)(x + 1) - 2nx^n(1 - x) - n^2 x^n(1 - x)^2\bigr] \;\vdots\; (1 - x)^3.$$

*Giải.* Gọi đa thức dư là $ax^2 + bx + c$. Ta có:

$$f(1) = 0 \Rightarrow a + b + c = 0. \tag{c}$$

$$\begin{aligned}
f'(x) &= -n^2(n + 2)x^{n+1} - n(n + 1)^2 x^{n-1} + (n + 1)(2n^2 + 2n - 1)x^n + 1, \\
f'(1) &= -n^2(n + 2) - n(n + 1)^2 + (n + 1)(2n^2 + 2n - 1) + 1 = 0.
\end{aligned}$$

Vậy:

$$2a + b = 0. \tag{d}$$

$$\begin{aligned}
f''(x) &= -n^2(n + 2)(n + 1)x^n + (n + 1)(2n^2 + 2n - 1)nx^{n-1} - n(n + 1)^2(n - 1)x^{n-2}, \\
f''(1) &= -n^2(n + 2)(n + 1) + (n + 1)(2n^2 + 2n - 1)n - n(n + 1)^2(n - 1) = 0.
\end{aligned}$$

Vậy:

$$2a = 0. \tag{e}$$

Từ (c), (d) và (e) rút ra $a = b = c = 0$ (đpcm).

### Bài tập áp dụng

Các bạn làm thêm những bài sau đây nếu thấy cần thiết:

1. Tìm $a$ và $b$ sao cho $(ax^4 + bx^3 + 1) \;\vdots\; (x - 1)^2$.
2. Tìm dư của phép chia một đa thức cho $(x - 2)(x - 3)$ nếu số dư của phép chia đa thức ấy cho $x - 2$ là $5$, cho $x - 3$ là $7$.
3. Tìm $a$ và $b$ sao cho $x^3 + ax + 1$ chia hết cho $x - b$.
4. Tìm $a$ sao cho $x^n - ax^{n-1} + ax - 1$ chia hết cho $(x - 1)^2$.
