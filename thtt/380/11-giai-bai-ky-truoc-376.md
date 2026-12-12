---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 376)"
slug: "11-giai-bai-ky-truoc-376"
section: "Giải bài kì trước"
author: "Tòa soạn THTT"
issue: 380
month: "02"
year: 2009
magazine_pages: "18–27"
pages: "18–27"
lang: vi
permalink: /thtt/380/11-giai-bai-ky-truoc-376/
---

### Bài T1/376

*Trong hệ thập phân, khi viết hai số $8^{2008}$ và $125^{2008}$ liền nhau thì nhận được một số có bao nhiêu chữ số?*

**Lời giải.** Giả sử $8^{2008} = 2^{6024}$ có $m$ chữ số và $125^{2008} = 5^{6024}$ có $n$ chữ số. Khi đó $10^{m-1} < 2^{6024} < 10^m$ và $10^{n-1} < 5^{6024} < 10^n$. Nhân theo vế được $10^{m+n-2} < 10^{6024} < 10^{m+n}$, suy ra $m + n - 1 = 6024 \Rightarrow m + n = 6025$. Vậy số nhận được có **$6025$ chữ số**.

*Nhận xét (Việt Hải):* Nhiều bạn giải đúng đến từ Phú Thọ, Vĩnh Phúc, Nghệ An, Hà Tĩnh, Quảng Ngãi.

---

### Bài T2/376

*Tìm phân số $\dfrac{a}{b}$ thỏa mãn: (1) $-\dfrac{1}{2} < \dfrac{a}{b} < -\dfrac{2}{5}$; (2) $11a + 5b = 26$; (3) $200 < |a| + |b| < 230$.*

**Lời giải.** Từ $(1)$ nhân với $11$ rồi cộng $5$ được $-\dfrac{1}{2} < \dfrac{11a + 5b}{b} = \dfrac{26}{b} < \dfrac{3}{5}$. Mặt khác từ $(2)$ có $a \equiv 1 \pmod 5$, đặt $a = 5k + 1$ ($k \in \mathbb{Z}$) thì $b = -11k + 3$. Do $(1)$ nên $a, b$ trái dấu:
- Nếu $a < 0, b > 0$: $\dfrac{26}{b} < \dfrac{3}{5} \Rightarrow b > 43 \Rightarrow k < -3$. Khi đó $|a| + |b| = -a + b = -16k + 2 \in (200; 230) \Leftrightarrow -14{,}25 < k < -12{,}375 \Rightarrow k \in \{-13; -14\}$.
- Nếu $a > 0, b < 0$: $-\dfrac{1}{2} < \dfrac{26}{b} \Rightarrow -b > 52 \Rightarrow k > 5$. Khi đó $|a| + |b| = a - b = 16k - 2 \in (200; 230) \Leftrightarrow 12{,}625 < k < 14{,}5 \Rightarrow k \in \{13; 14\}$.

Bốn phân số thỏa mãn là $\dfrac{-64}{146}, \dfrac{-69}{157}, \dfrac{66}{-140}, \dfrac{71}{-151}$.

*Nhận xét (Nguyễn Xuân Bình):* Nhiều bạn xét thiếu trường hợp; các bạn giải tốt đến từ Vĩnh Phúc, Bắc Ninh, Hà Nội, Hải Dương, Quảng Trị, Quảng Ngãi.

---

### Bài T3/376

*Tìm tất cả các số tự nhiên $n \ne 0$ sao cho $A = \dfrac{1 \cdot 3 \cdot 5 \cdots (2n - 1)}{n^n}$ là số nguyên.*

