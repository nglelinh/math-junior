---
layout: thtt_article
title: "Giải bài kỳ trước (T1/524 – T12/524, L1/524 – L2/524)"
slug: "08-giai-bai-ky-truoc-524"
section: "Giải bài kỳ trước"
author: "Nhiều tác giả"
issue: 528
month: 6
year: 2021
magazine_pages: "24–33"
pages: "24–33"
lang: vi
permalink: /thtt/528/08-giai-bai-ky-truoc-524/
---

<figure class="thtt-fig thtt-sec-banner">
  <img src="{{ '/public/thtt/528/photos/sec-giai-bai.webp' | relative_url }}" alt="Giải bài kỳ trước">
</figure>

## Bài T1/524

**Đề bài.** Tìm các số nguyên tố $x, y$ thỏa mãn $x^2 - 2y^2 - 1 = 0$.

**Lời giải.** Với các số nguyên dương $x, y$ từ $x^2 = 2y^2 + 1$ $(1)$ ta thấy ngay $x^2$ là số lẻ nên $x$ là số lẻ. Đặt $x = 2k + 1$ với số nguyên $k \ge 0$.

Từ $x^2 = (2k+1)^2 = 4k^2 + 4k + 1 = 4k(k+1) + 1$, thay vào $(1)$ được $4k(k+1) + 1 = 2y^2 + 1$, hay là $2k(k+1) = y^2$, suy ra $y^2$ là số chẵn nên $y$ là số chẵn. Do $y$ là số nguyên tố nên $y = 2$, thay vào $(1)$ được $x^2 = 9$, suy ra $x = 3$. Bài toán có nghiệm là $x = 3, y = 2$.

**Nhận xét.**
1. Có thể chứng minh bằng quy nạp rằng nghiệm nguyên dương $(x_n, y_n)$ của phương trình Pell $(1)$ có dạng $x_{n+1} = 3x_n + 4y_n$ và $y_{n+1} = 2x_n + 3y_n$ với $n = 1, 2, \dots$, nghiệm nhỏ nhất là $x_1 = 3, y_1 = 2$. Như thế phương trình $(1)$ có các nghiệm $x_1 = 3, y_1 = 2$; $x_2 = 17, y_2 = 12$; $x_3 = 99, y_3 = 70, \dots$
2. Nhiều bạn đọc ở Bắc Ninh, Nghệ An, Hà Tĩnh, Quảng Ngãi gửi lời giải đúng.

*NGUYỄN VIỆT HẢI*

---

## Bài T2/524

**Đề bài.** Cho tam giác $ABC$ ($AB < BC$), các tia phân giác của các góc $BAC, ABC$ cắt nhau tại $I$. Vẽ $ID$ vuông góc với $AB$ tại $D$, $IE$ vuông góc với $AC$ tại $E$. Gọi $M, N$ lần lượt là trung điểm của $BC, AC$. $K$ là giao điểm của $DE$ và $MN$. Chứng minh rằng ba điểm $B, I, K$ thẳng hàng.

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/528/figures/fig-08-1.svg' | relative_url }}" alt="Hình vẽ Bài T2/524">
  <figcaption>Hình vẽ Bài T2/524</figcaption>
</figure>

Lời giải của ta cho trường hợp $AC \ge AB$, trong trường hợp $AC \le AB$ lời giải hoàn toàn tương tự.

Do điểm $I$ nằm trên tia phân giác của các góc $\widehat{BAC}, \widehat{ABC}$ cho nên $I$ cách đều $AB$ và $AC$, và $I$ cách đều $BC$ và $BA$. Suy ra $I$ cách đều cả ba cạnh của tam giác $ABC$. Hạ $IF$ vuông góc với $BC$ tại $F$ *(bản in ghi nhầm là $AC$)*. Dễ thấy tam giác $ADE$ cân tại $A$, tam giác $BDF$ cân tại $B$, tam giác $CFE$ cân tại $C$. Từ đó tính được dễ dàng:

$$AE + AD = AB + AC - (BD + CE) = AB + AC - BC.$$

Do $AE = AD$, suy ra:

$$AE = AD = \frac{AB + AC - BC}{2}.$$

Do tam giác $ADE$ cân tại $A$ và do đường trung bình $MN$ song song với cạnh $AB$, cho nên dễ thấy tam giác $NEK$ cân tại $N$. Lưu ý là theo định lý đường trung bình, ta có $MN = \frac{AB}{2}$. Từ đó có:

$$MK = MN + NK = MN + NE = \frac{AB}{2} + (NA - AE) = \frac{AB}{2} + \left(\frac{AC}{2} - \frac{AB + AC - BC}{2}\right) = \frac{BC}{2}.$$

Suy ra $MK = MB$. Từ đó, ta có tam giác $MBK$ cân tại $M$, cho nên có $\widehat{KBM} = \widehat{BKM}$. Vì $MN$ song song với $AB$, cho nên ta có $\widehat{BKM} = \widehat{KBA}$, do đó $\widehat{KBM} = \widehat{KBA}$, nghĩa là $K$ nằm trên phân giác của góc $\widehat{ABC}$. Vậy ba điểm $B, I, K$ thẳng hàng.

