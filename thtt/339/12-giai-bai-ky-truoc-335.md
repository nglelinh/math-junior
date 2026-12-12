---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 335)"
slug: "12-giai-bai-ky-truoc-335"
section: "Giải bài kì trước"
author: "Tòa soạn THTT"
issue: 339
month: "09"
year: 2005
magazine_pages: "19–29"
pages: "19–29"
lang: vi
permalink: /thtt/339/12-giai-bai-ky-truoc-335/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/339/photos/banner-giai-bai-ky-truoc.webp' | relative_url }}" alt="Chuyên mục Giải bài kì trước">
</figure>

## Bài T1/335 (Lớp 6)

*Tìm tỉ số của $A$ và $B$, biết rằng*

$$A = \frac{1}{1 \cdot 1981} + \frac{1}{2 \cdot 1982} + \dots + \frac{1}{n(1980 + n)} + \dots + \frac{1}{25 \cdot 2005},$$

$$B = \frac{1}{1 \cdot 26} + \frac{1}{2 \cdot 27} + \dots + \frac{1}{m(25 + m)} + \dots + \frac{1}{1980 \cdot 2005},$$

*trong đó $A$ có $25$ số hạng và $B$ có $1980$ số hạng.*

**Lời giải.** Dễ thấy rằng

$$\frac{1}{n(1980 + n)} = \frac{1}{1980}\left(\frac{1}{n} - \frac{1}{1980 + n}\right).$$

Áp dụng khai triển trên cho mỗi số hạng trong $A$, ta được:

$$\begin{aligned}
A &= \frac{1}{1 \cdot 1981} + \frac{1}{2 \cdot 1982} + \dots + \frac{1}{25 \cdot 2005} \\
&= \frac{1}{1980}\left(\frac{1}{1} - \frac{1}{1981} + \frac{1}{2} - \frac{1}{1982} + \dots + \frac{1}{25} - \frac{1}{2005}\right) \\
&= \frac{1}{1980}\left[\left(\frac{1}{1} + \frac{1}{2} + \dots + \frac{1}{25}\right) - \left(\frac{1}{1981} + \frac{1}{1982} + \dots + \frac{1}{2005}\right)\right]. \qquad (1)
\end{aligned}$$

Tương tự, với $\dfrac{1}{m(25 + m)} = \dfrac{1}{25}\left(\dfrac{1}{m} - \dfrac{1}{25 + m}\right)$, ta được:

$$B = \frac{1}{25}\left[\left(\frac{1}{1} + \frac{1}{2} + \dots + \frac{1}{1980}\right) - \left(\frac{1}{26} + \frac{1}{27} + \dots + \frac{1}{2005}\right)\right].$$

Nhận thấy hai biểu thức trong hai dấu ngoặc bên vế phải của $B$ có phần chung là $\dfrac{1}{26} + \dfrac{1}{27} + \dots + \dfrac{1}{1980}$, nên sau khi rút gọn ta được

$$B = \frac{1}{25}\left[\left(\frac{1}{1} + \frac{1}{2} + \dots + \frac{1}{25}\right) - \left(\frac{1}{1981} + \frac{1}{1982} + \dots + \frac{1}{2005}\right)\right]. \qquad (2)$$

Từ $(1)$ và $(2)$ suy ra $A : B = \dfrac{1}{1980} : \dfrac{1}{25}$. Vậy $\dfrac{A}{B} = \dfrac{25}{1980} = \dfrac{5}{396}$.

*Nhận xét:* Đông đảo bạn đọc tại Thanh Hóa, Nghệ An, Hải Phòng, Hà Nội, Hải Dương, Bình Định, Quảng Trị, Quảng Ngãi, Khánh Hòa, Nam Định, Vĩnh Phúc đã gửi lời giải tốt theo cách trên. *(NGUYỄN ANH DŨNG)*

---

## Bài T2/335 (Lớp 7)

*Cho tam giác $ABC$ vuông cân với đáy $BC$. Gọi $M$ và $N$ lần lượt là trung điểm của $AB$ và $AC$. Kẻ $NH \perp CM$ tại $H$. Kẻ $HE \perp AB$ tại $E$. Chứng minh rằng tam giác $ABH$ cân và $HM$ là phân giác của góc $BHE$.*

**Lời giải** *(của bạn Phạm Duy Long, 7H, THCS Lê Quý Đôn, Cầu Giấy, Hà Nội).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/339/figures/gbkt-t2-335.svg' | relative_url }}" alt="Hình vẽ lời giải bài T2/335 — Tam giác vuông cân ABC và các điểm M, N, H, E, K, Q">
  <figcaption>Hình vẽ bài T2/335</figcaption>
</figure>

a) Từ $A$ kẻ $AK \perp MC$ tại $K$ và $AQ \perp HN$ tại $Q$. Hai tam giác vuông $MAK$ và $NCH$ có $MA = NC \left(= \dfrac{1}{2}AB\right)$, $\widehat{A_1} = \widehat{C_1}$ (cùng phụ với góc $AMC$) $\Rightarrow \triangle MAK = \triangle NCH$. Suy ra $AK = HC$ $(1)$.

