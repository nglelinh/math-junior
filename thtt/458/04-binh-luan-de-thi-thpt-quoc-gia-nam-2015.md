---
layout: thtt_article
title: "Bình luận Đề thi THPT Quốc gia năm 2015"
slug: "04-binh-luan-de-thi-thpt-quoc-gia-nam-2015"
section: "Diễn đàn dạy học toán"
author: "Hoàng Gia Hưng"
issue: 458
month: "08"
year: 2015
magazine_pages: "8–10"
pages: "8–10"
lang: vi
permalink: /thtt/458/04-binh-luan-de-thi-thpt-quoc-gia-nam-2015/
---

*Hoàng Gia Hưng (GV THPT Bắc Duyên Hà, Hưng Hà, Thái Bình)*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/458/photos/banner-ddht.webp' | relative_url }}" alt="Diễn đàn dạy học toán — THTT Số 458">
  <figcaption>Chuyên mục Diễn đàn dạy học toán</figcaption>
</figure>

**Câu 2.** *Tìm giá trị lớn nhất và giá trị nhỏ nhất của hàm số $f(x) = x + \dfrac{4}{x}$ trên đoạn $[1; 3]$.*

**Lời giải.** Hàm số $f(x)$ liên tục trên đoạn $[1; 3]$ và: $f'(x) = 1 - \dfrac{4}{x^2}$; $f'(x) = 0 \Leftrightarrow x = 2 \in (1; 3)$.

$f(1) = 5$; $f(2) = 4$; $f(3) = \dfrac{13}{3}$. Vậy: $\displaystyle\min_{[1; 3]} f(x) = 4$ khi $x = 2$; $\displaystyle\max_{[1; 3]} f(x) = 5$ khi $x = 1$.

*Lời bình.* Các bước bài toán tìm GTLN, GTNN của $f(x)$ trên $[a; b]$:

- Bước 1. Khẳng định $f(x)$ liên tục trên $[a; b]$, tính $f'(x)$. Tìm các giá trị $x_i \in (a; b)$ sao cho $f'(x_i) = 0$.
- Bước 2. Tính $f(a); f(b); f(x_i)$ và so sánh các giá trị để đưa ra kết luận bài toán.

*Bài tập tương tự.* Tìm giá trị lớn nhất và giá trị nhỏ nhất của hàm số $y = \dfrac{2x^2 + 3x + 3}{x + 1}$ trên đoạn $[0; 2]$.

**Câu 3.** *Cho số phức $z$ thỏa mãn $(1 - i)z - 1 + 5i = 0$. Tìm phần thực và phần ảo của $z$.*

**Lời giải.** $(1 - i)z - 1 + 5i = 0 \Leftrightarrow (1 - i)z = 1 - 5i \Leftrightarrow z = \dfrac{1 - 5i}{1 - i} = \dfrac{(1 - 5i)(1 + i)}{(1 - i)(1 + i)} = \dfrac{1 - 4i - 5i^2}{2} = 3 - 2i$.

Vậy phần thực của $z$ là $3$; phần ảo của $z$ là $-2$.

*Lời bình.* Câu trên có thể làm theo cách: giả sử $z = a + bi$ ($a, b \in \mathbb{R}$) thiết lập hệ phương trình chứa $a, b$, giải hệ tìm được $a, b$ suy ra số phức $z$.

*Bài tập tương tự.*

- Bài 1. Cho số phức $z$ thỏa mãn điều kiện: $(2 + i)z + \dfrac{2(1 + 2i)}{1 + i} = 7 + 8i$. Tìm phần thực, phần ảo của số phức $w = 1 + z + i$.
- Bài 2. Cho số phức $z$ thỏa mãn điều kiện: $(1 + i)(z - i) + 2z = 2i$. Tìm mô đun của số phức $w = \dfrac{\bar{z} - 2z + 1}{z^2}$.

**Câu 4.** *Tính tích phân $I = \displaystyle\int_0^1 (x - 3)e^x\,\mathrm{d}x$.*

**Lời giải.** Đặt $u = x - 3 \Rightarrow \mathrm{d}u = \mathrm{d}x$. Đặt $\mathrm{d}v = e^x\,\mathrm{d}x$, chọn $v = e^x$. Ta có

$$I = (x - 3)e^x\Big|_0^1 - \int_0^1 e^x\,\mathrm{d}x = -2e + 3 - e^x\Big|_0^1 = 4 - 3e.$$

*Lời bình.* Để tính tích phân dạng $I = \displaystyle\int_a^b f(x) \cdot e^{mx+n}\,\mathrm{d}x$ ta thực hiện theo phương pháp tích phân từng phần bằng cách đặt $\begin{cases} u = f(x) \\ \mathrm{d}v = e^{mx+n}\,\mathrm{d}x. \end{cases}$

