---
layout: thtt_article
title: "Giải bài kỳ trước (Bài T1/549 – T12/549, L1/549 – L2/549)"
slug: "07-giai-bai-ky-truoc-549"
section: "Giải bài kỳ trước"
author: "Nhiều tác giả"
issue: 553
month: 7
year: 2023
magazine_pages: "27–37"
lang: vi
permalink: /thtt/553/07-giai-bai-ky-truoc-549/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/553/photos/sec-giai-bai.webp' | relative_url }}" alt="Chuyên mục Giải bài kỳ trước">
</figure>

### Bài T1/549
*Tìm các bộ số tự nhiên $(a, b, c, d)$ thỏa mãn: $a > b > c > d$; $b + c + d$ chia hết cho $a$; $2a + c$ chia hết cho $b + d$ và $\text{ƯCLN}(b + d, c) = 1$.*

**Lời giải.** Từ giả thiết $a > b > c > d \ge 0$ suy ra $c \ge 1$, $b \ge 2$, $a \ge 3$, do đó $b + c + d < 3a$ và $b - d = (b - c) + (c - d) \ge 1 + 1 = 2$.

Từ $b + c + d < 3a$ và $b + c + d$ chia hết cho $a$ suy ra: hoặc $b + c + d = a$, hoặc $b + c + d = 2a$.

- **Nếu $b + c + d = a$** thì $2a + c = 2(b + c + d) + c = 2(b + d) + 3c$, mà $2a + c$ chia hết cho $b + d$ nên $3c$ chia hết cho $b + d$. Do $(b + d, c) = 1$ nên $3$ phải chia hết cho $b + d$. Từ đó $b + d = 3$ và do $b - d \ge 2$ nên chỉ có thể là $b = 3$ và $d = 0$.
  - Khi $c = 1$ thì $a = b + c + d = 4$ và $2a + c = 9$ nên $2a + c$ chia hết cho $b + d = 3$, còn $(b + d, c) = (3, 1) = 1$, thỏa mãn.
  - Khi $c = 2$ thì $a = b + c + d = 5$ và $2a + c = 12$ nên $2a + c$ chia hết cho $b + d = 3$, còn $(b + d, c) = (3, 2) = 1$, thỏa mãn.
- **Nếu $b + c + d = 2a$** thì $2a + c = (b + c + d) + c = b + d + 2c$, mà $2a + c$ chia hết cho $b + d$ nên $2c$ chia hết cho $b + d$. Do $(b + d, c) = 1$ thì $2$ phải chia hết cho $b + d$. Từ đó $b + d = 2$ và do $b - d \ge 2$ nên chỉ có thể là $b = 2$ và $d = 0$. Lúc đó $c = 1$ và $2a = b + c + d = 3$, suy ra số $a$ không là số nguyên.

Vậy bài toán có hai nghiệm là: $a = 4, b = 3, c = 1, d = 0$ và $a = 5, b = 3, c = 2, d = 0$.

*Nhận xét.* Ghi nhận 5 bạn học sinh lớp 6 tại Nghệ An, TP. Hồ Chí Minh và Cần Thơ gửi lời giải đúng. — **Nguyễn Việt Hải**

---

### Bài T2/549
*Cho $x, y, z$ là các số nguyên thỏa mãn đẳng thức $xy + yz + zx = -7$. Chứng minh $A = (x^2 + 2yz + 7)(y^2 + 2zx + 7)(-z^2 - 2xy - 7)$ là một số chính phương.*

**Lời giải.** Ta có:
$$x^2 + 2yz + 7 = x^2 + 2yz - (xy + yz + zx) = x^2 - x(y + z) + yz = (x - y)(x - z).$$

Tương tự: $y^2 + 2zx + 7 = (y - x)(y - z)$ và $-z^2 - 2xy - 7 = -(z - y)(z - x) = (y - z)(z - x)$.

Từ đó có:
$$A = (x^2 + 2yz + 7)(y^2 + 2zx + 7)(-z^2 - 2xy - 7) = (x - y)(x - z)(y - x)(y - z)(y - z)(z - x) = \left[(x - y)(y - z)(z - x)\right]^2$$
là một số chính phương.

*Nhận xét.* Nhiều bạn học sinh THCS đến từ Hưng Yên, TP. Hồ Chí Minh, Nghệ An, Quảng Trị và Phú Thọ đã gửi lời giải đúng. — **Vũ Đình Hòa**

---

### Bài T3/549
*Cho $a, b, c$ là các số nguyên tố lớn hơn $3$. Chứng minh*
$$(a - b)^{3n} + (b - c)^{3n} + (c - a)^{3n} \;\vdots\; 72$$
*với mọi số tự nhiên lẻ $n$.*

**Lời giải.** Gọi $A = (a - b)^{3n} + (b - c)^{3n} + (c - a)^{3n}$.

Đặt $x = a - b, y = b - c, z = c - a$ thì $x + y + z = 0$.

Suy ra $z = -(x + y)$ và từ đó $A = x^{3n} + y^{3n} + z^{3n}$.

Vì $n$ lẻ nên $x^{3n} + y^{3n}$ chia hết cho $x^3 + y^3 = (x + y)^3 - 3xy(x + y) = -z^3 + 3xyz$.

Vì $a, b, c$ là các số nguyên tố lớn hơn $3$ nên ba số này không chia hết cho $3$. Theo nguyên lý Dirichlet, tồn tại hai số có cùng số dư khi chia cho $3$. Không mất tính tổng quát, có thể giả sử $c, a$ có cùng số dư khi chia cho $3$, dẫn tới $z$ chia hết cho $3$. Do vậy, $x^3 + y^3$ chia hết cho $9$. Từ đó, $A$ chia hết cho $9$.

