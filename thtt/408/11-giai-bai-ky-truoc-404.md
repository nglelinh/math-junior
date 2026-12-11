---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 404)"
slug: "11-giai-bai-ky-truoc-404"
section: "Giải bài kì trước"
author: "Ban Biên tập & Cộng tác viên THTT"
issue: 408
month: "06"
year: 2011
magazine_pages: "18–27"
pages: "18–27"
lang: vi
permalink: /thtt/408/11-giai-bai-ky-truoc-404/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/408/photos/header-giai-bai.webp' | relative_url }}" alt="Giải bài kỳ trước">
</figure>

### Bài T1/404

*Cho bảy số nguyên tố khác nhau $a, b, c, a + b + c, a + b - c, a - b + c, -a + b + c$, trong đó hai trong ba số $a, b, c$ có tổng bằng $800$. Gọi $d$ là hiệu giữa số lớn nhất và số nhỏ nhất trong bảy số đó. Tìm giá trị lớn nhất của $d$.*

**Lời giải.** Không mất tính tổng quát giả sử $a < b < c$. Số lớn nhất là $a + b + c$ và số nhỏ nhất là $a + b - c$, suy ra $d = (a + b + c) - (a + b - c) = 2c$. Do đó cần chọn số nguyên tố $c$ lớn nhất có thể. Cả $a, b, c$ đều lẻ (vì nếu $a = 2$ thì $c + b - a$ là số chẵn lớn hơn $2$, vô lí). Xét 3 trường hợp:

1. $a + b = 800$: do $a + b - c \ge 3$ nên $c \le 797$. Chọn $c = 797$ (nguyên tố), khi đó $a + b + c = 1597$ và $a + b - c = 3$ đều là số nguyên tố. Chọn $a = 13, b = 787$ thì $797 + a - b = 23$ và $797 + b - a = 1571$ đều nguyên tố, cho $d = 2c = 1594$.
2. $b + c = 800$: nếu $c = 797$ thì $b = 3$, mâu thuẫn $a < b$ (vì $a \ge 3$). Vậy $c < 797 \Rightarrow d < 1594$.
3. $a + c = 800$: nếu $c = 797$ thì $a = 3$, suy ra $b \ge 799 > c$, vô lí. Vậy $c < 797 \Rightarrow d < 1594$.

Vậy giá trị lớn nhất của $d$ là **$1594$**. $\blacksquare$

*Nhận xét (Việt Hải):* Hai bạn có lời giải đúng đầy đủ: Nguyễn Thị Thanh Hương (Bắc Ninh), Phạm Quang Huy (Nam Định).

### Bài T2/404

*Cho tam giác $ABC$ có đường trung tuyến $AM$, $AB = 2\,\text{cm}$, $AC = 4\,\text{cm}$ và $AM = \sqrt{3}\,\text{cm}$. Tính $\widehat{BAC}$, độ dài $BC$ và diện tích $\triangle ABC$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/408/figures/11-t2-404.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T2/404">
</figure>

**Lời giải.** Trên tia $AM$ lấy $D$ sao cho $M$ là trung điểm $AD$, suy ra $AD = 2\sqrt{3}\,\text{cm}$. Vì $\triangle AMB = \triangle DMC$ (c.g.c) nên $DC = AB = 2\,\text{cm}$ và $\widehat{MDC} = \widehat{MAB}$.

Trong $\triangle ADC$, ta có $DC^2 + AD^2 = 4 + 12 = 16 = AC^2$, nên $\triangle ADC$ vuông tại $D$, kéo theo $\widehat{MDC} = \widehat{MAB} = 90^\circ \quad (1)$.

Gọi $E$ là trung điểm $AC$ thì $DE = EC = DC = 2\,\text{cm}$, suy ra $\triangle DEC$ đều $\Rightarrow \widehat{DCE} = 60^\circ \Rightarrow \widehat{MAC} = 30^\circ \quad (2)$.

Từ $(1)$ và $(2)$ có $\widehat{BAC} = 90^\circ + 30^\circ = 120^\circ$.

