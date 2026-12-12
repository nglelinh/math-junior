---
layout: thtt_article
title: "Giải bài kỳ trước (Số 546)"
slug: "08-giai-bai-ky-truoc-546"
section: "Giải bài kỳ trước"
author: "Ban Biên tập"
issue: 550
month: 4
year: 2023
magazine_pages: "25–32"
pages: "25–32"
lang: vi
permalink: /thtt/550/08-giai-bai-ky-truoc-546/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/550/photos/sec-giai-bai-ky-truoc.webp' | relative_url }}" alt="Chuyên mục Giải bài kỳ trước">
</figure>

### Bài T1/546
*Tìm số tự nhiên gồm bốn chữ số liên tiếp sao cho tích của hai chữ số cuối bằng một số được viết từ hai chữ số đầu tiên (theo thứ tự từ trái qua phải).*

**Lời giải.** Gọi số cần tìm là $n = \overline{abcd}$, trong đó $a, b, c, d$ là bốn chữ số liên tiếp (không nhất thiết sắp xếp theo thứ tự tăng dần hoặc giảm dần). Do $a, b, c, d$ là bốn chữ số liên tiếp thì có hai chữ số lẻ và hai chữ số chẵn $(*)$. Theo giả thiết có $\overline{ab} = c \cdot d$ $(1)$. Nếu $b$ là số lẻ thì $c, d$ đều là số lẻ, trái với $(*)$, do đó $b$ phải là số chẵn, trong hai số $c, d$ có một số chẵn và một số lẻ, còn $a$ là số lẻ. Xét các trường hợp:

- Nếu $a = 9$ thì $90 \le c \cdot d \le 98$. Không có chữ số $c, d$ nào khác $9$ mà $c \cdot d \ge 90$, loại trường hợp này.
- Nếu $a = 7$ thì $70 \le c \cdot d \le 78$. Ta có $9 \cdot 8 = 72$, nhưng $7, 2, 8, 9$ không là bốn chữ số liên tiếp nên loại trường hợp này.
- Nếu $a = 5$ thì $50 \le c \cdot d \le 58$. Ta có $c \cdot d = 7 \cdot 8 = 56$ nên có hai số $n$ là $5678$ và $5687$ thỏa mãn.
- Nếu $a = 3$ thì $30 \le c \cdot d \le 38$. Ta có $c \cdot d = 5 \cdot 6 = 30$, trường hợp này bị loại.
- Nếu $a = 1$ thì $10 \le c \cdot d \le 18$. Ta có $c \cdot d = 3 \cdot 4 = 12$ nên có hai số $n$ là $1234$ và $1243$ thỏa mãn.

Bài toán có bốn nghiệm $n$ là $1234$; $1243$; $5678$ và $5687$.

*Nhận xét.* Một số bạn chỉ xét $a, b, c, d$ là bốn chữ số liên tiếp sắp xếp theo thứ tự tăng dần nên chỉ tìm ra hai nghiệm. Bạn *Nguyễn Trịnh Phương Minh* (6/14, THCS Lê Quý Đôn, Q. 3, TP. Hồ Chí Minh) đã cho lời giải đúng.
*— Nguyễn Việt Hải*

---

### Bài T2/546
*Tìm $x$ biết $\dfrac{x - 1}{2021} + \dfrac{x - 2}{505} = \dfrac{x}{674} + \dfrac{x - 4}{1009}$.*

**Lời giải.** Ta biến đổi tương đương:
$$\frac{x - 1}{2021} - 1 + \frac{x - 2}{505} - 4 = \frac{x}{674} - 3 + \frac{x - 4}{1009} - 2$$
$$\Leftrightarrow (x - 2022)\!\left(\frac{1}{2021} + \frac{1}{505}\right) = (x - 2022)\!\left(\frac{1}{674} + \frac{1}{1009}\right)$$
$$\Leftrightarrow (x - 2022)\!\left(\frac{2526}{1020605} - \frac{1683}{680066}\right) = 0.$$

Có thể kiểm tra thấy $\dfrac{2526}{1020605} - \dfrac{1683}{680066} \neq 0$ do đó nghiệm duy nhất của bài toán là $x = 2022$.

*Nhận xét.* Nhiều bạn lớp 6, 7 ở Nghệ An, TP. Hồ Chí Minh, Hà Tĩnh, Hưng Yên, Phú Thọ đã giải đúng.
*— Vũ Đình Hòa*

---

### Bài T3/546
*Tìm nghiệm tự nhiên của phương trình $5^x + 12^x = y^2$.*

**Lời giải.** Từ phương trình, nếu $x = 0 \Rightarrow y^2 = 2$, không thỏa mãn. Do đó $x$ là số nguyên dương.

Nhận thấy $12^x \equiv 0 \pmod{3}$ và với mỗi số nguyên dương $k$ có $25 \equiv 1 \pmod{3} \Rightarrow 5^{2k} \equiv 1 \pmod{3}$, $5^{2k+1} \equiv 2 \pmod{3}$. Do đó nếu $x$ là số nguyên lẻ $x = 2k + 1$ thì vế trái $5^x + 12^x \equiv 2 \pmod{3}$; vế phải $y^2 \equiv 0; 1 \pmod{3}$, phương trình không thỏa mãn.