Mặt khác vì $a, b, c$ là các số nguyên tố lớn hơn $3$ nên cả ba số này đều lẻ, kéo theo $a - b, b - c, c - a$ là các số chẵn tức là $x, y, z$ đều chẵn. Suy ra $x^3, y^3, z^3$ đều chia hết cho $8$, dẫn tới $A$ chia hết cho $8$.

Từ các chứng minh trên với chú ý $(8, 9) = 1$ nên $A$ chia hết cho $72$.

*Nhận xét.* Bài toán này cơ bản và có nhiều bạn tham gia giải, tuy nhiên một số bạn giải quá dài. Khi giải bài toán này, các bạn chú ý tính chất $a^n + b^n$ chia hết cho $a + b$ với mọi số tự nhiên $n$ lẻ và $a, b$ nguyên thỏa mãn $a + b \neq 0$. Ngoài ra ta cũng có $a^n - b^n$ chia hết cho $a - b$ với mọi số tự nhiên $n$ và $a, b$ nguyên phân biệt. Nhiều bạn học sinh từ Nghệ An, Hà Nội, Phú Thọ, TP. Hồ Chí Minh, Sơn La và Cần Thơ đã có lời giải đúng. — **Nguyễn Tiến Lâm**

---

### Bài T4/549
*Cho tam giác $ABC$ vuông tại $A$ ($AB < AC$) đường cao $AH$ và trung tuyến $AM$. Gọi $I$ là trung điểm của $AH$, đường thẳng $BI$ cắt $AM$ tại $P$, qua $P$ kẻ $PK$ vuông góc với $BC$ ($K$ thuộc $BC$). Chứng minh rằng $KC = 2PM$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/553/figures/fig-07-t4.svg' | relative_url }}" alt="Hình vẽ Bài T4/549">
  <figcaption>Hình vẽ Bài T4/549</figcaption>
</figure>

**Cách 1.** Áp dụng hệ quả định lí Thales cho tam giác $AMH$ ta có:
$$\frac{MP}{MA} = \frac{MK}{MH} = \frac{PK}{AH} = \frac{PK}{2IH}. \quad (1)$$

Áp dụng định lí Thales cho tam giác $BKP$ ta có:
$$\frac{PK}{IH} = \frac{KB}{HB}. \quad (2)$$

Từ $(1), (2)$ ta có:
$$\frac{MP}{MA} = \frac{KB + KM}{MH + 2BH} = \frac{MB}{MB + HB} = \frac{BC}{2(MB + HB)} = \frac{KB}{2HB} = \frac{BC - KB}{2(MB + HB) - 2HB} = \frac{KC}{2MA}.$$

Từ đó suy ra $\frac{MP}{MA} = \frac{KC}{2MA}$. Suy ra $KC = 2PM$. Bài toán chứng minh xong.

**Cách 2.** Kẻ $HD \parallel AM$ ($D \in BP$). Áp dụng hệ quả định lí Thales ta có: $\frac{HD}{AP} = \frac{IH}{IA} = 1$, suy ra $AP = HD$.

Áp dụng định lí Thales ta có: $\frac{MP}{PA} = \frac{MP}{HD} = \frac{MB}{HB}$.

Lại có $\frac{MP}{PA} = \frac{MK}{KH}$. Từ đó suy ra:
$$\frac{MP}{PA} = \frac{MK}{KH} = \frac{MB}{BH} = \frac{MK + MB}{KH + BH} = \frac{KC}{KB}.$$

Suy ra: $\frac{MP}{MP + PA} = \frac{KC}{KC + KB} \iff \frac{MP}{MA} = \frac{KC}{BC}$.

Mà $BC = 2MA$ nên $KC = 2MP$.

*Nhận xét.* Nhiều bạn học sinh tại Nghệ An, Phú Thọ, TP. Hồ Chí Minh và Sơn La có lời giải tốt. — **Nguyễn Thanh Hồng**

---

### Bài T5/549
*Giải phương trình*
$$(x^2 + 6x + 10)^2 + (x + 3)(3x^2 + 20x + 36) = 0.$$

**Lời giải.** Đặt $t = x + 3 \Rightarrow 3x^2 + 20x + 36 = 3(x + 3)^2 + 2(x + 3) + 3 = 3t^2 + 2t + 3$.

Phương trình trở thành:
$$\begin{aligned}
(t^2 + 1)^2 + t(3t^2 + 2t + 3) &= 0 \\
\iff t^4 + 3t^3 + 4t^2 + 3t + 1 &= 0 \quad (*) \\
\iff t^2(t^2 + t + 1) + 2t(t^2 + t + 1) + t^2 + t + 1 &= 0 \\
\iff (t + 1)^2(t^2 + t + 1) &= 0 \\
\iff t = -1, \quad \text{vì } t^2 + t + 1 &= \left(t + \frac{1}{2}\right)^2 + \frac{3}{4} > 0.
\end{aligned}$$

Ta được $x + 3 = -1 \iff x = -4$, thỏa mãn bài toán. Vậy phương trình đã cho có nghiệm duy nhất $x = -4$.

*Nhận xét.*
1) Có thể giải bài toán bằng cách: Đặt $a = x^2 + 6x + 10; b = x + 3$ khi đó $3x^2 + 20x + 36 = 3a + 2b$, phương trình trở thành: $a^2 + b(3a + 2b) = 0 \iff (a + b)(a + 2b) = 0$.
2) Nhận thấy $t = 0$ không thỏa mãn $(*)$. Với $t \neq 0$, chia cả hai vế của phương trình này cho $t^2$ ta được: $t^2 + \frac{1}{t^2} + 3\!\left(t + \frac{1}{t}\right) + 4 = 0$. Đặt $a = t + \frac{1}{t}$, ta có $|a| \ge 2$; $t^2 + \frac{1}{t^2} = a^2 - 2$, ta được phương trình $a^2 + 3a + 2 = 0$.

