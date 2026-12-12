---
layout: thtt_article
title: "Giải bài kỳ trước (Bài T1/520 – T12/520, L1/520 – L2/520)"
slug: "06-giai-bai-ky-truoc-520"
section: "Giải bài kỳ trước"
author: "Nhiều tác giả"
issue: 524
month: 2
year: 2021
magazine_pages: "23–31"
pages: "23–31"
lang: vi
permalink: /thtt/524/06-giai-bai-ky-truoc-520/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/524/photos/sec-giai-bai-ky-truoc.webp' | relative_url }}" alt="Chuyên mục Giải bài kỳ trước">
</figure>

## Bài T1/520
*Tìm tất cả các số tự nhiên $n$ sao cho $2^8 + 2^{11} + 2^n$ là số chính phương.*

**Lời giải.** Ta biến đổi tổng $2^8 + 2^{11}$ như sau:
$$2^8 + 2^{11} = 2^8(1 + 2^3) = 2^{4\cdot 2}\cdot 3^2 = 48^2,$$
từ đó: $2^8 + 2^{11} + 2^n = 48^2 + 2^n$.

Theo giả thiết $48^2 + 2^n = a^2$ với $a$ là số nguyên dương và $a > 48$ thì $2^n = a^2 - 48^2$, hay là
$$2^n = (a + 48)(a - 48) > 48.$$

Do vế trái của đẳng thức này là lũy thừa của $2$ nên chỉ xảy ra $a + 48 = 2^m$ và $a - 48 = 2^t$ với $m, t$ là các số tự nhiên mà $m > t \ge 0,\ n = m + t$.

Từ hai đẳng thức trên có $2^m - 2^t = 96$.
- Nếu $t = 0$ thì $a = 49$ và $2^m = 97$, không tồn tại số nguyên $m$ như thế.
- Nếu $t > 0$ thì $2^t(2^{m-t} - 1) = 2^5\cdot 3$, mà $2^t$ là số chẵn và $2^{m-t} - 1$ là số lẻ nên chỉ xảy ra
$$2^t = 2^5 \quad \text{và} \quad 2^{m-t} - 1 = 3,$$
suy ra $t = 5$ và $m - 5 = 2$, tức là $m = 7$, do đó $n = 7 + 5 = 12$ và $a = 48 + 2^5 = 48 + 32 = 80$.

Thử lại thấy $2^8 + 2^{11} + 2^{12} = 48^2 + 2^{12} = 80^2$, thỏa mãn.

*Nhận xét.* Bạn Đặng Ngọc Duy (5A, TH Kế An 3, Sóc Trăng) gửi lời giải đúng.

*NGUYỄN VIỆT HẢI*

## Bài T2/520
*Cho tam giác $ABC$ nhọn. $D$ là điểm cách đều $3$ đỉnh của tam giác. Gọi $E, F$ lần lượt là trung điểm của $BC, AC$. Gọi $G$ là hình chiếu của $F$ trên $AB$, gọi $J$ là trung điểm của $DE$. Chứng minh tam giác $BGJ$ cân.*

**Lời giải.** Bài toán này áp dụng bổ đề: *"Đường thẳng qua trung điểm $2$ cạnh bên của tam giác song song với cạnh đáy"* và bổ đề đơn giản sau: *"Một tam giác là tam giác vuông khi và chỉ khi có một cạnh gấp đôi đường trung tuyến ứng với nó"*.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/524/figures/fig-06-t2.svg' | relative_url }}" alt="Hình vẽ giải Bài T2/520">
</figure>

Gọi $H$ là điểm đối xứng của $B$ qua $D$. Ta có $DA = DB = DH$. Theo Bổ đề về tam giác vuông, ta có góc $\widehat{BAH} = 90^\circ$, cho nên $GF \parallel AH$. Theo Định lý đường trung bình của tam giác áp dụng cho tam giác $ACH$ thì $GF$ đi qua trung điểm $I$ của $HC$. Mặt khác $DI$ là đường trung bình của tam giác $HBC$, cho nên $DI \parallel BC$ và $DI = BE = EC$, và do đó $DICE$ là hình bình hành. Vậy $BI$ đi qua $J$ là trung điểm của $ED$, cũng là trung điểm của $BI$. Bổ đề trong tam giác vuông $BIG$ cho ta $JG = JI = JB$ (vì $J$ là trung điểm của $BI$). Vậy tam giác $JBG$ cân tại $J$.

*Nhận xét.* Chỉ có bạn Kiều Minh Phương (7A3, THCS Lâm Thao, Phú Thọ) giải bài toán này và tự sửa lỗi in nhầm $G$ là chân đường vuông góc hạ từ $F$ xuống $AB$.

*VŨ ĐÌNH HÒA*

## Bài T3/520
*Giải hệ phương trình*
$$\begin{cases} x^3 + y = 2 & (1) \\ y^3 + z = 2 & (2) \\ z^3 + t = 2 & (3) \\ t^3 + x = 2 & (4). \end{cases}$$

**Lời giải.**

*Cách 1.* Giả sử $(x, y, z, t)$ là một nghiệm của hệ phương trình trên. Do $x, y, z, t$ có tính chất hoán vị vòng quanh, không mất tính tổng quát giả sử $x = \max\{x, y, z, t\}$. Khi đó $x \ge y,\ x \ge z,\ x \ge t$.

Nếu $x < 1$ thì $x^3 + y < 1^3 + 1 = 2$ (mâu thuẫn với $(1)$). Do đó $x \ge 1$.
- Từ $(1)$ suy ra: $y = 2 - x^3 \le 2 - 1^3$, nên $y \le 1$.
- Từ $(2)$ suy ra: $z = 2 - y^3 \ge 2 - 1^3$, nên $z \ge 1$.
- Từ $(3)$ suy ra: $t = 2 - z^3 \le 2 - 1^3$, nên $t \le 1$.

