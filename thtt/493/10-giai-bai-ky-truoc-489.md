---
layout: thtt_article
title: "Giải bài kì trước (Các bài của Số 489)"
slug: 10-giai-bai-ky-truoc-489
section: "Giải bài kì trước"
author: "Tòa soạn Toán học và Tuổi trẻ"
issue: 493
month: "07"
year: 2018
magazine_pages: "26–36"
pages: [28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38]
lang: vi
permalink: /thtt/493/10-giai-bai-ky-truoc-489/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/493/photos/header-giai-bai-ky-truoc.webp' | relative_url }}" alt="Chuyên mục Giải bài kì trước">
</figure>

## Bài T1/489
*Tìm tất cả các cặp số nguyên $(x, y)$ thỏa mãn $x^2 + x = 3^{2018y} + 1$.*

**Lời giải.** Ta xét ba trường hợp sau với $x, y$ là các số nguyên.

- Nếu $y < 0$ thì $x^2 + x$ là số nguyên, còn $3^{2018y} + 1$ không là số nguyên (loại).
- Nếu $y \ge 1$ thì $3^{2018y} + 1$ chia cho $3$ dư $1$. Ta thấy khi $x = 3k$ hoặc $x = 3k + 2$ với số nguyên $k$ thì $x^2 + x = x(x + 1)$ chia cho $3$ dư $0$, khi $x = 3k + 1$ thì $x^2 + x = x(x + 1)$ chia cho $3$ dư $2$. Vậy với $y \ge 1$ thì không có cặp số nguyên $(x; y)$ nào thỏa mãn đề bài.
- Nếu $y = 0$ thì $x^2 + x = 3^0 + 1 = 2$ nên $x(x + 1) = 1\cdot 2 = (-2)(-1)$ mà $x < x + 1$ nên $x = 1$ và $x = -2$ thỏa mãn đề bài.

Vậy có đúng hai cặp số nguyên $(x; y)$ thỏa mãn đề bài là $(-2; 0)$ và $(1; 0)$. $\square$

*Nhận xét (Việt Hải):* Một số bạn viết nhầm số hoặc biến đổi dài dòng. Nhiều học sinh lớp 6 từ Phú Thọ, Nghệ An và Hà Tĩnh đã gửi lời giải đúng, trình bày gọn.

## Bài T2/489
*Cho tam giác $ABC$ có $\widehat{B} = 45^\circ$, $\widehat{C} = 30^\circ$. $BM$ là đường trung tuyến của tam giác $ABC$. Tính số đo góc $\widehat{AMB}$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/493/figures/hinh-15-t2-489.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T2/489">
</figure>

**Lời giải.** Kẻ $AH \perp BC$, xét $\triangle HAC$ có $\widehat{C} = 30^\circ$ nên suy ra $\widehat{HAM} = 60^\circ$. Mà $HM$ là đường trung tuyến nên $AM = MH = MC \Rightarrow \triangle HAM$ cân tại $M$. Do đó $\triangle HAM$ đều suy ra $\widehat{AHM} = 60^\circ$. Vậy $\widehat{MHC} = 30^\circ$. $\triangle HAB$ vuông tại $H$ có $\widehat{ABH} = 45^\circ \Rightarrow \triangle HAB$ cân tại $H \Rightarrow BH = AH \Rightarrow BH = MH \Rightarrow \triangle HBM$ cân tại $H$.

Vì $\widehat{MHC}$ là góc ngoài của $\triangle BHM$, do đó $\widehat{MBH} = \widehat{BMH} = 30^\circ : 2 = 15^\circ$. Ta có $\widehat{AMB}$ là góc ngoài của $\triangle MBC \Rightarrow \widehat{AMB} = \widehat{MBH} + \widehat{C} = 45^\circ$. $\square$

*Nhận xét (Nguyễn Thị Trường):* Nhiều bạn học sinh lớp 7 từ Nghệ An, Quảng Ngãi, Thanh Hóa và Phú Thọ đã gửi lời giải đúng về Tòa soạn.

## Bài T3/489
*Cho $x, y$ là các số thực thỏa mãn $0 < x < 1; 0 < y < 1$. Tìm giá trị nhỏ nhất của biểu thức $F = x^2 + y^2 + \dfrac{2xy - x - y + 1}{4xy}$.*

**Lời giải.** Trước hết ta chứng minh nhận xét sau: Với $0 < x < 1; 0 < y < 1$ thì

$$x^2 + y^2 \ge \frac{xy}{2xy - x - y + 1}. \qquad (*)$$

Thật vậy, do $2xy - x - y + 1 = (1 - x)(1 - y) + xy > 0$ (vì $0 < x < 1; 0 < y < 1$) nên từ $(*)$ ta có:

$$(1 - x)(1 - y)(x^2 + y^2) + xy(x^2 + y^2) - xy \ge 0$$

$$\Leftrightarrow (1 - x)(1 - y)(x - y)^2 + xy\big[2(1 - x)(1 - y) + x^2 + y^2 - 1\big] \ge 0$$

$$\Leftrightarrow (1 - x)(1 - y)(x - y)^2 + xy(1 - x - y)^2 \ge 0 \qquad (**)$$

Với $0 < x < 1; 0 < y < 1$ thì bất đẳng thức $(**)$ luôn đúng, nên bất đẳng thức $(*)$ đã được chứng minh.

Trở lại bài toán, áp dụng bất đẳng thức $(*)$ và bất đẳng thức Cauchy, ta có

$$F = x^2 + y^2 + \frac{2xy - x - y + 1}{4xy} \ge \frac{xy}{2xy - x - y + 1} + \frac{2xy - x - y + 1}{4xy} \ge 2\sqrt{\frac{xy}{2xy - x - y + 1}\cdot\frac{2xy - x - y + 1}{4xy}} = 2\sqrt{\frac{1}{4}} = 1.$$

