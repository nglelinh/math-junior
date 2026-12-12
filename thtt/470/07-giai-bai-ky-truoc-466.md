---
layout: thtt_article
title: "Giải bài kì trước (Các bài của Số 466 & L1/465 – L2/465)"
slug: 07-giai-bai-ky-truoc-466
section: "Giải bài kì trước"
author: "Nhiều tác giả"
issue: 470
month: "08"
year: 2016
magazine_pages: "18–26"
pages: [20, 21, 22, 23, 24, 25, 26, 27, 28]
lang: vi
permalink: /thtt/470/07-giai-bai-ky-truoc-466/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/470/photos/header-giai-bai-ky-truoc.webp' | relative_url }}" alt="Chuyên mục Giải bài kì trước">
</figure>

## Bài T1/466
Cho $x, y, z$ là các số nguyên với $x \ne y$ và thỏa mãn $\dfrac{x}{y} = \dfrac{x^2 + z^2}{y^2 + z^2}$. Chứng minh rằng $x^2 + y^2 + z^2$ không thể là một số nguyên tố.

**Lời giải.** Ta có $y \ne 0$ và $x(y^2 + z^2) = y(x^2 + z^2)$, suy ra $(x - y)(z^2 - xy) = 0$.

Do $x \ne y$ nên $z^2 - xy = 0$, hay là $z^2 = xy$ $(*)$.

- Nếu $z = 0$ thì từ $(*)$ có $x = 0$, lúc đó $x^2 + y^2 + z^2 = y^2$ không là số nguyên tố.
- Nếu $z \ne 0$ thì từ $(*)$ thấy $x, y$ có cùng dấu, do đó chỉ cần xét các số nguyên dương $x, y, z$. Từ $(*)$ có

$$x^2 + y^2 + z^2 = x^2 + y^2 + 2xy - z^2 = (x + y)^2 - z^2 = (x + y + z)(x + y - z).$$

Vì $x, y, z$ đều là số nguyên dương thì $x + y + z > 0$ và $x^2 + y^2 + z^2 > 0$ nên $x + y - z > 0$. Do $x \ne y$ thì $z^2 = xy > 1$ nên $z > 1$ và $z^2 > z$. Dễ thấy $x^2 \ge x$ và $y^2 \ge y$ nên $x^2 + y^2 + z^2 > x + y + z > x + y - z > 0$, do đó $x + y - z > 1$, suy ra $x + y + z$ và $x + y - z$ đều là ước số dương khác $1$ của $x^2 + y^2 + z^2$, tức là $x^2 + y^2 + z^2$ không là số nguyên tố. $\square$

*Nhận xét.* Rất tiếc là nhiều bạn tìm được hệ thức $(*)$, nhưng tiếp đó không lập luận chặt chẽ.

**Việt Hải**

---

## Bài T2/466
Cho tam giác $ABC$ có $AB < AC$, $AD$ là đường phân giác. $E, F$ là các điểm lần lượt nằm trên các cạnh $AB, AC$ sao cho $BE = CF$. $G, H$ lần lượt là trung điểm của các đoạn thẳng $BF, CE$. Chứng minh rằng $GH \perp AD$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/470/figures/giai-t2-466.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T2/466">
</figure>

**Lời giải.** Trước hết ta nhắc lại một bổ đề quen thuộc: Trong tam giác, đoạn thẳng nối trung điểm của hai cạnh, song song với cạnh còn lại và có độ dài bằng nửa cạnh ấy (bạn đọc tự chứng minh).

Gọi $M$ là trung điểm của $EF$, áp dụng bổ đề trong tam giác $FEB$ ta có $MG \parallel EB$ và $MG = \dfrac{1}{2}EB$ $(1)$. Tương tự, trong tam giác $ECF$ ta có $MH \parallel FC$ và $MH = \dfrac{1}{2}FC$ $(2)$. Từ $(1)$ và $(2)$, kết hợp với $BE = CF$ suy ra $MG = MH$, nên tam giác $MGH$ cân tại $M$ và $\widehat{MGH} = \widehat{MHG}$ $(3)$. Gọi $I$ và $K$ thứ tự là giao điểm của đường thẳng $GH$ với các cạnh $AB, AC$. Vì $MG \parallel AI$ nên $\widehat{MGH} = \widehat{AIK}$, $MH \parallel AK$ nên $\widehat{MHG} = \widehat{AKI}$ (đồng vị), kết hợp với $(3)$ ta có $\widehat{AIK} = \widehat{AKI}$, suy ra tam giác $AIK$ cân tại $A$. Mà $AD$ là tia phân giác của góc $A$ nên nó cũng là đường cao, suy ra $AD \perp IK$ hay $GH \perp AD$ (đpcm). $\square$

*Nhận xét.* 1) Bài toán tương đối dễ, tất cả các bạn gửi bài đều có lời giải đúng. Một số bạn lấy trung điểm $N$ của $BC$ cũng cho lời giải tương tự. 2) Tòa soạn tuyên dương các bạn có lời giải tốt đến từ Vĩnh Phúc, Hà Nội, Hà Tĩnh, Kon Tum và Quảng Ngãi.

**Nguyễn Xuân Bình**

---

## Bài T3/466
Cho các số nguyên dương $a, b, c$ phân biệt thỏa mãn $ab + bc + ca \ge 674$. Tìm giá trị nhỏ nhất của biểu thức

$$P = \frac{a^3 + b^3 + c^3}{3} - abc.$$

**Lời giải.** Không mất tổng quát có thể giả sử $a > b > c$. Ta có

