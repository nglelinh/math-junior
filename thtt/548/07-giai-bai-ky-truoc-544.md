---
layout: thtt_article
title: "Giải bài kỳ trước (Số 544)"
slug: "07-giai-bai-ky-truoc-544"
section: "Giải bài kỳ trước"
author: "Nhiều tác giả"
issue: 548
month: 2
year: 2023
magazine_pages: "24–33"
pages: "24–33"
lang: vi
permalink: /thtt/548/07-giai-bai-ky-truoc-544/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/548/photos/sec-giai-bai-ky-truoc.webp' | relative_url }}" alt="Chuyên mục Giải bài kỳ trước">
</figure>

## Bài T1/544

*Tính tổng tất cả các ước số lẻ lớn nhất của các số $2022, 2023, \dots, 4044$.*

**Lời giải.** *Nhận xét:* Mỗi số nguyên dương $a$ luôn viết được một cách duy nhất thành tích của lũy thừa của $2$ và một số lẻ, dạng $a = 2^n \cdot b$ với số mũ tự nhiên $n$ và số lẻ $b$.

Thực vậy, nếu $a$ là số lẻ thì lấy $n = 0$; nếu $a$ là số chẵn thì chia $a$ cho $2$, nếu thương là số chẵn thì tiếp tục chia thương đó cho $2$, giả sử chia được $n$ lần đến khi được thương là số lẻ $b$ thì có $a = 2^n \cdot b$, lúc đó $b$ là ước số lẻ lớn nhất của $a$. Giả sử $a = 2^n \cdot b = 2^m \cdot c$ với $n \le m$ và $b, c$ lẻ, thì $b = 2^{m-n} \cdot c$; do $b, c$ cùng lẻ nên $m = n$ và $b = c$.

Trở lại bài toán. Xét hai số nguyên bất kì $a < c$ trong dãy $2022, \dots, 4043$. Nếu $a = 2^n \cdot b$ và $c = 2^m \cdot b$ có cùng ước số lẻ lớn nhất thì $n < m \Rightarrow n + 1 \le m$, suy ra:

$$c = 2^m \cdot b \ge 2^{n+1} \cdot b = 2a \ge 2 \cdot 2022 = 4044,$$

vô lí. Vậy 2022 số từ $2022$ đến $4043$ có các ước số lẻ lớn nhất đôi một khác nhau và nằm trong tập $\{1; 3; 5; \dots; 4043\}$ (gồm đúng 2022 số lẻ). Bằng quy nạp, $1 + 3 + \dots + (2k - 1) = k^2$, nên tổng các ước số lẻ lớn nhất từ $2022$ đến $4043$ là $2022^2$. Số $4044$ có ước số lẻ lớn nhất là $1011$. Vậy tổng cần tìm là:

$$1011 + 2022^2 = 1011 + 4088484 = 4089495.$$

*Nhận xét.* Bài toán khó nên không có em nào giải đúng. *— Nguyễn Việt Hải*

## Bài T2/544

*Cho tam giác $ABC$ có $\widehat{B} = 80^\circ$, $\widehat{C} = 60^\circ$. Trên tia đối của tia $CB$ lấy điểm $M$ sao cho $\widehat{MAB} = 60^\circ$. So sánh độ dài hai đoạn thẳng $BM$ và $AC$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/548/figures/fig-07-t2.svg' | relative_url }}" alt="Hình vẽ lời giải bài T2/544">
  <figcaption>Dựng tam giác đều $CAN$ và điểm $I \in AM$ sao cho $AI = AB$.</figcaption>
</figure>

**Lời giải.** Trong $\triangle ABC$ có $\widehat{A} = 40^\circ$. Dựng tam giác đều $CAN$ (như hình vẽ), ta có $\widehat{MAC} = \widehat{BAN} = 60^\circ - 40^\circ = 20^\circ$.

Lấy điểm $I$ trên $AM$ sao cho $AI = AB$. Hai tam giác $ICA$ và $BNA$ bằng nhau (c.g.c) vì $AC = AN$, $AI = AB$ và $\widehat{MAC} = \widehat{BAN}$. Do đó $CI = BN$, $\widehat{ICA} = \widehat{BNA}$. Trong $\triangle MCI$:

$$\widehat{IMC} = 180^\circ - (\widehat{B} + \widehat{MAB}) = 40^\circ,\qquad \widehat{MIC} = \widehat{MAC} + \widehat{ICA} = \widehat{MAC} + \widehat{BNA} = 20^\circ + 60^\circ = 80^\circ.$$