Tam giác $AMB$ vuông tại $A$ nên $MB = \sqrt{AB^2 + AM^2} = \sqrt{7}\,\text{cm} \Rightarrow BC = 2\sqrt{7}\,\text{cm}$, và $S_{ABC} = 2 S_{AMB} = AB \cdot AM = 2\sqrt{3}\,\text{cm}^2$. $\blacksquare$

*Nhận xét (Nguyễn Xuân Bình):* Rất nhiều bạn học sinh lớp 6–7 ở Phú Thọ, Vĩnh Phúc, Thanh Hóa, Nghệ An, Hà Tĩnh, TP. Hồ Chí Minh, Quảng Ngãi, Hậu Giang giải đúng và ngắn gọn.

### Bài T3/404

*Tìm số tự nhiên $k$ lớn nhất sao cho $n^5 - 2011n$ chia hết cho $k$ với mọi $n \in \mathbb{N}$.*

**Lời giải.** Đặt $A_n = n^5 - 2011n = (n^5 - n) - 2010n$. Phân tích

$$A_n = (n - 2)(n - 1)n(n + 1)(n + 2) + 5(n - 1)n(n + 1) - 2010n.$$

Cả ba số hạng đều chia hết cho $30$ với mọi $n \in \mathbb{N}$, nên $A_n \;\vdots\; 30$. Mặt khác, $A_1 = -2010 = -2 \cdot 3 \cdot 5 \cdot 67$ và $A_2 = -3990 = -2 \cdot 3 \cdot 5 \cdot 7 \cdot 19$ có $\text{ƯCLN}(A_1, A_2) = 30$. Do đó $k_{\max} = 30$. $\blacksquare$

*Nhận xét (Trần Hữu Nam):* Các bạn có lời giải chặt chẽ đến từ Phú Thọ, Bắc Ninh, Hà Nội, Nghệ An, Hà Tĩnh.

### Bài T4/404

*Giải phương trình $(x^4 - 625)^2 - 100x^2 - 1 = 0 \quad (1)$.*

**Lời giải.**
- **Cách 1:** Biến đổi vế trái thành

$$(x^4 + 625)^2 - (50x^2 + 1)^2 = (x^4 - 50x^2 + 624)(x^4 + 50x^2 + 626) = (x^2 - 26)(x^2 - 24)\big((x^2 + 25)^2 + 1\big) = 0.$$

Vì $(x^2 + 25)^2 + 1 > 0$, phương trình tương đương với $x^2 = 26$ hoặc $x^2 = 24$, suy ra tập nghiệm là $\{-\sqrt{26}; -2\sqrt{6}; 2\sqrt{6}; \sqrt{26}\}$.

- **Cách 2:** Đặt $y = x^2 \ge 0$ và $a = 25$, PT trở thành $(y^2 - a^2)^2 - 4ay - 1 = (y - a - 1)(y - a + 1)\big((y + a)^2 + 1\big) = 0$, cho $y = 26$ hoặc $y = 24$. $\blacksquare$

*Nhận xét (Phạm Thị Bạch Ngọc):* Bạn Đỗ Thế Dương (9A, THCS Giao Yến, Nam Định) đã tổng quát hóa bài toán thành $a^{2n}(x^{4n} - b^{2n})^2 - 4a^n b^n c^n x^{2n} - c^{2n} = 0$. Nhiều bạn ở Vĩnh Phúc, Nghệ An, Bắc Ninh, Hà Nội, Hải Phòng, Quảng Bình, Quảng Ngãi, Hậu Giang, Đồng Tháp, Phú Thọ giải tốt.

### Bài T5/404

*Cho tam giác $ABC$ nhọn ($AB \ne AC$) nội tiếp $(O)$, trực tâm $H$. Đường thẳng $d$ bất kì đi qua $H$, $d'$ đối xứng $d$ qua $BC$. Xác định vị trí của $d$ để $d'$ tiếp xúc với $(O)$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/408/figures/11-t5-404.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T5/404">
</figure>

**Lời giải.** Gọi $K$ là giao điểm thứ hai của $AH$ với $(O)$. Dễ thấy $K$ đối xứng với $H$ qua $BC$, nên $K \in d'$. Do đó $d'$ tiếp xúc $(O)$ khi và chỉ khi $OK \perp d'$.

