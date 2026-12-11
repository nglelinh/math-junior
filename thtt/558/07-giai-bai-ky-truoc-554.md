---
layout: thtt_article
title: "Giải bài kỳ trước (Bài T1/554 – T12/554, L1/554 – L2/554)"
slug: "07-giai-bai-ky-truoc-554"
section: "Giải bài kỳ trước"
author: "Nhiều tác giả"
issue: 558
month: 12
year: 2023
magazine_pages: "25–34"
lang: vi
permalink: /thtt/558/07-giai-bai-ky-truoc-554/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/558/photos/sec-giai-bai-ky-truoc.webp' | relative_url }}" alt="Chuyên mục Giải bài kỳ trước">
</figure>

### Bài T1/554

*Tìm tất cả các cặp số nguyên $(m; n)$ sao cho*
$$n^4 + 2n^3 + 16n^2 + 30n + 15 = m^2 \quad (*).$$

**Lời giải.** Biến đổi vế trái của $(*)$ như sau:
$$\begin{aligned}
n^4 + 2n^3 + 16n^2 + 30n + 15 &= n^4 + 2n^3 + n^2 + 15n^2 + 30n + 15 \\
&= n^2(n^2 + 2n + 1) + 15(n^2 + 2n + 1) \\
&= n^2(n + 1)^2 + 15(n + 1)^2 \\
&= (n + 1)^2(n^2 + 15),
\end{aligned}$$
từ đó đẳng thức $(*)$ trở thành:
$$(n + 1)^2(n^2 + 15) = m^2 \quad (**).$$

Số $n^2 + 15 \ge 15$ nên khi $m = 0$ thì $(n + 1)^2 = 0$, suy ra $n = -1$.

Xét $m$ khác $0$ thì $n + 1$ khác $0$. Do $(n + 1)^2$ là ước của $m^2$ thì $n + 1$ là ước của $m$, đặt $m = (n + 1)a$ với $a$ là số nguyên. Thay vào đẳng thức $(**)$ được:
$$(n + 1)^2(n^2 + 15) = (n + 1)^2 a^2,$$
mà $n + 1$ khác $0$ nên có $n^2 + 15 = a^2$, từ đó có:
$$a^2 - n^2 = 15, \quad \text{hay là} \quad (a - n)(a + n) = 15.$$

Số $15 = 1 \cdot 15 = 3 \cdot 5 = (-1)(-15) = (-3)(-5)$. Cho tích $(a - n)(a + n)$ bằng từng cặp số trên, suy ra $n$ có thể bằng $1; -1; 7; -7$.

- Với $n = 1$ thay vào đẳng thức $(**)$ suy ra: $m^2 = 4^2 \cdot 2^2$ nên $m = 8$ hoặc $m = -8$.
- Với $n = -1$ thay vào đẳng thức $(**)$ suy ra: $m^2 = 0$ nên $m = 0$.
- Với $n = 7$ thay vào đẳng thức $(**)$ suy ra: $m^2 = 8^2 \cdot 8^2 = 64^2$ nên $m = 64$ hoặc $m = -64$.
- Với $n = -7$ thay vào đẳng thức $(**)$ suy ra: $m^2 = 8^2(-6)^2 = 48^2$ nên $m = 48$ hoặc $m = -48$.

Thử lại, ta thấy các cặp số nguyên $(m; n)$ sao cho $n^4 + 2n^3 + 16n^2 + 30n + 15 = m^2$ là:
$$(0; -1), \; (8; 1), \; (-8; 1), \; (64; 7), \; (-64; 7), \; (48; -7), \; (-48; -7).$$

*Nhận xét.* Một vài bạn nhầm dấu khi biến đổi hoặc khi liệt kê các cặp số nguyên $(m; n)$. Cần chú ý rằng khi $ab = 0$ thì $a = 0$ hoặc $b = 0$ mà không cần xét đến thừa số chính phương. Nhiều học sinh THCS đến từ Phú Thọ, Sơn La, Hải Dương, Nghệ An, Quảng Ngãi và Bình Dương đã gửi lời giải đúng.

*Nguyễn Việt Hải*

### Bài T2/554

*Tìm số $x$ sao cho*
$$|x - 2021| + |x - 2022| + |x - 2023| = 2(2022x + 1) - (x^2 + 2022^2).$$

**Lời giải.** Ta có:
$$\text{VP} = 2(2022x + 1) - (x^2 + 2022^2) = -(x^2 + 2022^2 - 2 \cdot 2022 \cdot x) + 2 = 2 - (x - 2022)^2 \le 2.$$
Đẳng thức xảy ra khi và chỉ khi $x = 2022$.

Áp dụng $|a| \ge \pm a$ vào vế trái ta có:
$$\text{VT} = |x - 2021| + |x - 2022| + |x - 2023| \ge (x - 2021) + |x - 2022| + (2023 - x) = 2 + |x - 2022| \ge 2.$$
Đẳng thức xảy ra khi và chỉ khi $x = 2022$.

Vậy bài toán có nghiệm duy nhất là $x = 2022$.

*Nhận xét.* Nhiều bạn học sinh THCS từ Hà Tĩnh, Bắc Ninh, Sơn La, Nghệ An, Hà Nội và Quảng Ngãi đã gửi lời giải đúng.

*Vũ Đình Hòa*

### Bài T3/554

