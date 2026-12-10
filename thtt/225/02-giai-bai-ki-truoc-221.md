---
layout: thtt_article
title: "Giải bài kì trước (Bài T1/221 – T10/221, L1/221 – L2/221)"
slug: "02-giai-bai-ki-truoc-221"
section: "Giải bài kì trước"
issue: 225
month: 3
year: 1996
magazine_pages: "2–7"
lang: vi
permalink: /thtt/225/02-giai-bai-ki-truoc-221/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/225/photos/giai-bai-ki-truoc.webp' | relative_url }}" alt="Minh họa tiêu đề chuyên mục Giải bài kì trước">
  <figcaption>Tiêu đề chuyên mục Giải bài kì trước (THTT Số 225, tr. 2)</figcaption>
</figure>

## Bài T1/221

**Đề bài.** Tìm số tự nhiên $n$ lớn nhất sao cho số $1995$ bằng tổng của $n$ số $a_1, a_2, \dots, a_n$ trong đó các số $a_i$ ($i = 1, 2, \dots, n$) đều là hợp số.

*Lời giải (của bạn Lê Minh Đức, lớp 7A, Thuận Thành, Hà Bắc).*

Ta có $a_1 + a_2 + \dots + a_n = 1995$. Trong các số $a_i$ phải có ít nhất một số lẻ, giả sử là $a_n$. Các số $a_i$ còn lại là hợp số, do đó $a_i \ge 4$ ($i = 1, 2, \dots, n - 1$) còn $a_n$ là hợp số lẻ, do đó $a_n \ge 9$. Vậy:

$$1995 = a_1 + \dots + a_n \ge 4(n - 1) + 9 \implies 1995 \ge 4n + 5 \implies n \le \frac{1990}{4} < 498 \implies n \le 497.$$

Với $n = 497$ ta thấy:

$$1995 = \underbrace{4 + \dots + 4}_{495 \text{ số}} + 6 + 9.$$

Vậy $n$ lớn nhất là $497$.

**Nhận xét.** Các bạn sau đây có lời giải tốt: Nguyễn Minh Phương (9A Việt Trì), Hà Xuân Giáp (6 Thanh Hóa), Bùi Viết Lộc (8A Bế Văn Đàn, Hà Nội), Phạm Vũ Toàn (6 chuyên Từ Liêm, Hà Nội), Đào Quang Tiến (7 Thái Bình), Nguyễn Trọng Hiển (7 Hà Tĩnh), Trần Thị Thủy (9T Hà Tĩnh), Trần Tất Đạt (8A Chu Văn An, Hà Nội), Trần Tuấn Anh (8 Toán Lê Quý Đôn, Nha Trang, Khánh Hòa).

Có hai bạn có đáp số sai. Một số bạn cho đáp số đúng nhưng lập luận chưa chặt chẽ.

*ĐẶNG HÙNG THẮNG*

## Bài T2/221

**Đề bài.** Tìm nghiệm nguyên của phương trình:

$$x(1 + x + x^2) = 4y(y + 1). \tag{1}$$

*Lời giải (của Cao Xuân Hòa, $9\text{A}_1$, Hồng Bàng, Hải Phòng).*

Ta có:

$$(1) \iff 1 + x + x^2 + x^3 = 4y^2 + 4y + 1 \iff (1 + x)(1 + x^2) = (2y + 1)^2. \tag{2}$$

Vì vế phải của (2) là số lẻ nên suy ra $(1 + x)$ và $(1 + x^2)$ đều là số lẻ.

Giả sử $(1 + x, 1 + x^2) = d$, suy ra $d$ cũng là số lẻ. Mặt khác từ $(1 + x) \;\vdots\; d$ suy ra $(1 - x^2) \;\vdots\; d$. Kết hợp với $(1 + x^2) \;\vdots\; d$ suy ra $2 \;\vdots\; d$. Mà $d$ là số lẻ, vậy $d = 1$.

Vì $(1 + x)(1 + x^2)$ là số chính phương (do (2)) mà $(1 + x, 1 + x^2) = 1$, vậy $1 + x$ và $1 + x^2$ đều phải là số chính phương. Ta thấy $x^2, x^2 + 1$ là $2$ số tự nhiên liên tiếp mà đều là số chính phương. Suy ra $x = 0$.

Khi đó theo (1) thì $y = 0$ hoặc $y = -1$.

Vậy ta có $2$ cặp nghiệm của phương trình là $(0, 0)$ và $(0, -1)$.

**Nhận xét.** Một số bạn cũng giải được bài này nhưng trong lập luận còn dài dòng hoặc thiếu chính xác. Các bạn sau đây cũng có lời giải tốt: Nguyễn Trọng Kiên (8T, Trần Đăng Ninh, Nam Định, Nam Hà), Lê Thành Công (7T, Phạm Huy Quang, Đông Hưng, Thái Bình).

*TỔ NGUYÊN*

## Bài T3/221

**Đề bài.** Chứng minh bất đẳng thức:

$$\frac{a^3}{b^2 - bc + c^2} + \frac{b^3}{c^2 - ca + a^2} + \frac{c^3}{a^2 - ab + b^2} \ge 3\frac{ab + bc + ca}{a + b + c}$$

trong đó $a, b, c$ là các số dương.

*Lời giải (dựa theo Mai Ngọc Kha, 9 Toán Trần Đăng Ninh, TP Nam Định).*