*Bài tập tương tự.* Tính các tích phân sau:

1) $I = \displaystyle\int_0^1 x(x + e^{2x+1})\,\mathrm{d}x$.

2) $I = \displaystyle\int_1^2 \dfrac{x^3 e^{2x} + 1}{x^2}\,\mathrm{d}x$.

**Câu 5.** *Trong không gian với hệ trục $Oxyz$, cho các điểm $A(1; -2; 1)$, $B(2; 1; 3)$ và mặt phẳng $(P): x - y + 2z - 3 = 0$. Viết phương trình đường thẳng $AB$ và tìm tọa độ giao điểm của đường thẳng $AB$ với mặt phẳng $(P)$.*

**Lời giải.** Đường thẳng $AB$ đi qua $A(1; -2; 1)$ và nhận $\overrightarrow{AB} = (1; 3; 2)$ làm vectơ chỉ phương nên có PT: $\dfrac{x - 1}{1} = \dfrac{y + 2}{3} = \dfrac{z - 1}{2}$.

Tọa độ giao điểm $M$ của $AB$ và $(P)$ là nghiệm hệ phương trình:

$$\begin{cases} \dfrac{x - 1}{1} = \dfrac{y + 2}{3} = \dfrac{z - 1}{2} \\ x - y + 2z - 3 = 0 \end{cases} \Leftrightarrow M(0; -5; -1).$$

*Bài tập tương tự.*

- Bài 1. Trong không gian với hệ trục tọa độ $Oxyz$, cho hai điểm $A(2; 1; -1)$; $B(1; 2; 3)$ và mặt phẳng $(P): x + 2y - 2z + 3 = 0$. Tìm tọa độ hình chiếu vuông góc của $A$ trên $(P)$.
- Bài 2. Trong không gian với hệ trục tọa độ $Oxyz$, cho $\triangle ABC$ có $A(1; 1; 0)$, $B(0; 2; 1)$ và trọng tâm $G(0; 2; -1)$. Viết phương trình đường thẳng $BC$ và tìm giao điểm của $BC$ và $(OAG)$.

**Câu 6.** *Trong đợt phòng chống dịch MERS – CoV. Sở Y tế thành phố đã chọn ngẫu nhiên $3$ đội phòng chống dịch cơ động trong số $5$ đội của Trung tâm Y tế dự phòng TP Hồ Chí Minh và $20$ đội của Trung tâm Y tế cơ sở để kiểm tra công tác chuẩn bị. Tính xác suất để có ít nhất $2$ đội của các Trung tâm Y tế cơ sở được chọn.*

**Lời giải.** Số phần tử của không gian mẫu là: $n(\Omega) = C_{25}^3 = 2300$.

Gọi $A$ là biến cố "có ít nhất $2$ đội của các trung tâm Y tế cơ sở".

Số phần tử của $A$ là: $n(A) = C_{20}^2 C_5^1 + C_{20}^3 = 2090$.

Xác suất cần tìm là: $P = \dfrac{n(A)}{n(\Omega)} = \dfrac{209}{230}$.

*Bài tập tương tự.*

- Bài 1. Vòng chung kết World Cup 2014 có 32 đội tuyển tham dự trong đó có 4 đội tuyển Châu Á, 13 đội tuyển Châu Âu, 10 đội tuyển Châu Mỹ và 5 đội tuyển Châu Phi. Trong lễ bốc thăm chia bảng sẽ chọn ngẫu nhiên 4 đội bóng vào bảng "tử thần". Tính xác suất để trong 4 đội bóng rơi vào bảng "tử thần" có một đội bóng Châu Á và ít nhất 2 đội bóng Châu Âu.
- Bài 2. Trong một môn học thầy giáo có 30 câu hỏi khác nhau gồm 5 câu hỏi khó, 10 câu hỏi trung bình, 15 câu hỏi dễ. Từ 30 câu hỏi đó lập ra các đề kiểm tra, mỗi đề gồm 5 câu hỏi khác nhau. Chọn ngẫu nhiên một đề, tính xác suất để trong đề kiểm tra đó nhất thiết phải có đủ 3 loại câu hỏi và số câu hỏi dễ không ít hơn 2.