Vậy $x$ phải là số chẵn, $x = 2k$, $k \ge 1, k \in \mathbb{N}$. Khi đó phương trình trở thành:
$$5^{2k} + 12^{2k} = y^2 \Leftrightarrow 5^{2k} = (y - 12^k)(y + 12^k) > 0.$$

Vì $5$ là số nguyên tố, $0 < y - 12^k < y + 12^k$ và $(y + 12^k) - (y - 12^k) = 2 \cdot 12^k$ không chia hết cho $5$ nên:
$$\begin{cases} y - 12^k = 1 \\ y + 12^k = 5^{2k} \end{cases}, \quad \text{suy ra } 2 \cdot 12^k = 25^k - 1 \quad (*).$$

Nếu $k = 1$: thỏa mãn $(*)$, ta được $x = 2$; $y = 13$ thỏa mãn đầu bài. Nếu $k \ge 2$: ta có $25^k - 1 > 24^k > 2 \cdot 12^k$ không thỏa mãn $(*)$.

Vậy phương trình có nghiệm tự nhiên duy nhất là $(x; y) = (2; 13)$.

*Nhận xét.* 1) Điều then chốt của lời giải là chứng minh $x$ là số tự nhiên chẵn. 2) Cũng có thể chứng minh $x$ chẵn bằng xét modulo $8$: với $x \ge 2$ thì $12^x \equiv 0 \pmod{8}$ và $y$ lẻ nên $y^2 \equiv 1 \pmod{8}$, còn nếu $x$ lẻ thì $5^x \equiv 5 \pmod{8}$, vô lí. Nhiều bạn ở TP. Hồ Chí Minh, Phú Thọ, Nghệ An, Sơn La có bài giải tốt.
*— Nguyễn Anh Dũng*

---

### Bài T4/546
*Cho đường tròn $(O)$, $AB$ và $CD$ là các đường kính. Tiếp tuyến của đường tròn $(O)$ tại $B$ cắt $AC$ ở $E$. $DE$ cắt đường tròn $(O)$ ở $F$ ($F$ khác $D$). Chứng minh rằng các đường thẳng $BC$, $AF$, $OE$ đồng quy.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/550/figures/fig-08-1.svg' | relative_url }}" alt="Hình vẽ minh họa Bài T4/546">
</figure>

**Lời giải.** Gọi $M$ là giao điểm của $AF$ và $BE$. Ta có $AB$ là đường kính nên $BF \perp AF$. Vì $BE$ là tiếp tuyến của $(O)$ tại $B$ nên $BE \perp AB$. Vậy $\widehat{FMB} = \widehat{FBA}$. Vì tứ giác $ABFC$ nội tiếp nên $\widehat{FBA} = \widehat{FCE}$. Suy ra $\widehat{FMB} = \widehat{FCE}$.

Từ đó tứ giác $CEMF$ nội tiếp. Suy ra $\widehat{CME} = \widehat{CFE} = 90^\circ$.

Vì $CM \perp BE$, $AB \perp BE$ nên $CM \parallel AB$. Từ đó, do $O$ là trung điểm của $AB$, áp dụng bổ đề hình thang ta có $AM$, $BC$, $EO$ đồng quy.

*Nhận xét.* Có thể sử dụng định lí Ceva cho ba đường $EO$, $AM$, $BC$ trong tam giác $EAB$ để chứng minh ba đường đó đồng quy. Các bạn ở Sơn La, Phú Thọ, Thanh Hóa, Nghệ An, Bà Rịa – Vũng Tàu có lời giải tốt.
*— Nguyễn Thanh Hồng*

---

### Bài T5/546
*Cho trước các số thực $x, y$ phân biệt. Biết $a, b, c, d$ là các số thực dương thỏa mãn các điều kiện $x^2 = a^2 + c^2$, $y^2 = b^2 + d^2$, $a + b = c + d$. Tính giá trị của $E = b^2 + c^2$ khi $F = ac + cb + bd + da$ đạt giá trị lớn nhất.*

**Lời giải.** Từ các điều kiện đã cho, ta có:
$$F = ac + cb + bd + da = (a + b)(c + d) = (a + b)^2 = (c + d)^2.$$
Do đó:
$$2F = (a + b)^2 + (c + d)^2 = (a^2 + c^2) + (b^2 + d^2) + 2(ab + cd) = x^2 + y^2 + 2(ab + cd).$$
Áp dụng bất đẳng thức Bunyakovsky ta có:
$$(ab + cd)^2 \le (a^2 + c^2)(b^2 + d^2) = x^2y^2.$$
Đẳng thức xảy ra khi $\dfrac{a}{c} = \dfrac{b}{d}$. Suy ra $ab + cd \le |ab + cd| \le |x|\cdot|y|$. Do đó:
$$2F \le x^2 + y^2 + 2|x|\cdot|y| = (|x| + |y|)^2 \Rightarrow F \le \frac{(|x| + |y|)^2}{2}.$$
$F$ đạt giá trị lớn nhất bằng $\dfrac{(|x| + |y|)^2}{2}$ khi $\dfrac{a}{c} = \dfrac{b}{d} = \dfrac{a + b}{c + d} = 1$ và $ab + cd \ge 0$. Suy ra $a = c = \dfrac{|x|}{\sqrt{2}}$; $b = d = \dfrac{|y|}{\sqrt{2}}$.