Do đó $x^3 \ge x,\ y \ge y^3,\ z^3 \ge z,\ t \ge t^3$, kết hợp với $(1), (2), (3), (4)$ ta có:
$$4 = 2 + 2 = (x^3 + y) + (z^3 + t) \ge (x + y^3) + (z + t^3) = (y^3 + z) + (t^3 + x) = 2 + 2 = 4.$$

Dấu bằng phải xảy ra, nên suy ra: $x^3 = x,\ y = y^3,\ z^3 = z,\ t = t^3$.

Với $x^3 = x$, kết hợp với $x \ge 1$, suy ra $x = 1$. Lập luận tương tự, ta có $y = z = t = 1$. Nhận thấy $x = y = z = t = 1$ thỏa mãn hệ phương trình. Vậy hệ phương trình có một nghiệm duy nhất: $(x, y, z, t) = (1, 1, 1, 1)$.

*Cách 2.* Hệ đã cho tương đương với:
$$\begin{cases} x^3 - 1 = 1 - y \\ y^3 - 1 = 1 - z \\ z^3 - 1 = 1 - t \\ t^3 - 1 = 1 - x. \end{cases}$$

Nếu $x = 1$ thì từ hệ phương trình suy ra $y = z = t = 1$.

Nếu $x > 1$, từ $(1), (2)$ và $(3)$ suy ra $y < 1,\ z > 1,\ t < 1$. Nhân theo vế các phương trình của hệ trên, ta có:
$$(x^3 - 1)(y^3 - 1)(z^3 - 1)(t^3 - 1) = (1 - y)(1 - z)(1 - t)(1 - x)$$
$$\Leftrightarrow (x^2 + x + 1)(y^2 + y + 1)(z^2 + z + 1)(t^2 + t + 1) = 1 \quad (5)$$
(do $(1 - x)(1 - y)(1 - z)(1 - t) \ne 0$).

Vì $x > 1$ và $z > 1$ nên $x^2 + x + 1 > 3;\ z^2 + z + 1 > 3$;
$$y^2 + y + 1 = \left(y + \frac{1}{2}\right)^2 + \frac{3}{4} \ge \frac{3}{4};\qquad t^2 + t + 1 = \left(t + \frac{1}{2}\right)^2 + \frac{3}{4} \ge \frac{3}{4}.$$

Từ đó vế trái của $(5)$ sẽ lớn hơn $7\dfrac{1}{2}$ (cụ thể $> 3\cdot 3\cdot \frac{3}{4}\cdot \frac{3}{4} = \frac{81}{16} > 1$) tức là lớn hơn vế phải của $(5)$, mâu thuẫn. Tương tự $x < 1$ cũng xảy ra mâu thuẫn. Vậy hệ phương trình có một nghiệm duy nhất $(x, y, z, t) = (1, 1, 1, 1)$.

*Nhận xét.* Nhiều bạn nhầm đây là hệ đối xứng nên giả sử $x \ge y \ge z \ge t$. Tuyên dương các bạn có lời giải tốt đến từ Hà Nội, Hà Tĩnh, Sóc Trăng, Tây Ninh.

*PHẠM THỊ BẠCH NGỌC*

## Bài T4/520
*Cho tứ giác $ABCD$ có $\widehat{ABD} = \widehat{ACD} = 90^\circ$. Kẻ $BH \perp AD$ tại $H$. Trên đường chéo $AC$ lấy $AI = AB$. Gọi $O$ là trung điểm của $AD$. Đường thẳng vuông góc với $OI$ tại $I$ cắt $BH$ và $CD$ lần lượt tại $E$ và $F$. Chứng minh rằng $IF = 2IE$.*

**Lời giải.**

*Cách 1* *(Theo bạn Ngô Thị An Bình, 9E, THCS Đặng Thai Mai, TP. Vinh, Nghệ An).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/524/figures/fig-06-t4-1.svg' | relative_url }}" alt="Hình vẽ giải Bài T4/520 — Cách 1">
</figure>

Gọi $M$ là trung điểm của $IA$ và $N$ là điểm đối xứng với $A$ qua $I$.

Vì $OI$ là đường trung bình của tam giác $ADN$ nên $DN \parallel OI \Rightarrow IF \perp DN$.

Mà $DC \perp IN$, nên $F$ là trực tâm tam giác $IDN$, suy ra $NF \perp DI\ (1)$.

Mặt khác, áp dụng hệ thức trong tam giác vuông $ABD$ ta có:
$$AH\cdot AD = AB^2 = AI^2 \Leftrightarrow \frac{AH}{AI} = \frac{AI}{AD}.$$

Từ đó suy ra $\triangle AHI \backsim \triangle AID$ (c.g.c). Mà $IO, HM$ là hai trung tuyến tương ứng nên $\widehat{AHM} = \widehat{AIO} \Rightarrow \widehat{MHE} = \widehat{MIE}$.

Suy ra tứ giác $HMEI$ và do đó tứ giác $MEIO$ nội tiếp. Gọi $G$ là giao điểm của $ME$ và $DI$, ta có:
$$\widehat{MHI} = \widehat{GEI} = \widehat{MOI} = \widehat{OID} = 90^\circ - \widehat{GIE} \quad (\text{vì } \widehat{OIE} = 90^\circ).$$

Suy ra: $ME \perp DI\ (2)$.

Từ $(1)$ và $(2)$ suy ra $ME \parallel NF$. Áp dụng định lí Thales ta có $\dfrac{IE}{IF} = \dfrac{IM}{IN} = \dfrac{1}{2}$, hay $IF = 2IE$.