**Nhận xét.** Chỉ có hai bạn gửi lời giải đúng: *Nguyễn Ngọc Diệp* (Điện Biên) và *Hoàng Tuấn Anh* (Hà Nội).

*VŨ ĐÌNH HÒA*

---

## Bài T3/524

**Đề bài.** Tìm tất cả các cặp số nguyên $(x; y)$ thỏa mãn phương trình

$$2025^x = y^3 + 3y^2 + 2y + 6.$$

**Lời giải.** Nếu $x < 0$ thì $0 < 2025^x < 1$ và $y^3 + 3y^2 + 2y + 6$ là số nguyên nên phương trình không thỏa mãn.

Nếu $x \ge 0$, $x \in \mathbb{Z}$ thì $\text{VT} = 2025^x$ là một số lẻ. Mặt khác ta có:

$$\text{VP} = y^3 + 3y^2 + 2y + 6 = (y+3)(y^2+2).$$

- Nếu $y$ là số nguyên lẻ thì $y+3$ là số chẵn.
- Nếu $y$ là số nguyên chẵn thì $y^2+2$ là số chẵn.

Nghĩa là với mọi số nguyên $y$, $\text{VP} = (y+3)(y^2+2)$ là một số chẵn, phương trình không thỏa mãn. Vậy phương trình đã cho không có nghiệm nguyên.

**Nhận xét.** Điều then chốt của lời giải là chứng minh $\text{VP} = (y+3)(y^2+2)$ là một số chẵn. Có thể thay $\text{VT} = a^x$ với $a$ là số nguyên lẻ bất kỳ, tính chất của bài toán không thay đổi. Nhiều bạn đọc ở Nghệ An, Hà Tĩnh có lời giải tốt.

*NGUYỄN ANH DŨNG*

---

## Bài T4/524

**Đề bài.** Cho tam giác $ABC$ có đường cao $AH$, đường tròn tâm $I$ nội tiếp tam giác tiếp xúc với $BC, CA, AB$ lần lượt tại $D, E, F$. Gọi $G$ là giao điểm của $EF$ và $BI$, $P$ là giao điểm của $AI$ và $FD$. Chứng minh rằng $GD$ vuông góc với $HP$.

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/528/figures/fig-08-2.svg' | relative_url }}" alt="Hình vẽ Bài T4/524">
  <figcaption>Hình vẽ Bài T4/524</figcaption>
</figure>

Ta có $AE = AF$, nên $\widehat{GEC} = \widehat{AEF} = 90^\circ - \frac{\widehat{BAC}}{2}$.

Lại có $\widehat{GIC} = \widehat{IBC} + \widehat{ICB} = 90^\circ - \frac{\widehat{BAC}}{2}$, suy ra tứ giác $IEGC$ nội tiếp.

Tương tự, tứ giác $IDPC$ nội tiếp, suy ra các điểm $I, D, P, C, G, E$ cùng thuộc đường tròn đường kính $IC$. Từ đó ta có $\widehat{APC} = \widehat{AHC} = 90^\circ$, nên tứ giác $AHPC$ nội tiếp.

Suy ra $\widehat{PHC} = \widehat{PAC} = \frac{\widehat{BAC}}{2}$ $(1)$.

Mặt khác, tứ giác $CDEG$ nội tiếp nên $\widehat{CDG} = \widehat{CEG} = 90^\circ - \frac{\widehat{BAC}}{2}$ $(2)$.

Gọi $K = GD \cap PH$. Từ $(1)$ và $(2)$ suy ra: $\widehat{HDK} + \widehat{DHK} = 90^\circ$. Do đó $\widehat{DKH} = 90^\circ$. Vậy $DG \perp HP$.

**Nhận xét.** Các bạn *Ngô Thị An Bình* (Nghệ An), *Trần Minh Tú* (Hà Nội), *Lê Tuấn Nghĩa* (Hưng Yên) có lời giải tốt.

*NGUYỄN THANH HỒNG*

---

## Bài T5/524

**Đề bài.** Cho $a, b, c, d$ là các số nguyên dương thỏa mãn $ab = cd$ và $c > a$, $d > a$. Chứng minh rằng: $\sqrt{b} - \sqrt{a} \ge 1$.

**Lời giải.** Từ giả thiết ta suy ra $b > c$, $b > d$. Do đó $b - a > \lvert c - d \rvert$. Suy ra:

