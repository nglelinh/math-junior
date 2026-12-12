---
layout: thtt_article
title: "Giải bài kỳ trước (T1/503 – T12/503, L1/503 – L2/503)"
slug: 06-giai-bai-ky-truoc-503
section: "Giải bài kỳ trước"
author: "Nhiều tác giả"
issue: 507
month: "09"
year: 2019
magazine_pages: "20–27"
pages: [24, 25, 26, 27, 28, 29, 30, 31]
lang: vi
permalink: /thtt/507/06-giai-bai-ky-truoc-503/
---

<figure class="thtt-fig">
<img src="{{ '/public/thtt/507/photos/header-giai-bai-ky-truoc.webp' | relative_url }}" alt="Mục Giải bài kỳ trước">
</figure>

## Bài T1/503

*Cho ba số nguyên $a, b, c$ thỏa mãn: $a = b - c = \dfrac{b}{c}$. Chứng minh rằng $a + b + c$ bằng lập phương của một số nguyên.*

**Lời giải.** Từ điều kiện ở giả thiết có $b = a + c = ac$ với $c$ khác $0$. Do đó $ac - a - c + 1 = 1$, hay là $a(c - 1) - (c - 1) = 1$, hay là $(c - 1)(a - 1) = 1$. Do $a, c$ là các số nguyên nên $c - 1$ và $a - 1$ đều là ước số của $1$, mà $c$ khác $0$, suy ra $c = 2$ và $a = 2$, từ đó $b = a + c = ac = 4$. Lúc đó $a + b + c = 2 + 4 + 2 = 8 = 2^3$.

*Nhận xét.* Một số bạn ghi cả đáp số là $a = b = c = 0$, nhưng lúc đó phân số $\dfrac{b}{c}$ vô nghĩa. Có 11 bạn có lời giải đúng và gọn (Phú Thọ, Hà Nội, Hưng Yên, Nghệ An, Hà Tĩnh, Quảng Ngãi, Sóc Trăng). — *Nguyễn Việt Hải*

## Bài T2/503

*Cho tam giác $ABC$ cân tại $A$ với góc $A$ nhọn. Hạ $BH$ vuông góc với $AC$ ($H$ thuộc $AC$). Đường thẳng qua $H$, song song với $BC$ và đường thẳng qua $C$, song song với $BH$ cắt nhau tại $E$. Gọi $M$ là trung điểm của $HE$. Tính số đo góc $\widehat{AMC}$.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/507/figures/hinh-06-t2-503-c1.svg' | relative_url }}" alt="Hình vẽ Bài T2/503 Cách 1">
<figcaption>Hình vẽ Bài T2/503 (Cách 1).</figcaption>
</figure>

**Lời giải.** *Cách 1.* *(Dựa trên lời giải của bạn Võ Thị Hồng Thu, 7B, THCS Nghĩa Mỹ, Quảng Ngãi).* Gọi $N$ là trung điểm của $BC$. Nối $AN$. Ta có $\triangle ABC$ cân tại $A$, $AN$ là đường trung tuyến nên $AN$ là đường cao, do đó $\widehat{ANC} = 90^\circ$. Vì $BH \perp AC$, $CE \parallel BH$ (giả thiết) nên $CE \perp AC$. Trong $\triangle CHE$ và $\triangle HCB$ có: $\widehat{HCE} = \widehat{CHB} \; (= 90^\circ)$, cạnh chung $HC$, $\widehat{CHE} = \widehat{HCB}$ (so le trong, $HE \parallel BC$). Do đó $\triangle CHE = \triangle HCB$ (g.c.g), suy ra $HE = CB$. $\triangle CHE$ vuông tại $C$, $CM$ là đường trung tuyến nên $CM = HM = \dfrac{1}{2}HE$. Vì $CM = HM$ nên $\triangle MCH$ cân tại $M$. Do đó $\widehat{MCA} = \widehat{CHE}$ mà $\widehat{CHE} = \widehat{HCB}$ nên $\widehat{MCA} = \widehat{NCA}$. Vì $HE = CB$, $CM = \dfrac{1}{2}HE$, $CN = \dfrac{1}{2}CB$ nên $CM = CN$. $\triangle AMC$ và $\triangle ANC$ có: cạnh chung $AC$, $\widehat{MCA} = \widehat{NCA}$, $CM = CN$. Do đó $\triangle AMC = \triangle ANC$ (c.g.c), suy ra $\widehat{AMC} = \widehat{ANC} = 90^\circ$.

<figure class="thtt-fig">
<img src="{{ '/public/thtt/507/figures/hinh-07-t2-503-c2.svg' | relative_url }}" alt="Hình vẽ Bài T2/503 Cách 2">
<figcaption>Hình vẽ Bài T2/503 (Cách 2).</figcaption>
</figure>

*Cách 2.* Gọi $N$ là trung điểm của $BC$. Nối $AN, NH, NM$. Ta có $NA \perp BC$, $HM \parallel BC$ nên $NA \perp HM$ (1).

