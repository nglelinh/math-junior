---
layout: thtt_article
title: "Giải bài kì trước (Các bài của Số 443)"
slug: "08-giai-bai-ky-truoc-443"
section: "Giải bài kì trước"
author: "Ban Biên tập TH&TT"
issue: 447
month: "09"
year: 2014
magazine_pages: "18–24"
pages: "18–24"
lang: vi
permalink: /thtt/447/08-giai-bai-ky-truoc-443/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/447/photos/header-giai-bai-ky-truoc.webp' | relative_url }}" alt="Giải bài kỳ trước">
</figure>

## Bài T1/443 (Lớp 6)

*Cho $21$ số nguyên đôi một khác nhau thỏa mãn điều kiện tổng của $11$ số tùy ý trong chúng luôn lớn hơn tổng của $10$ số còn lại. Biết trong $21$ số này có một số bằng $101$ và số lớn nhất bằng $2014$. Tìm $19$ số còn lại.*

**Lời giải.** Gọi $21$ số nguyên đó là $a_1, a_2, \dots, a_{20}, a_{21}$ và giả sử rằng $a_1 < a_2 < a_3 < \dots < a_{20} < a_{21}$ thì $a_{21} = 2014$. Theo giả thiết ta có:

$$a_1 + a_2 + a_3 + \dots + a_{11} > a_{12} + a_{13} + \dots + a_{21}$$

nên $a_1 > (a_{12} - a_2) + (a_{13} - a_3) + \dots + (a_{21} - a_{11})$.

Mỗi hiệu số ở vế phải bất đẳng thức không nhỏ hơn $10$ và có $10$ hiệu số nên $a_1 > 100$, suy ra $a_1 \ge 101$.

Vì $a_1$ là số nguyên nhỏ nhất nên $a_1 = 101$ và $100 \ge (a_{12} - a_2) + (a_{13} - a_3) + \dots + (a_{21} - a_{11})$, suy ra $10$ hiệu số này đều bằng $10$.

Do đó $a_{11} = a_{21} - 10 = 2014 - 10 = 2004$.

Từ $a_{11} = 2004$ đến $a_{21} = 2014$ có $11$ số khác nhau nên dãy số $a_{12}, a_{13}, \dots, a_{20}$ là dãy các số nguyên liên tiếp $a_{12} = 2005, a_{13} = 2006, \dots, a_{20} = 2013$, suy ra $a_2 = a_{12} - 10 = 2005 - 10 = 1995$, $a_3 = a_{13} - 10 = 2006 - 10 = 1996$, ..., $a_{10} = a_{20} - 10 = 2013 - 10 = 2003$.

Vậy $19$ số phải tìm là các số nguyên liên tiếp từ $1995$ đến $2013$. $\square$

*Nhận xét (Việt Hải):* Tuyên dương các bạn có lời giải đúng và gọn (Nghệ An: Nguyễn Đình Tuấn, Thái Bá Bảo — THCS Lý Nhật Quang, Đô Lương).

## Bài T2/443 (Lớp 7)

*Cho tam giác $ABC$ có $\widehat{BAC} = 40^\circ$ và $\widehat{ABC} = 60^\circ$. Hai điểm $D$ và $E$ lần lượt thuộc cạnh $AC$ và $AB$ sao cho $\widehat{CBD} = 40^\circ$ và $\widehat{BCE} = 70^\circ$. Gọi $F$ là giao điểm của $BD$ và $CE$. Chứng minh rằng $AF$ vuông góc với $BC$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/447/figures/t2-443.svg' | relative_url }}" alt="Hình vẽ Bài T2/443">
  <figcaption>Hình vẽ Bài T2/443</figcaption>
</figure>

Kẻ tia phân giác của $\widehat{CBD}$, cắt $AC$ tại $M$, ta có $\widehat{ABD} = \widehat{DBM} = \widehat{MBC} = 20^\circ$.

Tam giác $BMC$ có $\widehat{MBC} = 20^\circ$, $\widehat{MCB} = 80^\circ \Rightarrow \widehat{BMC} = 80^\circ$ nên $BMC$ là tam giác cân tại $B$ và $BM = BC$. $(1)$

