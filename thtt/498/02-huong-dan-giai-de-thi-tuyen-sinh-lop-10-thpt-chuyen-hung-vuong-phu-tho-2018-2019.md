---
layout: thtt_article
title: "Hướng dẫn giải đề thi tuyển sinh lớp 10 trường THPT chuyên Hùng Vương, Phú Thọ, năm học 2018 – 2019"
slug: 02-huong-dan-giai-de-thi-tuyen-sinh-lop-10-thpt-chuyen-hung-vuong-phu-tho-2018-2019
section: "Hướng dẫn giải đề thi"
author: "Lê Bá Việt – Kiều Đình Minh giới thiệu"
issue: 498
month: "12"
year: 2018
magazine_pages: "4–6, 8"
pages: [6, 7, 8, 10]
lang: vi
permalink: /thtt/498/02-huong-dan-giai-de-thi-tuyen-sinh-lop-10-thpt-chuyen-hung-vuong-phu-tho-2018-2019/
---

## Dành cho thí sinh thi chuyên Toán *(Thời gian làm bài: 150 phút)*

**Câu 1.** a) Từ giả thiết ta có: $ab + 1 = xb, \; bc + 1 = xc, \; ca + 1 = xa$. Suy ra

$$bx^2 = abx + x = (ac+1)b + x = abc + b + x \Rightarrow b(x^2 - 1) = abc + x.$$

Tương tự có $c(x^2-1) = abc+x; \; a(x^2-1) = abc+x$. Do đó $a(x^2-1) = b(x^2-1) = c(x^2-1)$, mà $a, b, c$ đôi một phân biệt nên $x^2 = 1$ hay $abc + x = 0$. Vì $abc + x = 0 \Rightarrow abc = -x \Rightarrow xabc = -x^2 = -1$. Vậy $P = abcx = -1$.

b) Từ giả thiết suy ra $xy + yz + zx = xyz$, nên ta có

$$x^3 + y^3 + z^3 - 3xyz = (x+y+z)[(x+y+z)^2 - 3(xy+yz+zx)] = 9(9^2 - 3xyz) = 729 - 27xyz.$$

Sử dụng $a^3+b^3+c^3 \ge 3abc$ ($\forall a, b, c > 0$) ta có $x+y+z \ge 3\sqrt[3]{xyz} \Rightarrow xyz \le \left(\dfrac{x+y+z}{3}\right)^3 = 27$. Suy ra

$$T = x^3 + y^3 + z^3 + 3xyz = 729 - 21xyz \ge 729 - 21 \cdot 27 = 162.$$

Với $x = y = z = 3$ thì $T = 162$. Vậy giá trị nhỏ nhất của $T$ bằng $162$.

**Câu 2.** a) Ta có $x^3 - 3x^2 + (2-a)x + a = 0 \Leftrightarrow (x-1)(x^2 - 2x - a) = 0 \Leftrightarrow x = 1$ hoặc $x^2 - 2x - a = 0$ $(*)$.
Do $a \in \mathbb{Z}^+$ nên $(*)$ luôn có hai nghiệm phân biệt, một nghiệm bé hơn $1$ và một nghiệm lớn hơn $1$. Vì vậy $x_2 = 1$, $x_1, x_3$ là hai nghiệm của $(*)$ và $x_1 + x_3 = 2$. Do đó:

$$A = 4x_2 + 4x_1 - x_1^2 + 1 + x_3^2 = 5 + 4x_1 + (x_3-x_1)(x_3+x_1) = 5 + 4x_1 + 2(x_3-x_1) = 5 + 2(x_3+x_1) = 9.$$

b) Ta có $S_n = x_1^n + x_3^n + 1 = T_n + 1$ với $T_n = x_1^n + x_3^n$. Vì $x_i^2 - 2x_i - a = 0 \Rightarrow x_i^{n+2} = 2x_i^{n+1} + ax_i^n$ ($i = 1, 3$), do đó $T_{n+2} = 2T_{n+1} + aT_n$. Vì $T_0 = 2, \; T_1 = 2$ và $a \in \mathbb{Z}^+$ nên $T_n$ là số nguyên chẵn. Vậy $S_n$ là số nguyên lẻ.

**Câu 3.** a) Nhận xét: Nếu $x \in \mathbb{N}$ thỏa mãn $\sqrt{x} \in \mathbb{Q}$ thì $x$ là số chính phương. Trở lại $x^2(y+3) = y(x^2-3)^2$ $(1)$:
- Dễ thấy $x = 1 \Rightarrow y = 1$.
- Xét $x \ge 2$: $(1) \Leftrightarrow \dfrac{x}{x^2-3} = \sqrt{\dfrac{y}{y+3}} \in \mathbb{Q} \Rightarrow \sqrt{y(y+3)} \in \mathbb{Q}$, suy ra $y(y+3)$ là số chính phương. Với $\forall y \in \mathbb{Z}^+$, ta có $(y+1)^2 \le y^2 + 3y < (y+2)^2 \Rightarrow y^2 + 3y = (y+1)^2 \Leftrightarrow y = 1$.
Với $y = 1$ thì $4x^2 = (x^2-3)^2 \Leftrightarrow x^4 - 10x^2 + 9 = 0 \Rightarrow x = 3$ (vì $x \ge 2$). Vậy phương trình có hai nghiệm nguyên dương là $(1; 1), (3; 1)$.