Vì $HE = CB$, $HM = \dfrac{1}{2}HE$, $NB = \dfrac{1}{2}CB$ nên $HM = NB$. Trong $\triangle HMN$ và $\triangle NBH$ có: cạnh chung $HN$, $\widehat{NHM} = \widehat{HNB}$ (so le trong, $HE \parallel BC$), $HM = NB$. Do đó $\triangle HMN = \triangle NBH$ (c.g.c), suy ra $\widehat{HNM} = \widehat{NHB}$. Hai đường thẳng $MN$ và $BH$ tạo với $NH$ hai góc so le trong $\widehat{HNM} = \widehat{NHB}$ nên $MN \parallel BH$. Tương tự, $MC \parallel NH$. Vì $MN \parallel BH$, $HA \perp BH$ nên $HA \perp MN$ (2).

Từ (1) và (2): $A$ là trực tâm của $\triangle HMN$. Do đó $MA \perp NH$ mà $MC \parallel NH$ nên $MA \perp MC$. Vậy $\widehat{AMC} = 90^\circ$.

*Nhận xét.* Trường hợp $\triangle ABC$ cân có góc $\widehat{A}$ tù hoặc vuông, ta vẫn có $\widehat{AMC} = 90^\circ$. Có 19 bạn có lời giải đúng. — *Nguyễn Hiệp*

## Bài T3/503

*Giải phương trình $x^2 - 3x + 1 = -\dfrac{\sqrt{3}}{3}\sqrt{x^4 + x^2 + 1}$.*

**Lời giải.** ĐK: $x^2 - 3x + 1 < 0$.

Vì $x^4 + x^2 + 1 = (x^4 + 2x^2 + 1) - x^2 = (x^2 + 1)^2 - x^2 = (x^2 - x + 1)(x^2 + x + 1)$ nên phương trình trong đầu bài có thể viết thành

$$3x^2 - 9x + 3 + \sqrt{(3x^2 - 3x + 3)(x^2 + x + 1)} = 0 \qquad (1).$$

Đặt $a = \sqrt{3x^2 - 3x + 3} > 0;\; b = \sqrt{x^2 + x + 1} > 0$. Ta có $3x^2 - 9x + 3 = 2(3x^2 - 3x + 3) - 3(x^2 + x + 1) = 2a^2 - 3b^2$.

Phương trình (1) trở thành $2a^2 - 3b^2 + ab = 0 \Leftrightarrow (a - b)(2a + 3b) = 0 \Leftrightarrow a = b$ (vì $2a + 3b > 0$).

Ta có: $a = b \Rightarrow 3x^2 - 3x + 3 = x^2 + x + 1 \Leftrightarrow 2(x - 1)^2 = 0 \Leftrightarrow x = 1$. Thử lại thấy $x = 1$ thỏa mãn điều kiện và phương trình. Vậy phương trình có nghiệm duy nhất $x = 1$.

*Nhận xét.* Điều then chốt của lời giải là các phân tích $x^4 + x^2 + 1 = (x^2 - x + 1)(x^2 + x + 1)$ và $x^2 - 3x + 1 = 2(x^2 - x + 1) - (x^2 + x + 1)$. Từ đó có thể đặt $t = \sqrt{\dfrac{x^2 - x + 1}{x^2 + x + 1}}$ để đưa về phương trình bậc 2: $2t^2 + \dfrac{\sqrt{3}}{3}t - 1 = 0$; hoặc chia hai vế cho $x \neq 0$ rồi đặt $t = x + \dfrac{1}{x}$ ($|t| \ge 2$) để được $t - 3 = -\dfrac{\sqrt{3}}{3}\sqrt{t^2 - 1}$; hoặc áp dụng BĐT Cauchy cho ba số dương $x^4, x^2, 1$ đi đến $(x - 1)^2 \le 0 \Rightarrow x = 1$. Có 6 bạn có bài giải tốt. — *Nguyễn Anh Dũng*

## Bài T4/503

*Cho nửa đường tròn tâm $O$ đường kính $AB = 2R$, $M$ là một điểm trên tia đối của tia $AB$. Vẽ cát tuyến $MCD$ đến đường tròn ($C$ nằm giữa $M$ và $D$). $AD$ cắt $BC$ tại $I$. Xác định vị trí của điểm $M$ biết tứ giác $MCIO$ nội tiếp.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/507/figures/hinh-08-t4-503.svg' | relative_url }}" alt="Hình vẽ Bài T4/503">
<figcaption>Hình vẽ Bài T4/503.</figcaption>
</figure>

**Lời giải.** Hạ $IE \perp AB$ tại $E$.

Vì tứ giác $MCIO$ nội tiếp nên $BI \cdot BC = BO \cdot BM$. Vì tứ giác $ACIE$ nội tiếp nên $BI \cdot BC = BE \cdot BA$. Suy ra $BO \cdot BM = BE \cdot BA$

$$\Leftrightarrow R(2R + MA) = (2R - AE)2R \Leftrightarrow 2R + MA = 4R - 2AE \Leftrightarrow MA + 2AE = 2R.$$

