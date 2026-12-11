---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 310)"
slug: "08-giai-bai-ky-truoc-310"
section: "Giải bài kì trước"
author: "Ban biên tập THTT"
issue: 314
month: "08"
year: 2003
magazine_pages: "12–20"
pages: "12–20"
lang: vi
permalink: /thtt/314/08-giai-bai-ky-truoc-310/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/314/photos/banner-giai-bai-ky-truoc.webp' | relative_url }}" alt="Giải bài kì trước">
</figure>

## Bài T1/310 (Lớp 6)

*Cho $a, b, c$ là các số nguyên dương tùy ý thì tổng sau có thể là số nguyên dương không:*
$$\frac{a}{a + b} + \frac{b}{b + c} + \frac{c}{c + a}.$$

**Lời giải.**
$$M = \frac{a}{a + b} + \frac{b}{b + c} + \frac{c}{c + a} > \frac{a}{a + b + c} + \frac{b}{b + c + a} + \frac{c}{c + a + b} = \frac{a + b + c}{a + b + c} = 1$$
nên $M > 1 \ (1)$.

$$M = \left(1 - \frac{b}{a + b}\right) + \left(1 - \frac{c}{b + c}\right) + \left(1 - \frac{a}{c + a}\right) < 3 - \left(\frac{b}{a + b + c} + \frac{c}{b + c + a} + \frac{a}{c + a + b}\right) = 3 - 1 = 2 \qquad (2)$$
Từ $(1)$ và $(2)$ có $1 < M < 2$ nên $M$ không thể là số nguyên dương.

*Nhận xét:* Có thể dùng tính chất với $x < y$ thì $\dfrac{x}{y} < \dfrac{x + m}{y + m}$ để chứng minh $M < 2$. *(VIỆT HẢI).*

## Bài T2/310 (Lớp 7)

*Cho tam giác $ABC$ có $\widehat{BAC} = 90^\circ$, $\widehat{ABC} = 50^\circ$. Dựng tam giác $BCD$ với $\widehat{BCD} = \widehat{CBD} = 30^\circ$ sao cho điểm $D$ nằm ngoài tam giác $ABC$. Hai đường thẳng $AB$ và $CD$ cắt nhau tại $E$. Hai đường thẳng $AC$ và $BD$ cắt nhau tại $F$. Tính các góc $\widehat{AEF}$ và $\widehat{AFE}$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/314/figures/t2-310-tam-giac-def.svg' | relative_url }}" alt="Hình vẽ bài T2/310">
  <figcaption>Hình vẽ bài T2/310</figcaption>
</figure>

**Lời giải.** Trong tam giác $DEF$ kẻ phân giác của các góc $\widehat{E}$ và $\widehat{F}$, chúng cắt nhau tại $H$. Ta có $DH$ là phân giác của $\widehat{EDF}$. Lại có:
$$\widehat{ACE} = 40^\circ + 30^\circ = 70^\circ \Rightarrow \widehat{AEC} = 20^\circ,$$
$$\widehat{ABF} = 50^\circ + 30^\circ = 80^\circ \Rightarrow \widehat{AFB} = 10^\circ,$$
$$\widehat{EDF} = \widehat{BDC} = 180^\circ - (30^\circ + 30^\circ) = 120^\circ \Rightarrow \widehat{D_1} = \widehat{D_2} = \widehat{D_3} = \widehat{D_4} = 60^\circ.$$
- Giả sử $DH > DB$. Lấy $B' \in DH$ sao cho $DB' = DB$, kết hợp với $\widehat{D_3} = \widehat{D_1}$ suy ra $\widehat{DEH} > \widehat{DEB} = 20^\circ \Rightarrow \widehat{DEF} > 40^\circ \Rightarrow \widehat{AEF} > 60^\circ \ (1)$. Vì $DB = DC$ nên cũng có $DH > DC$ suy ra $\widehat{DFH} > \widehat{DFC} = 10^\circ \Rightarrow \widehat{DFE} > 20^\circ \Rightarrow \widehat{AFE} > 30^\circ \ (2)$. Từ $(1)$ và $(2)$ suy ra $\widehat{AEF} + \widehat{AFE} > 90^\circ$: vô lí.
- Nếu $DH < DB$, lập luận tương tự suy ra $\widehat{AEF} + \widehat{AFE} < 90^\circ$ (vô lí).