$$P = \frac{a^3 + b^3 + c^3 - 3abc}{3} = \frac{1}{3}(a + b + c)(a^2 + b^2 + c^2 - ab - bc - ca). \tag{*}$$

Vì $a, b, c$ là các số nguyên dương phân biệt, cho nên $a - b \ge 1,\; b - c \ge 1,\; a - c \ge 2$.

Từ đó, ta có

$$a^2 + b^2 + c^2 - ab - bc - ca = \frac{1}{2}\left[(a - b)^2 + (b - c)^2 + (c - a)^2\right] \ge \frac{1}{2}(1 + 1 + 4) = 3.$$

Mặt khác, từ giả thiết ban đầu ta có

$$(a + b + c)^2 = (a^2 + b^2 + c^2 - ab - bc - ca) + 3(ab + bc + ca) \ge 3 + 3 \cdot 674 = 45^2.$$

Từ $(*)$ suy ra

$$P = \frac{1}{3}(a + b + c)(a^2 + b^2 + c^2 - ab - bc - ca) \ge \frac{1}{3} \cdot 45 \cdot 3 = 45.$$

Đẳng thức đạt được chỉ khi ta có đồng thời $ab + bc + ca = 674,\; a = c + 2,\; b = c + 1$.

Giải ra, dễ dàng ta có $a = 16,\; b = 15,\; c = 14$. Kiểm tra lại, nhận được $P = 45$. Vậy giá trị nhỏ nhất của $P$ là $45$. $\square$

*Nhận xét.* Bài toán này ít bạn gửi lời giải; chỉ có hai bạn (THCS Nhữ Bá Sỹ, Hoằng Hóa, Thanh Hóa) có lời giải đúng.

**Vũ Đình Hòa**

---

## Bài T4/466
Cho tam giác $ABC$ nhọn có đường cao $AH$. Kẻ $HE$ vuông góc với $AB$, $HF$ vuông góc với $AC$ ($E \in AB,\; F \in AC$). Gọi $K$ là giao điểm của $HE$ và $BF$, $G$ là giao điểm của $HF$ và $CE$. Lấy các điểm $M, N$ lần lượt thuộc đoạn thẳng $HB, HC$ sao cho tứ giác $EMHG$ và $FNHK$ nội tiếp. Chứng minh rằng $KN = GM$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/470/figures/giai-t4-466.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T4/466">
</figure>

**Lời giải.** Dễ thấy tứ giác $AEHF$ nội tiếp, nên ta thấy $\widehat{AFE} = \widehat{AHE}$, mà $\widehat{AHE} = \widehat{ABC} \Rightarrow \widehat{AFE} = \widehat{ABC} \Rightarrow$ tứ giác $BEFC$ nội tiếp.

Vậy $\widehat{EBF} = \widehat{ECF} \Rightarrow \widehat{EKF} = \widehat{EBK} + \widehat{BEK} = \widehat{FCG} + \widehat{CFG} = \widehat{EGF}$.

Do đó $EKGF$ là tứ giác nội tiếp $\Rightarrow \widehat{GKF} = \widehat{GEF} = \widehat{CBF}$.

Suy ra $KG \parallel BC$. Lại có các tứ giác $EMHG, FNHK$ nội tiếp, ta có $\widehat{GMH} = \widehat{GEH} = \widehat{KFH} = \widehat{KNH}$. Kết hợp với $KG \parallel MN$ ta có

$$\widehat{NKG} = \widehat{KNM} = \widehat{GMN} = \widehat{MGK}.$$

Từ đó suy ra $KN = MG$. $\square$

*Nhận xét.* 1) Sử dụng tính chất $\widehat{GMN} = \widehat{GFB}$ suy ra $BFGM$ nội tiếp, kết hợp với $EFGK$ nội tiếp ta có $HG \cdot HF = HK \cdot HE = HM \cdot HB \Rightarrow BEKM$ nội tiếp $\Rightarrow KM \perp BC$. Tương tự, $GN \perp BC$, ta suy ra $KGNM$ là hình chữ nhật. 2) Có 3 bạn (Phú Thọ, Quảng Ngãi) cho lời giải tốt.

**Nguyễn Thanh Hồng**

---

## Bài T5/466
Giải hệ phương trình:

$$\begin{cases} x^5 + y^3 = 2z \\ y^5 + z^3 = 2x \\ z^5 + x^3 = 2y. \end{cases}$$

**Lời giải.** Hệ phương trình xác định với mọi $x, y, z \in \mathbb{R}$.

*Cách 1.* Nhận thấy hệ phương trình có tính hoán vị vòng quanh đối với $x, y, z$, nên không giảm tổng quát giả sử $x = \max(x, y, z)$. Tức là $x \ge y$ và $x \ge z$.

Do đó $y^5 + z^3 = 2x \ge 2y = z^5 + x^3$, suy ra

$$y^5 - z^5 \ge x^3 - z^3 \ge 0 \text{ (vì } x^3 \ge z^3\text{)} \Rightarrow y^5 \ge z^5 \Leftrightarrow y \ge z. \tag{1}$$

Lại có $x^5 + y^3 = 2z \le 2x = y^5 + z^3$, suy ra

$$x^5 - y^5 \le z^3 - y^3 \le 0 \text{ (vì do (1) nên } z^3 \le y^3\text{)} \Rightarrow x^5 \le y^5 \Leftrightarrow x \le y.$$