Do đó giá trị $E = b^2 + c^2 = \dfrac{x^2 + y^2}{2}$.

*Nhận xét.* Một số bạn đã suy luận từ $(ab + cd)^2 \le x^2y^2$ suy ra $ab + cd \le xy$ là chưa đúng (vì $x, y$ thực bất kỳ). Tuyên dương các bạn ở TP. Hồ Chí Minh, Phú Thọ, Sơn La có lời giải chặt chẽ.
*— Phạm Thị Bạch Ngọc*

---

### Bài T6/546
*Giải hệ phương trình sau:*
$$\begin{cases} \dfrac{1}{x + 1} + \dfrac{1}{y + 1} + \dfrac{1}{z + 1} = 1 \\ \sqrt{2x - 1} + \sqrt{2y - 1} + \sqrt{2z - 1} = 3\sqrt{3}. \end{cases}$$

**Lời giải.** ĐK: $x \ge \dfrac{1}{2}$, $y \ge \dfrac{1}{2}$, $z \ge \dfrac{1}{2}$.

Đặt $a = \sqrt{2x - 1}$, $b = \sqrt{2y - 1}$, $c = \sqrt{2z - 1}$ thì $a, b, c \ge 0$ và $x = \dfrac{a^2 + 1}{2}$, $y = \dfrac{b^2 + 1}{2}$, $z = \dfrac{c^2 + 1}{2}$.

Theo giả thiết: $a + b + c = 3\sqrt{3}$ $(1)$, đồng thời
$$\frac{2}{a^2 + 3} + \frac{2}{b^2 + 3} + \frac{2}{c^2 + 3} = 1 \quad (2).$$

Ta sẽ chứng minh với mọi $a \ge 0$ thì
$$\frac{2}{a^2 + 3} \ge \frac{12 - 2\sqrt{3}a}{18} \quad (3).$$
Thật vậy, bất đẳng thức này tương đương với $a(a - \sqrt{3})^2 \ge 0$, luôn đúng. Dấu bằng xảy ra khi và chỉ khi $a = 0$ hoặc $a = \sqrt{3}$.

Tương tự ta cũng có:
$$\frac{2}{b^2 + 3} \ge \frac{12 - 2\sqrt{3}b}{18} \quad (4); \qquad \frac{2}{c^2 + 3} \ge \frac{12 - 2\sqrt{3}c}{18} \quad (5).$$

Cộng ba bất đẳng thức cùng chiều $(3), (4), (5)$ và sử dụng $(1)$ ta được:
$$\frac{2}{a^2 + 3} + \frac{2}{b^2 + 3} + \frac{2}{c^2 + 3} \ge 1.$$

Kết hợp với $(2)$ thì dấu bằng ở $(3), (4), (5)$ phải xảy ra, tức $a, b, c \in \{0; \sqrt{3}\}$, nhưng theo $(1)$ thì ta phải có $a = b = c = \sqrt{3}$, tức là $x = y = z = 2$.

Vậy hệ đã cho có nghiệm duy nhất $(x, y, z) = (2, 2, 2)$.

*Nhận xét.* Nhiều bạn mắc lỗi quên xét trường hợp $a = 0$ khi viết $\sqrt{a} = \dfrac{a}{\sqrt{a}}$ hoặc khi rút gọn $a$ trong kỹ thuật Cauchy ngược dấu. Các bạn ở Nghệ An, Thừa Thiên Huế, Bình Định có lời giải đúng.
*— Nguyễn Tiến Lâm*

---

### Bài T7/546
*Giải phương trình $x^4 - x^2 - 16x + 2 = 2\sqrt{x^2 + 4x}$ $(1)$.*

**Lời giải 1 (Của Lê Gia Quang).** Tập xác định của $(1)$ là $x^2 + 4x \ge 0 \Leftrightarrow x \le -4$ hoặc $x \ge 0$ $(*)$.

Với điều kiện $(*)$ thì
$$(1) \Leftrightarrow (x^4 + 2x^2 + 1) + (x^2 + 1) = 4(x^2 + 4x) + 2\sqrt{x^2 + 4x}$$
$$\Leftrightarrow (x^2 + 1)^2 + (x^2 + 1) = 4(x^2 + 4x) + 2\sqrt{x^2 + 4x} \quad (2).$$