$$\begin{aligned}
(b-a)^2 &> (c-d)^2 \\
\implies (b-a)^2 + 4ab &> (c-d)^2 + 4cd \\
\implies (b+a)^2 &> (c+d)^2 \\
\implies b+a &> c+d \implies b+a \ge c+d+1 \quad (\text{vì } a, b, c, d \text{ là các số nguyên}) \\
\implies b+a - 2\sqrt{ab} &\ge c+d - 2\sqrt{cd} + 1 \\
\implies (\sqrt{b} - \sqrt{a})^2 &\ge (\sqrt{c} - \sqrt{d})^2 + 1 \ge 1 \\
\implies \sqrt{b} - \sqrt{a} &\ge 1.
\end{aligned}$$

Dấu bằng $\sqrt{b} - \sqrt{a} = 1$ xảy ra khi và chỉ khi $\begin{cases} c = d \\ ab = cd \\ \sqrt{b} - \sqrt{a} = 1. \end{cases}$

Chú ý $\sqrt{b} + \sqrt{a} = b - a \in \mathbb{Z} \implies \sqrt{a}, \sqrt{b} \in \mathbb{Z} \implies a = k^2, b = (k+1)^2, c = d = k(k+1)$ ($k \in \mathbb{N}^*$).

**Nhận xét.** Đây là bài toán bất đẳng thức của số nguyên hay. Nhiều bạn ở Hưng Yên, Hà Nội, Hà Tĩnh có lời giải tốt.

*NGUYỄN MINH ĐỨC*

---

## Bài T6/524

**Đề bài.** Giải hệ phương trình:

$$\begin{cases}
x^3 + y^3 + 3y = x^2 + 2y^2 + x + 8 \\
y^3 + z^3 + 3z = y^2 + 2z^2 + y + 8 \\
z^3 + x^3 + 3x = z^2 + 2x^2 + z + 8.
\end{cases}$$

**Lời giải.** Hệ phương trình đã cho tương đương với

$$\begin{cases}
x^3 - x^2 - x - 2 = -y^3 + 2y^2 - 3y + 6 \\
y^3 - y^2 - y - 2 = -z^3 + 2z^2 - 3z + 6 \\
z^3 - z^2 - z - 2 = -x^3 + 2x^2 - 3x + 6
\end{cases}
\iff
\begin{cases}
(x-2)(x^2+x+1) = (2-y)(y^2+3) & (1) \\
(y-2)(y^2+y+1) = (2-z)(z^2+3) & (2) \\
(z-2)(z^2+z+1) = (2-x)(x^2+3) & (3).
\end{cases}$$

Nhận thấy $x^2 + x + 1 = \left(x + \frac{1}{2}\right)^2 + \frac{3}{4} > 0$; tương tự $y^2 + y + 1 > 0$, $z^2 + z + 1 > 0$ với mọi $x, y, z$. Hơn nữa $x^2 + 3 > 0$, $y^2 + 3 > 0$, $z^2 + 3 > 0$ với mọi $x, y, z$.

*Cách 1.* Giả sử $x > 2$ thì vế trái của $(1)$ là số dương, nên vế phải của $(1)$ cũng phải là số dương, suy ra $y < 2$. Từ $y < 2$ thì vế trái của $(2)$ là số âm, nên vế phải của $(2)$ cũng phải là số âm, suy ra $z > 2$. Từ $z > 2$ thì vế trái của $(3)$ là số dương, nên vế phải của $(3)$ cũng phải là số dương, suy ra $x < 2$. Điều này mâu thuẫn với giả sử đặt ra.

Lập luận tương tự, với $x < 2$ cũng dẫn đến điều vô lí. Vậy $x = 2$. Với $x = 2$, thay vào phương trình $(1)$ và $(3)$ tìm được $y = 2$; $z = 2$. Vậy hệ phương trình đã cho có nghiệm duy nhất $(x, y, z) = (2; 2; 2)$.

*Cách 2.* Nhân theo vế ba phương trình $(1), (2), (3)$, ta được:

$$(x-2)(y-2)(z-2)(x^2+x+1)(y^2+y+1)(z^2+z+1) = (2-x)(2-y)(2-z)(x^2+3)(y^2+3)(z^2+3)$$

$$\iff (x-2)(y-2)(z-2)\left[(x^2+x+1)(y^2+y+1)(z^2+z+1) + (x^2+3)(y^2+3)(z^2+3)\right] = 0$$

$$\iff (x-2)(y-2)(z-2) = 0.$$

Do vai trò $x, y, z$ như nhau, ta chỉ cần xét $x - 2 = 0$, suy ra $x = 2$. Thay vào $(1)$ và $(3)$, ta tìm được $y = 2$, $z = 2$.

**Nhận xét.** Tuyên dương nhiều bạn ở Hà Nội, Bắc Ninh, Hưng Yên, Hà Tĩnh, Quảng Bình, Phú Yên có lời giải tốt.

*PHẠM THỊ BẠCH NGỌC*

---

## Bài T7/524

**Đề bài.** Cho các số thực $a, b, c > \frac{1}{2}$. Chứng minh rằng

$$\frac{1}{2a-1} + \frac{1}{2b-1} + \frac{1}{2c-1} + \frac{4ab}{1+ab} + \frac{4bc}{1+bc} + \frac{4ca}{1+ca} \ge 9 \quad (1).$$

