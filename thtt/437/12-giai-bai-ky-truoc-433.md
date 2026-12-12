---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 433)"
slug: "12-giai-bai-ky-truoc-433"
section: "Giải bài kì trước"
author: "Ban Biên tập THTT"
issue: 437
month: "11"
year: 2013
magazine_pages: "18–26"
pages: "18–26"
lang: vi
permalink: /thtt/437/12-giai-bai-ky-truoc-433/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/437/photos/header-giai-bai-ky-truoc.webp' | relative_url }}" alt="Giải bài kỳ trước">
</figure>

## Bài T1/433 (Lớp 6)

*Tìm các số nguyên dương $x, y, z$ thỏa mãn $x^2 + y^3 + z^4 = 90$.*

**Lời giải.** *Chú ý:* Số chính phương khi chia cho $4$ chỉ có hai dạng là $4k$ hoặc $4h + 1$, do đó tổng hai số chính phương có ba dạng sau (với các số nguyên $k, h$):
1) $4k + 4h = 4(k + h)$
2) $4k + (4h + 1) = 4(k + h) + 1$
3) $(4k + 1) + (4h + 1) = 4(k + h) + 2$.

Từ giả thiết $x^2 + z^4 + y^3 = 90$ $(1)$ suy ra $y^3 < 90$ và $z^4 < 90$ nên $1 \le y \le 4$ và $1 \le z \le 3$.

Xét bốn trường hợp đối với $y$ sau:
- Với $y = 1$ thì từ (1) có $x^2 + z^4 = 89 = 4 \cdot 22 + 1$. Thử với $z$ bằng $1, 2, 3$ thì không có số nguyên $x$ nào thỏa mãn.
- Với $y = 2$ thì từ (1) có $x^2 + z^4 = 82 = 4 \cdot 20 + 2$, từ đó $x, z$ đều là số lẻ. Thay $z = 1, z = 3$ tìm được tương ứng $x = 9, x = 1$.
- Với $y = 3$ thì từ (1) có $x^2 + z^4 = 63 = 4 \cdot 15 + 3$, không có một trong ba dạng ở chú ý trên.
- Với $y = 4$ thì từ (1) có $x^2 + z^4 = 26 = 4 \cdot 6 + 2$, từ đó $x, z$ đều là số lẻ và $z < 3$. Thay $z = 1$ tìm được $x = 5$.

Bài toán có ba nghiệm $(x; y; z)$ là $(9; 2; 1),\; (1; 2; 3),\; (5; 4; 1)$. $\blacksquare$

*Nhận xét (VIỆT HẢI):* Đa số các bạn giải bằng cách thử trực tiếp với $1 \le y \le 4$ và $1 \le z \le 3$. Nhiều bạn ở Phú Thọ, Vĩnh Phúc, Nghệ An, Quảng Ngãi có lời giải đúng, trình bày gọn.

---

## Bài T2/433 (Lớp 7)

*Cho tam giác đều $ABC$ có $AD, BE, CF$ là các đường cao. Điểm $M$ bất kì nằm trong tam giác $ABC$. Gọi $I, K, L$ lần lượt là hình chiếu của $M$ trên $AD, BE, CF$. Chứng minh rằng giá trị của tổng $AI + BK + CL$ không phụ thuộc vào vị trí của điểm $M$.*

**Lời giải.** Ta có $AD = BE = CF = h$ (không đổi) và $AB = BC = AC$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/437/figures/fig-12-t2.svg' | relative_url }}" alt="Hình vẽ Bài T2/433">
</figure>

Vẽ $MT \perp BC$ tại $T$, $MR \perp AC$ tại $R$, $MV \perp AB$ tại $V$. Dễ dàng chứng minh được

$$MT = ID = AD - AI = h - AI.$$

Tương tự, $MR = h - BK$, $MV = h - CL$. Suy ra $MT + MR + MV = 3h - (AI + BK + CL)$.

Mặt khác $S_{MBC} + S_{MAC} + S_{MAB} = S_{ABC}$, nên

$$\frac{1}{2}BC \cdot MT + \frac{1}{2}AC \cdot MR + \frac{1}{2}AB \cdot MV = \frac{1}{2}BC \cdot AD$$

nên $MT + MR + MV = AD = h$. Do đó $AI + BK + CL = 2h$, không đổi. Vậy tổng $AI + BK + CL$ không phụ thuộc vào vị trí của điểm $M$. $\blacksquare$

*Nhận xét (NGUYỄN XUÂN BÌNH):* Tất cả các bạn gửi bài đều định hướng đúng, đưa về bài toán quen thuộc bằng phương pháp diện tích. Tuyên dương các bạn ở Vĩnh Phúc, Nghệ An, Quảng Ngãi có lời giải ngắn gọn.

---

## Bài T3/433

*Cho $a, b$ là các số hữu tỉ thỏa mãn $a^{2013} + b^{2013} = 2a^{1006}b^{1006}$ $(*)$. Chứng minh rằng phương trình $x^2 + 2x + ab = 0$ $(1)$ có hai nghiệm hữu tỉ.*