Gọi $G = OK \cap BC$. Vì phép đối xứng trục $BC$ biến $K \mapsto H$, $G \mapsto G$, $d' \mapsto d$ và bảo toàn góc nên $GK \perp d' \Leftrightarrow GH \perp d \quad (*)$.

Mặt khác hai tam giác $GHK$ và $OAK$ cân có chung đáy góc tại $K$, nên $HG \parallel AO$. Kết hợp $(*)$ suy ra $d'$ tiếp xúc $(O)$ khi và chỉ khi **$d \perp OA$**. $\blacksquare$

*Nhận xét (Phan Thị Minh Nguyệt):* Giả thiết $AB \ne AC$ thực ra không cần thiết; các điều kiện tương đương khác là $d$ tiếp xúc $(HBC)$ tại $H$ hoặc $d \parallel EF$ ($E, F$ là chân đường cao từ $B, C$). Các bạn có lời giải đúng đến từ Nghệ An, Quảng Ngãi, Thanh Hóa, Thái Bình.

### Bài T6/404

*Tìm hằng số $k$ lớn nhất sao cho $\dfrac{a^2}{b} + \dfrac{b^2}{c} + \dfrac{c^2}{a} \ge k(a^2 + b^2 + c^2)$ với mọi $a, b, c > 0$ thỏa mãn $a + b + c = 1$.*

**Lời giải.** Cho $a = b = c = \dfrac{1}{3}$ suy ra $k \le 3$. Ta chứng minh $k = 3$ thỏa mãn:

$$\frac{a^2}{b} + \frac{b^2}{c} + \frac{c^2}{a} \ge 3(a^2 + b^2 + c^2)$$

$$\Leftrightarrow \left(\frac{a^2}{b} - 2a + b\right) + \left(\frac{b^2}{c} - 2b + c\right) + \left(\frac{c^2}{a} - 2c + a\right) \ge 3(a^2 + b^2 + c^2) - (a + b + c)^2$$

$$\Leftrightarrow \frac{(a - b)^2}{b} + \frac{(b - c)^2}{c} + \frac{(c - a)^2}{a} \ge (a - b)^2 + (b - c)^2 + (c - a)^2.$$

Vì $a, b, c \in (0; 1)$ nên từng phân thức ở vế trái lớn hơn hoặc bằng số hạng tương ứng ở vế phải. Đẳng thức xảy ra khi $a = b = c = \dfrac{1}{3}$. Vậy $k_{\max} = 3$. $\blacksquare$

*Nhận xét (Nguyễn Thanh Hồng):* Tuyên dương các bạn nhỏ tuổi giải tốt ở Hà Nội, Vĩnh Phúc, Thái Bình, Nghệ An, Bắc Ninh.

### Bài T7/404

*Cho tam giác $ABC$ nội tiếp $(O)$, trọng tâm $G$; $D, E, F$ là tâm ngoại tiếp các tam giác $GBC, GCA, GAB$. Chứng minh $O$ là trọng tâm tam giác $DEF$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/408/figures/11-t7-404.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T7/404">
</figure>

**Lời giải.** Xét trường hợp $\triangle ABC$ nhọn (tù/vuông tương tự). Vì $G$ là trọng tâm $\triangle ABC$ nên $S_{AGB} = S_{AGC}$, kéo theo

$$\frac{\sin\widehat{GAB}}{\sin\widehat{GAC}} = \frac{AC}{AB} = \frac{\sin\widehat{ABC}}{\sin\widehat{ACB}}.$$

Do $OD \perp BC, OE \perp CA, OF \perp AB$ nên $\sin\widehat{ABC} = \sin\widehat{DOF}$ và $\sin\widehat{ACB} = \sin\widehat{DOE}$, suy ra $\dfrac{\sin\widehat{GAB}}{\sin\widehat{GAC}} = \dfrac{\sin\widehat{DOF}}{\sin\widehat{DOE}} \quad (1)$.

Mặt khác, $OF \perp AB, OE \perp AC, EF \perp AG$ nên $\dfrac{\sin\widehat{GAB}}{\sin\widehat{GAC}} = \dfrac{\sin\widehat{OFE}}{\sin\widehat{OEF}} = \dfrac{OE}{OF} \quad (2)$.