Đẳng thức xảy ra khi và chỉ khi

$$\begin{cases} (x - y)^2 = 0 \\ (1 - x - y)^2 = 0 \\ \dfrac{xy}{2xy - x - y + 1} = \dfrac{2xy - x - y + 1}{4xy} \end{cases} \Leftrightarrow x = y = \frac{1}{2}.$$

Vậy giá trị nhỏ nhất của $F = 1$ khi $x = y = \dfrac{1}{2}$. $\square$

*Nhận xét (Phạm Thị Bạch Ngọc):* Bài toán có thể mở rộng như sau: Cho $a, b, c$ là các số thực thỏa mãn $0 < a \le b < c$. Tìm giá trị nhỏ nhất của biểu thức $F = \dfrac{a^2 + b^2}{c^2} + \dfrac{2ab - ab - ac + c^2}{4ab}$. Tuyên dương các bạn ở Bắc Ninh, Bình Phước, Cần Thơ, Thanh Hóa và Quảng Trị đã có lời giải đúng.

## Bài T4/489
*Cho đường tròn tâm $O$, đường kính $AB$. Trên đường tròn $(O)$ lấy điểm $C$ ($C$ khác với $A$ và $B$). Kẻ $CH$ vuông góc với đường kính $AB$ tại $H$. Lấy điểm $M$ nằm giữa $C$ và $H$, lấy điểm $N$ nằm giữa $B$ và $C$ sao cho $MN$ song song với $AB$. Qua $N$ kẻ đường thẳng vuông góc với $BC$, đường thẳng này cắt tia $AM$ tại $D$. Trên đường thẳng $DO$ lấy hai điểm $F$ và $K$ sao cho $O$ là trung điểm của đoạn thẳng $FK$. Các đường thẳng $AF$ và $AK$ theo thứ tự cắt đường tròn $(O)$ tại $P$ và $Q$. Chứng minh rằng ba điểm $D, P, Q$ thẳng hàng.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/493/figures/hinh-16-t4-489.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T4/489">
</figure>

**Lời giải.** Gọi $E$ là giao điểm thứ hai của $MA$ với đường tròn $(O)$. Ta có $\widehat{MNC} = \widehat{ABC}$ (đồng vị); $\widehat{ABC} = \widehat{AEC}$ (cùng chắn cung $\widehat{AC}$). Suy ra tứ giác $CMNE$ nội tiếp. Ta có

$$\widehat{MEN} = \widehat{MCN} = \widehat{CAB}. \qquad (1)$$

Hơn nữa, $\widehat{BED} = \widehat{BND} = 90^\circ$ nên tứ giác $BDEN$ nội tiếp, ta có $\widehat{DBN} = \widehat{NEM}$ $(2)$.

Từ $(1)$ và $(2)$ suy ra $\widehat{CBD} = \widehat{CAB}$, nên $BD$ tiếp xúc với $(O)$ tại $B$.

Nếu $F$ nằm trên đường tròn $(O)$ thì hiển nhiên $F \equiv P$ và $K \equiv Q$ nên $D, P, Q$ thẳng hàng.

Giả sử $F, K$ nằm trong đường tròn $(O)$ và $F$ nằm giữa $O, D$ (trường hợp $F, K$ ngoài $(O)$ hoàn toàn tương tự).

Do $OF = OK$ và $OA = OB$ nên $AKBF$ là hình bình hành. Suy ra $\widehat{FBQ} = \widehat{AQB} = 90^\circ \Rightarrow \widehat{ABQ} = \widehat{FBD}$ (cùng phụ với $\widehat{ABF}$) $(3)$.

Kẻ tiếp tuyến $DI$ của đường tròn $(O)$ ($I \in (O), I \neq B$). Theo tính chất hai tiếp tuyến cắt nhau,

$$\widehat{FDI} = \widehat{ODI} = \widehat{OBI} = \widehat{ABI} = \widehat{API} = \widehat{FPI}.$$

Suy ra tứ giác $IDPF$ nội tiếp, do đó $\widehat{FID} + \widehat{FPD} = 180^\circ$ $(4)$.

Lại có $I$ và $B$ đối xứng nhau qua $OD$, nên $\widehat{FID} = \widehat{FBD}$ $(5)$.

Do $\widehat{ABQ} = \widehat{APQ}$ và từ $(3), (4), (5)$ suy ra $\widehat{FPQ} + \widehat{FPD} = 180^\circ$, do đó $P, D, Q$ thẳng hàng. $\square$

*Nhận xét (Nguyễn Thanh Hồng):* Có hai bạn cho lời giải tốt là Đỗ Cao Bách Tùng (Thanh Hóa) và Vũ Phương Nam (TP. Hồ Chí Minh).

## Bài T5/489
*Giả sử đa thức $f(x) = x^3 + ax^2 + bx + c$ có ba nghiệm thực không âm. Tìm số thực $\alpha$ lớn nhất thỏa mãn: $f(x) \ge \alpha(x - a)^3, \forall x \ge 0$.*

**Lời giải.** Giả sử các nghiệm của $f(x)$ thỏa mãn $0 \le x_1 \le x_2 \le x_3$. Ta có $f(x) = (x - x_1)(x - x_2)(x - x_3)$ và $x_1 + x_2 + x_3 = -a \Rightarrow x - a = x + x_1 + x_2 + x_3 \ge 0 \ \forall x \ge 0$.

- **TH1.** Nếu $0 \le x \le x_1$: Áp dụng bất đẳng thức Cauchy cho ba số không âm, ta có
  $$-f(x) = (x_1 - x)(x_2 - x)(x_3 - x) \le \frac{1}{27}(x_1 + x_2 + x_3 - 3x)^3 \le \frac{1}{27}(x + x_1 + x_2 + x_3)^3 = \frac{1}{27}(x - a)^3 \Rightarrow f(x) \ge -\frac{1}{27}(x - a)^3.$$
  Dấu đẳng thức xảy ra khi và chỉ khi $x = 0; x_1 = x_2 = x_3$.