Theo giả sử $x \ge y$, do đó $x = y$ $(2)$. Từ $(1)$ và $(2)$ suy ra $z^5 + y^3 = z^5 + x^3 = 2y \ge 2z = x^5 + y^3 \Rightarrow z^5 \ge x^5 \Leftrightarrow z \ge x$.

Theo giả sử $x \ge z$, do đó $x = z$ $(3)$.

Từ $(2)$ và $(3)$ ta có $x = y = z$.

Hệ phương trình đã cho trở thành

$$\begin{cases} x = y = z \\ x^5 + x^3 = 2x. \end{cases} \tag{4}$$

Ta có $(4) \Leftrightarrow x(x - 1)(x + 1)(x^2 + 2) = 0 \Leftrightarrow \left[\begin{array}{l} x = 0 \\ x = 1 \\ x = -1 \end{array}\right.$ (do $x^2 + 2 > 0,\; \forall x \in \mathbb{R}$).

Vậy hệ đã cho có ba nghiệm $(x; y; z)$ là $(0; 0; 0),\; (1; 1; 1)$ và $(-1; -1; -1)$.

*Cách 2.*

- Nếu trong ba số $x, y, z$ không có hai số nào bằng nhau. Không giảm tổng quát, giả sử $x = \max(x, y, z)$.
  - *Trường hợp 1:* $x > y > z$. Khi đó, trừ theo vế hai phương trình đầu của hệ, ta có $0 < x^5 - y^5 + y^3 - z^3 = 2(z - x) < 0$ (vô lí).
  - *Trường hợp 2:* $x > z > y$. Khi đó, trừ theo vế hai phương trình sau của hệ, ta có $0 < z^5 - y^5 + x^3 - z^3 = 2(y - x) < 0$ (vô lí).
  Vậy không thể xảy ra trường hợp $x \ne y,\; y \ne z,\; z \ne x$.
- Nếu hai trong ba số $x, y, z$ bằng nhau. Giả sử $x = y$, khi đó trừ theo vế của hai phương trình đầu của hệ dẫn đến $x^3 - z^3 = 2(z - x) \Leftrightarrow (x - z)(x^2 + xz + z^2 + 2) = 0 \Leftrightarrow x = z$. Từ đó suy ra $x = y = z$. Xét tương tự với trường hợp $x = z$ hoặc $y = z$ ta đều suy ra $x = y = z$.

Vậy hệ phương trình đã cho tương đương với hệ $\begin{cases} x = y = z \\ x^5 + x^3 = 2x. \end{cases}$ Và giải tiếp như cách 1. $\square$

*Nhận xét.* Mấu chốt để giải hệ phương trình này là suy luận $x = y = z$. Một số bạn đã nhầm quan niệm rằng vai trò $x, y, z$ trong hệ là như nhau nên chỉ giả sử $x \ge y \ge z$, nên bài giải còn xét thiếu trường hợp. Tòa soạn tuyên dương các bạn THCS có lời giải tốt đến từ Hải Dương, Nghệ An và Phú Yên.

**Phạm Thị Bạch Ngọc**

---

## Bài T6/466
Cho các số không âm $a, b, c$ thỏa mãn $a + b + c \le \pi$. Chứng minh rằng

$$0 \le a - \sin a - \sin b - \sin c + \sin(a + b) + \sin(a + c) \le \pi.$$

**Lời giải.** Đặt $P = a - \sin a - \sin b - \sin c + \sin(a + b) + \sin(a + c)$.

Ta có

$$\sin(a + b) - \sin b + \sin(a + c) - \sin c = 2\cos\left(\frac{a}{2} + b\right)\sin\frac{a}{2} + 2\cos\left(\frac{a}{2} + c\right)\sin\frac{a}{2}$$

$$= 4\sin\frac{a}{2}\cos\frac{a + b + c}{2}\cos\frac{b - c}{2}.$$

Vì $a, b, c \ge 0;\; a + b + c \le \pi$ nên $0 \le \dfrac{a + b + c}{2} \le \dfrac{\pi}{2};\; 0 \le \left|\dfrac{b - c}{2}\right| \le \dfrac{\pi}{2}$ suy ra

$$\sin\frac{a}{2} \ge 0;\; \cos\frac{a + b + c}{2} \ge 0;\; \cos\frac{b - c}{2} \ge 0.$$

Xét hàm số $f(a) = a - \sin a;\; f'(a) = 1 - \cos a \ge 0$. Hàm số $f(a)$ liên tục, đồng biến trên $\mathbb{R}$ nên với $0 \le a \le \pi$ có $f(a) = a - \sin a \ge f(0) = 0$.

Do đó

$$P = (a - \sin a) + 4\sin\frac{a}{2}\cos\frac{a + b + c}{2}\cos\frac{b - c}{2} \ge 0.$$

Đẳng thức xảy ra khi $\begin{cases} a = 0 \\ b, c \ge 0 \\ b + c \le \pi. \end{cases}$

Lại có $0 \le \dfrac{a}{2} \le \dfrac{a + b + c}{2} \le \dfrac{\pi}{2} \Rightarrow \cos\dfrac{a}{2} \ge \cos\dfrac{a + b + c}{2}$ và $\sin\dfrac{a}{2} \ge 0;\; \cos\dfrac{b - c}{2} \le 1$ nên

$$P = a - \sin a + 4\sin\frac{a}{2}\cos\frac{a + b + c}{2}\cos\frac{b - c}{2} \le a - \sin a + 4\sin\frac{a}{2}\cos\frac{a}{2} = a + \sin a.$$

Xét hàm số $g(a) = a + \sin a;\; g'(a) = 1 + \cos a \ge 0$. Hàm số $g(a)$ liên tục, đồng biến trên $\mathbb{R}$ nên với $0 \le a \le \pi$ có $g(a) = a + \sin a \le g(\pi) = \pi$.

Đẳng thức xảy ra khi $(a; b; c) = (\pi; 0; 0)$. Vậy $0 \le P \le \pi$. Bài toán được chứng minh. $\square$

*Nhận xét.* Có thể chứng minh bất đẳng thức $P \le a + \sin a$ như sau: Từ giả thiết có $\sin a \ge 0; \sin b \ge 0; \sin c \ge 0$ và $\cos a \le 1; \cos b \le 1; \cos c \le 1$ nên $\sin(a + b) = \sin a\cos b + \sin b\cos a \le \sin a + \sin b$; tương tự $\sin(a + c) \le \sin a + \sin c$. Do đó $P \le a + \sin a$. Hầu hết các bạn gửi bài giải làm đúng; tòa soạn ghi nhận các bài giải tốt từ Hà Nam, Vĩnh Long, Hà Nội, Thái Bình, Đắk Lắk.

**Nguyễn Anh Dũng**

---

## Bài T7/466
Cho $a, b, c$ là độ dài 3 cạnh của một tam giác. Chứng minh rằng

$$\frac{3}{2} \overset{(1)}{<} \sqrt{\frac{a}{b + c}} + \sqrt{\frac{b}{c + a}} + \sqrt{\frac{c}{a + b}} \overset{(2)}{<} \frac{4\pi}{5}.$$

**Lời giải.** Ta có:

$$\sqrt{\frac{a}{b + c}} = \frac{a}{\sqrt{a(b + c)}} \overset{\text{BĐT Cauchy}}{\ge} \frac{a}{\dfrac{a + b + c}{2}} = \frac{2a}{a + b + c}.$$

Tương tự: $\sqrt{\dfrac{b}{a + c}} \ge \dfrac{2b}{a + b + c},\; \sqrt{\dfrac{c}{a + b}} \ge \dfrac{2c}{a + b + c}$.

Suy ra

$$\sqrt{\frac{a}{b + c}} + \sqrt{\frac{b}{a + c}} + \sqrt{\frac{c}{a + b}} \ge \frac{2a}{a + b + c} + \frac{2b}{a + b + c} + \frac{2c}{a + b + c} = 2 > \frac{3}{2}.$$

Theo BĐT Bunyakovsky ta có:

$$\sqrt{\frac{a}{b + c}} + \sqrt{\frac{b}{a + c}} + \sqrt{\frac{c}{a + b}} \le \sqrt{3\left(\frac{a}{b + c} + \frac{b}{a + c} + \frac{c}{a + b}\right)}.$$

Vì $a, b, c$ là độ dài ba cạnh của một tam giác nên $a < b + c,\; b < c + a,\; c < a + b$. Do đó

$$a^2 < ab + ac \Leftrightarrow a^2 + ab + ac < 2(ab + ac) \Leftrightarrow \frac{a}{b + c} < \frac{2a}{a + b + c}. \tag{3}$$

Tương tự: $\dfrac{b}{a + c} < \dfrac{2b}{a + b + c},\; \dfrac{c}{a + b} < \dfrac{2c}{a + b + c}$.

Suy ra $\dfrac{a}{b + c} + \dfrac{b}{a + c} + \dfrac{c}{a + b} < 2$. Do vậy

$$\sqrt{\frac{a}{b + c}} + \sqrt{\frac{b}{a + c}} + \sqrt{\frac{c}{a + b}} \le \sqrt{6} < \frac{4\pi}{5}. \quad \square$$

*Nhận xét.* 1) Có thể chứng minh BĐT (1) bằng cách sử dụng $\sqrt{\dfrac{a}{b+c}} > \dfrac{a}{b+c}$ và BĐT Nesbitt $\dfrac{a}{b+c} + \dfrac{b}{a+c} + \dfrac{c}{a+b} \ge \dfrac{3}{2}$. BĐT (2) có thể dùng BĐT Schwarz, và BĐT (3) dùng tính chất $\dfrac{m}{n} < 1 \Rightarrow \dfrac{m}{n} < \dfrac{m+p}{n+p}$ ($\forall p > 0$). 2) Rất nhiều bạn trên cả nước giải đúng và ngắn gọn.