*Xét số nguyên dương $a = 2^n p$ với $n$ là số nguyên dương và $p$ là số nguyên tố lẻ. Gọi $S$ là tổng các ước số dương của $a$ mà các ước số này nhỏ hơn $a$. Hãy so sánh giá trị của $S$ và $a$.*

**Lời giải.** Do $p$ là số nguyên tố lẻ, nên tổng tất cả các ước số dương của $a = 2^n p$ và nhỏ hơn $a$ là:
$$S = (1 + 2 + 2^2 + \dots + 2^n) + (1 + 2 + 2^2 + \dots + 2^n)p - 2^n p = (1 + 2 + 2^2 + \dots + 2^n)(1 + p) - 2^n p.$$

Đặt $D = 1 + 2 + 2^2 + \dots + 2^n$ thì $2D = 2 + 2^2 + 2^3 + \dots + 2^{n+1}$. Suy ra $D = 2D - D = 2^{n+1} - 1$. Vì vậy:
$$S = (2^{n+1} - 1)(1 + p) - 2^n p = 2^{n+1} - 1 + 2^{n+1} p - p - 2^n p = 2^{n+1} - 1 - p + 2^n p = 2^{n+1} - 1 - p + a.$$

Do đó $S - a = 2^{n+1} - 1 - p$. Xảy ra các trường hợp sau:
1. Nếu $p = 2^{n+1} - 1$ thì $S - a = 0$, tức là $S = a$;
2. Nếu $p > 2^{n+1} - 1$ thì $S - a < 0$, tức là $S < a$;
3. Nếu $p < 2^{n+1} - 1$ thì $S - a > 0$, tức là $S > a$.

*Ví dụ:*
- Với $a = 2 \cdot 3$, $p = 3 = 2^2 - 1$ thì $S = 1 + 2 + 3 = 6$ ($S = a$).
- Với $a = 2^2 \cdot 11$, $p = 11 > 2^3 - 1$ thì $S = 1 + 2 + 4 + 11 + 22 = 40$ ($S < a$).
- Với $a = 2^2 \cdot 5$, $p = 5 < 2^3 - 1$ thì $S = 1 + 2 + 4 + 5 + 10 = 22$ ($S > a$).

*Nhận xét.* Các bạn tham gia gửi bài đều cho lời giải tương tự như trên; tiêu biểu có học sinh từ Hà Nội, Nghệ An và Hà Tĩnh trình bày chặt chẽ, ngắn gọn.

*Phạm Thị Bạch Ngọc*

### Bài T4/554

*Cho hình thang $ABCD$ có $AB \parallel CD$, $\dfrac{CD}{2} < AB < CD$. Gọi $E$ và $F$ lần lượt là trung điểm của các đường chéo $AC, BD$. Qua $E$ vẽ đường thẳng $d_1$ vuông góc với $AD$, qua $F$ vẽ đường thẳng $d_2$ vuông góc với $BC$. Hai đường thẳng $d_1$ và $d_2$ cắt nhau tại $O$. Chứng minh $OA = OB$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/558/figures/fig-07-t4.svg' | relative_url }}" alt="Hình vẽ Bài T4/554">
  <figcaption>Hình vẽ Bài T4/554</figcaption>
</figure>

Gọi $I$ là trung điểm của $CD$. Các đường thẳng $IE, IF$ cắt $AB$ tại $M, N$ tương ứng.

Dễ thấy $IE \parallel AD$ và $IF \parallel BC$ (tính chất đường trung bình). Do đó $ADIM, BCIN$ là các hình bình hành, nên có $AM = DI = CI = BN$.

Mặt khác, từ kết quả quen thuộc, $E$ và $F$ nằm trên đường trung bình của hình thang $ABCD$, do đó $E, F$ tương ứng là trung điểm của $IM$ và $IN$.

Kết hợp với giả thiết, suy ra $OE, OF$ lần lượt là trung trực của $IM, IN$. Do đó $O$ thuộc trung trực của $MN$. Hơn nữa, từ $AM = BN$, suy ra $O$ thuộc trung trực của $AB$. Từ đó ta có $OA = OB$.

*Nhận xét.* Các bạn học sinh từ Nghệ An và Hà Tĩnh đã gửi lời giải tốt cho bài toán này.

*Nguyễn Thanh Hồng*

### Bài T5/554

*Cho $a, b, c$ là các số thực dương. Chứng minh rằng ta luôn có*
$$\sqrt{\frac{a^3}{a^3 + (b + c)^3}} + \sqrt{\frac{b^3}{b^3 + (c + a)^3}} + \sqrt{\frac{c^3}{c^3 + (a + b)^3}} \ge 1.$$

**Lời giải.** Áp dụng bất đẳng thức Cauchy, với số thực dương $x$, ta có:
$$\sqrt{1 + x^3} = \sqrt{(1 + x)(1 - x + x^2)} \le \frac{(1 + x) + (1 - x + x^2)}{2} = 1 + \frac{x^2}{2}.$$
Dấu đẳng thức xảy ra khi và chỉ khi $1 + x = 1 - x + x^2 \Leftrightarrow 2x = x^2 \Leftrightarrow x = 2$.