Lại có, tứ giác $MCIO$ nội tiếp nên $\widehat{IOM} = \widehat{ICD}$. Mà $\widehat{ICD} = \widehat{IAO} \Rightarrow \widehat{IOM} = \widehat{IAO}$, hay $\triangle IAO$ cân tại $I$. Suy ra $AE = EO$. Từ đó suy ra: $MA + R = 2R \Leftrightarrow MA = R$. Vậy nếu tứ giác $MCIO$ nội tiếp thì $MA = R$. Ngược lại, với $MA = R$ ta cũng dễ chứng minh được tứ giác $MCIO$ nội tiếp.

*Nhận xét.* Không có bạn nào tham gia giải bài toán trên. — *Nguyễn Thanh Hồng*

## Bài T5/503

*Cho $a, b, c$ là ba số thực thỏa mãn điều kiện: $(1 + a^2)(4 + b^2)(9 + c^2) \le 100$. Chứng minh rằng: $-4 \le 3ab + 2ac + bc \le 16$.*

**Lời giải.** *(Của các bạn gửi bài)* Bất đẳng thức cần chứng minh tương đương với $-10 \le 3ab + 2ac + bc - 6 \le 10$, tức là cần chứng minh $|3ab + 2ac + bc - 6| \le 10$. Để chứng minh điều này, hầu hết các bạn sử dụng bất đẳng thức Bunyakovsky:

$$\begin{aligned}
|3ab + 2ac + bc - 6| &= |3(ab - 2) + c(2a + b)| \\
&\le \sqrt{(9 + c^2)\left((ab - 2)^2 + (2a + b)^2\right)} \\
&= \sqrt{(9 + c^2)(a^2b^2 + 4a^2 + b^2 + 4)} \\
&= \sqrt{(9 + c^2)(1 + a^2)(4 + b^2)} \le 10.
\end{aligned}$$

Cũng có bạn chứng minh $(3ab + 2ac + bc - 6)^2 \le (9 + c^2)(1 + a^2)(4 + b^2)$ bằng cách khai triển và đưa về $0 \le (abc - 6a - 3b - 2c)^2$.

Có thể đặt câu hỏi sâu hơn là khi nào bất đẳng thức trở thành đẳng thức. Một số bạn nhận xét là bất đẳng thức $-4 \le 3ab + 2ac + bc \le 16$ có thể đạt dấu bằng bên trái (khi $a = -1, b = c = 1$ chẳng hạn) nhưng không bao giờ đạt được dấu bằng bên phải.

*Nhận xét.* Có 4 bạn có đáp số đúng. — *Vũ Đình Hòa*

## Bài T6/503

*Giải hệ phương trình:*

$$\begin{cases} \sqrt{x^2 + xy + y^2} + \sqrt{y^2 + yz + z^2} + \sqrt{z^2 + zx + x^2} = \sqrt{3}(x + y + z) & (1) \\ \sqrt{xyz} - (\sqrt{x} + \sqrt{y} + \sqrt{z}) + 2 = 0 & (2). \end{cases}$$

**Lời giải.** ĐK: $x \ge 0,\; y \ge 0,\; z \ge 0$.

Ta có $x^2 + xy + y^2 = \dfrac{3}{4}(x + y)^2 + \dfrac{1}{4}(x - y)^2 \ge \dfrac{3}{4}(x + y)^2$ (do $\dfrac{1}{4}(x - y)^2 \ge 0$). Suy ra

$$\sqrt{x^2 + xy + y^2} \ge \frac{\sqrt{3}}{2}(x + y) \qquad (3),$$

đẳng thức xảy ra khi $x = y$. Tương tự, ta có:

$$\sqrt{y^2 + yz + z^2} \ge \frac{\sqrt{3}}{2}(y + z) \quad (4), \qquad \sqrt{z^2 + zx + x^2} \ge \frac{\sqrt{3}}{2}(z + x) \quad (5).$$

Cộng theo vế của các bất đẳng thức (3), (4), (5) ta được BĐT:

$$\sqrt{x^2 + xy + y^2} + \sqrt{y^2 + yz + z^2} + \sqrt{z^2 + zx + x^2} \ge \sqrt{3}(x + y + z) \qquad (6).$$

Theo (1), dấu bằng ở BĐT (6) phải xảy ra nên dấu bằng ở các BĐT (3), (4), (5) cùng xảy ra, tức là $x = y = z$.

Thay $x = y = z$ vào (2) ta được:

$$\sqrt{x^3} - 3\sqrt{x} + 2 = 0 \Leftrightarrow (\sqrt{x} + 2)(\sqrt{x} - 1)^2 = 0 \Leftrightarrow (\sqrt{x} - 1)^2 = 0$$

(do $\sqrt{x} + 2 \ge 2$ với $x \ge 0$) $\Leftrightarrow x = 1$. Từ đó suy ra $x = y = z = 1$ (thỏa mãn ĐK).

Vậy hệ phương trình đã cho có nghiệm duy nhất $(x; y; z) = (1; 1; 1)$.

*Nhận xét.* Tuyên dương 14 bạn có lời giải tốt. — *Phạm Thị Bạch Ngọc*

## Bài T7/503