**Trần Hữu Nam**

---

## Bài T8/466
Cho tam giác $ABC$, kẻ đường cao $AH$ ($H \in BC$). Dựng đường tròn tâm $I$ đường kính $AH$. Đường tròn $(I)$ cắt $AB, AC$ theo thứ tự tại $T, S$. Các tiếp tuyến với đường tròn $(I)$ tại $T, S$ cắt nhau tại $M$. Gọi $N$ là giao điểm của $BC$ và $MA$, $K$ là giao điểm của $BS$ và $CT$, $J$ là giao điểm của $TS$ và $IM$. Chứng minh rằng $NJ$ đi qua trung điểm của $AK$.

**Lời giải.**

**Bổ đề (Đường thẳng Gauss).** *Cho tứ giác toàn phần $ABCD$ với $AB \cap CD = E;\; AD \cap BC = F$. Gọi $H, I, J$ lần lượt là trung điểm của $AC, BD, EF$. Khi đó ba điểm $H, I, J$ thẳng hàng và đường thẳng qua $H, I, J$ được gọi là đường thẳng Gauss.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/470/figures/giai-t8-466-hinh1.svg' | relative_url }}" alt="Hình 1 — Bổ đề đường thẳng Gauss">
  <figcaption>Hình 1</figcaption>