Từ $(1)$ và $(2)$ suy ra $OE \cdot OD \sin\widehat{DOE} = OF \cdot OD \sin\widehat{DOF}$, tức $S_{DOE} = S_{DOF}$. Tương tự $S_{DOE} = S_{EOF}$, suy ra $O$ là trọng tâm tam giác $DEF$. $\blacksquare$

*Nhận xét (Hồ Quang Vinh):* Nhiều bạn còn giải bằng định lí Con nhím hoặc chỉ ra $G$ là điểm Lemoine của $\triangle DEF$. Rất đông bạn ở Hà Nội, Phú Thọ, Bắc Ninh, Hà Nam, Hải Dương, Nam Định, Thái Bình, Thanh Hóa, Nghệ An, Hà Tĩnh, Đà Nẵng, Bình Định giải gọn đẹp.

### Bài T8/404

*Giải phương trình $\sqrt[3]{\cos 5x + 2\cos x} - \sqrt[3]{2\cos 5x + \cos x} = 2\sqrt[3]{\cos x}(\cos 4x - \cos 2x)$.*

**Lời giải.** Dùng các công thức $\cos 5x = 16\cos^5 x - 20\cos^3 x + 5\cos x$ và $\cos 4x = 8\cos^4 x - 8\cos^2 x + 1$, phương trình trở thành

$$\sqrt[3]{\cos x(16\cos^4 x - 20\cos^2 x + 7)} - \sqrt[3]{\cos x(32\cos^4 x - 40\cos^2 x + 11)} = 2\sqrt[3]{\cos x}(8\cos^4 x - 10\cos^2 x + 2) \quad (1)$$

- Nếu $\cos x = 0 \Leftrightarrow x = \dfrac{\pi}{2} + k\pi$ ($k \in \mathbb{Z}$): thỏa mãn.
- Nếu $\cos x \ne 0$: chia hai vế cho $\sqrt[3]{\cos x}$ và đặt $a = \sqrt[3]{16\cos^4 x - 20\cos^2 x + 7}$, $b = \sqrt[3]{32\cos^4 x - 40\cos^2 x + 11}$, ta có hệ

$$\begin{cases} b^3 = 2a^3 - 3 \\ a - b = b^3 - a^3. \end{cases}$$

Phương trình thứ hai kéo theo $a = b$ (vì nếu $a \ne b$ thì hai vế trái dấu). Kết hợp phương trình thứ nhất được $a^3 = b^3 = 3$, suy ra $16\cos^4 x - 20\cos^2 x + 4 = 0 \Leftrightarrow \cos^2 x = 1$ hoặc $\cos^2 x = \dfrac{1}{4}$, tức $x = \dfrac{k\pi}{3}$ ($k \in \mathbb{Z}$).

Vậy nghiệm của phương trình là $x = \dfrac{\pi}{2} + k\pi$ hoặc $x = \dfrac{k\pi}{3}$ ($k \in \mathbb{Z}$). $\blacksquare$

*Nhận xét (Nguyễn Anh Dũng):* Có thể đặt $t = \dfrac{\cos 5x}{\cos x} - 1$ để suy ra ngay $t = 0 \Rightarrow \cos 5x = \cos x$. Các bạn giải tốt đến từ Hưng Yên, Bắc Giang, Quảng Nam, Bình Định, Quảng Bình, Hậu Giang, Bến Tre.

### Bài T9/404

*Cho $x \ge 1, y \ge 2, z \ge 3$ thỏa mãn $\dfrac{x^2 - x + 1}{x + \sqrt{x - 1}} + \dfrac{y^2 - y + 2}{y + \sqrt{y - 2}} + \dfrac{z^2 - z + 3}{z + \sqrt{z - 3}} = 12$. Tìm GTLN và GTNN của $f(x, y, z) = x + y + z$.*

**Lời giải.** Đặt $a = \sqrt{x - 1} \ge 0$, $b = \sqrt{y - 2} \ge 0$, $c = \sqrt{z - 3} \ge 0$. Khi đó