Sử dụng bất đẳng thức trên, ta có:
$$\sqrt{\frac{a^3}{a^3 + (b + c)^3}} = \frac{1}{\sqrt{1 + \left(\dfrac{b + c}{a}\right)^3}} \ge \frac{1}{1 + \dfrac{1}{2}\left(\dfrac{b + c}{a}\right)^2} \ge \frac{1}{1 + \dfrac{b^2 + c^2}{a^2}} = \frac{a^2}{a^2 + b^2 + c^2}.$$
Dấu đẳng thức xảy ra khi và chỉ khi $\begin{cases} \dfrac{b + c}{a} = 2 \\ b = c \end{cases} \Leftrightarrow a = b = c$.

Tương tự, ta có:
$$\sqrt{\frac{b^3}{b^3 + (c + a)^3}} \ge \frac{b^2}{a^2 + b^2 + c^2}; \qquad \sqrt{\frac{c^3}{c^3 + (a + b)^3}} \ge \frac{c^2}{a^2 + b^2 + c^2}.$$

Cộng theo vế ba bất đẳng thức trên, ta được:
$$\sqrt{\frac{a^3}{a^3 + (b + c)^3}} + \sqrt{\frac{b^3}{b^3 + (c + a)^3}} + \sqrt{\frac{c^3}{c^3 + (a + b)^3}} \ge \frac{a^2 + b^2 + c^2}{a^2 + b^2 + c^2} = 1.$$
Dấu đẳng thức xảy ra khi và chỉ khi $a = b = c$. Bài toán được chứng minh.

*Nhận xét.*
1) Điều then chốt của lời giải là chứng minh $\sqrt{\dfrac{a^3}{a^3 + (b + c)^3}} \ge \dfrac{a^2}{a^2 + b^2 + c^2}$. Hầu hết các bạn có kết quả đúng làm theo cách trên.
2) Bất đẳng thức $\dfrac{1}{2}\left(\dfrac{b + c}{a}\right)^2 \le \dfrac{b^2 + c^2}{a^2} \Leftrightarrow (b + c)^2 \le 2(b^2 + c^2) \Leftrightarrow (b - c)^2 \ge 0$ đúng; dấu đẳng thức xảy ra khi và chỉ khi $b = c$.
3) Một số bạn đặt $(x, y, z) = \left(\dfrac{b + c}{a}, \dfrac{c + a}{b}, \dfrac{a + b}{c}\right)$, bất đẳng thức phải chứng minh tương ứng với $\dfrac{1}{\sqrt{1 + x^3}} + \dfrac{1}{\sqrt{1 + y^3}} + \dfrac{1}{\sqrt{1 + z^3}} \ge 1$ ($x, y, z > 0$). Lưu ý rằng bất đẳng thức này không đúng với $x, y, z$ dương bất kỳ (chẳng hạn khi $x = y = z > 2$).
Các bạn có bài giải tốt đến từ Phú Thọ, Nghệ An, Hà Nội, TP. Hồ Chí Minh và Hà Tĩnh.

*Nguyễn Anh Dũng*

### Bài T6/554

*Với $x, y$ là các số thực thay đổi thỏa mãn $13x^2 + y^2 + 36x + y \le 0$. Tìm giá trị nhỏ nhất của biểu thức $P = y(y + 4x - 9)$.*

**Lời giải. Cách 1.** Vì $0 \ge 13x^2 + y^2 + 36x + y$ nên ta có:
$$\begin{aligned}
P &\ge y(y + 4x - 9) + 13x^2 + y^2 + 36x + y \\
&= (4x^2 + 4xy + y^2) + (y^2 - 8y + 16) + 9(x^2 + 4x + 4) - 52 \\
&= (2x + y)^2 + (y - 4)^2 + 9(x + 2)^2 - 52 \ge -52.
\end{aligned}$$
$P = -52$ khi $\begin{cases} 2x + y = 0 \\ y - 4 = 0 \\ x + 2 = 0 \end{cases} \Leftrightarrow \begin{cases} x = -2 \\ y = 4. \end{cases}$ Vậy $\min P = -52$.

**Cách 2.** Ta có:
$$\begin{aligned}
P &\ge y(y + 4x - 9) + 13x^2 + y^2 + 36x + y \\
&= 2(x^2 + y^2 + 4 + 2xy - 4x - 4y) + 11(x^2 + 4x + 4) - 52 \\
&= 2(x + y - 2)^2 + 11(x + 2)^2 - 52 \ge -52.
\end{aligned}$$
$P = -52$ khi $\begin{cases} x + y - 2 = 0 \\ x + 2 = 0 \end{cases} \Leftrightarrow \begin{cases} x = -2 \\ y = 4. \end{cases}$ Vậy $\min P = -52$.

*Nhận xét.* Cách đánh giá qua tổng các bình phương (như $2$ cách giải trên) có lẽ là cách gọn gàng hơn cả để giải bài toán. Nhiều học sinh từ Sóc Trăng, TP. Hồ Chí Minh, Quảng Bình, Vĩnh Long, Hà Tĩnh, Bình Định, Nghệ An, Hà Nội và Đà Nẵng đã gửi lời giải đúng.

*Trần Hữu Nam*

### Bài T7/554

*Giải phương trình*
$$x^3(x^6 - 27) = (9x^4 + x + 2)\sqrt{x + 2} \quad (1).$$

**Lời giải 1** *(Của Hà Thị Hồng Hải và Nguyễn Hà Ngân).* Điều kiện để phương trình $(1)$ có nghĩa là $x + 2 \ge 0 \Leftrightarrow x \ge -2$ $(*)$.