- **TH2.** Nếu $x_1 \le x \le x_2$: Ta có $f(x) = (x - x_1)(x - x_2)(x - x_3) \ge 0 \ge -\dfrac{1}{27}(x - a)^3$.
- **TH3.** Nếu $x_2 \le x \le x_3$: Áp dụng bất đẳng thức Cauchy cho ba số không âm, ta có
  $$-f(x) = (x - x_1)(x - x_2)(x_3 - x) \le \frac{1}{27}(x - x_1 - x_2 + x_3)^3 \le \frac{1}{27}(x + x_1 + x_2 + x_3)^3 = \frac{1}{27}(x - a)^3 \Rightarrow f(x) \ge -\frac{1}{27}(x - a)^3.$$
  Dấu đẳng thức xảy ra khi và chỉ khi $x_1 = x_2 = 0; x = \dfrac{x_3}{2}$.
- **TH4.** Nếu $x \ge x_3$: Ta có $f(x) = (x - x_1)(x - x_2)(x - x_3) \ge 0 \ge -\dfrac{1}{27}(x - a)^3$.

Như vậy trong mọi trường hợp ta đều có $f(x) \ge -\dfrac{1}{27}(x - a)^3 \ \forall x \ge 0$. Do đó số thực $\alpha$ thỏa mãn yêu cầu bài toán là $\alpha = -\dfrac{1}{27}$. $\square$

*Nhận xét (Nguyễn Anh Dũng):* Lời giải sử dụng định lí Viète cho phương trình bậc ba và BĐT Cauchy cho ba số không âm. Bạn Ngô Quốc Bảo (THCS Mỹ Hóa, TP. Bến Tre) có lời giải tốt.

## Bài T6/489
*Giải phương trình:*

$$(1 - \sqrt{2}\sin x)(\cos 2x + \sin 2x) = \frac{1}{2}.$$

**Lời giải.** *Nhận xét.* Nếu $1 + \sqrt{2}\sin x = 0 \Leftrightarrow \sin x = -\dfrac{1}{\sqrt{2}} \Rightarrow \cos x = \pm\dfrac{1}{\sqrt{2}} \Rightarrow \cos 2x = \cos^2 x - \sin^2 x = 0; \sin 2x = \mp 1 \Rightarrow (1 - \sqrt{2}\sin x)(\cos 2x + \sin 2x) = \mp 2 \neq \dfrac{1}{2}$.

Do đó PT của bài toán đang xét tương đương với:

$$(1 + \sqrt{2}\sin x)(1 - \sqrt{2}\sin x)(\cos 2x + \sin 2x) = \frac{1}{2}(1 + \sqrt{2}\sin x). \qquad (1)$$

Ta có

$$(1) \Leftrightarrow 2(1 - 2\sin^2 x)(\cos 2x + \sin 2x) = 1 + \sqrt{2}\sin x$$

$$\Leftrightarrow 2\cos 2x(\cos 2x + \sin 2x) = 1 + \sqrt{2}\sin x$$

$$\Leftrightarrow (2\cos^2 2x - 1) + 2\cos 2x\sin 2x = \sqrt{2}\sin x$$

$$\Leftrightarrow \cos 4x + \sin 4x = \sqrt{2}\sin x \Leftrightarrow \sin\left(4x + \frac{\pi}{4}\right) = \sin x$$

$$\Leftrightarrow \left[\begin{array}{l} 4x + \dfrac{\pi}{4} = x + 2k\pi \\[6pt] 4x + \dfrac{\pi}{4} = \pi - x + 2l\pi \end{array}\right. (k, l \in \mathbb{Z}) \Leftrightarrow \left[\begin{array}{l} x = -\dfrac{\pi}{12} + \dfrac{2k\pi}{3} \\[6pt] x = \dfrac{3\pi}{20} + \dfrac{2l\pi}{5} \end{array}\right. (k, l \in \mathbb{Z}).$$

*Chú ý:*
- $x = -\dfrac{\pi}{12} + \dfrac{2k\pi}{3}, \sin x \neq -\dfrac{1}{\sqrt{2}} \Leftrightarrow (k - 2) \not\vdots 3$.
- $x = \dfrac{3\pi}{20} + \dfrac{2l\pi}{5}, \sin x \neq -\dfrac{1}{\sqrt{2}} \Leftrightarrow (l - 4) \not\vdots 5$.

Như vậy nghiệm của PT của bài toán là:

$$\left[\begin{array}{l} x = -\dfrac{\pi}{12} + \dfrac{2k\pi}{3}, \quad k \in \mathbb{Z}, (k - 2) \not\vdots 3 \\[6pt] x = \dfrac{3\pi}{20} + \dfrac{2l\pi}{5}, \quad l \in \mathbb{Z}, (l - 4) \not\vdots 5. \end{array}\right. \quad \square$$

*Nhận xét (Nguyễn Minh Đức):* Phương trình lượng giác trên thuộc loại cơ bản và hay. Các bạn học sinh ở Hưng Yên, Quảng Bình, Thừa Thiên Huế và Vĩnh Long đã gửi lời giải đúng.

## Bài T7/489
*Cho hệ phương trình:*

$$\text{(I)} \quad \begin{cases} \dfrac{yz(y + z - x)}{x + y + z} = a \\[6pt] \dfrac{zx(z + x - y)}{x + y + z} = b \\[6pt] \dfrac{xy(x + y - z)}{x + y + z} = c \end{cases}$$

*với $a, b, c$ là các tham số dương.*
*a) Chứng minh rằng hệ luôn có nghiệm dương.*
*b) Giải hệ khi $a = 2, b = 5, c = 10$.*

**Lời giải.** Dễ thấy $\begin{cases} xyz \neq 0 \\ x + y + z \neq 0. \end{cases}$

Đặt $t = \dfrac{2xyz}{x + y + z} \Rightarrow \text{(I)}$ trở thành $\begin{cases} yz = t + a \\ zx = t + b \\ xy = t + c \end{cases} \quad (1)$

$$\Rightarrow \frac{2}{t} = \frac{1}{yz} + \frac{1}{zx} + \frac{1}{xy} = \frac{1}{t + a} + \frac{1}{t + b} + \frac{1}{t + c} \Rightarrow f(t) = \frac{t}{t + a} + \frac{t}{t + b} + \frac{t}{t + c} - 2 = 0.$$

Ta có: $f(0) = -2$, $\lim\limits_{t \to +\infty} f(t) = 1 \Rightarrow \exists \alpha \in (0; +\infty)$ sao cho $f(0)f(\alpha) < 0$.

Vì $f(t)$ là hàm đồng biến và liên tục trên khoảng $(0; +\infty)$ nên phương trình $f(t) = 0$ có một nghiệm dương. Từ $(1)$ suy ra:

$$(xyz)^2 = (t + a)(t + b)(t + c) > 0 \qquad (2)$$

$$\Rightarrow (x; y; z) = \left(\pm\sqrt{\frac{(t + b)(t + c)}{t + a}}; \pm\sqrt{\frac{(t + c)(t + a)}{t + b}}; \pm\sqrt{\frac{(t + a)(t + b)}{t + c}}\right). \qquad (3)$$

Từ $(1)$ và $(3)$ chứng tỏ hệ (I) luôn có một nghiệm dương.

b) Khi $a = 2, b = 5, c = 10$ thì PT $f(t) = 0$ trở thành:

$$\frac{t}{t + 2} + \frac{t}{t + 5} + \frac{t}{t + 10} - 2 = 0 \Leftrightarrow t^3 - 80t - 200 = 0 \Leftrightarrow (t - 10)(t^2 + 10t + 20) = 0$$

$$\Leftrightarrow \left[\begin{array}{ll} t = 10 & (\text{thỏa mãn } (2)) \\ t = -5 - \sqrt{5} & (\text{thỏa mãn } (2)) \\ t = -5 + \sqrt{5} & (\text{không thỏa mãn } (2)). \end{array}\right.$$

Kết hợp với $(1)$ và $(3)$ suy ra hệ đã cho có $4$ nghiệm $(x; y; z)$ là: $(5; 4; 3)$, $(-5; -4; -3)$, $(\sqrt{-10 + 5\sqrt{5}}; \sqrt{2 + 2\sqrt{5}}; -\sqrt{2 + \sqrt{5}})$, $(-\sqrt{-10 + 5\sqrt{5}}; -\sqrt{2 + 2\sqrt{5}}; \sqrt{2 + \sqrt{5}})$. $\square$

*Nhận xét (Trần Hữu Nam):* Bài toán sẽ dài nếu không khéo chọn hướng giải và biến đổi. Các bạn ở Vĩnh Phúc, Quảng Bình và Bến Tre đã có lời giải đúng.

## Bài T8/489
*Với $a, b, c$ là độ dài ba cạnh của tam giác, chứng minh rằng*

$$\frac{ab}{a^2 + b^2} + \frac{bc}{b^2 + c^2} + \frac{ca}{c^2 + a^2} \ge \frac{1}{2} + \frac{2r}{R},$$

*trong đó $R, r$ lần lượt là bán kính đường tròn ngoại tiếp và nội tiếp tam giác.*

**Lời giải.** Gọi $S$ là diện tích của tam giác đã cho. Sử dụng các công thức $R = \dfrac{abc}{4S}$; $r = \dfrac{2S}{a + b + c}$; $S = \dfrac{1}{4}\sqrt{(a + b + c)(a + b - c)(b + c - a)(c + a - b)}$, ta thấy bất đẳng thức (BĐT) cần chứng minh tương đương với

$$\frac{ab}{a^2 + b^2} + \frac{bc}{b^2 + c^2} + \frac{ca}{c^2 + a^2} \ge \frac{1}{2} + \frac{(a + b - c)(b + c - a)(c + a - b)}{abc}$$

$$\Leftrightarrow \frac{(a + b)^2}{a^2 + b^2} + \frac{(b + c)^2}{b^2 + c^2} + \frac{(c + a)^2}{c^2 + a^2} \ge 4 + \frac{2(a + b - c)(b + c - a)(c + a - b)}{abc}.$$

Áp dụng bất đẳng thức Schwarz, ta thấy:

$$\frac{(a + b)^2}{a^2 + b^2} + \frac{(b + c)^2}{b^2 + c^2} + \frac{(c + a)^2}{c^2 + a^2} \ge \frac{[(a + b) + (b + c) + (c + a)]^2}{(a^2 + b^2) + (b^2 + c^2) + (c^2 + a^2)} = \frac{2(a + b + c)^2}{a^2 + b^2 + c^2}.$$

Ta đi chứng minh BĐT

$$\frac{(a + b + c)^2}{a^2 + b^2 + c^2} \ge 2 + \frac{(a + b - c)(b + c - a)(c + a - b)}{abc},$$

hay

$$(a + b + c)^2 \ge \frac{(a^2 + b^2 + c^2)}{abc}\big[2abc + (a + b - c)(b + c - a)(c + a - b)\big] \qquad (*)$$

Không mất tính tổng quát, giả sử rằng $c \le b \le a$. Sử dụng BĐT Cauchy, ta có

$$\text{VP}(*) \le \frac{1}{4}\left[\frac{a^2 + b^2 + c^2}{b} + \frac{2abc + (a + b - c)(b + c - a)(c + a - b)}{ca}\right]^2.$$

Ta còn phải chứng minh

$$2(a + b + c) \ge \frac{a^2 + b^2 + c^2}{b} + \frac{2abc + (a + b - c)(b + c - a)(c + a - b)}{ca}$$

$$\Leftrightarrow 2(a + b + c)abc - (a^2 + b^2 + c^2)ac - b\big[2abc + (a + b - c)(b + c - a)(c + a - b)\big] \ge 0$$

$$\Leftrightarrow a^3b - a^3c - b^3a - b^3c + c^3b - c^3a + a^2bc + ab^2c + abc^2 - a^2b^2 - b^2c^2 + b^4 \ge 0$$

$$\Leftrightarrow (a - b)c^2b - (a - b)c^3 + (a - b)b^2c - (a - b)ca^2 - (a - b)b^3 + (a - b)a^2b \ge 0$$

$$\Leftrightarrow (a - b)\big[c^2(b - c) - b^2(b - c) + a^2(b - c)\big] \ge 0 \Leftrightarrow (a - b)(b - c)(a^2 - b^2 + c^2) \ge 0.$$

BĐT này luôn đúng (vì $c \le b \le a$), do đó BĐT $(*)$ đúng, ta có điều cần chứng minh. Dễ kiểm tra đẳng thức xảy ra khi và chỉ khi $\triangle ABC$ đều. $\square$

*Nhận xét (Hồ Quang Vinh):* Số bài gửi về Tòa soạn không nhiều; các bạn ở Hà Nội, Vĩnh Phúc, Hưng Yên, Quảng Bình, Phú Yên và Bến Tre đã có lời giải tốt.

## Bài T9/489
*Cho biểu thức $P = \sqrt[60]{3}\cdot\sqrt[120]{4}\dots\sqrt[n^3 - n]{n - 1}$ với $n$ là số tự nhiên, $n \ge 4$. Chứng minh rằng $\sqrt[24n^2 + 24n]{3^{n^2 + n - 12}} \le P < \sqrt[8]{3}$.*

**Lời giải.**

- Do $n \ge 4$ nên $\sqrt[n^3 - n]{n - 1} \ge \sqrt[n^3 - n]{3} = 3^{\frac{1}{(n - 1)n(n + 1)}}$. Suy ra $P \ge 3^{\frac{1}{3\cdot 4\cdot 5}}\cdot 3^{\frac{1}{4\cdot 5\cdot 6}}\dots 3^{\frac{1}{(n - 1)n(n + 1)}} = 3^Q$, với
  $$Q = \frac{1}{3\cdot 4\cdot 5} + \frac{1}{4\cdot 5\cdot 6} + \dots + \frac{1}{(n - 1)n(n + 1)} = \frac{1}{2}\left(\frac{5 - 3}{3\cdot 4\cdot 5} + \frac{6 - 4}{4\cdot 5\cdot 6} + \dots + \frac{(n + 1) - (n - 1)}{(n - 1)n(n + 1)}\right)$$
  $$= \frac{1}{2}\left(\frac{1}{3\cdot 4} - \frac{1}{4\cdot 5} + \frac{1}{4\cdot 5} - \frac{1}{5\cdot 6} + \dots + \frac{1}{(n - 1)n} - \frac{1}{n(n + 1)}\right) = \frac{1}{2}\left(\frac{1}{3\cdot 4} - \frac{1}{n(n + 1)}\right) = \frac{n^2 + n - 12}{24n^2 + 24n}.$$
  Suy ra $P \ge 3^Q = 3^{\frac{n^2 + n - 12}{24n^2 + 24n}} = \sqrt[24n^2 + 24n]{3^{n^2 + n - 12}}$.
- Ta có: $\ln P = \ln\left(\sqrt[60]{3}\cdot\sqrt[120]{4}\dots\sqrt[n^3 - n]{n - 1}\right) = \dfrac{1}{3\cdot 4\cdot 5}\ln 3 + \dfrac{1}{4\cdot 5\cdot 6}\ln 4 + \dots + \dfrac{1}{(n - 1)n(n + 1)}\ln(n - 1)$.

Xét hàm số $y = \ln(x - 1) - \dfrac{x - 1}{2}$ với $x \ge 4$. Ta có $y' = \dfrac{1}{x - 1} - \dfrac{1}{2} = \dfrac{3 - x}{2(x - 1)} < 0$.

Suy ra hàm số $y = \ln(x - 1) - \dfrac{x - 1}{2}$ nghịch biến trên nửa khoảng $[4; +\infty)$. Do đó

$$\ln(x - 1) - \frac{x - 1}{2} \le \ln 3 - \frac{3}{2} < 0 \Rightarrow \ln(x - 1) < \frac{x - 1}{2} \qquad (1) \text{ với } x \ge 4.$$

Áp dụng BĐT $(1)$ ta có

$$\frac{1}{(n - 1)n(n + 1)}\ln(n - 1) < \frac{1}{(n - 1)n(n + 1)}\cdot\frac{n - 1}{2} \Leftrightarrow \frac{1}{(n - 1)n(n + 1)}\ln(n - 1) < \frac{1}{2n(n + 1)}. \qquad (2)$$

Áp dụng BĐT $(2)$ ta có

$$\ln P = \frac{1}{3\cdot 4\cdot 5}\ln 3 + \frac{1}{4\cdot 5\cdot 6}\ln 4 + \dots + \frac{1}{(n - 1)n(n + 1)}\ln(n - 1) < \frac{1}{2}\left(\frac{1}{4\cdot 5} + \frac{1}{5\cdot 6} + \dots + \frac{1}{n(n + 1)}\right).$$

Mặt khác ta có

$$\frac{1}{2}\left(\frac{1}{4\cdot 5} + \frac{1}{5\cdot 6} + \dots + \frac{1}{n(n + 1)}\right) = \frac{1}{2}\left(\frac{5 - 4}{4\cdot 5} + \frac{6 - 5}{5\cdot 6} + \dots + \frac{n + 1 - n}{n(n + 1)}\right)$$

$$= \frac{1}{2}\left(\frac{1}{4} - \frac{1}{5} + \frac{1}{5} - \frac{1}{6} + \dots + \frac{1}{n} - \frac{1}{n + 1}\right) = \frac{1}{2}\left(\frac{1}{4} - \frac{1}{n + 1}\right) < \frac{1}{2}\cdot\frac{1}{4} = \frac{1}{8}.$$

Suy ra: $\ln P < \dfrac{1}{8} \Rightarrow P < e^{\frac{1}{8}} = \sqrt[8]{e} < \sqrt[8]{3}$. $\square$

*Nhận xét (Như Hoàng):* Có thể chứng minh $P < \sqrt[8]{3}$ bằng cách quy nạp theo $n$. Các bạn ở Vĩnh Phúc, Hà Nội, Bến Tre và Quảng Bình đã có lời giải đúng.

## Bài T10/489
*Tìm số tự nhiên $n$ sao cho $4^m + 2^n + 29$ không thể là số chính phương với mọi số tự nhiên $m$.*

**Lời giải.** (Theo lời giải của đa số các bạn, sử dụng phương pháp liệt kê).

Nhận xét rằng số chính phương $a^2$ khi chia cho $8$ chỉ nhận số dư là $0, 1$ hoặc $4$ và khi chia cho $3$ chỉ có thể nhận số dư là $0$ hoặc $1$.

Xét $A(m, n) = 4^m + 2^n + 29$.

- Với $n = 0$ thì $A(m, 0) = 30 + 4^m$. Khi $m = 0$ thì $A(0, 0) = 31$ không là số chính phương. Khi $m = 1$ thì $A(1, 0) = 34$ không là số chính phương. Khi $m \ge 2$ thì $A(m, 0) \equiv 6 \pmod 8$ nên $A(m, 0)$ không là số chính phương.
- Với $n = 2$ thì $A(2, 2) = 49$ là số chính phương.
- Với $n = 1$ thì $A(m, 1) = 31 + 4^m$. Khi $m = 0$ thì $A(0, 1) = 32$ không là số chính phương. Khi $m = 1$ thì $A(1, 1) = 35$ không là số chính phương. Khi $m \ge 2$ thì $A(m, 1) \equiv 7 \pmod 8$ nên $A(m, 1)$ không là số chính phương.
- Với $n \ge 3$ thì $2^n$ chia hết cho $8$.
  + Khi $m = 0$ thì $A(0, n) \equiv 6 \pmod 8$ nên $A(0, n)$ không là số chính phương.
  + Khi $m \ge 2$ thì $4^m$ chia hết cho $8$ nên $A(m, n) \equiv 5 \pmod 8$ nên $A(m, n)$ không là số chính phương.
  + Khi $m = 1$ thì $A(1, n) = 33 + 2^n$. Khi đó $A(1, n)$ là số chính phương khi và chỉ khi $n = 4$ hoặc $n = 8$. Thật vậy, nếu $A(1, n) = 33 + 2^n = a^2$ là số chính phương thì $a^2 \equiv 0 \pmod 3$ hoặc $a^2 \equiv 1 \pmod 3$ nên $n$ chẵn. Đặt $n = 2k$ thì $33 = (a - 2^k)(a + 2^k)$ nên
    $$\begin{cases} a - 2^k = 1 \\ a + 2^k = 33 \end{cases} \quad \text{hoặc} \quad \begin{cases} a - 2^k = 3 \\ a + 2^k = 11. \end{cases}$$
    Giải hệ trên ta thu được $k = 4$ và $k = 2$, tức $n = 8$ và $n = 4$.

*Kết luận.* Với mọi $n \notin \{2, 4, 8\}$ thì các số $A(m, n)$ không thể là số chính phương với mọi $m \in \mathbb{N}$.

*Nhận xét (Nguyễn Văn Mậu):* Nhiều bạn ở Bến Tre, Đà Nẵng, Hưng Yên, Nghệ An, Phú Yên, Thanh Hóa và Vĩnh Phúc đã gửi lời giải đúng.

## Bài T11/489
*Cho dãy số $(a_n)$ xác định như sau: $a_1 = \dfrac{1}{2}; a_{n+1} = \dfrac{(a_n - 1)^2}{2 - a_n}$ với mọi $n = 1, 2, \dots$.*
*a) Hãy tìm giới hạn của dãy $(a_n)$ khi $n$ dần tới dương vô cực.*
*b) Chứng minh rằng $\dfrac{a_1 + a_2 + \dots + a_n}{n} \ge 1 - \dfrac{\sqrt{2}}{2}$ với mọi $n = 1, 2, \dots$.*