</figure>

*Chứng minh.* (h.1) Gọi $K, L, G$ theo thứ tự là trung điểm của $BE, CE, CB$. Ta có $H, G, L$ thẳng hàng; $I, G, K$ thẳng hàng; $J, L, K$ thẳng hàng. Suy ra:

$$\frac{HG}{HL} \cdot \frac{JL}{JK} \cdot \frac{IK}{IG} = \frac{AB}{AE} \cdot \frac{FC}{FB} \cdot \frac{DE}{DC}.$$

Áp dụng định lý Menelaus cho $\triangle BCE$ và cát tuyến $ADF$ ta thấy $\dfrac{AB}{AE} \cdot \dfrac{FC}{FB} \cdot \dfrac{DE}{DC} = 1 \Rightarrow \dfrac{HG}{HL} \cdot \dfrac{JL}{JK} \cdot \dfrac{IK}{IG} = 1 \Rightarrow H, I, J$ thẳng hàng. Bổ đề được chứng minh.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/470/figures/giai-t8-466-hinh2.svg' | relative_url }}" alt="Hình 2 — Lời giải Bài T8/466">
  <figcaption>Hình 2</figcaption>
</figure>

*Trở lại bài toán* (h.2). Gọi $A_2$ là giao điểm của $MA$ với đường tròn $(I)$ ($A_2 \ne A$). Khi đó ta thấy tứ giác $ATA_2S$ là tứ giác điều hòa. Kẻ tiếp tuyến $At$ của đường tròn $(I)$ thì $(At, AA_2, AS, AT) = -1$.

Để ý rằng $At \parallel BC$ và đường thẳng $BC$ cắt $AT, AA_2, AS$ theo thứ tự tại $B, N, C$ nên theo tính chất của chùm điều hòa thì $N$ là trung điểm của $BC$.

Áp dụng Bổ đề về đường thẳng Gauss cho tứ giác toàn phần $ATKS$ với $AT \cap KS = B;\; AS \cap TK = C$ và chú ý rằng $J$ là trung điểm của $TS$ ta thấy $NJ$ đi qua trung điểm của đoạn $AK$ (đpcm). $\square$

*Nhận xét.* 1) Hầu hết các lời giải gửi về Tòa soạn đều sử dụng Bổ đề về đường thẳng Gauss, kết hợp với tính chất của tứ giác điều hòa, hàng điểm – chùm điều hòa. Bạn Nguyễn Xuân Anh Quân (THPT chuyên Nguyễn Bỉnh Khiêm, Quảng Nam) đề xuất thêm bài toán: *Cho $\triangle ABC$ nội tiếp đường tròn $(O)$. Một đường tròn $(K)$ bất kỳ qua $B, C$ cắt các cạnh $AC, AB$ lần lượt tại $E, F$. Các tiếp tuyến tại $E, F$ của đường tròn ngoại tiếp $\triangle AEF$ cắt nhau tại $T$, đường thẳng $AT$ cắt $BC$ tại $N$. Gọi $H = BE \cap CF$, $AH$ cắt $(O)$ tại $P$ khác $A$, $PE$ cắt $(O)$ tại $R$ khác $P$, $BR$ cắt $EF$ tại $J$. Chứng minh rằng $NJ$ chia đôi đoạn $AH$.* 2) Nhiều bạn trên cả nước có lời giải gọn đẹp.

**Hồ Quang Vinh**

---

## Bài T9/466
Cho $a_1, a_2, \dots, a_n \in \mathbb{R},\; n \in \mathbb{N},\; n \ge 3$. Tìm

$$\max\left(\min\left\{\frac{a_1 + a_2}{1 + a_3^2};\; \frac{a_2 + a_3}{1 + a_4^2};\; \dots;\; \frac{a_{n-2} + a_{n-1}}{1 + a_n^2};\; \frac{a_{n-1} + a_n}{1 + a_1^2};\; \frac{a_n + a_1}{1 + a_2^2}\right\}\right).$$

**Lời giải.** (Theo đa số các bạn). Đặt

$$M = \min\left\{\frac{a_1 + a_2}{1 + a_3^2};\; \frac{a_2 + a_3}{1 + a_4^2};\; \dots;\; \frac{a_{n-1} + a_n}{1 + a_1^2};\; \frac{a_n + a_1}{1 + a_2^2}\right\}.$$

Giả sử $M > 1$, khi đó $\dfrac{a_1 + a_2}{1 + a_3^2} > 1 \Leftrightarrow a_1 + a_2 > 1 + a_3^2$ và $1 + a_3^2 \ge 2a_3$ nên $a_1 + a_2 > 2a_3$ $(1)$. Tương tự, ta cũng có

$$a_2 + a_3 > 2a_4 \quad (2)$$
$$\vdots$$
$$a_n + a_1 > 2a_2 \quad (n)$$

Từ các bất đẳng thức $(1) - (n)$, suy ra

$$2\sum_{k=1}^n a_k > 2\sum_{k=1}^n a_k, \text{ mâu thuẫn. Vậy } M \le 1.$$

Nhận xét rằng khi $a_1 = a_2 = \dots = a_n = 1$ thì $M = 1$. Vậy nên $\max M = 1$. $\square$

*Nhận xét.* Đây là dạng toán cơ bản về bất đẳng thức nên có nhiều bạn gửi lời giải đúng đến Tòa soạn.

**Nguyễn Văn Mậu**

---

