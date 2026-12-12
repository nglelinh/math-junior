---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 435)"
slug: "11-giai-bai-ky-truoc-435"
section: "Giải bài kì trước"
author: "Ban Biên tập Tạp chí Toán học và Tuổi trẻ"
issue: 439
month: "01"
year: 2014
magazine_pages: "18–26"
pages: "18–26"
lang: vi
permalink: /thtt/439/11-giai-bai-ky-truoc-435/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/439/photos/header-giai-bai-ky-truoc.webp' | relative_url }}" alt="Giải bài kì trước">
</figure>

## Bài T1/435 (Lớp 6)

*Số $s = \overline{3\dots 3}^2 + \overline{5\dots 54\dots 4}^2$ viết trong hệ thập phân có $n$ chữ số $3$, $n - 1$ chữ số $5$ và $n$ chữ số $4$. Biết rằng $s = r^2$, hãy tìm cách viết của số $r$.*

**Lời giải.** Đặt $a = \underbrace{\overline{3\dots 3}}_{n}$, $b = \underbrace{\overline{5\dots 5}}_{n-1}\underbrace{\overline{4\dots 4}}_{n}$. Ta có

$$a^2 = \underbrace{\overline{3\dots 3}}_{n}^2 = 9 \cdot \underbrace{\overline{1\dots 1}}_{n}^2 = \underbrace{\overline{9\dots 9}}_{n}\cdot\underbrace{\overline{1\dots 1}}_{n} = (10^n - 1)\underbrace{\overline{1\dots 1}}_{n}$$

$$= \underbrace{\overline{1\dots 1}}_{n}\underbrace{\overline{0\dots 0}}_{n} - \underbrace{\overline{1\dots 1}}_{n} = \underbrace{\overline{1\dots 1}}_{n-1}0\underbrace{\overline{8\dots 8}}_{n-1}9 = 2b + 1.$$

Suy ra $s = a^2 + b^2 = b^2 + 2b + 1 = (b + 1)^2 = r^2$.

Vậy $r = b + 1 = \underbrace{\overline{5\dots 5}}_{n-1}\underbrace{\overline{4\dots 4}}_{n} + 1 = \underbrace{\overline{5\dots 5}}_{n-1}\underbrace{\overline{4\dots 4}}_{n-1}5$. $\blacksquare$

**Nhận xét.** Đề bài in nhầm là "$n + 1$ chữ số $3$", lúc đó $s = a^2 + b^2$ không là số chính phương; xin sửa lại là "$n$ chữ số $3$". Tuyên dương các bạn học sinh (Quảng Ngãi) đã phát hiện lỗi in và gửi lời giải đúng. *(Việt Hải)*

## Bài T2/435 (Lớp 7)

*Cho tam giác $ABC$ với trung tuyến $AM$. Trên nửa mặt phẳng chứa đỉnh $C$ bờ là đường thẳng $AB$ kẻ đoạn thẳng $AE$ vuông góc với $AB$ sao cho $AB = AE$. Trên nửa mặt phẳng chứa đỉnh $B$ bờ là đường thẳng $AC$ kẻ đoạn thẳng $AF$ vuông góc với $AC$ sao cho $AF = AC$. Chứng minh rằng $EF = 2AM$ và $EF \perp AM$.*

**Lời giải.** Trường hợp $\widehat{BAC} = 90^\circ$, kết quả là hiển nhiên. Ta chứng minh cho trường hợp $\widehat{BAC} < 90^\circ$ (trường hợp $\widehat{BAC} > 90^\circ$ tương tự).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/439/figures/fig-11-t2-435.svg' | relative_url }}" alt="Hình vẽ Bài T2/435">
  <figcaption>Hình vẽ Bài T2/435</figcaption>
</figure>

Trên tia đối của tia $MA$ lấy điểm $D$ sao cho $MA = MD$. Nối $B$ với $D$. Từ $B$ kẻ đường thẳng vuông góc với $AB$ cắt $AD$ tại $G$. Xét hai tam giác $AMC$ và $DMB$ có $AM = MD$; $\widehat{AMC} = \widehat{DMB}$; $BM = MC$ nên $\triangle AMC = \triangle DMB$ (c.g.c), suy ra

$$\widehat{CAM} = \widehat{BDM} \tag{1}$$

và $BD = AC$.

Ta có $AE \perp AB$; $BG \perp AB$ nên $BG \parallel AE$, suy ra

$$\widehat{EAM} = \widehat{BGA} \quad (\text{so le trong}). \tag{2}$$

Mà $\widehat{BGA} = \widehat{GBD} + \widehat{BDM}$ và $\widehat{EAM} = \widehat{EAC} + \widehat{CAM}$ (3) nên từ (1), (2) và (3) suy ra $\widehat{EAC} = \widehat{GBD}$.

Ta có $AE = AB$; $\widehat{EAF} = \widehat{ABD} = 180^\circ - \widehat{BAC}$; $BD = AF (= AC)$. Do đó $\triangle EAF = \triangle ABD$ (c.g.c), suy ra $EF = AD$, mà $AD = 2AM$ (cách vẽ) nên $EF = 2AM$.