Do đó $MC > IC = BN$. Ta có $BM = BC + CM > BC + BN = CN = CA$ (vì $\triangle NCA$ đều). Vậy $BM > AC$.

*Ghi nhận lời giải đúng:* Lương Thị Hải Yến, Hoàng Văn Nhân (Nghệ An); Lê Tuấn Hiệp (Hưng Yên). *— Vũ Đình Hòa*

## Bài T3/544

*Tìm tất cả các số tự nhiên $a$ sao cho $3a^{2n} + 6a^n + 27$ là số chính phương với mọi số nguyên dương $n$.*

**Lời giải.**

**Cách 1.** Đặt $3a^{2n} + 6a^n + 27 = b^2$ ($b \in \mathbb{N}^*$). Vì $b^2 \vdots 3$ nên $b = 3k$ ($k \in \mathbb{N}^*$), suy ra $a^{2n} + 2a^n + 9 = 3k^2 \Leftrightarrow (a^n + 1)^2 + 8 = 3k^2$.

Ta có $(a^n + 1)^2 < 3k^2 \Rightarrow a^n + 1 < \sqrt{3}k \Rightarrow a^n + 2 \le \sqrt{3}k$ (với $\sqrt{3}k$? Thực tế xét trực tiếp theo lời giải tạp chí: từ $a^n + 2 \le \sqrt{3}k$ hoặc $a^n + 1 < \sqrt{3}k$ kết hợp tính nguyên khi xét $n=1$: với $a^n + 2 \le \sqrt{3}k \Rightarrow a^{2n} + 4a^n + 4 \le 3k^2 = a^{2n} + 2a^n + 9 \Rightarrow 2a^n \le 5 \Rightarrow a^n < 3$).

Do $a \in \mathbb{N}$ nên $a \in \{0; 1; 2\}$. Thử trực tiếp:
- $a = 0$: $27$ không chính phương;
- $a = 1$: $3 + 6 + 27 = 36 = 6^2$ thỏa mãn với mọi $n \in \mathbb{N}^*$;
- $a = 2$, $n = 1$: $51$ không chính phương.

Vậy $a = 1$.

**Cách 2.** Với $a \ge 7$, chọn $n = 1$ và $n = 2$ ta có $3a^2 + 6a + 27$ và $3a^4 + 6a^2 + 27$ đều chính phương và chia hết cho $3$, suy ra $A = \dfrac{1}{9}(3a^2 + 6a + 27)(3a^4 + 6a^2 + 27) = (a^2 + 2a + 9)(a^4 + 2a^2 + 9)$ cũng là số chính phương. Mặt khác:

$$A - (a^3 + a^2 + 5a - 3)^2 = 8(a + 3)^2 > 0,$$

$$A - (a^3 + a^2 + 5a - 2)^2 = -2a^3 + 6a^2 + 38a + 77 = -(a - 7)[(a + 2)^2 + 5] - 49 < 0.$$

Do vậy $(a^3 + a^2 + 5a - 3)^2 < A < (a^3 + a^2 + 5a - 2)^2$, vô lí. Kiểm tra bảng giá trị $3a^2 + 6a + 27$ cho $a \in \{0, 1, 2, 3, 4, 5, 6\}$ được lần lượt $27, 36, 51, 72, 99, 132, 171$: chỉ $a = 1$ cho số chính phương $36$ (và thỏa mãn với mọi $n$). Vậy $a = 1$.

*Tuyên dương lời giải tốt:* Trần Việt Anh (Hà Nội); Hoàng Thu Hoài (Thái Nguyên); Nguyễn Văn Việt (Nghệ An). *— Phạm Thị Bạch Ngọc*

## Bài T4/544

*Cho hình thang $ABCD$ ($AB \parallel CD$, $AB < CD$). Gọi $M, N$ lần lượt là trung điểm của $AB, CD$. Qua $A$ kẻ đường thẳng $(d_1)$ vuông góc với $AD$. Qua $B$ kẻ đường thẳng $(d_2)$ vuông góc với $BC$. Chứng minh rằng nếu $CD - AB = 2MN$ thì ba đường thẳng $(d_1), (d_2)$ và $MN$ đồng quy.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/548/figures/fig-07-t4.svg' | relative_url }}" alt="Hình vẽ lời giải bài T4/544">
  <figcaption>Giao điểm $P = AD \cap BC$ và hình chữ nhật $APBK$.</figcaption>
</figure>