Phương trình $(1)$ trở thành:
$$x^9 - 27x^3 = 9x^4\sqrt{x + 2} + (x + 2)\sqrt{x + 2},$$
hay
$$(x^3)^3 + (-3x)^3 + (-\sqrt{x + 2})^3 - 3(x^3)(-3x)(-\sqrt{x + 2}) = 0 \quad (2).$$

Áp dụng đồng nhất thức $a^3 + b^3 + c^3 - 3abc = \dfrac{1}{2}(a + b + c)\left[(a - b)^2 + (b - c)^2 + (c - a)^2\right]$, phương trình $(2)$ tương đương với:
$$(x^3 - 3x - \sqrt{x + 2})\left[(x^3 + 3x)^2 + (-3x + \sqrt{x + 2})^2 + (-\sqrt{x + 2} - x^3)^2\right] = 0$$
$$\Leftrightarrow x^3 - 3x - \sqrt{x + 2} = 0 \Leftrightarrow x^3 - 3x = \sqrt{x + 2} \quad (3).$$
$$(3) \Leftrightarrow \begin{cases} x^3 - 3x \ge 0 \Leftrightarrow -\sqrt{3} \le x \le 0, \; x \ge \sqrt{3} & (4) \\ (x^3 - 3x)^2 = x + 2. & (5) \end{cases}$$

Ta có: $(5) \Leftrightarrow x^6 - 6x^4 + 9x^2 - x - 2 = 0 \Leftrightarrow (x - 2)(x^2 + x - 1)(x^3 + x^2 - 2x - 1) = 0$.
- $x = 2$ thỏa mãn $(4)$ và $(*)$ nên là nghiệm.
- $x^2 + x - 1 = 0 \Leftrightarrow x_{1,2} = \dfrac{-1 \pm \sqrt{5}}{2}$. Chỉ có $x_1 = \dfrac{-1 - \sqrt{5}}{2}$ thỏa mãn $(*)$ và $(4)$ nên là nghiệm.
- $x^3 + x^2 - 2x - 1 = 0$. Giải trên máy tính điện tử khoa học Casio fx-580VN ta được: $x_1 \approx 1{,}246979604$; $x_2 \approx -0{,}4450418679$; $x_3 \approx -1{,}801937736$. Chỉ có $x_2 \approx -0{,}4450418679$ thỏa mãn $(4)$ và $(*)$ nên là nghiệm.

Vậy phương trình đã cho có ba nghiệm là $x_1 = 2$; $x_2 = \dfrac{-1 - \sqrt{5}}{2}$; $x_3 \approx -0{,}4450418679$.

*Lời bình.* Đối với học sinh THCS, lời giải này là tốt. Nếu sử dụng lượng giác, ta có lời giải sau.

**Lời giải 2** *(Của tác giả và nhiều bạn).* Với $x > 2$ thì $x^3 > 4x$. Do đó:
$$x^3 - 3x - \sqrt{x + 2} > x - \sqrt{x + 2} = \frac{x^2 - x - 2}{x + \sqrt{x + 2}} = \frac{(x + 1)(x - 2)}{x + \sqrt{x + 2}} > 0.$$
Vậy phương trình không có nghiệm $x > 2$. Kết hợp với điều kiện $x \ge -2$ suy ra phương trình chỉ có nghiệm trong khoảng $-2 \le x \le 2$.

Với $-2 \le x \le 2$ đặt $x = 2\cos t$, $0 \le t \le \pi$, phương trình $(3)$ trở thành:
$$8\cos^3 t - 6\cos t - \sqrt{2(1 + \cos t)} = 0 \Leftrightarrow 2\cos 3t = \sqrt{4\cos^2 \frac{t}{2}} \Leftrightarrow \cos 3t = \cos\frac{t}{2}$$
(do $0 \le t \le \pi \Rightarrow 0 \le \dfrac{t}{2} \le \dfrac{\pi}{2} \Rightarrow \cos\dfrac{t}{2} \ge 0$)
$$\Leftrightarrow 3t = \pm \frac{t}{2} + k2\pi, \quad 0 \le t \le \pi, \; k = 0, \pm 1, \pm 2, \dots \Leftrightarrow t_1 = 0, \; t_2 = \frac{4\pi}{5}, \; t_3 = \frac{4\pi}{7}.$$

**Đáp số:** Phương trình đã cho có nghiệm là $x_1 = 2$, $x_2 = 2\cos\dfrac{4\pi}{5}$, $x_3 = 2\cos\dfrac{4\pi}{7}$.

*Nhận xét.* Nghiệm $x_2 = 2\cos\dfrac{4\pi}{5} = -\dfrac{1 + \sqrt{5}}{2}$ và $x_3 = 2\cos\dfrac{4\pi}{7} \approx -0{,}4450418679$. Nhiều học sinh đến từ Hà Nội, Hà Tĩnh, Phú Thọ, Quảng Bình, Sóc Trăng và Vĩnh Long đã gửi lời giải tốt.

*Tạ Duy Phượng*

### Bài T8/554

*Cho hình vuông $ABCD$. Trên cạnh $BC$ lấy điểm $E$. Gọi $F$ là chân đường vuông góc hạ từ $D$ xuống $AE$. Tia $BF$ cắt $AD$ tại $G$, $CG$ cắt $DF$ tại $H$. Chứng minh $HE \parallel AB$.*