**Lời giải.** Với $n = 1$ thì $A = 1 \in \mathbb{Z}$. Với $n > 1$, ta chứng minh $0 < A < 1$:
- *Cách 1:* Nhân tử và mẫu với $2 \cdot 4 \cdots 2n = 2^n n!$ ta được $A = \dfrac{(n + 1)(n + 2)\cdots(2n - 1)}{(2n)^{n-1}} < \dfrac{(2n)^{n-1}}{(2n)^{n-1}} = 1$.
- *Cách 2:* Áp dụng $ab \le \dfrac{(a + b)^2}{4}$, với mọi $k$ ta có $(2k - 1)(2n - 2k + 1) \le n^2$ (và có ít nhất một dấu bất đẳng thức nghiêm ngặt $1 \cdot (2n - 1) < n^2$ khi $n > 1$). Nhân theo vế $n$ bất đẳng thức suy ra $\bigl(1 \cdot 3 \cdots (2n - 1)\bigr)^2 < (n^n)^2$, hay $0 < A < 1$.

Vậy duy nhất $n = 1$ thỏa mãn.

*Nhận xét (Phạm Thị Bạch Ngọc):* Các bạn có lời giải tốt đến từ Hà Nội, Vĩnh Phúc, Phú Thọ, Nghệ An, Quảng Trị, Quảng Ngãi, Bạc Liêu.

---

### Bài T4/376

*Cho $a, b, c > 0$ thỏa mãn $abc = 1$. Chứng minh $\dfrac{a}{b} + \dfrac{b}{c} + \dfrac{c}{a} \ge \dfrac{3}{2}(a + b + c - 1)$. Đẳng thức xảy ra khi nào?*

**Lời giải.** Đặt $a = \dfrac{x}{z}, b = \dfrac{y}{x}, c = \dfrac{z}{y}$ ($x, y, z > 0$), bất đẳng thức trở thành:

$$2(x^3 + y^3 + z^3) + 3xyz \ge 3(x^2 y + y^2 z + z^2 x). \qquad (2)$$

Không mất tính tổng quát giả sử $z = \min(x, y, z)$. Viết lại $(2)$ dưới dạng:

$$(x - y)^2(2x + 2y - z) + (z - x)(z - y)(2z + 2y - x) \ge 0. \qquad (3)$$

- Nếu $2z + 2y \ge x$ thì $(3)$ hiển nhiên đúng (vì $z \le x, z \le y$).
- Nếu $2z + 2y < x$, tách $(3)$ thành $(x - y)^2(x - z) + (x - y)^2(x + 2y) + (z - x)(z - y)(y - x) + (z - x)(z - y)(2z + y) \ge 0$ *(các số hạng đều không âm với $x > y \ge z$ hoặc nhóm tương ứng)*.

Ngoài ra, có thể đặt $a = \dfrac{x}{y}, b = \dfrac{y}{z}, c = \dfrac{z}{x}$ rồi cộng bất đẳng thức Schur bậc $3$ cho $(xy, yz, zx)$ với ba bất đẳng thức AM–GM để suy trực tiếp điều phải chứng minh. Đẳng thức xảy ra khi $a = b = c = 1$.

*Nhận xét (Trần Hữu Nam):* Hai bạn giải đúng là Nguyễn Văn Thắng (Nghệ An) và Lương Hải Đăng (Hà Nội).

---

### Bài T5/376

*Cho tam giác $ABC$ vuông tại $A$ có đường cao $AH$, trung tuyến $BM$, phân giác $CD$ đồng quy. Tính tỉ số $\dfrac{AB}{AC}$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/380/figures/11-t5-376.svg' | relative_url }}" alt="Hình vẽ Bài T5/376 — Đường cao AH, trung tuyến BM, phân giác CD đồng quy">
  <figcaption>Hình vẽ Bài T5/376</figcaption>
</figure>

Theo định lí Ceva: $\dfrac{AD}{DB} \cdot \dfrac{BH}{HC} \cdot \dfrac{CM}{MA} = 1$. Vì $\dfrac{AD}{DB} = \dfrac{AC}{BC}$, $\dfrac{BH}{HC} = \dfrac{AB^2}{AC^2}$ và $\dfrac{CM}{MA} = 1$, ta được

