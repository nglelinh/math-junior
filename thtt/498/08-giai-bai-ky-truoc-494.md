---
layout: thtt_article
title: "Giải bài kỳ trước (Số 494)"
slug: 08-giai-bai-ky-truoc-494
section: "Giải bài kỳ trước"
author: "Nhiều tác giả"
issue: 498
month: "12"
year: 2018
magazine_pages: "20–28"
pages: [22, 23, 24, 25, 26, 27, 28, 29, 30]
lang: vi
permalink: /thtt/498/08-giai-bai-ky-truoc-494/
---

<figure class="thtt-fig">
<img src="{{ '/public/thtt/498/photos/header-giai-bai-ky-truoc.webp' | relative_url }}" alt="Mục Giải bài kỳ trước">
</figure>

## Bài T1/494

*Tìm các số tự nhiên $m, n$ và số nguyên tố $p$ thỏa mãn mỗi đẳng thức sau:*

1. $p^m + p^n = p^{m+n}$;
2. $p^m + p^n = p^{mn}$.

**Lời giải.** Trong cả hai đẳng thức $p^m + p^n = p^{m+n}$ và $p^m + p^n = p^{mn}$, nếu $p$ là số lẻ (kể cả khi số mũ nào đó bằng $0$) thì vế trái là số chẵn còn vế phải là số lẻ, điều này không xảy ra, do đó ta chỉ cần xét số chẵn $p$ mà $p$ là số nguyên tố nên $p = 2$.

1. Giả sử $2^m + 2^n = 2^{m+n}$ và $m \ge n \ge 0$ thì $2^n(2^{m-n} + 1) = 2^{m+n}$ hay là $2^{m-n} + 1 = 2^m$.
   - Nếu $m > n$ thì vế trái là số lẻ còn vế phải là số chẵn, điều này không xảy ra.
   - Nếu $m = n$ thì có $1 + 1 = 2^m$, suy ra $m = 1$ thỏa mãn. Vậy bài toán 1 có một nghiệm là $m = n = 1$, lúc đó $2^1 + 2^1 = 2^{1+1}$.

2. Giả sử $2^m + 2^n = 2^{mn}$ và $m \ge n \ge 0$ thì $2^n(2^{m-n} + 1) = 2^{mn}$ hay là $2^{m-n} + 1 = 2^{mn-n}$ $(*)$. Do $mn - n \ne 0$ (vì nếu $mn - n = 0 \Leftrightarrow m = 1$ hoặc $n = 0$ không thỏa mãn $(*)$) nên $\text{VP}(*) \;\vdots\; 2$ và $\text{VT}(*)$ chỉ có thể là $2^{m-n} = 1$, suy ra $m = n$, lúc đó $2 = 2^{n\cdot n - n}$.
   - Nếu $n = 0$ thì có $2 = 1$, điều này không xảy ra.
   - Nếu $n > 0$ thì $n(n-1) = 1$, $\text{VT}(*)$ chia hết cho $2$ còn $\text{VP}(*)$ bằng $1$, không thỏa mãn.

Vậy bài toán 2 vô nghiệm.

*Nhận xét.* Một số bạn giải đúng nhưng xét với số nguyên tố $p$ bất kì nên lời giải dài hơn. Có bạn cho rằng với $m \ge n \ge 1$ thì $mn > m + n$; điều này không đúng khi $n = 1$. *(Các bạn có lời giải đúng: 4 bạn từ Bắc Ninh, Hà Nội, Hưng Yên, Nghệ An.)*

*Việt Hải*

## Bài T2/494

*Cho tam giác $ABC$. Các điểm $M, N, P$ lần lượt là trung điểm của các cạnh $AB, AC, BC$. Gọi $O$ là giao điểm của $CM$ và $PN$. $I$ là giao điểm của $AO$ và $BC$. $D$ là giao điểm của $MI$ và $AC$. Chứng minh rằng các đường thẳng $AI, BD, MP$ đồng quy.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/498/figures/hinh-11-t2-494.svg' | relative_url }}" alt="Hình vẽ bài T2/494">
</figure>

**Lời giải.** $\triangle ABC$ có $P, N$ lần lượt là trung điểm của $BC, AC \Rightarrow PN$ là đường trung bình của $\triangle ABC$. Từ đó ta có $PO = ON$. Gọi $K$ là trung điểm của $IC$. Xét $\triangle PNK$ có: $OP = ON$; $NK \parallel OI$ (do $NK \parallel AI$) $\Rightarrow OI$ là đường trung bình nên $PI = IK \Rightarrow PI = IK = KC$.

Gọi $H$ là trung điểm của $ID$. Ta có $KH \parallel MP \parallel CD$ nên ta có $\triangle IPM = \triangle IKH$ (g.c.g) $\Rightarrow MP = KH \Rightarrow AC = CD$.

Gọi $E$ là giao điểm của $MP$ và $BD$, ta có $E$ là trung điểm của $BD$. $\triangle ABD$ có $DM, BC$ là hai đường trung tuyến cắt nhau tại $I$ nên suy ra $I$ là trọng tâm của $\triangle ABD$. Do đó $A, I, E$ thẳng hàng. Vậy các đường thẳng $AI, BD, MP$ đồng quy tại $E$.