Ta có các mẫu thức ở vế trái đều dương, chẳng hạn $b^2 - bc + c^2 = \left(b - \frac{c}{2}\right)^2 + 3\frac{c^2}{4} > 0$; hơn nữa, $a, b, c$ đều dương nên đặt $A$ là biểu thức ở vế trái và $S = (a^2 + b^2 + c^2)^2$, ta có thể tiến hành biến đổi sau đây:

$$S = \left[\sqrt{\frac{a^3}{b^2 - bc + c^2}}\sqrt{(b^2 - bc + c^2)a} + \sqrt{\frac{b^3}{c^2 - ca + a^2}}\sqrt{(c^2 - ca + a^2)b} + \sqrt{\frac{c^3}{a^2 - ab + b^2}}\sqrt{(a^2 - ab + b^2)c}\right]^2.$$

Từ biểu thức này, áp dụng bất đẳng thức Bu-nhi-a-kốp-xki, ta có:

$$S \le A(ab^2 + ac^2 + bc^2 + ba^2 + ca^2 + cb^2 - 3abc) \tag{1}$$

$$\iff A \ge \frac{S}{ab^2 + ac^2 + bc^2 + ba^2 + ca^2 + cb^2 - 3abc}. \tag{2}$$

(Vì ta đã chia $2$ vế của (1) cho một biểu thức dương.)

Ta sẽ chứng minh vế phải của (2) không bé hơn $a + b + c$. Thật vậy, điều đó tương đương với:

$$a^4 + b^4 + c^4 + abc(a + b + c) \ge ab^3 + ac^3 + bc^3 + ba^3 + ca^3 + cb^3. \tag{3}$$

Không làm mất tính tổng quát, giả sử $a \ge b \ge c > 0$, ta có:

$$\begin{aligned}
&a^2(a - b)^2 + (a - b)^2(a + b)(b - c) + c^2(c - a)(c - b) \ge 0 \\
&\iff a^4 - 2a^3b + a^2b^2 + a^3b - a^3c + a^2b^2 - a^2bc - 2a^2b^2 + 2a^2bc - 2ab^3 + 2ab^2c \\
&\quad + b^3a - b^2ac + b^4 - b^3c + c^4 - c^3b - c^3a + c^2ab \ge 0 \\
&\iff a^4 + b^4 + c^4 + abc(a + b + c) \ge ab^3 + ac^3 + bc^3 + ba^3 + ca^3 + cb^3,
\end{aligned}$$

tức là (3) đúng.

Kết hợp (2) với (3), ta có $A \ge a + b + c$, và chỉ còn phải chứng minh:

$$a + b + c \ge 3\frac{ab + bc + ca}{a + b + c}. \tag{4}$$

Thật vậy, ta đã biết $a^2 + b^2 + c^2 \ge ab + bc + ca$ nên $(a + b + c)^2 \ge 3(ab + bc + ca)$; mà $a + b + c > 0$ nên ta có (4), suy ra đpcm.

**Nhận xét.** Nhiều bạn mắc sai lầm cho rằng số nào nhân với số bé hơn $1$ cũng giảm, thật ra điều đó chỉ đúng với các số dương mà thôi.

*ĐẶNG VIỄN*

**Nhận xét.** Giải tốt bài này có các bạn: Nguyễn Như Chuẩn (8NK Thuận Thành, Hà Bắc), Lê Lâm (9 Toán Chuyên Phú Thọ), Nguyễn Minh Phương (9A Minh Phương, Việt Trì, Vĩnh Phú), Hoàng Hải An (9A Chuyên Uông Bí, Quảng Ninh), Phạm Thu Hương ($9\text{A}_1$, Hồng Bàng, Hải Phòng), Bùi Viết Lộc (8A Bế Văn Đàn), Nguyễn Hoàng Lam ($8\text{A}_1$ Chu Văn An, Hà Nội), Cao Thị Ly (9 Năng khiếu Vũ Thư, Thái Bình), Bùi Thị Khánh Thuận (9 Chuyên NK Ý Yên), Nguyễn Trọng Kiên (8T), Mai Ngọc Kha (9T Trần Đăng Ninh, Nam Hà), Mai Thị Thu Sánh (8A Nga Hải, Nga Sơn, Thanh Hóa), Võ Sĩ Nam (9 Chuyên NK Đức Thọ, Hà Tĩnh), Trần Chí Hòa (9CT Đào Duy Từ, Quảng Bình), Nguyễn Hoàng Thành (9/1 Nguyễn Huệ, Đà Nẵng, Quảng Nam Đà Nẵng), Trần Tuấn Anh (8T Lê Quý Đôn, Nha Trang, Khánh Hòa).

*VŨ KIM THỦY*

## Bài T4/221

**Đề bài.** Dựng tam giác $ABC$ vuông ở $A$ biết cạnh $BC$ và độ dài phân giác $AD$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/225/figures/fig-02-t4.svg' | relative_url }}" alt="Hình vẽ Bài T4/221: Đường tròn đường kính BC, phân giác AD kéo dài cắt (O) tại M và cách dựng đoạn x">
  <figcaption>Hình vẽ Bài T4/221</figcaption>
</figure>

*Lời giải.*

**Phân tích.** Giả sử tam giác $ABC$ thỏa mãn yêu cầu của đề bài đã dựng được. Gọi $M$ là giao điểm của $AD$ với đường tròn $(O)$ ngoại tiếp $\triangle ABC$. Đặt $BC = 2a$, $AD = 2d$ và $MD = x$. Ta có $MA = x + 2d$. Kẻ đường kính $MN$. Do $ADON$ là tứ giác nội tiếp nên:

$$MD \cdot MA = MO \cdot MN \implies x(x + 2d) = a \cdot 2a \implies x^2 + 2dx = 2a^2 \implies (x + d)^2 = 2a^2 + d^2.$$

Như vậy $x + d$ là cạnh huyền của tam giác vuông có cạnh góc vuông bằng $a\sqrt{2}$ và $d$. Từ đó suy ra cách dựng đoạn $x$.

**Cách dựng.** Dựng đường tròn tâm $O$ đường kính $BC$ (đã cho trước). Dựng $\triangle BOM$ vuông cân có $OB = OM (= a)$. Dựng $\triangle MBE$ vuông ở $B$ có $BE = d$ ($d$ bằng nửa độ dài phân giác đã cho). Lấy $I$ sao cho $EI = d$. $MI$ chính là độ dài $x$ phải dựng. Từ đó suy ra giao điểm $D$ của phân giác với cạnh $BC$. Nối $M$ với $D$ cắt đường tròn $(O)$ ở $A$. Ta được $\triangle ABC$ cần dựng.

**Chứng minh.** Dành cho bạn đọc.

## Bài T5/221

**Đề bài.** Cho tam giác $ABC$; $O$ là tâm đường tròn nội tiếp tam giác. Một đường thẳng $l$ thay đổi luôn đi qua $O$ cắt tia $CB$, các cạnh $AC, AB$ lần lượt tại các điểm $M, N, P$. Chứng minh rằng biểu thức:

$$\frac{AB}{PA \cdot PB} + \frac{AC}{NA \cdot NC} - \frac{BC}{MB \cdot MC}$$

không phụ thuộc vào vị trí của $l$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/225/figures/fig-02-t5.svg' | relative_url }}" alt="Hình vẽ Bài T5/221: Các đường thẳng qua tâm nội tiếp O song song với ba cạnh tam giác ABC">
  <figcaption>Hình vẽ Bài T5/221</figcaption>
</figure>

*Lời giải.* Qua $O$ kẻ các đường thẳng $EF, GH, IK$ tương ứng song song với $BC, CA, AB$ (hình vẽ), tạo thành các hình bình hành $BEOG, CKOF, AHOI$; hơn nữa, $O$ là tâm đường tròn nội tiếp tam giác $ABC$ nên đó là các hình thoi. Do đó, ta có thể đặt $m = OE = OG = BG$; $n = OK = OF$; $p = OH = OI$. Áp dụng định lí Ta-lét, ta chứng minh được:

$$\frac{m}{PB} = \frac{OG}{PB} = \frac{MG}{MB} = \frac{MB + BG}{MB} = 1 + \frac{BG}{MB}$$

hay

$$\frac{1}{PB} - \frac{1}{MB} = \frac{1}{m}. \tag{1}$$

Tương tự, ta cũng có:

$$\frac{1}{PA} + \frac{1}{NA} = \frac{1}{n} \tag{2} \qquad \text{và} \qquad \frac{1}{MC} + \frac{1}{NC} = \frac{1}{p}. \tag{3}$$

Cộng (1), (2), (3) vế với vế rồi biến đổi, được:

$$\left(\frac{1}{AP} + \frac{1}{BP}\right) + \left(\frac{1}{AN} + \frac{1}{CN}\right) + \left(\frac{1}{CM} - \frac{1}{BM}\right) = \frac{1}{m} + \frac{1}{n} + \frac{1}{p}$$

$$\iff \frac{AB}{PA \cdot PB} + \frac{AC}{NA \cdot NC} - \frac{BC}{MB \cdot MC} = \frac{1}{m} + \frac{1}{n} + \frac{1}{p}$$

không đổi.

**Nhận xét.** Các bạn sau đây có lời giải tốt: Bùi Viết Lộc (8A THCS Bế Văn Đàn – Hà Nội), Trần Thị Thủy (9 Toán Năng khiếu – Hà Tĩnh), Phạm Tuấn Anh (8A Lương Thế Vinh – Hà Nội), Mai Thái Âu (9 Toán Trần Đăng Ninh – Nam Định – Nam Hà), Trần Tuấn Anh (8 Toán Lê Quý Đôn – Nha Trang – Khánh Hòa).

*ĐẶNG VIỄN*

## Bài T6/221

**Đề bài.** Cho ba số $x, y, z$ nguyên dương thỏa mãn hệ thức

$$x^4 + y^4 + z^4 = 1984.$$

Chứng minh rằng số $A = 20^x + 11^y - 1996^z$ không thể là tích của $2$ số tự nhiên liên tiếp.

*Lời giải.* Số $A$ lẽ ra phải là

$$A = 20^x + 11^y - 1993^z.$$

Với số $A$ như đề bài thì bài toán là tầm thường vì $A$ khi đó hiển nhiên là số lẻ và do đó không thể là tích của hai số tự nhiên liên tiếp với mọi $x, y, z \in \mathbb{N}^*$.

Hơn nữa một số bạn (Dương Đình Hùng 11A Nga Sơn, Thanh Hóa; Võ Thanh Tùng, 11 Quốc học Huế; Đỗ Bích Diệp 12B chuyên Hóa ĐHTH; Nguyễn Như Chuẩn 8NK Hà Bắc; Trần Hữu Lực 10CT Quảng Bình; Trần Việt Dũng 10A trường Lê Quý Đôn, Đà Nẵng; Lê Văn Mạnh, 11T Nghệ An) đã chứng minh rằng *không tồn tại* ba số $x, y, z$ nguyên dương thỏa mãn hệ thức