Do $\triangle EAF = \triangle ABD$ nên $\widehat{AEF} = \widehat{BAD}$; mà $\widehat{BAD} + \widehat{DAE} = 90^\circ$ nên $\widehat{AEF} + \widehat{DAE} = 90^\circ$, suy ra $AM \perp EF$ (đpcm). $\blacksquare$

**Nhận xét.** Tất cả các bạn tham gia đều cho cách chứng minh đúng, tuy nhiên nhiều bạn chỉ xét một trường hợp ($\widehat{BAC}$ nhọn hoặc tù). Tuyên dương các bạn có lời giải tốt đến từ Phú Thọ, Hà Nội, Thanh Hoá, Quảng Trị, Bình Định. *(Nguyễn Xuân Bình)*

## Bài T3/435

*Xét $n$ ($n > 1$) số nguyên dương $a_1, a_2, \dots, a_n$ thoả mãn $a_1 + a_2 + \dots + a_n = a_1 a_2 \dots a_n$.*

*1) Chứng minh rằng với mọi $n$ cho trước thì phương trình trên luôn có nghiệm.*

*2) Hãy tìm tất cả các số $n$ để phương trình đã cho có nghiệm với $a_1 < a_2 < \dots < a_n$.*

**Lời giải.** Xét phương trình nghiệm nguyên dương

$$a_1 + a_2 + \dots + a_n = a_1 a_2 \dots a_n \quad (*) \quad (n > 1).$$

1) Với $n = 2$, ta có $a_1 + a_2 = a_1 a_2 \Leftrightarrow (a_1 - 1)(a_2 - 1) = 1 \Leftrightarrow a_1 = a_2 = 2$. Như vậy $(*)$ có nghiệm $(2; 2)$.

Với $n > 2$, $(*)$ nhận $(\underbrace{1, 1, \dots, 1}_{n-2\text{ số }1}, 2, n)$ là một nghiệm. Thật vậy, khi đó $a_1 a_2 \dots a_n = 2n = a_1 + a_2 + \dots + a_n$. Như vậy với mọi $n$ cho trước, $(*)$ luôn có nghiệm.

2) Vì $a_1 < a_2 < \dots < a_n$ nên

$$a_1 + a_2 + \dots + a_n < n \cdot a_n \Rightarrow a_1 a_2 \dots a_n < n \cdot a_n \Rightarrow a_1 a_2 \dots a_{n-1} < n. \tag{1}$$

Mặt khác, cùng với $a_1, a_2, \dots, a_n$ là các số nguyên dương nên $a_1 \ge 1; a_2 \ge 2; \dots; a_n \ge n$, suy ra $a_1 a_2 \dots a_{n-1} \ge (n - 1)!$. Như vậy

$$(n - 1)! < n. \tag{2}$$

- Với $n \ge 4$ ta có $(n - 1)! \ge (n - 2)(n - 1) > n$ (do $n^2 - 4n + 2 = n(n - 4) + 2 > 0$) nên phương trình $(*)$ vô nghiệm.
- Với $n = 3$ thì (2) thoả mãn và từ (1) suy ra $a_1 a_2 < 3$. Mặt khác $0 < a_1 < a_2 < a_3$ suy ra $a_1 = 1; a_2 = 2$, từ đó $a_3 = 3$. Bộ số $(1; 2; 3)$ thoả mãn.
- Với $n = 2$, theo phần 1), $(*)$ chỉ có nghiệm $a_1 = a_2 = 2$ không thoả mãn $a_1 < a_2$.

Vậy giá trị cần tìm duy nhất là $n = 3$. $\blacksquare$

**Nhận xét.** Ở phần 1), đa số các bạn quên xét $n = 2$. Tuyên dương các bạn có lời giải tốt đến từ Quảng Nam, Vĩnh Phúc, Phú Thọ, Nghệ An, Hà Tĩnh. *(Nguyễn Anh Quân)*

## Bài T4/435

*Cho các số $a, b, c$ thoả mãn $ab + bc + ca = 2013abc$ và $2013(a + b + c) = 1$. Tính $A = a^{2013} + b^{2013} + c^{2013}$.*

**Lời giải.** *(Theo đa số các bạn)* Từ giả thiết ta có

$$(ab + bc + ca) \cdot 2013(a + b + c) = 2013abc \Leftrightarrow (ab + bc + ca)(a + b + c) = abc$$

$$\Leftrightarrow a^2 b + a^2 c + b^2 a + b^2 c + c^2 a + c^2 b + 2abc = 0 \Leftrightarrow (a + b)(b + c)(c + a) = 0$$