$$\frac{x^2 - x + 1}{x + \sqrt{x - 1}} = x - \sqrt{x - 1} = a^2 - a + 1$$

và tương tự cho $y, z$. Do đó giả thiết trở thành $(a^2 + b^2 + c^2) - (a + b + c) + 6 = 12$, hay $(a^2 + b^2 + c^2) - (a + b + c) = 6$, còn $f(x, y, z) = a^2 + b^2 + c^2 + 6$.

Đặt $g = a^2 + b^2 + c^2$. Vì $\sqrt{g} \le a + b + c \le \sqrt{3g}$:
- $6 = g - (a + b + c) \le g - \sqrt{g} \Leftrightarrow (\sqrt{g} - 3)(\sqrt{g} + 2) \ge 0 \Rightarrow \sqrt{g} \ge 3 \Rightarrow g \ge 9 \Rightarrow f \ge 15$. Đẳng thức xảy ra khi $(x; y; z) \in \{(10; 2; 3), (1; 11; 3), (1; 2; 12)\}$.
- $6 = g - (a + b + c) \ge g - \sqrt{3g} \Leftrightarrow (\sqrt{g} - 2\sqrt{3})(\sqrt{g} + \sqrt{3}) \le 0 \Rightarrow g \le 12 \Rightarrow f \le 18$. Đẳng thức xảy ra khi $a = b = c = 2$, tức $(x; y; z) = (5; 6; 7)$.

Vậy $\max f = 18$ và $\min f = 15$. $\blacksquare$

*Nhận xét (Nguyễn Minh Đức):* Đề gốc in ở số 404 bị sơ suất hệ số nên vô nghiệm; lời giải trên áp dụng cho đề đã đính chính.

### Bài T10/404

*Cho dãy $(x_n)$ với $x_1 = \dfrac{5}{2}$ và $x_{n+1} = \sqrt{x_n^3 - 12x_n + \dfrac{20n + 21}{n + 1}}$ ($n \in \mathbb{N}^*$). Chứng minh dãy có giới hạn và tìm giới hạn đó.*

**Lời giải.** *(Theo bạn Nguyễn Minh, 10T, THPT chuyên Nguyễn Trãi, Hải Dương).*

- **Chứng minh $x_n > 2$ bằng quy nạp:** $x_1 = \dfrac{5}{2} > 2$. Nếu $x_n > 2$ thì $x_{n+1}^2 - 4 = (x_n + 4)(x_n - 2)^2 + \dfrac{1}{n + 1} > 0 \Rightarrow x_{n+1} > 2$.
- **Chứng minh $(x_n)$ giảm:** $x_2^2 < x_1^2$ đúng. Nếu $2 < x_n < x_{n-1}$ thì

$$x_{n+1}^2 - x_n^2 = (x_n - x_{n-1})(x_n^2 + x_n x_{n-1} + x_{n-1}^2 - 12) + \left(\frac{1}{n + 1} - \frac{1}{n}\right) < 0 \Rightarrow x_{n+1} < x_n.$$

Dãy giảm và bị chặn dưới bởi $2$ nên có giới hạn $a \in \left[2; \dfrac{5}{2}\right)$. Qua giới hạn được $a = \sqrt{a^3 - 12a + 20} \Leftrightarrow (a - 2)(a^2 + a - 10) = 0$. Chỉ có $a = 2$ thuộc $\left[2; \dfrac{5}{2}\right)$. Vậy $\lim x_n = 2$. $\blacksquare$

*Nhận xét (Đặng Hùng Thắng):* Các bạn giải tốt đến từ Nghệ An, Hưng Yên, Quảng Trị, Quảng Nam, Thái Bình, Bắc Ninh, Phú Thọ.

### Bài T11/404

*Tìm tất cả các hàm $f: \mathbb{R} \to (0; 2011]$ thỏa mãn $f(x) \le 2011\left(2 - \dfrac{2011}{f(y)}\right)$ với mọi $x > y$.*

**Lời giải.** *(Theo bạn Trần Thị Hồng Nhung, 11 Toán 1, THPT chuyên Lê Hồng Phong, Nam Định).*