b) ĐK: $x \ge \dfrac{1}{2}$. Phương trình tương đương với:

$$(x^2 - 2\sqrt{2x-1})(2x+1) = 13x^2 - 28x + 24 \Leftrightarrow (2x-1)\sqrt{2x-1} + 2\sqrt{2x-1} = (x-2)^3 + 2(x-2).$$

Đặt $a = \sqrt{2x-1} \ge 0, \; b = x-2$. Ta có $a^3 + 2a = b^3 + 2b \Leftrightarrow (a-b)(a^2+ab+b^2+2) = 0 \Leftrightarrow a = b$.
Với $a = b \Rightarrow \sqrt{2x-1} = x - 2 \Leftrightarrow x = 5$. Vậy phương trình có đúng $1$ nghiệm $x = 5$.

**Câu 4.**

<figure class="thtt-fig">
<img src="{{ '/public/thtt/498/figures/hinh-01-hungvuong-toan-cau4.svg' | relative_url }}" alt="Hình vẽ Câu 4 chuyên Toán Phú Thọ với nửa đường tròn (O) và đường tròn ngoại tiếp EHOF">
<figcaption>Hình vẽ Câu 4 (Chuyên Toán).</figcaption>
</figure>

a) Gọi $E'$ là điểm đối xứng với $E$ qua $AB$, ta có $E' \in (O; R)$, $\widehat{EHA} = \widehat{E'HA}$ $(1)$. Vì $\widehat{EHC} = \widehat{FHC} \Rightarrow \widehat{EHA} = \widehat{FHO}$ $(2)$. Từ $(1)$ và $(2)$ suy ra $\widehat{E'HA} = \widehat{FHO}$, do đó $E', H, F$ thẳng hàng. Ta có $\widehat{EHF} = 2\widehat{CHF} = 2\widehat{EE'F} = \text{sđ}\wideparen{EF}$ (vì $CH \parallel EE'$). Lại có $\widehat{EOF} = \text{sđ}\wideparen{EF} \Rightarrow \widehat{EOF} = \widehat{EHF}$. Vậy tứ giác $EHOF$ nội tiếp.

b) Gọi $(O'; R')$ là đường tròn ngoại tiếp tứ giác $EHOF$. Vì $R = R' \Rightarrow O'O = R' = R \Rightarrow O' \in (O; R)$. Ta có $O'E = O'O = OE = R$ nên $\triangle EO'O$ đều, suy ra $\widehat{EOO'} = 60^\circ$. Vậy $\widehat{EHF} = \widehat{EOF} = 2\widehat{EOO'} = 120^\circ$.

c) Gọi $I$ là giao điểm của $EF$ và $AB$. Xét $\triangle IOF$ và $\triangle FOH$ có $\widehat{IOF} = \widehat{FOH}$ và $\widehat{OFI} = \widehat{OEF} = \widehat{OHF}$, suy ra $\triangle IOF \backsim \triangle FOH \Rightarrow IO = \dfrac{FO^2}{OH} = \dfrac{R^2}{OH}$ không đổi, suy ra $I$ cố định. Vậy $EF$ luôn đi qua điểm cố định $I$.

**Câu 5.** Gọi $A_n, B_n, C_n$ ($n \in \mathbb{N}$) lần lượt là số bóng đèn ánh sáng trắng, vàng nhạt, đỏ sau lần thực hiện thứ $n$. Theo giả thiết: $A_0 - B_0 \equiv 1 \pmod 3, \; B_0 - C_0 \equiv 1 \pmod 3, \; C_0 - A_0 \equiv 1 \pmod 3$. Sau mỗi lần thay đổi, hiệu hai loại bất kỳ không đổi theo modulo $3$, nên $A_n - B_n \equiv B_n - C_n \equiv C_n - A_n \equiv 1 \pmod 3, \; \forall n \ge 1$. Nếu tất cả chỉ còn một loại thì hiệu giữa hai loại bất kỳ là $2019$ hoặc $0$ (đều chia hết cho $3$), mâu thuẫn. Vậy không thể thực hiện được.

## Dành cho thí sinh thi chuyên Tin *(Thời gian làm bài: 120 phút)*