Rất nhiều bạn học sinh THCS tại Hà Nội, Quảng Trị, Phú Thọ, TP. Hồ Chí Minh, Nghệ An, Hà Tĩnh và Sơn La gửi bài giải tốt. — **Nguyễn Anh Dũng**

---

### Bài T6/549
*Cho $a, b, c$ với $a < b < c$ là ba nghiệm của phương trình $x^3 - 3x + 1 = 0$. Chứng minh rằng $\frac{a}{b} + \frac{b}{c} + \frac{c}{a} = -6$.*

**Lời giải.** Áp dụng định lí Viète đối với phương trình bậc ba một ẩn, ta có:
$$a + b + c = 0; \quad ab + bc + ca = -3; \quad abc = -1.$$

**Cách 1.** Đặt $A = \frac{a}{b} + \frac{b}{c} + \frac{c}{a}$; $B = \frac{b}{a} + \frac{a}{c} + \frac{c}{b}$, ta có:
$$A + B = \frac{a + c}{b} + \frac{b + a}{c} + \frac{c + b}{a} = \frac{-b}{b} + \frac{-c}{c} + \frac{-a}{a} = -3.$$
$$AB = 3 + \frac{a^2}{bc} + \frac{c^2}{ab} + \frac{b^2}{ac} + \frac{bc}{a^2} + \frac{ab}{c^2} + \frac{ac}{b^2} = 3 - (a^3 + b^3 + c^3) + b^3 c^3 + c^3 a^3 + a^3 b^3 \quad (\text{do } abc = -1).$$

Vì $a, b, c$ là ba nghiệm của phương trình $x^3 - 3x + 1 = 0$ nên $a^3 = 3a - 1$; $b^3 = 3b - 1$; $c^3 = 3c - 1$. Suy ra:
$$a^3 + b^3 + c^3 = 3(a + b + c) - 3 = 3\cdot 0 - 3 = -3;$$
$$a^3 b^3 = 9ab - 3a - 3b + 1; \quad b^3 c^3 = 9bc - 3b - 3c + 1; \quad a^3 c^3 = 9ac - 3a - 3c + 1.$$

Do đó: $b^3 c^3 + c^3 a^3 + a^3 b^3 = 9(ab + bc + ca) - 6(a + b + c) + 3 = 9\cdot(-3) + 3 = -24$.

Vậy $AB = 3 + 3 - 24 = -18$.

Từ $A + B = -3$ và $AB = -18$, suy ra $A$ và $B$ là nghiệm của phương trình $y^2 + 3y - 18 = 0 \quad (1)$. Phương trình $(1)$ có hai nghiệm $y_1 = -6$; $y_2 = 3$.

Lại có: $A - B = \frac{(a - b)(b - c)(c - a)}{abc} = -(a - b)(b - c)(c - a) < 0$ (do $a < b < c$), nên $A < B \quad (2)$.

Từ $(1)$ và $(2)$ suy ra $A = -6$ (đpcm).

**Cách 2.** Dễ thấy các nghiệm của phương trình đã cho thuộc $[-2; 2]$. Đặt $x = 2\cos t$ (với $t \in [0; \pi]$), ta có:
$$8\cos^3 t - 6\cos t + 1 = 0 \iff 4\cos^3 t - 3\cos t = -\frac{1}{2} \iff \cos 3t = -\frac{1}{2} \iff t = \pm\frac{2\pi}{9} + k\frac{2\pi}{3} \; (k \in \mathbb{Z}).$$

Do $t \in [0; \pi]$ nên có ba nghiệm: $t_1 = \frac{2\pi}{9}; t_2 = \frac{4\pi}{9}; t_3 = \frac{8\pi}{9}$.

Vì $a < b < c$ nên $a = 2\cos\frac{8\pi}{9}; \; b = 2\cos\frac{4\pi}{9}; \; c = 2\cos\frac{2\pi}{9}$.

Kết hợp với công thức hạ bậc, ta có: $a^2 = 2 + c$; $b^2 = 2 + a$; $c^2 = 2 + b$.

Suy ra:
$$\frac{a}{b} + \frac{b}{c} + \frac{c}{a} = \frac{a^2 c + b^2 a + c^2 b}{abc} = \frac{(2+c)c + (2+a)a + (2+b)b}{abc} = \frac{2(a+b+c) + (a+b+c)^2 - 2(ab+bc+ca)}{abc} = \frac{2\cdot 0 + 0^2 - 2\cdot(-3)}{-1} = -6.$$

*Nhận xét.* Đa số các bạn gửi bài đều giải theo một trong hai cách trên. Tuyên dương các bạn có lời giải chặt chẽ và ngắn gọn đến từ Hà Tĩnh, TP. Hồ Chí Minh, Đà Nẵng, Bình Định, Sóc Trăng và Thừa Thiên Huế. — **Phạm Thị Bạch Ngọc**

---

### Bài T7/549
*Giải hệ phương trình*
$$\begin{cases} x^3 y^3 \left(\dfrac{x^3 y^3 + 1}{2}\right) = \left(\dfrac{xy + 1}{2}\right)^9 & (1) \\ 9^x + 4^{\frac{1}{x}} = 70x - 57\sqrt{xy}. & (2) \end{cases}$$