Hàm số $f(t) := t + \sqrt{t}$ xác định và liên tục trên $[0; +\infty)$, có $f'(t) = 1 + \dfrac{1}{2\sqrt{t}} > 0$ với mọi $t > 0$ nên $f(t)$ tăng trên $[0; +\infty)$. Suy ra:
$$(2) \Leftrightarrow f(t_1) = f(t_2) \Leftrightarrow t_1 = t_2 \Rightarrow (x^2 + 1)^2 = 4(x^2 + 4x) \Leftrightarrow x^4 - 2x^2 - 16x + 1 = 0$$
$$\Leftrightarrow x^4 + 6x^2 + 9 = 8x^2 + 16x + 8 \Leftrightarrow (x^2 + 3)^2 = 8(x + 1)^2 \Leftrightarrow \left[\begin{array}{l} x^2 + 3 = 2\sqrt{2}(x + 1) \\ x^2 + 3 = -2\sqrt{2}(x + 1). \end{array}\right.$$

- TH1: $x^2 + 2\sqrt{2}x + 3 + 2\sqrt{2} = 0$ có $\Delta' = -1 - 2\sqrt{2} < 0$: PT vô nghiệm.
- TH2: $x^2 - 2\sqrt{2}x + 3 - 2\sqrt{2} = 0 \Leftrightarrow x = \sqrt{2} \pm \sqrt{2\sqrt{2} - 1}$, thỏa mãn điều kiện $(*)$.

**Đáp số:** $x = \sqrt{2} \pm \sqrt{2\sqrt{2} - 1}$.

**Lời giải 2 (Của Trần Việt Anh, Nguyễn Trung Dũng, Phan Quốc Thắng).** Ta có:
$$(1) \Leftrightarrow x^4 - 2x^2 - 16x + 1 = 2\sqrt{x^2 + 4x} - (x^2 + 1) = -\frac{x^4 - 2x^2 - 16x + 1}{2\sqrt{x^2 + 4x} + (x^2 + 1)}$$
$$\Leftrightarrow (x^4 - 2x^2 - 16x + 1)\!\left(1 + \frac{1}{2\sqrt{x^2 + 4x} + (x^2 + 1)}\right) = 0 \Leftrightarrow x^4 - 2x^2 - 16x + 1 = 0.$$
Đến đây giải như cách 1.

**Lời giải 3 (Của Trần Lan Anh, Phạm Thị Mỹ Hạnh).** Ta có:
$$(1) \Leftrightarrow 4x^4 - 4x^2 - 64x + 8 = 8\sqrt{x^2 + 4x} \Leftrightarrow 4x^4 + 12x^2 + 9 = 16x^2 + 64x + 8\sqrt{x^2 + 4x} + 1$$
$$\Leftrightarrow (2x^2 + 3)^2 = \left(4\sqrt{x^2 + 4x} + 1\right)^2 \Leftrightarrow 2x^2 + 3 = 4\sqrt{x^2 + 4x} + 1 \Leftrightarrow x^2 + 1 = 2\sqrt{x^2 + 4x}$$
$$\Leftrightarrow 2(x + 1)^2 = \left(\sqrt{x^2 + 4x} + 1\right)^2 \Leftrightarrow \sqrt{2}(x + 1) = \pm\!\left(\sqrt{x^2 + 4x} + 1\right).$$
Đến đây giải tiếp như cách 1.

**Lời giải 4 (Của Nguyễn Trần Hoàng, Nguyễn Hữu Trí, Lê Tuấn Nghĩa).** Ta có:
$$(1) \Leftrightarrow (x^2 + 1)^2 + (x^2 + 1) = (4x^2 + 16x) + 2\sqrt{x^2 + 4x}$$
$$\Leftrightarrow \left(x^2 + 1 - 2\sqrt{x^2 + 4x}\right)\!\left(x^2 + 1 + 2\sqrt{x^2 + 4x} + 1\right) = 0 \Leftrightarrow x^2 + 1 - 2\sqrt{x^2 + 4x} = 0.$$
Đến đây giải tiếp như cách 3.

*Nhận xét.* Nhiều bạn ở Bình Định, Hà Nội, Hà Tĩnh, Hưng Yên, Phú Thọ, Quảng Bình, Thừa Thiên – Huế giải đúng.
*— Tạ Duy Phượng*

---

### Bài T8/546
*Cho tứ giác $ABCD$ có chu vi không đổi $2p$, nội tiếp đường tròn $(O)$ và ngoại tiếp đường tròn $(I)$. Chứng minh rằng:*
$$\sqrt{(IA + IB)^2 + (IC + ID)^2} + \sqrt{(IA + ID)^2 + (IB + IC)^2} \le 2p.$$
*Dấu "$=$" xảy ra khi nào?*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/550/figures/fig-08-2.svg' | relative_url }}" alt="Hình vẽ minh họa Bài T8/546">
</figure>

**Lời giải.** Gọi $M, N, P, Q$ lần lượt là các điểm tiếp xúc của đường tròn $(I)$ với các cạnh $AB, BC, CD, DA$; $r$ là bán kính đường tròn $(I)$. Ta có:
$$\begin{aligned}
IA^2 + IC^2 &= \frac{r^2}{\sin^2 \frac{A}{2} } + \frac{r^2}{\sin^2 \frac{C}{2} } = r^2\!\left(\cot^2 \frac{A}{2} + \cot^2 \frac{C}{2} + 2\right) \\
&= r^2\!\left(\tan^2 \frac{A}{2} + \cot^2 \frac{A}{2} + 2\right) \quad \left(\text{do } \frac{\widehat{A}}{2} + \frac{\widehat{C}}{2} = 90^\circ\right) \\
&= r^2\!\left(\tan \frac{A}{2} + \cot \frac{A}{2}\right)^2.
\end{aligned}$$
Suy ra:
$$\sqrt{IA^2 + IC^2} = r\!\left(\tan \frac{A}{2} + \cot \frac{A}{2}\right) = r\!\left(\cot \frac{A}{2} + \cot \frac{C}{2}\right) = AM + CP.$$
Tương tự ta cũng có: $\sqrt{IB^2 + ID^2} = BN + DQ$.

Từ đó, chú ý rằng tứ giác $ABCD$ ngoại tiếp đường tròn $(I)$ ta thấy:
$$\sqrt{IA^2 + IC^2} + \sqrt{IB^2 + ID^2} = (AM + BN) + (CP + DQ) = (AM + BM) + (CP + DP) = AB + CD = AD + BC = p.$$

Áp dụng bất đẳng thức Minkovsky ta được:
$$\sqrt{(IA + IB)^2 + (IC + ID)^2} \le \sqrt{IA^2 + IC^2} + \sqrt{IB^2 + ID^2} = p.$$
Tương tự $\sqrt{(IA + ID)^2 + (IB + IC)^2} \le p$. Do đó:
$$\sqrt{(IA + IB)^2 + (IC + ID)^2} + \sqrt{(IA + ID)^2 + (IB + IC)^2} \le 2p.$$
Dấu "$=$" xảy ra khi $IA = IB = IC = ID$, lúc đó tứ giác $ABCD$ là hình vuông.

*Nhận xét.* Mấu chốt của bài toán là chỉ ra hệ thức $\sqrt{IA^2 + IC^2} + \sqrt{IB^2 + ID^2} = p$. Nhiều bạn ở Hà Nội, Hưng Yên, Hà Tĩnh, Quảng Bình, Gia Lai, Bình Định giải đúng.
*— Hồ Quang Vinh*

---

### Bài T9/546
*Giải hệ phương trình:*
$$\begin{cases} 2^x - 2 = 3y - 3^x & (1) \\ 3^y - 2 = 3x - 2^y & (2). \end{cases}$$

**Lời giải.** Lấy $(1)$ trừ $(2)$ ta có:
$$2^x - 3^y = 3(y - x) - 3^x + 2^y \Leftrightarrow (2^x - 2^y) + (3^x - 3^y) + 3(x - y) = 0 \quad (3).$$

Nếu $x > y$ thì $\text{VT}(3) > 0$; nếu $x < y$ thì $\text{VT}(3) < 0$; nếu $x = y$ thì $(3)$ thỏa mãn. Thay $x = y$ vào $(1)$ ta có $3^x + 2^x - 3x - 2 = 0$. Đặt $f(x) = 3^x + 2^x - 3x - 2$.
$$\Rightarrow f'(x) = 3^x \ln 3 + 2^x \ln 2 - 3, \qquad f''(x) = 3^x \ln^2 3 + 2^x \ln^2 2 > 0, \ \forall x.$$

Do đó $f'(x)$ đồng biến và liên tục trên $\mathbb{R}$ nên $f'(x)$ có tối đa một nghiệm, do đó $f(x)$ có tối đa hai nghiệm. Mặt khác ta thấy $f(0) = f(1) = 0$ nên $f(x)$ có đúng hai nghiệm $x = 0$ và $x = 1$.

Vậy hệ đã cho có đúng hai nghiệm $(x; y)$ là $(0; 0)$ và $(1; 1)$.

*Nhận xét.* Có thể lập bảng biến thiên của $f(x)$ với nghiệm duy nhất $x_0 \in (0; 1)$ của $f'(x) = 0$ để khẳng định $f(x) = 0$ có tối đa hai nghiệm.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/550/figures/fig-08-3.svg' | relative_url }}" alt="Bảng biến thiên hàm f(x) Bài T9/546">
</figure>