**Lời giải** *(Theo bạn Hoàng Kim Lộc, 10 Toán 1, THPT chuyên Võ Nguyên Giáp, TP. Đồng Hới, Quảng Bình).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/558/figures/fig-07-t8.svg' | relative_url }}" alt="Hình vẽ Bài T8/554">
  <figcaption>Hình vẽ Bài T8/554</figcaption>
</figure>

Gọi $I$ là giao điểm của $DF$ và $BC$. Sử dụng định lý Menelaus cho tam giác $GBC$ với cát tuyến $IFH$ ta được:
$$\frac{FG}{FB} \cdot \frac{IB}{IC} \cdot \frac{HC}{HG} = 1 \Rightarrow \frac{FG}{FB} \cdot \frac{HC}{HG} = \frac{IC}{IB} \quad (1).$$

Mặt khác $GD \parallel BC$ nên:
$$\frac{HC}{HG} = \frac{HI}{HD} \quad (2); \qquad \frac{FG}{FB} = \frac{FA}{FE} = \frac{DA}{IE} = \frac{BC}{IE} \quad (3).$$

Để ý rằng $AFBI$ là tứ giác nội tiếp, ta có: $\widehat{EAB} = \widehat{DIC} \Rightarrow \triangle ABE \sim \triangle ICD \text{ (g.g)}$
$$\Rightarrow \frac{AB}{BE} = \frac{IC}{CD} \Rightarrow AB \cdot CD = BE \cdot IC \Rightarrow BC^2 = BE \cdot IC \Rightarrow (IC - IB)BC = BE \cdot IC \Rightarrow IB \cdot BC = IC \cdot EC \Rightarrow \frac{IC}{IB} = \frac{BC}{EC} \quad (4).$$

Từ (1), (2), (3) và (4) suy ra $\dfrac{HI}{HD} = \dfrac{EI}{EC}$. Do đó $HE \parallel CD$, hay $HE \parallel AB$.

*Nhận xét.* Một số bạn sử dụng phương pháp tọa độ cũng đi đến điều cần chứng minh. Tất cả các bài giải gửi về Tòa soạn đều đúng, gồm các bạn từ Điện Biên, Nghệ An, Hà Tĩnh, Quảng Bình, Quảng Trị và Đà Nẵng.

*Hồ Quang Vinh*

### Bài T9/554

*Cho $a, b, c \in \left[\dfrac{1}{2}; 2\right]$. Hãy tìm giá trị lớn nhất của biểu thức*
$$\frac{|ab(a - b) + bc(b - c) + ca(c - a)|}{abc}.$$

**Lời giải.** Vì vai trò của $a, b, c$ là như nhau nên không mất tính tổng quát, giả sử $\dfrac{1}{2} \le a \le b \le c \le 2$.

Ta có: $ab(a - b) + bc(b - c) + ca(c - a) = (a - b)(b - c)(a - c)$, nên
$$P = \frac{|(a - b)(b - c)(a - c)|}{abc} = \left(\frac{b}{a} - 1\right)\left(\frac{c}{b} - 1\right)\left(1 - \frac{a}{c}\right).$$

**Cách 1.** Đặt $x = \dfrac{b}{a}$, $y = \dfrac{c}{b}$ thì $x, y \in [1; 4]$ và $P = (x - 1)(y - 1)\left(1 - \dfrac{1}{xy}\right)$.

Áp dụng bất đẳng thức Cauchy, ta có:
$$(x - 1)(y - 1) = xy - (x + y) + 1 \le xy - 2\sqrt{xy} + 1 = (\sqrt{xy} - 1)^2.$$

Kéo theo $P \le \dfrac{(t - 1)^2(t^2 - 1)}{t^2}$ với $t = \sqrt{xy} = \sqrt{\dfrac{c}{a}} \in [1; 2]$.

Khảo sát hàm $f(t) = \dfrac{(t - 1)^2(t^2 - 1)}{t^2}$ với $t \in [1; 2]$ ta có $f'(t) = \dfrac{2(t - 1)^2(t^2 + t + 1)}{t^3} \ge 0$ nên $f(t)$ đồng biến trên $[1; 2]$.

Do đó, $f(t) \le f(2) = \dfrac{3}{4}$. Dấu "=" xảy ra chẳng hạn khi $a = \dfrac{1}{2}, b = 1, c = 2$. Vậy $\max P = \dfrac{3}{4}$.

**Cách 2.** Ta có:
$$P = \frac{(c - b)\left(\dfrac{b}{a} - 1\right)\left(1 - \dfrac{a}{c}\right)}{b} \le \frac{(2 - b)\left(\dfrac{b}{\frac{1}{2}} - 1\right)\left(1 - \dfrac{\frac{1}{2}}{2}\right)}{b} = \frac{3(2 - b)(2b - 1)}{4b} = \frac{3}{4} \cdot \frac{-2(b - 1)^2 + b}{b} \le \frac{3}{4} \cdot \frac{b}{b} = \frac{3}{4}.$$
Dấu "=" xảy ra chẳng hạn khi $a = \dfrac{1}{2}, b = 1, c = 2$. Vậy $\max P = \dfrac{3}{4}$.

*Nhận xét.* Bài toán này không khó, tất cả các bạn gửi lời giải tới Tòa soạn (từ Hà Nội, Hà Tĩnh, Vĩnh Long, Sóc Trăng, Bình Định, Quảng Bình) đều đúng.

