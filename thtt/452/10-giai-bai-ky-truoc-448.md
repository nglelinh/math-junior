---
layout: thtt_article
title: "Giải bài kì trước (Các bài của Số 448)"
slug: "10-giai-bai-ky-truoc-448"
section: "Giải bài kì trước"
author: "Ban Biên tập TH&TT"
issue: 452
month: "02"
year: 2015
magazine_pages: "18–26"
pages: "18–26"
lang: vi
permalink: /thtt/452/10-giai-bai-ky-truoc-448/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/452/photos/header-giaibai.webp' | relative_url }}" alt="Giải bài kì trước">
</figure>

## Bài T1/448 (Lớp 6)

*Cho $m, n$ là hai số nguyên dương thỏa mãn điều kiện $3^m + 5^n$ chia hết cho $8$. Chứng minh rằng $3^n + 5^m$ cũng chia hết cho $8$.*

*Lời giải.* Nhận xét:
- Với $s = 2r$ chẵn thì $3^s = 9^r = (8 + 1)^r = 8k + 1$ và $5^s = 25^r = (8 \cdot 3 + 1)^r = 8h + 1$ đều chia $8$ dư $1$.
- Với $t = 2r + 1$ lẻ thì $3^t = 3 \cdot 3^{2r} = 8p + 3$ (chia $8$ dư $3$) và $5^t = 5 \cdot 5^{2r} = 8q + 5$ (chia $8$ dư $5$).

Xét bốn trường hợp tính chẵn lẻ của $m, n$:
1. $m$ chẵn, $n$ chẵn: $3^m + 5^n \equiv 2 \pmod{8}$ (loại).
2. $m$ chẵn, $n$ lẻ: $3^m + 5^n \equiv 6 \pmod{8}$ (loại).
3. $m$ lẻ, $n$ chẵn: $3^m + 5^n \equiv 4 \pmod{8}$ (loại).
4. $m$ lẻ, $n$ lẻ: $3^m + 5^n \equiv 0 \pmod{8}$, khi đó $3^n + 5^m \equiv 3 + 5 \equiv 0 \pmod{8}$. $\square$ *(Việt Hải)*

## Bài T2/448 (Lớp 7)

*Cho tam giác $ABC$ có góc $A$ tù. Gọi $M$ là trung điểm $BC$. Bên trong $\widehat{BAC}$ vẽ hai tia $Ax$ và $Ay$ sao cho $\widehat{BAx} = \widehat{CAy} = 22^\circ$. Gọi $H$ là hình chiếu của $B$ trên $Ax$, $I$ là hình chiếu của $C$ trên $Ay$. Tính số đo góc $HMI$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/452/figures/fig-10-t2-448.svg' | relative_url }}" alt="Hình vẽ Bài T2/448">
  <figcaption>Hình vẽ Bài T2/448</figcaption>
</figure>

*Lời giải.* Gọi $N, P$ lần lượt là trung điểm của cạnh $AB, AC$, ta có $MP \parallel AB, MN \parallel AC$ và $MP = \dfrac{1}{2}AB, MN = \dfrac{1}{2}AC$. Theo tính chất đường trung tuyến trong tam giác vuông ta có $HN = \dfrac{1}{2}AB, IP = \dfrac{1}{2}AC$, suy ra $HN = MP, IP = MN$ (1). Mặt khác, $\widehat{BNM} = \widehat{BAC} = \widehat{MPC}$ (đồng vị) và $\widehat{BNH} = \widehat{IPC} = 44^\circ$ (góc ngoài tam giác cân), suy ra $\widehat{HNM} = \widehat{MPI}$ (2). Từ (1) và (2) ta có $\triangle HNM = \triangle MPI$ (c.g.c), suy ra $\widehat{HMN} = \widehat{MIP}$. Ta có:

$$\widehat{HMI} = 360^\circ - \widehat{HMN} - \widehat{IMP} - \widehat{NMP} = 360^\circ - \widehat{MIP} - \widehat{IMP} - \widehat{MPC}$$

$$= 360^\circ - \widehat{MIP} - \widehat{IMP} - \widehat{MPI} - 44^\circ = 360^\circ - 180^\circ - 44^\circ = 136^\circ.$$