Nhiều bạn ở Quảng Bình, Thừa Thiên Huế, Bình Định, TP. Hồ Chí Minh, Đồng Tháp, Gia Lai, Sóc Trăng, Hà Nội có lời giải tốt.
*— Trần Hữu Nam*

---

### Bài T10/546
*Tìm tất cả các số nguyên dương $n$ thỏa mãn $\sigma(n)\cdot\tau(n) = 144$, trong đó $\tau(n)$ là số các ước nguyên dương của $n$ và $\sigma(n)$ là tổng tất cả các ước nguyên dương của $n$.*

**Lời giải** *(Dựa trên lời giải của bạn Nguyễn Trần Hoàng, THPT chuyên Võ Nguyên Giáp, Quảng Bình và bạn Trần Việt Anh, Archimedes Academy Trung Yên, Hà Nội).*

Nếu $n$ có phân tích tiêu chuẩn ra thừa số nguyên tố $n = p_1^{a_1} \dots p_k^{a_k}$ thì $\tau(n) = (1 + a_1)\dots(1 + a_k)$ và $\sigma(n) = (1 + p_1 + \dots + p_1^{a_1})\dots(1 + p_k + \dots + p_k^{a_k})$.

Nếu $n$ có ít nhất $3$ ước nguyên tố phân biệt $p_1 > p_2 > p_3 \ge 2$ thì $\sigma(n) \ge (1 + 2)(1 + 3)(1 + 5) = 72$ và $\tau(n) \ge 2 \cdot 2 \cdot 2 = 8$, do đó $\sigma(n)\tau(n) \ge 576$, vô lý. Vậy $n$ chỉ có nhiều nhất $2$ ước nguyên tố phân biệt.