$$x^4 + y^4 + z^4 = 1984.$$

*ĐẶNG HÙNG THẮNG*

## Bài T7/221

**Đề bài.** Cho các dãy $\{a_n\}, n \in \mathbb{N}^*$; $\{b_n\}, n \in \mathbb{N}^*$ thỏa mãn các công thức sau:

$$a_n = 1 + \frac{n(1 + n)}{1 + n^2} + \dots + \frac{n^n(1 + n^n)}{1 + n^{2n}} \quad \forall n \in \mathbb{N}^*$$

$$b_n = \left(\frac{a_n}{n + 1}\right)^{\frac{1}{n(n + 1)}} \quad \forall n \in \mathbb{N}^*.$$

Tìm $\lim_{n \to \infty} b_n$?

*Lời giải (của Phan Duy Hùng, 12CT THPT Đào Duy Từ – Quảng Bình).*

Dễ thấy có:

$$1 \le \frac{n^k(1 + n^k)}{1 + n^{2k}} \le 2 \quad \forall n \in \mathbb{N}^* \text{ và } \forall k = \overline{1, n}.$$

Do đó từ công thức xác định $a_n$ ta có:

$$n + 1 \le a_n \le 2n + 1 < 2(n + 1) \quad \forall n \in \mathbb{N}^*.$$

Suy ra:

$$1 \le b_n \le 2^{\frac{1}{n(n + 1)}} < 2^{\frac{1}{n}} \quad \forall n \in \mathbb{N}^*. \tag{1}$$

Mà

$$2^{\frac{1}{n}} = (\underbrace{2 \cdot 1 \cdot 1 \dots 1}_{n \text{ số}})^{\frac{1}{n}} < \frac{(n - 1) + 2}{n} = 1 + \frac{1}{n}.$$

Nên từ (1) suy ra:

$$1 \le b_n < 1 + \frac{1}{n} \quad \forall n \in \mathbb{N}^*. \tag{2}$$

Do $\lim_{n \to \infty} 1 = \lim_{n \to \infty} \left(1 + \frac{1}{n}\right) = 1$ nên từ (2) ta được:

$$\lim_{n \to \infty} b_n = 1.$$

**Nhận xét.**

1. Giải tương tự như trên còn có các bạn: Hà Duy Hưng (11 chuyên Tin PTNK Trần Phú, Hải Phòng); Nguyễn Quang Nguyên (11CT Hà Tây); Nguyễn Xuân Sơn, Dương Văn Yên, Nguyễn Cảnh Hào (11CT PTTH Phan Bội Châu, Nghệ An); Nguyễn Minh Tuấn (11T PTTH Đào Duy Từ, Quảng Bình) và Lê Anh Vũ (12CT Quốc học Huế).
2. Ngoài các bạn đã nêu tên ở trên, các bạn sau đây cũng có lời giải tốt: Trần Hoàng Việt (12A PTTH Chí Linh, Hải Hưng); Nguyễn Sĩ Phong, Nguyễn Quốc Thắng, Vũ Việt Anh (10A PTCT ĐHSP Đại học Quốc gia Hà Nội); Lê Văn Cường, Nguyễn Ngọc Hưng (11T Lam Sơn, Thanh Hóa), Lưu Trường Huy (12A PTTH Ba Đình, Nga Sơn – Thanh Hóa); Hồ Hữu Thọ (11A PTTH Nghĩa Đàn, Nghệ An); Nguyễn Minh Tuấn, Trần Thanh Tú (11CT PTTH Đào Duy Từ, Quảng Bình); Nguyễn Ngọc Tuấn (11CT trường chuyên Quảng Trị); Trần Anh Luân, Phan Anh Huy ($11\text{A}_1$ PTTH Lê Quý Đôn, Đà Nẵng) và Nguyễn Nhật Nam ($12\text{A}_1$ PTTH Vũng Tàu, Bà Rịa – Vũng Tàu).
3. Bạn Nguyễn Nhật Nam đã chứng minh đúng khẳng định sau: «Với $\{a_n\}$ là dãy được xác định trong bài đã ra, và với $k \in \mathbb{N}^*$ cho trước ta có $\lim_{n \to \infty} (n^k \cdot a_n)^{\frac{1}{n(n + 1)}} = 1$.»
4. Để giải bài đã ra, không ít bạn đã có nhiều cố gắng trong việc đưa ra các đánh giá khá phức tạp và vì thế làm cho lời giải trở nên rườm rà, cồng kềnh.
5. Một số bạn đã phạm phải những sai lầm về kiến thức cơ bản, chẳng hạn:
   - Từ $x_n < y_n \;\forall n \in \mathbb{N}^*$ suy ra $\lim_{n \to \infty} x_n < \lim_{n \to \infty} y_n$ (!?).
   - Từ $\frac{a_n}{n + 1} = \frac{1}{n + 1} + \sum_{k = 1}^{n} \frac{n^k(n^k + 1)}{(n + 1)(1 + n^{2k})}$ suy ra $\lim_{n \to \infty} \frac{a_n}{n + 1} = \lim_{n \to \infty} \frac{1}{n + 1} + \sum_{k = 1}^{n} \lim_{n \to \infty} \frac{n^k(1 + n^k)}{(n + 1)(1 + n^{2k})}$ (!?).

*NGUYỄN KHẮC MINH*

## Bài T8/221

**Đề bài.** Chứng minh bất đẳng thức sau đây ($a, b, c > 0$):