*Cho tam giác $ABC$, hãy chứng minh*

$$\tan\frac{A}{4} + \tan\frac{B}{4} + \tan\frac{C}{4} + \tan\frac{A}{4}\tan\frac{B}{4} + \tan\frac{B}{4}\tan\frac{C}{4} + \tan\frac{C}{4}\tan\frac{A}{4} \le 3(9 - 5\sqrt{3}).$$

*Đẳng thức xảy ra khi nào?*

**Lời giải.** Với mọi tam giác $ABC$ ta luôn có:

$$\tan\frac{A + B}{4} = \tan\frac{\pi - C}{4} \Leftrightarrow \frac{\tan\dfrac{A}{4} + \tan\dfrac{B}{4}}{1 - \tan\dfrac{A}{4}\tan\dfrac{B}{4}} = \frac{\tan\dfrac{\pi}{4} - \tan\dfrac{C}{4}}{1 + \tan\dfrac{\pi}{4}\tan\dfrac{C}{4}} = \frac{1 - \tan\dfrac{C}{4}}{1 + \tan\dfrac{C}{4}}$$

$$\Leftrightarrow \tan\frac{A}{4} + \tan\frac{B}{4} + \tan\frac{C}{4} + \tan\frac{A}{4}\tan\frac{B}{4} + \tan\frac{B}{4}\tan\frac{C}{4} + \tan\frac{C}{4}\tan\frac{A}{4} = 1 + \tan\frac{A}{4}\tan\frac{B}{4}\tan\frac{C}{4} \qquad (1).$$

Vì $0 < A, B, C < \pi$ nên $0 < \dfrac{A}{4}, \dfrac{B}{4}, \dfrac{C}{4} < \dfrac{\pi}{4}$, suy ra $0 < \tan\dfrac{A}{4}, \tan\dfrac{B}{4}, \tan\dfrac{C}{4} < 1$.

Theo BĐT Cauchy ta có:

$$\tan\frac{A}{4} + \tan\frac{B}{4} + \tan\frac{C}{4} \ge 3\sqrt[3]{\tan\frac{A}{4}\tan\frac{B}{4}\tan\frac{C}{4}} \qquad (2)$$

$$\tan\frac{A}{4}\tan\frac{B}{4} + \tan\frac{B}{4}\tan\frac{C}{4} + \tan\frac{C}{4}\tan\frac{A}{4} \ge 3\sqrt[3]{\tan^2\frac{A}{4}\tan^2\frac{B}{4}\tan^2\frac{C}{4}} \qquad (3).$$

Cộng từng vế (2) và (3) ta được:

$$\tan\frac{A}{4} + \tan\frac{B}{4} + \tan\frac{C}{4} + \tan\frac{A}{4}\tan\frac{B}{4} + \tan\frac{B}{4}\tan\frac{C}{4} + \tan\frac{C}{4}\tan\frac{A}{4} \ge 3x + 3x^2 \qquad (4)$$

(ở đây $x = \sqrt[3]{\tan\dfrac{A}{4}\tan\dfrac{B}{4}\tan\dfrac{C}{4}}$). Thay vế trái của (4) bằng vế phải của (1) ta được:

$$1 + x^3 \ge 3x + 3x^2 \Leftrightarrow (x + 1)(x^2 - 4x + 1) \ge 0 \qquad (5).$$

Do $0 < x < 1 \Rightarrow x + 1 > 0$. Vậy (5) $\Leftrightarrow x^2 - 4x + 1 \ge 0 \Leftrightarrow x \le 2 - \sqrt{3}$ hay

$$\sqrt[3]{\tan\frac{A}{4}\tan\frac{B}{4}\tan\frac{C}{4}} \le 2 - \sqrt{3} \Leftrightarrow \tan\frac{A}{4}\tan\frac{B}{4}\tan\frac{C}{4} \le (2 - \sqrt{3})^3 = 26 - 15\sqrt{3}$$

$$\Leftrightarrow 1 + \tan\frac{A}{4}\tan\frac{B}{4}\tan\frac{C}{4} \le 27 - 15\sqrt{3} = 3(9 - 5\sqrt{3}).$$

Dấu "=" xảy ra $\Leftrightarrow$ dấu "=" ở (2), (3) và (5) cùng xảy ra $\Leftrightarrow \tan\dfrac{A}{4} = \tan\dfrac{B}{4} = \tan\dfrac{C}{4} \Leftrightarrow \triangle ABC$ đều.

*Nhận xét.* Có 7 bạn có lời giải tốt. — *Trần Hữu Nam*

## Bài T8/503

*Cho tam giác $ABC$ nội tiếp đường tròn tâm $O$, các đường trung tuyến $AA_1, BB_1, CC_1$ lần lượt cắt $(O)$ tại $A_2, B_2, C_2$. Đặt $AB = c,\; BC = a,\; CA = b$. Chứng minh rằng*

$$\frac{A_1A_2}{a} + \frac{B_1B_2}{b} + \frac{C_1C_2}{c} \ge \frac{\sqrt{3}}{2}.$$