1) Nếu $n = p^k$ thì:
$$144 = \sigma(n)\tau(n) = (1 + p + \dots + p^k)(1 + k) \ge (1 + 2 + \dots + 2^k)(1 + k) \ge (2^{k+1} - 1)\cdot 2 \Rightarrow 2^{k+1} \le 73 \Rightarrow k \le 5.$$
- $k = 1 \Rightarrow (1 + p)\cdot 2 = 144 \Rightarrow p = 71$.
- $k = 2 \Rightarrow (1 + p + p^2)\cdot 3 = 144 \Rightarrow p(p + 1) = 47$ (loại vì $p(p+1)$ chẵn).
- $k = 3 \Rightarrow (1 + p + p^2 + p^3)\cdot 4 = 144 \Rightarrow p(1 + p + p^2) = 35 \Rightarrow p \in \{5; 7\}$, thử lại không thỏa mãn.
- $k = 4 \Rightarrow (1 + k) = 5 \mid 144$ (loại).
- $k = 5 \Rightarrow (1 + p + p^2 + p^3 + p^4 + p^5)\cdot 6 = 144 \Rightarrow p(1 + p + p^2 + p^3 + p^4) = 23$ (loại).

2) Xét $n = p^a q^b$ ($p < q$). Nếu $b \ge 2$ thì:
$$144 = (1 + p + \dots + p^a)(1 + q + \dots + q^b)(1 + a)(1 + b) \ge (2^{a+1} - 1)(3^{b+1} - 1)\cdot 2 \ge 3 \cdot 26 \cdot 2 = 156 \text{ (vô lý)}.$$
Vậy $b = 1$, do đó $n = p^a q$. Nếu $a \ge 2$ thì:
$$144 = (1 + p + \dots + p^a)(1 + q)(1 + a)\cdot 2 \ge (2^{a+1} - 1)(1 + 3)(1 + 2)\cdot 2 \ge 7 \cdot 4 \cdot 3 \cdot 2 = 168 \text{ (vô lý)}.$$
Vậy $a = 1$, thành thử $n = pq$. Khi đó:
$$144 = (1 + p)(1 + q)\cdot 4 \Rightarrow 36 = (1 + p)(1 + q) > (1 + p)^2 \Rightarrow p < 5.$$
Với $p = 3 \Rightarrow q = 8$ (loại). Với $p = 2 \Rightarrow q = 11 \Rightarrow n = 22$.

Vậy $n = 22$ hoặc $n = 71$.

*Nhận xét.* Các bạn ở Sóc Trăng, Gia Lai, Quảng Bình có lời giải tốt.
*— Đặng Hùng Thắng*

---

### Bài T11/546
*Cho số nguyên $n > 1$. Tìm tất cả các hàm số $f: (0; +\infty) \to (0; +\infty)$ thỏa mãn điều kiện:*
$$f(f(x) + ny) = f(nx + y) + (n^2 - n)y \quad (1), \qquad \forall x > 0, y > 0.$$

**Lời giải.** Giả sử ứng với số nguyên dương $n > 1$, hàm $f$ thỏa mãn $(1)$ và giả sử tồn tại $x_0 \in \mathbb{R}^+$ sao cho $f(x_0) < nx_0$. Suy ra $y_0 = nx_0 - f(x_0) > 0$. Thay $x = x_0$, $y = \dfrac{y_0}{n - 1} \in \mathbb{R}^+$ vào $(1)$, ta thu được $ny_0 = 0$, vô lý. Vậy nên
$$f(x) \ge nx, \quad \forall x \in \mathbb{R}^+ \quad (2).$$

Áp dụng $(2)$ ta có:
$$f(nx + y) + (n^2 - n)y = f(f(x) + ny) \ge nf(x) + n^2y, \quad \forall x, y \in \mathbb{R}^+$$
hay $f(nx + y) \ge nf(x) + ny$, $\forall x, y \in \mathbb{R}^+$ $(3)$.