$$\Leftrightarrow \left[\begin{array}{l} a + b = 0 \\ b + c = 0 \\ c + a = 0. \end{array}\right.$$

Nếu $a + b = 0$, hay $a = -b$, thì $c = \dfrac{1}{2013}$. Do đó

$$A = (-b)^{2013} + b^{2013} + \left(\frac{1}{2013}\right)^{2013} = \frac{1}{2013^{2013}}.$$

Tương tự nếu $b + c = 0$ hoặc $c + a = 0$ thì ta cũng tính được $A = \dfrac{1}{2013^{2013}}$. Vậy $A = \dfrac{1}{2013^{2013}}$. $\blacksquare$

**Nhận xét.** Rất đông các bạn tham gia giải bài này, chỉ có $5$ bạn giải sai. Tuyên dương các bạn có lời giải ngắn gọn đến từ Hà Nội, Bắc Ninh, Hà Nam, Vĩnh Phúc, Phú Thọ, Thanh Hoá, Nghệ An, Hà Tĩnh, Quảng Ngãi, Quảng Nam, Quảng Trị, Bình Định. *(Trần Hữu Nam)*

## Bài T5/435

*Cho hình thang $ABCD$ ($AB \parallel CD$). Chứng minh rằng nếu $AC + CB = AD + DB$ thì $ABCD$ là hình thang cân.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/439/figures/fig-11-t5-435.svg' | relative_url }}" alt="Hình vẽ Bài T5/435">
  <figcaption>Hình vẽ Bài T5/435</figcaption>
</figure>

**Cách 1.** Gọi $I$ và $J$ lần lượt là tâm đường tròn nội tiếp tam giác $ABC$ và $ABD$. $E$ và $F$ là hình chiếu của $I, J$ tương ứng trên $AC, BD$.

Vì $AB \parallel CD$ nên $S_{ABC} = S_{ABD}$, ta có

$$IE(AB + BC + CA) = JF(AB + BD + DA). \tag{1}$$

Vì $AC + BC = AD + BD$ nên $AB + BC + CA = AB + BD + DA$. Kết hợp với (1) suy ra $IE = JF$.

Mặt khác, $2CE = AC + BC - AB = AD + BD - AB = 2DF$. Suy ra $\triangle IEC = \triangle JFD$, nên $\widehat{ICE} = \widehat{JDF}$, hay $\widehat{ACB} = \widehat{ADB}$.

Do đó hình thang $ABCD$ nội tiếp được một đường tròn, nên $ABCD$ là hình thang cân.

**Cách 2.** Hạ $AH \perp CD$ và $BK \perp CD$ ($H, K \in CD$).

- Với $BD > AC$ (1): Áp dụng định lí Pythagore cho các tam giác vuông $AHC$ và $BKD$ ta có $DK^2 = BD^2 - BK^2$, $CH^2 = AC^2 - AH^2$. Suy ra $DK > CH$, hay $DH > KC$. Áp dụng định lí Pythagore cho các tam giác $AHD$ và $BKC$ ta có $AD^2 = AH^2 + HD^2$, $BC^2 = BK^2 + CK^2$. Suy ra $AD > BC$ (2). Từ (1) và (2) suy ra $AD + BD > AC + BC$, trái giả thiết.
- Với $BD < AC$, lập luận tương tự suy ra $AD + BD < AC + BC$, trái giả thiết.

Vậy $BD = AC$, suy ra hình thang $ABCD$ là hình thang cân. $\blacksquare$

**Nhận xét.** Tuyên dương các bạn có lời giải gọn và tốt đến từ Phú Thọ, Thanh Hoá, Nghệ An, Hà Tĩnh, Quảng Ngãi. *(Nguyễn Thanh Hồng)*

## Bài T6/435

*Giải bất phương trình sau trên $\mathbb{R}$:*

$$\left(\sqrt{13} - \sqrt{2x^2 - 2x + 5} - \sqrt{2x^2 - 4x + 4}\right)(x^6 - x^3 + x^2 - x + 1) \ge 0.$$

**Lời giải.** Nhận thấy

$$x^6 - x^3 + x^2 - x + 1 = \left(x^3 - \frac{1}{2}\right)^2 + \left(x - \frac{1}{2}\right)^2 + \frac{1}{2} > 0$$

nên bất phương trình đã cho tương đương với

$$\sqrt{13} - \sqrt{2x^2 - 2x + 5} - \sqrt{2x^2 - 4x + 4} \ge 0 \Leftrightarrow \sqrt{2x^2 - 2x + 5} + \sqrt{2x^2 - 4x + 4} \le \sqrt{13}. \tag{1}$$

Ta chứng minh với các số thực $a, b, c, d$ bất kì, có bất đẳng thức Minkowski:

$$\sqrt{a^2 + b^2} + \sqrt{c^2 + d^2} \ge \sqrt{(a + c)^2 + (b + d)^2}. \tag{2}$$

Thật vậy, bình phương hai vế ta có $(2) \Leftrightarrow \sqrt{(a^2 + b^2)(c^2 + d^2)} \ge ac + bd$ (3). Nếu $ac + bd < 0$ thì (3) đúng; nếu $ac + bd \ge 0$ thì bình phương hai vế cho $(ad - bc)^2 \ge 0$, luôn đúng. Đẳng thức xảy ra khi và chỉ khi $ad = bc$ và $ac + bd \ge 0$.

Áp dụng BĐT (2), ta có

$$\sqrt{2x^2 - 2x + 5} + \sqrt{2x^2 - 4x + 4} = \sqrt{2}\left(\sqrt{\left(x - \frac{1}{2}\right)^2 + \left(\frac{3}{2}\right)^2} + \sqrt{(1 - x)^2 + 1^2}\right)$$

$$\ge \sqrt{2}\cdot\sqrt{\left(\frac{1}{2}\right)^2 + \left(\frac{5}{2}\right)^2} = \sqrt{13}. \tag{4}$$

Do đó BPT (1) thoả mãn khi và chỉ khi dấu đẳng thức trong (4) xảy ra, nghĩa là

$$\left(x - \frac{1}{2}\right)\cdot 1 = \frac{3}{2}(1 - x) \Leftrightarrow x = \frac{4}{5}.$$

Vậy bất phương trình có nghiệm duy nhất $x = \dfrac{4}{5}$. $\blacksquare$

**Nhận xét.** BĐT (2) có dạng tổng quát $\displaystyle\sum_{i=1}^n \sqrt{a_i^2 + b_i^2} \ge \sqrt{\left(\sum a_i\right)^2 + \left(\sum b_i\right)^2}$. Tuyên dương các bạn có bài giải tốt đến từ Yên Bái, Quảng Trị, Quảng Ngãi, Vĩnh Long, Long An, Phú Yên, Hà Tĩnh, Bến Tre, Bình Định, Sóc Trăng. *(Nguyễn Anh Dũng)*

## Bài T7/435

*Cho tam giác nhọn $ABC$ có ba góc thoả mãn điều kiện $A > \dfrac{\pi}{4}$, $B > \dfrac{\pi}{4}$, $C > \dfrac{\pi}{4}$. Tìm giá trị nhỏ nhất của biểu thức*

$$T = \frac{\tan A - 2}{\tan^2 C} + \frac{\tan B - 2}{\tan^2 A} + \frac{\tan C - 2}{\tan^2 B}.$$

**Lời giải.** Nhận thấy rằng

$$\tan A = -\tan(B + C) = -\frac{\tan B + \tan C}{1 - \tan B \tan C} \Leftrightarrow \tan A + \tan B + \tan C = \tan A \tan B \tan C.$$

Do $\dfrac{\pi}{4} < A < \dfrac{\pi}{2}$ nên $\tan A > 1$. Tương tự $\tan B > 1$, $\tan C > 1$.

Đặt $x = \tan A$, $y = \tan B$, $z = \tan C$, ta có $x, y, z > 1$, $x + y + z = xyz \Leftrightarrow \dfrac{1}{xy} + \dfrac{1}{yz} + \dfrac{1}{zx} = 1$, và

$$T = \frac{x - 2}{z^2} + \frac{y - 2}{x^2} + \frac{z - 2}{y^2} = \frac{(x - 1) + (z - 1)}{z^2} + \frac{(y - 1) + (x - 1)}{x^2} + \frac{(z - 1) + (y - 1)}{y^2} - \left(\frac{1}{x} + \frac{1}{y} + \frac{1}{z}\right)$$

$$= (x - 1)\left(\frac{1}{z^2} + \frac{1}{x^2}\right) + (y - 1)\left(\frac{1}{x^2} + \frac{1}{y^2}\right) + (z - 1)\left(\frac{1}{y^2} + \frac{1}{z^2}\right) - \left(\frac{1}{x} + \frac{1}{y} + \frac{1}{z}\right).$$

Áp dụng BĐT Cauchy ta có

$$T \ge (x - 1)\cdot\frac{2}{zx} + (y - 1)\cdot\frac{2}{xy} + (z - 1)\cdot\frac{2}{yz} - \left(\frac{1}{x} + \frac{1}{y} + \frac{1}{z}\right)$$

$$= \frac{1}{x} + \frac{1}{y} + \frac{1}{z} - 2\left(\frac{1}{xy} + \frac{1}{yz} + \frac{1}{zx}\right) = \frac{1}{x} + \frac{1}{y} + \frac{1}{z} - 2.$$

Áp dụng BĐT $(a + b + c)^2 \ge 3(ab + bc + ac)$ ta có

$$\left(\frac{1}{x} + \frac{1}{y} + \frac{1}{z}\right)^2 \ge 3\left(\frac{1}{xy} + \frac{1}{yz} + \frac{1}{zx}\right) = 3 \Rightarrow \frac{1}{x} + \frac{1}{y} + \frac{1}{z} \ge \sqrt{3}.$$

Do đó $T \ge \sqrt{3} - 2$. Đẳng thức xảy ra khi và chỉ khi $x = y = z = \sqrt{3}$, hay $A = B = C = \dfrac{\pi}{3}$. Vậy giá trị nhỏ nhất của $T$ là $\sqrt{3} - 2$, khi tam giác $ABC$ đều. $\blacksquare$

**Nhận xét.** Tuyên dương các bạn có lời giải tốt đến từ Bắc Giang, Hưng Yên, Nghệ An, Quảng Trị, Quảng Nam, Gia Lai, TP. Hồ Chí Minh. *(Phạm Thị Bạch Ngọc)*

## Bài T8/435

*Cho hình chóp $S.ABCD$ nội tiếp trong mặt cầu tâm $O$, $AB = a$, $CD = b$. Dựng các hình bình hành $SAKB$ và $SDHC$. Tính tỉ số $\dfrac{HK}{EF}$ theo $a$ và $b$, trong đó $E$ là giao điểm của hai đường thẳng $AD$ và $BC$, $F$ là giao điểm của hai đường chéo $AC$ và $BD$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/439/figures/fig-11-t8-435.svg' | relative_url }}" alt="Hình vẽ Bài T8/435">
  <figcaption>Hình vẽ Bài T8/435</figcaption>
</figure>

Từ giả thiết đề bài, ta thấy tứ giác $ABCD$ nội tiếp. Gọi $M, N$ thứ tự là trung điểm của $AB, CD$, thì $M, N$ lần lượt là trung điểm của $SK$ và $SH$. Từ đó $HK = 2MN$. Không mất tính tổng quát, giả sử $a < b$. Gọi $M', N'$ theo thứ tự là các điểm đối xứng của $F$ qua $M, N$. Lúc đó $AFBM'$, $DFCN'$ là các hình bình hành. Mặt khác, ta thấy

$$\widehat{M'BE} = \widehat{FCE} = \widehat{FDE} \quad \text{và} \quad \frac{BM'}{BE} = \frac{AF}{BE} = \frac{DF}{DE} \quad \left(\text{vì } \frac{AF}{DF} = \frac{AB}{CD} = \frac{EB}{ED}\right).$$

Suy ra $\triangle M'BE \backsim \triangle FDE$ (c.g.c). Tương tự có $\triangle N'CE \backsim \triangle FAE$. Vậy có $\widehat{N'EC} = \widehat{M'ED}$, dẫn đến ba điểm $E, M', N'$ thẳng hàng.

Tiếp theo, ta có

$$\frac{EN'}{EF} = \frac{EC}{EB} = \frac{ED}{EA} = \frac{EF}{EM'}. \tag{1}$$

Do đó

$$EF^2 = EM' \cdot EN'. \tag{2}$$

Từ (1) có $\dfrac{EN'}{EM'} = \dfrac{EC \cdot ED}{EA \cdot EB} = \dfrac{b^2}{a^2}$, kết hợp với $EN' - EM' = 2MN$, suy ra

$$EN' = \frac{2b^2 \cdot MN}{b^2 - a^2} \quad \text{và} \quad EM' = \frac{2a^2 \cdot MN}{b^2 - a^2}.$$

Vậy nên

$$EM' \cdot EN' = 4MN^2 \cdot \frac{a^2 b^2}{(b^2 - a^2)^2}. \tag{3}$$

Từ (2) và (3) ta thấy $\dfrac{EF}{2MN} = \dfrac{ab}{b^2 - a^2} \Rightarrow \dfrac{HK}{EF} = \dfrac{b^2 - a^2}{ab}$.

Tóm lại, ta có $\dfrac{HK}{EF} = \dfrac{|a^2 - b^2|}{ab}$. $\blacksquare$

**Nhận xét.** Nguồn gốc của bài T8/435 là bài toán 2 trong Kì thi Olympic Bulgarian, Vòng 3, năm 1997 ($\dfrac{MN}{EF} = \dfrac{1}{2}\left|\dfrac{AB}{CD} - \dfrac{CD}{AB}\right|$). Ba bạn có lời giải đúng đến từ Hưng Yên, Nghệ An, TP. Hồ Chí Minh. *(Hồ Quang Vinh)*

## Bài T9/435

*Có bao nhiêu số nguyên dương $n$ sao cho $n$ biểu diễn trong hệ thập phân có $2013$ chữ số và $\dfrac{n}{7}$ là số nguyên dương có $2013$ chữ số lẻ.*

**Lời giải.** *(Theo bạn Phạm Tuấn Huy, 12 Toán, PTNK ĐHQG TP. Hồ Chí Minh và bạn Phạm Đăng Nam, 10A1, THPT chuyên Vĩnh Phúc).*

Do $n$ có $2013$ chữ số nên $n < 10^{2013} \Rightarrow \dfrac{n}{7} < \dfrac{10^{2013}}{7}$.

Ta có $\dfrac{10^{2013}}{7} < 15 \cdot 10^{2011}$. Do đó hai chữ số đầu tiên (kể từ bên trái của $\dfrac{n}{7}$) là $11$ hoặc $13$.

Vậy $\dfrac{n}{7} = \overline{a_1 a_2 \dots a_{2013}}$ ở đó $a_1 = 1$, $a_2 \in \{1; 3\}$ và $a_i \in \{1, 3, 5, 7, 9\}$ ($3 \le i \le 2013$).

Do đó có $2 \cdot 5^{2011}$ số $n$ thoả mãn điều kiện đầu bài. $\blacksquare$

**Nhận xét.** Tổng quát: với $k$ chữ số ($k \ge 2$) thì có tất cả $2 \cdot 5^{k-2}$ số nguyên dương $n$ thoả mãn. Tuyên dương các bạn có lời giải tốt đến từ Nghệ An, Hà Nam, Phú Thọ, Vĩnh Phúc, Bình Định, Thanh Hoá, Hà Tĩnh, Hưng Yên. *(Đặng Hùng Thắng)*

## Bài T10/435

*Tìm tất cả các hàm số $f: \mathbb{R} \to \mathbb{R}$; $g: \mathbb{R} \to \mathbb{R}$ thoả mãn đồng thời hai điều kiện sau:*

*1) $f(x) - 2g(x) = g(y) + 4y$, với mọi $x, y \in \mathbb{R}$;*