**Câu 7.** *Cho hình chóp $S.ABCD$ có đáy $ABCD$ là hình vuông cạnh $a$, $SA$ vuông góc với mặt phẳng $(ABCD)$, góc giữa đường thẳng $SC$ và mặt phẳng $(ABCD)$ bằng $45^\circ$. Tính theo $a$ thể tích của khối chóp $S.ABCD$ và khoảng cách giữa hai đường thẳng $SB, AC$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/458/figures/fig-04-c7.svg' | relative_url }}" alt="Hình vẽ Câu 7 — Đề thi THPT Quốc gia 2015">
  <figcaption>Hình vẽ Câu 7</figcaption>
</figure>

- Do $SA \perp (ABCD)$ nên $SC$ có hình chiếu vuông góc trên $(ABCD)$ là $AC$, do đó góc giữa $SC$ và $(ABCD)$ là $\widehat{SCA} = 45^\circ$ nên tam giác $SAC$ vuông cân tại $A$. Ta có:

$$AS = AC = a\sqrt{2} \Rightarrow V_{S.ABCD} = \frac{1}{3} a^2 \cdot a\sqrt{2} = \frac{a^3\sqrt{2}}{3}.$$

- Lấy điểm $M$ sao cho $ABMC$ là hình bình hành. Vẽ $AH$ vuông góc với $BM$ tại $H$, $AK$ vuông góc $SH$ tại $K$. Khi đó $AK$ vuông góc với mặt phẳng $(SBM)$. Ta có:

$$\frac{1}{AK^2} = \frac{1}{SA^2} + \frac{1}{AH^2} = \frac{1}{2a^2} + \frac{4}{2a^2} = \frac{5}{2a^2}.$$

Vì $AC \parallel (SBM)$, suy ra $d(AC, SB) = d(A; (SBM)) = AK = \dfrac{a\sqrt{2}}{\sqrt{5}}$.

*Lời bình.* Ngoài cách trên có thể dùng phương pháp tọa độ để giải.

*Bài tập tương tự.*

- Bài 1. Cho hình chóp $S.ABCD$ có đáy $ABCD$ là hình vuông tâm $O$. $SA$ vuông góc với đáy, $SC$ tạo với đáy một góc bằng $45^\circ$ và $SO = \dfrac{a\sqrt{10}}{2}$. Tính theo $a$ thể tích khối chóp $S.ABCD$ và khoảng cách giữa $SD$ và $AC$.
- Bài 2. Cho hình chóp $S.ABCD$ có đáy $ABCD$ là hình chữ nhật có $AB = a$, góc $ADB = 30^\circ$; $SC$ tạo với đáy $(ABCD)$ một góc $60^\circ$. Tính theo $a$ thể tích khối chóp $S.ABCD$ và khoảng cách giữa $SC$ và $BD$.

**Câu 8.** *Trong mặt phẳng với hệ tọa độ $Oxy$, cho tam giác $ABC$ vuông tại $A$. Gọi $H$ là hình chiếu của $A$ trên cạnh $BC$; $D$ là điểm đối xứng của $B$ qua $H$; $K$ là hình chiếu vuông góc của $C$ trên đường thẳng $AD$. Giả sử $H(-5; -5)$, $K(9; -3)$ và trung điểm của cạnh $AC$ thuộc đường thẳng có phương trình: $x - y + 10 = 0$. Tìm tọa độ điểm $A$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/458/figures/fig-04-c8.svg' | relative_url }}" alt="Hình vẽ Câu 8 — Đề thi THPT Quốc gia 2015">
  <figcaption>Hình vẽ Câu 8</figcaption>
</figure>

*Cách 1.* Gọi $M$ là trung điểm của $AC$. Vì $M$ thuộc $d$ nên $M(t; 10 + t)$.

Ta có tứ giác $AHKC$ nội tiếp đường tròn tâm $M$ nên $MH = MK \Rightarrow M(0; 10)$. Gọi $E$ là giao điểm của $AH$ và $CK$ thì $D$ là trực tâm tam giác $AEC$, suy ra $AB \parallel DE$. Do đó $\widehat{BAH} = \widehat{DAH} = \widehat{AED} = \widehat{HKD}$ nên tam giác $HAK$ cân tại $H$. Giả sử $A(a; b)$, khi đó:

$$\begin{cases} HK = HA \\ MA = MH \end{cases} \Leftrightarrow \begin{cases} (a + 5)^2 + (b + 5)^2 = 200 \\ a^2 + (b - 10)^2 = 250. \end{cases}$$

Tìm được $A(-15; 5)$.

*Cách 2.* Đường trung trực của $HK$ có phương trình $y = -7x + 10$ cắt đường thẳng $(d): x - y + 10 = 0$ tại điểm $M(0; 10)$. Vì $\triangle HAK$ cân tại $H$ nên điểm $A$ là điểm đối xứng của $K$ qua đường thẳng $MH: y = 3x + 10$, vậy tọa độ điểm $A(-15; 5)$.