$$\frac{a^2 + b^2}{a + b} + \frac{b^2 + c^2}{b + c} + \frac{c^2 + a^2}{c + a} \le 3\frac{a^2 + b^2 + c^2}{a + b + c}. \tag{1}$$

*Lời giải (của đa số các bạn).*

$$\begin{aligned}
(1) &\iff (a + b + c)\left[\frac{a^2 + b^2}{a + b} + \frac{b^2 + c^2}{b + c} + \frac{c^2 + a^2}{c + a}\right] \le 3(a^2 + b^2 + c^2) \\
    &\iff \frac{c(a^2 + b^2)}{a + b} + \frac{b(c^2 + a^2)}{c + a} + \frac{a(b^2 + c^2)}{b + c} \le a^2 + b^2 + c^2 \\
    &\iff c^2 - \frac{c(a^2 + b^2)}{a + b} + b^2 - \frac{b(c^2 + a^2)}{c + a} + a^2 - \frac{a(b^2 + c^2)}{b + c} \ge 0 \\
    &\iff \frac{ac(c - a)}{a + b} + \frac{bc(c - b)}{a + b} + \frac{ab(b - a)}{c + a} + \frac{bc(b - c)}{c + a} + \frac{ab(a - b)}{b + c} + \frac{ac(a - c)}{b + c} \ge 0 \\
    &\iff \frac{ac(c - a)^2}{(a + b)(b + c)} + \frac{bc(c - b)^2}{(a + b)(a + c)} + \frac{ab(b - a)^2}{(a + c)(b + c)} \ge 0.
\end{aligned}$$

Bất đẳng thức cuối cùng hiển nhiên đúng.

**Nhận xét.**

1. Nhiều bạn còn có nhiều cách giải khác bằng cách sử dụng các bất đẳng thức cơ bản Bu-nhi-a-kốp-xki.
2. Một số bạn đã mở rộng và chứng minh đúng bất đẳng thức dạng tổng quát: Cho $a_1, a_2, \dots, a_n > 0$; đặt $S_1 = a_1 + a_2 + \dots + a_n$; $S_2 = a_1^2 + a_2^2 + \dots + a_n^2$. Khi đó:

$$\sum_{i = 1}^{n} \frac{S_2 - a_i^2}{S_1 - a_i} \le n \cdot \frac{S_2}{S_1}.$$

3. Tòa soạn đã nhận được các lời giải đúng của các bạn:
   - *Hà Nội:* Nguyễn Tuấn Ngọc, Trần Nguyên Ngọc (ĐHKHTN), Nguyễn Xuân Nguyên, Trần Tất Đạt, Lê Trọng Thuận, Nguyễn Hoàng Lam (Chu Văn An), Đinh Trung Hằng (Mari Quiri), Nguyễn Hữu Cường, Nguyễn Sĩ Phong, Vũ Việt Anh, Nguyễn Quốc Thắng (ĐHSP), Bùi Viết Lộc (Bế Văn Đàn).
   - *TP. Hồ Chí Minh:* Nguyễn Ngọc Biên.
   - *Hải Phòng:* Hà Duy Hưng, Tạ Thiện Toàn, Nguyễn Phan Anh, Phạm Đức Anh, Nguyễn Hữu Tuấn.
   - *Hải Hưng:* Nguyễn Quốc Khánh, Nguyễn Văn Luật (Phúc Thành), Trần Hoàng Việt, Nguyễn Thanh Tùng (Chí Linh), Lê Đại Nguyên, Dương Mạnh Hùng (Mĩ Văn), Hoàng Văn Dũng (Nam Thanh).
   - *Nghệ An:* Nguyễn Anh Vũ, Nguyễn Việt Dũng, Lê Văn An, Nguyễn Xuân Quảng, Phan Đức Lĩnh, Hồ Hữu Thọ (Nghĩa Đàn), Nguyễn Cảnh Hào, Nguyễn Đức Cảnh, Trương Xuân Thung, Phạm Tuấn Anh, Nguyễn Xuân Sơn, Lê Quang Hường, Nguyễn Thái Bình, Nguyễn Hồng Chung, Dương Văn Yên, Kiều Thu Hiền, Nguyễn Hà Thanh, Trần Nam Dũng.
   - *Hà Tĩnh:* Nguyễn Đức Xuân Bình.
   - *Thanh Hóa:* Đỗ Hồng Sơn, Hoàng Hà, Nguyễn Ngọc Hưng, Lê Văn Cường, Lưu Trường Huy, Lê Xuân Dũng.
   - *Quảng Trị:* Hoàng Việt Phương (Đông Hà), Nguyễn Ngọc Tuấn, Nguyễn Việt Tiến (Vĩnh Linh).
   - *Quảng Bình:* Nguyễn Minh Tuấn, Trần Mai Sơn Hà, Bùi Ngọc Thanh, Phan Huy Hùng, Lê Chí Thọ, Phạm Hồng Thái.
   - *Thừa Thiên – Huế:* Lê Anh Vũ, Đoàn Xuân Vinh, Võ Thanh Tùng, Trần Thanh Quang.
   - *Đà Nẵng:* Phan Anh Huy.
   - *Nam Hà:* Đỗ Ngọc Anh, Vũ Mạnh Hải.
   - *Vĩnh Phú:* Nguyễn Minh Phương.
   - *Hà Tây:* Đỗ Anh Tuấn, Nguyễn Anh Nguyên.
   - *Thái Bình:* Trần Công Cường, Nguyễn Ngọc Khánh.
   - *Phú Yên:* Trịnh Ái Quốc.
   - *Khánh Hòa:* Nguyễn Lệ Hoàng Anh.
   - *Đồng Nai:* Phạm Hoài Lăng.
   - *Tiền Giang:* Lê Văn Lai.
   - *Quảng Ninh:* Nguyễn Hoàng Công.
   - *Hòa Bình:* Hà Khánh Toàn.