Vậy phải có $DH = DB = DC$, suy ra $\triangle DEH = \triangle DEB \Rightarrow \widehat{DEH} = \widehat{DEB} = 20^\circ$. Vậy $\widehat{AEF} = 60^\circ$, $\widehat{AFE} = 30^\circ$. *(NGUYỄN XUÂN BÌNH).*

## Bài T3/310

*Giải phương trình nghiệm nguyên dương: $x^3 - y^3 = xy + 2003 \ (*)$.*

**Lời giải** *(Theo bạn Nguyễn Tuấn Dương, 9A1, THCS Trần Mai Ninh, TP. Thanh Hóa)*. Giả sử $(x_0, y_0)$ là một nghiệm nguyên dương của PT $(*)$. Dễ thấy $x_0 > y_0 > 0$ ($x_0, y_0 \in \mathbb{Z}^+$), đặt $x_0 = y_0 + a$ ($a \in \mathbb{Z}^+$) thay vào PT $(*)$ được:
$$(3a - 1)y_0^2 + a(3a - 1)y_0 + a^3 - 2003 = 0 \qquad (1)$$
Do $a \ge 1 \Rightarrow 3a - 1 > 0$ và $y_0 > 0$, suy ra $a^3 < 2003$. Để ý rằng $12^3 < 2003 < 13^3$ nên $a \le 12$, từ đó $3a - 1 \le 35 \ (2)$.

Mặt khác, từ $(1)$ có $(a^3 - 2003) \vdots (3a - 1) \Rightarrow (27a^3 - 1 - 54080) \vdots (3a - 1) \Rightarrow 54080 \vdots (3a - 1)$. Lại vì $54080 = 2^6 \cdot 5 \cdot 13^2$; $3a - 1 \equiv 2 \pmod 3$, nên $(3a - 1) \in \{5, 8, 20, 26, 32\}$.
- Với $3a - 1 = 5$, suy ra $a = 2$. Từ $(1)$ có $5y_0^2 + 10y_0 - 1995 = 0 \Rightarrow y_0 = 19 \Rightarrow x_0 = 21$.
- Thử trực tiếp các trường hợp còn lại ta thấy $a$ không nguyên dương.

Tóm lại PT $(*)$ có nghiệm nguyên dương duy nhất $(x, y) = (21, 19)$. *(NGUYỄN PHÚC).*

## Bài T4/310

*Giải hệ phương trình:*
$$\begin{cases} x + y + z = -1 & (1) \\ xyz = 1 & (2) \\ \dfrac{x}{y^2} + \dfrac{y}{z^2} + \dfrac{z}{x^2} = \dfrac{y^2}{x} + \dfrac{z^2}{y} + \dfrac{x^2}{z} & (3) \end{cases}$$

**Lời giải.** Đặt $a = \dfrac{z^2}{y}$, $b = \dfrac{x^2}{z}$ và $c = \dfrac{y^2}{x}$. Từ $(2)$ có đẳng thức $abc = xyz = 1$. Từ $(3)$ có đẳng thức $a + b + c = \dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c} \ (4)$.

Chuyển vế và biến đổi $(4)$ ta được:
$$a + b + c - ab - bc - ca + abc - 1 = 0 \iff (a - 1)(b - 1)(c - 1) = 0.$$
Xét trường hợp $a = 1$. Khi đó $z^2 = y \ (5)$. Thay thế vào $(1)$ và $(2)$ ta thu được hệ phương trình:
$$\begin{cases} x + z^2 + z = -1 \\ xz^3 = 1 \end{cases} \qquad (6)$$
Từ đó $\dfrac{1}{z^3} + z^2 + z = -1 \iff z^5 + z^4 + z^3 + 1 = 0 \iff z^4(z + 1) + (z^3 + 1) = 0 \iff (z + 1)(z^4 + z^2 - z + 1) = 0 \Rightarrow z = -1$ (do $z^4 \ge 0$, $z^2 - z + 1 = \left(z - \dfrac{1}{2}\right)^2 + \dfrac{3}{4} > 0$).