**Lời giải** *(của bạn Nguyễn Huy Hoàng, THPT chuyên Lê Quý Đôn, Bình Định và nhiều bạn)*.

Do $a, b, c > \frac{1}{2} > 0$ nên $1 + ab \ge 2\sqrt{ab}$. Suy ra:

$$\frac{4ab}{1+ab} = 4 - \frac{4}{1+ab} \ge 4 - \frac{2}{\sqrt{ab}}.$$

Tương tự: $\frac{4bc}{1+bc} = 4 - \frac{4}{1+bc} \ge 4 - \frac{2}{\sqrt{bc}}$; $\frac{4ca}{1+ca} = 4 - \frac{4}{1+ca} \ge 4 - \frac{2}{\sqrt{ca}}$.

Cộng vế với vế ba bất đẳng thức trên và sử dụng bất đẳng thức $AB + BC + CA \le A^2 + B^2 + C^2$, ta được:

$$\frac{4ab}{1+ab} + \frac{4bc}{1+bc} + \frac{4ca}{1+ca} \ge 12 - 2\left(\frac{1}{\sqrt{ab}} + \frac{1}{\sqrt{bc}} + \frac{1}{\sqrt{ca}}\right) \ge 12 - 2\left(\frac{1}{a} + \frac{1}{b} + \frac{1}{c}\right) \quad (2).$$

Mặt khác, vì với mọi $a > \frac{1}{2}$ ta có:

$$\frac{a}{2a-1} \ge \frac{1}{a} \iff \frac{a^2-2a+1}{a(2a-1)} \ge 0 \iff \frac{(a-1)^2}{a(2a-1)} \ge 0$$

nên bất đẳng thức $\frac{a}{2a-1} \ge \frac{1}{a}$ đúng. Tương tự, với mọi $b, c > \frac{1}{2}$, có $\frac{b}{2b-1} \ge \frac{1}{b}$; $\frac{c}{2c-1} \ge \frac{1}{c}$. Cộng vế với vế ba bất đẳng thức này ta được:

$$1 + \frac{1}{2a-1} + 1 + \frac{1}{2b-1} + 1 + \frac{1}{2c-1} = \frac{2a}{2a-1} + \frac{2b}{2b-1} + \frac{2c}{2c-1} \ge 2\left(\frac{1}{a} + \frac{1}{b} + \frac{1}{c}\right) \quad (3).$$

Cộng $(2)$ và $(3)$ ta được $(1)$. Dấu bằng xảy ra khi và chỉ khi $a = b = c = 1$.

**Nhận xét.** Đây là bài chứng minh bất đẳng thức tương đối quen thuộc, rất nhiều bạn đọc trên cả nước gửi lời giải đúng.

*TẠ DUY PHƯỢNG*

---

## Bài T8/524

**Đề bài.** Cho tam giác $ABC$. Chứng minh rằng

$$\cos^2\frac{A}{2} + \cos^2\frac{B}{2} + \cos^2\frac{C}{2} \ge 18\sin\frac{A}{2}\sin\frac{B}{2}\sin\frac{C}{2}.$$

**Lời giải.** Sử dụng công thức hạ bậc, ta có:

$$\begin{aligned}
\cos^2\frac{A}{2} + \cos^2\frac{B}{2} + \cos^2\frac{C}{2} &= \frac{1+\cos A}{2} + \frac{1+\cos B}{2} + 1 - \sin^2\frac{C}{2} \\
&= 2 + \frac{1}{2}(\cos A + \cos B) - \sin^2\frac{C}{2} \\
&= 2 + \sin\frac{C}{2}\cos\frac{A-B}{2} - \sin^2\frac{C}{2} \\
&= 2 + \sin\frac{C}{2}\left(\cos\frac{A-B}{2} - \cos\frac{A+B}{2}\right) \\
&= 2 + 2\sin\frac{A}{2}\sin\frac{B}{2}\sin\frac{C}{2}.
\end{aligned}$$

Áp dụng bất đẳng thức quen thuộc $\sin\frac{A}{2}\sin\frac{B}{2}\sin\frac{C}{2} \le \frac{1}{8}$, ta được:

$$\cos^2\frac{A}{2} + \cos^2\frac{B}{2} + \cos^2\frac{C}{2} = 2 + 2\sin\frac{A}{2}\sin\frac{B}{2}\sin\frac{C}{2} \ge 16\sin\frac{A}{2}\sin\frac{B}{2}\sin\frac{C}{2} + 2\sin\frac{A}{2}\sin\frac{B}{2}\sin\frac{C}{2} = 18\sin\frac{A}{2}\sin\frac{B}{2}\sin\frac{C}{2}.$$

Đẳng thức xảy ra khi và chỉ khi $\sin\frac{A}{2}\sin\frac{B}{2}\sin\frac{C}{2} = \frac{1}{8}$, hay tam giác $ABC$ đều.