**Lời giải.** *(Theo đa số các bạn)*
- **Trường hợp 1.** $ab = 0$, khi đó phương trình (1) trở thành $x^2 + 2x = 0 \Leftrightarrow \left[\begin{aligned} x &= 0 \in \mathbb{Q} \\ x &= -2 \in \mathbb{Q}. \end{aligned}\right.$
- **Trường hợp 2.** $ab \neq 0$, khi đó đẳng thức $(*)$ $\Leftrightarrow \dfrac{a^{1007}}{b^{1006}} + \dfrac{b^{1007}}{a^{1006}} = 2$. Thay vào phương trình (1), ta có

$$x^2 + \left(\frac{a^{1007}}{b^{1006}} + \frac{b^{1007}}{a^{1006}}\right)x + ab = 0 \Leftrightarrow \left(x + \frac{a^{1007}}{b^{1006}}\right)\left(x + \frac{b^{1007}}{a^{1006}}\right) = 0$$

$$\Leftrightarrow \left[\begin{aligned} x &= -\frac{a^{1007}}{b^{1006}} \in \mathbb{Q} \\ x &= -\frac{b^{1007}}{a^{1006}} \in \mathbb{Q} \end{aligned}\right. \quad (\text{do } a, b \in \mathbb{Q}). \quad \blacksquare$$

*Nhận xét (TRẦN HỮU NAM):* Có thể giải theo cách tính $\Delta' = 1 - ab$: từ $(*)$ có $a^{2014} + ab^{2013} = 2a^{1007}b^{1006} \Leftrightarrow (a^{1007} - b^{1006})^2 = b^{2012} - ab^{2013} = b^{2012}(1 - ab) \Leftrightarrow 1 - ab = \left(\dfrac{a^{1007} - b^{1006}}{b^{1006}}\right)^2$, nên $\sqrt{\Delta'} \in \mathbb{Q}$. Hầu hết các bạn tham gia đều giải đúng bài này (Vĩnh Phúc, Phú Thọ, Bắc Ninh, Nghệ An, Quảng Nam, Quảng Ngãi, TP. Hồ Chí Minh).

---

## Bài T4/433

*Tìm giá trị nhỏ nhất của biểu thức $P = (x^4 + y^4 + z^4)\left(\dfrac{1}{x^4} + \dfrac{1}{y^4} + \dfrac{1}{z^4}\right)$, trong đó $x, y, z$ là các số thực dương thỏa mãn điều kiện $x + y \le z$.*

**Lời giải.** Với $x, y$ dương, áp dụng BĐT Cauchy và bất đẳng thức $a^2 + b^2 \ge \dfrac{(a + b)^2}{2}$, ta có

$$P \ge \left(\frac{(x^2 + y^2)^2}{2} + z^4\right)\left(\frac{2}{x^2y^2} + \frac{1}{z^4}\right) \ge \left(\frac{(x + y)^4}{8} + z^4\right)\left(\frac{32}{(x + y)^4} + \frac{1}{z^4}\right).$$

Đặt $t = \dfrac{(x + y)^4}{z^4}$. Vì $x + y \le z$ nên $t \in (0; 1]$. Suy ra

$$P \ge \left(\frac{t}{8} + 1\right)\left(\frac{32}{t} + 1\right) = 5 + \frac{t}{8} + \frac{32}{t}.$$

Ta lại có

$$5 + \frac{t}{8} + \frac{32}{t} = 5 + \left(\frac{t}{8} + \frac{1}{8t}\right) + \left(\frac{32}{t} - \frac{1}{8t}\right) = 5 + \frac{1}{8}\left(t + \frac{1}{t}\right) + \left(32 - \frac{1}{8}\right)\frac{1}{t} \ge 5 + \frac{2}{8} + \left(32 - \frac{1}{8}\right) = \frac{297}{8}.$$

Suy ra $P \ge \dfrac{297}{8}$, đẳng thức xảy ra khi và chỉ khi $t = 1$ hay $x = y = \dfrac{z}{2}$. Vậy giá trị nhỏ nhất của $P$ là $\dfrac{297}{8}$. $\blacksquare$

*Nhận xét (NGUYỄN ANH QUÂN):* Có nhiều bạn tham gia giải bài này, đa số lời giải đều đúng. Bài toán có thể khái quát hóa. Tuyên dương các bạn có lời giải tốt nhất ở Vĩnh Phúc, Nghệ An, Phú Thọ, Hà Nam, Quảng Nam, Quảng Ngãi, Hòa Bình, Thanh Hóa.

---

## Bài T5/433

*Cho tam giác $ABC$ vuông tại $A$ có đường cao $AH$. Trên tia đối của tia $HA$ lấy điểm $D$ sao cho $HA = 2HD$. Gọi $E$ là điểm đối xứng của $B$ qua $D$; $I$ là trung điểm của $AC$; $DI$ và $EI$ cắt $BC$ lần lượt tại $M$ và $K$. Chứng minh rằng $\widehat{MDK} = \widehat{MCD}$.*

**Lời giải.** Gọi $N, P$ thứ tự là trung điểm $AH$ và $IN$. Dễ thấy $IN \parallel CH$ (tính chất đường trung bình của $\triangle ACH$), nên $IN \perp AH$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/437/figures/fig-12-t5.svg' | relative_url }}" alt="Hình vẽ Bài T5/433">
</figure>

Xét tam giác vuông $ABC$, ta có $HB \cdot HC = AH^2 \Rightarrow \dfrac{BH}{AH} = \dfrac{AH}{HC}$.

Vì $AH = ND = 2DH$, $HC = 2NI$ nên $\dfrac{BH}{DN} = \dfrac{HD}{NI}$. Do đó $\triangle BDH \sim \triangle DIN$, dẫn tới $\widehat{BDH} = \widehat{DIN} \Rightarrow \widehat{BDI} = \widehat{BDN} + \widehat{NDI} = \widehat{DIN} + \widehat{NDI} = 90^\circ$.

Từ đó tứ giác $ABDI$ nội tiếp, và $E$ đối xứng với $B$ qua $DI$, nên $\widehat{KIM} = \widehat{DIB} = \widehat{BAD} = \widehat{MCI}$.

Suy ra $\triangle IMK \sim \triangle CMI$ (g.g), ta có $\dfrac{IM}{CM} = \dfrac{MK}{MI} \Rightarrow MK \cdot MC = MI^2$.

Do $H$ là trung điểm $ND$ và $HM \parallel NI$ nên $MD = MI$, suy ra $MK \cdot MC = MD^2$, hay $\dfrac{MK}{MD} = \dfrac{MD}{MC}$, do đó $\triangle MDK \sim \triangle MCD$ (c.g.c), dẫn đến $\widehat{MDK} = \widehat{MCD}$ (đpcm). $\blacksquare$

*Nhận xét (NGUYỄN THANH HỒNG):* Các bạn tham gia đều cho lời giải đúng. Kết quả mấu chốt là $\widehat{KIM} = \widehat{MCI}$. Tuyên dương các bạn ở Vĩnh Phúc, Thanh Hóa, TP. Hồ Chí Minh.

---

## Bài T6/433

*Giải phương trình $\sqrt{x + \sqrt{x^2 - 1}} = \dfrac{27\sqrt{2}}{8}(x - 1)^2\sqrt{x - 1}$.*

**Lời giải.** Điều kiện $x \ge 1$. Nhân hai vế của phương trình với $\sqrt{2}$, ta được phương trình tương đương

$$\sqrt{x + 1 + 2\sqrt{(x + 1)(x - 1)} + x - 1} = \frac{27}{4}(x - 1)^2\sqrt{x - 1}$$

$$\Leftrightarrow \sqrt{(\sqrt{x + 1} + \sqrt{x - 1})^2} = \frac{27}{4}(x - 1)^2\sqrt{x - 1} \Leftrightarrow \sqrt{x + 1} + \sqrt{x - 1} = \frac{27}{4}(x - 1)^2\sqrt{x - 1}. \tag{1}$$

Nhận thấy PT (1) không thỏa mãn với $x = 1$. Chia cả hai vế của PT (1) cho $\sqrt{x - 1}$, ta được

$$\sqrt{\frac{x + 1}{x - 1}} + 1 = \frac{27}{4}(x - 1)^2. \tag{2}$$

Đặt $t = \sqrt{\dfrac{x + 1}{x - 1}}$ ($t > 0$), suy ra $t^2 = 1 + \dfrac{2}{x - 1} \Rightarrow \dfrac{(x - 1)^2}{4} = \dfrac{1}{(t^2 - 1)^2}$.

PT (2) trở thành

$$t + 1 = \frac{27}{(t^2 - 1)^2} \Leftrightarrow (t + 1)(t^4 - 2t^2 + 1) = 27 \Leftrightarrow t^5 + t^4 - 2t^3 - 2t^2 + t - 26 = 0$$

$$\Leftrightarrow (t - 2)(t^4 + 3t^3 + 4t^2 + 6t + 13) = 0. \tag{3}$$

Vì $t > 0$ nên $t^4 + 3t^3 + 4t^2 + 6t + 13 > 0$. Từ (3) suy ra $t = 2$.

Ta được $\dfrac{x + 1}{x - 1} = 4 \Leftrightarrow x = \dfrac{5}{3}$ (thỏa mãn ĐK). Vậy PT có nghiệm duy nhất $x = \dfrac{5}{3}$. $\blacksquare$

*Nhận xét (NGUYỄN ANH DŨNG):* Đến PT (1), có thể đặt $a = \sqrt{x + 1},\; b = \sqrt{x - 1}$ hoặc dùng đạo hàm cho PT (2). Tuyên dương các bạn có bài giải tốt ở Hòa Bình, Quảng Trị, Yên Bái, Sóc Trăng, Cà Mau, Gia Lai, Ninh Thuận, Tiền Giang.

---

## Bài T7/433

*Tứ giác lồi $ABCD$ có diện tích $S$ nội tiếp đường tròn bán kính $R$ và độ dài các cạnh $AB = a, BC = b, CD = c, DA = d, AC = e$. Giả sử tồn tại một đường tròn tiếp xúc với tia đối của các tia $BA, DA, CD, CB$. Chứng minh các hệ thức:*

*a) $R = \dfrac{S \cdot e}{p^2 - e^2}$ ;*