*Cách 2.* Gọi $K$ là giao điểm thứ hai của $BH$ và đường tròn $(O)$. $J, L$ lần lượt là giao điểm thứ hai của $KI, BI$ với đường tròn $(O)$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/524/figures/fig-06-t4-2.svg' | relative_url }}" alt="Hình vẽ giải Bài T4/520 — Cách 2">
</figure>

Dễ thấy $A$ là điểm chính giữa cung $BK$, kết hợp với $AB = AI = AK$, suy ra $I$ là tâm đường tròn nội tiếp tam giác $BCK$, suy ra $J, L$ lần lượt là điểm chính giữa cung $BC$ và cung $CK$, từ đó ta có:
$$JC = JI = JB \quad \text{và} \quad LI = LC = LK.$$

Suy ra $JL$ là trung trực của $IC$, vì $M \in JL$ nên $MI = MC$. Mặt khác, tam giác $ICF$ vuông tại $C$, suy ra $M$ là trung điểm của $IF$.

Lại có, theo định lí con bướm, ta có $IE = IM$. Do đó $IF = 2IE$.

*Nhận xét.* Ngoài bạn Bình, các bạn từ Hưng Yên, Hà Tĩnh, Phú Thọ cũng cho lời giải tốt.

*NGUYỄN THANH HỒNG*

## Bài T5/520
*Giải phương trình $x + \dfrac{2x\sqrt{6}}{\sqrt{x^2 + 1}} = 1$.*

**Lời giải.** Nhận thấy nếu $x \le 0$ thì $x + \dfrac{2x\sqrt{6}}{\sqrt{x^2 + 1}} \le 0 < 1$, PT không thỏa mãn, do đó $x > 0$. Từ PT suy ra:
$$\frac{2x\sqrt{6}}{\sqrt{x^2 + 1}} = 1 - x > 0 \quad (1), \quad \text{nên } 0 < x < 1.$$

Bình phương hai vế của $(1)$, ta được:
$$\frac{24x^2}{x^2 + 1} = x^2 - 2x + 1 \Leftrightarrow 24x^2 = (x^2 + 1)(x^2 - 2x + 1) \quad (2)$$
$$\Leftrightarrow 24 = \frac{x^2 + 1}{x}\cdot \frac{x^2 - 2x + 1}{x} \Leftrightarrow 24 = \left(x + \frac{1}{x}\right)\left(x + \frac{1}{x} - 2\right).$$

Đặt $t = x + \dfrac{1}{x} > 2$ (vì $0 < x < 1$). Ta được:
$$t(t - 2) = 24 \Leftrightarrow t^2 - 2t + 1 = 25 \Leftrightarrow (t - 1)^2 = 25 \Leftrightarrow t - 1 = 5 \Leftrightarrow t = 6.$$

Do đó: $x + \dfrac{1}{x} = 6 \Leftrightarrow x^2 - 6x + 1 = 0 \Leftrightarrow x = 3 \pm 2\sqrt{2}$.

Vì $0 < x < 1$ nên $x = 3 - 2\sqrt{2}$ (thỏa mãn PT). Vậy PT có một nghiệm là $x = 3 - 2\sqrt{2}$.

*Nhận xét.* Từ PT $(2)$ có thể biến đổi:
$$(2) \Leftrightarrow 24x^2 = (x^2 - x + 1 + x)(x^2 - x + 1 - x) \Leftrightarrow (x^2 - x + 1)^2 - x^2 = 24x^2 \Leftrightarrow (x^2 - 6x + 1)(x^2 + 4x + 1) = 0.$$
Các bạn từ Thái Nguyên, Sóc Trăng, Hà Nội, Phú Thọ, Nghệ An có bài giải tốt.

*NGUYỄN ANH DŨNG*

## Bài T6/520
*Giải hệ phương trình*
$$\begin{cases} \sqrt{x} + \sqrt{y} + \sqrt{z} + 1 = 4\sqrt{xyz} \\ \dfrac{1}{2\sqrt{x} + 1} + \dfrac{1}{2\sqrt{y} + 1} + \dfrac{1}{2\sqrt{z} + 1} = \dfrac{3\sqrt{xyz}}{x + y + z}. \end{cases}$$

**Lời giải.** ĐK: $x, y, z \ge 0,\ x + y + z > 0$.

*Nhận xét:* Nếu $(x, y, z)$ là một nghiệm của hệ phương trình (HPT) thì $x, y, z > 0$.

Đặt $a = \sqrt{x},\ b = \sqrt{y},\ c = \sqrt{z}$ thì $a, b, c \ge 0$ và HPT trở thành:
$$\begin{cases} a + b + c + 1 = 4abc & (1) \\ \dfrac{1}{2a + 1} + \dfrac{1}{2b + 1} + \dfrac{1}{2c + 1} = \dfrac{3abc}{a^2 + b^2 + c^2} & (2). \end{cases}$$

Tất cả các BĐT được dùng trong bài này là BĐT Cauchy cho hai số không âm. Từ PT $(1)$ ta có:
$$4abc = a + b + c + 1 \ge 2\sqrt{ab} + 2\sqrt{c} \ge 4\sqrt[4]{abc}.$$

Kết hợp với $abc > 0$ ta suy ra $abc \ge 1 \Rightarrow t = a + b + c = 4abc - 1 \ge 3\ (3)$.