*(Tòa soạn biểu dương các bạn có lời giải đúng từ Quảng Ngãi, Nghệ An, Phú Thọ, Vĩnh Phúc, Hà Nội.)*

*Nguyễn Thị Trường*

## Bài T3/494

*Giải phương trình*

$$\dfrac{1 - 4\sqrt{x}}{2x + 1} = \dfrac{2x}{x^2 + 1} - 2.$$

**Lời giải.** ĐK: $x \ge 0$. Phương trình đã cho tương đương với

$$\left(1 + \dfrac{1 - 4\sqrt{x}}{2x + 1}\right) + \left(1 - \dfrac{2x}{x^2 + 1}\right) = 0 \Leftrightarrow \dfrac{2(\sqrt{x} - 1)^2}{2x + 1} + \dfrac{(x - 1)^2}{x^2 + 1} = 0$$

$$\Leftrightarrow (\sqrt{x} - 1)^2 \left[\dfrac{2}{2x + 1} + \dfrac{(\sqrt{x} + 1)^2}{x^2 + 1}\right] = 0. \qquad (1)$$

Do $x \ge 0$ nên biểu thức trong dấu ngoặc vuông luôn dương, vì vậy $(1) \Leftrightarrow (\sqrt{x} - 1)^2 = 0 \Leftrightarrow x = 1$ (thỏa mãn ĐK). Vậy phương trình có nghiệm duy nhất $x = 1$.

*Nhận xét.* Ngoài cách giải trên, ta còn có thể sử dụng bất đẳng thức để đánh giá vế phải không nhỏ hơn vế trái, để đẳng thức xảy ra thì $x = 1$. *(Tòa soạn tuyên dương các bạn có lời giải đúng từ Hà Nội, Vĩnh Phúc, Phú Thọ, Nghệ An, Thanh Hóa, Quảng Ngãi, Bến Tre.)*

*Phạm Thị Bạch Ngọc*

## Bài T4/494

*Cho tam giác $ABC$ vuông tại $A$, $AH$ là đường cao. Trên tia đối của tia $HA$ lấy điểm $D$ bất kỳ ($D \ne H$). Qua $D$ kẻ đường thẳng vuông góc với $BD$, cắt đường thẳng $AC$ tại $E$. Gọi $K$ là hình chiếu của $E$ trên $AH$. Chứng minh $DK$ có độ dài không đổi khi $D$ di động trên tia đối của tia $HA$ ($D \ne H$).*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/498/figures/hinh-12-t4-494.svg' | relative_url }}" alt="Hình vẽ bài T4/494">
</figure>

**Lời giải.** Hạ $EF \perp BC$ tại $F$, khi đó $EFHK$ là hình chữ nhật. Do đó $EK = FH$ $(1)$.

Mặt khác, $\widehat{BDE} = \widehat{BAE} = \widehat{BFE} = 90^\circ$ nên các điểm $A, B, D, E, F$ cùng thuộc một đường tròn. Suy ra $\widehat{BDA} = \widehat{BFA}$ (cùng chắn cung $BA$). Lại có $\widehat{BDA} = \widehat{KED}$ (cùng phụ với góc $\widehat{ADE}$). Do đó $\widehat{KED} = \widehat{BFA} = \widehat{HFA}$.

Xét hai tam giác $KED$ và tam giác $HFA$ có $\widehat{KED} = \widehat{HFA}$, $\widehat{EKD} = \widehat{FHA} = 90^\circ$ và $KE = HF$, nên $\triangle KED = \triangle HFA$ (g.c.g). Vậy $DK = AH$ (không đổi).

*(Tòa soạn biểu dương các bạn có lời giải tốt từ Quảng Ngãi, Vĩnh Phúc, Nghệ An, Bình Phước.)*

*Nguyễn Thanh Hồng*

## Bài T5/494

*Cho các số thực $x, y$ thỏa mãn $x^2 + y^2 = 1$. Tìm GTNN và GTLN của biểu thức*

$$T = \sqrt{4 + 5x} + \sqrt{4 + 5y}.$$

**Lời giải.** ĐK: $x \ge -\dfrac{4}{5};\; y \ge -\dfrac{4}{5}$. Ta có $T > 0$;

$$T^2 = 8 + 5(x + y) + 2\sqrt{(4 + 5x)(4 + 5y)} = 8 + 5(x + y) + 2\sqrt{16 + 20(x + y) + 25xy}.$$

Đặt $t = x + y$, ta có $t^2 = (x + y)^2 \le 2(x^2 + y^2) = 2 \Rightarrow -\sqrt{2} \le t \le \sqrt{2}$ và $xy = \dfrac{(x + y)^2 - (x^2 + y^2)}{2} = \dfrac{t^2 - 1}{2}$. Do đó

$$T^2 = 8 + 5t + 2\sqrt{16 + 20t + \dfrac{25(t^2 - 1)}{2}} = 8 + 5t + \sqrt{50t^2 + 80t + 14}$$

$$\le 8 + 5\sqrt{2} + \sqrt{50\cdot 2 + 80\sqrt{2} + 14} = 8 + 5\sqrt{2} + \sqrt{(8 + 5\sqrt{2})^2} = 16 + 10\sqrt{2} \Rightarrow T \le \sqrt{16 + 10\sqrt{2}}.$$

