---
layout: thtt_article
title: "Sử dụng công thức Vi-ét để giải hệ phương trình"
slug: "02-su-dung-cong-thuc-vi-et-de-giai-he-phuong-trinh"
section: "Dành cho Trung học cơ sở"
author: "Trần Thị Hường (GV THCS Bút Sơn, Hoằng Hóa, Thanh Hóa)"
issue: 301
month: "07"
year: 2002
magazine_pages: "3–4"
pages: "3–4"
lang: vi
permalink: /thtt/301/02-su-dung-cong-thuc-vi-et-de-giai-he-phuong-trinh/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/301/photos/banner-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho các bạn Trung học cơ sở">
</figure>

Trong chương trình toán THCS các bạn học sinh thường lúng túng khi phải giải hệ phương trình (hệ PT) trong đó có các biểu thức là tổng hoặc tích các ẩn, hoặc tổng các lũy thừa các ẩn. Bài này trình bày một phương pháp giải hệ PT như thế dựa vào công thức Vi-ét.

Nếu PT bậc bốn
$$x^4 + A_1 x^3 + A_2 x^2 + A_3 x + A_4 = 0 \qquad (1)$$
có 4 nghiệm $x_1, x_2, x_3, x_4$ thì có **công thức Vi-ét** liên hệ giữa các nghiệm và các hệ số của PT (1) như sau:
$$\begin{aligned}
-A_1 &= x_1 + x_2 + x_3 + x_4 \\
A_2 &= x_1 x_2 + x_1 x_3 + x_1 x_4 + x_2 x_3 + x_2 x_4 + x_3 x_4 \\
-A_3 &= x_1 x_2 x_3 + x_1 x_2 x_4 + x_1 x_3 x_4 + x_2 x_3 x_4 \\
A_4 &= x_1 x_2 x_3 x_4.
\end{aligned} \qquad (2)$$

Thật vậy, vì $x_1, x_2, x_3, x_4$ là các nghiệm của PT (1) nên
$$(x - x_1)(x - x_2)(x - x_3)(x - x_4) = 0. \qquad (3)$$
Khai triển vế trái của PT (3) và so sánh với PT (1) ta có công thức Vi-ét (2).

Nói riêng, nếu $x_3 = x_4 = 0$ thì PT $x^2 + A_1 x + A_2 = 0$ có 2 nghiệm $x_1, x_2$ với công thức Vi-ét là:
$$-A_1 = x_1 + x_2 \quad \text{và} \quad A_2 = x_1 x_2. \qquad (4)$$

Nếu $x_4 = 0$ thì PT $x^3 + A_1 x^2 + A_2 x + A_3 = 0$ có 3 nghiệm $x_1, x_2, x_3$ với công thức Vi-ét là:
$$-A_1 = x_1 + x_2 + x_3; \quad A_2 = x_1 x_2 + x_1 x_3 + x_2 x_3; \quad -A_3 = x_1 x_2 x_3. \qquad (5)$$

Khi gặp hệ phương trình mà vế phải các PT là hằng số, còn vế trái có dạng tổng các lũy thừa của các ẩn, ta có thể coi các ẩn đó là các nghiệm của *một phương trình*, rồi sử dụng công thức Vi-ét để thiết lập PT mới này. Như vậy ta đã chuyển việc giải hệ $n$ phương trình $n$ ẩn về giải một PT bậc $n$ một ẩn, nếu PT bậc $n$ một ẩn này giải được dễ dàng thì đó chính là nghiệm của hệ phương trình đã cho.

Với hệ PT 2 ẩn thì phương pháp này rất hiệu quả vì ta đưa về một PT bậc 2 luôn giải được.

**Bài toán 1.** *Giải và biện luận hệ phương trình theo tham số $a$:*
$$\begin{cases} x + y = 2a - 1 \\ x^2 + y^2 = a^2 + 2a - 3. \end{cases} \qquad (6)$$

**Lời giải.** Ta có $x^2 + y^2 = (x + y)^2 - 2xy = A_1^2 - 2A_2$ theo công thức Vi-ét (4). Ta tính được: $A_1 = 1 - 2a$ và $2A_2 = (1 - 2a)^2 - (a^2 + 2a - 3) = 3a^2 - 6a + 4$. Từ đó $x, y$ là hai nghiệm của PT $x^2 + A_1 x + A_2 = 0$ hay
$$x^2 + (1 - 2a)x + \frac{3a^2}{2} - 3a + 2 = 0. \qquad (7)$$