**Lời giải.** Gọi $K$ là giao điểm của $d_1$ và $d_2$, $P$ là giao điểm của $AD$ và $BC$. Theo bổ đề hình thang ta có $M, N, P$ thẳng hàng. Áp dụng hệ quả định lí Thales:

$$\frac{PA}{PD} = \frac{PM}{PN} = \frac{AM}{DN} \Rightarrow \frac{PM}{MN} = \frac{AM}{DN - AM}.$$

Vì $CD - AB = 2MN$ nên $DN - AM = MN$, suy ra $\dfrac{PM}{MN} = \dfrac{AM}{MN} \Rightarrow PM = AM$. Mà $M$ là trung điểm của $AB$ nên $\triangle APB$ vuông tại $P$. Từ đó suy ra $APBK$ là hình chữ nhật, nên $P, M, K$ thẳng hàng. Vậy $d_1, d_2, MN$ đồng quy.

*Ghi nhận lời giải tốt:* Đỗ Tuấn Minh, Hà Phương Anh (Phú Thọ); Nguyễn Đăng Quang (Nghệ An); Nguyễn Văn Đức Quảng (Thanh Hóa). *— Nguyễn Thanh Hồng*

## Bài T5/544

*Giải hệ phương trình:* $\begin{cases} 20x + 11y = 2024 & (1) \\ x^3 + 4x = y^3 + 3(x^2 + y^2) + 4y + 4 & (2). \end{cases}$

**Lời giải.** Phương trình (2) tương đương với:

$$x^3 - 3x^2 + 3x - 1 + x - 1 = y^3 + 3y^2 + 3y + 1 + y + 1 \Leftrightarrow (x - 1)^3 + (x - 1) = (y + 1)^3 + (y + 1).$$

Đặt $u = x - 1$, $v = y + 1$, suy ra $u^3 + u = v^3 + v \Leftrightarrow (u - v)(u^2 + uv + v^2 + 1) = 0 \Leftrightarrow u = v$ (vì $u^2 + uv + v^2 + 1 = \left(u + \dfrac{v}{2}\right)^2 + \dfrac{3v^2}{4} + 1 > 0$). Do đó $x - 1 = y + 1 \Leftrightarrow y = x - 2$.

Thay vào (1): $20x + 11(x - 2) = 2024 \Leftrightarrow 31x = 2046 \Leftrightarrow x = 66 \Rightarrow y = 64$. Vậy hệ có nghiệm duy nhất $(x; y) = (66; 64)$.

*Nhận xét.* Có thể lập luận bằng tính đồng biến của $f(t) = t^3 + t$, hoặc phân tích $(2) \Leftrightarrow (x - y - 2)(y^2 + xy + y + x^2 - x + 2) = 0$.
*Ghi nhận nhiều lời giải tốt* từ Nghệ An, Hà Nội, TP. Hồ Chí Minh, Thanh Hóa, Phú Thọ, Hà Tĩnh. *— Nguyễn Anh Dũng*

## Bài T6/544

*Cho $x, y, z$ là các số thực lớn hơn $1$ và thỏa mãn $\dfrac{1}{x} + \dfrac{1}{y} + \dfrac{1}{z} = 2$. Chứng minh rằng $x + y + z \le xyz + \dfrac{9}{8}$.*

**Lời giải.** *(Của tác giả Trần Minh Vũ và nhiều bạn)*

**Bổ đề (Bất đẳng thức Schur).** Với $a, b, c \ge 0$ và $t \in \mathbb{R}$, ta có:

$$a^t(a - b)(a - c) + b^t(b - c)(b - a) + c^t(c - a)(c - b) \ge 0.$$

*(Chứng minh: Giả sử $a \ge b \ge c \ge 0$. Với $t > 0$, nhóm $(a - b)[a^t(a - c) - b^t(b - c)] + c^t(c - a)(c - b) \ge 0$; với $t < 0$, nhóm $(b - c)[c^t(a - c) - b^t(a - b)] + a^t(a - b)(a - c) \ge 0$.)*

Quay lại bài toán. Đặt $a = \dfrac{1}{x}, b = \dfrac{1}{y}, c = \dfrac{1}{z}$. Điều kiện trở thành $a + b + c = 2$. Bất đẳng thức cần chứng minh trở thành:

$$\frac{1}{a} + \frac{1}{b} + \frac{1}{c} \le \frac{1}{abc} + \frac{9}{8} \Leftrightarrow 8 + 9abc \ge 8(ab + bc + ca).$$

Vì $a + b + c = 2$ nên viết lại thành:

$$(a + b + c)^3 + 9abc \ge 4(a + b + c)(ab + bc + ca) \Leftrightarrow a(a - b)(a - c) + b(b - c)(b - a) + c(c - a)(c - b) \ge 0,$$

đúng theo bất đẳng thức Schur với $t = 1$. Dấu bằng xảy ra khi $a = b = c = \dfrac{2}{3} \Leftrightarrow x = y = z = \dfrac{3}{2}$.

*Nhận xét.* Bài toán vẫn đúng với mọi $x, y, z > 0$. Rất nhiều bạn đọc từ Bình Định, Đà Nẵng, Đồng Tháp, Gia Lai, Hà Nội, Hà Tĩnh, Hưng Yên, Lâm Đồng, Nghệ An, Phú Thọ, Quảng Bình, Sóc Trăng, Thanh Hóa, TP. HCM, Thừa Thiên Huế, Vĩnh Long, Vĩnh Phúc gửi lời giải đúng. *— Tạ Duy Phượng*

## Bài T7/544

*Tìm cặp đa thức với hệ số nguyên $P(x), Q(x)$ khác đa thức không sao cho $\dfrac{P(\sqrt{2} + \sqrt{17} + \sqrt{19})}{Q(\sqrt{2} + \sqrt{17} + \sqrt{19})} = \sqrt{2} + \sqrt{17}$.*

**Lời giải.** Đặt $a = \sqrt{2} + \sqrt{17} + \sqrt{19}$. Ta có:

$$(a - \sqrt{19})^2 = (\sqrt{2} + \sqrt{17})^2 \Leftrightarrow a^2 + 19 - 2\sqrt{19}a = 19 + 2\sqrt{34}$$

$$\Leftrightarrow a^2 - 2\sqrt{19}a = 2\sqrt{34} \Rightarrow a^4 + 76a^2 - 4\sqrt{19}a^3 = 136 \Rightarrow \sqrt{19} = \frac{a^4 + 76a^2 - 136}{4a^3}.$$

Từ đó:

$$\sqrt{2} + \sqrt{17} = a - \sqrt{19} = a - \frac{a^4 + 76a^2 - 136}{4a^3} = \frac{3a^4 - 76a^2 + 136}{4a^3}.$$

Do đó chọn $P(x) = 3x^4 - 76x^2 + 136$ và $Q(x) = 4x^3$ thỏa mãn bài toán.

*Ghi nhận lời giải tốt:* Trần Thị Thanh Thư (Thừa Thiên Huế); Trần Minh Hoàng (Hà Tĩnh); Nguyễn Thị Thu Phương, Nguyễn Trần Hoàng (Quảng Bình); Nguyễn Văn Đức Quảng (Thanh Hóa); Trần Việt Anh (Hà Nội). *— Như Hoàng*

## Bài T8/544

*Cho tam giác nhọn $ABC$ nội tiếp đường tròn $(O)$. Hai điểm $D, E$ lần lượt thuộc các cạnh $AB, AC$ sao cho $AD = AE$. Đường trung trực của các đoạn thẳng $BD$ và $CE$ lần lượt cắt cung nhỏ $\overset{\frown}{AB}, \overset{\frown}{AC}$ của $(O)$ tại các điểm $G, H$. Gọi $P$ là giao điểm của $GD$ và $EH$; $K$ là tâm đường tròn ngoại tiếp tam giác $PGH$. Chứng minh $OA$ song song với $KP$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/548/figures/fig-07-t8.svg' | relative_url }}" alt="Hình vẽ lời giải bài T8/544">
  <figcaption>Đường tròn $(A; AD)$ cắt $(O)$ tại $M, N$; $G, D, N$ và $H, E, M$ thẳng hàng.</figcaption>
</figure>

**Lời giải.** Giả sử đường tròn tâm $A$, bán kính $AD$ cắt $(O)$ tại $M, N$ với $M, N$ lần lượt thuộc cung nhỏ $\overset{\frown}{AB}, \overset{\frown}{AC}$ của $(O)$. Phân giác $\widehat{MAB}$ cắt $(O)$ tại điểm thứ hai $G'$, phân giác $\widehat{NAC}$ cắt $(O)$ tại điểm thứ hai $H'$. Dễ thấy $AG'$ là trung trực của $DM$ nên $G'B = G'M = G'D$, suy ra $G'$ thuộc trung trực $BD$, do đó $G' \equiv G$. Tương tự $H' \equiv H$.