*b) $a^2 + b^2 + c^2 + d^2 + \dfrac{8SR}{e} = 2p^2$.*

*Trong đó $2p = a + b + c + d$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/437/figures/fig-12-t7.svg' | relative_url }}" alt="Hình vẽ Bài T7/433">
</figure>

**a)** Giả sử đường tròn $(O)$ tiếp xúc với tia đối của các tia $BA, CD, CB, DA$ theo thứ tự tại $M, N, P, Q$. Khi đó $AM = AQ$, $BM = BP$, $CN = CP$, $DN = DQ$. Từ đó ta thấy

$$AM = AB + BM = AB + BP = AB + BC + CP;$$

$$AQ = AD + DQ = AD + DN = AD + DC + CN.$$

Do $AM = AQ;\; CN = CP$ nên $AB + BC = AD + DC$, hay $a + b = c + d = p$ $(1)$.

Đặt $BD = f$, ta có $S_{ABCD} = S_{ABC} + S_{ADC} = S_{ABD} + S_{BCD}$. Mặt khác $S_{ABC} = \dfrac{abe}{4R}$, $S_{ADC} = \dfrac{cde}{4R}$, $S_{ABD} = \dfrac{adf}{4R}$, $S_{BCD} = \dfrac{bcf}{4R}$, nên