BĐT đã cho viết lại thành $\dfrac{f(x)}{2011} + \dfrac{2011}{f(y)} \le 2$ với mọi $x > y \quad (1)$. Mặt khác, theo BĐT Cauchy cho hai số dương:

$$\frac{f(x)}{2011} + \frac{2011}{f(y)} \ge 2\sqrt{\frac{f(x)}{f(y)}} \qquad (2)$$

Từ $(1)$ và $(2)$ suy ra $f(x) \le f(y)$ với mọi $x > y$, tức $f$ là hàm giảm trên $\mathbb{R}$. Do đó với mọi $x > y$:

$$f(x) \le 2011\left(2 - \frac{2011}{f(y)}\right) \le 2011\left(2 - \frac{2011}{f(x)}\right) \Leftrightarrow \big(f(x) - 2011\big)^2 \le 0 \Leftrightarrow f(x) = 2011.$$

Vậy hàm duy nhất thỏa mãn là $f(x) \equiv 2011$. $\blacksquare$

*Nhận xét (Nguyễn Văn Mậu):* Nhiều bạn giải tốt đến từ Bắc Giang, Bắc Ninh, Vĩnh Phúc, Nam Định, Hải Dương, Hòa Bình, Hưng Yên, Thái Bình, Thanh Hóa, Nghệ An, Quảng Nam, Phú Yên.

### Bài T12/404

*Cho bốn điểm $A_1, A_2, A_3, A_4$ (không có ba điểm nào thẳng hàng) và điểm $M$ sao cho năm điểm này không cùng thuộc một đường tròn. Gọi $T_i$ là tam giác tạo bởi ba điểm khác $A_i$, và $C_i$ là đường tròn (hoặc đường thẳng) đi qua ba hình chiếu vuông góc của $M$ lên ba cạnh của $T_i$. Chứng minh bốn đường $C_1, C_2, C_3, C_4$ đồng quy.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/408/figures/11-t12-404.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T12/404">
</figure>

**Lời giải.** Nhắc lại định lí Simson: hình chiếu của $M$ lên ba cạnh $\triangle ABC$ thẳng hàng khi và chỉ khi $M \in (ABC)$. Vì $M, A_1, A_2, A_3, A_4$ không đồng viên nên có không quá một đường $C_i$ là đường thẳng; giả sử $C_1, C_2$ là đường tròn.

Gọi $H_{ij}$ là hình chiếu của $M$ lên $A_i A_j$. Khi đó $C_1, C_2$ cùng qua $H_{34}$; gọi $N$ là giao điểm thứ hai của $C_1$ và $C_2$.

Các bộ năm điểm $(M, A_1, H_{12}, H_{13}, H_{14})$, $(M, A_2, H_{23}, H_{24}, H_{12})$, $(M, A_3, H_{34}, H_{13}, H_{23})$ đều đồng viên. Dùng góc định hướng theo $\pmod \pi$:

$$(NH_{24}, NH_{14}) \equiv (NH_{24}, NH_{34}) + (NH_{34}, NH_{14}) \equiv (H_{23}H_{24}, H_{23}H_{34}) + (H_{13}H_{34}, H_{13}H_{14})$$

$$\equiv (H_{23}H_{24}, H_{23}M) + (H_{23}M, H_{23}H_{34}) + (H_{13}H_{34}, H_{13}M) + (H_{13}M, H_{13}H_{14})$$

$$\equiv (H_{12}H_{24}, H_{12}M) + (H_{13}M, H_{13}H_{34}) + (H_{13}H_{34}, H_{13}M) + (H_{12}M, H_{12}H_{14}) \equiv (H_{12}H_{24}, H_{12}H_{14}) \pmod\pi.$$

Do đó $N \in C_3$. Tương tự $N \in C_4$. Vậy bốn đường $C_1, C_2, C_3, C_4$ cùng đi qua $N$. $\blacksquare$

*Nhận xét (Nguyễn Minh Hà):* Chỉ có hai bạn giải đúng và không phụ thuộc hình vẽ: Lê Văn Tuấn Anh (Thanh Hóa) và Trần Minh Bảo (Bình Định).

### Bài L1/404