Dễ thấy $\triangle BAK = \triangle ACH$ (c.g.c) $\Rightarrow \widehat{BKA} = \widehat{AHC}$.

Hai tam giác vuông $AQN$ và $CHN$ có $AN = NC$, $\widehat{ANQ} = \widehat{CNH}$ $\Rightarrow \triangle AQN = \triangle CHN \Rightarrow AQ = CH$ $(2)$.

Từ $(1)$ và $(2)$ suy ra $AK = AQ \Rightarrow HA$ là tia phân giác của góc $KHQ \Rightarrow \widehat{AHQ} = 45^\circ \Rightarrow \widehat{AHC} = 135^\circ \Rightarrow \widehat{BKA} = 135^\circ$.

Từ $\widehat{BKA} + \widehat{BKH} + \widehat{AKH} = 360^\circ$ suy ra $\widehat{BKH} = 135^\circ$. $\triangle AKH$ có $\widehat{KHA} = 45^\circ$ nên nó vuông cân tại $K \Rightarrow KA = KH$. Xét hai tam giác $BKA$ và $BKH$ có $BK$ chung, $\widehat{BKA} = \widehat{BKH} = 135^\circ$, $KA = KH \Rightarrow \triangle BKA = \triangle BKH$ (c.g.c) $\Rightarrow BA = BH$, hay tam giác $ABH$ cân tại $B$.

b) Ta có $\widehat{A_1} = \widehat{H_1}$ theo $(1)$, mà $HE \parallel CA \Rightarrow \widehat{H_2} = \widehat{C_1}$ (đồng vị). Vì $\widehat{A_1} = \widehat{C_1}$ nên $\widehat{H_1} = \widehat{H_2}$ hay $HM$ là tia phân giác của góc $BHE$.

*Nhận xét:* Bài toán khá hay và khó đối với lớp 7; nhiều bạn tại Vĩnh Phúc, Nam Định, Thanh Hóa, Nghệ An, Hà Tĩnh, Khánh Hòa gửi lời giải đúng và ngắn gọn. *(NGUYỄN XUÂN BÌNH)*

---

## Bài T3/335

*Giải phương trình nghiệm nguyên:*

$$2(x^2 - y^2)^2 = x^2 + y^2 + 2z^2. \qquad (1)$$

**Lời giải.** Chú ý rằng nếu số $x = 2t$ chẵn thì $x^2 = 4t^2$, còn $x = 2t + 1$ lẻ thì $x^2 = 4t(t + 1) + 1 = 8k + 1$ ($t, k \in \mathbb{Z}$). Từ $(1)$ suy ra $x$ và $y$ phải cùng chẵn hoặc cùng lẻ.

a) Giả sử $x, y$ cùng lẻ. Lúc đó ở vế trái của $(1)$ thì $x^2 - y^2$ chia hết cho $8$, nên vế phải của $(1)$ là $x^2 + y^2 + 2z^2 = 8t + 2(1 + z^2)$ phải chia hết cho $8$, suy ra $z$ lẻ, $2(1 + z^2) = 2(8k + 2) = 8s + 4$, dẫn đến mâu thuẫn.

b) Giả sử $x, y$ cùng chẵn. Vì vế trái của $(1)$ và $x^2 + y^2$ đều chia hết cho $4$ nên ở vế phải của $(1)$ số $z$ phải chẵn. Đặt $x = 2x_1, y = 2y_1, z = 2z_1$, thay vào $(1)$ được $8(x_1^2 - y_1^2)^2 = x_1^2 + y_1^2 + 2z_1^2$ $(2)$, lập luận tương tự như trên thì $x_1, y_1, z_1$ phải chẵn. Tiếp tục như thế ta có $x = 2^n x_n, y = 2^n y_n, z = 2^n z_n$ với số $n$ nguyên dương lớn tùy ý. Điều này chỉ xảy ra khi $x = y = z = 0$.

Vậy phương trình $(1)$ có nghiệm nguyên duy nhất là $x = y = z = 0$.

*Nhận xét:* Nhiều bạn đọc tại Phú Thọ, Hà Nội, Hà Tây, Bắc Ninh, Nam Định, Hải Dương, Thanh Hóa, Nghệ An, Thừa Thiên – Huế, Đăk Lăk, Quảng Ngãi, TP. Hồ Chí Minh gửi lời giải tốt. *(VIỆT HẢI)*

---

## Bài T4/335

*Giải hệ phương trình*

$$\begin{cases}
x + y + z = 1 & (1) \\
\dfrac{x}{y} + \dfrac{y}{z} + \dfrac{z}{x} = \dfrac{x + y}{y + z} + \dfrac{y + z}{x + y} + 1 & (2)
\end{cases}$$

*trong đó $x, y, z$ là các số dương.*

**Lời giải.** Ta sẽ chứng minh:

$$\frac{x}{y} + \frac{y}{z} + \frac{z}{x} \ge \frac{x + y}{y + z} + \frac{y + z}{x + y} + 1. \qquad (3)$$

Biến đổi tương đương:

$$(3) \Leftrightarrow \frac{x(y + z)(x + y)}{y} + \frac{y(y + z)(x + y)}{z} + \frac{z(y + z)(x + y)}{x} \ge (x + y)^2 + (y + z)^2 + (x + y)(y + z)$$

$$\Leftrightarrow \frac{x^2 z}{y} + x^2 + xy + xz + \frac{y^2(x + y)}{z} + y^2 + xy + z^2 + yz + \frac{yz(y + z)}{x} \ge x^2 + xz + z^2 + 3y^2 + 3xy + 3yz$$

$$\Leftrightarrow \frac{x^2 z}{y} + \frac{y^2(x + y)}{z} + \frac{yz(y + z)}{x} \ge xy + 2yz + 2y^2. \qquad (4)$$

Áp dụng BĐT Cô-si vào vế trái của $(4)$ được

$$\frac{1}{2}\left(\frac{x^2 z}{y} + \frac{y^3}{z}\right) + \frac{1}{2}\left(\frac{x^2 z}{y} + \frac{z^2 y}{x}\right) + \frac{1}{2}\left(\frac{y^3}{z} + \frac{z^2 y}{x}\right) + y^2\left(\frac{z}{x} + \frac{x}{z}\right) \ge xy + \left(\sqrt{xz^3} + \sqrt{\frac{y^4 z}{x}}\right) + 2y^2 \ge xy + 2yz + 2y^2.$$

Vậy BĐT $(4)$ đúng nên BĐT $(3)$ được chứng minh. Đẳng thức ở $(3)$ xảy ra $\Leftrightarrow x = y = z$. Kết hợp với $(1), (2)$ ta được hệ có nghiệm duy nhất $\left(\dfrac{1}{3}, \dfrac{1}{3}, \dfrac{1}{3}\right)$.

*Nhận xét:* Lưu ý không được suy luận sai kiểu "$\text{VT}(2) \ge 3, \text{VP}(2) \ge 3$ nên dấu bằng xảy ra khi $x = y = z$", vì vẫn có thể xảy ra $\text{VT}(2) = \text{VP}(2) = \alpha > 3$; bắt buộc phải chứng minh $(3)$ và chỉ ra điều kiện đẳng thức. Có 24 bạn tham gia giải, trong đó 13 bạn giải đúng. *(TRẦN HỮU NAM)*

---

## Bài T5/335

*Tìm giá trị nhỏ nhất của biểu thức*

$$P = \left(3 + \frac{1}{a} + \frac{1}{b}\right)\left(3 + \frac{1}{b} + \frac{1}{c}\right)\left(3 + \frac{1}{c} + \frac{1}{a}\right)$$

*trong đó các số dương $a, b, c$ thỏa mãn điều kiện $a + b + c \le \dfrac{3}{2}$.*

**Lời giải** *(của nhiều bạn).* Đặt $\dfrac{1}{a} + \dfrac{1}{b} = x$, $\dfrac{1}{b} + \dfrac{1}{c} = y$, $\dfrac{1}{c} + \dfrac{1}{a} = z$ ($x, y, z > 0$), ta có

$$P = (3 + x)(3 + y)(3 + z) = 27 + 9(x + y + z) + 3(xy + yz + zx) + xyz.$$

Áp dụng BĐT Cô-si:

$$x + y + z \ge 3\sqrt[3]{xyz}, \qquad xy + yz + zx \ge 3\sqrt[3]{(xyz)^2},$$

$$xyz = \left(\frac{1}{a} + \frac{1}{b}\right)\left(\frac{1}{b} + \frac{1}{c}\right)\left(\frac{1}{c} + \frac{1}{a}\right) \ge \frac{2}{\sqrt{ab}} \cdot \frac{2}{\sqrt{bc}} \cdot \frac{2}{\sqrt{ca}} = \frac{8}{abc}, \qquad (1)$$

$$\frac{3}{2} \ge a + b + c \ge 3\sqrt[3]{abc} \Rightarrow abc \le \frac{1}{8}. \qquad (2)$$

Từ $(1)$ và $(2)$ suy ra $xyz \ge 64$. Do đó

$$P \ge 27 + 27\sqrt[3]{xyz} + 9\sqrt[3]{(xyz)^2} + xyz = \left(3 + \sqrt[3]{xyz}\right)^3 \ge (3 + \sqrt[3]{64})^3 = 343.$$

$\min P = 343$ khi và chỉ khi $a = b = c = \dfrac{1}{2}$.

*Nhận xét:* Một số bạn còn tổng quát hóa: với $m > 0$ và $a_i > 0$ ($i = 1, \dots, n, n \ge 3$) thỏa mãn $a_1 + \dots + a_n \le b$, $S = \sum \dfrac{1}{a_i}$, biểu thức $P = \prod_{i=1}^n \left(m + S - \dfrac{1}{a_i}\right)$ có $\min P = \left(m + \dfrac{n(n-1)}{b}\right)^n$ khi $a_1 = \dots = a_n = \dfrac{b}{n}$. *(PHẠM THỊ BẠCH NGỌC)*

---