Tam giác $BFC$ có $\widehat{FBC} = 40^\circ$, $\widehat{BCF} = 70^\circ \Rightarrow \widehat{BFC} = 70^\circ$ nên $BFC$ là tam giác cân tại $B$ và $BF = BC$. $(2)$

Từ $(1)$ và $(2)$ suy ra $BF = BM$. $(3)$

Trên tia $BC$ lấy điểm $I$ sao cho $BI = BA$, ta có $ABI$ là tam giác đều. Xét hai tam giác $BMA$ và $BFI$, có $BI = BA$ (cách dựng), $BF = BM$ (theo $(3)$), $\widehat{MBA} = \widehat{FBI} = 40^\circ$ suy ra hai tam giác này bằng nhau (c.g.c). Suy ra $FI = MA$. Ta lại có $\triangle MBA$ cân tại $M$ (do $\widehat{MBA} = \widehat{MAB} = 40^\circ$) nên $MA = MB$, mà $MB = FB$ suy ra $FB = FI$. Kết hợp với $AB = AI$ ta có $AF$ là đường trung trực của $BI$. Vậy $AF \perp BI$ hay $AF \perp BC$ (đpcm). $\square$

*Nhận xét (Nguyễn Xuân Bình):* Bài toán tương đối dễ và có nhiều cách giải (có thể lấy điểm $K$ đối xứng với $F$ qua $AB$, bằng phương pháp phản chứng chứng minh được $\widehat{KAF} = 60^\circ \Rightarrow \widehat{BAF} = 30^\circ$, kết hợp với $\widehat{ABC} = 60^\circ$ ta có đpcm). Tuyên dương nhiều bạn ở Phú Thọ, Hải Phòng, Thanh Hóa, Nghệ An, Hà Tĩnh, Quảng Ngãi có lời giải ngắn gọn.

## Bài T3/443

*Giải hệ phương trình:*

$$\begin{cases} 2\sqrt{2x} - \sqrt{y} = 1 & (1) \\ \sqrt[3]{8x^3 + y^3} = \sqrt[3]{2}(\sqrt{x} + \sqrt{y} - 1). & (2) \end{cases}$$

**Lời giải.** Điều kiện: $x \ge 0, y \ge 0$.

Với mọi $a \ge 0, b \ge 0$ dễ dàng chứng minh BĐT $4(a^3 + b^3) \ge (a + b)^3$. Suy ra $\sqrt[3]{a^3 + b^3} \ge \dfrac{a + b}{\sqrt[3]{4}}$, đẳng thức xảy ra khi và chỉ khi $a = b$.

Áp dụng BĐT trên đối với vế trái của PT(2) ta được:

$$\sqrt[3]{8x^3 + y^3} \ge \frac{2x + y}{\sqrt[3]{4}}. \tag{*}$$

Ta lại có $2\left(\sqrt{x} - \dfrac{1}{2}\right)^2 + (\sqrt{y} - 1)^2 + \dfrac{1}{2} > 0 \Leftrightarrow 2x + y > 2(\sqrt{x} + \sqrt{y} - 1)$. $(**)$

Từ $(*)$ và $(**)$ suy ra:

$$\sqrt[3]{4(8x^3 + y^3)} > 2(\sqrt{x} + \sqrt{y} - 1) \Rightarrow \sqrt[3]{8x^3 + y^3} > \sqrt[3]{2}(\sqrt{x} + \sqrt{y} - 1).$$

Do đó PT(2) vô nghiệm. Vậy HPT đã cho vô nghiệm. $\square$

*Nhận xét (Nguyễn Anh Quân):* Một số bạn đưa ra những cách giải khác, sử dụng cả PT(1). Tuyên dương nhiều bạn ở Quảng Nam, Hưng Yên, Phú Thọ, Bình Định, Hà Tĩnh, Thanh Hóa, Hà Nội có lời giải đúng.

## Bài T4/443

*Cho tam giác $ABC$. Trên hai cạnh $AB, AC$ lần lượt lấy hai điểm $E, D$ sao cho $\widehat{ABD} = \widehat{ACE}$. Đường tròn ngoại tiếp tam giác $ADB$ cắt tia $CE$ tại $M$ và $N$. Đường tròn ngoại tiếp tam giác $AEC$ cắt tia $BD$ tại $I$ và $K$. Chứng minh rằng bốn điểm $M, I, N, K$ cùng nằm trên một đường tròn.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/447/figures/t4-443.svg' | relative_url }}" alt="Hình vẽ Bài T4/443">
  <figcaption>Hình vẽ Bài T4/443</figcaption>