**Nhận xét.** Hầu hết các bài giải gửi về Tòa soạn đều đưa bất đẳng thức cần chứng minh về kết quả quen thuộc $\sin\frac{A}{2}\sin\frac{B}{2}\sin\frac{C}{2} \le \frac{1}{8}$. Nhiều bạn đọc trên cả nước có lời giải tốt.

*HỒ QUANG VINH*

---

## Bài T9/524

**Đề bài.** Cho $x, y$ là các số thực dương sao cho $x < y$. Chứng minh bất đẳng thức sau:

$$\sqrt{x^2 - 2\sqrt{2}x + 4}\cdot\sqrt{y^2 - 2\sqrt{2}y + 4} + \sqrt{x^2 + 2\sqrt{2}x + 4}\cdot\sqrt{y^2 + 2\sqrt{2}y + 4} \ge 4(x+y) \quad (*).$$

**Lời giải.**

*Cách 1.* Dựng đoạn thẳng $BD = 4$. Gọi $A$ là trung điểm của $BD$. Dựng góc $\widehat{xAB} = 45^\circ \implies \widehat{xAD} = 135^\circ$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/528/figures/fig-08-3.svg' | relative_url }}" alt="Hình vẽ Bài T9/524">
  <figcaption>Hình vẽ Bài T9/524</figcaption>
</figure>

Trên tia $Ax$ lần lượt lấy các điểm $C, E$ sao cho $AC = x$, $AE = y$ ($x < y$). Dựng hình bình hành $BCDM$. Ta có:

$$CB = \sqrt{x^2 - 2\sqrt{2}x + 4} = DM; \qquad EB = \sqrt{y^2 - 2\sqrt{2}y + 4};$$

$$CD = \sqrt{x^2 + 2\sqrt{2}x + 4} = BM; \qquad ED = \sqrt{y^2 + 2\sqrt{2}y + 4}.$$

Áp dụng bất đẳng thức Ptolemy cho tứ giác $BEDM$ ta có $EB \cdot DM + ED \cdot BM \ge EM \cdot DB$ hay

$$\sqrt{x^2 - 2\sqrt{2}x + 4}\cdot\sqrt{y^2 - 2\sqrt{2}y + 4} + \sqrt{x^2 + 2\sqrt{2}x + 4}\cdot\sqrt{y^2 + 2\sqrt{2}y + 4} \ge 4(x+y).$$

Dấu đẳng thức xảy ra khi tứ giác $BEDM$ nội tiếp đường tròn.

*Cách 2.*

$$\begin{aligned}
(*) &\iff (x^2 - 2\sqrt{2}x + 4)(y^2 - 2\sqrt{2}y + 4) + (x^2 + 2\sqrt{2}x + 4)(y^2 + 2\sqrt{2}y + 4) \\
&\qquad + 2\sqrt{\left[(x^2+4)^2 - 8x^2\right]\left[(y^2+4)^2 - 8y^2\right]} \ge 16(x+y)^2 \\
&\iff x^2y^2 + 4x^2 + 4y^2 + 8xy + 16 + \sqrt{(x^4+16)(y^4+16)} \ge 8(x+y)^2 \\
&\iff x^2y^2 + 16 + \sqrt{(x^4+16)(y^4+16)} \ge 4(x+y)^2 \\
&\iff \sqrt{(x^4+16)(y^4+16)} \ge 4(x+y)^2 - x^2y^2 - 16 \quad (**).
\end{aligned}$$

Nếu $\text{VP}(**) \le 0$ thì ta có đpcm. Nếu $\text{VP}(**) \ge 0$ *(bản in ghi nhầm là VT)* ta có:

$$\begin{aligned}
(**) &\iff x^4y^4 + 16(x^4+y^4) + 16^2 \ge 16(x+y)^4 + x^4y^4 + 16^2 + 32x^2y^2 - 8x^2y^2(x+y)^2 - 128(x+y)^2 \\
&\iff 0 \ge 2(4x^3y + 6x^2y^2 + 4xy^3) + 4x^2y^2 - x^2y^2(x+y)^2 - 16(x+y)^2 \\
&\iff x^2y^2(x+y)^2 + 16(x+y)^2 \ge 8xy(x+y)^2 \\
&\iff \left[xy(x+y) - 4(x+y)\right]^2 \ge 0 \\
&\iff (x+y)^2(xy - 4)^2 \ge 0 \quad (***).
\end{aligned}$$

*(Ghi chú số hóa: Bản scan nguồn của Số 528 bị khuyết trang 30, chứa phần kết luận Bài T9/524, toàn bộ Bài T10/524 và phần đề bài Bài T11/524.)*

---

## Bài T11/524 *(phần lời giải trên trang 31)*

**Lời giải (tiếp theo).**

$$x_{n+1} = \frac{5x_ny_n}{2y_n + 3x_n} \iff \frac{1}{x_{n+1}} = \frac{\frac{2}{x_n} + \frac{3}{y_n}}{5},$$