## Bài T6/335

*Cho hình bình hành $ABCD$ có góc $BAD$ tù. Trong miền góc $BAD$, dựng tam giác $ADE$ vuông cân với đáy $AE$, tam giác $ABF$ vuông cân với đáy $AF$. Gọi $M$ là trung điểm của $EF$. Đoạn $MB$ cắt $CF$ tại $K$, đoạn $MD$ cắt $CE$ tại $H$. Chứng minh rằng $HK$ song song với $BD$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/339/figures/gbkt-t6-335-h1.svg' | relative_url }}" alt="Hình vẽ lời giải bài T6/335 — Trường hợp tổng quát">
  <figcaption>Hình vẽ bài T6/335 (trường hợp tổng quát)</figcaption>
</figure>

Từ $\widehat{ADC} = \widehat{ABC}$ suy ra $\widehat{CDE} = \widehat{FBC}$. Mà $DC = AB = BF$, $DE = AD = BC$ suy ra $\triangle CDE = \triangle FBC$, nên $CE = CF$ và $\widehat{DEC} = \widehat{BCF}$.

Ta có

$$\widehat{ECF} = 360^\circ - \widehat{BCD} - \widehat{DCE} - \widehat{BCF} = 360^\circ - \widehat{BCD} - (180^\circ - \widehat{CDE}) = 360^\circ - \widehat{BCD} - \widehat{ADC} - 90^\circ = 90^\circ,$$

tức $\triangle CEF$ vuông cân tại $C$. Suy ra $CM = ME = MF$, $\widehat{MEC} = \widehat{MCF} = \widehat{MFC}$, $CM \perp EF$. Từ đó $\widehat{DEM} = \widehat{BCM}$, do đó $\triangle DEM = \triangle BCM$. Rút ra $DM = BM$ $(1)$ và $\widehat{HME} = \widehat{CMK}$. Nên $\triangle HME = \triangle KMC$, suy ra $HM = KM$ $(2)$.

Từ $(1)$ và $(2)$ ta được $HK \parallel BD$ (đpcm).

Khi $\widehat{DEC} = \widehat{BCF} = 135^\circ$ thì $H \equiv E, K \equiv C$, ta có $D, E, F$ thẳng hàng. Khi đó $\triangle MCE, \triangle MBD$ là các tam giác vuông cân nên $\widehat{MEC} = \widehat{MDB} = 45^\circ$. Vậy $HK \parallel BD$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/339/figures/gbkt-t6-335-h2.svg' | relative_url }}" alt="Hình vẽ lời giải bài T6/335 — Trường hợp đặc biệt D, E, F thẳng hàng">
  <figcaption>Trường hợp đặc biệt $D, E, F$ thẳng hàng ($H \equiv E, K \equiv C$)</figcaption>
</figure>

*Nhận xét:* Bạn Nguyễn Thị Dung (THCS TTr Kim Thành, Hải Dương) nhận xét chỉ cần $\triangle ADE$ và $\triangle ABF$ cân có $\widehat{ADE} = \widehat{ABF} > \widehat{ABC}$ thì bài toán vẫn đúng. *(VŨ KIM THỦY)*

---

## Bài T7/335

*Cho tam giác cân $ABC$ với $\widehat{ABC} = 120^\circ$. Gọi $D$ là giao điểm của đường thẳng $BC$ với tiếp tuyến tại $A$ của đường tròn ngoại tiếp tam giác $ABC$. Đường thẳng qua $D$ và qua tâm $O$ của đường tròn lần lượt cắt $AB$ và $AC$ tại $E$ và $F$. Gọi $M, N$ theo thứ tự là trung điểm của $AB$ và $AC$. Chứng minh rằng các đường thẳng $AO, MF, NE$ đồng quy.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/339/figures/gbkt-t7-335.svg' | relative_url }}" alt="Hình vẽ lời giải bài T7/335 — Tam giác cân ABC góc B bằng 120 độ và sự đồng quy tại H">
  <figcaption>Hình vẽ bài T7/335</figcaption>
</figure>

Rõ ràng tam giác $ABC$ cân tại $B$. Do $\triangle AOB$ đều và $OB \perp AC$ nên $N$ là trung điểm của $OB$. Xét $\triangle ADB$ có $\widehat{ABD} = 60^\circ, \widehat{DAB} = 30^\circ$ nên $DB = \dfrac{1}{2}AB = \dfrac{1}{2}BC$; và $BC \parallel OA$, dẫn đến

$$\frac{EB}{EA} = \frac{DB}{OA} = \frac{DB}{BC} = \frac{1}{2}. \qquad (1)$$

Giả sử $H$ là giao điểm thứ hai của $AO$ với đường tròn $(O)$; $P$ là trung điểm của $AE$, khi đó $EH \parallel OP$. Mặt khác từ $(1)$ ta thấy $E$ là trung điểm của $BP$, suy ra $EN \parallel OP$. Do đó ba điểm $H, N, E$ thẳng hàng.

Tiếp theo, gọi $I, K$ lần lượt là các giao điểm của đường thẳng $HF$ với $BC$ và $BO$, ta có