</figure>

Theo giả thiết $\widehat{ABD} = \widehat{ACE}$, suy ra $BCDE$ là tứ giác nội tiếp. Gọi $H$ là giao điểm của $BD$ và $CE$.

- Do $\triangle BEH \sim \triangle CDH$ (g.g) nên $HD \cdot HB = HE \cdot HC$. $(1)$
- Do $\triangle HBN \sim \triangle HMD$ (g.g) nên $HD \cdot HB = HM \cdot HN$. $(2)$
- Do $\triangle HIE \sim \triangle HCK$ (g.g) nên $HE \cdot HC = HI \cdot HK$. $(3)$

Từ $(1), (2), (3)$ suy ra $HM \cdot HN = HI \cdot HK$. Từ đó ta có $\triangle IHN \sim \triangle MHK$ (c.g.c). Do đó $\widehat{NIH} = \widehat{KMH}$, suy ra $NIMK$ là tứ giác nội tiếp, hay bốn điểm $N, I, M, K$ cùng thuộc một đường tròn. $\square$

*Nhận xét (Nguyễn Thanh Hồng):*
1. Có thể chứng minh được bốn điểm $N, I, M, K$ cùng thuộc đường tròn tâm $A$.
2. Gọi $F$ là giao điểm thứ hai của đường tròn $(ADB)$ và đường tròn $(AEC)$. Khi đó ba điểm $A, H, F$ thẳng hàng (chứng minh dành cho bạn đọc).
3. Tuyên dương nhiều bạn ở Phú Yên, Hà Nội, Bắc Ninh, Phú Thọ, Hà Nam, Vĩnh Phúc, Thanh Hóa, Thừa Thiên – Huế, Đắk Lắk có lời giải tốt.

## Bài T5/443

*Chứng minh bất đẳng thức sau đúng với mọi số thực dương $a, b, c$:*

$$\frac{a^2}{a + b} + \frac{b^2}{b + c} + \frac{c^2}{c + a} \ge \frac{\sqrt{2}}{4}\left(\sqrt{a^2 + b^2} + \sqrt{b^2 + c^2} + \sqrt{c^2 + a^2}\right).$$

**Lời giải.**
- Nhận xét: Với mọi $x, y$ dương ta luôn có:

$$(x - y)^2 \ge 0 \Leftrightarrow 2(x^2 + y^2) \ge (x + y)^2 \Leftrightarrow \sqrt{2(x^2 + y^2)} \ge x + y. \tag{1}$$

Đẳng thức xảy ra khi $x = y$.

- Đặt $P = \dfrac{a^2}{a + b} + \dfrac{b^2}{b + c} + \dfrac{c^2}{c + a}$, $Q = \dfrac{b^2}{a + b} + \dfrac{c^2}{b + c} + \dfrac{a^2}{c + a}$.

Ta có:

$$P - Q = \frac{a^2 - b^2}{a + b} + \frac{b^2 - c^2}{b + c} + \frac{c^2 - a^2}{c + a} = a - b + b - c + c - a = 0$$

suy ra $P = Q$. Vì vậy, kết hợp với BĐT(1) ta có:

$$2P = \frac{a^2 + b^2}{a + b} + \frac{b^2 + c^2}{b + c} + \frac{c^2 + a^2}{c + a} \ge \frac{a^2 + b^2}{\sqrt{2(a^2 + b^2)}} + \frac{b^2 + c^2}{\sqrt{2(b^2 + c^2)}} + \frac{c^2 + a^2}{\sqrt{2(c^2 + a^2)}}$$

$$\Leftrightarrow P \ge \frac{\sqrt{2}}{4}\left(\sqrt{a^2 + b^2} + \sqrt{b^2 + c^2} + \sqrt{c^2 + a^2}\right).$$

Đẳng thức xảy ra khi $a = b = c$. $\square$

*Nhận xét (Trần Hữu Nam):* Tất cả các bạn tham gia đều giải đúng bài này. Tuyên dương nhiều bạn ở Phú Thọ, Vĩnh Phúc, Hà Nam, Hưng Yên, Hà Nội, Bắc Ninh, Thanh Hóa, Hà Tĩnh, Quảng Bình, Thừa Thiên – Huế, Quảng Nam, Bình Định có lời giải ngắn gọn.