Dấu đẳng thức đạt được khi $x = y = \dfrac{\sqrt{2}}{2}$. Vậy $\max T = \sqrt{16 + 10\sqrt{2}}$ khi $x = y = \dfrac{\sqrt{2}}{2}$.

Ta có $T^2 = 8 + 5t + \sqrt{2(5t + 7)(5t + 1)}$, nên $(5t + 7)(5t + 1) \ge 0 \Rightarrow \left[\begin{array}{l} t \le -\dfrac{7}{5} \\ t \ge -\dfrac{1}{5} \end{array}\right.$. Xét các trường hợp:

- **TH1:** $-\dfrac{1}{5} \le t \le \sqrt{2}$ ta có $T^2 = 8 + 5t + \sqrt{2(5t + 7)(5t + 1)} \ge 8 - 1 = 7 \Rightarrow T > 1$.
- **TH2:** $-\sqrt{2} \le t \le -\dfrac{7}{5}$ ta có $5t + 7 \le 0;\; 5t + 1 \le 0 \Rightarrow -5t - 7 \ge 0;\; -5t - 1 \ge 0$. Khi đó

$$T^2 = 1 - (-5t - 7) + \sqrt{2(-5t - 7)(-5t - 1)} = 1 + \sqrt{-5t - 7}\left(\sqrt{-10t - 2} - \sqrt{-5t - 7}\right)$$

$$= 1 + \sqrt{-5t - 7}\cdot\dfrac{-5t + 5}{\sqrt{-10t - 2} + \sqrt{-5t - 7}} \ge 1 \Rightarrow T \ge 1.$$

Dấu đẳng thức đạt được khi $t = x + y = -\dfrac{7}{5};\; xy = \dfrac{t^2 - 1}{2} = \dfrac{12}{25}$, suy ra $(x; y) = \left(-\dfrac{4}{5}; -\dfrac{3}{5}\right)$ hoặc $(x; y) = \left(-\dfrac{3}{5}; -\dfrac{4}{5}\right) \Rightarrow \min T = 1$.

*Kết luận:* $\max T = \sqrt{16 + 10\sqrt{2}}$ khi $x = y = \dfrac{\sqrt{2}}{2}$; $\min T = 1$ khi $(x; y) = \left(-\dfrac{4}{5}; -\dfrac{3}{5}\right)$ hoặc $(x; y) = \left(-\dfrac{3}{5}; -\dfrac{4}{5}\right)$.

*Nhận xét.* Tìm $\max T$ có thể dùng $(a + b)^2 \le 2(a^2 + b^2)$, nhưng tìm $\min T$ là phần khó. Chỉ có một bạn giải trọn vẹn là Đặng Đình Văn (9/11, THCS Tân Phú, Đồng Xoài, Bình Phước).

*Nguyễn Anh Dũng*

## Bài T6/494

*Tìm điều kiện của $a, b$ để hệ phương trình*

$$\begin{cases} x^2 = (a - y)(a + y + 2) \\ y^2 = (b - x)(b + x + 2) \end{cases}$$

*có nghiệm duy nhất, biết $a > b \ge -1$.*

**Lời giải.** *(Lời giải của đại đa số các bạn).* Hệ phương trình đã cho tương đương với

$$\begin{cases} x^2 + (y + 1)^2 = (a + 1)^2 \\ (x + 1)^2 + y^2 = (b + 1)^2 \end{cases}$$

Với điều kiện $a > b \ge -1$ thì các phương trình cuối là phương trình hai đường tròn tâm $I(0; -1)$ bán kính $r = a + 1$ và tâm $I'(-1; 0)$ bán kính $r' = b + 1$ *(tọa độ tâm ghi $I(0, 1)$ trong bản in gốc vẫn cho $II' = \sqrt{2}$)*. Hệ đã cho có nghiệm duy nhất khi và chỉ khi hai đường tròn này tiếp xúc nhau: $r + r' = \sqrt{2}$ (tiếp xúc ngoài) và $|r - r'| = \sqrt{2}$ (tiếp xúc trong), tức là khi và chỉ khi $a + b = \sqrt{2} - 2$ hoặc $a - b = \sqrt{2}$.

*(Nhiều bạn giải đúng và ngắn gọn từ Bến Tre, Bình Phước, Gia Lai, Hà Nội, Hưng Yên, Long An, Nam Định, Quảng Bình, Thừa Thiên Huế, Vĩnh Phúc.)*

*Nguyễn Minh Đức*

## Bài T7/494

*Cho các số thực dương $a, b, c$. Chứng minh rằng:*

$$\dfrac{b(2a - b)}{a(b + c)} + \dfrac{c(2b - c)}{b(c + a)} + \dfrac{a(2c - a)}{c(a + b)} \le \dfrac{3}{2}. \qquad (1)$$

**Lời giải.** *(Theo đa số các bạn).* Ta viết lại $(1)$ dưới dạng

$$\left[2 - \dfrac{b(2a - b)}{a(b + c)}\right] + \left[2 - \dfrac{c(2b - c)}{b(c + a)}\right] + \left[2 - \dfrac{a(2c - a)}{c(a + b)}\right] \ge \dfrac{9}{2}$$

$$\Leftrightarrow \dfrac{b^2 + 2ca}{a(b + c)} + \dfrac{c^2 + 2ab}{b(c + a)} + \dfrac{a^2 + 2bc}{c(a + b)} \ge \dfrac{9}{2}. \qquad (2)$$

Tiếp theo, áp dụng bất đẳng thức Schwarz, ta thu được

$$\dfrac{b^2}{a(b + c)} + \dfrac{c^2}{b(c + a)} + \dfrac{a^2}{c(a + b)} \ge \dfrac{(b + c + a)^2}{a(b + c) + b(c + a) + c(a + b)} = \dfrac{(a + b + c)^2}{2(ab + bc + ca)}. \qquad (3)$$

Và

$$\dfrac{ca}{a(b + c)} + \dfrac{ab}{b(c + a)} + \dfrac{bc}{c(a + b)} = \dfrac{c^2}{c(b + c)} + \dfrac{a^2}{a(c + a)} + \dfrac{b^2}{b(a + b)} \ge \dfrac{(a + b + c)^2}{a^2 + b^2 + c^2 + ab + bc + ca}. \qquad (4)$$

Từ $(3)$ và $(4)$ suy ra

$$\dfrac{b^2 + 2ca}{a(b + c)} + \dfrac{c^2 + 2ab}{b(c + a)} + \dfrac{a^2 + 2bc}{c(a + b)} \ge (a + b + c)^2\left(\dfrac{1}{2(ab + bc + ca)} + \dfrac{2}{a^2 + b^2 + c^2 + ab + bc + ca}\right)$$

$$\ge (a + b + c)^2 \cdot \dfrac{(1 + 2)^2}{2(ab + bc + ca) + 2(a^2 + b^2 + c^2 + ab + bc + ca)} = \dfrac{9}{2}.$$

Ta thu được $(2)$.

*(Nhiều bạn gửi lời giải đúng từ Bến Tre, Bình Phước, Đồng Tháp, Đà Nẵng, Gia Lai, Hà Nội, Hà Tĩnh, TP. Hồ Chí Minh, Thừa Thiên Huế, Hưng Yên, Lào Cai, Nam Định, Quảng Bình, Ninh Bình, Vĩnh Long, Vĩnh Phúc, Lâm Đồng.)*

*Nguyễn Văn Mậu*

## Bài T8/494

*Cho $A, B, C$ là ba góc của một tam giác không vuông $ABC$. Chứng minh rằng*

$$\dfrac{\sin A}{\tan B} + \dfrac{\sin B}{\tan C} + \dfrac{\sin C}{\tan A} \ge \dfrac{3}{2}.$$

**Lời giải.** Đặt $BC = a, AC = b, AB = c$ và gọi $R$ là bán kính đường tròn ngoại tiếp $\triangle ABC$. Từ định lý hàm số sin, định lý hàm số côsin trong $\triangle ABC$ ta thấy

$$\dfrac{\sin A}{\tan B} = \dfrac{\sin A\cdot\cos B}{\sin B} = \dfrac{\dfrac{a}{2R}\cdot\dfrac{c^2 + a^2 - b^2}{2ac}}{\dfrac{b}{2R}} = \dfrac{a(c^2 + a^2 - b^2)}{2abc}.$$

Tương tự $\dfrac{\sin B}{\tan C} = \dfrac{b(a^2 + b^2 - c^2)}{2abc}$ và $\dfrac{\sin C}{\tan A} = \dfrac{c(b^2 + c^2 - a^2)}{2abc}$.

Bất đẳng thức cần chứng minh tương đương với

$$a(c^2 + a^2 - b^2) + b(a^2 + b^2 - c^2) + c(b^2 + c^2 - a^2) \ge 3abc$$

hay

$$a^3 + b^3 + c^3 + (a^2b + b^2c + c^2a) - (ab^2 + bc^2 + ca^2) \ge 3abc. \qquad (*)$$

Áp dụng bất đẳng thức Cauchy cho hai số dương ta có: $a^3 + c^2a \ge 2a^2c$; $b^3 + a^2b \ge 2b^2a$; $c^3 + b^2c \ge 2c^2b$, suy ra

$$a^3 + b^3 + c^3 + (a^2b + b^2c + c^2a) \ge 2(ab^2 + bc^2 + ca^2).$$

Từ đó $\text{VT}(*) \ge ab^2 + bc^2 + ca^2$. Mặt khác theo bất đẳng thức Cauchy cho ba số dương thì $ab^2 + bc^2 + ca^2 \ge 3\sqrt[3]{a^3b^3c^3} = 3abc$, nên BĐT $(*)$ được chứng minh. Đẳng thức xảy ra khi và chỉ khi $\triangle ABC$ đều.

*(Nhiều bạn có lời giải tốt từ Hà Nội, Vĩnh Phúc, Hưng Yên, Nam Định, Ninh Bình, Hà Tĩnh, Quảng Bình, Thừa Thiên Huế, Đà Nẵng, Gia Lai, Bình Phước, Bến Tre, Long An, Vĩnh Long, TP. Hồ Chí Minh.)*

*Hồ Quang Vinh*

## Bài T9/494

*Tìm tất cả các cặp số nguyên dương $(x, y)$ thỏa mãn $x^3 + y^3 = x^2 + 72xy + y^2$.*

**Lời giải.** Do vai trò của $x, y$ trong bài toán như nhau, không mất tính tổng quát ta giả sử $x \le y$.

- Nếu $x = y$ ta có $2x^3 = 74x^2 \Rightarrow x = 37$ (vì $x \in \mathbb{N}^*$). Như vậy ta có một nghiệm của phương trình $(x, y) = (37, 37)$.
- Xét trường hợp $x < y$. Gọi $d$ là ước chung lớn nhất của $x$ và $y$. Khi đó tồn tại các số nguyên dương $a, b$ sao cho $x = da, y = db, (a, b) = 1, a < b$. Do đó ta có:

$$d^3 a^3 + d^3 b^3 = d^2 a^2 + 72d^2 ab + d^2 b^2 \Leftrightarrow d(a + b)(a^2 - ab + b^2) = (a^2 - ab + b^2) + 73ab. \qquad (1)$$

Suy ra $73ab \;\vdots\; (a^2 - ab + b^2)$. Chú ý $(a^2 - ab + b^2, ab) = 1$ (vì với mọi số nguyên tố $p$ mà $ab \;\vdots\; p \Rightarrow$ hoặc $a \;\vdots\; p, b \not\vdots p$ hoặc $b \;\vdots\; p, a \not\vdots p$ do $(a, b) = 1 \Rightarrow a^2 - ab + b^2 \not\vdots p$).

Suy ra $73 \;\vdots\; (a^2 - ab + b^2) \Rightarrow 73 = a^2 - ab + b^2$ vì $73$ là số nguyên tố và $a^2 - ab + b^2 > a^2 \ge 1$. Thay vào $(1) \Rightarrow d(a + b) = 1 + ab$ $(2)$.

Ta có $73 = a^2 - ab + b^2 < b^2 \Rightarrow 9 \le b$. Mặt khác $300 > 4\cdot 73 = 4(a^2 - ab + b^2) = (2a - b)^2 + 3b^2 \ge 3b^2 \Rightarrow 100 > b^2 \Rightarrow 9 \ge b$. Từ đó suy ra $b = 9 \Rightarrow 73 = a^2 - 9a + 81 \Rightarrow 8 = a(9 - a) \Rightarrow a \in \{1; 8\}$.

Do đó từ $(2)$ suy ra:
- $a = 1 \Rightarrow d(1 + 9) = 1 + 9 \Rightarrow d = 1 \Rightarrow x = 1, y = 9$.
- $a = 8 \Rightarrow d(8 + 9) = 1 + 8\cdot 9 \Rightarrow d = \dfrac{73}{17}$ không là số nguyên.

Vậy phương trình có ba nghiệm nguyên dương $(x, y) \in \{(37, 37), (1, 9), (9, 1)\}$.

*(Các bạn lớp 9, lớp 10 có lời giải đúng từ Phú Thọ, Hà Tĩnh, TP. Hồ Chí Minh, Bình Định, Bình Phước.)*

*Nguyễn Minh Đức*

## Bài T10/494

*Với mọi số nguyên $n$, chứng minh rằng số*

$$a_n = \dfrac{3 + \sqrt{5}}{10}\left(\dfrac{7 + 3\sqrt{5}}{2}\right)^n + \dfrac{3 - \sqrt{5}}{10}\left(\dfrac{7 - 3\sqrt{5}}{2}\right)^n + \dfrac{2}{5}$$

*là số chính phương.* *(Bản in đề ghi $\frac{7\pm\sqrt{5}}{2}$ nhưng lời giải chứng minh với $\frac{7\pm 3\sqrt{5}}{2}$.)*

**Lời giải.** *(Dựa trên lời giải của bạn Phan Phước Minh, THPT chuyên Quốc học Huế, Thừa Thiên Huế).*

- **TH1:** $n \ge 0$. Xét dãy số Fibonacci $F_0 = 0, F_1 = 1, F_{n+2} = F_{n+1} + F_n$. Ta đã biết công thức tổng quát: $F_n = \dfrac{1}{\sqrt{5}}\left(\dfrac{1+\sqrt{5}}{2}\right)^n - \dfrac{1}{\sqrt{5}}\left(\dfrac{1-\sqrt{5}}{2}\right)^n$. Từ đó

$$F_{2k+1} = \dfrac{1}{\sqrt{5}}\left(\dfrac{1+\sqrt{5}}{2}\right)^{2k+1} - \dfrac{1}{\sqrt{5}}\left(\dfrac{1-\sqrt{5}}{2}\right)^{2k+1}$$

và

$$F_{2k+1}^2 = \dfrac{1}{5}\left(\dfrac{1+\sqrt{5}}{2}\right)^2\left(\dfrac{1+\sqrt{5}}{2}\right)^{4k} + \dfrac{2}{5} + \dfrac{1}{5}\left(\dfrac{1-\sqrt{5}}{2}\right)^2\left(\dfrac{1-\sqrt{5}}{2}\right)^{4k}$$

$$= \dfrac{3+\sqrt{5}}{10}\left(\dfrac{7+3\sqrt{5}}{2}\right)^k + \dfrac{3-\sqrt{5}}{10}\left(\dfrac{7-3\sqrt{5}}{2}\right)^k + \dfrac{2}{5} = a_k.$$

Vì $F_n \in \mathbb{N}^*$ nên ta suy ra $a_n$ là số chính phương với $n \ge 0$.

- **TH2:** $n < 0$. Ta có $\left(\dfrac{7+3\sqrt{5}}{2}\right)^n = \left(\dfrac{7-3\sqrt{5}}{2}\right)^{-n}$ và $\left(\dfrac{7-3\sqrt{5}}{2}\right)^n = \left(\dfrac{7+3\sqrt{5}}{2}\right)^{-n}$. Từ đó

$$a_n = \dfrac{3-\sqrt{5}}{10}\left(\dfrac{7-3\sqrt{5}}{2}\right)^{-n-1} + \dfrac{3+\sqrt{5}}{10}\left(\dfrac{7+3\sqrt{5}}{2}\right)^{-n-1} + \dfrac{2}{5} = a_{-n-1}$$

mà $n < 0$ nên $-n - 1 \ge 0$. Theo TH1, $a_{-n-1}$ là số chính phương. Vậy $a_n = a_{-n-1}$ là số chính phương với $n < 0$.

*Nhận xét.* Đa số các bạn quên xét trường hợp $n < 0$. *(Các bạn giải đúng: Thừa Thiên Huế, Hưng Yên, Long An.)*

*Đặng Hùng Thắng*

## Bài T11/494

*Một lớp có $n$ học sinh, tham gia vào $n - 1$ câu lạc bộ. Chứng minh rằng có thể chọn ra một tập hợp khác rỗng các bạn học sinh sao cho trong mỗi câu lạc bộ, đều có một số chẵn các bạn học sinh được chọn ra tham gia.*

**Lời giải.** Ta sẽ chứng minh bài toán bằng phương pháp sử dụng nguyên lí Dirichlet.

Gọi $S$ là tập hợp $n$ bạn học sinh. Gọi $n - 1$ câu lạc bộ là $A_1, A_2, \dots, A_{n-1}$. Gọi $X$ là một tập con bất kì của $S$, đặt $v_X = (x_1, x_2, \dots, x_{n-1})$ với $x_i = 0$ nếu số bạn trong $X$ tham gia câu lạc bộ $A_i$ là số chẵn và $x_i = 1$ nếu số bạn tham gia câu lạc bộ $A_i$ là số lẻ.

$S$ có tất cả $2^n$ tập con, $v_X = (x_1, x_2, \dots, x_{n-1})$ có thể nhận tối đa $2^{n-1}$ giá trị, do đó theo nguyên lí Dirichlet, tồn tại hai tập con phân biệt $X, X'$ của $S$ sao cho $v_X = v_{X'}$. Khi đó số bạn tham gia một câu lạc bộ $A_i$ bất kì trong $X$ và $X'$ đều cùng tính chẵn lẻ.

Đặt $Y = (X \setminus X') \cup (X' \setminus X) = (X \cup X') \setminus (X \cap X')$, tức là $Y$ là tập hợp các bạn thuộc đúng một trong hai tập $X$ hoặc $X'$. Do $X, X'$ phân biệt nên $Y \ne \varnothing$. Xét câu lạc bộ $A_i$ bất kì, gọi $t_i^X, t_i^{X'}, t_i^Y$ lần lượt là số học sinh trong $X, X'$ và $Y$ tham gia câu lạc bộ $A_i$; gọi $t_i^*$ là số học sinh tham gia $A_i$ và cùng thuộc $X, X'$. Khi đó $t_i^Y = t_i^X + t_i^{X'} - 2t_i^*$.

Vì $t_i^X + t_i^{X'} \equiv 0 \pmod{2}$ nên $t_i^Y \equiv 0 \pmod{2},\; \forall i = \overline{1, n-1}$. Vậy số bạn tham gia các câu lạc bộ trong $Y$ luôn là số chẵn, ta có điều phải chứng minh.

*Nhận xét.* Chỉ có 2 bạn giải đúng: Tạ Nam Khánh (10A1, THPT chuyên Vĩnh Phúc — chứng minh tổng quát hơn bằng quy nạp: với $a$ câu lạc bộ, $1 \le a \le n-1$, có ít nhất $n - a$ tập khác rỗng thỏa mãn) và Võ Minh Quân (12 Toán, THPT chuyên Thăng Long, Đà Lạt).

*Trần Hữu Nam*

## Bài T12/494

*Cho hình vuông $ABCD$. $P$ là điểm bất kì trên cạnh $AB$. Gọi $(I_1), (I_2)$ lần lượt là đường tròn nội tiếp các tam giác $ADP, CBP$. $DI_1, CI_2$ cắt $AB$ lần lượt tại $E, F$. Đường thẳng qua $E$ song song với $AC$ cắt $BD$ tại $M$, đường thẳng qua $F$ song song với $BD$ cắt $AC$ tại $N$. Chứng minh rằng $MN$ là tiếp tuyến chung của $(I_1), (I_2)$.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/498/figures/hinh-13-t12-494.svg' | relative_url }}" alt="Hình vẽ bài T12/494">
</figure>

**Lời giải.** *(Theo bạn Nguyễn Ngọc Khánh, 11T, THPT chuyên Bắc Ninh, TP. Bắc Ninh, Bắc Ninh).*

Gọi $X, Y$ theo thứ tự là tiếp điểm của $(I_1), (I_2)$ và $AB$; $K, L$ theo thứ tự là tiếp điểm của $AD, BC$ và $(I_1), (I_2)$; $ZT$ là tiếp tuyến chung ngoài khác $AB$ của $(I_1), (I_2)$ ($Z \in (I_1); T \in (I_2)$); $H, G$ theo thứ tự là giao điểm của $PD, PC$ và $ZT$; $U, V$ theo thứ tự là tiếp điểm của $PD, PC$ và $(I_1), (I_2)$; $W$ là giao điểm thứ hai của $PD$ và đường tròn ngoại tiếp tam giác $ADE$.

Vì $ZT = XY; ZH = UH; TG = VG; UD = KD; VC = LC; AX = AK; BY = BL$ và $ABCD$ là hình vuông nên

$$HG + CD - HD - CG = ZT - ZH - TG + CD - UD + UH - VC + VG$$

$$= XY + CD - KD - LC = AB - AX - BY + CD - AD + AK - BC + BL = 0.$$

Do đó $HG + CD = HD + CG$. Nói cách khác tứ giác $CDHG$ ngoại tiếp. Gọi $(I_3)$ là đường tròn nội tiếp tứ giác $CDHG$; $R, S$ theo thứ tự là giao điểm của $AI_1, EM$ và $DI_3$.

Vì $EM \parallel AC \perp BD$ nên $\widehat{EMD} = 90^\circ = \widehat{EAD}$. Do đó $M$ thuộc đường tròn $(ADE)$ $(1)$. Dễ thấy

$$\widehat{EDR} = \widehat{I_1DI_3} = \widehat{I_1DP} + \widehat{PDI_3} = \dfrac{1}{2}\widehat{ADP} + \dfrac{1}{2}\widehat{PDC} = \dfrac{1}{2}\widehat{ADC} = 45^\circ = \widehat{EAR}.$$

Do đó $R$ thuộc đường tròn $(ADE)$ $(2)$. Từ $(1)$ và $(2)$ suy ra $A, E, D, W, M, R$ cùng thuộc một đường tròn. Từ đó, áp dụng định lí Pascal cho sáu điểm $\begin{pmatrix} A & D & M \\ W & E & R \end{pmatrix}$, chú ý rằng $P = AE \cap DW;\; S = DR \cap EM;\; C = AR \cap WM$, suy ra $P, S, C$ thẳng hàng. Từ đó, chú ý rằng $G \in PC$, suy ra $P, S, G$ thẳng hàng $(3)$.

Dễ thấy hoặc $XY, ZT, I_1I_2$ đồng quy (tại tâm vị tự ngoài của $(I_1), (I_2)$) hoặc đôi một song song. Điều đó có nghĩa là $EB, HG, I_1I_2$ đồng quy. Từ đó, chú ý rằng $D = EI_1 \cap BI_2;\; Q = EH \cap BG;\; I_3 = I_1H \cap I_2G$, áp dụng định lí Desargues cho các tam giác $EI_1H$ và $BI_2G$, suy ra $D, Q, I_3$ thẳng hàng. Từ đó, chú ý rằng $S \in DI_3$, suy ra $D, Q, S$ thẳng hàng $(4)$.

Từ $(3)$ và $(4)$, áp dụng định lí Pappus cho các bộ ba điểm $(E, P, B)$ và $(D, Q, S)$, chú ý rằng $H = EQ \cap DP;\; M = ES \cap DB;\; G = PS \cap QB$, suy ra $H, M, G$ thẳng hàng. Tương tự $H, N, G$ thẳng hàng. Vậy $H, M, N, G$ thẳng hàng. Điều đó có nghĩa là $MN \equiv HG \equiv ZT$. Tóm lại $MN$ là tiếp tuyến chung của $(I_1), (I_2)$.

*Nhận xét.* 1) Lời giải của bạn Khánh rất đặc sắc, phối hợp đẹp đẽ ba định lí Pascal, Desargues, Pappus. 2) Bảy bạn khác giải đúng đều dùng bổ đề: *Cho tứ giác $ABCD$, $(I_1), (I_2)$ nội tiếp $\triangle BAC, \triangle DAC$, $P$ là giao điểm của $BD$ và tiếp tuyến chung trong khác $AC$ của $(I_1), (I_2)$ thì $\dfrac{BP}{DP} = \dfrac{\cot\widehat{ABI_1}}{\cot\widehat{ADI_2}}$.* *(Biểu dương các bạn từ Hưng Yên, Ninh Bình, Thừa Thiên Huế, Đà Nẵng, Lâm Đồng.)*