$$\frac{FD}{FO} = \frac{CD}{OA} = \frac{DC}{BC} = \frac{3}{2}. \qquad (2)$$

Lại do $\dfrac{OH}{DI} = \dfrac{FO}{FD}$ nên thay vào $(2)$ được $\dfrac{OH}{DI} = \dfrac{BC}{DC} = \dfrac{2}{3}$, hay $DI = DC = \dfrac{3}{2}BC$. Từ đó $OH = \dfrac{1}{2}IB$, vậy $\dfrac{KO}{KB} = \dfrac{OH}{IB} = \dfrac{1}{2} \Rightarrow K$ là trọng tâm $\triangle ABH$, nói cách khác $HK$ đi qua trung điểm $M$ của đoạn $AB$.

Tóm lại, ba đường thẳng $AO, MF, NE$ đồng quy tại điểm $H$ (đpcm).

*Nhận xét:* Bài toán cũng có thể giải bằng định lí Mê-nê-la-uyt hoặc Xê-va, và kết quả vẫn đúng cho tam giác $ABC$ bất kì. *(HỒ QUANG VINH)*

---

## Bài T8/335

*Xét đa thức $T(x) = x^3 + 17x^2 - 1239x + 2001$. Đặt $T_1(x) = T(x)$ và $T_{n+1}(x) = T(T_n(x))$ với mọi $n = 1, 2, 3, \dots$. Chứng minh rằng tồn tại một số nguyên $n > 1$ sao cho $T_n(x) - x$ chia hết cho $2003$ với mọi số nguyên $x$.*

**Lời giải.** Kí hiệu $x \equiv y$ thay cho $x \equiv y \pmod{2003}$.

**Bổ đề 1.** $x^3 \equiv y^3 \Leftrightarrow x \equiv y$ ($\forall x, y \in \mathbb{Z}$).

*Chứng minh.* Chỉ cần chứng minh $x^3 \equiv y^3 \Rightarrow x \equiv y$. Nếu $x \equiv 0$ thì $y \equiv 0$ (vì $2003$ là số nguyên tố) $\Rightarrow x \equiv y$. Nếu $x$ không chia hết cho $2003$ thì $y$ không chia hết cho $2003$. Theo định lí Fermat nhỏ: $x^{2002} \equiv y^{2002} \equiv 1$. Vì $x^3 \equiv y^3$ nên $x^{2001} \equiv y^{2001} \Rightarrow x^{2001} y \equiv y^{2002} \Rightarrow x^{2001} y \equiv x^{2002} \Rightarrow y \equiv x$.

**Bổ đề 2.** $T(x) \equiv T(y) \Leftrightarrow x \equiv y$ ($\forall x, y \in \mathbb{Z}$).

*Chứng minh.* $T(x) = (x - 662)^3 + 2003(x^2 - 657x) + 2001 + 662^3$. Do đó $T(x) \equiv T(y) \Leftrightarrow (x - 662)^3 \equiv (y - 662)^3 \Leftrightarrow x - 662 \equiv y - 662 \Leftrightarrow x \equiv y$.

Trở lại bài toán. Đặt $A = \{0; 1; 2; \dots; 2002\}$. Với mỗi $x \in A$, xét dãy $T_1(x), T_2(x), \dots, T_{2004}(x)$. Theo nguyên lí Đi-rích-lê tồn tại $1 \le a < b \le 2004$ mà $T_a(x) \equiv T_b(x) \Rightarrow T_a(x) \equiv T_a(T_{b-a}(x)) \Rightarrow T_{b-a}(x) \equiv x$ (theo bổ đề 2). Vậy với mỗi $x \in A$, tồn tại $n_x \in \mathbb{N}^*$ mà $T_{n_x}(x) \equiv x$. Lấy một bội chung $n > 1$ của $n_0, n_1, \dots, n_{2002}$. Khi đó:

- Với mỗi $x \in A$, $T_{n_x}(x) \equiv x \Rightarrow T_{kn_x}(x) \equiv x$ ($\forall k \in \mathbb{N}^*$), mà $n \vdots n_x$ nên $T_n(x) \equiv x$.
- Với mỗi $x \notin A$, tồn tại $y \in A$ mà $x \equiv y \Rightarrow T_n(x) \equiv T_n(y) \equiv y \equiv x$.

Vậy tồn tại $n > 1$ mà $(T_n(x) - x) \vdots 2003$ ($\forall x \in \mathbb{Z}$).

*Nhận xét:* Tổng quát, với đa thức $T(x) \in \mathbb{Z}[x]$ và $m \ne 0$ thỏa mãn $(T(x) - T(y)) \vdots m \Leftrightarrow (x - y) \vdots m$, tồn tại vô số $n \in \mathbb{N}^*$ sao cho $(T_n(x) - x) \vdots m$ ($\forall x \in \mathbb{Z}$). Bạn Vũ Văn Quang (12A1, THPT chuyên Vĩnh Phúc) chứng minh bổ đề 2 đẹp bằng $27T(x) = (3x + 17)^3 - 2003 \cdot 18x + (2001 \cdot 27 - 17^3)$. *(HOÀNG TRỌNG HẢO)*