*2) $f(x) g(x) \le 33x^2$, với mọi $x \in \mathbb{R}$.*

**Lời giải.**

**Cách 1.** Cho $y = x$ vào 1) ta được $f(x) - 2g(x) = g(x) + 4x \Leftrightarrow f(x) = 3g(x) + 4x$.

Thay vào 1) ta được $3g(x) + 4x - 2g(x) = g(y) + 4y \Leftrightarrow g(x) + 4x = g(y) + 4y,\; \forall x, y \in \mathbb{R}$.

Suy ra $g(x) + 4x = b$ ($b \in \mathbb{R}$). Vậy nên $g(x) = -4x + b$; $f(x) = -8x + 3b$.

Thay các kết quả này vào 2) ta được

$$(-8x + 3b)(-4x + b) \le 33x^2,\; \forall x \in \mathbb{R} \Leftrightarrow -x^2 - 20bx + 3b^2 \le 0,\; \forall x \in \mathbb{R}.$$

Do đó $\Delta' = 103b^2 \le 0 \Leftrightarrow b = 0$, suy ra $f(x) = -8x$, $g(x) = -4x$, $\forall x \in \mathbb{R}$.

Thử lại thấy thoả mãn. Vậy $f(x) = -8x$, $g(x) = -4x$, $\forall x \in \mathbb{R}$. $\blacksquare$