*Một quả cầu nhỏ đàn hồi nằm ở chân $A$ của cái nêm vuông cân $AOB$ ($OA = OB = l$) cố định (bỏ qua ma sát, va chạm với nêm tuyệt đối đàn hồi). Cần truyền vận tốc $v_0$ dọc mặt $AO$ bằng bao nhiêu để quả cầu rơi đúng điểm $B$?*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/408/figures/11-l1-404.svg' | relative_url }}" alt="Hình vẽ lời giải Bài L1/404 — Quả cầu trên nêm vuông cân AOB">
</figure>

**Lời giải.** Tại đỉnh $O$, vận tốc quả cầu là $v = \sqrt{v_0^2 - \sqrt{2}gl} \quad (1)$. Chọn hệ trục $Oxy$ như hình vẽ: $a_x = g\sin 45^\circ = \dfrac{g}{\sqrt{2}}$, $a_y = -g\cos 45^\circ = -\dfrac{g}{\sqrt{2}}$. Thời gian giữa hai lần va chạm liên tiếp với mặt $OB$ là

$$T = \frac{2v}{|a_y|} = \frac{2\sqrt{2}\sqrt{v_0^2 - \sqrt{2}gl}}{g} \qquad (2)$$

Gọi $n \in \mathbb{N}^*$ là số lần va chạm để quả cầu chạm đúng $B$:

$$l = \frac{1}{2}a_x (nT)^2 = \frac{g}{2\sqrt{2}}(nT)^2 \qquad (3)$$

Từ $(2)$ và $(3)$ rút ra

$$v_0 = \frac{1}{n}\sqrt{\frac{gl(4n^2 + 1)}{2\sqrt{2}}}. \quad \blacksquare$$

*Nhận xét (Nguyễn Xuân Quang):* Các bạn giải tốt đến từ Nam Định, Nghệ An, Quảng Ngãi, Gia Lai, Đồng Nai, TP. Hồ Chí Minh, Đồng Tháp.

### Bài L2/404

*Ba điểm $A, B, C$ nằm trên trục chính $xy$ của thấu kính $L$ với $AB = m = 36\,\text{cm}$, $BC = n = 9\,\text{cm}$. Vật sáng tại $A$ cho ảnh tại $B$; vật sáng tại $B$ cho ảnh tại $C$. Hỏi $L$ là thấu kính hội tụ hay phân kì và tìm tiêu cự $f$?*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/408/figures/11-l2-404.svg' | relative_url }}" alt="Hình vẽ lời giải Bài L2/404 — Trục chính xy của thấu kính">
</figure>

**Lời giải.**
1. *Nếu $L$ là thấu kính hội tụ:* Do tính thuận nghịch ánh sáng, $B$ và $C$ phải là ảnh ảo nên quang tâm $O$ nằm bên trái $A$ (đặt $OA = d > 0$). Từ $\dfrac{1}{f} = \dfrac{1}{d} - \dfrac{1}{d + m} = \dfrac{1}{d + m} - \dfrac{1}{d + m + n}$ rút ra $(n - m)d = (n + m)m > 0 \Rightarrow n > m$, mâu thuẫn vì $n = 9 < m = 36$. Loại.
2. *Nếu $L$ là thấu kính phân kì:* Ảnh ảo gần thấu kính hơn vật nên quang tâm $O'$ nằm bên phải $C$. Ta có

$$\frac{1}{f} = \frac{1}{m + n + O'C} - \frac{1}{n + O'C} = \frac{1}{n + O'C} - \frac{1}{O'C} \implies O'C = \frac{(m + n)n}{m - n} = \frac{45 \cdot 9}{27} = 15\,\text{cm}.$$

Thay vào công thức thấu kính được $f = -40\,\text{cm}$. Vậy $L$ là **thấu kính phân kì** có tiêu cự $f = -40\,\text{cm}$. $\blacksquare$

*Nhận xét (Nguyễn Văn Thuận):* Các bạn giải tốt đến từ Hà Nam, Thanh Hóa, Quảng Ninh, Quảng Ngãi, Nam Định, Đồng Tháp, Bình Định, Vĩnh Phúc, Bắc Ninh, Nghệ An.