*Nhận xét:*
- Với mọi các số thực $p, q, r$, ta có: $(p + q + r)^2 = p^2 + q^2 + r^2 + 2pq + 2qr + 2rp \le 3(p^2 + q^2 + r^2)$. Do đó: $a^2 + b^2 + c^2 \ge \dfrac{1}{3}(a + b + c)^2 = \dfrac{t^2}{3}$.
- Với mọi số thực dương $p, q, r$, ta có: $\left(\dfrac{1}{p} + \dfrac{1}{q} + \dfrac{1}{r}\right)(p + q + r) = 3 + \left(\dfrac{p}{q} + \dfrac{q}{p}\right) + \left(\dfrac{q}{r} + \dfrac{r}{q}\right) + \left(\dfrac{r}{p} + \dfrac{p}{r}\right) \ge 3 + 2\cdot 3 = 9$. Do đó:
$$\frac{1}{2a + 1} + \frac{1}{2b + 1} + \frac{1}{2c + 1} \ge \frac{9}{2(a + b + c) + 3} = \frac{9}{2t + 3}.$$

Bởi vậy từ PT $(2)$ ta có:
$$\frac{t + 1}{t^2} = \frac{a + b + c + 1}{(a + b + c)^2} \ge \frac{4abc}{3(a^2 + b^2 + c^2)} = \frac{4}{9}\left(\frac{1}{2a + 1} + \frac{1}{2b + 1} + \frac{1}{2c + 1}\right) \ge \frac{4}{2t + 3}$$
$$\Rightarrow 0 \ge 4t^2 - (t + 1)(2t + 3) = 2t^2 - 5t - 3 = (t - 3)(2t + 1) \Rightarrow 3 \ge t \quad (4).$$

Từ $(3)$ và $(4)$ ta suy ra tất cả các BĐT đều trở thành đẳng thức. Suy ra: $a = b = c = 1 \Rightarrow x = y = z = 1$. Đó là nghiệm duy nhất của HPT.

*Nhận xét.* Nhiều bạn học sinh lớp 8, 9, 10, 11, 12 ở Phú Thọ, Hà Nội, Nghệ An, Thừa Thiên Huế, Đồng Tháp có lời giải đúng.

*NGUYỄN MINH ĐỨC*

## Bài T7/520
*Cho các số thực $a, b, c, d$ khác $0$ thỏa mãn $a, b, c, d \ge -2$ và có tổng bằng $4$. Chứng minh rằng*
$$\frac{1}{a^2} + \frac{1}{b^2} + \frac{1}{c^2} + \frac{1}{d^2} \ge \frac{1}{a} + \frac{1}{b} + \frac{1}{c} + \frac{1}{d} \quad (*).$$

**Lời giải** *(Kết hợp lời giải của Nguyễn Huy Hoàng, 11T, chuyên Lê Quý Đôn, Bình Định; Lê Huỳnh Nhật Nguyệt, 10 Toán, THPT chuyên Nguyễn Quang Diêu, Đồng Tháp với lời giải của tác giả).*

Xét hàm số $f(x) = \dfrac{1}{x^2} - \dfrac{1}{x}$, với $x \in [-2, 0) \cup (0, +\infty)$.

Ta sẽ chứng minh: với $a + b + c + d \le 4$ và $a, b, c, d \in [-2, 0) \cup (0, +\infty)$ thì
$$f(a) + f(b) + f(c) + f(d) \ge 0.$$

- **TH1:** Cả bốn số $a, b, c, d$ khác $0$ và đều lớn hơn hoặc bằng $-1$.
  Với mọi số thực $x \ge -1,\ x \ne 0$ ta có:
  $$\frac{1}{x^2} - \frac{1}{x} - 1 + x = \frac{1 - x - x^2 + x^3}{x^2} = \frac{(1 - x)^2(1 + x)}{x^2} \ge 0.$$
  Thay $x$ lần lượt bởi $a, b, c, d$ vào bất đẳng thức trên, ta được:
  $$f(a) + f(b) + f(c) + f(d) \ge 4 - (a + b + c + d) \ge 0 \quad \text{khi } a + b + c + d \le 4.$$

- **TH2:** Tồn tại ít nhất một trong bốn số nhỏ hơn $-1$, chẳng hạn: $-2 \le a < -1$.
  Với mọi số thực $x \ne 0$ ta có: $\left(\dfrac{1}{x} - \dfrac{1}{2}\right)^2 \ge 0$ hay $\dfrac{1}{x^2} - \dfrac{1}{x} \ge -\dfrac{1}{4}$, tức là $f(x) \ge -\dfrac{1}{4}$.
  Thay $x$ bởi $b, c, d$ rồi cộng lại, ta được:
  $$f(b) + f(c) + f(d) \ge -\frac{3}{4}.$$
  Vậy ta chỉ cần chứng minh $f(a) \ge \dfrac{3}{4}$ với mọi $-2 \le a < -1$. Thật vậy, với $-2 \le a \le \dfrac{2}{3}\ (a \ne 0)$ ta có:
  $$\frac{1}{a^2} - \frac{1}{a} - \frac{3}{4} = \frac{4 - 4a - 3a^2}{4a^2} = \frac{(2 + a)(2 - 3a)}{4a^2} \ge 0.$$
  Vậy $f(a) \ge \dfrac{3}{4}$ với mọi $-2 \le a < -1$.

BĐT $(*)$ được chứng minh. Dấu bằng xảy ra khi và chỉ khi $a = b = c = d = 1$ hoặc hoán vị của $(-2, 2, 2, 2)$.

*Nhận xét.* BĐT đúng với điều kiện $a, b, c, d \in [-2, 0) \cup (0, +\infty)$ và $a + b + c + d \le 4$. Các bạn làm đúng đến từ Bình Định, Đồng Tháp, Hà Nội, Thừa Thiên Huế, Hưng Yên.

*TẠ DUY PHƯỢNG*