**Lời giải.** Điều kiện: $xy \ge 0$. Khi đó, áp dụng bất đẳng thức Cauchy ta có:
$$\begin{aligned}
x^3 y^3 \cdot \frac{x^3 y^3 + 1}{2} &= xy \cdot xy \cdot xy \cdot (x^2 y^2 - xy + 1)\cdot \frac{xy + 1}{2} \\
&\le \left(\frac{xy + xy + xy + x^2 y^2 - xy + 1}{4}\right)^4 \cdot \frac{xy + 1}{2} \\
&= \left(\frac{(xy + 1)^2}{4}\right)^4 \cdot \frac{xy + 1}{2} = \left(\frac{xy + 1}{2}\right)^9.
\end{aligned}$$

Từ phương trình $(1)$ suy ra dấu đẳng thức trong bất đẳng thức trên phải xảy ra $\iff x^2 y^2 - xy + 1 = xy \iff xy = 1 \Rightarrow y = \frac{1}{x}$.

Thay vào phương trình $(2)$ ta được:
$$9^x + 4^{\frac{1}{x}} = 70x - 57. \quad (3)$$
Dễ thấy $x > 0$.

Xét hàm số $f(x) = 9^x + 4^{\frac{1}{x}} - 70x + 57$ với $x > 0$.

Ta có:
$$f'(x) = 9^x \ln 9 - \frac{1}{x^2} 4^{\frac{1}{x}} \ln 4 - 70;$$
$$f''(x) = 9^x \ln^2 9 + \frac{2}{x^3} 4^{\frac{1}{x}} \ln 4 + \frac{1}{x^4} 4^{\frac{1}{x}} \ln^2 4 > 0, \quad \forall x > 0.$$

Do $f''(x) > 0, \; \forall x \in (0; +\infty)$ nên $f'(x)$ là hàm đồng biến trên $(0; +\infty)$, suy ra phương trình $f'(x) = 0$ có nhiều nhất một nghiệm trên $(0; +\infty)$. Theo định lý Rolle, phương trình $f(x) = 0$ có nhiều nhất hai nghiệm trên $(0; +\infty)$. Mặt khác ta có $f(1) = f(2) = 0$ nên phương trình $(3)$ chỉ có hai nghiệm là $x = 1$ và $x = 2$. Vậy hệ đã cho có hai nghiệm $(x; y)$ là $(1; 1)$ và $\left(2; \frac{1}{2}\right)$.

*Nhận xét.* Các bạn tham gia đều giải đúng với cách giải tương tự như trên; tiêu biểu gồm các bạn từ Hà Nội, Quảng Bình, Bình Định và Bạc Liêu. — **Trần Hữu Nam**

---

### Bài T8/549
*Cho tam giác đều $ABC$ với tâm $G$, $M$ là điểm tùy ý nằm trong tam giác. Gọi $D, E, F$ lần lượt là trung điểm của $BC, CA, AB$ và $D', E', F'$ lần lượt là hình chiếu vuông góc của $M$ trên các cạnh $BC, CA, AB$. Chứng minh rằng trong ba tứ giác $MGEE', MGFF', MGDD'$ sẽ có một tứ giác có diện tích bằng tổng diện tích hai tứ giác còn lại.*

**Lời giải** *(Của bạn La Đại Cương, tác giả đề toán)*. Không mất tính tổng quát, giả sử $M$ nằm trong (hoặc trên biên) tam giác $AGF$.

**Bổ đề:** Khi $M$ nằm trong (hoặc trên biên) tam giác $AGF$ ta có: $EE' = FF' + DD'$.

**Chứng minh:**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/553/figures/fig-07-t8-h1.svg' | relative_url }}" alt="Hình vẽ Bổ đề Bài T8/549">
  <figcaption>Hình vẽ chứng minh Bổ đề</figcaption>
</figure>

Gọi $G$ là tâm của tam giác đều $ABC$; $P$ là giao điểm của $ME'$ và $GA$; $Q$ là hình chiếu vuông góc của $P$ trên $AB$; $H, K$ lần lượt là hình chiếu vuông góc của $M$ trên $PQ, PG$.

Khi đó tam giác $MHK$ đều, vì $M$ thuộc $MP$ là phân giác của góc $\widehat{HPK}$ (lưu ý $\widehat{HPK} = 120^\circ$; $\widehat{HPM} = \widehat{KPM} = 60^\circ$). Từ đây ta suy ra được:
$$F'Q = MH = MK = D'D. \quad (1)$$

Vì $FQ, EE'$ đối xứng nhau qua $AD$ nên hiển nhiên $FQ = EE' \quad (2)$. Từ $(1)$ và $(2)$ suy ra:
$$EE' = FQ = FF' + F'Q = FF' + DD' \quad (\text{đpcm}).$$

**Trở lại bài T8/549.** Gọi $M'$ là điểm đối xứng của $M$ qua $AD$, $T$ là giao điểm của $ME'$ và $AD$; $H, K$ lần lượt là hình chiếu vuông góc của $M'$ trên $AD, ME'$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/553/figures/fig-07-t8-h2.svg' | relative_url }}" alt="Hình vẽ giải Bài T8/549">
  <figcaption>Hình vẽ Bài T8/549</figcaption>
</figure>