**Cách 2.** Thay $x = y = 0$ vào 1) ta được $f(0) = 3g(0)$. Thay $x = 0$ vào 2) ta được $f(0) g(0) \le 0$. Suy ra $3g^2(0) \le 0 \Rightarrow g(0) = 0, f(0) = 0$.

Thay $x = 0$ vào 1) được $g(y) + 4y = f(0) - 2g(0) = 0,\; \forall y \in \mathbb{R} \Rightarrow g(x) = -4x,\; \forall x \in \mathbb{R}$.

Thay $y = 0$ vào 1) được $f(x) - 2g(x) = 0 \Rightarrow f(x) = 2g(x) = -8x$. Thử lại thấy thoả mãn. $\blacksquare$

**Nhận xét.** Bạn Nguyễn Hữu Hoàng (Thanh Hoá) nhận xét có thể thay số $33$ ở điều kiện 2) bởi $m \ge 32$. Tuyên dương các bạn có lời giải tốt đến từ Nam Định, Hà Nam, Yên Bái, Bắc Giang, Thanh Hoá, Hà Tĩnh, Quảng Bình, Long An, Vĩnh Long, Gia Lai, Tiền Giang, Đăk Lăk, Bà Rịa – Vũng Tàu. *(Nguyễn Văn Mậu)*