$$\frac{AC}{BC} \cdot \frac{AB^2}{AC^2} = 1 \Rightarrow \frac{AB^2}{AC^2} = \frac{BC}{AC} \Rightarrow \left(\frac{AB}{AC}\right)^4 = \frac{AB^2 + AC^2}{AC^2} = 1 + \left(\frac{AB}{AC}\right)^2.$$

Đặt $t = \left(\dfrac{AB}{AC}\right)^2 > 0$, giải $t^2 - t - 1 = 0$ được $t = \dfrac{1 + \sqrt{5}}{2}$ (tỉ số vàng). Vậy $\dfrac{AB}{AC} = \sqrt{\dfrac{1 + \sqrt{5}}{2}}$.

*Nhận xét (Phan Thị Minh Nguyệt):* Nhiều bạn giải gọn đẹp đến từ Bình Định, Khánh Hòa, Phú Thọ, Vĩnh Phúc, Bắc Ninh, Nghệ An, Quảng Trị, Ninh Thuận, Thanh Hóa.

---

### Bài T6/376

*Giải phương trình $\sqrt[3]{x + 6} + \sqrt{x - 1} = x^2 - 1$.*

**Lời giải.** Điều kiện $x \ge 1$. Viết lại phương trình dưới dạng $(\sqrt[3]{x + 6} - 2) + (\sqrt{x - 1} - 1) = x^2 - 4$, nhân liên hợp và đặt nhân tử chung $(x - 2)$:

$$(x - 2)\left(\frac{1}{\sqrt[3]{(x + 6)^2} + 2\sqrt[3]{x + 6} + 4} + \frac{1}{\sqrt{x - 1} + 1} - (x + 2)\right) = 0.$$

Với $x \ge 1$, tổng hai phân thức nhỏ hơn $2$, trong khi $x + 2 \ge 3 > 2$, nên nhân tử thứ hai luôn âm. Vậy phương trình có nghiệm duy nhất $x = 2$.

*Nhận xét (Nguyễn Anh Dũng):* Rất nhiều bạn giải đúng bằng phương pháp liên hợp trên; các bạn giải tốt đến từ Vĩnh Phúc, Thanh Hóa, Nghệ An, Hà Tĩnh, Quảng Trị, Bình Định, Bến Tre, Kon Tum.

---

### Bài T7/376

*Cho tam giác $ABC$ cạnh $a, b, c$, diện tích $S$. Chứng minh*

$$a^2 b^2 + b^2 c^2 + c^2 a^2 \ge 16S^2 + \frac{1}{2}a^2(b - c)^2 + \frac{1}{2}b^2(c - a)^2 + \frac{1}{2}c^2(a - b)^2.$$

**Lời giải.** Khai triển và rút gọn hai vế, bất đẳng thức tương đương với $abc(a + b + c) \ge 16S^2$. Theo công thức Heron, $16S^2 = (a + b + c)(b + c - a)(c + a - b)(a + b - c)$, nên ta cần chứng minh $abc \ge (b + c - a)(c + a - b)(a + b - c)$. Đặt $x = b + c - a$, $y = c + a - b$, $z = a + b - c$ ($x, y, z > 0$), bất đẳng thức trở thành $(x + y)(y + z)(z + x) \ge 8xyz$, đúng theo Cauchy. Đẳng thức xảy ra khi $\triangle ABC$ đều.

*Nhận xét (Nguyễn Thanh Hồng):* Đông đảo bạn trẻ ở Bình Định, Quảng Trị, Nghệ An, Hà Tĩnh, Thanh Hóa, Nam Định, Hà Nam, Vĩnh Phúc, Bắc Ninh, Phú Thọ giải tốt.

---

### Bài T8/376

*Cho tam giác $ABC$ thỏa mãn $a + c = 2b$. Chứng minh $\dfrac{1}{r_a} + \dfrac{1}{r_c} = \dfrac{1}{h_a} + \dfrac{1}{h_c}$.*