## Bài T10/466
Chứng minh rằng

$$\frac{(3n)!}{n!(n + 1)!(n + 2)!}$$

là một số nguyên với mọi số nguyên $n \ge 3$.

**Lời giải.** (Dựa trên lời giải của bạn Phùng Văn Nam, 10A1, THPT chuyên Vĩnh Phúc).

Ký hiệu $\gamma_p(n)$ là số mũ của số nguyên tố $p$ trong phân tích chính tắc $n$ thành các thừa số nguyên tố. Ta cần chứng minh với mọi số nguyên tố $p$ thì

$$\gamma_p[(3n)!] \ge \gamma_p(n!) + \gamma_p[(n + 1)!] + \gamma_p[(n + 2)!]. \tag{1}$$

Áp dụng công thức $\gamma_p(m!) = \displaystyle\sum_{k=1}^\infty \left[\frac{m}{p^k}\right]$ thì bất đẳng thức $(1)$ quy về việc chứng minh với mỗi số nguyên tố $p$ thì:

$$\sum_{k=1}^\infty \left[\frac{3n}{p^k}\right] \ge \sum_{k=1}^\infty \left(\left[\frac{n}{p^k}\right] + \left[\frac{n + 1}{p^k}\right] + \left[\frac{n + 2}{p^k}\right]\right). \tag{2}$$

Ta cần hai bổ đề sau:

**Bổ đề 1.** $[3x] = [x] + \left[x + \dfrac{1}{3}\right] + \left[x + \dfrac{2}{3}\right]$.

Bổ đề này dễ chứng minh.

**Bổ đề 2.** Với mọi số nguyên dương $a \ge 3$ thì

$$\left[\frac{3n}{a}\right] \ge \left[\frac{n}{a}\right] + \left[\frac{n + 1}{a}\right] + \left[\frac{n + 2}{a}\right].$$

*Chứng minh.* Theo bổ đề 1 ta có

$$\left[\frac{3n}{a}\right] = \left[\frac{n}{a}\right] + \left[\frac{n}{a} + \frac{1}{3}\right] + \left[\frac{n}{a} + \frac{2}{3}\right].$$

Vì $a \ge 3$ nên

$$\begin{cases} \dfrac{n}{a} + \dfrac{1}{3} \ge \dfrac{n}{a} + \dfrac{1}{a} \Rightarrow \left[\dfrac{n}{a} + \dfrac{1}{3}\right] \ge \left[\dfrac{n + 1}{a}\right] \\ \dfrac{n}{a} + \dfrac{2}{3} \ge \dfrac{n}{a} + \dfrac{2}{a} \Rightarrow \left[\dfrac{n}{a} + \dfrac{2}{3}\right] \ge \left[\dfrac{n + 2}{a}\right]. \end{cases}$$

Bổ đề 2 được chứng minh. *Trở lại bài toán:*

- Nếu $p \ge 3$ thì $p^k \ge 3$ với mọi $k \ge 1$ thành thử $(2)$ được chứng minh (do bổ đề 2).
- Xét trường hợp $p = 2$. Ta cần chứng minh với mọi $n \ge 3$ thì

$$\sum_{k=1}^\infty \left[\frac{3n}{2^k}\right] \ge \sum_{k=1}^\infty \left(\left[\frac{n}{2^k}\right] + \left[\frac{n + 1}{2^k}\right] + \left[\frac{n + 2}{2^k}\right]\right). \tag{3}$$

*Nhận xét.* Tồn tại số nguyên dương $q$ sao cho $n + 2 < 2^q < 3n$. Thật vậy, nếu $n = 3$ ta lấy $q = 3$. Với $n \ge 4$ thì $\log_2(3n) - \log_2(n + 2) = \log_2 \dfrac{3n}{n + 2} \ge 1$. Do đó tồn tại $q$ sao cho $\log_2(n + 2) < q \le \log_2(3n) \Rightarrow n + 2 < 2^q < 3n$. Nhận xét được chứng minh.

Với $k \ge 2,\; k \ne q$ thì do bổ đề 2

$$\left[\frac{3n}{2^k}\right] \ge \left[\frac{n}{2^k}\right] + \left[\frac{n + 1}{2^k}\right] + \left[\frac{n + 2}{2^k}\right]. \tag{4}$$

Ta sẽ chứng minh

$$\left[\frac{3n}{2}\right] + \left[\frac{3n}{2^q}\right] \ge \left[\frac{n}{2}\right] + \left[\frac{n + 1}{2}\right] + \left[\frac{n + 2}{2}\right] + \left[\frac{n}{2^q}\right] + \left[\frac{n + 1}{2^q}\right] + \left[\frac{n + 2}{2^q}\right]. \tag{5}$$

Thật vậy theo nhận xét trên

$$\left[\frac{n}{2^q}\right] = \left[\frac{n + 1}{2^q}\right] = \left[\frac{n + 2}{2^q}\right] = 0,\; \left[\frac{3n}{2^q}\right] \ge 1. \tag{6}$$

Dễ chứng minh bằng quy nạp theo $k$, $n = 2k$ và $n = 2k + 1$:

$$\left[\frac{3n}{2}\right] = \left[\frac{n}{2}\right] + \left[\frac{n + 1}{2}\right] + \left[\frac{n + 2}{2}\right] - 1. \tag{7}$$

Thành thử từ $(6), (7)$ ta suy ra $(5)$. Từ $(4)$ và $(5)$ ta suy ra $(3)$ do đó suy ra $(2)$. Bài toán được giải xong. $\square$