*Nguyễn Tiến Lâm*

### Bài T10/554

*Tìm giá trị nhỏ nhất của biểu thức $E = a^2 + b^2$ trong đó $a, b$ là các số nguyên dương sao cho $a^2 + b^2$ chia hết cho $2023$.*

**Lời giải** *(Của bạn Nguyễn Thanh Hải, 12 Toán 1, THPT chuyên Võ Nguyên Giáp, Quảng Bình).*

Ta có: $7 \mid 2023 \mid a^2 + b^2$. Ta chứng minh rằng $7 \mid a$ và $7 \mid b$. Giả sử trái lại. Khi đó $7$ cũng không là ước của $a$ và của $b$. Theo định lý Fermat nhỏ ta có:
$$a^6 \equiv 1 \pmod 7; \quad b^6 \equiv 1 \pmod 7 \Rightarrow a^6 + b^6 \equiv 2 \pmod 7.$$
Lại có: $7 \mid a^2 + b^2 \mid a^6 + b^6 \Rightarrow a^6 + b^6 \equiv 0 \pmod 7$.

Thành thử $2 \equiv 0 \pmod 7$, tức là $2$ chia hết cho $7$. Vô lý. Vậy $7 \mid a$ và $7 \mid b \Rightarrow 7^2 \mid a^2;\; 7^2 \mid b^2 \Rightarrow 49 \mid a^2 + b^2$.

Lại có $289 \mid 2023 \mid a^2 + b^2$. Vì $\gcd(289, 49) = 1$ nên $289 \cdot 49 \mid a^2 + b^2$ hay $14161 \mid a^2 + b^2 \Rightarrow a^2 + b^2 \ge 14161$.

Với $a = 56, b = 105$ thì $a^2 + b^2 = 14161$. Vậy $\min E = 14161$.

*Nhận xét.* Các bạn có lời giải tốt đến từ Hà Nội, Kiên Giang, Quảng Bình, Hà Tĩnh và Vĩnh Long.

*Đặng Hùng Thắng*

### Bài T11/554

*Tìm tất cả các hàm số $f : \mathbb{Q} \to \mathbb{Q}$ thỏa mãn $f(1) = 3$ và*
$$f(xy) + 2f(x + y) = f(x)f(y) + 2, \quad \forall x, y \in \mathbb{Q} \quad (1).$$

**Lời giải** *(Theo đa số các bạn).* Giả sử $f$ là hàm số thỏa mãn các điều kiện bài toán.

Cho $y = 1$ trong $(1)$, ta thu được:
$$f(x + 1) = f(x) + 1, \quad \forall x \in \mathbb{Q} \quad (2)$$
và từ $(2)$ suy ra: $f(t - 1) = f(t) - 1, \forall t \in \mathbb{Q}$ $(3)$.

Từ $(2)$ và $(3)$, sử dụng phương pháp quy nạp ta thu được:
$$f(x + n) = f(x) + n, \quad \forall x \in \mathbb{Q}, \; n \in \mathbb{Z} \quad (4).$$
Do đó $f(n) = n + 2, \forall n \in \mathbb{Z}$.

Thay $x = n$ và $y = \dfrac{1}{n}$ với $n \in \mathbb{Z}^+$ vào $(1)$, ta thu được:
$$f\!\left(n \times \frac{1}{n}\right) + 2f\!\left(n + \frac{1}{n}\right) = f(n)f\!\left(\frac{1}{n}\right) + 2$$
$$\Leftrightarrow f(1) + 2\left(f\!\left(\frac{1}{n}\right) + n\right) = (n + 2)f\!\left(\frac{1}{n}\right) + 2 \Leftrightarrow f\!\left(\frac{1}{n}\right) = \frac{1}{n} + 2 \quad (5).$$

Thay $x = m \in \mathbb{Z}$ và $y = \dfrac{1}{n}, n \in \mathbb{Z}^+$ vào $(1)$ và sử dụng $(5)$, ta thu được:
$$f\!\left(\frac{m}{n}\right) + 2f\!\left(m + \frac{1}{n}\right) = f(m)f\!\left(\frac{1}{n}\right) + 2$$
$$\Leftrightarrow f\!\left(\frac{m}{n}\right) + 2f\!\left(\frac{1}{n}\right) + 2m = (m + 2)f\!\left(\frac{1}{n}\right) + 2 \Leftrightarrow f\!\left(\frac{m}{n}\right) = \frac{m}{n} + 2.$$

Suy ra $f(x) = x + 2, \forall x \in \mathbb{Q}$. Thử lại, ta thấy hàm số này thỏa mãn các điều kiện bài ra.

**Kết luận:** Tất cả các hàm cần tìm là $f(x) = x + 2, \forall x \in \mathbb{Q}$.

*Nhận xét.* Đây là dạng toán cơ bản về phương trình hàm với cặp biến tự do trên tập hợp các số hữu tỷ. Tất cả các bạn gửi bài (từ Bình Định, Đồng Tháp, Gia Lai, Thừa Thiên Huế, Kiên Giang, Nghệ An, Quảng Bình, Sóc Trăng) đều có lời giải đúng.

*Nguyễn Văn Mậu*

### Bài T12/554