*Lời bình.* Mấu chốt của bài toán là việc chứng minh tam giác $HAK$ cân tại $H$ và để ý đến tính chất của tứ giác nội tiếp.

**Câu 9.** *Giải phương trình: $\dfrac{x^2 + 2x - 8}{x^2 - 2x + 3} = (x + 1)(\sqrt{x + 2} - 2)$ trên tập số thực.*

**Lời giải.** ĐK: $x \ge -2$.

Phương trình $\Leftrightarrow \dfrac{(x - 2)(x + 4)}{x^2 - 2x + 3} = (x + 1)\dfrac{x - 2}{\sqrt{x + 2} + 2} \Leftrightarrow \left[\begin{aligned} x &= 2 \\ \frac{x + 4}{x^2 - 2x + 3} &= \frac{x + 1}{\sqrt{x + 2} + 2} \quad (1). \end{aligned}\right.$

$$(1) \Leftrightarrow (x + 4)(\sqrt{x + 2} + 2) = (x + 1)(x^2 - 2x + 3)$$

$$\Leftrightarrow \big((\sqrt{x + 2})^2 + 2\big)(\sqrt{x + 2} + 2) = \big[(x - 1) + 2\big]\big[(x - 1)^2 + 2\big] \tag{2}$$

Xét $f(t) = (t + 2)(t^2 + 2) = t^3 + 2t^2 + 2t + 4$, với $t \in \mathbb{R}$, $f'(t) = 3t^2 + 4t + 2 > 0 \Rightarrow f(t)$ đồng biến trên $\mathbb{R}$. Vậy

$$(2) \Leftrightarrow x - 1 = \sqrt{x + 2} \Leftrightarrow \begin{cases} x \ge 1 \\ x^2 - 2x + 1 = x + 2 \end{cases} \Leftrightarrow x = \frac{3 + \sqrt{13}}{2}.$$

Vậy $x = 2; x = \dfrac{3 + \sqrt{13}}{2}$ là nghiệm của PT.

*Bài tập tương tự.*

- Bài 1. Giải phương trình: $\dfrac{x^2 + 3x}{x^2 + 2} = (x + 1)(\sqrt{x + 1} - 1)$.
- Bài 2. Giải phương trình: $(\sqrt{4x^4 - 12x^3 + 9x^2 + 16} - 2x^2 + 3x)(\sqrt{x + 3} + \sqrt{x - 1}) = 8$.

**Câu 10.** *Cho các số thực $a, b, c$ thuộc đoạn $[1, 3]$ và thỏa mãn điều kiện $a + b + c = 6$. Tìm giá trị lớn nhất của biểu thức*

$$P = \frac{a^2b^2 + b^2c^2 + c^2a^2 + 12abc + 72}{ab + bc + ca} - \frac{1}{2}abc.$$

**Lời giải.** Ta có:

$$(ab + bc + ca)^2 = a^2b^2 + b^2c^2 + c^2a^2 + 2abc(a + b + c) = a^2b^2 + b^2c^2 + c^2a^2 + 12abc.$$

Đặt $x = ab + bc + ca \le \dfrac{(a + b + c)^2}{3} = 12$.

Ta có $a, b, c \in [1; 3]$, suy ra $(a - 1)(b - 1)(c - 1) \ge 0 \Rightarrow abc - (ab + bc + ac) + a + b + c - 1 \ge 0 \Rightarrow abc - x + 5 \ge 0 \Rightarrow abc \ge x - 5$.

Lại có $(a - 3)(b - 3)(c - 3) \le 0 \Rightarrow abc - 3(ab + bc + ac) + 9(a + b + c) - 27 \le 0 \Rightarrow abc \le 3x - 27$.

Vậy $3x - 27 \ge abc \ge x - 5 \Rightarrow 2x \ge 22 \Rightarrow x \ge 11$. Ta thấy

$$P = \frac{x^2 + 72}{x} - \frac{1}{2}abc \le \frac{x^2 + 72}{x} - \frac{1}{2}(x - 5) = \frac{x}{2} + \frac{72}{x} + \frac{5}{2} \qquad (x \in [11; 12]).$$

Đặt $f(x) = \dfrac{x}{2} + \dfrac{72}{x} + \dfrac{5}{2}$ thì $f'(x) = \dfrac{1}{2} - \dfrac{72}{x^2} \le 0$. Từ đó $P \le \dfrac{11}{2} + \dfrac{72}{11} + \dfrac{5}{2} = \dfrac{160}{11}$; $P = \dfrac{160}{11}$ khi $a = 1, b = 2, c = 3$. Vậy $\max P = \dfrac{160}{11}$.