$$S = S_{ABCD} = \frac{(ab + cd)e}{4R} \tag{2}$$

hoặc

$$S = \frac{(ad + bc)f}{4R}. \tag{3}$$

Nhân (2) và (3) theo vế, ta được

$$16R^2S^2 = (ab + cd)(ad + bc)ef = (ab + cd)(ad + bc)(ac + bd) \tag{4}$$

(Áp dụng định lí Ptolemy cho tứ giác nội tiếp $ABCD$ có $ef = ac + bd$).

Viết (2) dưới dạng $ab + cd = \dfrac{4RS}{e}$, thay vào hệ thức (4) ta thấy

$$\begin{aligned}
4Re \cdot S &= (ac + bd)(ad + bc) = a^2cd + abc^2 + abd^2 + cdb^2 \\
&= ab(c^2 + d^2) + cd(a^2 + b^2) = ab(p^2 - 2cd) + cd(p^2 - 2ab) \\
&= p^2(ab + cd) - 4abcd = \frac{4Rp^2S}{e} - 4S^2.
\end{aligned}$$

Do đó $Rp^2 = Re^2 + e \cdot S$, hay $R = \dfrac{e \cdot S}{p^2 - e^2}$.

**b)** Ta có

$$a^2 + b^2 + c^2 + d^2 = (a + b)^2 + (c + d)^2 - 2(ab + cd) = 2p^2 - 2\left(\frac{4RS}{e}\right).$$

Vậy $a^2 + b^2 + c^2 + d^2 + \dfrac{8RS}{e} = 2p^2$ (đpcm). $\blacksquare$

*Nhận xét (HỒ QUANG VINH):* Số lời giải gửi về Tòa soạn không nhiều. Tuyên dương các bạn có lời giải đúng ở Hà Nội, Hưng Yên, Nam Định, Thanh Hóa, Nghệ An, Quảng Trị.

---

## Bài T8/433

*Tìm giá trị lớn nhất của biểu thức $\alpha(\sin^2 A + \sin^2 B + \sin^2 C) - \beta(\cos^3 A + \cos^3 B + \cos^3 C)$. Trong đó $A, B, C$ là độ lớn ba góc của một tam giác nhọn và $\alpha, \beta$ là hai số dương cho trước.*

**Lời giải.** Đặt

$$P = \alpha(\sin^2 A + \sin^2 B + \sin^2 C) - \beta(\cos^3 A + \cos^3 B + \cos^3 C) = 3\alpha - \left(\alpha(\cos^2 A + \cos^2 B + \cos^2 C) + \beta(\cos^3 A + \cos^3 B + \cos^3 C)\right).$$

- Nhận thấy

$$\begin{aligned}
\cos^2 A + \cos^2 B + \cos^2 C &= \frac{1 + \cos 2A}{2} + \frac{1 + \cos 2B}{2} + \cos^2 C \\
&= 1 + \cos(A - B)\cos(A + B) + \cos^2 C \\
&= \cos^2 C - \cos C\cos(A - B) + \frac{1}{4}\cos^2(A - B) + \frac{1}{4}\sin^2(A - B) + \frac{3}{4} \\
&= \left(\cos C - \frac{1}{2}\cos(A - B)\right)^2 + \frac{1}{4}\sin^2(A - B) + \frac{3}{4}.
\end{aligned}$$