**Lời giải.**

a) Trước tiên ta dễ dàng nhận xét thấy $a_n \in [0, 1]$ bằng quy nạp, vì nếu $a_n \in [0, 1]$ thì $a_{n+1} = \dfrac{(a_n - 1)^2}{2 - a_n} \ge 0$ và $a_{n+1} = \dfrac{(a_n - 1)^2}{2 - a_n} \le \dfrac{1}{2 - 1} = 1$.

Với $a_n \in [0, 1]$ ta có:

$$\left|a_{n+1} - \frac{2 - \sqrt{2}}{2}\right| = \left|\frac{(a_n - 1)^2}{2 - a_n} - \frac{2 - \sqrt{2}}{2}\right| = \left|\frac{2a_n^2 - (2 + \sqrt{2})a_n + (2\sqrt{2} - 2)}{2(2 - a_n)}\right|$$

$$= \left|\frac{1}{2 - a_n}\left(a_n - \frac{2 - \sqrt{2}}{2}\right)(a_n - \sqrt{2})\right| = \left|\frac{\sqrt{2} - a_n}{2 - a_n}\right|\cdot\left|a_n - \frac{2 - \sqrt{2}}{2}\right| < \frac{1}{\sqrt{2}}\left|a_n - \frac{2 - \sqrt{2}}{2}\right|.$$