Đặt $MF' = p$; $ME' = q$; $MD' = r$; $h$ là độ dài đường cao của tam giác đều $ABC$. Khi đó ta thấy:
- $p + q + r = h = 3GD$.
- $\widehat{MM'K} = 60^\circ$, $M'T$ là phân giác trong của $\triangle MM'K$. Gọi $E''$ là hình chiếu vuông góc của $M'$ trên $AC$.
- $MK = ME' - M'E'' = ME' - MF' = q - p$.
- $M'K = MK\cdot \tan 30^\circ = \frac{MK}{\sqrt{3}} = \frac{q - p}{\sqrt{3}}$.
- $TK = TH = \frac{M'K}{\tan 60^\circ} = \frac{M'K}{\sqrt{3}} = \frac{q - p}{3}$.
- $MT = MK - TK = (q - p) - \frac{q - p}{3} = \frac{2(q - p)}{3}$.

Do đó:
$$S_{MGDD'} = \frac{MD' + GD}{2}\cdot DD' = \frac{r + GD}{2}\cdot DD';$$
$$S_{GMTM'} = \frac{1}{2}GT\cdot MM' = \frac{1}{2}(GH + HT)\cdot MM' = \left(GH + \frac{q - p}{3}\right)\cdot DD';$$
$$S_{TM'E'E''} = \frac{M'E'' + TE'}{2}\cdot E''E' = \frac{MF' + (ME' - MT)}{2}\cdot E''E' = \frac{p + \left(q - \dfrac{2(q - p)}{3}\right)}{2}\cdot DD' = \frac{5p + q}{6}\cdot DD'$$
(theo bổ đề trên: $EE' = FF' + DD'$, $E''E = FF'$ suy ra $E''E' = DD'$).

Từ những kết quả trên ta suy ra:
$$\begin{aligned}
\frac{S_{MGDD'} - S_{GMTM'} - S_{TM'E'E''}}{DD'} &= \frac{r + GD}{2} - \left(GH + \frac{q - p}{3}\right) - \frac{5p + q}{6} \\
&= \frac{r + GD}{2} - \left((r - GD) + \frac{q - p}{3}\right) - \frac{5p + q}{6} \\
&= \frac{3GD - r}{2} - \frac{q - p}{3} - \frac{5p + q}{6} \\
&= \frac{3(3GD - p - q - r)}{6} = 0.
\end{aligned}$$

Vậy $S_{MGDD'} = S_{GMTM'} + S_{TM'E'E''}$, suy ra:
$$S_{MGEE'} = S_{GM'E''E} + (S_{GMTM'} + S_{TM'E'E''}) = S_{MGFF'} + S_{MGDD'}$$
vì $S_{MGFF'} = S_{GM'E''E}$.

*Nhận xét.* Rất ít bạn tham gia giải bài toán này; hai bạn đến từ Hà Nội và Bạc Liêu sử dụng công thức tính diện tích thông qua tích có hướng cũng cho lời giải đúng. — **Hồ Quang Vinh**

---

### Bài T9/549
*Cho các số thực $a, b, c$ thỏa mãn $a^2 + b^2 + c^2 = 2$. Tìm giá trị nhỏ nhất của biểu thức $P = (a - b)^3 + (b - c)^3 + (c - a)^3 - (ab + bc + ca)$.*

**Lời giải** *(Của Trần Minh Hoàng và Ngô Văn Trường)*. Trước tiên ta có **Bổ đề:** Nếu $x + y + z = 0$ thì $x^3 + y^3 + z^3 = 3xyz$.

*Chứng minh:*
$$x^3 + y^3 + z^3 = (x + y)(x^2 - xy + y^2) + z^3 = -z\left((x+y)^2 - 3xy\right) + z^3 = -z\left((-z)^2 - 3xy\right) + z^3 = 3xyz.$$

*Áp dụng:* Vì $(a - b) + (b - c) + (c - a) = 0$ nên $(a - b)^3 + (b - c)^3 + (c - a)^3 = 3(a - b)(b - c)(c - a)$.

Vậy $P = 3(a - b)(b - c)(c - a) - (ab + bc + ca)$.

Không giảm tổng quát, có thể coi $a = \max\{a, b, c\}$.

- **Trường hợp 1:** $a \ge c \ge b$. Khi đó $(a - b)(b - c)(c - a) \ge 0$ và $ab + bc + ca \le a^2 + b^2 + c^2 = 2$ nên $P \ge -2$.
- **Trường hợp 2:** $a \ge b \ge c$. Áp dụng bất đẳng thức trung bình cộng và trung bình nhân ta có:
$$(a - b)(b - c) \le \left(\frac{(a - b) + (b - c)}{2}\right)^2 = \left(\frac{a - c}{2}\right)^2.$$
Vì $c - a \le 0$ nên $(a - b)(b - c)(c - a) \ge \frac{(c - a)^3}{4}$.

Mặt khác:
$$2(a^2 + b^2 + c^2 - ab - bc - ca) = (a - b)^2 + (b - c)^2 + (c - a)^2 \ge \frac{\left((a - b) + (b - c)\right)^2}{2} + (c - a)^2 = \frac{3}{2}(a - c)^2$$
hay $2(2 - ab - bc - ca) \ge \frac{3}{2}(a - c)^2$.

Vậy $P \ge -\frac{3}{4}(a - c)^3 + \frac{3}{4}(a - c)^2 - 2$.

Đặt $t = a - c \ge 0$. Khi ấy $t^2 = (a - c)^2 \le 2(a^2 + c^2) \le 2(a^2 + b^2 + c^2) = 4$. Suy ra $t \le 2$. Do đó:
$$t^2 - t^3 = (2 - t)(2 + t + t^2) - 4 \ge -4.$$

Suy ra:
$$P \ge -\frac{3}{4}(a - c)^3 + \frac{3}{4}(a - c)^2 - 2 = -\frac{3}{4}t^3 + \frac{3}{4}t^2 - 2 = \frac{3}{4}(t^2 - t^3) - 2 \ge \frac{3}{4}(-4) - 2 = -5.$$

Kết hợp cả hai trường hợp ta có $P \ge -5$. Đẳng thức xảy ra khi $a - c = t = 2$, $a - b = b - c$ và $a^2 + b^2 + c^2 = 2 \iff a = 1, b = 0, c = -1$.

Thay đổi vai trò của $a, b, c$ ta đi đến **Kết luận:** $P$ nhỏ nhất $= -5$ khi $(a, b, c) = (1, 0, -1)$ và hoán vị của chúng.

*Nhận xét.* Một số bạn đặt $P := P(a, b, c)$ và chứng minh $P(a, b, c) \ge P(t, t, c) \ge -2$ với $t^2 + 2tc = ab + bc + ca$, nhưng không đạt yêu cầu vì nghiệm không xảy ra khi $t = a = b$. Nhiều bạn học sinh tại Bạc Liêu, Hà Nội, Hà Tĩnh, Hưng Yên, Nghệ An, Quảng Bình, Sóc Trăng và Sơn La có lời giải tốt. — **Tạ Duy Phượng**

---

### Bài T10/549
*Cho dãy số thực $(x_n)$ thỏa mãn*
$$\begin{cases} x_1 = 0; \; x_2 = 3 \\ x_{n+2} = \dfrac{1}{3}\left(3^{-\frac{x_n}{2} + 1} + 5\right), \; \forall n = 1, 2, \ldots \end{cases}$$
*Tìm giới hạn $\lim x_n$.*

**Lời giải** *(Của bạn Nguyễn Huy Hoàng, 12T, THPT chuyên Lê Quý Đôn, Bình Định)*. Dễ thấy $x_n > 0$ với $n > 1$. Ta có:
$$x_{n+2} - 2 = \frac{1}{3}\left(3^{-\frac{x_n}{2} + 1} - 1\right) = 3^{-\frac{x_n}{2}} - \frac{1}{3}, \quad \forall n = 1, 2, \ldots \quad (1)$$

Xét hàm số $f(x) = 3^{-\frac{x}{2}}$. Rõ ràng $f(x)$ liên tục và có đạo hàm trên $\mathbb{R}$. Vì $f(2) = \frac{1}{3}$ nên từ $(1)$ ta có:
$$|x_{n+2} - 2| = |f(x_n) - f(2)|. \quad (2)$$

Theo định lý Lagrange tồn tại $c_n$ nằm giữa $x_n$ và $2$ sao cho: $f(x_n) - f(2) = f'(c_n)(x_n - 2) \quad (3)$.

Ta có: $f'(x) = -\frac{\ln 3}{2}\cdot 3^{-\frac{x}{2}} \Rightarrow |f'(x)| \le \frac{\ln 3}{2}, \; \forall x \ge 0 \quad (4)$.

Đặt $q = \frac{\ln 3}{2} < 1$. Từ $(2), (3)$ và $(4)$ suy ra:
$$|x_{n+2} - 2| \le q|x_n - 2|.$$

Từ đó bằng quy nạp dễ thấy với mọi $n$ ta có:
$$|x_{2n} - 2| \le q^{n-1}|x_2 - 2| \quad \text{và} \quad |x_{2n-1} - 2| \le q^{n-1}|x_1 - 2|. \quad (5)$$

Vì $q < 1$ nên $\lim q^{n-1} = 0$. Từ đó và $(5)$ suy ra $\lim x_{2n} = 2$ và $\lim x_{2n-1} = 2$. Thành thử $\lim x_n = 2$.

*Nhận xét.* Bài này được các bạn tham gia giải với nhiều cách khác nhau; lời giải trên của bạn Hoàng là ngắn gọn và hay nhất. Nhiều bạn đến từ Sóc Trăng, Hà Tĩnh, Thừa Thiên Huế, Vĩnh Long và Quảng Bình có lời giải tốt. — **Đặng Hùng Thắng**

---

### Bài T11/549
*Tìm các hàm liên tục $f : \mathbb{R} \to \mathbb{R}$ thỏa mãn:*
$$f(f(y)) + 2f(x) = f(f(x + y)), \quad \forall x, y. \quad (1)$$

**Lời giải** *(Theo ý của đa số các bạn)*. Giả sử $f(x)$ thỏa mãn điều kiện $(1)$. Thay $x = 0$ vào $(1)$ ta thu được:
$$f(f(y)) + 2f(0) = f(f(y)), \; \forall y \in \mathbb{R} \iff f(0) = 0.$$

Thay $y = 0$ vào $(1)$, ta được:
$$2f(x) = f(f(x)), \quad \forall x \in \mathbb{R}. \quad (2)$$

Từ $(1)$ và $(2)$ suy ra:
$$2f(y) + 2f(x) = 2f(x + y), \; \forall x, y \in \mathbb{R} \quad \text{hay} \quad f(y) + f(x) = f(x + y), \; \forall x, y \in \mathbb{R}. \quad (3)$$

Nhận xét rằng $(3)$ là phương trình hàm Cauchy trong lớp hàm liên tục nên $f(x) = ax$ với $a \in \mathbb{R}$. Tiếp tục thay $f(x) = ax$ vào $(1)$, ta thu được:
$$a^2 y + 2ax = a^2(x + y), \; \forall x, y \in \mathbb{R} \iff a(2 - a) = 0.$$
Suy ra $a = 0$ hoặc $a = 2$.

**Kết luận:** Phương trình hàm đã cho có 2 nghiệm $f(x) = 0$ và $f(x) = 2x$.

*Nhận xét.* Đây là dạng toán tương đối đơn giản về lớp phương trình hàm với hàm hợp trong lớp hàm một biến với cặp biến tự do nên có nhiều bạn đến từ Bình Định, Hưng Yên, Vĩnh Long, Phú Thọ, Sóc Trăng, Quảng Nam, Thừa Thiên Huế, Nghệ An và Hà Tĩnh tham gia giải đúng. — **Nguyễn Văn Mậu**

---

### Bài T12/549
*Cho tam giác $ABC$, $(O)$ là đường tròn ngoại tiếp, $M$ là điểm chính giữa cung $\overset{\frown}{BC}$ không chứa $A$. $K$ là điểm bất kỳ thuộc $AM$ ($K$ không là tâm đường tròn nội tiếp tam giác $ABC$). $U, V$ thứ tự là tâm đường tròn ngoại tiếp các tam giác $ABK, ACK$; $P, Q$ thứ tự là giao điểm thứ hai của $BK, CK$ và $(O)$. $N$ là giao điểm của $UQ$ và $VP$. $S$ là giao điểm của $PQ$ và $UV$. Chứng minh:*

*1) $N$ là điểm chính giữa cung $\overset{\frown}{BC}$ chứa $A$.*

*2) $SK$ song song với $BC$.*

**Lời giải** *(Theo bạn Trần Minh Hoàng, 10T1, THPT chuyên Hà Tĩnh, Hà Tĩnh)*.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/553/figures/fig-07-t12.svg' | relative_url }}" alt="Hình vẽ Bài T12/549">
  <figcaption>Hình vẽ Bài T12/549</figcaption>
</figure>

a) Gọi $N'$ là điểm chính giữa của cung $\overset{\frown}{BC}$ chứa $A$ của $(O)$. Dễ thấy:
$$(\overrightarrow{UB}, \overrightarrow{UK}) \equiv 2(AB, AK) \equiv 2(AB, AM) \equiv 2(N'B, N'M) \equiv (\overrightarrow{N'B}, \overrightarrow{N'C}) \pmod{\pi}.$$

Từ đó, chú ý rằng $\frac{UB}{UK} = 1 = \frac{N'B}{N'C}$, suy ra các tam giác $UBK, N'BC$ đồng dạng cùng hướng. Do đó:
$$(N'B, N'U) \equiv (CB, CK) \equiv (CB, CQ) \equiv (N'B, N'Q) \pmod{\pi}.$$

Điều đó có nghĩa là $N', U, Q$ thẳng hàng. Tương tự $N', V, P$ thẳng hàng.

Vậy $N' = UQ \cap VP = N$. Nói cách khác $N$ là điểm chính giữa của cung $\overset{\frown}{BC}$ chứa $A$ của $(O)$.

b) Chú ý rằng $UA = UB$; $AM \perp UV$; $NM \perp BC$; các tam giác $BKU, BCN$ đồng dạng cùng hướng, ta có:
$$\begin{aligned}
(UA, UV) &\equiv (UA, BA) + (AB, AM) + (AM, UV) \pmod{\pi} \\
&\equiv (BA, BU) + (NB, NM) + (NM, BC) \pmod{\pi} \\
&\equiv (BA, BP) + (BK, BU) + (NB, BC) \pmod{\pi} \\
&\equiv (NA, NP) + (BC, BN) + (NB, BC) \\
&\equiv (NA, NU) \pmod{\pi}.
\end{aligned}$$

Do đó $A, N, U, V$ cùng thuộc một đường tròn.

Từ đó, chú ý rằng $A, N, P, Q$ cùng thuộc một đường tròn, suy ra $A$ là điểm Miquel của tứ giác toàn phần xác định bởi các đường thẳng $UV, PQ, UQ, VP$. Do đó $A, U, Q, S$ cùng thuộc một đường tròn. Từ đó, chú ý rằng $A, K$ đối xứng với nhau qua $UV$, suy ra:
$$(SK, SU) \equiv (SU, SA) \equiv (QU, QA) \equiv (QN, QA) \equiv (MN, MA) \pmod{\pi}.$$

Kết hợp với $SU \equiv UV \perp AM$, suy ra $SK \perp MN$. Điều đó có nghĩa là $SK \parallel BC$.

*Nhận xét.*
1) Giả thiết $K$ không phải là tâm đường tròn nội tiếp tam giác $ABC$ khẳng định rằng $U \neq Q; V \neq P$.
2) Khá nhiều bạn tham gia giải bài toán này nhưng lời giải của tất cả các bạn hoặc phụ thuộc hình vẽ hoặc không hoàn chỉnh bởi không sử dụng góc định hướng hoặc sử dụng góc định hướng không đúng cách.
3) Có thể giải phần b theo cách khác (bạn đọc tự vẽ hình): Gọi $S'$ là giao điểm của $PQ$ và tiếp tuyến tại $K$ của đường tròn $(KPQ)$. Dễ thấy:
$$\frac{\overline{S'P}}{\overline{S'Q}} = \frac{KP^2}{KQ^2} = \frac{KP^2}{KM^2}\cdot\frac{KM^2}{KQ^2} = \frac{AP^2}{BM^2}\cdot\frac{CM^2}{AQ^2} = \frac{AP^2}{AQ^2}.$$
Do đó $AS'$ tiếp xúc tại $A$ với đường tròn $(APQ)$. Vậy $S'A = \sqrt{SP\cdot SQ} = SK$. Từ đó, chú ý rằng $UV$ là trung trực của $AK$ suy ra $S' \in UV$. Điều đó có nghĩa là $S' = PQ \cap UV = S$. Do đó $SK$ tiếp xúc tại $K$ với đường tròn $(KPQ)$. Vậy $(SK, BC) \equiv (SK, PK) + (BP, BC) \equiv (QK, QP) + (QP, QC) \equiv (QK, QC) \equiv 0 \pmod{\pi}$. Nói cách khác $SK \parallel BC$.
4) Ghi nhận các bạn gửi bài từ Hưng Yên, Nghệ An, Thừa Thiên Huế, Đà Nẵng, Quảng Nam và Phú Yên. — **Nguyễn Minh Hà**