Do đó $\cos^2 A + \cos^2 B + \cos^2 C \ge \dfrac{3}{4}$, đẳng thức xảy ra khi và chỉ khi $\begin{cases} \cos C = \dfrac{1}{2}\cos(A - B) \\ \sin(A - B) = 0 \end{cases} \Leftrightarrow A = B = C = \dfrac{\pi}{3}$.

- Vì $A, B, C$ là các góc nhọn nên $\cos A, \cos B, \cos C$ luôn dương. Áp dụng BĐT Cauchy cho ba số dương, ta có

$$\cos^3 A + \cos^3 A + \frac{1}{8} \ge 3\sqrt[3]{\frac{\cos^6 A}{8}} = \frac{3}{2}\cos^2 A \tag{1}$$

Tương tự $\cos^3 B + \cos^3 B + \dfrac{1}{8} \ge \dfrac{3}{2}\cos^2 B$ $(2)$ và $\cos^3 C + \cos^3 C + \dfrac{1}{8} \ge \dfrac{3}{2}\cos^2 C$ $(3)$.

Cộng theo vế các BĐT (1), (2), (3) ta được

$$\cos^3 A + \cos^3 B + \cos^3 C \ge \frac{3}{4}(\cos^2 A + \cos^2 B + \cos^2 C) - \frac{3}{16} \ge \frac{3}{4} \cdot \frac{3}{4} - \frac{3}{16} = \frac{3}{8}.$$

Vì vậy $P \le 3\alpha - \left(\alpha \cdot \dfrac{3}{4} + \beta \cdot \dfrac{3}{8}\right) = \dfrac{9}{4}\alpha - \dfrac{3}{8}\beta$.

Đẳng thức xảy ra khi $A = B = C = \dfrac{\pi}{3}$. Vậy $\max P = \dfrac{9}{4}\alpha - \dfrac{3}{8}\beta$ khi tam giác $ABC$ đều. $\blacksquare$

*Nhận xét (PHẠM THỊ BẠCH NGỌC):* Có thể dùng đạo hàm với hàm số $f(x) = x^3 - \dfrac{3}{4}x^2 \ge -\dfrac{1}{16}$ trên $(0; 1)$. Tuyên dương nhiều bạn có lời giải tốt trên cả nước.

---

## Bài T9/433

*Trong mặt phẳng tọa độ $Oxy$ xét các bát giác lồi thỏa mãn: Có tất cả các góc bằng nhau, các đỉnh có tọa độ nguyên, tồn tại cạnh song song với trục $Ox$, trên biên của bát giác có $16$ điểm nguyên kể cả đỉnh. Tìm diện tích lớn nhất của bát giác lồi thỏa mãn điều kiện trên.*

**Lời giải.** *(Theo bạn Lê Đức Việt, 12 Toán chuyên Hoàng Văn Thụ, Hòa Bình)*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/437/figures/fig-12-t9.svg' | relative_url }}" alt="Hình 1 và Hình 2 — Bài T9/433">
</figure>

Theo giả thiết, số đo mỗi góc của bát giác là $135^\circ$. Kết hợp với giả thiết tồn tại cạnh song song với $Ox$ nên ta bọc đa giác trong hình chữ nhật (h. 1).

Gọi $C_i$ ($i = 1, 2, \dots, 8$) là số các điểm nguyên trên các cạnh (không kể đỉnh). Ta có

$$C_1 + C_2 + C_3 + C_4 + C_5 + C_6 + C_7 + C_8 = 16 - 8 = 8,$$

$$C_1 + C_2 + C_8 = C_4 + C_5 + C_6, \qquad C_2 + C_3 + C_4 = C_6 + C_7 + C_8.$$

Suy ra

$$(C_1 + C_2 + C_8) + (C_2 + C_3 + C_4) = \frac{1}{2}(8 + C_2 + C_4 + C_6 + C_8). \tag{1}$$

Diện tích của hình chữ nhật bọc bát giác là $S_1 = (C_1 + C_2 + C_8 + 3)(C_2 + C_3 + C_4 + 3)$.

Diện tích của bốn tam giác vuông cân ở bốn đỉnh của hình chữ nhật là

$$S_2 = \frac{(C_2 + 1)^2}{2} + \frac{(C_4 + 1)^2}{2} + \frac{(C_6 + 1)^2}{2} + \frac{(C_8 + 1)^2}{2}.$$

Vậy diện tích của bát giác là $S = S_1 - S_2$. Theo bất đẳng thức Cauchy

$$S_1 \le \left(\frac{C_1 + C_2 + C_8 + C_2 + C_3 + C_4 + 6}{2}\right)^2 = \left(5 + \frac{1}{4}(C_2 + C_4 + C_6 + C_8)\right)^2 \quad (\text{do (1)}).$$

Ta lại có

$$(C_2 + 1)^2 + (C_4 + 1)^2 + (C_6 + 1)^2 + (C_8 + 1)^2 \ge \frac{1}{4}(C_2 + C_4 + C_6 + C_8)^2 + 2(C_2 + C_4 + C_6 + C_8) + 4.$$