## Bài T11/435

*Tìm tất cả các đa thức $T(x, y)$ sao cho $T(x, y) \cdot T(z, t) = T(xz + yt, xt + yz)$ với mọi $x, y, z, t$ thuộc $\mathbb{R}$.*

**Lời giải.** *(Theo bạn Chu Thị Hiền, 12T, THPT chuyên Long An).*

Xét trường hợp $T(x, y) \not\equiv 0$. Nhận xét

$$(xz + yt) + (xt + yz) = (x + y)(z + t), \qquad (xz + yt) - (xt + yz) = (x - y)(z - t).$$

Do đó nếu ta đặt

$$T(x, y) = (x + y)^m (x - y)^n \cdot Q(x, y),$$

trong đó $m, n \in \mathbb{N}$ và đa thức $Q(x, y)$ không chia hết cho $x + y$, $x - y$ (1), thì

$$T(x, y) \cdot T(z, t) = T(xz + yt, xt + yz) \Leftrightarrow Q(x, y) \cdot Q(z, t) = Q(xz + yt, xt + yz). \tag{2}$$

Cho $z = t = 0$ thì $Q(x, y) \cdot Q(0, 0) = Q(0, 0)$.

Ta chứng minh $Q(0, 0) \ne 0$ (suy ra $Q(x, y) \equiv 1$). Thật vậy, giả sử $Q(0, 0) = 0$. Lấy $y = -x, t = z$. Từ (2) ta có $Q(x, -x) \cdot Q(z, z) = Q(0, 0) = 0$.