Biệt thức $\Delta = -2a^2 + 8a - 7$. Từ đó:
- Nếu $a < 2 - \dfrac{\sqrt{2}}{2}$ hoặc $a > 2 + \dfrac{\sqrt{2}}{2}$ thì $\Delta < 0$ nên PT (7) vô nghiệm $\implies$ hệ PT (6) vô nghiệm.
- Nếu $a = 2 - \dfrac{\sqrt{2}}{2} \implies x = y = \dfrac{3 - \sqrt{2}}{2}$.
- Nếu $a = 2 + \dfrac{\sqrt{2}}{2} \implies x = y = \dfrac{3 + \sqrt{2}}{2}$.
- Nếu $2 - \dfrac{\sqrt{2}}{2} < a < 2 + \dfrac{\sqrt{2}}{2}$ thì $\Delta = -2a^2 + 8a - 7 > 0$ và hệ (6) có 2 nghiệm $(x, y)$ là
$$\left(\frac{2a - 1 - \sqrt{\Delta}}{2},\; \frac{2a - 1 + \sqrt{\Delta}}{2}\right), \quad \left(\frac{2a - 1 + \sqrt{\Delta}}{2},\; \frac{2a - 1 - \sqrt{\Delta}}{2}\right).$$

Khi hệ PT có 3 hoặc 4 ẩn thì ta chuyển về giải PT một ẩn bậc 3 hoặc bậc 4, nếu PT này có dạng đặc biệt thì ta tìm được nghiệm của nó.

**Bài toán 2.** *Giải hệ phương trình*
$$\begin{cases} x + y + z = 3 & (7a) \\ x^2 + y^2 + z^2 = 21 & (7b) \\ x^3 + y^3 + z^3 = 57. & (7c) \end{cases}$$

**Lời giải.** Coi $x, y, z$ là 3 nghiệm $x_1, x_2, x_3$ của một PT bậc ba, theo công thức Vi-ét (5) từ (7a) có $S_1 = x_1 + x_2 + x_3 = 3 = -A_1 \implies A_1 = -3$.

Từ (7b) có $S_2 = x_1^2 + x_2^2 + x_3^2 = (x_1 + x_2 + x_3)^2 - 2(x_1 x_2 + x_1 x_3 + x_2 x_3) = A_1^2 - 2A_2$
$$\implies 2A_2 = A_1^2 - S_2 = 9 - 21 = -12 \implies A_2 = -6.$$

Từ (7c) có
$$\begin{aligned}
S_3 &= x_1^3 + x_2^3 + x_3^3 = (x_1 + x_2 + x_3)(x_1^2 + x_2^2 + x_3^2 - x_1 x_2 - x_1 x_3 - x_2 x_3) + 3 x_1 x_2 x_3 \\
&= -A_1(S_2 - A_2) - 3A_3 = -A_1^3 + 3 A_1 A_2 - 3A_3 \\
&\implies 3A_3 = -57 + 27 + 54 = 24 \implies A_3 = 8.
\end{aligned}$$

Như vậy $x_1, x_2, x_3$ là nghiệm của PT $x^3 - 3x^2 - 6x + 8 = 0$. Dễ thấy PT này có nghiệm $x_1 = 1$ suy ra $x_2 = -2$, $x_3 = 4$.

Vậy hệ (7) có 6 nghiệm $(x, y, z)$ là $(1, -2, 4)$; $(1, 4, -2)$; $(-2, 1, 4)$; $(-2, 4, 1)$; $(4, 1, -2)$; $(4, -2, 1)$.

**Bài toán 3.** *Giải hệ phương trình*
$$\begin{cases} x + y + z = 0 & (8a) \\ x^2 + y^2 + z^2 = 10 & (8b) \\ x^7 + y^7 + z^7 = 350. & (8c) \end{cases}$$

**Lời giải.** Coi $x, y, z$ là 3 nghiệm của một PT bậc 3, theo công thức Vi-ét (5) từ (8a) có:
$$S_1 = x_1 + x_2 + x_3 = 0 = -A_1.$$
Tương tự lời giải bài toán 2, từ (8b) có:
$$S_2 = x_1^2 + x_2^2 + x_3^2 = 10 = A_1^2 - 2A_2 \implies 2A_2 = A_1^2 - S_2 = -10 \implies A_2 = -5. \qquad (9)$$
Tính $S_3 = x_1^3 + x_2^3 + x_3^3 = -A_1^3 + 3 A_1 A_2 - 3A_3 \implies S_3 = -3A_3$. $\qquad (10)$