Trong $(3)$ thay $y$ bởi $f(y)$, ta được:
$$f(nx + f(y)) \ge nf(x) + nf(y) = f(x) + nf(y) + (n - 1)f(x), \quad \forall x, y \in \mathbb{R}^+ \quad (4).$$

Từ $(3)$ và $(4)$ suy ra:
$$f(ny + x) + (n^2 - n)x \ge f(x) + nf(y) + (n^2 - n)x, \quad \forall x, y \in \mathbb{R}^+$$
hay $f(ny + x) \ge f(x) + nf(y)$, $\forall x, y \in \mathbb{R}^+$ $(5)$.

Suy ra $f(ny + x) > f(x)$, $\forall x, y \in \mathbb{R}^+$, tức $f$ là hàm đồng biến trên $\mathbb{R}^+$. Áp dụng $(5)$ và $(2)$ ta có:
$$f(nx + y) + (n^2 - n)y = f(f(x) + ny) \ge f(f(x)) + nf(y) = f(f(x)) + f(y) + (n - 1)f(y) \ge f(f(x)) + f(y) + (n^2 - n)y,$$
hay $f(nx + y) \ge f(f(x)) + f(y) \ge f(nx) + f(y)$, $\forall x, y \in \mathbb{R}^+$. Suy ra:
$$f(x + y) \ge f(x) + f(y), \quad \forall x, y \in \mathbb{R}^+ \quad (6).$$

Từ $(6)$ suy ra:
$$f(nx + y) + (n^2 - n)y \ge f(f(x) + ny) = f(f(x) + y + (n - 1)y) \ge f(f(x) + y) + f((n - 1)y) \ge f(f(x) + y) + n(n - 1)y,$$
hay $f(nx + y) \ge f(f(x) + y)$, $\forall x, y \in \mathbb{R}^+$.

Do $f$ đồng biến nên suy ra $nx + y \ge f(x) + y \Leftrightarrow f(x) \le nx$, $\forall x \in \mathbb{R}^+$. Kết hợp với $(2)$ suy ra $f(x) = nx$, $\forall x \in \mathbb{R}^+$. Thử lại thấy hàm này thỏa mãn.

**Kết luận:** Tất cả các hàm số thỏa mãn điều kiện $(1)$ là $f(x) = nx$.

*Nhận xét.* Bạn *Nguyễn Trần Hoàng* (12T2, THPT chuyên Võ Nguyên Giáp, Quảng Bình) có lời giải đúng.
*— Nguyễn Văn Mậu*

---

### Bài T12/546
*Cho tam giác $ABC$ và điểm $I$ cách đều $AB, AC$. $E, F$ theo thứ tự là giao điểm của $BI, CI$ và $AC, AB$. $X, Y$ theo thứ tự là giao điểm thứ hai của $BI, CI$ và đường tròn ngoại tiếp tam giác $AEF$. $S$ là giao điểm của $XY$ và $BC$. Chứng minh rằng $SA = SI$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/550/figures/fig-08-4.svg' | relative_url }}" alt="Hình vẽ minh họa Bài T12/546">
</figure>

**Lời giải.** Bỏ qua trường hợp đơn giản $AB = AC$. Gọi $K, N$ theo thứ tự là giao điểm của $BC, AI$ và $EF$; $S'$ là giao điểm của $BC$ và đường thẳng qua $I$ song song với $EF$; $R$ là giao điểm của $S'I$ và $AK$; $T$ là giao điểm của $S'A$ và $KN$. Vì $KN \equiv EF \parallel RS'$ nên
$$(RIS') = K(RIS'N) = K(AIBN) = -1.$$
Do đó $S'I = S'R$ $(1)$. Vì $A(KIBC) = -1$ và $(AI, AB) \equiv -(AI, AC) \pmod{\pi}$ nên
$$AR \equiv AK \perp AI \quad (2).$$
Từ $(1)$ và $(2)$ suy ra $S'A = S'I$ $(3)$. Kết hợp với $TN \parallel S'I$, suy ra $TA = TN$. Do đó:
$$TA^2 = TN^2 = \overline{TF}\cdot\overline{TE} \quad (\text{hệ thức Newton}).$$
Vậy nên $S'A \equiv TA$ tiếp xúc với $(AEF)$ tại $A$ $(4)$.

Áp dụng định lý Pascal cho sáu điểm $\begin{pmatrix} A & X & F \\ Y & A & E \end{pmatrix}$, chú ý rằng $XE \cap AF = B$; $YF \cap AE = C$, suy ra $AA \cap XY \in BC$. Kết hợp với $S = XY \cap BC$, suy ra $S \in AA$. Điều đó có nghĩa là $SA$ tiếp xúc với $(AEF)$ tại $A$ $(5)$. Từ $(4)$ và $(5)$ suy ra $S' \equiv S$ $(6)$.

Từ $(3)$ và $(6)$ suy ra $SA = SI$.

*Nhận xét.* Hai bạn *Nguyễn Trần Hoàng* (Quảng Bình) và *Phạm Nguyên Khang* (Sóc Trăng) đã giải đúng.
*— Nguyễn Minh Hà*