---

### Bài L1/549
*Trên bề mặt chất lỏng có hai nguồn phát sóng kết hợp $A, B$ ($AB = 16\text{ cm}$) dao động cùng biên độ, cùng tần số $25\text{ Hz}$, cùng pha, coi biên độ sóng không đổi. Biết tốc độ truyền sóng là $80\text{ cm/s}$. Xét các điểm ở mặt chất lỏng nằm trên đường thẳng vuông góc với $AB$ tại $B$, dao động với biên độ cực tiểu. Điểm cách $B$ xa nhất, gần nhất bằng bao nhiêu?*

**Lời giải.** Gọi $M$ là điểm ở mặt chất lỏng nằm trên đường thẳng vuông góc với $AB$ tại $B$, dao động với biên độ cực tiểu như hình dưới.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/553/figures/fig-07-l1.svg' | relative_url }}" alt="Hình vẽ Bài L1/549 — Giao thoa sóng cơ">
  <figcaption>Hình vẽ Bài L1/549</figcaption>
</figure>

Bước sóng: $\lambda = \frac{v}{f} = \frac{80}{25} = 3{,}2\text{ cm}$.

Với hai nguồn cùng pha:
- Cực tiểu xa $B$ nhất (gần $O$ nhất) ứng với $x_{\min} = \frac{\lambda}{4}$ nên:
$$\sqrt{z^2 + AB^2} - z = 2\cdot 0{,}25\lambda \Rightarrow \sqrt{z^2 + 16^2} - z = 2\cdot 0{,}25\cdot 3{,}2 \Rightarrow z = 79{,}2\text{ cm}.$$
- Cực tiểu gần $B$ nhất (xa $O$ nhất) ứng với $x_{\max} = \frac{n\lambda}{2} + \frac{\lambda}{4}$ nên $\sqrt{z^2 + AB^2} - z = n\lambda + 0{,}5\lambda$ với $n$ là số nguyên lớn nhất thỏa mãn:
$$n < \frac{OB - x_{\min}}{0{,}5\lambda} = \frac{8 - 0{,}8}{0{,}5\cdot 3{,}2} = 4{,}5 \Rightarrow n = 4.$$
$$\Rightarrow \sqrt{z^2 + 16^2} - z = 4\cdot 3{,}2 + 1{,}6 \Rightarrow z = 1{,}69\text{ cm}.$$