---

## Bài T9/335

*Xét dãy số $(x_n)$ ($n = 1, 2, 3, \dots$) được xác định bởi $x_1 = 2$ và $x_{n+1} = \dfrac{1}{2}(x_n^2 + 1)$ với mọi $n = 1, 2, 3, \dots$. Đặt $S_n = \dfrac{1}{1 + x_1} + \dfrac{1}{1 + x_2} + \dots + \dfrac{1}{1 + x_n}$. Tính phần nguyên của $S_{2005}$ và tính giới hạn của $S_n$ khi $n$ tăng lên vô hạn.*

**Lời giải** *(của đa số các bạn).* Ta có $x_{n+1} - x_n = \dfrac{1}{2}(x_n - 1)^2 \ge 0$ ($\forall n \ge 1$), nên $(x_n)$ tăng và $x_n \ge x_1 = 2$. Nếu $(x_n)$ bị chặn trên thì tồn tại $\lim x_n = a \ge 2$, suy ra $a = \dfrac{1}{2}(a^2 + 1) \Leftrightarrow a = 1$ (vô lí). Vậy $\lim_{n \to +\infty} x_n = +\infty$.

Viết lại $x_{n+1} = \dfrac{1}{2}(x_n^2 + 1)$ dưới dạng

$$\frac{1}{x_n + 1} = \frac{1}{x_n - 1} - \frac{1}{x_{n+1} - 1}.$$

Từ đây suy ra

$$S_n = \frac{1}{1 + x_1} + \frac{1}{1 + x_2} + \dots + \frac{1}{1 + x_n} = \frac{1}{x_1 - 1} - \frac{1}{x_{n+1} - 1} = 1 - \frac{1}{x_{n+1} - 1}.$$

Do $0 < \dfrac{1}{x_{n+1} - 1} < 1$ nên $[S_n] = 0$ ($\forall n = 1, 2, 3, \dots$). Suy ra $[S_{2005}] = 0$ và $\lim_{n \to \infty} S_n = 1$.

*Nhận xét:* Bài toán thuộc loại dễ, rất đông bạn đọc lớp 10 trên toàn quốc giải đúng. *(NGUYỄN VĂN MẬU)*

---

## Bài T10/335

*Xét dãy số $(a_n)$ ($n = 1, 2, 3, \dots$) được xác định bởi $a_1 = \dfrac{1}{2}$ và $a_{n+1} = \left(\dfrac{1 - (1 - a_n^2)^{1/2}}{2}\right)^{1/2}$ với mọi $n = 1, 2, 3, \dots$. Chứng minh rằng $a_1 + a_2 + \dots + a_{2005} < 1{,}03$.*

**Lời giải** *(của nhiều bạn).* Chú ý: Nếu $x = \sin\varphi$ ($0 < \varphi < \dfrac{\pi}{2}$) thì $(1 - x^2)^{1/2} = \cos\varphi$, suy ra

$$\left(\frac{1 - (1 - x^2)^{1/2}}{2}\right)^{1/2} = \left(\frac{1 - \cos\varphi}{2}\right)^{1/2} = \sin\frac{\varphi}{2}.$$

Ta có $a_1 = \dfrac{1}{2} = \sin\dfrac{\pi}{6}$. Bằng quy nạp theo $n$ được $a_n = \sin\dfrac{\pi}{3 \cdot 2^n}$ với mọi $n = 1, 2, 3, \dots$.

Sử dụng bất đẳng thức $\sin x < x$ với mọi $x > 0$, ta có:

$$\begin{aligned}
a_1 + a_2 + \dots + a_{2005} &= \sin\frac{\pi}{3 \cdot 2} + \sin\frac{\pi}{3 \cdot 2^2} + \dots + \sin\frac{\pi}{3 \cdot 2^{2005}} \\
&< \frac{1}{2} + \frac{\pi}{3 \cdot 2^2} + \dots + \frac{\pi}{3 \cdot 2^{2005}} \\
&= \frac{1}{2} + \frac{\pi}{6}\left(\frac{1}{2} + \frac{1}{2^2} + \dots + \frac{1}{2^{2004}}\right) = \frac{1}{2} + \frac{\pi}{6}\left(1 - \frac{1}{2^{2004}}\right) \\
&< \frac{1}{2} + \frac{\pi}{6} < \frac{1}{2} + \frac{3{,}18}{6} = 1{,}03 \quad \text{(đpcm)}.
\end{aligned}$$

*Nhận xét:* Hơn 100 bạn gửi lời giải đúng bằng phương pháp lượng giác hóa như trên. *(NGUYỄN MINH ĐỨC)*

---

## Bài T11/335

*Chứng minh rằng đối với tam giác $ABC$ bất kì ta có*

$$\cos A + \cos B + \cos C \le 1 + \frac{1}{6}\left(\cos^2\frac{A - B}{2} + \cos^2\frac{B - C}{2} + \cos^2\frac{C - A}{2}\right).$$