*Nhận xét.* Đây là một bài toán tương đối khó; lời giải tương đối tốt thuộc về các bạn ở Vĩnh Long và Hà Nội.

**Đặng Hùng Thắng**

---

## Bài T11/466
Cho hai dãy số $(x_n)$ và $(y_n)$ thỏa mãn điều kiện:

$$\begin{cases} \sqrt{y_n - x_{n+1}^2 + 1} = x_n \\ \sqrt{3 + x_{n+1}^2 - y_n} + \sqrt{10 + y_{n-1} - x_{n-1}^2} + \dfrac{1 - 5n}{n} = 0 \end{cases} \quad \forall n \in \mathbb{N}^*.$$

Chứng minh rằng hai dãy số $(x_n)$ và $(y_n)$ có giới hạn hữu hạn khi $n$ dần đến vô cùng, tìm giới hạn của hai dãy số đó.

**Lời giải.** (Theo các bạn Trần Bá Khôi, 11T2, THPT chuyên ĐHSP Hà Nội và Trần Nhật Quang, 12T, THPT chuyên KHTN, ĐHQG Hà Nội).

Từ giả thiết thứ nhất ta có $y_n = x_{n+1}^2 + x_n^2 - 1,\; \forall n \in \mathbb{N}$. Thay vào giả thiết thứ hai

$$\sqrt{4 - x_n^2} + \sqrt{9 + x_n^2} + \frac{1 - 5n}{n} = 0,\; \forall n \in \mathbb{N}^*$$

$$\Leftrightarrow \left(2 - \sqrt{4 - x_n^2}\right) - \left(\sqrt{9 + x_n^2} - 3\right) = \frac{1}{n}$$

$$\Leftrightarrow x_n^2\left(\frac{1}{2 + \sqrt{4 - x_n^2}} - \frac{1}{\sqrt{9 + x_n^2} + 3}\right) = \frac{1}{n}.$$

Chú ý $2 + \sqrt{4 - x_n^2} \le 2 + 2 = 4$, $\sqrt{9 + x_n^2} + 3 \ge 3 + 3 = 6$.

Suy ra

$$\frac{1}{n} \ge x_n^2 \cdot \left(\frac{1}{4} - \frac{1}{6}\right) = \frac{x_n^2}{12} \Rightarrow 2\sqrt{\frac{3}{n}} \ge |x_n| \ge 0.$$

Mặt khác $\displaystyle\lim_{n \to +\infty} 2\sqrt{\frac{3}{n}} = 0$. Bởi vậy theo Định lí kẹp ta có $\displaystyle\lim_{n \to +\infty} x_n = 0$.

Do đó $y_n = x_{n+1}^2 + x_n^2 - 1 \to -1$ khi $n \to +\infty$.

*Kết luận:* $\displaystyle\lim_{n \to +\infty} x_n = 0,\; \lim_{n \to +\infty} y_n = -1$. $\square$

*Nhận xét.* 1) Ta phải hiểu giả thiết thứ nhất đúng với mọi $n = 0, 1, 2, \dots$ và giả thiết thứ hai đúng với mọi $n = 1, 2, 3, \dots$ 2) Tòa soạn biểu dương nhiều bạn trên cả nước có lời giải đúng.

**Nguyễn Minh Đức**

---

## Bài T12/466
Cho tam giác $ABC$ nhọn, không cân, nội tiếp đường tròn $(O)$. $P$ là một điểm nằm trong tam giác sao cho $AP \perp BC$. $E, F$ lần lượt là hình chiếu vuông góc của $P$ trên $CA, AB$. Đường tròn ngoại tiếp tam giác $AEF$ cắt $(O)$ tại điểm $G$ khác $A$. Chứng minh rằng $GP, BE, CF$ đồng quy.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/470/figures/giai-t12-466.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T12/466">
</figure>

**Lời giải.** (Theo bạn Nguyễn Tiến Long, 10 Toán, THPT chuyên Hùng Vương, TP Việt Trì, Phú Thọ).

Vì tam giác $ABC$ không cân tại $A$ nên $BC$ và $EF$ không song song.

Gọi $S$ là giao điểm của $BC$ và $EF$; $M, N$ theo thứ tự là giao điểm của $PG$ và $EF, BC$; $Q$ là giao điểm của $SP$ và $NA$.

Vì $BF \perp PF;\; BC \perp PA$ và $A, P, E, F$ cùng thuộc một đường tròn nên

$$(BF, BC) \equiv (PF, PA) \equiv (EF, EA) \equiv (EF, EC) \pmod{\pi}.$$

Do đó $B, C, E, F$ cùng thuộc một đường tròn. Vậy $BC, EF, AG$ theo thứ tự là trục đẳng phương của các cặp đường tròn $(O), (BCEF);\; (BCEF), (AEFG);\; (AEFG), (O)$. Do đó $BC, EF, AG$ đồng quy. Nói cách khác $A, G, S$ thẳng hàng $(1)$.

Vậy $PN \equiv PG \perp AG \equiv AS$. Kết hợp với $PA \perp BC \equiv SN$, suy ra $PQ \equiv PS \perp NA \equiv AQ$.

Vậy $A, P, E, F, G, Q$ cùng thuộc một đường tròn $(2)$. Từ $(1)$ và $(2)$ suy ra

$$(SNBC) = A(SNBC) = A(GQFE) = P(GQFE) = P(MSFE) = (MSFE) = (SMEF).$$

Điều đó có nghĩa là $GP \equiv MN,\; BE,\; CF$ đồng quy.