Đặt $x = C_2 + C_4 + C_6 + C_8$, với $0 \le x \le 8$. Khi đó

$$S \le \left(5 + \frac{x}{4}\right)^2 - \frac{1}{2}\left(\frac{x^2}{4} + 2x + 4\right) = \frac{-x^2}{16} + \frac{3x}{2} + 23 = -\frac{1}{16}(x - 16)(x - 8) + 31 \le 31 \quad (\text{do } 0 \le x \le 8).$$

Đẳng thức xảy ra khi $C_2 = C_4 = C_6 = C_8 = 2;\; C_1 = C_3 = C_5 = C_7 = 0$ (h. 2). Vậy $\max S = 31$. $\blacksquare$

*Nhận xét (ĐẶNG HÙNG THẮNG):* Đây là một bài toán hay và khó. Chỉ có 6 bạn tham gia giải và có 4 lời giải đúng: Lê Đức Việt (Hòa Bình), Nguyễn Long Duy (Hưng Yên), Chu Thị Thu Hiền (Long An), Lê Thế Sơn (Thanh Hóa).

---

## Bài T10/433

*Tìm tất cả các hàm số liên tục $f : \mathbb{R} \to \mathbb{R}$ thỏa mãn điều kiện $(x + y)f(x + y) = xf(x) + yf(y) + 2xy$ $(1)$ với mọi $x, y \in \mathbb{R}$.*

**Lời giải.** *(Theo đa số các bạn)* Với $y = x$, từ (1) ta thu được

$$2xf(2x) = 2xf(x) + 2x^2, \quad \forall x \in \mathbb{R} \quad \text{hay} \quad f(2x) = f(x) + x, \quad \forall x \in \mathbb{R}. \tag{2}$$

Đặt $f(x) = x + g\left(\dfrac{x}{2}\right)$ ta thu được $g(t) = f(2t) - 2t$ là hàm liên tục trên $\mathbb{R}$ và

$$g(x) = g\left(\frac{x}{2}\right), \quad \forall x \in \mathbb{R}. \tag{3}$$

Từ (3), suy ra $g(x) = g\left(\dfrac{x}{2^n}\right),\; \forall n \in \mathbb{N},\; x \in \mathbb{R}$.

Từ tính liên tục của hàm $g(x)$, suy ra $g(x) = \lim\limits_{n \to +\infty} g\left(\dfrac{x}{2^n}\right) = g(0),\; \forall x \in \mathbb{R}$.

Do đó $f(x) = x + c$ với hằng số $c$ tùy ý. Thử lại ta thấy hàm số $f(x) = x + c$ với hằng số $c$ tùy ý thỏa mãn các điều kiện của bài toán. $\blacksquare$

*Nhận xét (NGUYỄN VĂN MẬU):* Rất đông các bạn trên cả nước có lời giải đúng.

---

## Bài T11/433

*Cho dãy số $(a_n)$ có $a_1 \in \mathbb{R}$ và $a_{n+1} = \left|a_n - 2^{1 - n}\right|,\; \forall n \in \mathbb{N}^*$. Tìm $\lim\limits_{n \to +\infty} a_n$.*

**Lời giải.**
- Ta có $a_2 = |a_1 - 1| > 1$ nếu $a_1 > 2$ hoặc $a_1 < 0$. Trong trường hợp này $a_3 = a_2 - \dfrac{1}{2} > 1 - \dfrac{1}{2} = \dfrac{1}{2}$, $a_4 = a_3 - \dfrac{1}{4} > \dfrac{1}{2} - \dfrac{1}{4} = \dfrac{1}{4}$.

  Giả sử $a_k > \dfrac{1}{2^{k-2}}$ ($k \in \mathbb{N},\; k \ge 2$) thì $a_{k+1} = a_k - \dfrac{1}{2^{k-1}} > \dfrac{1}{2^{k-2}} - \dfrac{1}{2^{k-1}} = \dfrac{1}{2^{k-1}}$. Do đó $a_n > \dfrac{1}{2^{n-2}}\; \forall n \in \mathbb{N},\; n \ge 2$.

  Bởi vậy $a_{n+1} = a_n - \dfrac{1}{2^{n-1}},\; \forall n \ge 2$. Suy ra

  $$a_n = a_2 - \left(\frac{1}{2} + \frac{1}{2^2} + \dots + \frac{1}{2^{n-2}}\right) = a_2 - \left(1 - \frac{1}{2^{n-2}}\right) \to a_2 - 1 = |a_1 - 1| - 1 \quad \text{khi } n \to +\infty.$$