## Bài T6/443

*Giải phương trình ẩn $x \in \mathbb{R}$:* $(x^5 + x - 1)^5 + x^5 = 2$. $(1)$

**Lời giải.**

*Cách 1.* Ta nhận thấy $x = 1$ nghiệm đúng PT(1).
- Với $x > 1$ thì $x^5 + x - 1 > 1$ nên $(x^5 + x - 1)^5 > 1$ và $x^5 > 1$. Suy ra $(x^5 + x - 1)^5 + x^5 > 2$. Do đó PT(1) không có nghiệm khi $x > 1$.
- Với $x < 1$ thì $x^5 + x - 1 < 1$ nên $(x^5 + x - 1)^5 < 1$ và $x^5 < 1$. Suy ra $(x^5 + x - 1)^5 + x^5 < 2$. Do đó PT(1) không có nghiệm khi $x < 1$.

Vậy PT(1) có nghiệm duy nhất $x = 1$.

*Cách 2.* Đặt $x^5 + x - 1 = a$ thì $a^5 + a - 1 = (x^5 + x - 1)^5 + x^5 + x - 1 - 1 = 2 + x - 2 = x$. Do đó ta có hệ phương trình

$$\begin{cases} x^5 + x - 1 = a \\ a^5 + a - 1 = x. \end{cases}$$

Trừ theo vế hai phương trình trong hệ ta được

$$x^5 - a^5 + 2(x - a) = 0 \Leftrightarrow (x - a)(x^4 + x^3 a + x^2 a^2 + xa^3 + a^4 + 2) = 0$$

$$\Leftrightarrow (x - a)\left[\left(x^2 + \frac{ax}{2}\right)^2 + \left(\frac{ax}{2} + a^2\right)^2 + \frac{x^2 a^2}{2} + 2\right] = 0 \Leftrightarrow x = a.$$

Suy ra $x^5 + x - 1 = x \Leftrightarrow x^5 = 1 \Leftrightarrow x = 1$ (thỏa mãn). Vậy PT(1) có nghiệm duy nhất $x = 1$. $\square$

*Nhận xét (Phạm Thị Bạch Ngọc):* Rất nhiều bạn gửi bài và đều cho lời giải đúng. Ngoài hai cách trên, một số bạn đã sử dụng tính chất hàm số để giải. Tuyên dương nhiều bạn ở các tỉnh, thành phố có lời giải tốt.

## Bài T7/443

*Cho tam giác $ABC$ và $M$ là một điểm nằm trong tam giác. Gọi $x, y, z$ lần lượt là khoảng cách từ $M$ đến các cạnh $BC, CA, AB$. Chứng minh rằng $\widehat{BAM} = \widehat{CBM} = \widehat{ACM}$ khi và chỉ khi $\dfrac{bx}{c} = \dfrac{cy}{a} = \dfrac{az}{b}$ với $BC = a, CA = b, AB = c$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/447/figures/t7-443.svg' | relative_url }}" alt="Hình vẽ Bài T7/443">
  <figcaption>Hình vẽ Bài T7/443</figcaption>
</figure>

- Giả sử $\widehat{BAM} = \widehat{CBM} = \widehat{ACM} = \omega$. Áp dụng định lí côsin cho các tam giác $MAB, MBC, MCA$ ta có:

$$AB^2 + AM^2 - BM^2 = 2AB \cdot AM \cos\omega = 4S_{MAB} \cot\omega;$$

$$BC^2 + BM^2 - CM^2 = 4S_{MBC} \cot\omega;$$

$$CA^2 + CM^2 - AM^2 = 4S_{MCA} \cot\omega.$$

Cộng theo từng vế ba đẳng thức trên ta có:

$$\cot\omega = \frac{a^2 + b^2 + c^2}{4S_{ABC}} = \cot A + \cot B + \cot C \tag{*}$$

(theo định lí côsin suy rộng cho tam giác $ABC$). Từ $(*)$ ta có:

$$\frac{yb}{zc} = \frac{S_{MCA}}{S_{MAB}} = \frac{AC \cdot \sin(A - \omega)}{AB \cdot \sin\omega} = \frac{b}{c}(\sin A \cot\omega - \cos A) = \frac{b}{c}\sin A(\cot B + \cot C) = \frac{b}{c} \cdot \frac{a^2}{bc}.$$

Suy ra $\dfrac{y}{z} = \dfrac{a^2}{bc} \Rightarrow \dfrac{cy}{a} = \dfrac{az}{b}$. Tương tự, $\dfrac{bx}{c} = \dfrac{cy}{a}$, do đó $\dfrac{bx}{c} = \dfrac{cy}{a} = \dfrac{az}{b}$. $(**)$

- Ngược lại, giả sử ta có hệ thức $(**)$. Đặt $\widehat{BAM} = \alpha, \widehat{CBM} = \beta, \widehat{ACM} = \gamma$. Khi đó

$$\frac{yb}{zc} = \frac{S_{MAC}}{S_{MAB}} = \frac{AC \sin(A - \alpha)}{AB \sin\alpha} = \frac{b(\sin A \cos\alpha - \cos A \sin\alpha)}{c \sin\alpha}.$$

Từ $(**)$ ta có $\dfrac{yb}{zc} = \dfrac{a^2}{c^2}$ nên

$$\frac{a^2}{c^2} = \frac{b\sin A}{c}\cot\alpha - \frac{b\cos A}{c} = \frac{b\sin A}{c}\cot\alpha - \frac{b^2 + c^2 - a^2}{2c^2}.$$

Từ đó suy ra $\dfrac{b\sin A}{c}\cot\alpha = \dfrac{a^2 + b^2 + c^2}{2c^2} \Rightarrow \cot\alpha = \dfrac{a^2 + b^2 + c^2}{4S_{ABC}}$.

Tương tự $\cot\beta = \cot\gamma = \dfrac{a^2 + b^2 + c^2}{4S_{ABC}}$. Do đó $\cot\alpha = \cot\beta = \cot\gamma \Rightarrow \alpha = \beta = \gamma$. $\square$

*Nhận xét (Hồ Quang Vinh):* Điểm $M$ trong tam giác $ABC$ thỏa mãn $\widehat{BAM} = \widehat{CBM} = \widehat{ACM} = \omega$ được gọi là *điểm Brocard* và $\omega$ là *góc Brocard* ứng với điểm $M$. Hệ thức $(*)$ ở lời giải trên là một tính chất đặc trưng của góc Brocard trong tam giác. Tuyên dương nhiều bạn ở Hòa Bình, Thanh Hóa, Nghệ An, Hà Tĩnh, Quảng Bình, Đắk Lắk, Phú Yên có lời giải tốt.

## Bài T8/443

*Cho $x, y, z$ là ba số tùy ý thuộc đoạn $[0; 1]$. Tìm $\max P$ với*

$$P = \frac{x}{y + z + 1} + \frac{y}{z + x + 1} + \frac{z}{x + y + 1} + (1 - x)(1 - y)(2 - z).$$

**Lời giải.** Với $x, y, z \in [0; 1]$ thì $1 - x \ge 0$; $1 - y \ge 0$; $x + y + 1 \ge 1$. Áp dụng bất đẳng thức Cauchy, ta có:

$$\frac{(1 - x) + (1 - y) + (x + y + 1)}{3} \ge \sqrt[3]{(1 - x)(1 - y)(x + y + 1)} \Rightarrow (1 - x)(1 - y)(x + y + 1) \le 1.$$

Nhân hai vế của BĐT này với $2 - z > 0$, ta được $(1 - x)(1 - y)(x + y + 1)(2 - z) \le (2 - z)$

$$\Rightarrow (1 - x)(1 - y)(2 - z) \le \frac{2 - z}{x + y + 1} \Rightarrow \frac{z}{x + y + 1} + (1 - x)(1 - y)(2 - z) \le \frac{2}{x + y + 1}. \tag{1}$$

Mặt khác từ giả thiết, ta có:

$$\frac{x}{y + z + 1} \le \frac{2x}{x + y + 1}. \tag{2}$$

Thật vậy, BĐT(2) tương đương với $x(x + y + 1) \le 2x(y + z + 1) \Leftrightarrow x(y + 2z + 1 - x) \ge 0$ (BĐT đúng).