Thay vào $(5)$ và $(6)$ suy ra nghiệm $(x, y, z)$ là $(-1, 1, -1)$ *(nguyên bản in $(-1, 1, 1)$ nhưng với $z = -1, y = z^2 = 1, x = 1/z^3 = -1$ thì nghiệm đúng là $(-1, 1, -1)$)*. Tương tự cho $b = 1, c = 1$ có các nghiệm hoán vị $(-1, -1, 1)$ và $(1, -1, -1)$. *(VŨ ĐÌNH HÒA).*

## Bài T5/310

*Tìm giá trị nhỏ nhất của biểu thức $\dfrac{a^3}{1 + b} + \dfrac{b^3}{1 + a}$ trong đó $a, b$ là các số dương thỏa mãn điều kiện $ab = 1$.*

**Lời giải** *(của nhiều bạn)*. Sử dụng bất đẳng thức Cô-si và các giả thiết $a, b > 0$, $ab = 1$, ta có:
$$A = \frac{a^3}{1 + b} + \frac{b^3}{1 + a} = \frac{a^3 + b^3 + a^4 + b^4}{1 + a + b + ab} = \frac{(a + b)(a^2 - ab + b^2) + a^4 + b^4}{a + b + 2} \ge \frac{(a + b)(2ab - ab) + 2a^2 b^2}{a + b + 2} = \frac{ab(a + b + 2ab)}{a + b + 2} = 1.$$
Vậy $\min A = 1 \iff a = b = 1$.

*Nhận xét:* Nhiều bạn đã khái quát bài toán thành các biểu thức với bậc $n, m$, hằng số $k$ hoặc $n$ biến $a_1 a_2 \cdots a_n = 1$. *(TRẦN HỮU NAM).*

## Bài T6/310

*Cho tứ giác lồi $ABCD$ sao cho hai đường chéo $CA$ và $DB$ là các đường phân giác của góc $\widehat{BCD}$ và $\widehat{ADC}$. Gọi $E$ là giao điểm của $CA$ và $DB$. Chứng minh rằng $EC \cdot ED = EA \cdot EB + EA \cdot ED + EB \cdot EC$ khi và chỉ khi $\widehat{AED} = 45^\circ$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/314/figures/t6-310-th1-hinh-thang.svg' | relative_url }}" alt="Bài T6/310 — Trường hợp 1: AD // BC">
  <figcaption>Trường hợp 1: $AD \parallel BC$</figcaption>
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/314/figures/t6-310-th2-cat-ngoai.svg' | relative_url }}" alt="Bài T6/310 — Trường hợp 2: I nằm về phía không chứa A, B">
  <figcaption>Trường hợp 2: $AD$ cắt $BC$ tại $I$ không cùng phía với $A, B$</figcaption>
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/314/figures/t6-310-th3-cat-trong.svg' | relative_url }}" alt="Bài T6/310 — Trường hợp 3: I nằm về phía chứa A, B">
  <figcaption>Trường hợp 3: $AD$ cắt $BC$ tại $I$ cùng phía với $A, B$</figcaption>
</figure>