**Lời giải.** Từ $S = (p - a)r_a = (p - c)r_c = \dfrac{a h_a}{2} = \dfrac{c h_c}{2}$, ta có $\dfrac{1}{h_a} + \dfrac{1}{h_c} = \dfrac{a + c}{2S}$ và

$$\frac{1}{r_a} + \frac{1}{r_c} = \frac{p - a}{S} + \frac{p - c}{S} = \frac{2p - (a + c)}{S} = \frac{b}{S} = \frac{a + c}{2S} \quad (\text{do } a + c = 2b).$$

Suy ra đpcm.

*Nhận xét (Hồ Quang Vinh):* Nhiều bạn giải tốt từ Hà Nội, Vĩnh Phúc, Bắc Ninh, Phú Thọ, Hải Dương, Thái Bình, Nam Định, Thanh Hóa, Nghệ An, Hà Tĩnh, Quảng Trị, Đà Nẵng, Phú Yên, Bình Định, TP. Hồ Chí Minh. Bạn Nguyễn Văn Quý còn mở rộng chứng minh được $r_a + r_c \ge h_a + h_c$.

---

### Bài T9/376

*Cho các số dương $a, b, c, x, y, z$ thỏa mãn $cy + bz = a$, $az + cx = b$, $bx + ay = c$. Tìm giá trị nhỏ nhất của $P = \dfrac{x^2}{1 + x} + \dfrac{y^2}{1 + y} + \dfrac{z^2}{1 + z}$.*

**Lời giải.** Nhân ba phương trình lần lượt với $a, b, c$ rồi giải hệ theo $bcx, cay, abz$ ta được:

$$x = \frac{b^2 + c^2 - a^2}{2bc}, \qquad y = \frac{c^2 + a^2 - b^2}{2ca}, \qquad z = \frac{a^2 + b^2 - c^2}{2ab}.$$

Đặt $F = bc\bigl((b + c)^2 - a^2\bigr) + ca\bigl((c + a)^2 - b^2\bigr) + ab\bigl((a + b)^2 - c^2\bigr)$. Áp dụng bất đẳng thức Bunyakovski:

$$F \cdot P \ge \frac{1}{2}\bigl((b^2 + c^2 - a^2) + (c^2 + a^2 - b^2) + (a^2 + b^2 - c^2)\bigr)^2 = \frac{1}{2}(a^2 + b^2 + c^2)^2.$$

Mặt khác, $(a^2 + b^2 + c^2)^2 - F = a^2(a - b)(a - c) + b^2(b - c)(b - a) + c^2(c - a)(c - b) \ge 0$ (theo bất đẳng thức Schur). Suy ra $P \ge \dfrac{1}{2}$. Đẳng thức xảy ra khi $a = b = c$ ($x = y = z = \dfrac{1}{2}$).

*Nhận xét (Nguyễn Minh Đức):* Cũng có thể diễn giải hình học $x = \cos A, y = \cos B, z = \cos C$ trong tam giác nhọn $ABC$ rồi dùng hàm lồi Jensen. Các bạn giải tốt đến từ Vĩnh Phúc, Hà Nội, Hải Dương, Thanh Hóa, Nghệ An, Quảng Ngãi, Phú Yên.

---

### Bài T10/376

*Cho hàm số $f$ liên tục trên $\mathbb{R}$ thỏa mãn $f(2010) = 2009$ và $f(x) f_4(x) = 1$ với mọi $x \in \mathbb{R}$ (với $f_4(x) = f(f(f(f(x))))$). Tính $f(2008)$.*

**Lời giải.** Gọi $D_f = f(\mathbb{R})$. Ta có $2009 \in D_f$, $f_4(2010) = \dfrac{1}{2009} \in D_f$ và $x f_3(x) = 1$ với mọi $x \in D_f$. Vì $f$ liên tục nên $D = \left[\dfrac{1}{2009}; 2009\right] \subset D_f$, trên đó $f_3(x) = \dfrac{1}{x}$. Do $f$ đơn ánh và liên tục trên $D$, hơn nữa $f_3$ nghịch biến nên $f$ nghịch biến trên $D$.