## Bài T8/520
*Cho tam giác $ABC$ có $BC = a,\ AC = b,\ AB = c$. Chứng minh rằng*
$$\frac{b}{a^2 c^2}\left[a^2(b + c) + b^2(c + a) + c^2(a + b)\right] \ge \frac{6\sin^3 B}{\cos\dfrac{A}{2}\cos\dfrac{B}{2}\cos\dfrac{C}{2}}.$$
*Dấu đẳng thức xảy ra khi nào?*

**Lời giải.** Ta cần chứng minh bất đẳng thức
$$a^2(b + c) + b^2(c + a) + c^2(a + b) \ge \frac{6a^2 c^2}{b}\cdot \frac{\sin^3 B}{\cos\dfrac{A}{2}\cos\dfrac{B}{2}\cos\dfrac{C}{2}} \quad (*).$$

Thật vậy, theo định lý hàm số sin và kết quả quen thuộc $\sin\dfrac{A}{2}\cdot \sin\dfrac{B}{2}\cdot \sin\dfrac{C}{2} \le \dfrac{1}{8}$ ta có:
$$\frac{6a^2 c^2}{b}\cdot \frac{\sin^3 B}{\cos\dfrac{A}{2}\cdot \cos\dfrac{B}{2}\cdot \cos\dfrac{C}{2}} = 6abc\cdot \frac{ac}{b^2}\cdot \frac{\sin^3 B}{\cos\dfrac{A}{2}\cdot \cos\dfrac{B}{2}\cdot \cos\dfrac{C}{2}} = 48abc\cdot \sin\frac{A}{2}\cdot \sin\frac{B}{2}\cdot \sin\frac{C}{2} \le 6abc \quad (1).$$

Sử dụng bất đẳng thức Cauchy cho ba số $a^2(b + c),\ b^2(c + a),\ c^2(a + b)$ và bất đẳng thức $(b + c)(c + a)(a + b) \ge 8abc$, ta được:
$$a^2(b + c) + b^2(c + a) + c^2(a + b) \ge 3\sqrt[3]{a^2 b^2 c^2 (b + c)(c + a)(a + b)} \ge 3\sqrt[3]{8a^2 b^2 c^2\cdot abc} = 6abc \quad (2).$$

Từ $(1)$ và $(2)$ ta suy ra bất đẳng thức $(*)$ đúng, do đó bất đẳng thức ở đề bài được chứng minh. Dễ thấy đẳng thức xảy ra khi và chỉ khi tam giác $ABC$ đều.

*Nhận xét.* Nhiều bạn từ Hà Nội, Hưng Yên, Thừa Thiên Huế, Lâm Đồng, Bình Định, Đồng Tháp có lời giải tốt.

*HỒ QUANG VINH*

## Bài T9/520
*Tìm tất cả các nghiệm thực của phương trình*
$$\sum_{r=1}^n (-1)^{r-1}\frac{x(x - 1)\cdots(x - r + 1)}{(x + 1)\cdots(x + r)} = \frac{1}{2}$$
*với $n$ là số nguyên dương cho trước.*

**Lời giải.** ĐK: $x \ne -1,\ x \ne -2, \dots,\ x \ne -n$.

*Cách 1.*
- Với $n = 1$ thì PT đã cho trở thành: $\dfrac{x}{x + 1} = \dfrac{1}{2}$, có nghiệm là $x = 1$.
- Với $n = 2$ thì PT đã cho trở thành: $\dfrac{x}{x + 1} - \dfrac{x(x - 1)}{(x + 1)(x + 2)} = \dfrac{1}{2}$, có hai nghiệm là $x_1 = 1,\ x_2 = 2$.
- Giả sử với $n = k$, PT đã cho có $k$ nghiệm là $x \in \{1, 2, \dots, k\}$. Ta chứng minh PT
$$\sum_{r=1}^{k+1} (-1)^{r-1}\frac{x(x - 1)\cdots(x - r + 1)}{(x + 1)\cdots(x + r)} = \frac{1}{2} \quad (*)$$
có $k + 1$ nghiệm $x \in \{1, 2, \dots, k, k + 1\}$.
Thật vậy $(*)$ có thể viết dưới dạng:
$$\sum_{r=1}^k (-1)^{r-1}\frac{x(x - 1)\cdots(x - r + 1)}{(x + 1)\cdots(x + r)} + (-1)^k\frac{x(x - 1)\cdots(x - k)}{(x + 1)\cdots(x + k + 1)} = \frac{1}{2},$$
hay dạng $A_1(x) + A_2(x) = \dfrac{1}{2}$. Theo giả thiết quy nạp thì $A_1(i) = \dfrac{1}{2},\ \forall i \in \{1, 2, \dots, k\}$ và $A_2(i) = 0,\ \forall i \in \{1, 2, \dots, k\}$. Vậy PT $(*)$ có nghiệm $x \in \{1, 2, \dots, k\}$.

Cuối cùng ta chứng minh $(*)$ có nghiệm $k + 1$ hay tổng $S_{k+1} = \sum_{r=1}^{k+1} (-1)^{r-1}\dfrac{(k + 1)k\cdots(k - r + 2)}{(k + 2)\cdots(k + 1 + r)} = \dfrac{1}{2}$, biết $S_k = \dfrac{1}{2}$ nên điều này dễ chứng minh được. Vậy các nghiệm của PT đã cho là $x \in \{1, 2, \dots, n\}$ với $n$ đã biết.

*Cách 2.* Ta đi chứng minh:
$$\sum_{r=1}^n (-1)^{r-1}\frac{x(x - 1)\cdots(x - r + 1)}{(x + 1)\cdots(x + r)} = (-1)^{n-1}\frac{(x - 1)(x - 2)\cdots(x - n)}{2(x + 1)\cdots(x + n)} + \frac{1}{2} \quad (1).$$