*Nguyễn Minh Hà*

## Bài L1/494

*Một con lắc đơn dao động điều hoà trong một thang máy chuyển động thẳng đứng lên cao chia thành 3 giai đoạn liên tục. Giai đoạn một, thang máy chuyển động nhanh dần đều từ trạng thái nghỉ được đoạn đường $h$. Giai đoạn hai, thang máy chuyển động thẳng đều với tốc độ bằng tốc độ cuối giai đoạn một và đi được đoạn đường $2h$. Giai đoạn ba thang máy chuyển động chậm dần đều với tốc độ đầu bằng tốc độ chuyển động thẳng đều, đồng thời đi được đoạn đường $h$ rồi dừng lại. Số dao động toàn phần trong giai đoạn một và hai tương ứng là 18 lần và 17 lần. Giai đoạn ba của thang máy thì con lắc thực hiện được số dao động toàn phần gần đúng bằng bao nhiêu?*

**Lời giải.**

- **Giai đoạn 1:** Chu kì của con lắc $T_1 = 2\pi\sqrt{\dfrac{l}{g + a_1}}$ và vận tốc ở cuối giai đoạn: $v^2 = 2a_1 h$; thời gian chuyển động của thang máy: $t_1 = \sqrt{\dfrac{2h}{a_1}}$.
- **Giai đoạn 2:** Chu kì của con lắc $T_2 = 2\pi\sqrt{\dfrac{l}{g}}$ và thời gian chuyển động của thang máy: $t_2 = \dfrac{2h}{v} = \sqrt{\dfrac{2h}{a_1}} = t_1$.
- **Giai đoạn 3:** Chu kì của con lắc $T_3 = 2\pi\sqrt{\dfrac{l}{g - a_3}}$ và $a_3 = \dfrac{v^2}{2h} = a_1$; thời gian chuyển động của thang máy: $t_3 = \sqrt{\dfrac{2h}{a_3}} = \sqrt{\dfrac{2h}{a_1}} = t_1$.