**Lời giải.**
1. **Nếu $AD \parallel BC$:** Ta có $\widehat{ADC} + \widehat{BCD} = 180^\circ$ suy ra $\widehat{D_1} + \widehat{C_1} = 90^\circ$. Từ đó $\widehat{AED} = \widehat{D_1} + \widehat{C_1} = 90^\circ > 45^\circ$. Ta có $\dfrac{ED}{EB} = \dfrac{EA}{EC} = \dfrac{DA}{BC}$ nên $ED \cdot EC = EA \cdot EB < EA \cdot EB + EA \cdot ED + EB \cdot EC$. Vậy cả hai điều kiện đều không xảy ra.
2. **Nếu $AD$ cắt $BC$ tại $I$ thuộc nửa mặt phẳng tạo bởi $CD$, không chứa $A, B$:** Ta có $\widehat{BCD} = 180^\circ - \widehat{C_1}$, $\widehat{ADC} = 180^\circ - \widehat{D_1}$ nên $\widehat{BCD} + \widehat{ADC} = 360^\circ - (\widehat{D_1} + \widehat{C_1}) = 180^\circ + \widehat{I_1}$. Từ đó $\widehat{AED} = \widehat{C_2} + \widehat{D_2} = 90^\circ + \dfrac{\widehat{I_1}}{2} > 45^\circ$. Mặt khác $\widehat{C_2} = \widehat{C_3} = \widehat{I_1} + \widehat{A_1} > \widehat{A_1}$ nên $CD < DA$. Theo tính chất đường phân giác có $\dfrac{CE}{EA} = \dfrac{CD}{DA} < 1$, tức $CE < EA$. Tương tự $ED < EB$. Lúc đó $EC \cdot ED < EA \cdot EB < EA \cdot EB + EA \cdot ED + EB \cdot EC$. Kết luận giống trường hợp trên.
3. **Vậy bài toán chỉ xảy ra trong trường hợp $AD$ cắt $BC$ tại $I$ thuộc nửa mặt phẳng tạo bởi $CD$, chứa $A$ và $B$:** Lúc đó $IE$ là phân giác của $\widehat{DIC}$. Dễ thấy $\dfrac{IB}{ID} = \dfrac{BC}{DC} = \dfrac{IB + BC}{ID + DC} = \dfrac{IC}{ID + DC}$. Suy ra:
   $$\frac{BD}{ED} = 1 + \frac{EB}{ED} = 1 + \frac{IB}{ID} = \frac{IC + ID + DC}{ID + DC}.$$
   Tương tự $\dfrac{AC}{EC} = \dfrac{IC + ID + DC}{IC + DC}$. Do đó:
   $$EC \cdot ED = EA \cdot EB + EA \cdot ED + EB \cdot EC \iff 2EC \cdot ED = (EA + EC)(EB + ED)$$
   $$\iff 2EC \cdot ED = AC \cdot BD \iff \frac{AC}{EC} \cdot \frac{BD}{ED} = 2 \iff \frac{(IC + ID + DC)^2}{(ID + DC)(IC + DC)} = 2$$
   $$\iff IC^2 + ID^2 = DC^2 \iff \widehat{DIC} = 90^\circ \iff \widehat{IDC} + \widehat{ICD} = 90^\circ \iff \widehat{D_1} + \widehat{C_1} = \widehat{AED} = 45^\circ \text{ (đpcm)}.$$
*(VŨ KIM THỦY).*

## Bài T7/310

*Cho nửa đường tròn đường kính $AB$ và một điểm $C$ cố định thuộc đoạn $AB$ ($C$ khác $A, B$). Lấy điểm $M$ trên nửa đường tròn. Đường thẳng qua $M$, vuông góc với $MC$, lần lượt cắt các tiếp tuyến qua $A$ và $B$ của nửa đường tròn tại $E$ và $F$. Tìm giá trị nhỏ nhất của diện tích tam giác $CEF$ khi $M$ di chuyển trên nửa đường tròn.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/314/figures/t7-310-nua-duong-tron.svg' | relative_url }}" alt="Hình vẽ bài T7/310">
  <figcaption>Hình vẽ bài T7/310</figcaption>
</figure>

**Lời giải** *(của bạn Lý Thị Lan, 9A2, THCS Chu Mạnh Trinh, Văn Giang, Hưng Yên)*. Vì $AEMC, BFMC$ là các tứ giác nội tiếp nên ta có:
$$\widehat{MEC} + \widehat{MFC} = \widehat{MAC} + \widehat{MBC} = 90^\circ \Rightarrow \widehat{ECF} = 90^\circ.$$
Suy ra $S_{CEF} = \dfrac{1}{2}CE \cdot CF \ (1)$.

Mặt khác, $\widehat{FCB} = \widehat{FMB} = 90^\circ - \widehat{CMB} = \widehat{AMC} = \widehat{AEC} \Rightarrow \triangle AEC \sim \triangle BCF \Rightarrow \dfrac{AE}{AC} = \dfrac{BC}{BF} \Rightarrow AE \cdot BF = AC \cdot BC \ (2)$.