*Nhận xét.* Khá nhiều bạn tham gia giải bài toán này. Đa số các bạn đều sử dụng định lí Brocard.

**Nguyễn Minh Hà**

---

## Bài L1/465
Một bình hình trụ cách nhiệt, kín hai đầu, đặt thẳng đứng, được ngăn làm hai phần bởi một pittông mỏng, nặng dẫn nhiệt lý tưởng. Ban đầu hai phần có thể tích bằng nhau, chứa cùng một lượng khí lý tưởng đơn nguyên tử ở áp suất $p$, nhiệt độ $T$. Buông pittông, nó dịch chuyển xuống dưới một khoảng nào đó và dừng lại ở vị trí cân bằng khi mà hiệu áp suất của khí ở trên và ở dưới bằng $\Delta p$. Tính độ biến thiên nhiệt độ của khí khi đó. Nhiệt dung của pittông và của thành bình không đáng kể.

*(Ghi chú số hóa: Trong bản in gốc của THTT Số 470, phần hình vẽ và lời giải dưới đây bị in nhầm từ bài cơ – điện từ thanh dẫn trượt trên khung có lò xo và tụ điện; văn bản được giữ nguyên theo bản in gốc).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/470/figures/giai-l1-465.svg' | relative_url }}" alt="Hình vẽ mạch điện thanh dẫn MN, lò xo k, tụ điện C (Bài L1/465 bản in gốc)">
</figure>

**Lời giải.** Khi $MN$ chuyển động cắt vuông góc với các đường cảm ứng, trong $MN$ xuất hiện suất điện động cảm ứng: $\mathcal{E}_c = Bvl$ $(1)$.

Do đó: $\mathcal{E}_c = u$ (hiệu điện thế ở hai đầu tụ) nên tụ mang điện tích: $q = C\mathcal{E}_c = CBvl$ $(2)$.

Trong mạch có dòng điện do tụ tích và phóng điện. Như vậy, $MN$ chịu một lực từ tác dụng $\vec{F}_1$ trong mặt khung:

$$F_1 = Bil = Bl\frac{dq}{dt} = Blq' = C(Bl)^2 v' = C(Bl)^2 x''.$$

Mặt khác $MN$ còn chịu thêm lực đàn hồi $\vec{F}_2$ trong mặt khung: $F_2 = -kx$.

Suy ra phương trình chuyển động của $MN$ là:

$$-C(Bl)^2 x'' - kx = ma = mx''. \tag{3}$$

Vì thanh $MN$ không có khối lượng nên phương trình $(3)$ trở thành:

$$-C(Bl)^2 x'' - kx = 0 \Rightarrow x'' + \frac{k}{C(Bl)^2}x = 0. \tag{4}$$

Vậy từ $(4)$, suy ra $MN$ dao động điều hòa với tần số góc $\omega = \dfrac{1}{Bl}\sqrt{\dfrac{k}{C}}$. $\square$

*Nhận xét.* Chúc mừng các bạn có lời giải đúng ở Bạc Liêu, Hà Nội, Thừa Thiên Huế.

**Đinh Thị Thái Quỳnh**

---

## Bài L2/465
Cho hệ thống như hình dưới. Thanh dẫn $MN = l$ nằm ngang, có khối lượng $m$ và có thể trượt không ma sát dọc theo hai thanh ray song song. Đầu dưới của hai ray nối với một cuộn dây có độ tự cảm $L$. Bỏ qua điện trở của mạch. Hệ thống được đặt trong một từ trường đều có vectơ cảm ứng từ $\vec{B}$ thẳng đứng hướng xuống, ở thời điểm ban đầu thanh $MN$ có vận tốc $\vec{v}_0$ như hình vẽ. Viết phương trình chuyển động của thanh $MN$.

*(Ghi chú số hóa: Trong bản in gốc của THTT Số 470, lời giải dưới đây bị in nhầm từ bài toán quỹ đạo parabol; văn bản được giữ nguyên theo bản in gốc).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/470/figures/giai-l2-465.svg' | relative_url }}" alt="Hình vẽ hệ thống thanh dẫn MN, cuộn cảm L, từ trường B (Bài L2/465)">
</figure>

**Lời giải.** Chọn trục $Ox$ trùng với $OA$, gọi $\alpha$ và $\beta$ lần lượt là góc mà vectơ vận tốc tại $O$ lập với phương ngang ứng với quỹ đạo $OmA$ và $OnA$. Kí hiệu $v$ là độ lớn vận tốc ngay trước và ngay sau mỗi va chạm. Ta có:

$$t_1 = \frac{2v\sin\alpha}{g};\; t_2 = \frac{2v\sin\beta}{g}. \tag{1}$$

$$OA = L = \frac{v^2 \sin 2\alpha}{g} = \frac{v^2 \sin 2\beta}{g}. \tag{2}$$

Từ $(2)$ suy ra: $\alpha + \beta = \dfrac{\pi}{2}$ nên $t_1 \cdot t_2 = \dfrac{2L}{g}$ $(3)$.

a) Từ $(3)$ rút ra: $L = \dfrac{t_1 t_2}{2}g$.

b) Dễ dàng lập được phương trình của parabol: $y = \dfrac{x^2}{L} - x$ nên cao độ $h$ tìm được bằng:

$$h = y_{x = L/2} = \frac{L}{4} = \frac{t_1 t_2}{8}g.$$

*Nhận xét.* Rất tiếc không có bạn nào tham gia giải bài toán này.

**Nguyễn Xuân Quang**