Nếu tồn tại $x_0 \in D$ sao cho $f(x_0) > \dfrac{1}{x_0}$ thì vì $f$ nghịch biến nên $f_2(x_0) < f\left(\dfrac{1}{x_0}\right)$ và $\dfrac{1}{x_0} = f_3(x_0) > f_2\left(\dfrac{1}{x_0}\right)$, kéo theo $f\left(\dfrac{1}{x_0}\right) < f_3\left(\dfrac{1}{x_0}\right) = x_0$. Kết hợp lại được $f_2(x_0) < x_0 \Rightarrow f(x_0) < f_3(x_0) = \dfrac{1}{x_0}$ (mâu thuẫn). Tương tự không có $x_0 \in D$ để $f(x_0) < \dfrac{1}{x_0}$.

Vậy $f(x) = \dfrac{1}{x}$ với mọi $x \in D$, suy ra $f(2008) = \dfrac{1}{2008}$.

*Nhận xét (Nguyễn Văn Mậu):* Các bạn giải đúng đến từ Vĩnh Phúc, Hải Dương, Thanh Hóa, Hà Tĩnh, Đà Nẵng, Đắk Lắk, Quảng Trị, Cần Thơ, Bến Tre, Phú Yên, Bình Định.

---

### Bài T11/376

*Cho dãy số dương $u_1 \ge u_2 \ge \dots \ge u_n$ ($n > 2$) thỏa mãn $u_1 = \dfrac{1004}{k}$ ($k \in \mathbb{N}^*$) và $\sum_{i=1}^n u_i = 2008$. Chứng minh có thể chọn $k$ số hạng sao cho số nhỏ nhất lớn hơn nửa số lớn nhất.*

**Lời giải.** *(Theo bạn La Hồng Quân, 10T, THPT chuyên Lam Sơn, Thanh Hóa)*

Giả sử phản chứng mọi nhóm $k$ số hạng đều có số nhỏ nhất $\le \dfrac{1}{2}$ số lớn nhất. Xét các đoạn liên tiếp $(u_1, \dots, u_k), (u_2, \dots, u_{k+1}), \dots, (u_{n-k+1}, \dots, u_n)$, ta có $u_k \le \dfrac{u_1}{2}$, $u_{k+1} \le \dfrac{u_2}{2}$, ..., $u_n \le \dfrac{u_{n-k+1}}{2}$. Cộng lại:

$$2(u_k + \dots + u_n) \le u_1 + \dots + u_{n-k+1} \le 2008 \Rightarrow u_k + \dots + u_n \le 1004 \Rightarrow u_1 + \dots + u_{k-1} \ge 1004.$$

Mặt khác $u_1 + \dots + u_{k-1} \le (k - 1)u_1 = (k - 1)\dfrac{1004}{k} < 1004$, mâu thuẫn!

*Nhận xét (Đặng Hùng Thắng):* Bạn Lê Chí Tôn (Thừa Thiên – Huế) còn chứng minh được kết quả mạnh hơn cho $k + 1$ số hạng. Các bạn có lời giải tốt khác đến từ Vĩnh Phúc, Hà Nam, Nam Định, Thanh Hóa, Nghệ An.

---

### Bài T12/376

*Cho đường tròn $(O)$, các điểm $X, Y, H$ thẳng hàng không nằm trên $(O)$ thỏa mãn $\overline{HX} \cdot \overline{HY} \ne \mathscr{P}_{H/(O)}$. Đường thẳng $d$ đi qua $H$ cắt $(O)$ tại $M, N$; $MX, NY$ cắt $(O)$ lần nữa tại $P, Q$. Chứng minh $PQ$ luôn đi qua một điểm cố định khi $d$ quay quanh $H$.*