Thật vậy:
- Với $n = 1$, ta có: $\dfrac{x}{x + 1} = (-1)^0 \dfrac{x - 1}{2(x + 1)} + \dfrac{1}{2}$ (đúng).
- Giả sử $(1)$ đúng với $n = k$. Ta chứng minh $(1)$ đúng với $n = k + 1$:
$$\sum_{r=1}^{k+1} (-1)^{r-1}\frac{x(x - 1)\cdots(x - r + 1)}{(x + 1)\cdots(x + r)} = (-1)^{k-1}\frac{(x - 1)(x - 2)\cdots(x - k)}{2(x + 1)\cdots(x + k)} + \frac{1}{2} + (-1)^k\frac{x(x - 1)\cdots(x - k)}{(x + 1)\cdots(x + k + 1)}$$
$$= (-1)^k\left[\frac{x(x - 1)\cdots(x - k)}{(x + 1)\cdots(x + k + 1)} - \frac{(x - 1)(x - 2)\cdots(x - k)}{2(x + 1)\cdots(x + k)}\right] + \frac{1}{2}$$
$$= (-1)^k\frac{(x - 1)(x - 2)\cdots(x - k)(2x - x - k - 1)}{2(x + 1)\cdots(x + k + 1)} + \frac{1}{2} = (-1)^k\frac{(x - 1)(x - 2)\cdots(x - k - 1)}{2(x + 1)\cdots(x + k + 1)} + \frac{1}{2}.$$

Theo nguyên lý quy nạp thì $(1)$ được chứng minh. Áp dụng đẳng thức trên vào bài toán, ta có:
$$(-1)^{n-1}\frac{(x - 1)(x - 2)\cdots(x - n)}{2(x + 1)\cdots(x + n)} + \frac{1}{2} = \frac{1}{2} \Leftrightarrow (-1)^{n-1}\frac{(x - 1)(x - 2)\cdots(x - n)}{2(x + 1)\cdots(x + n)} = 0.$$
Vì $(-1)^{n-1} \ne 0$ và $\dfrac{1}{2(x + 1)\cdots(x + n)} \ne 0$ nên PT đã cho có tập nghiệm $S = \{1, 2, \dots, n\}$.

*Nhận xét.* Cách 2 là của bạn Trần Gia Huy (10 Toán, THPT chuyên Nguyễn Bỉnh Khiêm, Quảng Nam). Ngoài ra bạn Trần Văn Quân (Hưng Yên) cũng có lời giải đúng.

*TRẦN HỮU NAM*

## Bài T10/520
*Cho dãy số $(u_n)$ được xác định như sau: $u_1 = 3;\ u_n = 4u_{n-1} + 3n^3 - 12n^2 + 12n - 4$. Chứng minh rằng với mọi số nguyên tố lẻ $p$ thì $2019\sum_{i=1}^{p-1} u_i$ luôn chia hết cho $p$.*

**Lời giải** *(của bạn Thái Nhật Minh, 10CT, THPT chuyên Nguyễn Bỉnh Khiêm, Quảng Nam).*

Ta có: $u_n + n^3 = 4[u_{n-1} + (n - 1)^3]$.

Đặt $v_n = u_n + n^3$. Suy ra $v_1 = 4,\ v_n = 4v_{n-1} \Rightarrow v_n = 4^n$. Từ đó $u_n = 4^n - n^3$.
$$\sum_{i=1}^n u_i = \sum_{i=1}^n 4^i - \sum_{i=1}^n i^3 = \frac{4}{3}(4^n - 1) - \left[\frac{n(n + 1)}{2}\right]^2.$$

Vậy
$$2019\sum_{i=1}^{p-1} u_i = 2692(4^{p-1} - 1) - \frac{2019}{4}[(p - 1)p]^2.$$

Do $p$ là số nguyên tố lẻ nên $(4, p) = 1$, từ đó: $4^{p-1} - 1 \,\vdots\, p$ (theo định lí Fermat).

Lại có: $\dfrac{2019}{4}(p - 1)^2 p^2 = 2019\left(\dfrac{p - 1}{2}\right)^2 p^2 \,\vdots\, p$.

Vậy $2019\sum_{i=1}^{p-1} u_i \,\vdots\, p$.

*Nhận xét.* Đây là bài toán tương đối dễ, nhiều bạn ở Thừa Thiên Huế, Bình Định, Hưng Yên, Bà Rịa – Vũng Tàu, Hà Nội, Đồng Tháp có lời giải tốt.

*ĐẶNG HÙNG THẮNG*

## Bài T11/520
*Tìm tất cả các hàm số $f: \mathbb{R} \to \mathbb{R}$ thoả mãn điều kiện*
$$f(f(x) - 2y) = 6x + f(f(y) + x),\quad \forall x, y \in \mathbb{R} \quad (1).$$

**Lời giải** *(Theo đa số các bạn).*

Theo $(1)$, với $y = \dfrac{1}{2}f(x)$ thì
$$f\left(f\left(\frac{1}{2}f(x)\right) + x\right) = -6x + f(0),\quad \forall x \in \mathbb{R} \quad (2).$$

Từ $(2)$ suy ra $f(x)$ là toàn ánh. Do đó tồn tại $a \in \mathbb{R}$ để $f(a) = 0$. Theo $(1)$, với $y = a$ thì
$$f(f(x) - 2a) = 6x + f(x),\quad \forall x \in \mathbb{R} \quad (3).$$

Giả sử $f(x_1) = f(x_2)$. Từ $(3)$, ta có $f(f(x_1) - 2a) = 6x_1 + f(x_1)$ và $f(f(x_2) - 2a) = 6x_2 + f(x_2)$. Suy ra $x_1 = x_2$. Vậy $f(x)$ là đơn ánh.