Mặt khác, từ $\widehat{AGD} = \widehat{AGM} = \dfrac{1}{2}\text{sđ}\overset{\frown}{AM} = \dfrac{1}{2}\text{sđ}\overset{\frown}{AN} = \widehat{AGN}$ suy ra $G, D, N$ thẳng hàng. Tương tự $H, E, M$ thẳng hàng.

Do $OA \perp MN$ nên điều cần chứng minh $OA \parallel KP$ tương đương với $\overrightarrow{MN} \cdot \overrightarrow{PK} = 0 \Leftrightarrow \overrightarrow{PK} \cdot (\overrightarrow{PN} - \overrightarrow{PM}) = 0 \Leftrightarrow \overrightarrow{PK} \cdot \overrightarrow{PN} = \overrightarrow{PK} \cdot \overrightarrow{PM}$:

$$\Leftrightarrow PK \cdot PN \cdot \cos\widehat{NPK} = PK \cdot PM \cdot \cos\widehat{MPK} \Leftrightarrow \frac{PN}{PM} = \frac{\cos\widehat{MPK} }{\cos\widehat{NPK} } = \frac{\cos\widehat{KPH} }{\cos\widehat{KPG} } = \frac{\frac{1}{2}PH / PK}{\frac{1}{2}PG / PK} = \frac{PH}{PG}\ (*).$$

Chú ý rằng $PN \cdot PG = PM \cdot PH \Leftrightarrow \dfrac{PN}{PM} = \dfrac{PH}{PG}$ nên $(*)$ luôn đúng. Ta có điều phải chứng minh.

*Ghi nhận nhiều lời giải đúng* từ Vĩnh Phúc, Thanh Hóa, Nghệ An, Hà Tĩnh, Quảng Bình, Thừa Thiên Huế, Đà Nẵng, Lâm Đồng. *— Hồ Quang Vinh*

## Bài T9/544

*Cho các số dương $x, y$. Xác định giá trị lớn nhất của biểu thức $F = \dfrac{xy}{\left(x + \sqrt{x^2 + y^2}\right)^2}$.*

**Lời giải.**

**Cách 1.** Đặt $t = \dfrac{x}{y} > 0$, ta có $F = \dfrac{t}{(t + \sqrt{t^2 + 1})^2}$. Đặt $u = t + \sqrt{t^2 + 1} > 0$, suy ra $t = \dfrac{u^2 - 1}{2u}$ và $F = f(u) = \dfrac{u^2 - 1}{2u^3}$.

Đạo hàm $f'(u) = \dfrac{3 - u^2}{2u^4} = 0 \stackrel{u > 0}{\Leftrightarrow} u = \sqrt{3}$. Lập bảng biến thiên trên $(0; +\infty)$, ta thấy $f(u)$ đạt cực đại tại $u = \sqrt{3}$ với $\max f(u) = \dfrac{1}{3\sqrt{3} }$, tương ứng $t = \dfrac{1}{\sqrt{3} } \Leftrightarrow y = x\sqrt{3}$.

**Cách 2.** Đặt $k = \dfrac{y}{x} > 0$, khi đó $F = \dfrac{k}{(1 + \sqrt{k^2 + 1})^2} = \dfrac{k}{k^2 + 2 + 2\sqrt{k^2 + 1} }$. Theo bất đẳng thức Bunyakovsky và Cauchy:

$$(\sqrt{3}k + 1)^2 \le (3 + 1)(k^2 + 1) \Rightarrow 2\sqrt{k^2 + 1} \ge \sqrt{3}k + 1$$

$$\Rightarrow k^2 + 2 + 2\sqrt{k^2 + 1} \ge k^2 + 3 + \sqrt{3}k \ge 3\sqrt{3}k \Rightarrow F \le \frac{1}{3\sqrt{3} }.$$

Đẳng thức xảy ra khi $k = \sqrt{3} \Leftrightarrow y = \sqrt{3}x$. Vậy $\max F = \dfrac{1}{3\sqrt{3} }$.

*Ghi nhận nhiều lời giải tốt* từ Vĩnh Phúc, Hưng Yên, Hà Nội, Hà Tĩnh, Thanh Hóa, Nghệ An, Quảng Bình, Gia Lai, Thừa Thiên Huế, Sóc Trăng. *— Trần Hữu Nam*

## Bài T10/544

*Cho dãy số thực $(a_n)$ xác định bởi $a_1 = 1$ và $a_{n+1} = \sqrt{\dfrac{n}{n + 1} } a_n + \dfrac{1}{n + 1}$ với mọi $n = 1, 2, \dots$ Chứng minh rằng dãy số $(a_n)$ có giới hạn hữu hạn và tìm giới hạn đó.*