Từ đó suy ra

$$\left|a_{n+1} - \frac{2 - \sqrt{2}}{2}\right| < \left(\frac{1}{\sqrt{2}}\right)^n\left|a_1 - \frac{2 - \sqrt{2}}{2}\right| = \left(\frac{1}{\sqrt{2}}\right)^n\cdot\frac{\sqrt{2} - 1}{2}.$$

Do đó $\lim a_n = \dfrac{2 - \sqrt{2}}{2} = 1 - \dfrac{\sqrt{2}}{2}$.

b) Đặt $f(x) = \dfrac{(x - 1)^2}{2 - x}$ với $x \in [0; 1]$. Ta có $f(x)$ là hàm liên tục và $f'(x) = \dfrac{(x - 1)(3 - x)}{(2 - x)^2} \le 0, \forall x \in [0, 1]$. Từ đó suy dễ dàng $0 \le a_n \le a_1 = f(0) = \dfrac{1}{2}$. Từ $a_{n+1} = \dfrac{(a_n - 1)^2}{2 - a_n}$ ta có $\dfrac{1}{a_n + a_{n+1}} - 1 = 1 - a_n$ và do đó

$$n - \sum_{k=1}^n a_k = \sum_{k=1}^n (1 - a_k) = \sum_{k=1}^n \frac{1}{a_k + a_{k+1}} - n \ge \frac{n^2}{\sum\limits_{k=1}^n (a_k + a_{k+1})} - n = \frac{n^2}{a_{n+1} - a_1 + 2\sum\limits_{k=1}^n a_k} - n \ge \frac{n^2}{2\sum\limits_{k=1}^n a_k} - n \quad (\text{vì } a_1 \ge a_{n+1}).$$