$$y_{n+1} = \frac{5x_{n+1}y_n}{2y_n + 3x_{n+1}} \iff \frac{1}{y_{n+1}} = \frac{\frac{2}{x_{n+1}} + \frac{3}{y_n}}{5}, \quad n \in \mathbb{N}.$$

Đặt $\frac{1}{x_n} = u_n$, $\frac{1}{y_n} = v_n$, $\frac{1}{\alpha} = a$, $\frac{1}{\beta} = b$, ta thu được hai dãy số:

$$u_1 = a,\; v_1 = b,\; u_{n+1} = \frac{2u_n + 3v_n}{5},\; v_{n+1} = \frac{2u_{n+1} + 3v_n}{5}, \quad n \in \mathbb{N} \quad (1).$$

Suy ra: $v_{n+1} = \frac{2u_{n+1} + 3v_n}{5} = \frac{2 \cdot \frac{2u_n+3v_n}{5} + 3v_n}{5} = \frac{4u_n + 21v_n}{25}$, $n \in \mathbb{N}$.

Ta có $u_{n+1} - v_{n+1} = \frac{6}{25}(u_n - v_n)$, $\forall n \in \mathbb{N}$. Suy ra $u_n - v_n = (a-b)\left(\frac{6}{25}\right)^{n-1}$ $(2)$ nên $\lim_{n\to+\infty}(u_n - v_n) = 0$ $(3)$.

Kết hợp $(1)$ và $(2)$ suy ra:

$$v_{n+1} = \frac{4u_n + 21v_n}{25} = \frac{4\left(v_n + (a-b)\left(\frac{6}{25}\right)^{n-1}\right) + 21v_n}{25} = \frac{4}{19}\left[\left(a + \frac{15b}{4}\right) - (a-b)\left(\frac{6}{25}\right)^n\right].$$

Từ đây suy ra:

$$\lim_{n\to+\infty} v_{n+1} = \frac{4}{19}\left(a + \frac{15b}{4}\right) = \frac{4a + 15b}{19} = \frac{15\alpha + 4\beta}{19\alpha\beta} \quad (4).$$

Kết hợp $(3)$ và $(4)$ ta thu được:

$$\lim_{n\to+\infty} u_n = \frac{15\alpha + 4\beta}{19\alpha\beta}, \quad \lim_{n\to+\infty} v_n = \frac{15\alpha + 4\beta}{19\alpha\beta} \implies \lim x_n = \lim y_n = \frac{19\alpha\beta}{15\alpha + 4\beta}.$$

**Nhận xét.** Đây là dạng toán cơ bản về mở rộng tính toán giới hạn của cặp dãy sinh bởi các trung bình cộng. Một số bạn gửi bài về Tòa soạn đã đề xuất bài toán tổng quát với $u_{n+1} = \mu u_n + \nu v_n; v_{n+1} = \mu u_{n+1} + \nu v_n$ ($\mu, \nu \ge 0, \mu + \nu = 1$). Nhiều bạn đọc trên cả nước có lời giải đúng.

*NGUYỄN VĂN MẬU*

---

## Bài T12/524

**Đề bài.** Cho tam giác $ABC$ nhọn, nội tiếp đường tròn $(O)$, đường cao $AD$. Tiếp tuyến tại $B, C$ của $(O)$ cắt nhau tại $T$. Trên đoạn thẳng $AD$ lấy điểm $K$ sao cho $\widehat{BKC} = 90^\circ$. $G$ là trọng tâm tam giác $ABC$. $KG$ cắt $OT$ tại $L$. Các điểm $P, Q$ thuộc đoạn $BC$ sao cho $LP \parallel OB$, $LQ \parallel OC$. Các điểm $E, F$ lần lượt thuộc đoạn $CA, AB$ sao cho $QE, PF$ cùng vuông góc với $BC$. Gọi $(T)$ là đường tròn tâm $T$ đi qua $B, C$. Chứng minh rằng đường tròn ngoại tiếp tam giác $AEF$ tiếp xúc với $(T)$.

**Lời giải** *(Theo bạn Trần Văn Quân, 11T1, THPT chuyên Hưng Yên, Hưng Yên)*.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/528/figures/fig-08-4.svg' | relative_url }}" alt="Hình vẽ Bài T12/524">
  <figcaption>Hình vẽ Bài T12/524</figcaption>
</figure>

Gọi $I$ là giao điểm thứ hai của các đường tròn $(BFM), (CEM)$; $H$ là trực tâm của tam giác $ABC$; $U, V$ theo thứ tự là giao điểm của $BH, CH$ và $AC, AB$; $S$ là giao điểm của $OM$ và $AC$ *(với $M$ là trung điểm $BC$)*.