- Xét trường hợp $0 \le a_1 \le 2$. Ta có $a_2 = |a_1 - 1|,\; 0 \le a_2 \le 1$.

  Giả sử $0 \le a_k \le \dfrac{1}{2^{k-2}}$ ($k \in \mathbb{N},\; k \ge 2$). Khi đó $a_{k+1} = \left|a_k - \dfrac{1}{2^{k-1}}\right|,\; 0 \le a_{k+1} \le \dfrac{1}{2^{k-1}}$. Bởi vậy $0 \le a_n \le \dfrac{1}{2^{n-2}},\; \forall n \ge 1$.

  Suy ra $\lim\limits_{n \to +\infty} a_n = 0$ do $\lim\limits_{n \to +\infty} \dfrac{1}{2^{n-2}} = 0$.

**Kết luận.**

$$\lim_{n \to +\infty} a_n = \begin{cases} |a_1 - 1| - 1 & \text{nếu hoặc } a_1 > 2 \text{ hoặc } a_1 < 0 \\ 0 & \text{nếu } 0 \le a_1 \le 2. \end{cases} \quad \blacksquare$$

*Nhận xét (NGUYỄN MINH ĐỨC):* Đây là bài toán giới hạn dãy số dạng cơ bản. Nhiều bạn trên cả nước có lời giải tốt.

---

## Bài T12/433

*Cho tam giác $ABC$ vuông tại $C$ và nội tiếp đường tròn $(O)$. Điểm $M$ chạy trên $(O)$ và khác $A, B, C$; $N$ là điểm đối xứng của $M$ qua $AB$; $P$ là hình chiếu của $N$ trên $AC$; $MP$ lại cắt $(O)$ tại $Q$. Chứng minh rằng tâm đường tròn ngoại tiếp tam giác $APQ$ luôn nằm trên một đường tròn cố định.*

**Lời giải.** Gọi $I$ là tâm của đường tròn ngoại tiếp tam giác $APQ$; $L$ là giao điểm của $NP$ và $BQ$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/437/figures/fig-12-t12.svg' | relative_url }}" alt="Hình vẽ Bài T12/433">
</figure>

Ta có $\widehat{LPA} = \widehat{LQA} = 90^\circ$. Do đó đường tròn $(APQ)$ chính là đường tròn đường kính $AL$. Suy ra $I$ là trung điểm của $AL$. Điều đó có nghĩa là $I$ chính là ảnh của $L$ qua phép vị tự $V_A^{1/2}$ $(1)$.

Gọi $K$ là giao điểm thứ hai của đường tròn $(AQPL)$ với $AN$. Ta có

$$(KP, KN) \equiv (KP, KA) \equiv (QP, QA) \equiv (QM, QA) \pmod{\pi} \equiv \frac{1}{2}\operatorname{sđ}\widehat{MA} \equiv \frac{1}{2}\operatorname{sđ}\widehat{AN} \equiv (CA, CN) \equiv (CP, CN) \pmod{\pi}.$$

Do đó $C, N, P, K$ cùng thuộc một đường tròn. Vậy

$$\begin{aligned}
(KC, KL) &\equiv (KC, KP) + (KP, KL) \equiv (NC, NP) + (QP, QL) \pmod{\pi} \\
&\equiv (NC, AC) + (AC, NP) + (QM, QB) \pmod{\pi} \\
&\equiv \frac{1}{2}\operatorname{sđ}\widehat{NA} + \frac{\pi}{2} + \frac{1}{2}\operatorname{sđ}\widehat{MB} \equiv \frac{1}{2}\operatorname{sđ}\widehat{AM} + \frac{\pi}{2} + \frac{1}{2}\operatorname{sđ}\widehat{MB} \pmod{\pi} \\
&\equiv \frac{1}{2}\operatorname{sđ}\widehat{AB} + \frac{\pi}{2} \equiv \frac{\pi}{2} + \frac{\pi}{2} \equiv 0 \pmod{\pi}.
\end{aligned}$$

Do đó ba điểm $K, C, L$ thẳng hàng. Suy ra $(CK, AK) \equiv (LK, AK) \equiv (LP, AP) \equiv \dfrac{\pi}{2} \pmod{\pi}$. Nói khác cách $CK \perp AN$.

Kết hợp với $NP \perp AC$ và $L = CK \cap NP$, ta có $AL \perp NC$. Vậy

$$(LA, LC) \equiv (NC, NA) \equiv (BC, BA) \pmod{\pi}.$$

Điều đó có nghĩa là $L$ thuộc đường tròn $(\Omega) = \{X \mid (XA, XC) \equiv (BC, BA) \pmod{\pi}\}$ $(2)$.

Từ (1) và (2) suy ra $I$ thuộc đường tròn $(\Omega')$, là ảnh của $(\Omega)$ qua phép vị tự $V_A^{1/2}$.

*Chú ý.* Các cung trong lời giải trên đều là các cung định hướng. $\blacksquare$

*Nhận xét (NGUYỄN MINH HÀ):* Bài toán này không khó nhưng chỉ có 7 bạn tham gia giải (Hưng Yên, Quảng Trị, Nam Định, Nghệ An, Ninh Thuận, TP. Hồ Chí Minh).

---

## Bài L1/433

*Một quả cầu đồng chất, nhẵn, có khối lượng $M$ nằm trên bàn nằm ngang. Người ta cắt quả cầu thành hai phần bằng nhau bằng một mặt phẳng đứng, sau đó ghép lại bằng sợi dây theo đường tròn lớn nằm ngang.*
*a) Tính lực căng dây nhỏ nhất. Biết trọng tâm của vật đồng chất hình bán cầu, có bán kính $R$ nằm trên trục đối xứng của vật, cách tâm bán cầu khoảng $\dfrac{3R}{8}$.*
*b) Giải bài toán với trường hợp quả cầu được cắt thành bốn phần bằng nhau bằng hai mặt phẳng đứng.*