- Nếu $Q(z, z) \not\equiv 0 \Rightarrow Q(x, -x) = 0$. Khi đó viết $Q(x, y) = \sum_{i,j} a_{ij} x^i y^j = \sum_{i,j} a_{ij}(x^i - (-y)^i) y^j + \sum_{i,j} a_{ij}(-y)^i y^j$. Do $Q(x, -x) = 0 \Rightarrow \sum_{i,j} a_{ij} x^i (-x)^j = 0$, suy ra $Q(x, y) = \sum_{i,j} a_{ij}(x^i - (-y)^i) y^j \;\vdots\; (x + y)$.
- Tương tự nếu $Q(z, z) = 0,\; \forall z \in \mathbb{R}$ thì $Q(x, y) \;\vdots\; (x - y)$.

Điều này mâu thuẫn với (1). Như vậy $Q(x, y) \equiv 1$.

Ta có hoặc $T(x, y) \equiv 0$, hoặc $T(x, y) = (x + y)^m (x - y)^n$ ($m, n \in \mathbb{N}$) là tất cả các đa thức thoả mãn bài toán. $\blacksquare$

**Nhận xét.** Ngoài bạn Hiền, các bạn có lời giải đúng đến từ Hưng Yên, Vĩnh Phúc, Nam Định, Quảng Trị, TP. Hồ Chí Minh. *(Nguyễn Minh Đức)*

## Bài T12/435

*Cho tứ giác $ABCD$ nội tiếp trong một đường tròn. Đường tròn đường kính $AB$ cắt các đường thẳng $CA, CB, DA$ và $DB$ theo thứ tự tại $E, F, I$ và $J$ (khác $A$ và $B$). Chứng minh rằng có một đường phân giác của một trong các góc tạo bởi hai đường thẳng $EF$ và $IJ$ vuông góc với đường thẳng $CD$.*

**Lời giải.** Gọi $K$ là giao điểm của $EF$ và $IJ$ (hình vẽ).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/439/figures/fig-11-t12-435.svg' | relative_url }}" alt="Hình vẽ Bài T12/435">
  <figcaption>Hình vẽ Bài T12/435</figcaption>
</figure>

Ta thấy

$$\begin{aligned}
(CD, FI) &\equiv (CD, CB) + (FB, FI) \pmod{\pi} && (\text{vì } CB \equiv FB) \\
&\equiv (AD, AB) + (AB, AI) \pmod{\pi} && (\text{vì } A \in (CDB); A \in (FBI)) \\
&\equiv (AD, AI) \pmod{\pi} \\
&\equiv 0 \pmod{\pi} && (\text{vì } AD \equiv AI).
\end{aligned}$$

Do đó

$$CD \parallel FI. \tag{1}$$

Ta lại thấy

$$\begin{aligned}
(KI, FI) &\equiv (JI, FI) \pmod{\pi} && (\text{vì } KI \equiv JI) \\
&\equiv (JB, FB) \pmod{\pi} && (\text{vì } B \in (IJF)) \\
&\equiv (DB, CB) \pmod{\pi} && (\text{vì } JB \equiv DB; FB \equiv CB) \\
&\equiv (DA, CA) \pmod{\pi} && (\text{vì } A \in (DBC)) \\
&\equiv (IA, EA) \pmod{\pi} && (\text{vì } DA \equiv IA; CA \equiv EA) \\
&\equiv (IF, EF) \pmod{\pi} && (\text{vì } F \in (AIE)) \\
&\equiv (IF, KF) \pmod{\pi} && (\text{vì } EF \equiv KF).
\end{aligned}$$

Do đó tam giác $KIF$ cân tại $K$. Vậy trong hai phân giác của các góc tạo bởi $EF$ và $IJ$ có một phân giác vuông góc với $FI$ (2). Từ (1) và (2) suy ra đpcm. $\blacksquare$

**Nhận xét.** Phần lớn các bạn giải sai vì không dùng góc định hướng để tránh phụ thuộc hình vẽ. Tuyên dương các bạn có lời giải tốt đến từ Bắc Giang, Nam Định, Nghệ An, Phú Yên, TP. Hồ Chí Minh, Long An, Vĩnh Long. *(Nguyễn Minh Hà)*

## Bài L1/435

*Chiếu một tia sáng đơn sắc lên bản mặt song song có bề dày $a = 2\,\text{cm}$ dưới góc tới $\alpha = 30^\circ$ (hình vẽ). Xác định góc ló và độ dịch chuyển ngang của tia sáng sau khi qua bản mặt nếu:*

*a) Chiết suất của bản mặt không đổi $n = 1{,}5$.*

*b) Chiết suất thay đổi theo hướng pháp tuyến với quy luật $n = 1 + \dfrac{y}{a}$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/439/figures/fig-11-l1-435-de.svg' | relative_url }}" alt="Hình vẽ đề Bài L1/435">
  <figcaption>Hình vẽ đề Bài L1/435</figcaption>
</figure>

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/439/figures/fig-11-l1-435-giai.svg' | relative_url }}" alt="Hình vẽ lời giải Bài L1/435">
  <figcaption>Hình vẽ lời giải Bài L1/435</figcaption>
</figure>