**Lời giải.** Trước hết $PQ \nparallel XY$ (vì nếu $PQ \parallel XY$ thì $(XM, XY) \equiv (PM, PQ) \equiv (NM, NQ) \equiv (NM, NY) \pmod\pi$, suy ra $XYNM$ nội tiếp và $\overline{HX}\cdot\overline{HY} = \mathscr{P}_{H/(O)}$, mâu thuẫn). Đặt $K = PQ \cap XY$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/380/figures/11-t12-376-h1.svg' | relative_url }}" alt="Hình 1 Bài T12/376 — Trường hợp MX, NY cắt nhau tại Z">
  <figcaption>Hình 1 — Trường hợp 1: $MX$ và $NY$ cắt nhau tại $Z$</figcaption>
</figure>

- *Trường hợp 1 ($MX \cap NY = Z$):* Áp dụng định lí Menelaus cho $\triangle XYZ$ với hai cát tuyến $(K, P, Q)$ và $(H, M, N)$ rồi nhân lại:
  $$\frac{\overline{KX}}{\overline{KY}} \cdot \frac{\overline{HX}}{\overline{HY}} \cdot \frac{\mathscr{P}_{Y/(O)} \cdot \mathscr{P}_{Z/(O)}}{\mathscr{P}_{Z/(O)} \cdot \mathscr{P}_{X/(O)}} = 1 \Rightarrow \frac{\overline{KX}}{\overline{KY}} = \frac{\overline{HY}}{\overline{HX}} \cdot \frac{\mathscr{P}_{X/(O)}}{\mathscr{P}_{Y/(O)}}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/380/figures/11-t12-376-h2.svg' | relative_url }}" alt="Hình 2 Bài T12/376 — Trường hợp MX song song NY">
  <figcaption>Hình 2 — Trường hợp 2: $MX \parallel NY$</figcaption>
</figure>

- *Trường hợp 2 ($MX \parallel NY$):* Theo định lí Thales ta cũng thu được $\dfrac{\overline{KX}}{\overline{KY}} \cdot \dfrac{\overline{HX}}{\overline{HY}} = \dfrac{\overline{PX}}{\overline{QY}} \cdot \dfrac{\overline{MX}}{\overline{NY}} = \dfrac{\mathscr{P}_{X/(O)}}{\mathscr{P}_{Y/(O)}}$.

Trong cả hai trường hợp tỉ số $\dfrac{\overline{KX}}{\overline{KY}}$ không đổi nên $K$ cố định.

*Nhận xét (Nguyễn Minh Hà):* Nhiều bạn quên chứng minh $PQ \nparallel XY$. Các bạn giải tốt đến từ Vĩnh Phúc, Bắc Ninh, Thừa Thiên – Huế, Quảng Nam, Cần Thơ, Vĩnh Long.

---

### Bài L1/376

*Cho mạch điện như hình vẽ với $u_{MN} = 40\sqrt{2}\cos 100\pi t\,(\text{V})$, $R = 5\,\Omega$, vôn kế $V_1$ chỉ $15\,\text{V}$, $V_2$ chỉ $35\,\text{V}$ (điện trở vôn kế rất lớn). Tính: 1) Hệ số công suất của mạch và của cuộn dây; 2) Biểu thức $i(t)$; 3) $r, L$; 4) Công suất tiêu thụ của cuộn dây, điện trở và toàn mạch.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/380/figures/11-l1-376-mach.svg' | relative_url }}" alt="Sơ đồ mạch điện Bài L1/376">
  <figcaption>Sơ đồ mạch điện Bài L1/376</figcaption>
</figure>

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/380/figures/11-l1-376-giando.svg' | relative_url }}" alt="Giản đồ vectơ Fre-nen Bài L1/376">
  <figcaption>Giản đồ vectơ Fre-nen</figcaption>
</figure>