Vậy $\widehat{HMI} = 136^\circ$. $\square$ *(Nguyễn Xuân Bình — Tổng quát: với $\widehat{BAx} = \widehat{CAy} = \alpha \le 45^\circ$ thì $\widehat{HMI} = 180^\circ - 2\alpha$.)*

## Bài T3/448

*Giải phương trình $\sqrt[3]{x^2 + 3x + 3} + \sqrt[3]{2x^2 + 3x + 2} = 6x^2 + 12x + 8$.*

*Lời giải.* Với mọi $x$, $x^2 + 3x + 3 > 0$ và $2x^2 + 3x + 2 > 0$. Áp dụng BĐT Cauchy cho ba số:

$$\sqrt[3]{(x^2 + 3x + 3) \cdot 1 \cdot 1} \le \frac{x^2 + 3x + 5}{3}; \qquad \sqrt[3]{(2x^2 + 3x + 2) \cdot 1 \cdot 1} \le \frac{2x^2 + 3x + 4}{3}.$$

Suy ra $6x^2 + 12x + 8 \le x^2 + 2x + 3 \Rightarrow 5(x + 1)^2 \le 0 \Rightarrow x = -1$. Thử lại $x = -1$ thỏa mãn. Vậy PT có nghiệm duy nhất $x = -1$. $\square$ *(Nguyễn Anh Quân)*

## Bài T4/448

*Cho tam giác $ABC$ vuông ở $A$ có $AB = a, AC = b$. Hai phân giác $BB_1$ và $CC_1$ cắt nhau ở $R$, $AR$ cắt $B_1C_1$ ở $M$. Tính khoảng cách từ $M$ đến $BC$ theo $a$ và $b$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/452/figures/fig-10-t4-448.svg' | relative_url }}" alt="Hình vẽ Bài T4/448">
  <figcaption>Hình vẽ Bài T4/448</figcaption>
</figure>

*Lời giải.* Gọi chân đường vuông góc kẻ từ $M$ đến $BC, CA, AB$ lần lượt là $D, E, F$. Dễ thấy $AEMF$ là hình vuông. Đặt $ME = MF = AE = AF = x$. Theo tính chất đường phân giác, ta có:

$$AB_1 = \frac{ab}{a + \sqrt{a^2 + b^2}}, \qquad AC_1 = \frac{ab}{b + \sqrt{a^2 + b^2}}.$$

Do $MF \parallel AB_1$, ta có $\dfrac{C_1F}{AC_1} = \dfrac{MF}{AB_1} \Leftrightarrow x\left(\dfrac{1}{AB_1} + \dfrac{1}{AC_1}\right) = 1 \Rightarrow x = \dfrac{ab}{a + b + 2\sqrt{a^2 + b^2}}$. Vì $M$ nằm trong $\triangle ABC$ nên $S_{ABC} = S_{ABM} + S_{ACM} + S_{BCM}$:

$$\frac{ab}{2} = \frac{x \cdot a + x \cdot b + MD \cdot \sqrt{a^2 + b^2}}{2} \Rightarrow MD = \frac{2ab}{a + b + 2\sqrt{a^2 + b^2}}. \quad \square$$

*(Nguyễn Thanh Hồng)*

## Bài T5/448

*Cho $a, b, c$ là các số thực dương thỏa mãn $a^3 + b^3 + c^3 = 1$. Chứng minh rằng:*

$$\frac{a^2 + b^2}{ab(a + b)^3} + \frac{b^2 + c^2}{bc(b + c)^3} + \frac{c^2 + a^2}{ca(c + a)^3} \ge \frac{9}{4}. \tag{*}$$

*Lời giải.* Sử dụng ba BĐT quen thuộc: $ab(a + b) \le a^3 + b^3$ (1), $(a + b)^2 \le 2(a^2 + b^2)$ (2), và $\dfrac{1}{u} + \dfrac{1}{v} + \dfrac{1}{w} \ge \dfrac{9}{u + v + w}$ (3). Áp dụng (1) và (2) ta có:

$$\frac{a^2 + b^2}{ab(a + b)^3} = \frac{a^2 + b^2}{ab(a + b)(a + b)^2} \ge \frac{a^2 + b^2}{(a^3 + b^3) \cdot 2(a^2 + b^2)} = \frac{1}{2(a^3 + b^3)}.$$