Số dao động toàn phần: $N_1 = \dfrac{t_1}{T_1};\; N_2 = \dfrac{t_1}{T_2};\; N_3 = \dfrac{t_1}{T_3}$. Ta có

$$\dfrac{N_2}{N_1} = \dfrac{T_1}{T_2} = \sqrt{\dfrac{g}{g + a_1}} = \dfrac{17}{18} \Rightarrow \dfrac{a_1}{g} = \left(\dfrac{18}{17}\right)^2 - 1 = \dfrac{35}{289}.$$

Suy ra

$$\dfrac{N_3}{N_1} = \dfrac{T_1}{T_3} = \sqrt{\dfrac{g - a_1}{g + a_1}} = \sqrt{\dfrac{1 - \dfrac{a_1}{g}}{1 + \dfrac{a_1}{g}}} = \dfrac{\sqrt{254}}{18} \Rightarrow N_3 \approx 16 \text{ lần}.$$

*Nhận xét.* Rất tiếc không có bạn nào có lời giải gửi về Tòa soạn.

*Nguyễn Xuân Quang*

## Bài L2/494

*Đoạn mạch điện $AB$ gồm hai đoạn mạch $AM$ và $MB$ nối tiếp nhau. Trên đoạn $AM$ chứa biến trở và cuộn cảm thuần, trên đoạn $MB$ chỉ chứa tụ điện. Đặt vào hai đầu $A, B$ một điện áp xoay chiều $u_{AB} = U\sqrt{2}\cos\left(100\pi t - \dfrac{\pi}{3}\right)\text{ (V)}$ và điều chỉnh biến trở sao cho công suất tiêu thụ trên đoạn mạch $AB$ đạt cực đại $\mathscr{P}_{\max} = 45\text{ W}$. Biết rằng khi đó điện áp trên đoạn mạch $AM$ có biểu thức là $u_{AM} = 120\sqrt{2}\cos\left(100\pi t + \dfrac{\pi}{4}\right)\text{ (V)}$. Điện dung của tụ có giá trị là bao nhiêu?*