Đặt $x = \sum\limits_{k=1}^n a_k$ ta có $n - x \ge \dfrac{n^2}{2x} - n$. Biến đổi tương đương ta có

$$2x^2 - 4nx + n^2 \le 0 \Rightarrow n\left(1 + \frac{\sqrt{2}}{2}\right) \ge x \ge n\left(1 - \frac{\sqrt{2}}{2}\right)$$

và do đó $\dfrac{\sum\limits_{k=1}^n a_k}{n} \ge 1 - \dfrac{\sqrt{2}}{2}$.

*Lưu ý:* Một số bạn sử dụng phương pháp khác giải bài toán này: chứng minh quy nạp $a_1 \ge a_3 \ge \dots \ge a_{2n+1} \ge 1 - \dfrac{\sqrt{2}}{2}$ và $a_2 \le a_4 \le \dots \le a_{2n} \le 1 - \dfrac{\sqrt{2}}{2}$, và kiểm tra $a_{2k-1} + a_{2k} = \dfrac{1}{2 - a_{2k-1}} \ge \dfrac{1}{2 - \left(1 - \frac{\sqrt{2}}{2}\right)} = 2\left(1 - \dfrac{\sqrt{2}}{2}\right)$, xét hai trường hợp $n$ chẵn và $n$ lẻ ta có điều phải chứng minh. $\square$

*Nhận xét (Vũ Đình Hòa):* Có ít bạn giải được bài toán này; các bạn ở Vĩnh Phúc, Quảng Bình, Nam Định, Khánh Hòa, Bến Tre và Hà Nội đã gửi lời giải đúng.

## Bài T12/489
*Cho tam giác $ABC$ nội tiếp đường tròn $(O)$. Điểm $P$ chạy trên $(O)$ và khác $A, B, C$. $M, N$ theo thứ tự nằm trên $PB, PC$ sao cho tứ giác $AMPN$ là hình bình hành.*
*a) Chứng minh rằng tồn tại một điểm cố định cách đều hai điểm $M$ và $N$.*
*b) Chứng minh rằng đường thẳng Euler của tam giác $AMN$ luôn đi qua một điểm cố định.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/493/figures/hinh-17-t12-489-a.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T12/489 câu a">
  <figcaption>Hình vẽ câu a) Bài T12/489</figcaption>
</figure>

**Lời giải.**

a) Gọi $D$ là giao điểm của $AP$ và $MN$; $(O_1)$ là ảnh của $(O)$ qua phép vị tự $V_A^{\frac{1}{2}}$; $E$ là giao điểm thứ hai của $(O_1)$ và trung trực của $MN$. Vì $P$ thuộc $(O)$ và $AM \parallel PC$ nên

$$(AM, AP) \equiv (PC, PA) \equiv (BC, BA) \equiv -(BA, BC) \pmod{\pi};$$

$$(PA, PM) \equiv (PA, PB) \equiv (CA, CB) \equiv -(CB, CA) \pmod{\pi}.$$

Do đó tam giác $MAP$ đồng dạng ngược hướng với tam giác $ABC$. Từ đó, chú ý rằng $D$ là trung điểm chung của $AP$ và $MN$, suy ra tam giác $AMN$ có hình dạng và hướng không đổi. Kết hợp với $DE \perp MN$, suy ra tồn tại số $\alpha$ sao cho $(DE, DA) \equiv \alpha \pmod{\pi}$. Từ đó, chú ý rằng $D$ thuộc $(O_1)$, suy ra

$$(\overrightarrow{O_1E}, \overrightarrow{O_1A}) \equiv 2(DE, DA) \equiv 2\alpha \pmod{\pi}.$$