*NGUYỄN VĂN MẬU*

## Bài T9/221

**Đề bài.** Giả sử $O$ là một điểm nằm trong tam giác $ABC$. Các đường thẳng $OA, OB, OC$ cắt các cạnh $BC, CA, AB$ lần lượt ở $A', B', C'$. Tìm tập hợp những điểm $O$ sao cho:

$$s^2(OAC') + s^2(OBA') + s^2(OCB') = s^2(OBC') + s^2(OCA') + s^2(OAB').$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/225/figures/fig-02-t9.svg' | relative_url }}" alt="Hình vẽ Bài T9/221: Các diện tích s1, s'1, s2, s'2, s3, s'3 trong tam giác ABC">
  <figcaption>Hình vẽ Bài T9/221</figcaption>
</figure>

*Lời giải (dựa theo Nguyễn Hữu Cầu, 10CT, trường PTTH chuyên Đào Duy Từ, Quảng Bình).*

Đặt $s(OA'B) = s_1, s(OA'C) = s'_1$; $s(OB'C) = s_2, s(OB'A) = s'_2$; $s(OC'A) = s_3, s(OC'B) = s'_3$ và $s_1 + s'_1 = x, s_2 + s'_2 = y, s_3 + s'_3 = z$.

Thế thì ta được:

$$\frac{s_1}{s_3 + s'_3} = \frac{s'_1}{s_2 + s'_2} = \frac{OA'}{OA} = \frac{s_1 + s'_1}{s_3 + s'_3 + s_2 + s'_2} = \frac{x}{y + z}.$$

Suy ra: $s_1 = \frac{zx}{y + z}$, $s'_1 = \frac{xy}{y + z}$.

Tương tự:

$$s_2 = \frac{xy}{z + x}, \quad s'_2 = \frac{yz}{z + x}; \qquad s_3 = \frac{yz}{x + y}, \quad s'_3 = \frac{zx}{x + y}.$$

Từ giả thiết: $s_1^2 + s_2^2 + s_3^2 = {s'_1}^2 + {s'_2}^2 + {s'_3}^2$ (*).

Thay các giá trị của $s_i$ và $s'_i$ ($i = 1, 2, 3$) vào (*), ta được:

$$\begin{aligned}
(*) &\iff \left(\frac{zx}{y + z}\right)^2 + \left(\frac{xy}{z + x}\right)^2 + \left(\frac{yz}{x + y}\right)^2 = \left(\frac{xy}{y + z}\right)^2 + \left(\frac{yz}{z + x}\right)^2 + \left(\frac{zx}{x + y}\right)^2 \\
    &\iff \frac{x^2(y - z)}{y + z} + \frac{y^2(z - x)}{z + x} + \frac{z^2(x - y)}{x + y} = 0 \\
    &\iff \frac{(x - y)(y - z)(z - x)(x + y + z)^2}{(y + z)(z + x)(x + y)} = 0 \\
    &\iff (x - y)(y - z)(z - x) = 0 \iff \begin{bmatrix} x = y \\ y = z \\ z = x. \end{bmatrix}
\end{aligned}$$

Vậy tập hợp những điểm $O$ thỏa mãn (*) là ba đoạn trung tuyến của tam giác $ABC$ (không kể các đầu mút của chúng).

**Nhận xét.**

$1^\circ$) Những bạn sau đây có lời giải tốt: Nguyễn Tiến Mạnh (10A PTTH Ngô Sĩ Liên, Hà Bắc), Nguyễn Ngọc Hưng (11T Lam Sơn, Thanh Hóa), Nguyễn Minh Tuấn (11T), Phan Duy Hùng (12CT Đào Duy Từ, Quảng Bình), Lê Anh Vũ (12CT Quốc học Huế), Trần Hoàng Việt (12A PTTH Chí Linh, Hải Hưng), Trịnh Kim Chi (10T PTTH năng khiếu Hà Tĩnh), Phan Anh Huy ($11\text{A}_1$ PTTH Lê Quý Đôn, Đà Nẵng), Lê Hồng Hà (10CT ĐHSP Vinh).

$2^\circ$) Nhiều bạn biết sử dụng định lí Céva, từ đó thiết lập hệ thức sau đây:

$$s_1 + s_2 + s_3 = s'_1 + s'_2 + s'_3. \tag{1}$$

Sau đó, cũng dễ dàng thiết lập thêm hệ thức:

$$s_2s_3 + s_3s_1 + s_1s_2 = s'_2s'_3 + s'_3s'_1 + s'_1s'_2. \tag{2}$$

Từ (*), (1) và (2), suy ra $\{s_1, s_2, s_3\} = \{s'_1, s'_2, s'_3\}$, nghĩa là $(s'_1, s'_2, s'_3)$ là một hoán vị của $(s_1, s_2, s_3)$ (Định lí Vi-ét về tính chất các nghiệm của phương trình bậc $3$).

Xét các hoán vị khác nhau của hai tập hợp số trên, ta đi đến kết luận: Muốn cho điểm $O$ nằm trong tam giác $ABC$ thỏa mãn điều kiện (*), cần và đủ là $O$ phải nằm trên một trong ba đường trung tuyến của tam giác đã cho (trừ các đỉnh và các trung điểm của ba cạnh).

*NGUYỄN ĐĂNG PHẤT*

## Bài 10/221

**Đề bài.** Trong không gian cho hai đường thẳng chéo nhau $a$ và $b$. $M$ và $N$ là hai điểm chuyển động lần lượt trên $a$ và $b$ sao cho đường thẳng $MN$ hợp với $a$ và $b$ những góc bằng nhau. Tìm quỹ tích trung điểm $P$ của đoạn thẳng $MN$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/225/figures/fig-02-t10.svg' | relative_url }}" alt="Hình vẽ Bài 10/221: Phép chiếu vuông góc lên mặt phẳng trung trực pi của đoạn vuông góc chung AB">
  <figcaption>Hình vẽ Bài 10/221</figcaption>
</figure>

*Lời giải 1.* Gọi $AB$ là đoạn vuông góc chung của $a$ và $b$, $A = AB \perp a$, $B = AB \perp b$.

Gọi $\pi$ là mặt phẳng trung trực của $AB$, thế thì $\pi$ song song và cách đều $a$ và $b$; $a'$ và $b'$ là hình chiếu vuông góc lần lượt của $a$ và $b$ trên $\pi$. Hạ $PC \perp a$ ($C \in a$) và $PD \perp b$ ($D \in b$), dễ thấy rằng:

$$(a, MN) = (b, MN) \quad (1) \iff \widehat{AMN} = \widehat{BNM} \text{ (với } MP = PN\text{)} \iff PC = PD. \tag{2}$$

Gọi $C'$ và $D'$ là hình chiếu của $C$ và $D$ trên $\pi$, thế thì $C' = CC' \cap a'$ và $D' = DD' \cap b'$ và $CC' = DD'$. Theo định lí ba đường vuông góc, ta có $PC' \perp a'$ tại $C'$ và $PD' \perp b'$ tại $D'$. Do đó, theo định lí về đường vuông góc và đường xiên, ta được:

$$PC = PD \iff PC' = PD'. \tag{3}$$

Tóm lại: $(1) \iff (3)$.

Bài toán không gian quy về bài toán trong mặt phẳng $\pi$: Tìm quỹ tích những điểm $P$ trong $\pi$ cách đều hai đường thẳng $a'$ và $b'$ (cắt nhau ở $O$).

Dễ thấy rằng trong mặt phẳng $(\pi)$, quỹ tích của $P$ là hai đường thẳng vuông góc $Ox$ và $Oy$, phân giác của các góc tạo bởi hai đường thẳng cắt nhau $a'$ và $b'$.

**Nhận xét.**

$1^\circ$) Trong lời giải trên đây chúng ta đã sử dụng phép chiếu vuông góc (lên mặt phẳng song song cách đều hai đường thẳng chéo nhau $a$ và $b$) và đưa bài toán tìm quỹ tích trong không gian về một bài toán tìm quỹ tích trong mặt phẳng đơn giản hơn. Cũng trong lời giải trên đây, chúng ta không cần tách bạch hai phần chứng minh thuận và đảo; hai phần này đã được trình bày gộp trên cơ sở vận dụng điều kiện cần và đủ của điều kiện đặt ra của đề toán.