**Câu 1.** a) Phương trình tương đương $(x^2-2x)^2 - (2\sqrt{2}x - 2\sqrt{2})^2 = 0 \Leftrightarrow \left([x-(1+\sqrt{2})]^2 - 3\right)\left([x-(1-\sqrt{2})]^2 - 3\right) = 0$, cho bốn nghiệm $x = 1 + \sqrt{2} \pm \sqrt{3}$ và $x = 1 - \sqrt{2} \pm \sqrt{3}$. Do đó $T = |x_1| + |x_2| + |x_3| + |x_4| = 2(1 + \sqrt{2} + \sqrt{3})$.

b) Đặt $a = \sqrt{x-1}, \; b = \sqrt{y+2}$ ($a \ge 0, b > \sqrt{2}$). Phương trình trở thành $a^2b^2 + a^2 + b^2 - 10ab + 16 = 0 \Leftrightarrow (a-b)^2 + (ab-4)^2 = 0 \Leftrightarrow a = b = 2 \Rightarrow x = 5, y = 2$.

**Câu 2.** a) Giả sử $\dfrac{p}{x} + \dfrac{q}{y} \in \mathbb{Z} \Rightarrow (py+qx) \vdots xy \Rightarrow py \vdots x \Rightarrow y \vdots x$ (vì $p$ nguyên tố, $x < p$). Tương tự $x \vdots y \Rightarrow x = y$, mâu thuẫn.

b) Từ giả thiết có $f(-1) = 4, \; f(-2) = -1, \; f(2) = 7$. Đặt đa thức dư là $ax^2 + bx + c$, giải hệ $\begin{cases} a-b+c=4 \\ 4a-2b+c=-1 \\ 4a+2b+c=7 \end{cases}$ được $a = -1, b = 2, c = 7$. Đa thức dư là $-x^2 + 2x + 7$.

**Câu 3.** a) Từ PT (2) có $x = y^2 - 2y + 2$, thế vào (1) thu được $y^4 = 1 \Leftrightarrow y = \pm 1$. Nghiệm của hệ là $(1; 1)$ và $(5; -1)$.

b) Ta có $a^2+b^2+c^2+d^2 = (a+b+c+d)^2 - 9 \ge 4(a+d)(b+c) - 9 = 16 - 9 = 7$. Đạt được khi $a = \dfrac{3+\sqrt{2}}{2}, b = \dfrac{1+\sqrt{2}}{2}, c = \dfrac{3-\sqrt{2}}{2}, d = \dfrac{1-\sqrt{2}}{2}$.

**Câu 4.**

<figure class="thtt-fig">
<img src="{{ '/public/thtt/498/figures/hinh-02-hungvuong-tin-cau4.svg' | relative_url }}" alt="Hình vẽ Câu 4 chuyên Tin Phú Thọ">
<figcaption>Hình vẽ Câu 4 (Chuyên Tin).</figcaption>
</figure>

a) Ta có $\widehat{NBA} = \widehat{BCA} = \widehat{AFE} = \widehat{NFB} \Rightarrow NB = NF$. Mặt khác $MB = MF = \dfrac{1}{2}BC$. Suy ra $MN$ là trung trực của $BF$, hay $MN \perp BF$.

b) $\triangle SBP \backsim \triangle SAB \Rightarrow \dfrac{BP}{AB} = \dfrac{SB}{SA}$; tương tự $\dfrac{CP}{AC} = \dfrac{SC}{SA}$. Do $SB = SC$ nên $AB \cdot CP = AC \cdot BP$.

c) Áp dụng định lý Ptolemy cho tứ giác nội tiếp $ABPC$: $AP \cdot BC = AB \cdot CP + AC \cdot BP = 2BP \cdot AC \Rightarrow AP \cdot MC = BP \cdot AC$. Kết hợp $\widehat{ACM} = \widehat{APB}$ suy ra $\triangle ACM \backsim \triangle APB \Rightarrow \widehat{CAM} = \widehat{BAP}$.

**Câu 5.**

<figure class="thtt-fig">
<img src="{{ '/public/thtt/498/figures/hinh-03-hungvuong-tin-cau5.svg' | relative_url }}" alt="Ngũ giác đều ABCDE minh họa Câu 5 chuyên Tin">
<figcaption>Ngũ giác đều $ABCDE$ cho Câu 5.</figcaption>
</figure>

Xét ngũ giác đều $ABCDE$, ba đỉnh bất kì của ngũ giác luôn tạo thành một tam giác cân. Khi tô $5$ đỉnh bởi $3$ màu xanh, đỏ, tím:
- Nếu tô đủ $3$ màu thì tồn tại $3$ đỉnh có $3$ màu khác nhau tạo thành tam giác cân.
- Nếu tô bởi nhiều nhất $2$ màu thì theo nguyên lý Dirichlet có ít nhất $3$ đỉnh cùng màu tạo thành tam giác cân.
Vậy luôn tồn tại ít nhất một tam giác cân thỏa mãn yêu cầu.