a) Tia sáng sau khi khúc xạ qua bản mặt song song có phương $JR$ song song với tia tới $SI$. Theo nguyên lí thuận nghịch thì góc khúc xạ tại $I$ bằng góc tới tại $J$ (và bằng $\beta$). Độ dịch chuyển ngang của tia sáng là

$$IK = IJ\sin(\alpha - \beta) = \frac{IH}{\cos\beta}\sin(\alpha - \beta). \tag{1}$$

Góc $\beta$ xác định từ định luật khúc xạ

$$\sin\alpha = n\sin\beta. \tag{2}$$

Thay số $\alpha = 30^\circ$, $IH = a = 2\,\text{cm}$, $n = 1{,}5$ vào (2) và (1) ta tính được $\beta \approx 19{,}47^\circ$ và $IK \approx 0{,}39\,\text{cm}$.

b) Chia bản thành rất nhiều bản mỏng bằng các mặt phẳng vuông góc với trục $Oy$ sao cho mỗi bản mỏng có chiết suất không đổi. Áp dụng định luật khúc xạ cho các bản mỏng liên tiếp:

$$\sin\alpha = n_1 \sin\alpha_1 = \dots = n_i \sin\alpha_i \Rightarrow \sin\alpha_i = \frac{\sin\alpha}{n_i} = \frac{a\sin\alpha}{a + y}. \tag{3}$$

Mặt khác $\tan\alpha_i = \dfrac{\mathrm{d}x}{\mathrm{d}y}$ (4). Từ (3) và (4) ta có

$$\mathrm{d}x = \mathrm{d}y \cdot \tan\alpha_i = \frac{\mathrm{d}y}{\sqrt{\left(\dfrac{a + y}{a\sin\alpha}\right)^2 - 1}}. \tag{5}$$

Điểm ánh sáng ló ra ở mặt dưới có toạ độ $x_0$ là

$$x_0 = \int_0^a \frac{\mathrm{d}y}{\sqrt{\left(\dfrac{a + y}{a\sin\alpha}\right)^2 - 1}}.$$

Tính tích phân trên và thay số ta được $x_0 \approx 0{,}75\,\text{cm}$. Tương tự câu a) ta tính được độ dời ngang của tia sáng bằng $0{,}35\,\text{cm}$.

**Nhận xét.** Tuyên dương các bạn có lời giải đúng đến từ Thái Bình, Thái Nguyên, Nghệ An, Bình Phước. *(Nguyễn Xuân Quang)*

## Bài L2/435

*Một vật khối lượng $10\,\text{kg}$ bị tác dụng bởi lực $F = -3x - 5x^2$, trong đó $F$ tính bằng newton ($\text{N}$) và $x$ tính bằng mét ($\text{m}$). Khi vật chuyển động thì coi cơ năng của vật được bảo toàn. Giả thiết là thế năng $U$ của vật bằng không tại $x = 0$.*

*a) Tìm thế năng của vật tại $x = 4\,\text{m}$.*

*b) Nếu vật có vận tốc $5\,\text{m/s}$ và hướng theo chiều âm khi ở toạ độ $x = 6\,\text{m}$ thì tốc độ của nó là bao nhiêu khi đi qua gốc?*

*c) Lại giả thiết rằng thế năng của vật là $-10\,\text{J}$ tại $x = 0$, hãy trả lời lại các câu a) và b).*

**Lời giải.**

a) Ta có

$$U(x) - U(0) = -\int_0^x F\,\mathrm{d}x = \int_0^x (3x + 5x^2)\,\mathrm{d}x = \frac{3}{2}x^2 + \frac{5}{3}x^3.$$

Suy ra $U(x) = U(0) + \dfrac{3}{2}x^2 + \dfrac{5}{3}x^3$. Theo giả thiết $U(0) = 0$ nên

$$U(x = 4) = \frac{3}{2} \cdot 4^2 + \frac{5}{3} \cdot 4^3 \approx 130{,}667\,\text{(J)}. \tag{1}$$

b) Theo định luật bảo toàn cơ năng, ta có $U(x) + W_{\text{đ}}(x) = U(0) + W_{\text{đ}}(0)$

$$\Rightarrow \frac{1}{2}mv^2 + \frac{3x^2}{2} + \frac{5x^3}{3} = \frac{1}{2}mv_0^2 \Rightarrow \frac{1}{2}mv^2 - \frac{1}{2}mv_0^2 = -\frac{3x^2}{2} - \frac{5x^3}{3}. \tag{2}$$

Thay số tìm được $v_0 \approx 10{,}38\,\text{m/s}$.

c) Tương tự câu a): Với $x = 4$ thì $U(x = 4) = \dfrac{3}{2} \cdot 4^2 + \dfrac{5}{3} \cdot 4^3 - 10 \approx 120{,}67\,\text{(J)}$. Độ lớn của $v_0$ không thay đổi vì trong biểu thức (1) và (2) không có mặt $U(0)$.

**Nhận xét.** Tuyên dương các bạn có lời giải đúng đến từ Thái Bình, Bình Phước. *(Đặng Thanh Hải)*