Đặt $S_n = x_1^n + x_2^n + x_3^n$. Khai triển $(x_1 + x_2 + x_3)(x_1^{n+2} + x_2^{n+2} + x_3^{n+2}) = 0$ ta được
$$-S_{n+3} = S_{n+1} \cdot A_2 + S_n \cdot A_3 \quad \text{với } n \ge 1. \qquad (11)$$
Từ (11), (9), (8b) có:
$$-S_4 = S_2 A_2 + S_1 A_3 = -50. \qquad (12)$$
Từ (11), (9), (10) có:
$$-S_5 = S_3 A_2 + S_2 A_3 = 25 A_3. \qquad (13)$$
Từ (11), (12), (13) có:
$$-S_7 = S_5 A_2 + S_4 A_3 = 175 A_3.$$
Từ đó và (8c) suy ra $A_3 = -2$.

Vậy $x, y, z$ là các nghiệm của PT:
$$x^3 - 5x - 2 = 0 \iff x^3 + 8 - 5(x + 2) = 0 \iff (x + 2)(x^2 - 2x - 1) = 0.$$
Phương trình này có 3 nghiệm $x_1 = -2$, $x_2 = 1 - \sqrt{2}$, $x_3 = 1 + \sqrt{2}$. Thay $x, y, z$ bởi $x_1, x_2, x_3$ thì ta được hệ PT (8) có 6 nghiệm.

**Bài toán 4.** *Giải hệ phương trình*
$$\begin{cases} xyzt = 1 & (14a) \\ x + y + z + t = \dfrac{1}{x} + \dfrac{1}{y} + \dfrac{1}{z} + \dfrac{1}{t} = 5 & (14b) \\ xy + yz + zt + tx = 4. & (14c) \end{cases}$$

**Lời giải.** Từ (14b), (14c) có $(x + z) + (y + t) = 5$ và $(x + z)(y + t) = 4$. Giải hệ PT này được nghiệm $x + z = 1,\; y + t = 4$ hoặc $x + z = 4,\; y + t = 1$. $\qquad (15)$

Theo công thức Vi-ét (2) ta coi $x, y, z, t$ là các nghiệm của PT
$$x^4 + A_1 x^3 + A_2 x^2 + A_3 x + A_4 = 0. \qquad (1)$$
Từ (14a) có $A_4 = 1$ và từ (14b) có $A_1 = A_3$, suy ra nếu $x_1$ là nghiệm của (1) thì $x_2 = \dfrac{1}{x_1}$ cũng là nghiệm của (1) nên $x_1 x_2 = 1$. Tương tự $x_3 x_4 = 1$.

Xét các trường hợp sau (chú ý $x, y, z, t$ đều khác 0):

a) $xy = 1$ và $zt = 1$. Từ (14c) có $yz + tx = 2 \implies \dfrac{1}{xt} + xt = 2 \implies (xt - 1)^2 = 0 \implies xt = 1$. Suy ra $x = z,\; y = t$. Từ đó và từ (15) có các nghiệm:
$$x = z = \frac{1}{2},\; y = t = 2 \quad \text{và} \quad x = z = 2,\; y = t = \frac{1}{2}.$$

b) $xt = 1$ và $yz = 1$. Lập luận tương tự như trên cũng suy ra hệ đã cho có các nghiệm như thế.

c) $xz = 1$ và $yt = 1$. Kết hợp với (15) suy ra hệ vô nghiệm.

*Có thể vận dụng công thức Vi-ét để sáng tạo ra bài toán mới bằng cách lấy một phương trình bậc $n$ ($n = 2, 3, 4$) dễ tìm nghiệm, tính $n$ giá trị của các tổng các lũy thừa của các nghiệm $S_k$ rồi yêu cầu giải hệ phương trình mà vế trái là các tổng $S_k$ còn vế phải là giá trị tương ứng của chúng.*

## Bài tập

Mời các bạn vận dụng công thức Vi-ét để giải các hệ phương trình sau:

**Bài 1.**
$$\begin{cases} x + y + xy = 2 + 3\sqrt{2} \\ x^2 + y^2 = 6. \end{cases}$$

**Bài 2.**
$$\begin{cases} x + y + z = 6 \\ x^2 + y^2 + z^2 = 18 \\ \sqrt{x} + \sqrt{y} + \sqrt{z} = 4. \end{cases}$$

**Bài 3.**
$$\begin{cases} xyzt = 1 \\ x + y + z + t = \dfrac{9}{2} \\ \dfrac{1}{x} + \dfrac{1}{y} + \dfrac{1}{z} + \dfrac{1}{t} = \dfrac{9}{2} \\ \dfrac{1}{x^2} + \dfrac{1}{y^2} + \dfrac{1}{z^2} + \dfrac{1}{t^2} = \dfrac{25}{4}. \end{cases}$$