Dễ thấy: $(IE, IF) \equiv (IE, IM) + (IM, IF) \equiv (CE, CM) + (BM, BF) \pmod{\pi} \equiv (CE, BF) \equiv (AE, AF) \pmod{\pi}$. Do đó $I$ thuộc đường tròn $(AEF)$ $(1)$ *(bản in ghi nhầm là $T$)*.

Theo kết quả về đường thẳng Euler, $O, G, H$ thẳng hàng. Từ đó, chú ý rằng $EQ \parallel SM$; $QL \parallel CO$; $OM \parallel HA$, suy ra:

$$\frac{\overline{EC}}{\overline{ES}} = \frac{\overline{QC}}{\overline{QM}} = \frac{\overline{LO}}{\overline{LM}} = \frac{\overline{KH}}{\overline{KA}}.$$

Chú ý rằng $CM \perp HA$; $CS \perp HU$, ta có $(CM, CS) \equiv (HA, HU) \equiv -(HU, HA) \pmod{\pi}$. Kết hợp với $\widehat{CMS} = \frac{\pi}{2} = \widehat{HUA}$, suy ra các tam giác $CMS, HUA$ đồng dạng ngược hướng.

Vậy các tam giác $CME, HUK$ đồng dạng ngược hướng. Tương tự, các tam giác $BMF, HVK$ đồng dạng ngược hướng.

Từ đó, chú ý rằng $U, V, K$ cùng thuộc đường tròn *(đường kính $BC$)*, $BU \perp AC$; $OM \perp MC$; $OC \perp TC$; $MC \perp TM$, suy ra:

$$\begin{aligned}
(IC, IB) &\equiv (IC, IM) + (IM, IB) \\
&\equiv (EC, EM) + (FM, FB) \pmod{\pi} \\
&\equiv -(KH, KU) - (KV, KH) \\
&\equiv (KU, KH) + (KH, KV) \equiv (KU, KV) \pmod{\pi} \\
&\equiv (BU, BV) \equiv (BU, AC) + (AC, AB) \\
&\equiv \frac{\pi}{2} + (AC, AB) \equiv \frac{\pi}{2} + \frac{1}{2}(OC, OB) \pmod{\pi} \\
&\equiv (OM, MC) + (OC, OM) \equiv (OC, MC) \\
&\equiv (TC, TM) \equiv \frac{1}{2}(\overline{TC}, \overline{TB}) \pmod{\pi}.
\end{aligned}$$

Do đó $I$ thuộc $(T)$ $(2)$.

Gọi $\Delta$ là tiếp tuyến với $(T)$ tại $I$. Chú ý rằng $OC \perp TC$, ta có:

$$\begin{aligned}
(ME, MF) &\equiv (ME, MI) + (MI, MF) \\
&\equiv (CE, CI) + (BI, BF) \pmod{\pi} \\
&\equiv (CE, BF) + (BI, CI) \\
&\equiv (AC, AB) + (IB, IC) \\
&\equiv \frac{1}{2}(\overline{OC}, \overline{OB}) + \frac{1}{2}(\overline{TB}, \overline{TC}) \pmod{\pi} \\
&\equiv (OC, OM) + (TM, TC) \equiv (OC, TC) \\
&\equiv \frac{\pi}{2} \pmod{\pi}.
\end{aligned}$$

Do đó $ME \perp MF$. Điều đó có nghĩa là $BC$ tiếp xúc với đường tròn $(MEF)$. Vậy

$$\begin{aligned}
(IE, \Delta) &\equiv (IE, IC) + (IC, \Delta) \\
&\equiv (ME, MC) + (BC, BI) \pmod{\pi} \\
&\equiv (ME, MC) + (BM, BI) \\
&\equiv (FE, FM) + (FM, FI) \equiv (FE, FI) \pmod{\pi}.
\end{aligned}$$

Do đó $\Delta$ tiếp xúc với đường tròn $(AEF)$ $(3)$. Từ $(1)$, $(2)$ và $(3)$ suy ra đường tròn $(AEF)$ tiếp xúc với đường tròn $(T)$ tại $I$.

**Nhận xét.**
1. Bài toán này khó, ngoài bạn Quân, chỉ có bốn bạn tham gia giải: *Hà Quang Vinh* (Hưng Yên), *Trần Gia Huy* (Quảng Nam), *Thái Quang Phát* (TP Hồ Chí Minh), *Phạm Gia Hùng Khoa*.
2. Bài toán vẫn đúng khi $K$ thuộc đường thẳng $AD$.
3. Giả thiết tam giác $ABC$ nhọn là không cần thiết.
4. Tất cả các lời giải đều phụ thuộc hình vẽ.
5. Có thể chứng minh được rằng $A, O, I$ thẳng hàng.

*NGUYỄN MINH HÀ*

---

## Bài L1/524