**Lời giải.** Sơ đồ mạch điện được mô tả như hình a và ta có giản đồ vectơ như hình b.

<figure class="thtt-fig">
<img src="{{ '/public/thtt/498/figures/hinh-14-l2-494-mach-dien.svg' | relative_url }}" alt="Sơ đồ mạch điện và giản đồ vectơ bài L2/494">
</figure>

Khi công suất tiêu thụ trên $AB$ cực đại thì: $R = |Z_L - Z_C|$, $\widehat{NAB} = 45^\circ$.

Theo đề bài $\widehat{MAB} = 105^\circ$. Suy ra $\widehat{MAN} = 60^\circ$.

$$U_R = U_{AM}\cos\widehat{MAN} = 120\cos 60^\circ = 60\text{ (V)}; \qquad R = \dfrac{U_R^2}{\mathscr{P}_{\max}} = 80\text{ (}\Omega\text{)}.$$

$$U_L = U_{AM}\sin\widehat{MAN} = 120\sin 60^\circ = 60\sqrt{3}\text{ (V)}; \qquad U_C = U_L + U_R = 60(\sqrt{3} + 1)\text{ (V)}.$$

$$\dfrac{Z_C}{R} = \dfrac{U_C}{U_R} = \sqrt{3} + 1 \Rightarrow Z_C = 218{,}6\text{ (}\Omega\text{)} \quad \text{và} \quad C = 15\text{ (}\mu\text{F)}.$$

*Nhận xét.* Rất tiếc chưa có bạn nào có lời giải đúng bài ra kì này.

*Đinh Thị Thái Quỳnh*