<figure class="thtt-fig">
<img src="{{ '/public/thtt/507/figures/hinh-09-t8-503.svg' | relative_url }}" alt="Hình vẽ Bài T8/503">
<figcaption>Hình vẽ Bài T8/503.</figcaption>
</figure>

**Lời giải.** Từ công thức đường trung tuyến $AA_1 = \dfrac{\sqrt{2(b^2 + c^2) - a^2}}{2}$ và $AA_1 \cdot A_1A_2 = BA_1 \cdot A_1C = \dfrac{a^2}{4}$, suy ra

$$A_1A_2 = \frac{a^2}{2\sqrt{2(b^2 + c^2) - a^2}}.$$

Tương tự có $B_1B_2 = \dfrac{b^2}{2\sqrt{2(a^2 + c^2) - b^2}};\; C_1C_2 = \dfrac{c^2}{2\sqrt{2(a^2 + b^2) - c^2}}$.

Sử dụng bất đẳng thức $xy \le \dfrac{x^2 + y^2}{2}$, ta thấy

$$\frac{A_1A_2}{a} = \frac{a^2}{2a\sqrt{2(b^2 + c^2) - a^2}} = \frac{\sqrt{3}}{2} \cdot \frac{a^2}{a\sqrt{3} \cdot \sqrt{2(b^2 + c^2) - a^2}} \ge \frac{\sqrt{3}}{2} \cdot \frac{a^2}{a^2 + b^2 + c^2}.$$

Tương tự: $\dfrac{B_1B_2}{b} \ge \dfrac{\sqrt{3}}{2} \cdot \dfrac{b^2}{a^2 + b^2 + c^2};\; \dfrac{C_1C_2}{c} \ge \dfrac{\sqrt{3}}{2} \cdot \dfrac{c^2}{a^2 + b^2 + c^2}$.

Do đó $\dfrac{A_1A_2}{a} + \dfrac{B_1B_2}{b} + \dfrac{C_1C_2}{c} \ge \dfrac{\sqrt{3}}{2}$ (đpcm). Đẳng thức xảy ra khi và chỉ khi $\triangle ABC$ đều.

*Nhận xét.* Có 14 bạn có lời giải tốt. — *Hồ Quang Vinh*

## Bài T9/503

*Cho $a, b, c$ là các số thực không âm thỏa mãn $a + b + c = \dfrac{4}{3}$. Chứng minh rằng*

$$3\left[a(a - 1)^2 + b(b - 1)^2 + c(c - 1)^2\right] \ge ab + bc + ca.$$

*Đẳng thức xảy ra khi nào?*

**Lời giải.** Ta có:

$$\begin{aligned}
3\left[a(a - 1)^2 + b(b - 1)^2 + c(c - 1)^2\right] &= 3\left[(a^3 + b^3 + c^3) - 2(a^2 + b^2 + c^2) + (a + b + c)\right] \\
&= 3\left[(a + b + c)(a^2 + b^2 + c^2 - ab - bc - ca) + 3abc - 2(a^2 + b^2 + c^2) + \frac{4}{3}\right] \\
&= 3\left\{\frac{2}{3}\left[3(a^2 + b^2 + c^2) - (a + b + c)^2\right] + 3abc - 2(a^2 + b^2 + c^2) + \frac{4}{3}\right\} \\
&= 9abc + \frac{4}{9} \qquad (1).
\end{aligned}$$

Do vai trò của $a, b, c$ trong bài toán là như nhau, không mất tính tổng quát ta giả sử $a$ là số lớn nhất trong ba số đó. Ta có: $3a \ge a + b + c = \dfrac{4}{3} \Rightarrow a \ge \dfrac{4}{9}$; và

$$9abc + \frac{4}{9} - (ab + bc + ca) = (9a - 1)bc + \frac{4}{9} - a(b + c) = (9a - 1)bc + \frac{4}{9} - a\left(\frac{4}{3} - a\right) = (9a - 1)bc + \left(a - \frac{2}{3}\right)^2 \ge 0 \qquad (2)$$

(do $b, c \ge 0,\; 9a - 1 \ge 4 - 1 > 0$). Từ (1) và (2) ta suy ra đpcm.

Đẳng thức xảy ra khi và chỉ khi $a - \dfrac{2}{3} = 0;\; bc = 0 \Leftrightarrow a = \dfrac{2}{3}$ và $(b, c) \in \left\{\left(\dfrac{2}{3}, 0\right), \left(0, \dfrac{2}{3}\right)\right\}$, tức là $(a, b, c)$ là một hoán vị của $\left(\dfrac{2}{3}; \dfrac{2}{3}; 0\right)$.

*Nhận xét.* Có 8 bạn có lời giải tốt. — *Nguyễn Minh Đức*

## Bài T10/503

*Tìm tất cả các cặp số nguyên dương $(n; k)$ sao cho: $(n + 1)(n + 2)\cdots(n + k) - k$ là số chính phương.*

**Lời giải.** *(Của bạn Lê Ngọc Hoa, 11A, THPT chuyên Vĩnh Phúc, Vĩnh Phúc).* Xét các trường hợp sau:

1) $k \ge 5$. Đặt $k = a + 4\; (a \in \mathbb{N},\; a \ge 1)$. Giả sử $(n + 1)(n + 2)\cdots(n + k) - k = b^2\; (b \in \mathbb{Z})$

$$\Leftrightarrow (n + 1)\cdots(n + a)(n + a + 1)\cdots(n + a + 4) - a = b^2 + 4 \qquad (1).$$

Vì $(n + 1)\cdots(n + a)$ là tích $a$ số liên tiếp, $(n + a + 1)\cdots(n + a + 4)$ là tích của $4$ số liên tiếp nên $a \mid (n + 1)\cdots(n + a)$ và $4 \mid (n + a + 1)\cdots(n + a + 4)$. Suy ra $4a \mid (n + 1)\cdots(n + a + 4)$ (2).

Từ (1) và (2) suy ra $4ac - a = b^2 + 4\; (c \in \mathbb{N}^*) \Leftrightarrow a(4c - 1) = b^2 + 4$. Vì $4c - 1 \equiv 3 \pmod 4$ nên $4c - 1$ có ước nguyên tố $p$ có dạng $p = 4t + 3\; (t \in \mathbb{N}^*,\; p \ge 3)$. Do đó $p \mid b^2 + 4 = b^2 + 2^2$. Vì $p \equiv 3 \pmod 4$ suy ra $p \mid 2$ (vô lý).

2) $k = 4$. Khi đó: $(n + 1)(n + 2)(n + 3)(n + 4) - 4 = (n^2 + 5n + 4)(n^2 + 5n + 6) - 4 = (d + 4)(d + 6) - 4 = d^2 + 10d + 20$ (ở đây $d = n^2 + 5n$). Vì $(d + 4)^2 < d^2 + 10d + 20 < (d + 5)^2$ nên $d^2 + 10d + 20$ không phải là số chính phương.

3) $k = 3$. Xét $n \ge 2$. Giả sử $(n + 1)(n + 2)(n + 3) - 3 = m^2$. Do $\text{VT}$ lẻ nên $m$ lẻ. Đặt $m = 2b + 1$. Suy ra $(n + 1)(n + 2)(n + 3) = 4(b^2 + b + 1)$.

$\text{VT}$ là tích của 3 số liên tiếp nên tồn tại số nguyên tố $q$ có dạng $q = 3u + 2\; (u \in \mathbb{N}^*)$ và $q \mid (n + 1)(n + 2)(n + 3) \Rightarrow q \mid 4(b^2 + b + 1) \Rightarrow q \mid b^2 + b + 1 \Rightarrow q \mid b^3 - 1 \Rightarrow b^3 \equiv 1 \pmod q \Rightarrow b^{3u} \equiv 1 \pmod q \Rightarrow b^{q - 1} \equiv b \pmod q$ *(với $3u = q - 2$, nhân thêm $b$ được $b^{q-1} \equiv b$, mà theo định lý Fermat nhỏ $b^{q-1} \equiv 1 \pmod q$)*. Suy ra $b \equiv 1 \pmod q \Rightarrow q \mid b^2 + b + 1 \equiv 3 \pmod q \Rightarrow q = 3$, vô lý vì $q = 3u + 2 \ge 5$. Với $n = 1$ thì $2 \cdot 3 \cdot 4 - 3 = 21$ không là số chính phương *(nguyên bản ghi $n = 2$ là $21$)*.

4) $k = 2$. Giả sử $(n + 1)(n + 2) - 2 = s^2$. Suy ra $(n + 1)(n + 2) = s^2 + 2 \Rightarrow (2n + 3)^2 = 4s^2 + 9 \Rightarrow (2n + 3 - 2s)(2n + 3 + 2s) = 9$. Mà $2n + 3 + 2s > 3$ nên suy ra $\begin{cases} 2n + 3 - 2s = 1 \\ 2n + 3 + 2s = 9 \end{cases} \Rightarrow \begin{cases} n = 1 \\ s = 2. \end{cases}$ Vậy $k = 2,\; n = 1$ thỏa mãn.

5) $k = 1$. Khi đó $(n + 1) - 1 = n$. Lúc này $n$ phải là số chính phương.

**Đáp số:** $(n, k) = (1, 2)$ hoặc $(n, k) = (a^2, 1)$.

*Nhận xét.* Ngoài bạn Lê Ngọc Hoa chỉ có bạn Nguyễn Đăng Khoa (Phú Thọ) giải đúng với cách khác. — *Đặng Hùng Thắng*

## Bài T11/503

*Tìm tất cả các hàm số $f(x)$ liên tục trên đoạn $[a; b]$, có đạo hàm trên khoảng $(a; b)$ và thỏa mãn $f'(x) \le \dfrac{f(b) - f(a)}{b - a},\; \forall x \in (a; b)$, trong đó $a, b$ là các số thực cho trước và $a < b$.*

**Lời giải.** Giả sử $f(x)$ là hàm cần tìm. Đặt $K = \dfrac{f(b) - f(a)}{b - a}$ $(*)$.