**Lời giải** *(của bạn Trần Văn Linh, lớp 11 Toán, THPT Lê Quý Đôn, TP Vũng Tàu, Bà Rịa – Vũng Tàu).*

Ta có:

$$\left(\cos\frac{A - B}{2} - 2\sin\frac{C}{2}\right)^2 \ge 0 \Rightarrow \cos^2\frac{A - B}{2} + 4\sin^2\frac{C}{2} \ge 4\cos\frac{A - B}{2}\sin\frac{C}{2}$$

$$\Rightarrow \cos^2\frac{A - B}{2} + 2(1 - \cos C) \ge 4\cos\frac{A - B}{2}\cos\frac{A + B}{2} \Rightarrow \cos^2\frac{A - B}{2} + 2 \ge 2(\cos A + \cos B + \cos C).$$

Tương tự, ta có:

$$\cos^2\frac{B - C}{2} + 2 \ge 2(\cos A + \cos B + \cos C), \qquad \cos^2\frac{C - A}{2} + 2 \ge 2(\cos A + \cos B + \cos C).$$

Cộng ba bất đẳng thức lại suy ra:

$$\cos^2\frac{A - B}{2} + \cos^2\frac{B - C}{2} + \cos^2\frac{C - A}{2} + 6 \ge 6(\cos A + \cos B + \cos C)$$

$$\Rightarrow \cos A + \cos B + \cos C \le 1 + \frac{1}{6}\left(\cos^2\frac{A - B}{2} + \cos^2\frac{B - C}{2} + \cos^2\frac{C - A}{2}\right).$$

Đẳng thức xảy ra $\Leftrightarrow \triangle ABC$ đều.

*Nhận xét:* Ngoài cách trên, nhiều bạn giải gọn qua BĐT $\sin\dfrac{A}{2}\sin\dfrac{B}{2}\sin\dfrac{C}{2} \le \dfrac{1}{8}\cos\dfrac{B-C}{2}\cos\dfrac{C-A}{2}\cos\dfrac{A-B}{2}$. *(NGUYỄN MINH HÀ)*

---

## Bài T12/335

*Tam giác $ABC$ có $BC = a, CA = b, AB = c$ và diện tích bằng $S$. Giả sử các điểm $M, N, P$ theo thứ tự nằm trên các cạnh $BC, CA, AB$. Chứng minh rằng*

$$ab \cdot MN^2 + bc \cdot NP^2 + ca \cdot PM^2 \ge 4S^2. \qquad (*)$$

*Đẳng thức xảy ra khi nào?*

**Lời giải.** Trước hết, theo *Bổ đề Mi-ken (Miquel)*, ba đường tròn $(ANP), (BPM)$ và $(CMN)$ đồng quy ở một điểm $J$ (*điểm Mi-ken*).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/339/figures/gbkt-t12-335.svg' | relative_url }}" alt="Hình vẽ lời giải bài T12/335 — Điểm Miquel J của tam giác ABC">
  <figcaption>Hình vẽ bài T12/335</figcaption>
</figure>

Vì $M \in BC, N \in CA, P \in AB$ nên $J$ thuộc miền $\triangle ABC$. Do $bc\sin A = ca\sin B = ab\sin C = 2S$, gọi vế trái của $(*)$ là $u$ thì $u = 2Sv$, trong đó:

$$v = \frac{NP^2}{\sin A} + \frac{PM^2}{\sin B} + \frac{MN^2}{\sin C}. \qquad (1)$$

Từ đó $u \ge 4S^2 \Leftrightarrow v \ge 2S$ $(**)$.

### Lời giải 1

Từ ba đường tròn $(ANP), (BPM), (CMN)$ đồng quy tại $J$, ta có $\widehat{JMB} = \widehat{JNC} = \widehat{JPA} = \varphi$. Áp dụng định lí hàm số sin vào các cặp tam giác nội tiếp ba đường tròn trên, ta được:

$$\frac{NP}{JA\sin A} = \frac{PM}{JB\sin B} = \frac{MN}{JC\sin C} = \frac{1}{\sin\varphi} = k \quad (k \ge 1). \qquad (2)$$

Từ $(1)$ và $(2)$ suy ra $v = k(JA \cdot NP + JB \cdot PM + JC \cdot MN)$ $(3)$. Gọi $S_1, S_2, S_3$ là diện tích các tứ giác $JNAP, JPBM, JMCN$, ta có $S_1 + S_2 + S_3 = S$ và $2S_1 = JA \cdot NP\sin\theta_1$, $2S_2 = JB \cdot PM\sin\theta_2$, $2S_3 = JC \cdot MN\sin\theta_3$ ($\theta_1, \theta_2, \theta_3$ là góc giữa hai đường chéo mỗi tứ giác). Do đó:

$$v = 2k\left(\frac{S_1}{\sin\theta_1} + \frac{S_2}{\sin\theta_2} + \frac{S_3}{\sin\theta_3}\right) \ge 2S \quad \text{(do } \sin\theta_i \le 1, k \ge 1\text{)}.$$