Điều đó có nghĩa là $E$ cố định. Nói cách khác $M$ và $N$ luôn cách đều một điểm cố định, điểm $E$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/493/figures/hinh-18-t12-489-b.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T12/489 câu b">
  <figcaption>Hình vẽ câu b) Bài T12/489</figcaption>
</figure>

b) Gọi $G$ là trọng tâm của tam giác $AMN$; $(O_2)$ là ảnh của $(O)$ qua phép vị tự $V_A^{\frac{1}{3}}$; $S$ là tâm đường tròn ngoại tiếp tam giác $AMN$; $F$ là giao điểm thứ hai của $(O_2)$ và $GS$ của tam giác $AMN$.

Tương tự như phần a, tồn tại số $\beta$ sao cho $(GS, GA) \equiv \beta \pmod{\pi}$. Từ đó, chú ý rằng $G$ thuộc $(O_2)$, suy ra

$$(\overrightarrow{O_2F}, \overrightarrow{O_2A}) \equiv 2(GF, GA) \equiv 2(GS, GA) \equiv 2\beta \pmod{\pi}.$$

Điều đó có nghĩa là $F$ cố định. Nói cách khác đường thẳng Euler của tam giác $AMN$ luôn đi qua một điểm cố định, điểm $F$. $\square$

*Nhận xét (Nguyễn Minh Hà):* Chỉ có 4 bạn gửi lời giải (Lào Cai, Đà Nẵng, Lâm Đồng, Bắc Ninh) nhưng lời giải chưa đẹp do thiếu kiến thức về phép biến hình và góc định hướng.

## Bài L1/489
*Trên mặt nước có hai nguồn sóng $A, B$ cách nhau $28\,\text{cm}$ dao động đồng pha với tần số $50\,\text{Hz}$. Tốc độ truyền sóng trên mặt nước là $3\,\text{m/s}$. Trên mặt nước xét đường tròn tâm $A$, bán kính $AB$. Điểm $M$ trên đường tròn dao động với biên độ cực đại cách đường thẳng qua $A, B$ một đoạn bằng bao nhiêu?*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/493/figures/hinh-19-l1-489.svg' | relative_url }}" alt="Hình vẽ lời giải Bài L1/489">
</figure>

**Lời giải.** $\lambda = \dfrac{v}{f} = 6\,\text{cm}$; $AB = 4\lambda + 4$ chứng tỏ: $M$ thuộc cực đại thứ tư, suy ra $MA - MB = AB - MB = 4\lambda \Rightarrow MB = 4\,\text{cm}$.

Do đó $\triangle AMB$ cân tại $A$. $\Rightarrow MC = \dfrac{MB}{2}$.

$\triangle HMB \sim \triangle CAB$ (g.g) $\Rightarrow \dfrac{MB}{AB} = \dfrac{MH}{AC} \Rightarrow MH = \dfrac{MB}{AB}\sqrt{AB^2 - \dfrac{MB^2}{4}} \approx 3,99\,\text{cm}$. $\square$

*Nhận xét (Đinh Thị Thái Quỳnh):* Một số bạn ở THPT chuyên Quốc học Huế có hướng giải đúng nhưng chưa đưa ra kết luận cuối cùng.

## Bài L2/489
*Mạch điện gồm tải $Z_2$ nối với điện trở $R$ rồi nối vào nguồn điện xoay chiều có điện áp hiệu dụng $U_1$. Khi đó, điện áp hiệu dụng và hệ số công suất trên tải là $U_2$ và $\cos\varphi_2 = 0,6$; điện áp hai đầu $R$ là $\Delta U = \dfrac{U_2}{4}$; hệ số công suất toàn mạch là $\cos\varphi_1 = 0,8$. Bằng cách điều chỉnh tải $Z_2$ và điện áp nguồn, người ta làm cho công suất tiêu thụ trên $R$ giảm $100$ lần còn công suất tiêu thụ $P_2$ và $\cos\varphi_2$ trên tải không đổi. Khi đó, điện áp đầu nguồn phải tăng bao nhiêu lần?*

**Lời giải.** Ban đầu: $\overrightarrow{U_1} = \overrightarrow{\Delta U} + \overrightarrow{U_2}$

$$\Rightarrow U_1\cos\varphi_1 = \Delta U + U_2\cos\varphi_2 = \frac{1}{4}U_2 + U_2\cos\varphi_2 \Rightarrow U_1 = \frac{U_2}{\cos\varphi_1}(0,25 + \cos\varphi_2) = \frac{17}{16}U_2.$$

Công suất trên $R$ giảm $100$ lần, $\Delta P' = \dfrac{\Delta P}{100} \Rightarrow I' = \dfrac{I}{10} \Rightarrow \Delta U' = \dfrac{\Delta U}{10} = \dfrac{U_2}{40}$.

Lại có: $P_2 = U_2 I\cos\varphi_2 = U_2' I'\cos\varphi_2 \Rightarrow U_2' = 10 U_2$.

Mặt khác: $\overrightarrow{U_1'} = \overrightarrow{\Delta U'} + \overrightarrow{U_2'} \Rightarrow -\cos\varphi_2 = \dfrac{U_2'^2 + \Delta U'^2 - U_1'^2}{2U_2'\Delta U'}$

$$\Rightarrow U_1' = U_2\sqrt{10^2 + \frac{1}{40^2} + 2\cdot 0,6\cdot 10\cdot\frac{1}{40}} \approx 10,015 U_2$$

$$\Rightarrow \frac{U_1'}{U_1} = \frac{10,015 U_2}{1,0625 U_2} \approx 9,426 \text{ (lần)}. \quad \square$$

*Nhận xét (Nguyễn Xuân Quang):* Rất tiếc không có bạn nào gửi lời giải cho bài Vật lý này.