Xét hàm số $g(x) = f(x) - K(x - a)$ thì $g(x)$ cũng xác định trên $[a; b]$ và có đạo hàm trên $(a; b)$. Ta có: $g'(x) = f'(x) - K \le 0,\; \forall x \in (a; b)$ (do $(*)$). Do đó $g(x)$ không tăng trên $[a; b]$.

Từ $(*)$ suy ra $g(a) = g(b)\; (= f(a))$. Do đó $g(x)$ phải là hàm hằng, tức là:

$$g(x) = f(x) - K(x - a) = C_1,\; \forall x \in [a; b] \Rightarrow f(x) = Kx + C,\; \forall x \in [a; b] \quad (C = C_1 - Ka) \qquad (**).$$

Thử lại ta thấy hàm $f(x)$ xác định bởi $(**)$ thỏa mãn các điều kiện của đề bài.

*Nhận xét.* Rất tiếc là không có bạn nào giải được bài này. — *Như Hoàng*

## Bài T12/503

*Cho đường tròn tâm $O$ và điểm $K$ nằm ngoài đường tròn. Từ $K$ kẻ các tiếp tuyến $KI, KJ$ với đường tròn ($I, J$ là các tiếp điểm). Trên tia đối của tia $IO$ lấy điểm $O'$ bất kỳ, vẽ đường tròn tâm $O'$ bán kính $O'J$ cắt đường tròn $(O)$ tại điểm thứ hai $A$. $AI$ cắt đường tròn $(O')$ tại $D$ khác $A$. Một đường thẳng qua $K$ vuông góc với $O'D$ cắt đường tròn $(O')$ tại $B$ và $C$. Chứng minh rằng $I$ là tâm đường tròn nội tiếp tam giác $ABC$.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/507/figures/hinh-10-t12-503.svg' | relative_url }}" alt="Hình vẽ Bài T12/503">
<figcaption>Hình vẽ Bài T12/503.</figcaption>
</figure>

**Lời giải.** *(Theo bạn Nguyễn Đăng Khoa, 10T, THPT chuyên Hùng Vương, TP Việt Trì, Phú Thọ).* Trước hết xin phát biểu không chứng minh hai bổ đề quen thuộc.

- **Bổ đề 1** *(Định lí con bướm)*. Cho tứ giác $ABCD$ nội tiếp đường tròn $(O)$. $I$ là giao điểm của $AC$ và $BD$. Đường thẳng qua $I$ vuông góc với $OI$ theo thứ tự cắt $AB, CD$ tại $K, L$. Khi đó $IK = IL$.
- **Bổ đề 2.** Cho tam giác $ABC$, $(O)$ là đường tròn ngoại tiếp. $D$ là giao điểm thứ hai của $(O)$ và phân giác của góc $\widehat{BAC}$. Điểm $I$ thuộc đoạn $AD$ sao cho $DI = DB = DC$. Khi đó $I$ là tâm đường tròn nội tiếp tam giác $ABC$.

Trở lại giải bài toán T12/503. Gọi $(D)$ là đường tròn tâm $D$ bán kính $DI$; $B', C'$ theo thứ tự là các giao điểm của $(D)$ và các cung $\wideparen{ABD}, \wideparen{ACD}$ của $(O')$; $E, F$ theo thứ tự là giao điểm thứ hai của $IB', IC'$ và $(O')$; $L$ là giao điểm của $IK$ và $EF$; $K'$ là giao điểm của $IK$ và $B'C'$.

Dễ thấy $\triangle IDB' \backsim \triangle IEA;\; \triangle IDC' \backsim \triangle IFA$. Từ đó, chú ý rằng $DI = DB';\; DI = DC'$, suy ra $EI = EA;\; FI = FA$. Do đó $EF$ là trung trực của $IA$.

Từ đó, chú ý rằng $LI \equiv KI$ tiếp xúc với $(O)$, suy ra $LA$ tiếp xúc với $(O)$. Vậy, chú ý rằng $IO \equiv O'O$ là trung trực của $AJ$ và $KI, KJ$ tiếp xúc với $(O)$, ta có $IO$ là trung trực của $LK$. Do đó $I$ là trung điểm của $LK$.

Áp dụng bổ đề 1 cho tứ giác $B'C'EF$, ta có $I$ là trung điểm của $LK'$. Vậy $K' \equiv K$. Kết hợp với $B'C' \perp O'D;\; BC \perp O'D$, suy ra $B'C' \equiv BC$. Do đó $B' \equiv B;\; C' \equiv C$. Vậy $DI = DB = DC$. Do đó, theo bổ đề 2, $I$ là tâm đường tròn nội tiếp tam giác $ABC$ (đpcm).

*Nhận xét.* Bài toán này tương đối khó, ngoài bạn Khoa chỉ có bạn Nguyễn Tất Đạt (Bắc Ninh) tham gia giải. — *Nguyễn Minh Hà*

## Bài L1/503