Đẳng thức xảy ra $\Leftrightarrow \varphi = \theta_1 = \theta_2 = \theta_3 = 90^\circ \Leftrightarrow J$ trùng tâm nội tiếp $I$ của $\triangle ABC$ và $M, N, P$ là các tiếp điểm của $(I)$ với $BC, CA, AB$.

### Lời giải 2

Từ $(2)$ và định lí hàm số sin trong $\triangle ABC$ ta được

$$v = \frac{k^2}{2R}(a \cdot JA^2 + b \cdot JB^2 + c \cdot JC^2) = \frac{1}{2R\sin^2\varphi} q, \qquad q = a \cdot JA^2 + b \cdot JB^2 + c \cdot JC^2.$$

Từ $(a\overrightarrow{JA} + b\overrightarrow{JB} + c\overrightarrow{JC})^2 \ge 0$, khai triển và rút gọn được $(a + b + c)(q - abc) \ge 0 \Rightarrow q \ge abc$. Đẳng thức xảy ra khi $J \equiv I$. Suy ra $v \ge \dfrac{q}{2R} \ge \dfrac{abc}{2R} = 2S$ (đpcm).

*Nhận xét:* Bạn Vũ Văn Quang (12A1, THPT chuyên Vĩnh Phúc) còn có lời giải ngắn độc đáo dùng tâm tỉ cự $I$ ($a\overrightarrow{IM} + b\overrightarrow{IN} + c\overrightarrow{IP} = \vec{0}$) dẫn đến đồng nhất thức $u = (a \cdot IM + b \cdot IN + c \cdot IP)^2 + ab(IM - IN)^2 + bc(IN - IP)^2 + ca(IP - IM)^2 \ge (2S)^2$. Bạn Đỗ Đình Thọ (10T, THPT Nguyễn Trãi, Hải Dương) tổng quát hóa cho đa giác lồi $n$ cạnh ngoại tiếp đường tròn. *(NGUYỄN ĐĂNG PHÁT)*

---

## Bài L1/335

*Một cái bục bắt đầu chuyển động trên mặt phẳng ngang bởi một lực kéo $\vec{F}$ có phương nằm ngang và có độ lớn không đổi. Nhờ một cái phễu cố định, cát chảy vào bục theo phương thẳng đứng với tốc độ không đổi $\mu$ (kg/s). Xác định vận tốc và gia tốc của bục theo thời gian $t$. Biết rằng ở thời điểm đầu $t = 0$ khối lượng của bục là $m_0$ và vận tốc của bục là $v_0 = 0$. Bỏ qua mọi ma sát.*

**Lời giải.** Độ biến thiên động lượng của hệ trong thời gian $dt$ là $d[(m_0 + \mu t)v] = F\,dt$. Tích phân hai vế: $Ft = (m_0 + \mu t)v + C$. Lúc đầu $t = 0$ thì $v = 0$, suy ra $C = 0$ và $Ft = (m_0 + \mu t)v$. Từ đó:

$$v = \frac{Ft}{m_0 + \mu t}, \qquad a = v' = \frac{Fm_0}{(m_0 + \mu t)^2}.$$

*(MAI ANH)*

---

## Bài L2/335

*Một bơm không khí có pittông $P$ được dùng để hút không khí trong một bình thể tích $V$ với hai van $K_1$ và $K_2$ (hình vẽ). Cứ sau một nhát bơm (một lần kéo $P$ lên và đẩy $P$ xuống) sẽ hút được một thể tích là $\Delta V$ (thể tích của ống bơm). Hỏi sau bao nhiêu nhát bơm thì áp suất khí trong bình giảm đi $n$ lần. Coi quá trình là đẳng nhiệt, khí là khí lí tưởng.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/339/figures/gbkt-l2-335.svg' | relative_url }}" alt="Sơ đồ bơm không khí bài L2/335 gồm bình thể tích V, pittông P và hai van K1, K2">
  <figcaption>Hình vẽ bài L2/335</figcaption>
</figure>

Gọi $p_0$ là áp suất khí lúc đầu; $p_1, p_2, \dots, p_m$ là áp suất khí sau nhát bơm thứ $1, 2, \dots, m$. Do quá trình là đẳng nhiệt, khí là khí lí tưởng, áp dụng định luật Boyle–Mariotte, ta có:

$$p_0 V = p_1(V + \Delta V) \Rightarrow p_1 = p_0\left(\frac{V}{V + \Delta V}\right), \quad \dots, \quad p_m = p_{m-1}\left(\frac{V}{V + \Delta V}\right).$$

Suy ra

$$p_m = p_0\left(\frac{V}{V + \Delta V}\right)^m.$$

Giả sử sau $m$ nhát bơm áp suất khí trong bình giảm đi $n$ lần ($p_m = p_0 / n$), ta có

$$\frac{1}{n} = \left(\frac{V}{V + \Delta V}\right)^m \Rightarrow n = \left(1 + \frac{\Delta V}{V}\right)^m \Rightarrow m = \log_{\left(1 + \frac{\Delta V}{V}\right)} n = \frac{\log n}{\log\left(1 + \dfrac{\Delta V}{V}\right)}.$$

*(ANH HOÀNG)*