**Đề bài.** Trên mặt chất lỏng có hai nguồn sóng kết hợp dao động đồng pha, phát đồng thời sóng có bước sóng bằng $1{,}2\text{ cm}$. Hai điểm $C$ và $D$ thuộc cùng một elip trên mặt chất lỏng nhận $A, B$ là hai tiêu điểm. Biết hiệu số khoảng cách từ hai nguồn tới $C$ và $D$ lần lượt là $AC - BC = 4{,}8\text{ cm}$ và $AD - BD = 0{,}4\text{ cm}$. Coi biên độ sóng do mỗi nguồn gửi đến mỗi điểm trên elip nói trên đều bằng nhau. Tại thời điểm $t$ nào đó, li độ của điểm $C$ là $1{,}5\text{ mm}$ thì li độ của điểm $D$ là bao nhiêu?

**Lời giải.** Giả sử phương trình sóng tại $A$ và $B$ có dạng: $u_A = u_B = a\cos\omega t$.

Ta có phương trình sóng tại $D$:

$$u_D = 2a\cos\left[\frac{\pi}{\lambda}(AD - BD)\right]\cos\left[\omega t - \frac{\pi}{\lambda}(AD + BD)\right] = 2a\cos\frac{\pi}{3} \cdot \cos\left[\omega t - \frac{\pi}{\lambda}(AD + BD)\right].$$

Tương tự ta có:

$$u_C = 2a\cos 4\pi \cdot \cos\left[\omega t - \frac{\pi}{\lambda}(AC + BC)\right].$$

Do tính chất của elip ta có $AD + BD = AC + BC$ nên $\frac{u_C}{u_D} = \frac{\cos 4\pi}{\cos\frac{\pi}{3}} = 2$ *(bản in ghi nhầm là $3$)*. Do vậy $u_D = \frac{u_C}{2} = 0{,}75\text{ mm}$.

**Nhận xét.** Các bạn có lời giải đúng: *Đào Ngọc Thiện* (Hưng Yên), *Đỗ Văn Dương* (Bạc Liêu), *Phạm Phú An* (Đồng Tháp).

*NGUYỄN XUÂN QUANG*

---

## Bài L2/524

**Đề bài.** Cho đoạn mạch có $R, L, C$ mắc nối tiếp. Đặt vào hai đầu đoạn mạch điện áp xoay chiều có giá trị hiệu dụng không đổi. Dùng ampe kế mắc nối tiếp vào đoạn mạch để đo cường độ dòng điện, khi đó số chỉ ampe kế là $2\text{ A}$. Dùng một dây dẫn có điện trở $r$ rất nhỏ nối tắt tụ điện $C$ thì số chỉ ampe kế cũng là $2\text{ A}$, vẫn dùng dây đó nối tắt đoạn mạch chứa $L, C$ thì số chỉ ampe kế là $2{,}5\text{ A}$. Khi dùng dây này nối tắt hai đầu cuộn cảm thuần $L$ thì ampe kế chỉ bao nhiêu?

**Lời giải.** Ta có:
- Trường hợp 1: $\dfrac{U}{Z} = 2 \implies Z = \dfrac{U}{2}$.
- Trường hợp 2: Nối tắt $C$, mạch còn $L, R$: $\dfrac{U}{Z_{LR}} = 2 \implies Z_{LR} = \dfrac{U}{2} = Z \implies Z_C = 2Z_L$.
- Trường hợp 3: $\dfrac{U}{R} = 2{,}5 \implies Z_L = \dfrac{3R}{4} \implies Z_C = \dfrac{3R}{2}$.
- Trường hợp 4: Nối tắt cuộn cảm thuần mạch còn $R, C$:

$$I_4 = \frac{U}{\sqrt{Z_C^2 + R^2}} = \frac{U}{\frac{\sqrt{13}R}{2}} = \frac{5}{\sqrt{13}}\text{ A}.$$

**Nhận xét.** Chúc mừng các bạn *Hồ Phạm Phú An*, *Huỳnh Đăng Khoa* (Đồng Tháp), *Đỗ Văn Dương* (Bạc Liêu) đã có lời giải đúng.

*ĐINH THỊ THÁI QUỲNH*

---

### ĐÍNH CHÍNH

Trên TH&TT số 527, tháng 5.2021 trong mục *Đề ra kỳ này*, Bài T7/527 đã đăng trùng với Bài T7/525. Xin được giới thiệu Bài T7/527 mới có nội dung:

Cho tam giác $ABC$ có các góc $A, B, C$ thỏa mãn:

$$\begin{cases}
A \le B \le C \le 90^\circ \\[4pt]
\dfrac{1}{\sin A} + \dfrac{\sqrt{3}}{\sin B} + \dfrac{2}{\sin C} \ge 6 \\[6pt]
\dfrac{\sqrt{3}}{2}\sin C - \cos A \ge \cos(B - C) - \sin B.
\end{cases}$$

Chứng minh $\sin^4 A + \sin^4 B + \sin^4 C \le \dfrac{13}{8}$.

*NGUYỄN VĂN THÔNG (GV THPT chuyên Lê Quý Đôn, Đà Nẵng)* — *Thành thật xin lỗi bạn đọc! TH&TT*