---

### Bài L1/546
*Đồ thị vận tốc – thời gian của hai con lắc $(1)$ và $(2)$ được mô tả như hình dưới. Biết biên độ của con lắc $(2)$ là $9\text{ cm}$. Tính tốc độ trung bình của con lắc $(1)$ kể từ thời điểm ban đầu đến thời điểm động năng bằng ba lần thế năng lần đầu tiên.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/550/figures/fig-08-5.svg' | relative_url }}" alt="Đồ thị vận tốc - thời gian Bài L1/546">
</figure>

**Lời giải.** Từ đồ thị ta xác định được:
$$\begin{cases} v_{1\max} = 8\pi = \omega_1 A_1 \\ v_{2\max} = 6\pi = \omega_2 A_2 \end{cases} \Rightarrow \frac{A_1}{A_2} = \frac{\omega_2 v_{1\max} }{\omega_1 v_{2\max} };$$
$$\frac{T_2}{T_1} = \frac{3}{2} \Rightarrow \frac{\omega_1}{\omega_2} = \frac{3}{2} \Rightarrow \frac{A_1}{A_2} = \frac{8}{9} \Rightarrow \begin{cases} A_1 = 8\text{ cm} \\ \omega_1 = \pi\text{ (rad/s)}. \end{cases}$$

Ta viết được phương trình vận tốc của dao động $(1)$:
$$v_1 = 8\pi \cos\!\left(\pi t - \frac{\pi}{2}\right) \Rightarrow x_1 = 8\cos(\pi t - \pi)\text{ (cm)}.$$

Vị trí động năng bằng $3$ lần thế năng ứng với $x = \pm\dfrac{A}{2}$. Do đó vị trí thỏa mãn lần đầu tiên là $x = -\dfrac{A}{2}$, chuyển động theo chiều dương. Quãng đường đi được và thời gian kể từ thời điểm ban đầu là:
$$s = \frac{A}{2} = 4\text{ cm} \quad \text{và} \quad \Delta t = \frac{T}{6} = \frac{1}{3}\text{ s} \Rightarrow v_{\text{tb}} = \frac{s}{\Delta t} = 12\text{ cm/s}.$$

*Nhận xét.* Rất tiếc đã không có bạn nào có lời giải đúng cho đề ra kì này.
*— Đinh Thị Thái Quỳnh*

---

### Bài L2/546
*Từ một trạm điện, người ta dùng một máy tăng áp để truyền một công suất điện không đổi đến nơi tiêu thụ bằng đường dây tải điện một pha. Biết điện áp và cường độ dòng điện luôn cùng pha, điện áp hiệu dụng ở hai cực của máy phát không đổi. Ban đầu hiệu suất truyền tải là $92\%$. Giữ nguyên số vòng dây của cuộn sơ cấp, nếu bớt số vòng dây cuộn thứ cấp $n$ (vòng) thì hiệu suất quá trình truyền tải là $82\%$. Sau đó quấn thêm vào cuộn thứ cấp $2n$ (vòng) thì hiệu suất quá trình truyền tải là bao nhiêu?*

**Lời giải.** Hiệu suất của quá trình truyền tải điện năng đi xa:
$$H = 1 - \frac{\Delta \mathcal{P} }{\mathcal{P} } = 1 - \frac{\mathcal{P}R}{U^2} \Rightarrow \frac{\mathcal{P}R}{U^2} = 1 - H.$$
Với $\mathcal{P}$ và $R$ không đổi, ta luôn có $U \propto \dfrac{1}{\sqrt{1 - H} }$.

Gọi $U_2$ và $U_1$ lần lượt là điện áp trước khi truyền tải (điện áp ở cuộn thứ cấp của máy biến áp) cho hiệu suất $H_2 = 82\%$ và $H_1 = 92\%$.
$$\frac{U_2}{U_1} = \frac{n_2 - n}{n_2} = \frac{\sqrt{1 - H_1} }{\sqrt{1 - H_2} } = \frac{\sqrt{1 - 0{,}92} }{\sqrt{1 - 0{,}82} } = \frac{2}{3} \Rightarrow n = \frac{n_2}{3},$$
với $n_2$ là số vòng dây của cuộn thứ cấp ban đầu. Khi quấn thêm vào cuộn thứ cấp $2n$ (vòng) từ trạng thái đã bớt $n$ vòng thì số vòng dây của cuộn thứ cấp lúc này là $n_2 + n$, do đó ta có:
$$\frac{\sqrt{1 - H_1} }{\sqrt{1 - H_3} } = \frac{n_3}{n_2} = \frac{n_2 + n}{n_2} \Leftrightarrow \frac{\sqrt{1 - 0{,}92} }{\sqrt{1 - H_3} } = \frac{n_2 + \frac{n_2}{3} }{n_2} = \frac{4}{3}.$$
Suy ra $H_3 = 0{,}955 = 95{,}5\%$.
*— Nguyễn Xuân Quang*