Tương tự cho hai số hạng còn lại. Đặt vế trái là $A$, áp dụng (3) với $a^3 + b^3 + c^3 = 1$:

$$A \ge \frac{1}{2}\left(\frac{1}{a^3 + b^3} + \frac{1}{b^3 + c^3} + \frac{1}{c^3 + a^3}\right) \ge \frac{1}{2} \cdot \frac{9}{2(a^3 + b^3 + c^3)} = \frac{9}{4}.$$

Đẳng thức xảy ra khi $a = b = c = \dfrac{1}{\sqrt[3]{3}}$. $\square$ *(Phạm Thị Bạch Ngọc)*

## Bài T6/448

*Hãy biểu thị số $2015$ thành tổng các số nguyên dương $a_1, a_2, \dots, a_n$ lớn hơn $1$ sao cho $\displaystyle\sum_{i=1}^n \sqrt[a_i]{a_i}$ lớn nhất.*

*Lời giải.* Chứng minh bằng quy nạp (hoặc đạo hàm $f(x) = x^{1/x}$) rằng nếu $a > 3$ là số tự nhiên thì $\sqrt[a]{a} < \sqrt[3]{3}$. Do đó để tổng lớn nhất thì $a_i \in \{2; 3\}$. Lại thấy $2 + 2 + 2 = 3 + 3$ và $3\sqrt{2} > 2\sqrt[3]{3}$, nên có không quá một số bằng $3$, các số còn lại bằng $2$. Vậy $\max\left(\sum_{i=1}^n \sqrt[a_i]{a_i}\right) = 1006\sqrt{2} + \sqrt[3]{3}$ khi $2015 = 1006 \cdot 2 + 3$. $\square$ *(Nguyễn Anh Dũng)*

## Bài T7/448

*Cho tứ giác $ABCD$. $a, b, c, d$ theo thứ tự là phân giác ngoài của các góc $\widehat{DAB}, \widehat{ABC}, \widehat{BCD}, \widehat{CDA}$. Kí hiệu $K = a \cap b$, $L = b \cap c$, $M = c \cap d$, $N = d \cap a$. Chứng minh rằng tứ giác $KLMN$ nội tiếp một đường tròn và đường tròn đó có bán kính bằng $\dfrac{KM \cdot LN}{AB + BC + CD + DA}$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/452/figures/fig-10-t7-448.svg' | relative_url }}" alt="Hình vẽ Bài T7/448">
  <figcaption>Hình vẽ Bài T7/448</figcaption>
</figure>

*Lời giải.* Bỏ qua trường hợp đơn giản $AD \parallel BC$. Gọi $S = AD \cap BC$ (giả sử $S$ thuộc tia $DA, CB$). Ta có $\widehat{NKL} + \widehat{LMN} = 180^\circ - \widehat{KAB} - \widehat{KBA} + 180^\circ - \widehat{MCD} - \widehat{MDC} = 180^\circ$, suy ra $KLMN$ nội tiếp.

Gọi $E, F$ là hình chiếu của $K, M$ lên $AD$. $K$ là tâm nội tiếp $\triangle SAB$, $M$ là tâm bàng tiếp góc $S$ của $\triangle SCD$, nên $EA = \dfrac{AS + AB - SB}{2}$, $DF = \dfrac{CS + CD - SD}{2}$. Suy ra:

$$EF = EA + AD + DF = \frac{AB + BC + CD + AD}{2}.$$

Áp dụng định lí sin cho $\triangle LKN$:

$$R_{(KLMN)} = \frac{LN}{2\sin\widehat{NKL}} = \frac{LN}{2\sin\left(90^\circ + \dfrac{\widehat{ASB}}{2}\right)} = \frac{LN}{2\cos\dfrac{\widehat{ASB}}{2}} = \frac{LN}{2\left(\dfrac{SE}{SK}\right)} = \frac{LN}{2\left(\dfrac{EF}{KM}\right)} = \frac{KM \cdot LN}{AB + BC + CD + DA}. \quad \square$$

*(Hồ Quang Vinh)*

## Bài T8/448