*Nhận xét.* Chúc mừng các bạn đến từ Cần Thơ, Đồng Tháp, Thừa Thiên Huế và Tiền Giang đã có lời giải đúng. — **Đinh Thị Thái Quỳnh**

---

### Bài L2/549
*Đoạn mạch điện $AB$ gồm đoạn mạch $AM$ mắc nối tiếp với đoạn mạch $MB$. Trên đoạn $AM$ chứa biến trở và cuộn dây thuần cảm, trên đoạn $MB$ chứa tụ điện. Mắc vào hai đầu đoạn mạch điện áp xoay chiều có tần số góc $\omega$ (với $2\omega^2 LC = 3$). Khi $R = R_0$ thì công suất tiêu thụ trên đoạn mạch đạt cực đại, và điện áp giữa hai đầu đoạn mạch $AM$ có biểu thức là $u_{AM} = 240\sqrt{2}\cos\omega t\text{ (V)}$. Viết biểu thức điện áp giữa hai đầu của đoạn mạch $AB$.*

**Lời giải.** Sơ đồ mạch điện được biểu diễn như hình a, từ đó ta có giản đồ vectơ như hình b.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/553/figures/fig-07-l2.svg' | relative_url }}" alt="Sơ đồ mạch điện (a) và giản đồ vectơ (b) của Bài L2/549">
  <figcaption>Sơ đồ mạch điện (a) và giản đồ vectơ (b)</figcaption>