*Cho tam giác nhọn không cân $ABC$ ngoại tiếp đường tròn $(I)$. $D, E, F$ lần lượt là tiếp điểm của $(I)$ và $BC, CA, AB$. $P$ là hình chiếu vuông góc của $D$ trên $EF$. $DP$ cắt $(I)$ tại điểm thứ hai $K$, $L$ là hình chiếu vuông góc của $A$ trên $IK$. Đường tròn ngoại tiếp các tam giác $LEC, LFB$ cắt $(I)$ lần thứ hai tương ứng tại $M, N$. Chứng minh rằng $M, N, P$ thẳng hàng.*

**Lời giải** *(Dựa trên lời giải của bạn Phan Trung Trực, 11T, THPT chuyên Lê Quý Đôn, Bình Định).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/558/figures/fig-07-t12.svg' | relative_url }}" alt="Hình vẽ Bài T12/554">
  <figcaption>Hình vẽ Bài T12/554</figcaption>
</figure>

Trong bài ký hiệu $(XYZ)$ là đường tròn đi qua ba điểm $X, Y, Z$. Gọi $X$ là giao điểm thứ hai (khác $I$) của đường tròn $(AEF)$ và $IP$; $Y$ là giao điểm thứ hai (khác $L$) của các đường tròn $(LFB), (LEC)$. $ME$ cắt $NF$ tại $Z$.

Dễ thấy các điểm $A, L, E, F$ cùng thuộc một đường tròn. Ta có:
$$(YL, YB) \equiv (FL, FB) \equiv (FL, FA) \equiv (EL, EA) \equiv (EL, EC) \equiv (YL, YC) \pmod{\pi}.$$
Suy ra $Y, B, C$ thẳng hàng. Ta có:
$$(KL, KD) \equiv (IL, IA) \equiv (FL, FA) \equiv (FL, FB) \equiv (YL, YB) \equiv (YL, YD) \pmod{\pi}.$$
Điều đó có nghĩa $Y, L, K, D$ cùng thuộc một đường tròn.

Vì $Z$ là tâm đẳng phương của các đường tròn $(LFB), (LEC), (I)$ nên các điểm $Z, Y, L$ thẳng hàng. Vì $Z$ là tâm đẳng phương của các đường tròn $(LYDK), (LEC), (I)$ nên các điểm $Z, K, D$ thẳng hàng *(chú ý trục đẳng phương của $(LYDK)$ và $(I)$ là $KD$)*. Ta có:
$$(YZ, YD) \equiv (YL, YD) \equiv (KL, KD) \equiv (KI, KD) \equiv (DK, DI) \equiv (IA, ID) \pmod{\pi}.$$
Chú ý rằng $YD \perp ID$, suy ra $YZ \perp IA$. Do đó $YZ \perp ZD$ $(1)$.

Vì $IK^2 = IE^2 = \overline{IP} \cdot \overline{IX}$ (kết quả quen thuộc), nên $IK$ tiếp xúc với đường tròn $(XKP)$. Ta có:
$$(XK, XI) \equiv (KI, KP) \equiv (IL, IA) \equiv (XL, XA) \pmod{\pi}.$$
Điều đó có nghĩa $(XK, XL) \equiv (XI, XA) \equiv \dfrac{\pi}{2} \pmod{\pi}$ $(2)$.

Từ $(1)$ và $(2)$, ta có $(ZL, ZK) \equiv (XL, XK) \pmod{\pi}$. Suy ra $L, X, Z, K$ cùng thuộc một đường tròn. Khi đó:
$$(XL, XZ) \equiv (KL, KZ) \equiv (IL, IA) \equiv (XL, XA) \pmod{\pi}.$$
Vậy $Z, K, P$ thẳng hàng *(và $X, Z, A$ thẳng hàng)*.

Xét cực và đối cực qua đường tròn $(I)$. Với mỗi điểm $T$, kí hiệu $\Delta_T$ là đường đối cực của điểm $T$ đối với đường tròn $(I)$. Vì $\overline{IX} \cdot \overline{IP} = IE^2$, nên $X \in \Delta_P$. Mà $P \in EF \equiv \Delta_A$, nên $A \in \Delta_P$. Do đó $\Delta_P \equiv AX$.

Vì $Z \in AX \equiv \Delta_P$, nên $P \in \Delta_Z$. Chú ý rằng $EF, MN, \Delta_Z$ đồng quy, ta suy ra $P$ thuộc $MN$.

*Nhận xét.* 1) Đây là bài toán không khó nhưng chỉ có $8$ bạn tham gia giải; lời giải của một số bạn còn dài và phụ thuộc vào hình vẽ bởi không sử dụng góc định hướng. 2) Cả $8$ bạn gửi lời giải đến từ Hà Tĩnh, Quảng Bình, Bình Định, Kiên Giang và Bà Rịa – Vũng Tàu đều được biểu dương.

*Lưu Công Đông*

### Bài L1/554

*Một vật dao động điều hòa có đồ thị của vận tốc theo thời gian như hình dưới. Hãy viết phương trình của gia tốc của vật.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/558/figures/fig-07-l1.svg' | relative_url }}" alt="Đồ thị vận tốc theo thời gian Bài L1/554">
  <figcaption>Đồ thị $v(t)$ — Bài L1/554</figcaption>
</figure>

**Lời giải.** Phương trình dao động của vật có dạng $x = A\cos(\omega t + \varphi)$. Từ đồ thị ta xác định được:
$$v_{\max} = \omega A = 10\pi \text{ cm/s}.$$