Theo $(1)$, với $x = 0$ thì
$$f(f(0) - 2y) = f(f(y)),\ \forall y \in \mathbb{R} \quad \text{hay} \quad f(0) - 2y = f(y),\ \forall y \in \mathbb{R} \Leftrightarrow f(y) = b - 2y,\ \forall y \in \mathbb{R},\ b \in \mathbb{R}.$$

Thử lại, ta thấy hàm $f(y) = b - 2y,\ \forall y \in \mathbb{R}$ với $b \in \mathbb{R}$ tùy ý, thỏa mãn điều kiện bài ra.

*Nhận xét.* Dạng toán cơ bản về phương trình hàm trên $\mathbb{R}$; nhiều bạn từ Bà Rịa – Vũng Tàu, Bình Định, Đắk Nông, Đồng Tháp, Thừa Thiên Huế, Hà Nội, Lâm Đồng, Quảng Nam, Tiền Giang có lời giải đúng.

*NGUYỄN VĂN MẬU*

## Bài T12/520
*Cho tam giác $ABC$, $(O)$ là tâm đường tròn ngoại tiếp. $A_0, B_0, C_0$ theo thứ tự là trung điểm của $BC, CA, AB$. $A_1, B_1, C_1$ theo thứ tự là hình chiếu của $A, B, C$ trên $BC, CA, AB$. $(O_a)$ là đường tròn đi qua $B_0, C_0$ và tiếp xúc trong với $(O)$ tại $A_2$ khác $A$, $(O_b)$ là đường tròn đi qua $C_0, A_0$ và tiếp xúc trong với $(O)$ tại $B_2$ khác $B$, $(O_c)$ là đường tròn đi qua $A_0, B_0$ và tiếp xúc trong với $(O)$ tại $C_2$ khác $C$. $A_3$ là giao điểm của $B_1 C_1$ và $B_2 C_2$. $B_3, C_3$ được xác định tương tự. Chứng minh rằng $A_3, B_3, C_3$ cùng thuộc một đường thẳng vuông góc với đường thẳng Euler của tam giác $ABC$.*

**Lời giải.**

**Bổ đề.** *Cho tam giác $ABC$, $(O)$ là đường tròn ngoại tiếp, $G$ là trọng tâm. $A_1$ là hình chiếu của $A$ trên $BC$. $B_0, C_0$ theo thứ tự là trung điểm của $CA, AB$. $(O_a)$ là đường tròn đi qua $B_0, C_0$ và tiếp xúc trong với $(O)$ tại $A_2$ khác $A$. $A_3$ là giao điểm thứ hai của $A_1 A_2$ và $(O)$. Khi đó $G$ thuộc $A_1 A_3$ và $\dfrac{\overline{GA_1}}{\overline{GA_3}} = -\dfrac{1}{2}$.*

*Chứng minh.* Gọi $A_0$ là trung điểm của $BC$; $A_4$ là giao điểm của các tiếp tuyến với $(O)$ tại $A, A_2$; $A_5$ là giao điểm của $OA_0$ và $AA_3$; $(K_a)$ là đường tròn ngoại tiếp tam giác $AB_0 C_0$ (Hình 1).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/524/figures/fig-06-t12-1.svg' | relative_url }}" alt="Hình 1 — Chứng minh bổ đề Bài T12/520">
  <figcaption>Hình 1</figcaption>
</figure>

Dễ thấy $B_0 C_0 \parallel BC$. Do đó $(K_a)$ tiếp xúc với $(O)$ tại $A$. Vậy
$$P_{A_4/(O_a)} = A_4 A_2^2 = A_4 A^2 = P_{A_4/(K_a)}.$$

Điều đó có nghĩa là $A_4$ thuộc $B_0 C_0$. Nói cách khác $A_4$ thuộc trung trực của $AA_1$. Kết hợp với $A_4 O$ là trung trực của $AA_2$, suy ra $A_4$ là tâm đường tròn ngoại tiếp tam giác $AA_1 A_2$.

Vậy:
$$(A_3 A, A_1 A) \equiv (A_3 A, A_3 A_2) + (A_1 A_2, A_1 A) \equiv (AA_4, AA_2) + \frac{1}{2}(\overrightarrow{A_4 A_2}, \overrightarrow{A_4 A}) \pmod{\pi}$$
$$\equiv (AA_4, AA_2) + (A_4 O, A_4 A) \equiv (A_4 O, AA_2) \equiv \frac{\pi}{2} \pmod{\pi}.$$

Kết hợp với $A_1 A \perp BC$, suy ra $AA_3 \parallel BC$. Từ đó, chú ý rằng $AA_1 A_0 A_5$ là hình chữ nhật, suy ra:
$$\frac{\overline{A_0 A_1}}{\overline{AA_3}} = \frac{\overline{A_0 A_1}}{2\overline{AA_5}} = \frac{\overline{A_0 A_1}}{-2\overline{A_5 A}} = \frac{\overline{A_0 A_1}}{-2\overline{A_0 A_1}} = -\frac{1}{2} = \frac{\overline{A_0 G}}{\overline{AG}}.$$

Vậy theo định lí Thales, $G$ thuộc đoạn $A_1 A_3$ và $\dfrac{\overline{GA_1}}{\overline{GA_3}} = -\dfrac{1}{2}$.

*Trở lại giải bài toán T12/520.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/524/figures/fig-06-t12-2.svg' | relative_url }}" alt="Hình 2 — Giải Bài T12/520">
  <figcaption>Hình 2</figcaption>
</figure>