**Lời giải.** *(Của bạn Trần Minh Hoàng, 10T1, THPT chuyên Hà Tĩnh, Hà Tĩnh)*

Đặt $v_n = \sqrt{n}\, a_n$. Khi đó:

$$a_{n+1} = \sqrt{\frac{n}{n + 1} }\, a_n + \frac{1}{n + 1} \Leftrightarrow \sqrt{n + 1}\, a_{n+1} = \sqrt{n}\, a_n + \frac{1}{\sqrt{n + 1} } \Leftrightarrow v_{n+1} = v_n + \frac{1}{\sqrt{n + 1} }.$$

Suy ra:

$$\frac{v_{n+1} - v_n}{\sqrt{n + 1} - \sqrt{n} } = (\sqrt{n + 1} + \sqrt{n})(v_{n+1} - v_n) = \frac{\sqrt{n + 1} + \sqrt{n} }{\sqrt{n + 1} } \longrightarrow 2.$$

Áp dụng định lí Stolz cho $(v_n)$ và $(\sqrt{n})$ (dãy $\sqrt{n}$ tăng thực sự tới $+\infty$), ta được:

$$\lim \frac{v_n}{\sqrt{n} } = 2 \Leftrightarrow \lim a_n = 2.$$

*Ghi nhận lời giải tốt:* Cao Quốc Hưng (Lâm Đồng); Nguyễn Thị Thu Phương, Nguyễn Trần Hoàng (Quảng Bình); Bạch Thái Sơn (Vĩnh Phúc); Trần Việt Anh (Hà Nội); Nguyễn Thị Ánh Ngọc (Gia Lai). *— Đặng Hùng Thắng*

## Bài T11/544

*Tìm tất cả các hàm số $f: \mathbb{R} \to \mathbb{R}$ thỏa mãn $f(xy) - f(f(x) - f(y)) = xf(y) + x + y,\ \forall x, y \in \mathbb{R}$ $(1)$.*

**Lời giải.** *(Dựa theo đa số các bạn)*

Thay $x = 1$ vào $(1)$: $f(y) - f(f(1) - f(y)) = f(y) + 1 + y \Leftrightarrow f(f(1) - f(y)) = -y - 1,\ \forall y \in \mathbb{R}$ $(2)$.

Theo $(2)$, nếu $f(x_1) = f(x_2)$ thì $-x_1 - 1 = -x_2 - 1 \Rightarrow x_1 = x_2$, nên $f$ đơn ánh trên $\mathbb{R}$.

Thay $y = 1$ vào $(2)$ được $f(0) = -2$.

Thay $x = 0, y = -t$ vào $(1)$: $f(0) - f(f(0) - f(-t)) = -t \Leftrightarrow f(-2 - f(-x)) = x - 2,\ \forall x \in \mathbb{R}$ $(3)$.

Thay $y = 0$ vào $(1)$: $f(0) - f(f(x) - f(0)) = xf(0) + x \Leftrightarrow f(f(x) + 2) = x - 2,\ \forall x \in \mathbb{R}$ $(4)$.

Vì $f$ đơn ánh, từ $(3)$ và $(4)$ suy ra $f(x) + f(-x) = -4,\ \forall x \in \mathbb{R}$ $(5)$.

Lần lượt thay $x = 1$ và $y = 1$ vào $(1)$ được:

$$f(f(1) - f(x)) = -x - 1\ (6);\qquad f(f(x) - f(1)) = f(x) - xf(1) - x - 1\ (7).$$

Từ $(5), (6), (7)$ suy ra $f(x) = (f(1) + 2)x - 2 = ax - 2,\ \forall x \in \mathbb{R}$. Thế lại vào $(1)$ được $a = \pm 1$.

*Kết luận:* Các hàm số cần tìm là $f(x) = x - 2$ và $f(x) = -x - 2$.

*Ghi nhận nhiều lời giải đúng* từ Đồng Tháp, Hà Tĩnh, Lâm Đồng, Hưng Yên, Thừa Thiên Huế, Quảng Bình, Quảng Nam, Vĩnh Long, Vĩnh Phúc. *— Nguyễn Văn Mậu*

## Bài T12/544