Tại thời điểm $t = 0$ vật có vận tốc $v = 5\pi\sqrt{3}\text{ cm/s}$. Vì $v > 0$ và đang tăng dần, do vậy vật đang ở phía âm của hệ trục và chuyển động về vị trí cân bằng. Điều này nghĩa là khi $t = 0$, ta có:
$$\begin{cases} x = A\cos\varphi < 0 \\ v = -A\omega\sin\varphi = 5\pi\sqrt{3} > 0 \end{cases} \Rightarrow \begin{cases} \cos\varphi < 0 \\ \sin\varphi = -\dfrac{\sqrt{3}}{2} \end{cases} \Rightarrow \varphi = -\frac{2\pi}{3}.$$

Khi đó $x = -\dfrac{A}{2}$ theo chiều dương. Sau $\dfrac{1}{3}\text{ s}$, vật tới vị trí $x = 0$ và $v = v_{\max}$. Ta suy ra:
$$\frac{1}{3} = \frac{T}{12} \Rightarrow T = 4\text{ s} \Rightarrow \omega = \frac{2\pi}{T} = \frac{\pi}{2}\text{ (rad/s)}.$$

Từ $v_{\max} = \omega A = 10\pi \Rightarrow A = \dfrac{10\pi}{\omega} = 20\text{ cm}$. Suy ra phương trình dao động của vật:
$$x = 20\cos\left(\frac{\pi}{2}t - \frac{2\pi}{3}\right)\text{ (cm)}.$$

Phương trình gia tốc:
$$a = -5\pi^2\cos\left(\frac{\pi}{2}t - \frac{2\pi}{3}\right)\text{ (cm/s}^2\text{)}.$$

*Nhận xét.* Năm bạn học sinh đến từ Đồng Tháp, Thừa Thiên Huế, TP. Hồ Chí Minh, Tiền Giang và Đồng Nai đã có lời giải đúng cho đề ra kì này.

*Đinh Thị Thái Quỳnh*

### Bài L2/554

*Cho mạch điện xoay chiều như hình dưới. Biết điện trở thuần $R = 120\sqrt{3}\;\Omega$, điện trở thuần của cuộn dây $r = 30\sqrt{3}\;\Omega$. Điện áp hai đầu đoạn mạch có biểu thức $u_{AB} = U_0\cos 100\pi t$ (V), hiệu điện thế hiệu dụng giữa hai điểm $A, N$ là $U_{AN} = 300\text{ V}$ và giữa hai điểm $M, B$ là $U_{MB} = 60\sqrt{3}\text{ V}$. Điện áp tức thời $u_{AN}$ lệch pha $\dfrac{\pi}{2}$ so với $u_{MB}$. Viết biểu thức điện áp giữa hai đầu mạch.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/558/figures/fig-07-l2.svg' | relative_url }}" alt="Sơ đồ mạch điện xoay chiều Bài L2/554">
  <figcaption>Sơ đồ mạch điện — Bài L2/554</figcaption>
</figure>

**Lời giải.** Ta có:
$$\begin{cases} Z_{AN} = \dfrac{U_{AN}}{I} \\ Z_{MB} = \dfrac{U_{MB}}{I} \\ \tan\varphi_{AN} \cdot \tan\varphi_{MB} = -1 \end{cases} \Rightarrow \begin{cases} \sqrt{(r + R)^2 + Z_L^2} = \dfrac{U_{AN}}{I} \\ \sqrt{r^2 + (Z_L - Z_C)^2} = \dfrac{U_{MB}}{I} \\ \dfrac{Z_L}{R + r} \cdot \dfrac{Z_L - Z_C}{r} = -1 \end{cases}$$
$$\Rightarrow \begin{cases} \dfrac{\sqrt{(r + R)^2 + Z_L^2}}{\sqrt{r^2 + (Z_L - Z_C)^2}} = \dfrac{U_{AN}}{U_{MB}} \\ \dfrac{Z_L}{R + r} \cdot \dfrac{Z_L - Z_C}{r} = -1 \end{cases} \Rightarrow \begin{cases} \dfrac{\sqrt{(150\sqrt{3})^2 + Z_L^2}}{\sqrt{(30\sqrt{3})^2 + (Z_L - Z_C)^2}} = \dfrac{300}{60\sqrt{3}} \\ \dfrac{Z_L}{150\sqrt{3}} \cdot \dfrac{Z_L - Z_C}{30\sqrt{3}} = -1 \end{cases}$$
$$\Rightarrow \begin{cases} Z_L = 150\;\Omega \\ Z_C = 240\;\Omega \end{cases} \Rightarrow I = \frac{U_{AN}}{Z_{AN}} = 1\text{ A}$$
$$\Rightarrow U_0 = I \cdot Z_{AB}\sqrt{2} = \sqrt{2}\sqrt{(150\sqrt{3})^2 + (90)^2} = 60\sqrt{42}\text{ V}.$$

Suy ra biểu thức của điện áp giữa hai đầu đoạn mạch: $u = 60\sqrt{42}\cos(100\pi t)\text{ (V)}$.

*Nhận xét.* Hai bạn học sinh từ Đồng Tháp và Tiền Giang đã có lời giải đúng cho đề ra kì này.

*Nguyễn Xuân Quang*