*Giả sử đa thức $f(x) = x^3 + ax^2 + bx + c$ có ba nghiệm thực không âm. Tìm số thực $\alpha$ lớn nhất thỏa mãn: $f(x) \ge \alpha(x - a)^3, \forall x \ge 0$.*

*Lời giải.* Gọi $0 \le x_1 \le x_2 \le x_3$ là ba nghiệm của $f(x)$. Ta có $f(x) = (x - x_1)(x - x_2)(x - x_3)$ và $x - a = x + x_1 + x_2 + x_3$.
- TH1: $0 \le x \le x_1$. Theo AM–GM: $-f(x) = (x_1 - x)(x_2 - x)(x_3 - x) \le \dfrac{1}{27}(x_1 + x_2 + x_3 - 3x)^3 \le \dfrac{1}{27}(x - a)^3 \Rightarrow f(x) \ge -\dfrac{1}{27}(x - a)^3$ (dấu "=" khi $x = 0, x_1 = x_2 = x_3$).
- TH2: $x_1 < x < x_2$ hoặc $x > x_3$: $f(x) > 0 \ge -\dfrac{1}{27}(x - a)^3$.
- TH3: $x_2 \le x \le x_3$. Theo AM–GM: $-f(x) = (x - x_1)(x - x_2)(x_3 - x) \le \dfrac{1}{27}(x - x_1 - x_2 + x_3)^3 \le \dfrac{1}{27}(x - a)^3$ (dấu "=" khi $x_1 = x_2 = 0, x = \dfrac{1}{2}x_3$).

Vậy $\alpha = -\dfrac{1}{27}$ là số thực lớn nhất cần tìm. $\square$ *(Trần Hữu Nam)*

## Bài T9/448

*Gọi $[x]$ là số nguyên lớn nhất không vượt quá $x$, $\{x\} = x - [x]$ là phần lẻ của $x$. Hãy tìm $\left\{\dfrac{p^{2012} + q^{2016}}{120}\right\}$ biết rằng $p, q$ là các số nguyên tố lớn hơn $5$.*

*Lời giải (Theo bạn Nguyễn Công Phúc, 11 Toán, THPT chuyên Lương Thế Vinh, Biên Hòa, Đồng Nai).* Vì $p, q$ nguyên tố lớn hơn $5$ nên:
- $p, q$ lẻ $\Rightarrow p^2 \equiv q^2 \equiv 1 \pmod{8} \Rightarrow p^{2012} + q^{2016} \equiv 2 \pmod{8}$.
- Theo Fermat nhỏ: $p^2 \equiv q^2 \equiv 1 \pmod{3} \Rightarrow p^{2012} + q^{2016} \equiv 2 \pmod{3}$.
- Theo Fermat nhỏ: $p^4 \equiv q^4 \equiv 1 \pmod{5} \Rightarrow p^{2012} + q^{2016} \equiv 2 \pmod{5}$.

Suy ra $p^{2012} + q^{2016} \equiv 2 \pmod{120}$, tức $p^{2012} + q^{2016} = 120k + 2$. Vậy $\left\{\dfrac{p^{2012} + q^{2016}}{120}\right\} = \dfrac{1}{60}$. $\square$ *(Đặng Hùng Thắng)*

## Bài T10/448

*Cho $x, y, z$ là các số thực dương thỏa mãn điều kiện $x^3 + y^2 + z = 2\sqrt{3} + 1$. Hãy tìm giá trị nhỏ nhất của biểu thức $P = \dfrac{1}{x} + \dfrac{1}{y^2} + \dfrac{1}{z^3}$.*

*Lời giải.* Ta có:

$$P + \frac{2\sqrt{3} + 1}{3} = \left(\frac{1}{3x} + \frac{1}{3x} + \frac{1}{3x} + \frac{1}{3}x^3\right) + \left(\frac{1}{y^2} + \frac{y^2}{3}\right) + \left(\frac{1}{z^3} + \frac{z}{9} + \frac{z}{9} + \frac{z}{9}\right) \ge \frac{4}{3} + \frac{2\sqrt{3}}{3} + \frac{4\sqrt{3}}{9}.$$