$2^\circ$) Ngoài cách giải trên (phương pháp tổng hợp) bốn bạn sau đây đã giải bài toán bằng phương pháp véctơ, đó là các bạn: Đinh Trung Hằng (12M Trường dân lập Mari – Quyri Hà Nội), Phạm Minh Hoàng ($12\text{A}_1$ PTTH Kim Liên, Hà Nội), Lưu Trường Huy (12A PTTH Ba Đình, Nga Sơn, Thanh Hóa) và Lê Chí Thọ (12CT Đào Duy Từ, Quảng Bình).

*Lời giải 2.* Gọi $\vec{a}, \vec{b}$ và $\vec{c}$ là các véctơ đơn vị chỉ phương của các đường thẳng $a, b$ và $(AB)$, rồi biểu diễn $\overrightarrow{MN}$ theo $\vec{a}, \vec{b}$ và $\vec{c}$. Thế thì điều kiện của bài toán đặt ra được biểu thị bởi đẳng thức:

$$|\overrightarrow{MN} \cdot \vec{a}| = |\overrightarrow{MN} \cdot \vec{b}|.$$

Từ đó, ta cũng thu được kết quả như đã chỉ ra trong lời giải 1.

$3^\circ$) Một số bạn đã bỏ sót một đường thẳng trong tập hợp hai đường thẳng $Ox$ và $Oy$, thậm chí có hai bạn đã giải sai: quỹ tích của $P$ là một mặt phẳng!!

$4^\circ$) Ngoài $4$ bạn nêu trên, các bạn sau đây có lời giải tốt: Đoàn Xuân Vinh (11CT), Lê Anh Vũ (12CT Quốc học Huế), Nguyễn Ngọc Khánh (11A PTTH chuyên Thái Bình), Trần Nam Dũng (10CT trường Phan Bội Châu, Nghệ An), Phạm Duy Hùng (12CT Đào Duy Từ, Quảng Bình).

*NGUYỄN ĐĂNG PHẤT*

## Bài L1/221

**Đề bài.** Một vật $A$ khối lượng $m_1$ và vật $B$ khối lượng $m_2$ nối với nhau bằng một lò xo có khối lượng không đáng kể (hình vẽ). Vật $A$ thực hiện những dao động tự do với biên độ $A$ và tần số góc $\omega$. Để hệ thống không tách khỏi mặt sàn, biên độ dao động $A$ là bao nhiêu?

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/225/figures/fig-02-l1.svg' | relative_url }}" alt="Hình vẽ Bài L1/221: Hai vật A, B nối bằng lò xo thẳng đứng trên mặt sàn">
  <figcaption>Hình vẽ Bài L1/221</figcaption>