Từ $(1)$, chú ý tới định lí Pi-ta-go, ta có:
$$S_{CEF} = \frac{1}{2}\sqrt{(AE^2 + AC^2)}\sqrt{(BF^2 + BC^2)} \ge \frac{1}{2}\sqrt{2AE \cdot AC \cdot 2BF \cdot BC} = \sqrt{AE \cdot BF \cdot AC \cdot BC} = \sqrt{(AC \cdot BC)^2} = AC \cdot BC.$$
Suy ra $S_{CEF} \ge AC \cdot BC$ (không đổi). Đẳng thức xảy ra $\iff AE = AC; BF = BC$.

*Cách dựng điểm $M$:* Trên $Ax, By$ lấy các điểm $E, F$ thỏa mãn $AE = AC; BF = BC$. Dựng $M$ là hình chiếu của $C$ trên $EF$. Vì $AEMC, BFMC$ nội tiếp và $\triangle AEC, \triangle BFC$ vuông cân tại $A, B$ nên $\widehat{AMB} = \widehat{AMC} + \widehat{BMC} = \widehat{AEC} + \widehat{BFC} = 45^\circ + 45^\circ = 90^\circ \Rightarrow M$ thuộc nửa đường tròn đường kính $AB$. Vậy luôn có duy nhất một điểm $M$ làm cho $S_{CEF}$ nhỏ nhất bằng $AC \cdot BC$. *(NGUYỄN MINH HÀ).*

## Bài T8/310

*Chứng minh rằng $(a + b)(b + c)(c + a) \ge 2(1 + a + b + c) \ (1)$ trong đó $a, b, c$ là các số dương thỏa mãn điều kiện $abc = 1$.*

**Lời giải** *(của bạn Hoàng Văn Tú, 10G, THPT Dương Quảng Hàm, Văn Giang, Hưng Yên)*.
BĐT $(1) \iff a^2 b + ab^2 + a^2 c + ac^2 + bc^2 + b^2 c + 2abc \ge 2 + 2(a + b + c) \iff P = (a^2 b + a^2 c + 1) + (b^2 a + b^2 c + 1) + (c^2 a + c^2 b + 1) \ge 3 + 2(a + b + c) \ (2)$ (do $abc = 1$).

Áp dụng BĐT Cô-si:
$$a^2 b + a^2 c + 1 \ge 3a\sqrt[3]{abc} = 3a, \qquad b^2 a + b^2 c + 1 \ge 3b, \qquad c^2 a + c^2 b + 1 \ge 3c$$
$\Rightarrow P \ge 3(a + b + c) \ (3)$. Ta có $a + b + c \ge 3\sqrt[3]{abc} = 3$. Do đó $P \ge 3 + 2(a + b + c) \ (4)$. Từ $(3)$ và $(4)$ suy ra $(2)$. Dấu đẳng thức xảy ra khi và chỉ khi $a = b = c = 1$. *(ĐẶNG HÙNG THẮNG).*

## Bài T9/310

*Giải và biện luận phương trình sau theo tham số $m$: $x^3 + 5x^2 + (5m + 1)x + m^2 = (x^2 - x + 1)^2 \ (1)$.*