**Lời giải.**

**a)** Xét cân bằng của một bán cầu. Các lực tác dụng lên nó gồm: Trọng lực $P$, hai lực căng dây $T$, phản lực của mặt sàn $N$ và phản lực $Q$ của nửa bán cầu kia. Lực căng $T$ nhỏ nhất khi phản lực $Q$ đặt tại điểm thấp nhất.

Điều kiện cân bằng mô men lực với trục quay nằm ngang đi qua điểm tiếp xúc giữa quả cầu và mặt bàn là

$$2T \cdot R = P \cdot OG = \frac{Mg}{2} \cdot \frac{3R}{8} \implies T = \frac{3}{32}Mg.$$

**b)** Trường hợp cắt quả cầu làm 4 phần bằng nhau, do đối xứng lực căng của dây có cùng giá trị ở mọi điểm nên đưa được về bài toán hệ vật gồm hai nửa bán cầu ghép như câu a), trong đó mỗi nửa lại là hệ gồm một phần tư quả cầu. Kết quả bài toán vẫn không đổi. Bạn đọc hãy tự chứng minh kết quả bài toán vẫn không đổi khi quả cầu được cắt thành $n$ phần đều nhau. $\blacksquare$

*Nhận xét (NGUYỄN XUÂN QUANG):* Rất tiếc bài này không có bạn nào cho lời giải hoàn chỉnh cả.

---

## Bài L2/433

*Nguồn điện có suất điện động $\mathscr{E} = 36\text{ V}$, điện trở trong $r = 3\,\Omega$ được dùng để thắp sáng các đèn ghi $6\text{ V} - 3\text{ W}$.*
*a) Có bao nhiêu cách mắc các đèn đối xứng để chúng sáng bình thường?*
*b) Trong các cách mắc trên, cách nào có số đèn nhiều nhất? ít nhất?*

*(Ghi chú: Bản in trên tạp chí ghi nhầm $r = 30\,\Omega$ ở đề bài nhưng trong lời giải sử dụng $r = 3\,\Omega$.)*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/437/figures/fig-12-l2.svg' | relative_url }}" alt="Sơ đồ mắc đèn Bài L2/433">
</figure>

**a)** Gọi tổng số đèn có thể mắc là $N$, được mắc thành $x$ dãy, mỗi dãy có $y$ đèn (như hình vẽ).
- Cường độ dòng điện định mức và điện trở của bóng đèn là

$$I_{\text{đ}} = \frac{\mathscr{P}_{\text{đ}}}{U_{\text{đ}}} = 0{,}5\text{ A}; \qquad R_{\text{đ}} = \frac{U_{\text{đ}}^2}{P_{\text{đ}}} = 12\,\Omega.$$

- Điện trở mạch ngoài $R_n = \dfrac{yR_{\text{đ}}}{x} = \dfrac{12y}{x}$.
- Cường độ dòng điện mạch chính

$$I = \frac{\mathscr{E}}{R_n + r} = \frac{36}{\dfrac{12y}{x} + 3} = \frac{12x}{4y + x}. \tag{1}$$

Để đèn sáng bình thường thì dòng điện chạy qua đèn phải bằng cường độ dòng điện định mức, tức là $I_1 = 0{,}5\text{ A}$. Mặt khác ta có $I = xI_{\text{đ}} = 0{,}5x$ $(2)$.

Từ (1) và (2) ta rút ra $y = \dfrac{24 - x}{4}$.

Vì $x, y$ phải là các số nguyên dương nên $24 - y$ (tức $x$) là bội của $4$, ta có các cách mắc như sau:

| | Cách 1 | Cách 2 | Cách 3 | Cách 4 | Cách 5 |
|---|---|---|---|---|---|
| $x$ | 4 | 8 | 12 | 16 | 20 |
| $y$ | 5 | 4 | 3 | 2 | 1 |
| $N$ | 20 | 32 | 36 | 32 | 20 |

Vậy có 5 cách mắc để các đèn sáng bình thường.

**b)** Theo các cách mắc như trên thì số bóng đèn cần dùng nhiều nhất là $N_{\max} = 36$ (bóng) và số bóng đèn cần dùng ít nhất là $N_{\min} = 20$ (bóng). $\blacksquare$

*Nhận xét (ĐẶNG THANH HẢI):* Các bạn có lời giải đúng: Nguyễn Thị Oanh (Thanh Hóa), Tăng Trung Hiếu (Nghệ An).