Tương tự, ta có:

$$\frac{y}{z + x + 1} \le \frac{2y}{x + y + 1}. \tag{3}$$

Cộng theo từng vế các BĐT $(1), (2), (3)$, ta được $P \le \dfrac{2(x + y + 1)}{x + y + 1} = 2$.

Đẳng thức xảy ra khi và chỉ khi:

$$\begin{cases} 1 - x = 1 - y = x + y + 1 \\ x(y + 2z + 1 - x) = 0 \\ y(x + 2z + 1 - y) = 0 \end{cases} \Leftrightarrow \begin{cases} x = y = 0 \\ z \in [0; 1]. \end{cases}$$

Vậy $\max P = 2$ khi $x = y = 0, z \in [0; 1]$. $\square$

*Nhận xét (Nguyễn Anh Dũng):*
1. Một số bạn cho rằng vai trò của $x, y, z$ như nhau nên giả thiết $x \le y \le z$. Điều đó là không đúng, trong bài toán chỉ có vai trò của $x, y$ như nhau mà thôi.
2. Có thể giải bài toán bằng cách xét hàm số $f(x) = \dfrac{x}{y + z + 1} + \dfrac{y}{z + x + 1} + \dfrac{z}{x + y + 1} + (1 - x)(1 - y)(2 - z)$ (coi $y, z$ là hằng số) và chứng minh với mọi $x \in [0; 1]$ ta có đạo hàm cấp hai $f''(x) = \dfrac{2y}{(z + x + 1)^3} + \dfrac{2z}{(x + y + 1)^3} > 0$ (bạn đọc tự xét trường hợp $y = z = 0$); hàm số $f(x)$ lõm trên đoạn $[0; 1]$, do đó $\max P = \max\{f(0), f(1)\}$.
3. Tuyên dương nhiều bạn ở Cà Mau, Nghệ An, Thanh Hóa, Đắk Lắk, Bắc Giang, Hà Tĩnh, Quảng Bình, Quảng Ngãi có bài giải tốt.

## Bài L1/443

*Một khối lập phương nhỏ, khối lượng $m = 100\text{ g}$, đứng yên trên một mặt phẳng nghiêng với mặt phẳng nằm ngang một góc $\alpha = 30^\circ$. Hệ số ma sát giữa khối lập phương và mặt phẳng là $\mu = 0{,}8$. Hãy xác định một lực $F$ nằm ngang cực tiểu dùng để đẩy khối lập phương để nó bắt đầu chuyển động. Biết rằng lực $F$ tác dụng trong mặt phẳng nghiêng.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/447/figures/l1-443.svg' | relative_url }}" alt="Hình vẽ Bài L1/443">
  <figcaption>Hình vẽ Bài L1/443</figcaption>
</figure>

Có $4$ lực tác dụng lên vật. Lực thứ nhất là lực $\vec{F}$ song song với đường sinh của mặt phẳng nghiêng (cũng tức là giao tuyến của mặt phẳng nghiêng và mặt phẳng nằm ngang). Lực thứ hai là trọng lực $m\vec{g}$ hướng thẳng đứng xuống dưới về phía tâm quả đất. Lực thứ ba là phản lực $\vec{N}$ của mặt phẳng nghiêng, có hướng vuông góc với mặt phẳng đó. Lực thứ tư là lực ma sát $\vec{F}_{ms}$ nằm trong mặt phẳng nghiêng nhưng có hướng còn chưa xác định. Rõ ràng là bốn lực này định hướng trong không gian.

Khi này phương trình định luật II Newton có dạng $\vec{F} + m\vec{g} + \vec{N} + \vec{F}_{ms} = \vec{0}$ vì theo đề bài $\vec{a} = \vec{0}$.

Mặt phẳng thuận tiện nhất để chiếu các lực chính là mặt phẳng nghiêng. Nằm trong mặt phẳng này là các lực $\vec{F}, \vec{F}_{ms}$ và thành phần của trọng lực bằng $mg\sin\alpha$ tác dụng lên vật theo hướng trục $y$. Vì chúng ta tìm điều kiện giới hạn của cân bằng, nên lực ma sát nghỉ đạt giá trị cực đại của nó:

$$F_{ms} = \mu N = \mu mg\cos\alpha.$$