</figure>

*Hướng dẫn.* Gọi $k$ là hệ số đàn hồi của lò xo: $k = m_1 \omega^2$.

Ở vị trí cân bằng $x_0$ của vật $A$: $k x_0 = m_1 g$.

Áp lực của hệ nén lên mặt sàn khi li độ dao động vật $A$ là $x$:

$$F = m_2 g + k(x_0 + x) = (m_1 + m_2)g + kx.$$

Vì $-A \le x \le A$ nên $F_{\min} = (m_1 + m_2)g - kA = (m_1 + m_2)g - m_1 \omega^2 A$. Để hệ thống không tách khỏi mặt sàn:

$$F_{\min} \ge 0 \implies A \le \frac{(m_1 + m_2)g}{m_1 \omega^2}.$$

**Nhận xét.** Các bạn có lời giải tốt: Nguyễn Đình Thịnh (11L PTTH Phan Bội Châu, Vinh, Nghệ An); Tạ Thiện Toàn ($12\text{A}_1$ PTTH Trần Nguyên Hãn, Hải Phòng); Nguyễn Văn Hiếu ($11\text{A}_2$ PTTH chuyên Lê Quý Đôn, Đà Nẵng); Phan Văn Bình (11 Nguyễn Huệ, Tuy Hòa, Phú Yên); Nguyễn Biên Thùy (11B PTTH Bỉm Sơn, Thanh Hóa); Lê Văn Lai (12D PTTH Cái Bè, Tiền Giang); Lê Quang Thành (11CL chuyên Quảng Trị); Lê Trần Thế Duy (10L Lê Khiết, Quảng Ngãi); Phùng Duy Hưng ($\text{B}_0$ 11B chuyên Lí, ĐHTH Hà Nội); Đoàn Định Trung (11L PTTH Hà Nội – Amsterdam); Vũ Mạnh Hải (12A PTTH Duy Tiên A, Nam Hà).

*MAI ANH*

## Bài L2/221

**Đề bài.** Cho mạch điện như hình vẽ, cho biết $E_1 = 10\,\text{V}$, $r_1 = r_2$; $E_2 = 6\,\text{V}$, $R_1 = 2r_2$. Khi $K_1$ và $K_2$ đóng, $A_2$ chỉ $3{,}6\,\text{A}$; khi $K_2$ đóng, $A_1$ chỉ $\frac{9}{7}\,\text{A}$. Khi $K_3$ đóng, $A_2$ chỉ $2{,}5\,\text{A}$, $A_1$ chỉ $3\,\text{A}$. Bỏ qua điện trở của dây nối và ampe kế, hãy tính $R_4$, $R_2$ và cường độ dòng điện qua $R_2$ khi $K_3$ đóng.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/225/figures/fig-02-l2.svg' | relative_url }}" alt="Hình vẽ Bài L2/221: Sơ đồ mạch điện gồm hai nguồn E1, E2, bốn điện trở và ba khóa K1, K2, K3">
  <figcaption>Hình vẽ Bài L2/221</figcaption>
</figure>

*Hướng dẫn giải.* Khi $K_1$ và $K_2$ đóng, vẽ lại mạch điện ta thấy sơ đồ mắc mạch: $E_1 \parallel E_2 \parallel R_1$; áp dụng định luật Ôm cho đoạn mạch:

$$U_{AB} = E_1 - I_{A_1} r = I_1 R_1 = I_1 \cdot 2r = E_2 + I_2 r_2;$$

rút ra $r = \frac{10}{9}\,\Omega$.

Khi $K_2$ đóng, vẽ lại mạch điện ta có sơ đồ: $(E_2 \parallel R_1) \text{ nt } R_3 \text{ nt } E_1$; áp dụng định luật Ôm rút ra $R_3 = \frac{10}{3}\,\Omega$. Khi $K_3$ đóng, ta thấy hai cực của $E_1$ mắc vào hai đầu $A$ và $B$, còn hai cực của $E_2$ mắc vào hai đầu $C$ và $D$. Áp dụng định luật Ôm cho các đoạn mạch và áp dụng hệ thức giữa các dòng điện tại các nút, rút ra $I_2 = 0{,}75\,\text{A}$, $R_2 = \frac{70}{27}\,\Omega$ và $R_4 = \frac{17}{9}\,\Omega$.

**Nhận xét.** Các bạn có lời giải tốt: Nguyễn Đình Thịnh (11L PTTH Phan Bội Châu, Vinh, Nghệ An); Nguyễn Biên Thùy (11B PTTH Bỉm Sơn, Thanh Hóa); Phùng Duy Hưng ($\text{B}_0$ 11B chuyên Lí, ĐHTH Hà Nội); Lê Đức Dũng (10CL Đào Duy Từ, Quảng Bình); Nguyễn Thành Hưng (10L chuyên Lê Khiết, Quảng Ngãi); Nguyễn Hà Thanh (11CT ĐHSP Vinh); Lê Quang Thành (11CL chuyên Quảng Trị); Lê Trần Thế Duy (10L Lê Khiết, Quảng Ngãi); Nguyễn Ngọc Kiên (11A PTTH Thái Bình); Trần Mai Sơn Hà (10CL Đào Duy Từ, Quảng Bình).

*MA*