Suy ra $P \ge \dfrac{4\sqrt{3} + 9}{9}$. Dấu "=" xảy ra khi $(x, y, z) = (1, \sqrt[4]{3}, \sqrt{3})$. Vậy $\min P = \dfrac{4\sqrt{3} + 9}{9}$. $\square$ *(Nguyễn Văn Mậu)*

## Bài T11/448

*Cho dãy số $(a_n)$ có tất cả các số hạng lớn hơn $1$ và thỏa mãn $\displaystyle\lim_{n \to +\infty} \frac{\ln(\ln a_n)}{n} = \frac{1}{2014}$. Chứng minh $\displaystyle\lim_{n \to +\infty} b_n$ tồn tại và hữu hạn, với $b_n = \sqrt{a_1 + \sqrt{a_2 + \dots + \sqrt{a_n}}}$ ($n \in \mathbb{N}^*$).*

*Lời giải.* Dễ thấy $(b_n)$ tăng nghiêm ngặt. Ta chứng minh $(b_n)$ bị chặn trên. Vì $\dfrac{1}{2014} < \ln 2$, tồn tại $m \in \mathbb{N}^*$ sao cho với mọi $n \ge m$, $\dfrac{\ln(\ln a_n)}{n} < \ln 2 \Rightarrow a_n < e^{2^n}$. Khi đó:

$$b_n < \sqrt{a_1 + \dots + \sqrt{a_{m-1} + e^{2^{m-1}}\underbrace{\sqrt{1 + \dots + \sqrt{1}}}_{n-m+1\text{ số } 1}}} < \sqrt{a_1 + \dots + \sqrt{a_{m-1} + a \cdot e^{2^{m-1}}}},$$

với $a = \dfrac{1 + \sqrt{5}}{2}$ là nghiệm dương của $x = \sqrt{1 + x}$. Vậy $(b_n)$ tăng và bị chặn trên nên có giới hạn hữu hạn. $\square$ *(Nguyễn Minh Đức)*

## Bài T12/448

*Cho tam giác $ABC$. $O$ là điểm bất kì trong tam giác. $P, Q, R$ thứ tự là hình chiếu của $O$ trên $BC, CA, AB$. $A_1, B_1, C_1$ lần lượt là các điểm bất kì trên các đường thẳng $BC, CA, AB$ ($A_1, B_1, C_1$ phân biệt với $A, B, C$). $A_2, B_2, C_2$ lần lượt là các điểm đối xứng của $A_1, B_1, C_1$ qua $P, Q, R$. Đặt $Z_1 \equiv (AB_1C_1) \cap (BC_1A_1) \cap (CA_1B_1)$; $Z_2 \equiv (AB_2C_2) \cap (BC_2A_2) \cap (CA_2B_2)$. Chứng minh rằng $O$ cách đều $Z_1$ và $Z_2$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/452/figures/fig-10-t12-448.svg' | relative_url }}" alt="Hình vẽ Bài T12/448">
  <figcaption>Hình vẽ Bài T12/448</figcaption>
</figure>

*Lời giải.* Gọi $X = OP \cap A_1Z_1; Y = OQ \cap B_1Z_1; Z = OR \cap C_1Z_1$; $M = XA_2 \cap YB_2; N = YB_2 \cap ZC_2$. Dễ thấy:

$$(XZ_1, XO) \equiv (XZ_1, YZ_1) + (YZ_1, YO) + (YO, XO) \equiv (A_1C, B_1C) + (YZ_1, YO) + (AC, BC) \equiv (YZ_1, YO) \pmod{\pi}.$$

Do đó $X, Y, Z_1, O$ đồng viên; tương tự $X, Y, Z, Z_1, O$ cùng thuộc một đường tròn (1). Lại có $(XM, XO) \equiv (XA_2, XO) \equiv (XO, XZ_1) \equiv (YO, YZ_1) \equiv (YB_2, YO) \equiv (YM, YO) \pmod{\pi}$, nên $X, Y, O, M$ đồng viên (2); tương tự $Y, Z, O, N$ đồng viên (3). Từ (1), (2), (3) suy ra $M \equiv N$ thuộc đường tròn $(XYZO)$. Khi đó $(MB_2, MC_2) \equiv (MY, MZ) \equiv (OY, OZ) \equiv (AB_2, AC_2) \pmod{\pi}$, suy ra $M \in (AB_2C_2)$; tương tự $M \in (BC_2A_2), (CA_2B_2)$, tức $M \equiv Z_2$. Do $(XO, XZ_1) \equiv (XZ_2, XO) \pmod{\pi}$ và $X, O, Z_1, Z_2$ đồng viên, suy ra $OZ_1 = OZ_2$. $\square$ *(Nguyễn Minh Hà)*