*Cho hai dao động điều hòa cùng phương với các phương trình lần lượt là $x_1 = A_1\cos\left(\omega t + \dfrac{\pi}{4}\right)$ (cm) và $x_2 = A_2\cos\left(\omega t - \dfrac{\pi}{6}\right)$ (cm). Phương trình của dao động tổng hợp từ hai dao động này là $x = 4\cos(\omega t + \varphi)$ (cm). Khi $(A_1 + A_2)$ có giá trị cực đại thì giá trị của $\varphi$ là bao nhiêu?*

**Lời giải.** Áp dụng định lý hàm số sin ta có:

$$\frac{A_1}{\sin(30^\circ + \varphi)} = \frac{A_2}{\sin(45^\circ - \varphi)} = \frac{A}{\sin 105^\circ}.$$

Suy ra:

$$A_1 + A_2 = \frac{A}{\sin 105^\circ}\left[\sin(30^\circ + \varphi) + \sin(45^\circ - \varphi)\right] = \frac{8}{\sin 105^\circ}\sin(37{,}5^\circ)\cos(\varphi - 7{,}5^\circ).$$

Do đó $(A_1 + A_2)$ cực đại khi $\varphi = 7{,}5^\circ = \dfrac{\pi}{24}$.

*Nhận xét.* Bạn Lê Như Minh (12 Toán 2, THPT chuyên Quốc học Huế) có lời giải đúng. — *Nguyễn Xuân Quang*

## Bài L2/503

*Đặt điện áp xoay chiều có giá trị hiệu dụng không đổi nhưng tần số góc $\omega$ thay đổi được vào hai đầu đoạn mạch $AB$ mắc nối tiếp gồm cuộn dây thuần cảm có độ tự cảm $L$, điện trở $R$ và tụ điện có điện dung $C$. Hình vẽ dưới là đồ thị biểu diễn sự phụ thuộc của điện áp hiệu dụng trên cuộn cảm thuần $L$ theo giá trị tần số góc $\omega$. Công suất cực đại mà mạch tiêu thụ là $100\text{ W}$. Lần lượt cho $\omega = x$, $\omega = y$ và $\omega = z$ thì mạch $AB$ tiêu thụ công suất lần lượt là $\mathscr{P}_1$, $\mathscr{P}_2$ và $\mathscr{P}_3$. Nếu $(\mathscr{P}_1 + \mathscr{P}_3 = 195\text{ W})$ thì $\mathscr{P}_2$ có giá trị bằng bao nhiêu?*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/507/figures/hinh-11-l2-503.svg' | relative_url }}" alt="Đồ thị biểu diễn sự phụ thuộc của điện áp hiệu dụng U_L theo tần số góc ω">
<figcaption>Đồ thị $U_L$ theo $\omega$ (Bài L2/503).</figcaption>
</figure>

**Lời giải.** Từ đồ thị, ta thấy $x$ và $z$ là hai giá trị của tần số góc cho cùng $U_L = kU_{L\max}$, với $k = 0{,}75$. Mặt khác ta có:

$$U_L = \frac{U \cdot \omega L}{\sqrt{R^2 + \left(\omega L - \dfrac{1}{\omega C}\right)^2}} = \frac{U \cdot \omega L}{\sqrt{\dfrac{1}{\omega^2 C^2} + \left(R^2 - \dfrac{2L}{C}\right) + \omega^2 L^2}} = \frac{U}{\sqrt{\dfrac{1}{\omega^4 C^2 L^2} + \left(R^2 - \dfrac{2L}{C}\right)\dfrac{1}{\omega^2 L^2} + 1}}.$$

Đặt $X = \dfrac{1}{\omega^2}$, ta có:

$$U_L = \frac{U}{\sqrt{\dfrac{1}{C^2 L^2}X^2 + \left(R^2 - \dfrac{2L}{C}\right)\dfrac{1}{L^2}X + 1}}.$$

Nhận thấy biểu thức trong căn ở mẫu số có dạng $aX^2 + bX + c$. Nên $U_{L\max}$ khi $X_{\text{đỉnh}} = -\dfrac{b}{2a}$ và $X_1 + X_2 = -\dfrac{b}{a} \Rightarrow X_{\text{đỉnh}} = \dfrac{1}{2}(X_1 + X_2) \Rightarrow \dfrac{1}{\omega_2^2} = \dfrac{1}{2}\left(\dfrac{1}{\omega_1^2} + \dfrac{1}{\omega_3^2}\right)$.

Từ đó $\dfrac{2}{\omega_2^2} = \dots \Rightarrow I_1^2 + I_3^2 = 2k^2 I_2^2 \Rightarrow (I_1^2 + I_3^2)R = 2k^2 I_2^2 R \Rightarrow \mathscr{P}_1 + \mathscr{P}_3 = 2k^2 \mathscr{P}_2$

$$\Rightarrow \mathscr{P}_2 = \frac{\mathscr{P}_1 + \mathscr{P}_3}{2k^2} = \frac{195}{2 \cdot 0{,}75^2} \approx 173{,}3\text{ W} \quad (\text{tạp chí ghi } 173\text{ W}).$$

*Nhận xét.* Rất tiếc vì không bạn nào có lời giải đúng cho đề ra kỳ này! — *Đinh Thị Thái Quỳnh*