</figure>

Với $2\omega^2 LC = 3 \Rightarrow Z_L = 1{,}5 Z_C \quad (1)$.

Khi công suất trên mạch $AB$ cực đại: $R_0 = Z_L - Z_C = 0{,}5 Z_C \quad (2)$.

Từ $(1)$ và $(2)$ ta có quan hệ: $Z_L = 3R_0$; $Z_L = 1{,}5 Z_C = 3R_0$.

Theo giản đồ vectơ, độ lệch pha giữa $u_{AM}$ và $u_R$ là $\varphi_{AM}$:
$$\tan\varphi_{AM} = \frac{Z_L}{R} = 3 \Rightarrow \varphi_{AM} \approx 72^\circ.$$

Độ lệch pha giữa $u_{AB}$ và $u_R$ là $\varphi_{AB}$:
$$\tan\varphi_{AB} = \frac{Z_L - Z_C}{R} = 1 \Rightarrow \varphi_{AB} = 45^\circ.$$

Vậy $u_{AB}$ trễ pha hơn $u_{AM}$ góc $27^\circ = \frac{3\pi}{20}\text{ (rad)} \Rightarrow$ pha của $u_{AB}$ là $\varphi_{AB} = \varphi_{AM} - \frac{3\pi}{20} = \omega t - \frac{3\pi}{20}\text{ (rad)}$.

Ta có:
$$\frac{U_{AB}}{U_{AM}} = \sqrt{\frac{R^2 + (Z_L - Z_C)^2}{R^2 + Z_L^2}} = \sqrt{\frac{1}{5}} \Rightarrow U_{0AB} = U_{0AM}\cdot\frac{1}{\sqrt{5}} = 240\cdot\frac{\sqrt{2}}{\sqrt{5}} = 48\sqrt{10}\text{ (V)}.$$

Vậy điện áp giữa hai đầu của đoạn mạch $AB$ là:
$$u_{AB} = 48\sqrt{10}\cos\!\left(\omega t - \frac{3\pi}{20}\right)\text{ (V)}.$$

*Nhận xét.* Hoan nghênh các bạn học sinh lớp 11 Lý, THPT chuyên Nguyễn Quang Diêu, Đồng Tháp đã có lời giải đúng. — **Nguyễn Xuân Quang**