Gọi $G$ là trọng tâm của tam giác $ABC$; $B_4, C_4$ là giao điểm thứ hai của $B_1 B_2,\ C_1 C_2$ và $(O)$, $(N)$ là đường tròn ngoại tiếp tam giác $A_1 B_1 C_1$ (Hình 2). Theo bổ đề trên, ta có $G = B_1 B_2 \cap C_1 C_2$;
$$\overline{GB_1}\cdot \overline{GB_2} = \frac{\overline{GB_1}}{\overline{GB_4}}\cdot \overline{GB_2}\cdot \overline{GB_4} = -\frac{1}{2}\cdot \overline{GC_2}\cdot \overline{GC_4} = \frac{\overline{GC_1}}{\overline{GC_4}}\cdot \overline{GC_2}\cdot \overline{GC_4} = \overline{GC_1}\cdot \overline{GC_2}.$$

Điều đó có nghĩa là $B_1, B_2, C_1, C_2$ cùng thuộc một đường tròn. Do đó:
$$P_{A_3/(O)} = \overline{A_3 B_2}\cdot \overline{A_3 C_2} = \overline{A_3 B_1}\cdot \overline{A_3 C_1} = P_{A_3/(N)}.$$
Tương tự: $P_{B_3/(O)} = P_{B_3/(N)};\ P_{C_3/(O)} = P_{C_3/(N)}$.

Vậy $A_3, B_3, C_3$ cùng thuộc một đường thẳng vuông góc với $ON$, đường thẳng Euler của tam giác $ABC$.

*Nhận xét.* Nhiều bạn từ Hà Nội, Bắc Ninh, Hưng Yên, Bình Định, Phú Yên, Lâm Đồng, TP. Hồ Chí Minh có lời giải tốt. Tòa soạn không nhận những lời giải được chụp bởi điện thoại.

*NGUYỄN MINH HÀ*

## Bài L1/520
*Trong thí nghiệm giao thoa sóng trên mặt nước với hai nguồn kết hợp, cùng pha $S_1$ và $S_2$ với $S_1 S_2 = 4{,}2\text{ cm}$. Khoảng cách giữa hai điểm gần nhất dao động cực đại trên $S_1 S_2$ là $0{,}5\text{ cm}$. Điểm $C$ di động trên mặt nước sao cho $CS_1$ luôn vuông góc với $CS_2$. Xác định khoảng cách lớn nhất từ $S_1$ đến $C$ khi $C$ nằm trên một vân giao thoa cực tiểu.*

**Lời giải.** Khoảng cách giữa hai cực đại liên tiếp trên $S_1 S_2$ là $i = \dfrac{\lambda}{2} \Rightarrow \lambda = 1\text{ cm}$. Vì điểm $C$ cần tìm có $CS_1$ luôn vuông góc với $CS_2$:
$$d_1^2 + d_2^2 = S_1 S_2^2.$$

Điểm $C$ nằm trên vân giao thoa cực tiểu nên $d_1 - d_2 = k\lambda$ với $k$ bán nguyên. Ta có hệ:
$$\begin{cases} d_1 - d_2 = k\lambda \\ d_1^2 + d_2^2 = 4{,}2^2 \end{cases} \quad (1).$$

Vì $C$ xa $S_1$ nhất nên $k$ là số bán nguyên gần $\left[\dfrac{4{,}2}{1}\right] = 4$ nhất $\Rightarrow k = 3{,}5$.

Thay $k$ vào $(1)$:
$$\begin{cases} d_1 - d_2 = 3{,}5 \\ d_1^2 + d_2^2 = 4{,}2^2 \end{cases} \quad (2).$$

Giải $(2)$ ta được $d_1 = 4{,}150\text{ cm}$.

*Nhận xét.* Chúc mừng các bạn Võ Hoàng Khôi Nguyên, Nguyễn Thiên Lý (11T1, THPT chuyên Nguyễn Quang Diêu, Đồng Tháp) đã có lời giải đúng.

*ĐINH THỊ THÁI QUỲNH*

## Bài L2/520
*Đoạn mạch điện $AB$ gồm hai đoạn mạch $AM$ và $MB$ mắc nối tiếp. Trên đoạn mạch $AM$ có điện trở $R = 112\,\Omega$ nối tiếp với cuộn cảm thuần có độ tự cảm thay đổi được. Đoạn mạch $MB$ chỉ chứa bóng đèn sợi đốt loại $120\text{ V} - 60\text{ W}$. Đặt vào hai đầu $A, B$ một điện áp xoay chiều $220\text{ V} - 50\text{ Hz}$. Để bóng đèn sáng bình thường thì độ tự cảm của cuộn dây là bao nhiêu?*

**Lời giải.** Điện trở của đèn: $R_0 = \dfrac{U_{dm}^2}{P_{dm}} = 240\,\Omega$.

Cường độ dòng điện hiệu dụng trong mạch bằng cường độ dòng điện định mức của đèn $I = 0{,}5\text{ A}$.

Đèn sáng bình thường nên: $U_{MB} = 120\text{ V}$.

Ta có: $U_R = IR = 56\text{ V}$.

Mặt khác: $\vec{U}_{AB} = (\vec{U}_R + \vec{U}_L) + \vec{U}_{MB}$.

$\vec{U}_R$ cùng pha với $\vec{U}_{MB}$ đồng thời chúng vuông pha với $\vec{U}_L$ nên ta có:
$$U_L = \sqrt{U_{AB}^2 - (U_R + U_{MB})^2} = 132\text{ V}.$$

Do đó để đèn sáng bình thường cần điều chỉnh độ tự cảm của cuộn dây bằng:
$$L = \frac{Z_L}{2\pi f} = \frac{U_L}{I\cdot 2\pi f} = 0{,}84\text{ H}.$$

*Nhận xét.* Rất tiếc là không có bạn nào tham gia giải bài này.

*NGUYỄN XUÂN QUANG*