**Lời giải** *(của đa số các bạn)*. Ta có $(1) \iff m^2 + 5mx + 3x^3 + 2x^2 + 3x - x^4 - 1 = 0 \ (2)$.
$(2)$ là phương trình bậc hai đối với $m$ nên $\Delta_m = 4x^4 - 12x^3 + 17x^2 - 12x + 4 = (2x^2 - 3x + 2)^2 \Rightarrow m_1 = x^2 - 4x + 1$, $m_2 = -x^2 - x - 1$. Từ đó suy ra:
$$(2) \iff (x^2 - 4x + 1 - m)(x^2 + x + 1 + m) = 0 \iff \left[\begin{array}{l} x^2 - 4x + 1 - m = 0 & (3) \\ x^2 + x + 1 + m = 0 & (4) \end{array}\right.$$
Ta có $\Delta'_1 = m + 3$, $\Delta_2 = -4m - 3$. Phương trình $(3)$ và $(4)$ không có nghiệm chung vì $(x^2 - 4x + 1 - m) + (x^2 + x + 1 + m) = 2x^2 - 3x + 2 = 2\left(x - \dfrac{3}{4}\right)^2 + \dfrac{7}{8} > 0, \ \forall x$. Do đó:
- Nếu $m < -3$ thì $\Delta'_1 < 0, \Delta_2 > 0$: PT $(1)$ có 2 nghiệm $x_{1,2} = \dfrac{-1 \pm \sqrt{-4m - 3}}{2}$.
- Nếu $m = -3$ thì $\Delta'_1 = 0, \Delta_2 > 0$: PT $(1)$ có 3 nghiệm $x_1 = -2, x_2 = 1, x_3 = 2$.
- Nếu $-3 < m < -\dfrac{3}{4}$ thì $\Delta'_1 > 0, \Delta_2 > 0$: PT $(1)$ có 4 nghiệm $x_{1,2} = \dfrac{-1 \pm \sqrt{-4m - 3}}{2}$ và $x_{3,4} = 2 \pm \sqrt{m + 3}$.
- Nếu $m = -\dfrac{3}{4}$ thì $\Delta'_1 > 0, \Delta_2 = 0$: PT $(1)$ có 3 nghiệm $x_1 = -\dfrac{1}{2}, x_2 = \dfrac{1}{2}, x_3 = \dfrac{7}{2}$.
- Nếu $m > -\dfrac{3}{4}$ thì $\Delta'_1 > 0, \Delta_2 < 0$: PT $(1)$ có 2 nghiệm $x_{1,2} = 2 \pm \sqrt{m + 3}$.
*(NGUYỄN VĂN MẬU).*

## Bài T10/310

*Chứng minh bất đẳng thức:*
$$\frac{2x^n}{1 + x^{n+1}} \le \left(\frac{1 + x}{2}\right)^{n-1} \le \frac{x^n - 1}{n(x - 1)}$$
*trong đó $x$ là số thực dương, $x \ne 1$ và $n$ là số nguyên dương.*

**Lời giải.** Áp dụng BĐT Cô-si ta có:
$$\left(\frac{1 + x}{2}\right)^{n-1} \cdot (1 + x^{n+1}) \ge \left(\frac{2\sqrt{x}}{2}\right)^{n-1} \cdot 2\sqrt{x^{n+1}} = 2x^n \Rightarrow \left(\frac{1 + x}{2}\right)^{n-1} \ge \frac{2x^n}{1 + x^{n+1}}.$$

Ta chứng minh BĐT còn lại $\left(\dfrac{1 + x}{2}\right)^{n-1} \le \dfrac{x^n - 1}{n(x - 1)} \ (1)$ bằng quy nạp theo $n = 1, 2, 3, \dots$
Với $n = 1$: hai vế bằng $1$; với $n = 2$: hai vế bằng $\dfrac{1 + x}{2}$. Giả sử $(1)$ đúng với $n$, ta chứng minh đúng với $n + 1$. Theo giả thiết quy nạp:
$$\left(\frac{1 + x}{2}\right)^n \le \left(\frac{1 + x}{2}\right)\frac{x^n - 1}{n(x - 1)},$$
nên ta chỉ cần chứng minh $\left(\dfrac{1 + x}{2}\right)\dfrac{x^{n-1} + \dots + x + 1}{n} \le \dfrac{x^n + \dots + x + 1}{n + 1}$
$$\iff (n + 1)(1 + x)(x^{n-1} + \dots + x + 1) \le 2n(x^n + \dots + x + 1)$$
$$\iff (n + 1)(x^{n-1} + \dots + x) \le (n - 1)(x^n + \dots + x + 1) \iff 2(x^{n-1} + \dots + x) \le (n - 1)(x^n + 1).$$
Chú ý $(n - 1)(x^n + 1) - 2(x^{n-1} + \dots + x) = \displaystyle\sum_{i=1}^{n-1} (x^i - 1)(x^{n-i} - 1) \ge 0$. Vậy BĐT được chứng minh. *(NGUYỄN MINH ĐỨC).*

## Bài T11/310

*Chứng minh rằng trong tam giác $ABC$ với 3 góc nhọn luôn có $\tan A + \tan B + \tan C + 6(\sin A + \sin B + \sin C) \ge 12\sqrt{3}$.*

**Lời giải.** *Bổ đề:* Cho tam giác nhọn $ABC$, khi đó có $\tan A \tan B \tan C \sin A \sin B \sin C \ge \dfrac{27}{8} \ (1)$.
*Thật vậy*, ta có $\sin 2A + \sin 2B + \sin 2C = 4\sin A \sin B \sin C \iff \sin A \cos A + \sin B \cos B + \sin C \cos C = 2\sin A \sin B \sin C \ (2)$. Áp dụng BĐT Cô-si cho ba số dương:
$$2\sin A \sin B \sin C \ge 3\sqrt[3]{\sin A \sin B \sin C \cos A \cos B \cos C} \iff \tan A \tan B \tan C \sin A \sin B \sin C \ge \frac{27}{8}.$$
*Trở lại bài toán:* Sử dụng BĐT Cô-si cho bốn số dương và $\tan A + \tan B + \tan C = \tan A \tan B \tan C$:
$$\tan A + \tan B + \tan C + 6\sin A + 6\sin B + 6\sin C \ge 4\sqrt[4]{6^3 \tan A \tan B \tan C \sin A \sin B \sin C} \ge 4\sqrt[4]{6^3 \cdot \frac{27}{8}} = 12\sqrt{3}.$$
Đẳng thức xảy ra $\iff \triangle ABC$ đều. *(HỒ QUANG VINH).*

## Bài T12/310

*Tứ diện $SABC$ có $SA = BC$, $SB = CA$, $SC = AB$. Một mặt phẳng đi qua tâm đường tròn nội tiếp tam giác $ABC$, cắt các tia $SA, SB, SC$ theo thứ tự tại $M, N, P$. Chứng minh rằng $SM + SN + SP \ge SA + SB + SC \ (*)$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/314/figures/t12-310-tu-dien-sabc.svg' | relative_url }}" alt="Hình vẽ bài T12/310">
  <figcaption>Hình vẽ bài T12/310</figcaption>
</figure>

**Lời giải** *(Dương Đạt Nguyên, 10A1, THPT chuyên Lê Quý Đôn, Đà Nẵng và một số bạn khác)*. Đặt $SA = BC = a$, $SB = CA = b$, $SC = AB = c$. Gọi $I$ là tâm đường tròn nội tiếp $\triangle ABC$, ta có $a\overrightarrow{IA} + b\overrightarrow{IB} + c\overrightarrow{IC} = \vec{0}$, từ đó:
$$(a + b + c)\overrightarrow{SI} = a\overrightarrow{SA} + b\overrightarrow{SB} + c\overrightarrow{SC} \qquad (1)$$
Vì $M \in [SA)$, $N \in [SB)$, $P \in [SC)$ nên $\overrightarrow{SA} = \dfrac{SA}{SM}\overrightarrow{SM}$ và tương tự cho $\overrightarrow{SB}, \overrightarrow{SC}$. Đặt $SM = x, SN = y, SP = z$, ta có:
$$(a + b + c)\overrightarrow{SI} = \frac{a^2}{x}\overrightarrow{SM} + \frac{b^2}{y}\overrightarrow{SN} + \frac{c^2}{z}\overrightarrow{SP} \qquad (2)$$
Vì bốn điểm $M, N, P, I$ đồng phẳng nên:
$$\frac{a^2}{x} + \frac{b^2}{y} + \frac{c^2}{z} = a + b + c \qquad (3)$$
Áp dụng BĐT Cô-si: $\dfrac{a^2}{x} + x \ge 2a$, $\dfrac{b^2}{y} + y \ge 2b$, $\dfrac{c^2}{z} + z \ge 2c$. Cộng lại được $\dfrac{a^2}{x} + \dfrac{b^2}{y} + \dfrac{c^2}{z} + x + y + z \ge 2(a + b + c) \ (4)$. Đối chiếu $(3)$ và $(4)$ suy ra $x + y + z \ge a + b + c$ (đpcm). *(NGUYỄN ĐĂNG PHẤT).*

## Bài L1/310

*Một thanh $AB$ dài $l = \sqrt{3}\text{ (m)}$ được gắn với 2 ổ trượt ở 2 đầu $A, B$ có thể di động trên 2 thanh cố định $Ox, Oy$ vuông góc với nhau như hình vẽ. Ổ $A$ chuyển động với vận tốc không đổi $v_A = 30\sqrt{3}\text{ cm/s}$. Tính gia tốc của trung điểm $M$ của $AB$ lúc $A$ cách $O$ một đoạn $\dfrac{l}{2}$?*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/314/figures/l1-310-thanh-truot-oxy.svg' | relative_url }}" alt="Hình vẽ bài L1/310">
  <figcaption>Hình vẽ bài L1/310</figcaption>
</figure>

**Lời giải.** Ta có $x_M = \dfrac{x_A}{2}$, $y_M = \dfrac{y_B}{2}$. Suy ra $v_{Mx} = \dfrac{v_A}{2}$, $v_{My} = \dfrac{v_B}{2}$; từ đó $v_M = \dfrac{\sqrt{v_A^2 + v_B^2}}{2} \ (1)$. Vì $AB = l = \text{const}$ nên $v_A\cos\alpha = v_B\sin\alpha \Rightarrow v_B = v_A\cot\alpha$. Do đó:
$$v_M = \frac{v_A}{2}\sqrt{1 + \cot^2\alpha} = \frac{v_A}{2\sin\alpha} = \frac{v_A \cdot l}{2\sqrt{l^2 - x_A^2}} \qquad (2)$$
với $x_A = OA = x_0 - v_A t \ (3)$. Gia tốc của trung điểm $M$:
$$a = \frac{dv_M}{dt} = \frac{v_A^2 l}{2} \cdot \frac{x_A}{(l^2 - x_A^2)^{3/2}} \qquad (4) \quad \left(\text{vì } \frac{dx_A}{dt} = -v_A\right).$$
Tại thời điểm $x_A = \dfrac{l}{2}$ ta có $a_M = \dfrac{2\sqrt{3}v_A^2}{9l} = 6\text{ cm/s}^2$. *(MAI ANH).*

## Bài L2/310

*Một tụ điện $C_1$ có điện dung $C$ được tích điện đến hiệu điện thế $U$. Sau đó tụ được ngắt khỏi nguồn và ghép song song với một tụ điện phẳng $C_2$ có điện dung $2C$ và chưa tích điện. Sau đó các bản của tụ $C_2$ có thể chuyển động tự do đến nhau. Tìm vận tốc của mỗi bản của tụ $C_2$ tại thời điểm mà khoảng cách giữa chúng giảm đi một nửa. Biết khối lượng mỗi bản của tụ $C_2$ là $m$. Bỏ qua tác dụng của trọng lực.*

**Lời giải.** Điện tích của tụ $C_1$ trước khi ghép với tụ $C_2$ là $Q = CU$. Kí hiệu $U'$ là hiệu điện thế của bộ tụ $C_1 + C_2$ ngay sau khi ghép và $Q_1, Q_2$ là điện tích các tụ, khi đó $Q_1 + Q_2 = Q \Rightarrow CU' + 2CU' = CU \Rightarrow U' = \dfrac{U}{3}$. Năng lượng của bộ tụ khi đó là:
$$W = \frac{1}{2}(C_1 + C_2)U'^2 = \frac{CU^2}{6} \qquad (1)$$
Kí hiệu $v$ là vận tốc của mỗi bản tụ $C_2$ khi khoảng cách giữa chúng giảm đi một nửa; khi đó điện dung của tụ $C_2$ bằng $4C$ và điện dung của bộ tụ là $5C$. Năng lượng của bộ tụ khi đó là:
$$W' = \frac{1}{2}\frac{Q^2}{5C} = \frac{CU^2}{10} \qquad (2)$$
Áp dụng định luật bảo toàn năng lượng, ta có $W = W' + 2 \cdot \dfrac{mv^2}{2} \ (3)$. Từ $(1), (2)$ và $(3)$ tìm được:
$$v = U\sqrt{\frac{C}{15m}}.$$
*(MAI ANH).*