## Bài L1/448

*Trong một xi lanh cao, cách nhiệt, đặt thẳng đứng, ở dưới pittông có một lượng khí hêli ở nhiệt độ $T_1 = 240\,\text{K}$. Ở trên pittông, người ta đặt một vật nặng có khối lượng bằng một nửa khối lượng pittông. Sau đó người ta đột ngột lấy vật nặng đi và đợi cho hệ trở về trạng thái cân bằng. Xác định nhiệt độ của khí. Biết rằng bên trên pittông không có khí. Bỏ qua mọi ma sát và trao đổi nhiệt.*

*Lời giải.* Điều kiện cân bằng cơ học ở trạng thái đầu và cuối: $p_1 S = \left(m + \dfrac{m}{2}\right)g$; $p_2 S = mg$. Từ phương trình Clapeyron–Mendeleev: $\dfrac{3}{2}mgh_1 = \nu R T_1$; $mgh_2 = \nu R T_2$. Theo định luật bảo toàn năng lượng: $mgh_1 + \dfrac{3}{2}\nu R T_1 = mgh_2 + \dfrac{3}{2}\nu R T_2$. Suy ra $T_2 = \dfrac{13}{15}T_1 = 208\,\text{K}$. $\square$ *(Nguyễn Xuân Quang)*

## Bài L2/448

*Đặt điện áp xoay chiều $u = U_0 \cos\omega t$ (V), với $\omega$ thay đổi được vào một đoạn mạch gồm điện trở thuần $R$, cuộn cảm thuần có độ tự cảm $L = \dfrac{4}{5\pi}$ (H) và tụ điện có điện dung $C$ mắc nối tiếp. Khi $\omega = \omega_0$ thì cường độ dòng điện hiệu dụng qua đoạn mạch đạt giá trị cực đại $I_m$. Khi $\omega = \omega_1$ hoặc $\omega = \omega_2$ thì cường độ dòng điện cực đại qua đoạn mạch đều có giá trị bằng $I_m$. Biết $\omega_1 - \omega_2 = 200\pi$ rad/s.*
1) *Tính $R$.*
2) *Cho biết $I_m = 1\,\text{A}$ và $\omega_0 = 100\pi\,\text{rad/s}$, hãy tính $U_0, \omega_1$ và $C$.*

*Lời giải.*
1) Khi $\omega = \omega_0$ có cộng hưởng nên $\omega_0^2 = \dfrac{1}{LC}$ và $I_m = \dfrac{U_0}{\sqrt{2}R}$ (1). Khi $\omega = \omega_1$ hoặc $\omega = \omega_2$: $I_m = \dfrac{U_0}{\sqrt{R^2 + (L\omega_1 - \frac{1}{\omega_1 C})^2}} = \dfrac{U_0}{\sqrt{R^2 + (L\omega_2 - \frac{1}{\omega_2 C})^2}}$ (2). Từ (1) và (2) suy ra $R = L\omega_1 - \dfrac{1}{\omega_1 C} = \dfrac{1}{\omega_2 C} - L\omega_2$ (3), suy ra $\omega_1\omega_2 = \omega_0^2$ và $R = L(\omega_1 - \omega_2) = \dfrac{4}{5\pi}\cdot 200\pi = 160\,(\Omega)$.
2) Từ $R = 160\,\Omega, I_m = 1\,\text{A}, \omega_0 = 100\pi\,\text{rad/s}$, ta tìm được $U_0 = 160\sqrt{2}\,\text{V}$; $\omega_1 = (\sqrt{2} + 1)100\pi\,\text{rad/s}$ và $C = \dfrac{10^{-3}}{8\pi}\,\text{F}$. $\square$ *(Đinh Thái Quỳnh)*