Lực này cân bằng với tổng hợp của hai lực vuông góc với nhau là lực cần phải đẩy vật và thành phần đã chọn của trọng lực. Do đó, ta có:

$$F_{ms}^2 = F^2 + (mg\sin\alpha)^2.$$

Từ đó suy ra:

$$F = \sqrt{F_{ms}^2 - (mg\sin\alpha)^2} = mg\sqrt{(\mu\cos\alpha)^2 - \sin^2\alpha} = 0{,}48\text{ N}. \;\square$$

*Nhận xét (Nguyễn Xuân Quang):* Tuyên dương nhiều bạn ở Cần Thơ, Hà Nội, Nghệ An, Đồng Tháp, Thái Bình, Hà Tĩnh, Thanh Hóa, Nam Định, Bình Phước có lời giải đúng.

## Bài L2/443

*Từ một khối cầu thủy tinh có chiết suất $n = 1{,}5$ và bán kính $R = 10\text{ cm}$, người ta tách ra hai chỏm cầu là hai thấu kính mỏng phẳng, lồi có đường kính rìa là $1\text{ cm}$ và $2\text{ cm}$. Ghép sát hai thấu kính chung trục chính. Đặt trên trục chính này một nguồn sáng điểm, cách hệ thấu kính $1\text{ m}$. Ở phía bên kia của hệ thấu kính đặt một màn chắn vuông góc với trục chính. Tìm vị trí đặt màn để kích thước vết sáng thu được trên màn có diện tích nhỏ nhất.*

**Lời giải.**

Tiêu cự của thấu kính đơn có bán kính rìa $R_1 = 2\text{ cm}$ là

$$f_1 = (n - 1)\left(\frac{1}{R_1} + \frac{1}{R_2}\right) \implies \frac{1}{f_1} = (n-1)\frac{1}{R} \implies f_1 = 20\text{ cm}.$$

*(Ghi chú: bản in gốc viết $f_1 = (n-1)(\frac{1}{R_1} + \frac{1}{R_2}) = 20\text{ cm}$, tức tiêu cự $f = 20\text{ cm}$ ứng với độ tụ $D_1 = \frac{n-1}{R} = \frac{1}{20}\text{ cm}^{-1}$.)*

Tiêu cự của hệ thấu kính: $f_2 = \dfrac{1}{D_h} = 10\text{ cm}$ ($D_h = D_1 + D_2$).

Ảnh $S_1$ tạo qua thấu kính có bán kính $R_1 = 2\text{ cm}$ và $S_2$ tạo qua hệ hai thấu kính được mô tả như sơ đồ sau:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/447/figures/l2-443.svg' | relative_url }}" alt="Hình vẽ Bài L2/443">
  <figcaption>Sơ đồ tạo ảnh Bài L2/443</figcaption>
</figure>

Ảnh $S_1$ tạo bởi thấu kính đơn cách hệ thấu kính một khoảng $d_1 = \dfrac{d \cdot f}{d - f} = 25\text{ cm}$.

Ảnh $S_2$ tạo bởi hệ thấu kính cách hệ thấu kính ghép một khoảng $d_2 = \dfrac{d \cdot f_h}{d - f_h} = \dfrac{100}{9}\text{ cm}$.

Qua hình vẽ ta thấy diện tích vệt sáng tròn nhỏ nhất khi màn $MN$ đặt trong khoảng $S_1S_2$ như hình vẽ. Xét các cặp tam giác đồng dạng, ta có:

$$\frac{S_1E}{S_1O} = \frac{ME}{AO}; \qquad \frac{S_2E}{S_2O} = \frac{ME}{DO}.$$

Mặt khác ta có $AO = 2DO$ nên $\dfrac{S_2E}{2d_2} = \dfrac{S_1E}{d_1} \Rightarrow S_2E \approx 6{,}54\text{ cm}$. Từ đó tính được:

$$OE = d_2 + S_2E \approx 17{,}65\text{ cm}. \;\square$$

*Nhận xét (Đặng Thanh Hải):* Tuyên dương hai bạn có lời giải đúng: Nguyễn Văn Hùng (11B, THPT chuyên Quang Trung, Bình Phước) và Phạm Ngọc Nam (10 Lí, THPT chuyên Lê Hồng Phong, Nam Định).