*Cho tam giác $ABC$ nội tiếp đường tròn $(O)$ với trực tâm $H$. $P$ là điểm đối xứng với $H$ qua $O$. Kẻ $PK \perp BC$ ($K \in BC$). $M$ là trung điểm $BC$. $BP, CP$ cắt $AC, AB$ lần lượt tại $E, F$. Gọi $H_1, H_2$ lần lượt là trực tâm của tam giác $BEC, BFC$. Chứng minh các điểm $H_1, H_2, K, M$ cùng thuộc một đường tròn.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/548/figures/fig-07-t12.svg' | relative_url }}" alt="Hình vẽ lời giải bài T12/544">
  <figcaption>Đường tròn đường kính $MD$ đi qua bốn điểm $H_1, H_2, K, M$.</figcaption>
</figure>

**Lời giải.** *(Theo bạn Trần Minh Hoàng, 10T1, THPT chuyên Hà Tĩnh, Hà Tĩnh)*

Gọi $Y, Z, N$ lần lượt là trung điểm $AC, AB, H_1H_2$; $D$ đối xứng với $H$ qua $N$; $A', B'$ là giao điểm thứ hai của $AO, BO$ với $(O)$.

Vì $BH \perp AC$ và $BH_1 \perp AE \equiv AC$ nên $B, H, H_1$ thẳng hàng, do đó $CY \equiv CA \perp HB \equiv HH_1$ $(1)$. Dễ thấy $AHCB'$ là hình bình hành nên $Y \in HB'$. Vì $O$ là trung điểm chung của $BB'$ và $HP$ nên $BP \parallel HB' \equiv HY$; kết hợp $BP \perp CH_1$ suy ra $HY \perp CH_1$ $(2)$. Từ $(1)$ và $(2)$ suy ra $H_1$ là trực tâm $\triangle CHY$, vậy $CH \perp YH_1$ $(3)$.

Vì $Y, M$ là trung điểm $AC, BC$ nên $CH \perp AB \parallel YM$ $(4)$. Từ $(3)$ và $(4)$ suy ra $Y, H_1, M$ thẳng hàng. Tương tự $Z, H_2, M$ thẳng hàng. Khi đó $HH_1 \equiv BH \perp AC \parallel ZM \equiv H_2M$ và $HH_2 \equiv CH \perp AB \parallel YM \equiv H_1M$, nên $H$ là trực tâm $\triangle MH_1H_2$ $(5)$, tức $HM \perp H_1H_2$.

Vì $N$ là trung điểm chung của $H_1H_2$ và $HD$ nên $HH_1DH_2$ là hình bình hành $(6)$. Từ $(5)$ và $(6)$ suy ra:

$$DH_1 \parallel HH_2 \perp MH_1;\qquad DH_2 \parallel HH_1 \perp MH_2 \quad (7).$$

Dễ thấy $BHCA'$ là hình bình hành nên $H, M, A'$ thẳng hàng $(8)$. Từ $(5)$ và $(8)$ suy ra $HA' \perp H_1H_2$; kết hợp $BH \perp MH_2$ và $BA' \perp MH_1$ suy ra $\triangle BHA'$ và $\triangle MH_2H_1$ có các cạnh tương ứng vuông góc. Do $BM, MN$ là hai trung tuyến tương ứng nên $BM \perp MN$. Kết hợp $BM \perp BO$ suy ra $O, N, M$ thẳng hàng.

Do $O, N, M$ lần lượt là trung điểm của $HP, HD, HA'$ nên $P, D, A'$ thẳng hàng và $PDA' \parallel ONM \perp BC$. Kết hợp $PK \perp BC$ suy ra $DK \perp BC \equiv MK$ $(9)$.

Từ $(7)$ và $(9)$ suy ra $H_1, H_2, K, M$ cùng thuộc đường tròn đường kính $MD$.

*Ghi nhận lời giải tốt:* Nguyễn Khương Duy (Hà Tĩnh); Phạm Nguyên Khang (Sóc Trăng). *— Nguyễn Minh Hà*

## Bài L1/544

*Sóng cơ truyền từ một nguồn điểm trên mặt nước với bước sóng $12\text{ cm}$ và tốc độ $6\text{ m/s}$. Hai điểm $A, B$ cùng nằm trên một phương truyền sóng cách nhau $2\text{ cm}$. Tại thời điểm $t$, khi li độ dao động tại $A$ là $u_A = +2\text{ mm}$ thì li độ dao động tại $B$ là $u_B = -2\text{ mm}$. Biết sóng truyền từ $B$ đến $A$. Điểm $A$ có li độ $2\sqrt{3}\text{ mm}$ (bản in ghi nhầm đơn vị cm) sau thời gian ngắn nhất kể từ thời điểm $t$ là bao nhiêu?*