1. Từ giản đồ vectơ Fre-nen với $U_{MN} = 40\,\text{V}$, $U_R = 15\,\text{V}$, $U_{L,r} = 35\,\text{V}$:
   $$\cos\varphi = \frac{U_{MN}^2 + U_R^2 - U_{L,r}^2}{2 U_{MN} U_R} = \frac{1}{2} \Rightarrow \varphi = \frac{\pi}{3}.$$
   Tương tự $U_{MN}^2 = U_R^2 + U_{L,r}^2 + 2 U_R U_{L,r}\cos\varphi' \Rightarrow \cos\varphi' = \dfrac{1}{7}$.
2. Cường độ hiệu dụng $I = \dfrac{U_R}{R} = 3\,\text{A}$, trễ pha $\dfrac{\pi}{3}$ so với $u_{MN}$:
   $$i = 3\sqrt{2}\cos\left(100\pi t - \frac{\pi}{3}\right)\;(\text{A}).$$
3. Tổng trở cuộn dây $Z_{L,r} = \dfrac{35}{3}\,\Omega \Rightarrow r = Z_{L,r}\cos\varphi' = \dfrac{5}{3}\,\Omega$ và $Z_L = \sqrt{Z_{L,r}^2 - r^2} = \dfrac{20\sqrt{3}}{3}\,\Omega \Rightarrow L = \dfrac{\sqrt{3}}{15\pi}\,\text{H}$.
4. Công suất: $P_{cd} = rI^2 = 15\,\text{W}$, $P_R = RI^2 = 45\,\text{W}$, $P_{tm} = 60\,\text{W}$.

*Nhận xét (Nguyễn Văn Thuận):* Các bạn giải tốt đến từ Phú Thọ, Vĩnh Phúc, Bắc Giang, Hà Nội, Hải Dương, Thanh Hóa, Nghệ An, Quảng Nam, Quảng Ngãi, Đắk Lắk, Vĩnh Long, Bình Định.

---

### Bài L2/376

*Lò xo nhẹ độ cứng $K$ gắn một đầu cố định, đầu kia vào khối gỗ khối lượng $M$ (trượt không ma sát trên mặt bàn ngang), trên mặt trên $AB$ của khối gỗ đặt vật nhỏ khối lượng $m$ (không ma sát). Tại $t = 0$, kéo khối gỗ dãn $\Delta l$ rồi thả nhẹ. Viết phương trình chuyển động của: 1) Khối gỗ trong hệ quy chiếu gắn với bàn; 2) Vật nhỏ $m$ trong hệ quy chiếu gắn với bàn và gắn với khối gỗ.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/380/figures/11-l2-376.svg' | relative_url }}" alt="Hình vẽ Bài L2/376 — Lò xo K gắn khối gỗ M và vật nhỏ m">
  <figcaption>Hình vẽ Bài L2/376</figcaption>
</figure>

**Lời giải.**
1. Trong hệ quy chiếu gắn với bàn (gốc tại vị trí lò xo không biến dạng, chiều dương sang phải): $-KX = MX''$, nên khối gỗ dao động điều hòa với $\omega = \sqrt{\dfrac{K}{M}}$, phương trình $X = \Delta l\cos\omega t$.
2. a) Trong hệ quy chiếu gắn với bàn: theo phương ngang không có lực tác dụng lên $m$ và vận tốc ban đầu bằng $0$ nên vật $m$ đứng yên.
   b) Trong hệ quy chiếu gắn với khối gỗ (gốc $O$ là vị trí ban đầu của $m$ trên khối gỗ, chiều dương sang phải): $m$ chịu lực quán tính đóng vai trò lực hồi phục, dao động điều hòa với phương trình $x = \Delta l(1 - \cos\omega t)$.

*Nhận xét (Nguyễn Xuân Quang):* Các bạn có lời giải đúng: Nguyễn Ngọc Duy (Quảng Ngãi), Phan Thành Luân (Bình Định), Lê Quang Sáng (Bình Phước).