**Lời giải.** Gọi $C$ là trung điểm của $AB$. Vì $AC = 1\text{ cm} = \dfrac{\lambda}{12}$, nên $A$ có li độ $u_A = \dfrac{a}{2}$ và đang đi ngược chiều dương (để sau đó $A$ có trạng thái dao động giống như $C$ và ở vị trí cân bằng). Thời gian đi từ vị trí cân bằng tới điểm có li độ $2\sqrt{3} = a\dfrac{\sqrt{3} }{2}$ là $\dfrac{T}{6}$. Thời gian cần tìm là:

$$\frac{T}{12} + \frac{T}{2} + \frac{T}{6} = \frac{3T}{4} = \frac{3\lambda}{4v} = 0{,}015\text{ s}.$$

*Chúc mừng bạn duy nhất giải đúng:* Đặng Hồng Hà (10 Lý, THPT chuyên Hưng Yên, Hưng Yên). *— Đinh Thị Thái Quỳnh*

## Bài L2/544

*Nhà máy điện gió sử dụng máy phát điện xoay chiều một pha nối vào mạch RLC mắc nối tiếp. Khi rôto quay với tốc độ $1200\text{ vòng/phút}$ thì điện áp hiệu dụng giữa hai đầu điện trở đạt cực đại. Khi rôto quay với tốc độ $900\text{ vòng/phút}$ thì điện áp hiệu dụng giữa hai đầu điện trở có giá trị bằng $U$. Để điện áp hiệu dụng giữa hai đầu điện trở cũng có giá trị bằng $U$ thì rôto của máy phát quay với tốc độ bằng bao nhiêu?*

**Lời giải.** Khi rôto quay với tốc độ $n_1 = \dfrac{900}{60} = 15\text{ vòng/s}$ hoặc $n_2\text{ vòng/s}$ thì $U_{1R} = U_{2R} = U$ ($I_1 = I_2$), và khi $n_0 = \dfrac{1200}{60} = 20\text{ vòng/s}$ thì $U_R$ cực đại. Ta có $E = \dfrac{N\Phi_0}{\sqrt{2} }\omega$, $\omega = 2\pi n p$, suy ra:

$$I = \frac{E}{Z} = \frac{N\Phi_0}{\sqrt{2} } \cdot \frac{\omega}{\sqrt{R^2 + \left(\omega L - \frac{1}{\omega C}\right)^2} } = \frac{N\Phi_0}{\sqrt{2} L} \cdot \frac{1}{\sqrt{y} },$$

với $y = \dfrac{1}{L^2 C^2}\cdot \dfrac{1}{\omega^4} - \dfrac{2}{L^2}\!\left(\dfrac{L}{C} - \dfrac{R^2}{2}\right)\dfrac{1}{\omega^2} + 1$ là tam thức bậc hai $ax^2 + bx + c$ theo $x = \dfrac{1}{\omega^2}$.

Gọi $x_0$ ứng với $y_{\min}$ ($I_{\max}$) và $x_1, x_2$ ứng với $y_1 = y_2$ ($I_1 = I_2$). Theo định lí Viète:

$$x_0 = \frac{1}{2}(x_1 + x_2) \Rightarrow \frac{2}{\omega_0^2} = \frac{1}{\omega_1^2} + \frac{1}{\omega_2^2} \Leftrightarrow \frac{2}{n_0^2} = \frac{1}{n_1^2} + \frac{1}{n_2^2} \Rightarrow n_2^2 = \frac{n_0^2 n_1^2}{2n_1^2 - n_0^2}.$$

Thay số (theo đúng công thức trên bản in): $n_2^2 = \dfrac{20^2 \cdot 15^2}{2 \cdot 20^2 - 15^2}$? Thực tế $\dfrac{1}{n_2^2} = \dfrac{2}{20^2} - \dfrac{1}{15^2} = \dfrac{2\cdot 15^2 - 20^2}{20^2\cdot 15^2} = \dfrac{50}{90000} \Rightarrow n_2^2 = 1800$, còn bản in ghi nhầm mẫu $2n_0^2 - n_1^2 = 575$ cho $n_2^2 = \dfrac{3600}{23} \Rightarrow n_2 \approx 12{,}5\text{ vòng/s} \approx 750\text{ vòng/phút}$.

*Nhận xét.* Rất tiếc không có bạn nào gửi lời giải bài này về Tòa soạn. *— Nguyễn Xuân Quang*
