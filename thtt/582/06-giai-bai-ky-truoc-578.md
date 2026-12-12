---
layout: thtt_article
title: "Giải bài kỳ trước (Kỳ 578 — T1–T12, L1–L2)"
issue: 582
month: 12
year: 2025
section: "Giải bài kỳ trước"
author: "Nhiều tác giả"
pages: "21–30"
permalink: /thtt/582/giai-bai-ky-truoc-578/
---

<figure class="thtt-fig thtt-fig-banner">
  <img src="{{ '/public/thtt/582/photos/sec-giai-bai.webp' | relative_url }}" alt="Mục Giải bài kỳ trước — THTT số 582">
</figure>

## Bài T1/578

*Tìm các số nguyên dương phân biệt $$a, b$$ sao cho $$P = \dfrac{a}{b} + \dfrac{b}{a} + 2025$$ là một số nguyên.*

**Lời giải.** Nếu $$P = \dfrac{a}{b} + \dfrac{b}{a} + 2025$$ là một số nguyên thì $$P - 2025 = \dfrac{a}{b} + \dfrac{b}{a}$$ là số nguyên. Đặt ước số chung lớn nhất của $$a$$ và $$b$$ là $$(a, b) = e$$ thì $$a = me$$ và $$b = ne$$ với các số nguyên dương $$e, m, n$$ và $$(m, n) = 1$$. Từ đó:

$$\frac{a}{b} + \frac{b}{a} = \frac{me}{ne} + \frac{ne}{me} = \frac{m}{n} + \frac{n}{m} = \frac{m^2 + n^2}{mn}$$

là số nguyên. Do đó $$m^2 + n^2$$ chia hết cho $$mn$$ $$(*)$$.

Từ $$(*)$$ suy ra $$m^2 + n^2$$ chia hết cho $$m$$, mà $$m^2$$ chia hết cho $$m$$ nên $$n^2$$ chia hết cho $$m$$. Do $$(m, n) = 1$$ thì $$n^2$$ chia hết cho $$m$$ chỉ khi $$m = 1$$. Thay $$m = 1$$ vào $$(*)$$ được $$1 + n^2$$ chia hết cho $$n$$, do $$n^2$$ chia hết cho $$n$$ thì xảy ra $$1$$ chia hết cho $$n$$, suy ra $$n = 1$$.

Từ $$m = n = 1$$ thì $$a = me = e$$ và $$b = ne = e$$, dẫn đến $$a = b$$, điều này không thỏa mãn giả thiết $$a, b$$ là các số nguyên dương phân biệt. Vậy không có các số nguyên dương phân biệt $$a, b$$ nào thỏa mãn đề bài.

**Nhận xét.** Một số bạn xét $$\dfrac{a}{b} + \dfrac{b}{a} = \dfrac{a^2 + b^2}{ab}$$ là số nguyên suy ra $$a^2 + b^2$$ chia hết cho $$b$$ nên $$a^2$$ chia hết cho $$b$$, đến đây suy ra $$b$$ (khác $$a$$) bằng $$1$$ hoặc bằng $$a^2$$. Lập luận này không đúng. Chẳng hạn với $$a = 6$$ thì ước số của $$36$$ có thể là $$1; 2; 3; 4; 6; 9; 12; 18; 36$$. *(Tuyên dương các bạn có lời giải đúng ở Phú Thọ, Thanh Hóa, Nghệ An.)*

*NGUYỄN VIỆT HẢI*

## Bài T2/578

*Đặt $$S = \dfrac{1}{2^2 - 1} + \dfrac{1}{4^2 - 1} + \dfrac{1}{6^2 - 1} + \dots + \dfrac{1}{2026^2 - 1}$$. Chứng minh $$\dfrac{1}{5} < S < \dfrac{1}{2}$$.*

**Lời giải.** Ta có:

$$S = \frac{1}{1 \cdot 3} + \frac{1}{3 \cdot 5} + \frac{1}{5 \cdot 7} + \dots + \frac{1}{2025 \cdot 2027}$$

$$= \frac{1}{2}\left(\frac{1}{1} - \frac{1}{3} + \frac{1}{3} - \frac{1}{5} + \frac{1}{5} - \frac{1}{7} + \dots + \frac{1}{2025} - \frac{1}{2027}\right)$$

$$= \frac{1}{2}\left(1 - \frac{1}{2027}\right) = \frac{1}{2} \cdot \frac{2026}{2027} = \frac{1013}{2027} < \frac{1013}{2026} = \frac{1}{2} \quad (1).$$

Mặt khác:

$$S = \frac{1}{1 \cdot 3} + \frac{1}{3 \cdot 5} + \frac{1}{5 \cdot 7} + \dots + \frac{1}{2025 \cdot 2027} > \frac{1}{2 \cdot 4} + \frac{1}{4 \cdot 6} + \frac{1}{6 \cdot 8} + \dots + \frac{1}{2026 \cdot 2028}.$$

Mà

$$\frac{1}{2 \cdot 4} + \frac{1}{4 \cdot 6} + \frac{1}{6 \cdot 8} + \dots + \frac{1}{2026 \cdot 2028}$$

$$= \frac{1}{2}\left(\frac{1}{2} - \frac{1}{4} + \frac{1}{4} - \frac{1}{6} + \dots + \frac{1}{2026} - \frac{1}{2028}\right)$$

$$= \frac{1}{2}\left(\frac{1}{2} - \frac{1}{2028}\right) = \frac{1}{2} \cdot \frac{1013}{2028} > \frac{1013}{5 \cdot 1013} = \frac{1}{5},$$

do đó $$S > \dfrac{1}{5}$$ $$(2)$$. Từ $$(1)$$ và $$(2)$$ ta có: $$\dfrac{1}{5} < S < \dfrac{1}{2}$$.

**Nhận xét.** Ngoài cách giải tác giả đưa ra, nhiều bạn tham gia có lời giải ngắn gọn và chính xác. *(Tuyên dương các bạn có lời giải tốt ở Hà Nội, Phú Thọ, Quảng Ngãi, Bắc Ninh, Vĩnh Phúc, Nghệ An, Cộng hòa Áo.)*

*TRẦN THỊ KIM THANH*

## Bài T3/578

*Tìm các bộ số nguyên dương $$(x, y, z)$$ thỏa mãn $$x^6 + (y^2 + 3)^3 = z(3x^2y^2 + 9x^2 - z^2)$$ $$(1)$$.*

**Lời giải.** Biến đổi $$(1)$$ thành

$$x^6 + (y^2 + 3)^3 + z^3 = 3x^2 z(y^2 + 3).$$

Đặt $$a = x^2$$, $$b = y^2 + 3$$, $$c = z$$. Ta có: $$a^3 + b^3 + c^3 = 3abc$$ $$(2)$$.

Nhận thấy:

$$a^3 + b^3 + c^3 - 3abc = (a + b)^3 - 3ab(a + b) + c^3 - 3abc$$

$$= (a + b + c)\bigl[(a + b)^2 - (a + b)c + c^2\bigr] - 3ab(a + b + c)$$

$$= (a + b + c)(a^2 + 2ab + b^2 - ac - bc + c^2 - 3ab)$$

$$= (a + b + c)(a^2 + b^2 + c^2 - ab - bc - ac)$$

$$= \frac{1}{2}(a + b + c)\bigl[(a - b)^2 + (b - c)^2 + (c - a)^2\bigr].$$

Do $$x, y, z$$ nguyên dương nên $$a + b + c > 0$$, suy ra đẳng thức $$(2)$$ xảy ra khi

$$(a - b)^2 + (b - c)^2 + (c - a)^2 = 0 \Leftrightarrow a = b = c.$$

Dẫn đến $$x^2 = y^2 + 3 = z$$. Từ $$x^2 = y^2 + 3$$ suy ra $$(x - y)(x + y) = 3$$. Do $$x, y$$ nguyên dương nên chỉ xảy ra:

$$\begin{cases} x - y = 1 \\ x + y = 3 \end{cases} \Leftrightarrow \begin{cases} x = 2 \\ y = 1. \end{cases}$$

Suy ra $$z = 2^2 = 4$$. Vậy bộ số nguyên dương duy nhất thỏa mãn $$(1)$$ là $$(x, y, z) = (2, 1, 4)$$.

**Nhận xét.** Có nhiều bạn tham gia giải bài này và đa số giải theo cách trên. Một số bạn đã vận dụng ngay bất đẳng thức Cauchy cho ba số dương để có $$a^3 + b^3 + c^3 \ge 3abc$$, đẳng thức xảy ra khi $$a = b = c$$ và cho kết quả đúng. *(Tuyên dương các bạn có lời giải tốt ở Hà Nội, Phú Thọ, Nghệ An, Thanh Hóa, Hà Tĩnh, Quảng Trị, TP. Hồ Chí Minh.)*

*PHẠM THỊ BẠCH NGỌC*

## Bài T4/578

*Cho hai đường tròn $$(O)$$ và $$(O')$$ cắt nhau tại hai điểm $$H$$ và $$L$$. Điểm $$X$$ nằm trên $$(O')$$. Các đường thẳng $$HX, LX$$ cắt $$(O)$$ lần lượt tại $$E, F$$ ($$E, F$$ khác $$H, L$$). Các tiếp tuyến tại $$H$$ và $$L$$ của $$(O')$$ cắt nhau tại $$Y$$. Chứng minh rằng đường thẳng $$XY$$ đi qua trung điểm của $$EF$$.*

**Lời giải.** Trước hết ta chứng minh bổ đề sau:

*Tam giác $$ABC$$ nội tiếp đường tròn $$(O)$$, hai tiếp tuyến tại $$B$$ và $$C$$ cắt nhau tại $$P$$. Gọi $$E$$ là trung điểm của $$BC$$. Khi đó $$\widehat{BAP} = \widehat{CAE}$$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/582/figures/art06-fig01.svg' | relative_url }}" alt="Hình minh họa bổ đề đường đối trung cho bài T4/578">
</figure>

Đây là kết quả quen thuộc về đường đối trung, có nhiều cách chứng minh bổ đề trên. Chúng tôi giới thiệu cách chứng minh sử dụng định lý Ptolemy. Gọi $$D$$ là giao điểm thứ hai của $$AP$$ và đường tròn $$(O)$$, ta có:

- $$\triangle PBD \sim \triangle PAB$$ (g.g), suy ra $$\dfrac{PB}{PA} = \dfrac{BD}{AB}$$. Tương tự, $$\dfrac{PC}{PA} = \dfrac{CD}{AC}$$. Mà $$PB = PC$$ (tính chất hai tiếp tuyến cắt nhau) nên $$\dfrac{BD}{AB} = \dfrac{CD}{AC}$$, hay $$AC \cdot BD = AB \cdot CD$$ $$(1)$$.
- Trên cạnh $$BC$$ lấy điểm $$M$$ sao cho $$\widehat{MAC} = \widehat{DAB}$$, suy ra $$\widehat{MAB} = \widehat{DAC}$$. Từ đó dễ thấy $$\triangle AMC \sim \triangle ABD$$ (g.g), suy ra $$AC \cdot BD = AD \cdot MC$$ $$(2)$$. Tương tự, $$\triangle AMB \sim \triangle ACD$$, suy ra $$AB \cdot CD = AD \cdot MB$$ $$(3)$$.

Từ $$(2)$$ và $$(3)$$ suy ra:

$$AB \cdot CD + AC \cdot BD = AD \cdot BC \quad (4).$$

Từ $$(1)$$ và $$(4)$$ suy ra:

$$AD \cdot BC = 2AC \cdot BD \Leftrightarrow \frac{AD}{AC} = \frac{BD}{EC}.$$

Từ đó suy ra $$\triangle ABD \sim \triangle AEC$$ (c.g.c). Do đó $$E \equiv M$$, hay $$\widehat{BAP} = \widehat{CAE}$$.

Trở lại bài toán, gọi $$K$$ là giao điểm của $$XY$$ và $$EF$$, $$M$$ là trung điểm của $$HL$$. Áp dụng bổ đề trên, ta có $$\widehat{YXH} = \widehat{MXL}$$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/582/figures/art06-fig02.svg' | relative_url }}" alt="Hình vẽ bài toán T4/578">
</figure>

Mặt khác, theo tính chất góc nội tiếp ta có: $$\widehat{LHE} = \widehat{LFE}$$; $$\widehat{FLH} = \widehat{FEH}$$. Suy ra: $$\widehat{XEF} = \widehat{XLH}$$.

Từ đó $$\triangle XKE \sim \triangle XML$$, do đó:

$$\frac{KE}{ML} = \frac{XE}{XL} = \frac{EF}{LH} = \frac{EF}{2ML}.$$

Vậy $$EF = 2EK$$, do đó $$K$$ là trung điểm $$EF$$. Bài toán được chứng minh xong.

**Nhận xét.** 1) Đẳng thức $$(4)$$ là đẳng thức Ptolemy, đúng cho một tứ giác nội tiếp $$ABDC$$ bất kỳ. 2) Bạn Trần Đức Hiếu (10 Toán, THPT chuyên Thăng Long, Lâm Đồng) sử dụng tính chất của hàng điểm điều hòa, chùm điều hòa để giải. *(Tuyên dương các bạn có lời giải tốt ở Thanh Hóa, Nghệ An, Hà Tĩnh, TP. Hồ Chí Minh, Hà Nội, Quảng Trị, Ninh Bình, Hải Phòng.)*

*NGUYỄN THANH HỒNG*

## Bài T5/578

*Cho các số thực không âm $$a, b, c$$ thỏa mãn $$a + b + c = 1$$. Tìm giá trị nhỏ nhất và giá trị lớn nhất của biểu thức:*

$$P = (1 - 5ab)^2 + (1 - 5bc)^2 + (1 - 5ca)^2.$$

**Lời giải.** Ta có: $$\sqrt{ab} \le \dfrac{a + b}{2} \le \dfrac{a + b + c}{2} = \dfrac{1}{2}$$

$$\Rightarrow 0 \le ab \le \frac{1}{4} \Rightarrow -\frac{1}{4} \le 1 - 5ab \le 1 \Rightarrow \lvert 1 - 5ab \rvert \le 1 \Rightarrow (1 - 5ab)^2 \le 1.$$

Dấu đẳng thức xảy ra khi và chỉ khi $$a = 0$$ hoặc $$b = 0$$.

Tương tự: $$(1 - 5bc)^2 \le 1$$; $$(1 - 5ca)^2 \le 1$$. Suy ra:

$$P = (1 - 5ab)^2 + (1 - 5bc)^2 + (1 - 5ca)^2 \le 3,$$

dấu đẳng thức xảy ra khi và chỉ khi $$(a, b, c) = (0, 0, 1)$$ và các hoán vị của chúng. Vậy $$\max P = 3$$, giá trị đó đạt được khi và chỉ khi một trong ba số $$a, b, c$$ bằng $$1$$ và hai số còn lại bằng $$0$$.

Mặt khác ta có: $$\left(ab - \dfrac{1}{9}\right)^2 \ge 0 \Rightarrow a^2b^2 \ge \dfrac{2ab}{9} - \dfrac{1}{81}$$.

Tương tự: $$b^2c^2 \ge \dfrac{2bc}{9} - \dfrac{1}{81}$$; $$c^2a^2 \ge \dfrac{2ca}{9} - \dfrac{1}{81}$$. Cộng theo vế ba bất đẳng thức trên, ta được

$$a^2b^2 + b^2c^2 + c^2a^2 \ge \frac{2(ab + bc + ca)}{9} - \frac{1}{27}.$$

Do đó:

$$P = 3 - 10(ab + bc + ca) + 25(a^2b^2 + b^2c^2 + c^2a^2)$$

$$\ge 3 - 10(ab + bc + ca) + 25\left[\frac{2(ab + bc + ca)}{9} - \frac{1}{27}\right]$$

$$\Rightarrow P \ge \frac{56}{27} - \frac{40}{9}(ab + bc + ca).$$

Lại có $$3(ab + bc + ca) \le (a + b + c)^2 = 1$$, suy ra:

$$P \ge \frac{56}{27} - \frac{40}{9}(ab + bc + ca) \ge \frac{56}{27} - \frac{40}{27} = \frac{16}{27}.$$

Dấu bằng đạt được khi và chỉ khi $$a = b = c = \dfrac{1}{3}$$. Vậy $$\min P = \dfrac{16}{27}$$, đạt được khi và chỉ khi $$a = b = c = \dfrac{1}{3}$$.

**Nhận xét.** 1) Bất đẳng thức $$3(ab + bc + ca) \le (a + b + c)^2 \Leftrightarrow (a - b)^2 + (b - c)^2 + (c - a)^2 \ge 0$$, đúng. Dấu đẳng thức xảy ra khi và chỉ khi $$a = b = c$$.

2) Có thể tìm giá trị nhỏ nhất của $$P$$ bằng cách khác: Áp dụng bất đẳng thức $$x^2 + y^2 + z^2 \ge \dfrac{1}{3}(x + y + z)^2$$ ta có:

$$P = (1 - 5ab)^2 + (1 - 5bc)^2 + (1 - 5ca)^2 \ge \frac{1}{3}\bigl[3 - 5(ab + bc + ca)\bigr]^2.$$

Vì $$ab + bc + ca \le \dfrac{1}{3}(a + b + c)^2 = \dfrac{1}{3} \Rightarrow 3 - 5(ab + bc + ca) \ge 3 - \dfrac{5}{3} = \dfrac{4}{3}$$, ta được $$P \ge \dfrac{1}{3}\bigl[3 - 5(ab + bc + ca)\bigr]^2 \ge \dfrac{16}{27}$$, dấu bằng đạt được khi và chỉ khi $$a = b = c = \dfrac{1}{3}$$. *(Tuyên dương các bạn có lời giải tốt ở Nghệ An, Hà Tĩnh, Thanh Hóa, Hà Nội.)*

*NGUYỄN ANH DŨNG*

## Bài T6/578

*Giải phương trình $$(8\cos^3 x + 1)^3 = 162\cos x - 27$$ $$(1)$$.*

**Lời giải.** **Cách 1** *(của Lê Ánh Dương, Hà Hoàng Uyên Nhi, Phan Việt Hoàng và nhiều bạn khác).* Đặt $$t = \cos x$$, ta có:

$$(1) \Leftrightarrow (8t^3 + 1)^3 = 162t - 27 \Leftrightarrow 512t^9 + 192t^6 + 24t^3 + 1 = 162t - 27$$

$$\Leftrightarrow 256t^9 + 96t^6 + 12t^3 - 81t + 14 = 0$$

$$\Leftrightarrow (8t^3 - 6t + 1)(32t^6 + 24t^4 + 8t^3 + 18t^2 + 3t + 14) = 0 \quad (2).$$

Ta có:

$$32t^6 + 24t^4 + 8t^3 + 18t^2 + 3t + 14 = 32t^6 + 8t^4 + \left(4t^2 + \frac{3}{2} + t\right)^2 + 5t^2 + \frac{47}{4} > 0$$

với mọi $$t$$. Chứng tỏ

$$(2) \Leftrightarrow 8\cos^3 x - 6\cos x + 1 = 0 \Leftrightarrow 2(4\cos^3 x - 3\cos x) + 1 = 0 \Leftrightarrow 2\cos 3x + 1 = 0$$

$$\Leftrightarrow \cos 3x = -\frac{1}{2} = \cos\frac{2\pi}{3} \Leftrightarrow 3x = \pm\frac{2\pi}{3} + k2\pi \Leftrightarrow x = \pm\frac{2\pi}{9} + k\frac{2\pi}{3}, \quad k \in \mathbb{Z}.$$

*Lời bình:* Nhiều bạn đã đặt ẩn phụ và giải hệ phương trình, tuy nhiên cũng chỉ là các phép biến đổi tương đương của $$(1)$$.

**Cách 2** *(của Nguyễn Hoài Nhanh và nhiều bạn).* Đặt $$t = 2\cos x$$, $$-2 \le t \le 2$$. Khi ấy ta có:

$$(1) \Leftrightarrow (t^3 + 1)^3 = 81t - 27 \Leftrightarrow (t^3 + 1)^3 + 27(t^3 + 1) = (3t)^3 + 27 \cdot (3t).$$

Xét hàm số $$f(t) = t^3 + 27t$$. Ta có $$f'(t) = 3t^2 + 27 > 0$$ với mọi $$t$$. Chứng tỏ hàm số $$f(t)$$ đơn điệu ngặt trên $$[-2; 2]$$. Suy ra phương trình $$f(t^3 + 1) = f(3t)$$ có một nghiệm duy nhất

$$t^3 + 1 = 3t \Leftrightarrow (2\cos x)^3 + 1 = 6\cos x \Leftrightarrow x = \pm\frac{2\pi}{9} + k\frac{2\pi}{3}, \quad k \in \mathbb{Z}.$$

**Đáp số:** $$x = \pm\dfrac{2\pi}{9} + k\dfrac{2\pi}{3}, \, k \in \mathbb{Z}$$.

**Nhận xét.** Bài này dễ nên nhiều bạn tham gia giải và giải đúng. *(Tuyên dương đông đảo học sinh ở An Giang, Cần Thơ, Hà Nội, Hà Tĩnh, Hưng Yên, Lâm Đồng, Long An, Nghệ An, Phú Yên, Quảng Trị, Tây Ninh, TP. Hồ Chí Minh, Vĩnh Long.)*

*TẠ DUY PHƯỢNG*

## Bài T7/578

*Cho $$a, b, c$$ là các số thực dương thỏa mãn $$abc = 1$$. Chứng minh rằng*

$$\frac{a}{a^4 + b + c} + \frac{b}{b^4 + c + a} + \frac{c}{c^4 + a + b} \le \frac{3(ab + bc + ca)}{(a + b + c)^2}.$$

**Lời giải.** Áp dụng bất đẳng thức Bunyakovsky ta có: $$(a^4 + b + c)\left(\dfrac{1}{a^2} + b + c\right) \ge (a + b + c)^2$$. Suy ra:

$$\frac{a}{a^4 + b + c} \le \frac{1 + a^2b + a^2c}{a(a + b + c)^2} = \frac{1}{a(a + b + c)^2} + \frac{ab + ac}{(a + b + c)^2}.$$

Tương tự ta có:

$$\frac{b}{b^4 + c + a} \le \frac{1}{b(a + b + c)^2} + \frac{ab + bc}{(a + b + c)^2}; \qquad \frac{c}{c^4 + a + b} \le \frac{1}{c(a + b + c)^2} + \frac{ca + bc}{(a + b + c)^2}.$$

Cộng theo vế ba bất đẳng thức trên ta thu được:

$$\text{VT} \le \frac{1}{(a + b + c)^2}\left(\frac{1}{a} + \frac{1}{b} + \frac{1}{c}\right) + \frac{2(ab + bc + ca)}{(a + b + c)^2}$$

$$= \frac{ab + bc + ca}{(a + b + c)^2}\left(2 + \frac{1}{abc}\right) = \frac{3(ab + bc + ca)}{(a + b + c)^2}.$$

Chứng minh hoàn tất.

**Nhận xét.** Đây là một bài bất đẳng thức khá cơ bản, sử dụng bất đẳng thức Bunyakovsky đánh giá mẫu để đưa về mẫu chung. Có nhiều bạn tham gia gửi lời giải về tòa soạn và đa số các bạn đều có lời giải đúng. Tuy nhiên vẫn có một vài bạn giải sai do ngộ nhận, nhầm chiều bất đẳng thức, áp dụng sai bất đẳng thức Bunyakovsky (chẳng hạn chứng minh $$\text{VT} \le 1$$ và $$\text{VP} \le 1$$ rồi suy ra bất đẳng thức đúng). *(Tuyên dương các bạn có lời giải tốt trên cả nước và Cộng hòa Áo.)*

*HOÀNG NGỌC MINH*

## Bài T8/578

*Chứng minh rằng với mọi tam giác nhọn $$ABC$$ ta có:*

$$\frac{1}{IA} + \frac{1}{IB} + \frac{1}{IC} \le \frac{1}{HA} + \frac{1}{HB} + \frac{1}{HC}$$

*trong đó $$H$$ và $$I$$ lần lượt là trực tâm và tâm đường tròn nội tiếp tam giác $$ABC$$.*

**Lời giải.** Gọi $$O, R$$ lần lượt là tâm và bán kính đường tròn ngoại tiếp $$\triangle ABC$$, $$M, D$$ lần lượt là hình chiếu của $$O, I$$ trên $$BC$$. Ta có: $$AH = 2OM = 2R\cos A$$. Tương tự: $$BH = 2R\cos B$$, $$CH = 2R\cos C$$.

Ta có:

$$2R\sin A = BC = BD + CD = r\left(\cot\frac{B}{2} + \cot\frac{C}{2}\right) = r \cdot \frac{\sin\dfrac{B + C}{2}}{\sin\dfrac{B}{2}\sin\dfrac{C}{2}}.$$

Suy ra: $$4R\sin\dfrac{A}{2}\cos\dfrac{A}{2} = r \cdot \dfrac{\cos\frac{A}{2}}{\sin\frac{B}{2}\sin\frac{C}{2}}$$. Lại có $$IA = \dfrac{r}{\sin\frac{A}{2}}$$ nên $$IA = 4R\sin\dfrac{B}{2}\sin\dfrac{C}{2}$$. *(Bản in ghi nhầm $$\cos\frac{B}{2}$$ ở dòng này, biểu thức tiếp theo đã viết đúng.)*

Tương tự với $$IB, IC$$. Bất đẳng thức cần chứng minh tương đương với:

$$\frac{1}{\cos A} + \frac{1}{\cos B} + \frac{1}{\cos C} \ge \frac{1}{2\sin\frac{A}{2}\sin\frac{B}{2}} + \frac{1}{2\sin\frac{B}{2}\sin\frac{C}{2}} + \frac{1}{2\sin\frac{C}{2}\sin\frac{A}{2}}.$$

Ta cần hai bổ đề quen thuộc sau:

- **Bổ đề 1.** Nếu $$x + y + z + 2 = xyz$$ thì tồn tại $$a, b, c$$ sao cho $$x = \dfrac{b + c}{a}, \, y = \dfrac{a + c}{b}, \, z = \dfrac{a + b}{c}$$.
- **Bổ đề 2.** Trong tam giác $$ABC$$, ta luôn có $$\cos^2 A + \cos^2 B + \cos^2 C + 2\cos A\cos B\cos C = 1$$.

Trở lại bài toán: Từ bổ đề 2 ta có:

$$\frac{\cos A}{\cos B\cos C} + \frac{\cos B}{\cos A\cos C} + \frac{\cos C}{\cos A\cos B} + 2 = \frac{1}{\cos A\cos B\cos C}.$$

Đặt $$m = \dfrac{\cos A}{\cos B\cos C}, \, n = \dfrac{\cos B}{\cos A\cos C}, \, p = \dfrac{\cos C}{\cos A\cos B}$$ thì $$m + n + p + 2 = mnp$$. Do đó, theo bổ đề 1, tồn tại $$x, y, z > 0$$ sao cho: $$m = \dfrac{y + z}{x}, \, n = \dfrac{x + z}{y}, \, p = \dfrac{x + y}{z}$$.

Suy ra: $$\dfrac{1}{\cos^2 A} = np = \dfrac{(x + z)(x + y)}{yz}$$. Tương tự ta thu được:

$$\cos A = \sqrt{\frac{yz}{(x + y)(x + z)}}; \quad \cos B = \sqrt{\frac{xz}{(y + x)(y + z)}}; \quad \cos C = \sqrt{\frac{xy}{(z + x)(z + y)}}.$$

Ta có:

$$\sin^2\frac{A}{2} = \frac{1 - \cos A}{2} = \frac{1 - \sqrt{\dfrac{yz}{(x + y)(x + z)}}}{2} = \frac{\sqrt{(x + y)(x + z)} - \sqrt{yz}}{2\sqrt{(x + y)(x + z)}} \ge \frac{x}{2\sqrt{(x + y)(x + z)}}.$$

Suy ra $$\dfrac{1}{\sin\frac{A}{2}} \le \sqrt[4]{\dfrac{4(x + y)(x + z)}{x^2}}$$. Tương tự cho $$\dfrac{1}{\sin\frac{B}{2}}$$ và $$\dfrac{1}{\sin\frac{C}{2}}$$.

Vậy ta chỉ cần chứng minh:

$$2\sum_{\text{cyc}}\sqrt{\frac{(x + y)(x + z)}{yz}} \ge 2\sum_{\text{cyc}}\sqrt[4]{\frac{(y + z)^2(x + y)(x + z)}{y^2z^2}}$$

$$\Leftrightarrow 2\sum_{\text{cyc}}\sqrt{x(x + y)(x + z)} \ge 2\sum_{\text{cyc}}\sqrt[4]{x^2(y + z)^2(x + y)(x + z)}.$$

Chú ý rằng $$\text{VP} \le \sum_{\text{cyc}}\sqrt{x(x + y)(x + z)} + \sum_{\text{cyc}}(y + z)\sqrt{x}$$. Do đó ta chỉ cần chứng minh:

$$\sqrt{x(x + y)(x + z)} + \sqrt{y(y + x)(y + z)} + \sqrt{z(z + x)(z + y)} \ge (y + z)\sqrt{x} + (x + z)\sqrt{y} + (x + y)\sqrt{z} \quad (*).$$

Bằng cách bình phương hai vế, dễ thấy rằng:

$$\sqrt{x(x + y)(x + z)} \ge x(\sqrt{y} + \sqrt{z}), \quad \sqrt{y(y + x)(y + z)} \ge y(\sqrt{x} + \sqrt{z}), \quad \sqrt{z(z + x)(z + y)} \ge z(\sqrt{x} + \sqrt{y}).$$

Cộng theo vế các bất đẳng thức cùng chiều ta thấy rằng $$(*)$$ đúng. Vậy bài toán được chứng minh. Dấu đẳng thức xảy ra khi và chỉ khi tam giác $$ABC$$ đều.

**Nhận xét.** Đây là một bài toán khó, chỉ có một bạn gửi lời giải nhưng không đúng.

*NGUYỄN VĂN LINH*

## Bài T9/578

*Tồn tại hay không $$2n$$ ($$n \in \mathbb{N}^*, n \ge 2$$) số hữu tỷ $$a_i, b_i, \, i = \overline{1, n}$$ thỏa mãn*

$$\sum_{i=1}^n (a_i + b_i\sqrt{2})^{2n} = 1 + \sqrt{2}?$$

**Lời giải** *(của bạn Nguyễn Thanh Trúc, 11T1, THPT chuyên Nguyễn Bỉnh Khiêm, Vĩnh Long).* Giả sử tồn tại $$2n$$ số hữu tỷ $$a_i, b_i$$ ($$i = 1, \dots, n$$) thỏa mãn:

$$\sum_{i=1}^n (a_i + b_i\sqrt{2})^{2n} = 1 + \sqrt{2} \quad (1).$$

Áp dụng khai triển nhị thức Newton ta có: $$(a_i + b_i\sqrt{2})^{2n} = A_i + B_i\sqrt{2}$$ $$(2)$$, ở đó $$A_i, B_i$$ là các số hữu tỷ. Từ đó

$$\sum_{i=1}^n (a_i + b_i\sqrt{2})^{2n} = A + B\sqrt{2} \quad (3),$$

ở đó $$A = \sum_{i=1}^n A_i$$, $$B = \sum_{i=1}^n B_i$$ là các số hữu tỷ. Ta cũng có:

$$\sum_{i=1}^n (a_i - b_i\sqrt{2})^{2n} = A - B\sqrt{2} \quad (4).$$

Từ $$(1)$$ và $$(3)$$ suy ra: $$1 + \sqrt{2} = A + B\sqrt{2} \Rightarrow \sqrt{2}(1 - B) = A - 1$$. Nếu $$B \ne 1$$ thì $$\sqrt{2} = \dfrac{A - 1}{1 - B}$$ là số hữu tỷ, mâu thuẫn. Vậy $$B = 1$$, do đó $$A = 1$$.

Thay vào $$(4)$$ ta được: $$\sum_{i=1}^n (a_i - b_i\sqrt{2})^{2n} = 1 - \sqrt{2} < 0$$. Ta có mâu thuẫn vì vế trái là số không âm. Vậy không tồn tại $$2n$$ số hữu tỷ $$a_i, b_i$$ ($$i = 1, \dots, n$$) thỏa mãn $$(1)$$.

**Nhận xét.** Tuyên dương các bạn có lời giải tốt ở Hà Tĩnh (Bùi Tùng Lâm), Nghệ An (Lê Vũ Quỳnh Như), Vĩnh Long (Nguyễn Thanh Trúc, Lê Duy Minh).

*ĐẶNG HÙNG THẮNG*

## Bài T10/578

*Cho số nguyên $$n \ge 2$$. Tìm các đa thức $$Q(x)$$ có hệ số thực bậc cao nhất là $$n - 1$$ sao cho $$x(x - 1)\dots(x - n)Q(x) + x^2 + 1$$ là bình phương của một đa thức.*

**Lời giải** *(dựa theo ý của đa số các bạn).* Ta chứng minh tồn tại đa thức $$Q(x)$$ để

$$x(x - 1)\dots(x - n)Q(x) + x^2 + 1 = (P(x))^2 \quad (1)$$

với $$P(x)$$ là đa thức với hệ số thực. *(Bản in thiếu $$+ x^2 + 1$$ ở phương trình (1).)*

Từ $$(1)$$ suy ra: $$(P(k))^2 = k^2 + 1$$, $$k \in \{0, 1, 2, \dots, n\}$$, hay $$P(k) = \varepsilon_k\sqrt{k^2 + 1}$$, $$\varepsilon_k \in \{-1, 1\}$$, $$k \in \{0, 1, 2, \dots, n\}$$.

Ta thu được $$2^{n+1}$$ *(bản in ghi $$2^n$$, thực chất có $$n+1$$ dấu $$\varepsilon_0, \dots, \varepsilon_n$$ nhưng $$P$$ và $$-P$$ cho cùng $$Q$$, nên thực sự có $$2^n$$ đa thức $$Q(x)$$)* bài toán nội suy Lagrange là xác định các đa thức $$P(x)$$ với hệ số thực bậc không quá $$n$$ sao cho $$P(k) = \varepsilon_k\sqrt{k^2 + 1}$$, $$\varepsilon_k \in \{-1, 1\}$$, $$k \in \{0, 1, 2, \dots, n\}$$ $$(2)$$.

Theo công thức Lagrange và $$(2)$$ thì ứng với mỗi bộ giá trị $$(\varepsilon_0, \varepsilon_1, \dots, \varepsilon_n)$$ đã chọn, tồn tại duy nhất một đa thức $$P(x)$$ tương ứng có dạng

$$P(x) = \sum_{k=0}^n P(k) \prod_{j=0, j \ne k}^n \frac{x - j}{k - j} = \sum_{k=0}^n \varepsilon_k\sqrt{k^2 + 1} \prod_{j=0, j \ne k}^n \frac{x - j}{k - j} \quad (3).$$

Thay $$P(x)$$ từ $$(3)$$ vào $$(1)$$, ta thu được $$2^n$$ đa thức $$Q(x)$$ dạng

$$Q(x) = \frac{(P(x))^2 - x^2 - 1}{x(x - 1)(x - 2)\dots(x - n)}.$$

Từ cách xây dựng, ta thu được $$Q(x)$$ là các đa thức bậc tối đa $$n - 1$$ thỏa mãn đề bài.

**Nhận xét.** Đây là dạng toán cơ bản về nội suy đa thức và ứng dụng định lý Lagrange để tìm các dạng đa thức thỏa mãn các điều kiện bài ra. *(Tuyên dương các bạn có lời giải đúng ở Hà Tĩnh, Nghệ An, Tiền Giang, An Giang.)*

*NGUYỄN VĂN MẬU*

## Bài T11/578

*Cho dãy số $$(x_n)$$ được xác định bởi $$\begin{cases} x_0 = a \\ x_{n+1} = x_n + \dfrac{1}{x_n} \end{cases}$$ với mọi $$n = 0, 1, 2, \dots$$ và $$a > 0$$. Chứng minh rằng $$\sqrt{a^2 + 2n} < x_n < \sqrt{a^2 + 2n} + \dfrac{1}{2a}$$ với mọi $$n = 1, 2, 3, \dots$$*

**Lời giải.** Dễ thấy $$x_n > 0, \forall n \in \mathbb{N}$$ và do $$x_{n+1} = x_n + \dfrac{1}{x_n} > x_n$$ nên $$(x_n)$$ là dãy tăng.

Ta có: $$x_{n+1} = x_n + \dfrac{1}{x_n} \ge 2\sqrt{x_n \cdot \dfrac{1}{x_n}} = 2$$. Ta sẽ chứng minh $$x_n > \sqrt{a^2 + 2n}$$.

Ta có: $$x_{n+1}^2 = \left(x_n + \dfrac{1}{x_n}\right)^2 = x_n^2 + 2 + \dfrac{1}{x_n^2} > x_n^2 + 2$$. Vậy $$x_n^2 > x_{n-1}^2 + 2 > x_{n-2}^2 + 2 + 2 > \dots > x_0^2 + 2n = a^2 + 2n$$, hay $$x_n > \sqrt{a^2 + 2n}$$.

Ta cần chứng minh: $$x_n < \sqrt{a^2 + 2n} + \dfrac{1}{2a}$$ $$(*)$$. Đặt $$t_n = \sqrt{a^2 + 2n}$$, $$c = \dfrac{1}{2a}$$. Ta sẽ chứng minh quy nạp bất đẳng thức $$(*)$$. Với $$n = 1$$ ta có: $$x_1 = a + \dfrac{1}{a}$$. Ta cần chứng minh:

$$a + \frac{1}{a} < \sqrt{a^2 + 2} + \frac{1}{2a} \Leftrightarrow a + \frac{1}{2a} < \sqrt{a^2 + 2} \Leftrightarrow a^2 + 1 + \frac{1}{4a^2} < a^2 + 2 \Leftrightarrow a > \frac{1}{2}.$$

Như vậy $$(*)$$ chỉ đúng với $$a > \dfrac{1}{2}$$ nên ta sẽ xét với $$a > \dfrac{1}{2}$$. Giả sử $$(*)$$ đúng tới $$n$$, ta chứng minh $$(*)$$ đúng với $$n + 1$$. Xét hàm số $$f(x) = x + \dfrac{1}{x}$$ có $$f'(x) = 1 - \dfrac{1}{x^2} > 0, \forall x \in [2; +\infty)$$. Do đó hàm số $$f(x)$$ đồng biến trên $$[2; +\infty)$$.

Theo giả thiết quy nạp: $$x_n < t_n + c$$ nên: $$x_{n+1} = f(x_n) < f(t_n + c) = t_n + c + \dfrac{1}{t_n + c}$$. Ta cần chứng minh:

$$t_n + c + \frac{1}{t_n + c} < t_{n+1} + c \Leftrightarrow \frac{1}{t_n + c} < t_{n+1} - t_n = \frac{2}{t_{n+1} + t_n}$$

$$\Leftrightarrow t_{n+1} - t_n < 2c \Leftrightarrow \frac{2}{t_{n+1} + t_n} < 2c \Leftrightarrow t_{n+1} + t_n > \frac{1}{c} = 2a.$$

Điều trên hiển nhiên đúng vì $$t_{n+1} + t_n = \sqrt{a^2 + 2(n + 1)} + \sqrt{a^2 + 2n} > 2a$$. Bài toán được giải quyết.

**Nhận xét.** Các bạn gửi lời giải bài này về Tòa soạn hầu hết đã phát hiện bài toán cần thêm điều kiện $$a > \dfrac{1}{2}$$ và giải bài toán với điều kiện đó. *(Tuyên dương các bạn có lời giải tốt ở Hà Tĩnh, Gia Lai, Đồng Tháp, Lâm Đồng.)*

*TRẦN HỮU NAM*

## Bài T12/578

*Cho tam giác đều $$ABC$$ với bán kính đường tròn ngoại tiếp $$R$$ và $$P$$ là điểm nằm trong tam giác đó. Gọi $$D, E, F$$ lần lượt là hình chiếu vuông góc của $$P$$ trên các cạnh $$BC, CA, AB$$. Chứng minh rằng:*

$$PA \cdot PB \cdot PC + PD \cdot PE \cdot PF \le \frac{9R^3}{8}.$$

**Lời giải.** Để cho đơn giản, khi không có gì nhầm lẫn, ta dùng các dấu $$\sum$$ và $$\prod$$ để chỉ tổng và tích hoán vị. Ta cần có hai bổ đề.

- **Bổ đề 1.** Cho tam giác đều $$ABC$$, $$h$$ là độ dài các đường cao, $$P$$ nằm trong $$ABC$$. $$D, E, F$$ theo thứ tự là hình chiếu của $$P$$ trên $$BC, CA, AB$$. Khi đó $$PD + PE + PF = h$$.
- **Bổ đề 2.** Với mọi số thực không âm $$x, y, z$$, ta có:
  1) $$\dfrac{1}{3}\sum x \ge \prod x \ge \prod (y + z - x)$$ *(nếu hiểu $$\sum x = 1$$ thì $$\frac{1}{3}\sum yz$$ hoặc $$\frac{1}{3}(\sum x)^2$$; cụ thể theo AM-GM: $$\frac{1}{3}\sum x \ge \sqrt[3]{\prod x}$$ và Schur/AM-GM cho $$\prod x \ge \prod(y + z - x)$$)*.
  2) Đẳng thức đầu xảy ra khi và chỉ khi $$x = y = z$$.
  3) $$\prod x = \prod(y + z - x) \Leftrightarrow (x = y = z)$$ hoặc $$(x = 0, y = z)$$ hoặc $$(y = 0, z = x)$$ hoặc $$(z = 0, x = y)$$.

Phép chứng minh hai bổ đề trên rất đơn giản, không trình bày ở đây.

Trở lại giải bài toán T12. Không mất tính tổng quát giả sử $$R = \dfrac{2}{3}$$. Gọi $$h$$ là độ dài đường cao của tam giác $$ABC$$. Đặt $$PD = x, PE = y, PF = z$$. Dễ thấy $$x, y, z \ge 0$$. Theo bổ đề 1, chú ý rằng $$h = \dfrac{3}{2}R$$, ta có $$x + y + z = 1$$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/582/figures/art06-fig03.svg' | relative_url }}" alt="Hình vẽ bài toán T12/578 — Tam giác đều ABC và điểm P">
</figure>

Dễ thấy tứ giác $$AEPF$$ nội tiếp đường tròn đường kính $$AP$$ và $$\widehat{EPF} = 120^\circ$$. Từ đó, theo các định lí sin và côsin, suy ra:

$$PA = \frac{EF}{\sin 120^\circ} = \frac{2}{\sqrt{3}}EF = \frac{2}{\sqrt{3}}\sqrt{y^2 + yz + z^2}.$$

Tương tự: $$PB = \dfrac{2}{\sqrt{3}}\sqrt{z^2 + zx + x^2}$$, $$PC = \dfrac{2}{\sqrt{3}}\sqrt{x^2 + xy + y^2}$$.

Vậy bất đẳng thức cần chứng minh trở thành bất đẳng thức sau:

$$\frac{8\sqrt{3}}{9}\sqrt{\prod(y^2 + yz + z^2)} + \prod x \le \frac{1}{3} \Leftrightarrow 8\sqrt{3\prod(y^2 + yz + z^2)} \le 3\left(1 - 3\prod x\right) \quad (*).$$

Đặt $$\sum yz = m, \prod x = n$$, ta có: $$y^2 + yz + z^2 = \left(\sum x\right)^2 - \left(\sum yz\right) - x\left(\sum x\right) = 1 - m - x$$.

Tương tự, ta có: $$z^2 + zx + x^2 = 1 - m - y$$, $$x^2 + xy + y^2 = 1 - m - z$$. Do đó:

$$\prod(y^2 + yz + z^2) = \prod(1 - m - x) = (1 - m)^3 - \left(\sum x\right)(1 - m)^2 + \left(\sum yz\right)(1 - m) - \prod x$$

$$= (1 - m)^3 - (1 - m)^2 + m(1 - m) - n = m^2 - m^3 - n.$$

Vậy $$(*)$$ tương đương với bất đẳng thức sau:

$$8\sqrt{3(m^2 - m^3 - n)} \le 3(1 - 3n) \Leftrightarrow 64(m^2 - m^3 - n) \le 3(1 - 6n + 9n^2)$$

$$\Leftrightarrow 27n^2 + 46n + 64m^3 - 64m^2 + 3 \ge 0 \quad (**).$$

Theo bổ đề 2, $$0 \le m = \sum yz \le \dfrac{1}{3}\left(\sum x\right)^2 = \dfrac{1}{3}$$. Do đó có hai trường hợp xảy ra.

**TH1:** $$0 \le m \le \dfrac{1}{4}$$. Ta có:

$$27n^2 + 46n + 64m^3 - 64m^2 + 3 \ge 64m^3 - 64m^2 + 3 = (1 - 4m)(3 + 12m - 16m^2)$$

$$= (1 - 4m)\bigl[3 + 8m + 4m(1 - 4m)\bigr] \ge 0.$$

Vậy $$(**)$$ đúng. Đẳng thức xảy ra $$\Leftrightarrow \begin{cases} n = 0 \\ m = \dfrac{1}{4} \end{cases} \Leftrightarrow (x, y, z) = \left(0, \dfrac{1}{2}, \dfrac{1}{2}\right)$$ và các hoán vị.

**TH2:** $$\dfrac{1}{4} < m \le \dfrac{1}{3}$$. Theo bổ đề 2, chú ý rằng $$x + y + z = 1$$, ta có:

$$n = \prod x \ge \prod(1 - 2x) = 1 - 2\sum x + 4\sum yz - 8\prod x = -1 + 4m - 8n.$$

Do đó $$n \ge \dfrac{4m - 1}{9}$$. Khi đó:

$$27n^2 + 46n + 64m^3 - 64m^2 + 3 \ge \frac{(4m - 1)^2}{3} + \frac{46(4m - 1)}{9} + (1 - 4m)(3 + 12m - 16m^2)$$

$$= \frac{(4m - 1)(144m^2 - 96m + 16)}{9} = \frac{16(4m - 1)(3m - 1)^2}{9} \ge 0.$$

Vậy $$(**)$$ đúng. Đẳng thức xảy ra $$\Leftrightarrow \begin{cases} n = \dfrac{4m - 1}{9} \\ m = \dfrac{1}{3} \end{cases} \Leftrightarrow x = y = z$$.

Tóm lại, bất đẳng thức cần chứng minh đúng. Đẳng thức xảy ra khi và chỉ khi $$P$$ là trung điểm của một trong ba cạnh của tam giác $$ABC$$ hay $$P$$ là tâm của tam giác $$ABC$$.

**Nhận xét.** 1) Bài toán này khó, tòa soạn chỉ nhận được ba lời giải nhưng hai lời giải đều sai, chỉ có bạn Vũ Duy Mạnh (10T1, THPT chuyên Lam Sơn, Thanh Hóa) có lời giải đúng. 2) Bài toán trên mở rộng bài toán T12/401: *Cho tam giác đều $$ABC$$ với bán kính đường tròn ngoại tiếp $$R$$ và $$P$$ là điểm nằm trong tam giác. Chứng minh rằng $$PA \cdot PB \cdot PC \le \dfrac{9R^3}{8}$$.*

*NGUYỄN MINH HÀ*

## Bài L1/578

*Mỗi lần bơm đưa được $$V_0 = 80\ \text{cm}^3$$ không khí vào ruột xe. Sau khi bơm diện tích tiếp xúc của vỏ xe với mặt đường là $$30\ \text{cm}^2$$. Thể tích của ruột xe sau khi bơm là $$2000\ \text{cm}^3$$. Áp suất khí quyển $$p_0 = 1\ \text{atm}$$. Trọng lượng xe là $$600\ \text{N}$$. Coi nhiệt độ là không đổi. Tìm số lần bơm.*

**Lời giải.** Áp suất trong bánh xe khi bơm xong bằng: $$p = p_0 + p'$$, trong đó:

$$p' = \frac{600}{30 \cdot 10^{-4}} = 2 \cdot 10^5\ \text{Pa}.$$

Do đó: $$p = 2 \cdot 10^5 + 10^5 = 3 \cdot 10^5\ \text{Pa}$$.

Sau $$n$$ lần bơm có $$80n\ \text{cm}^3$$ không khí được đưa vào bánh xe. Sau lần bơm thứ nhất trong bánh xe có $$2000\ \text{cm}^3$$ không khí ở áp suất $$p_0$$ nên có thể coi trạng thái 1 ứng với các thông số:

$$p_1 = p_0 = 10^5\ \text{Pa}, \quad V_1 = (2000 + 80n)\ \text{cm}^3;$$

trạng thái 2 ứng với thông số: $$p_2 = 3 \cdot 10^5\ \text{Pa}$$, $$V_2 = 2000\ \text{cm}^3$$.

Áp dụng định luật Bôilơ – Mariôt ta có:

$$p_1 V_1 = p_2 V_2 \Rightarrow 10^5(2000 + 80n) = 3 \cdot 10^5 \cdot 2000.$$

Từ đó suy ra: $$n = 50$$ (lần).

**Nhận xét.** Chúc mừng các bạn đã có lời giải đúng ở Quảng Bình (Lê Ánh Dương, Phạm Viết Hoàng) và Hà Tĩnh (Đặng Văn Mạnh, Lê Khánh Hà, Trương Khánh Toàn, Đinh Văn Trường).

*ĐINH THỊ THÁI QUỲNH*

## Bài L2/578

*Mạch điện trong hình dưới được sử dụng để chế tạo một "cân từ" có thể xác định trọng lượng các vật. Vật khối lượng $$m$$ được treo tại trọng tâm của thanh nằm ngang nằm trong một từ trường đều hướng thẳng vào mặt phẳng hình vẽ và có độ lớn $$B = 1{,}5\ \text{T}$$. Hiệu điện thế của nguồn điện có thể điều chỉnh để làm thay đổi cường độ dòng điện trong mạch và có giá trị tối đa là $$17{,}5\ \text{V}$$. Thanh nằm ngang có độ dài $$L = 60\ \text{cm}$$ và được làm bằng vật liệu cực nhẹ. Nó được nối với nguồn điện bởi hai dây dẫn treo thẳng đứng rất mảnh, không chịu được lực căng. Toàn bộ trọng lượng của vật phải được cân bằng với lực từ tác dụng lên thanh. Một điện trở $$R = 50\ \Omega$$ được mắc nối tiếp với thanh và điện trở của phần còn lại trong mạch điện nhỏ hơn nhiều so với giá trị này. Lấy $$g = 10\ \text{m/s}^2$$. Cho biết cực dương của nguồn điện là đầu $$A$$ hay đầu $$B$$. Tính khối lượng lớn nhất mà thiết bị này có thể cân được.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/582/figures/art06-fig04.svg' | relative_url }}" alt="Sơ đồ mạch điện cân từ trong bài L2/578">
</figure>

**Lời giải.** Để trọng lượng của vật cân bằng với lực từ tác dụng lên thanh thì lực từ tác dụng lên thanh phải có điểm đặt tại trọng tâm của thanh và có phương thẳng đứng chiều hướng từ dưới lên. Như vậy theo quy tắc bàn tay trái ta xác định được chiều của dòng điện chạy qua thanh là từ trái qua phải, tức cực dương của nguồn điện là đầu $$A$$ và cực âm là đầu $$B$$.

Nếu trọng lượng của vật cân bằng với lực từ tác dụng lên thanh thì ta có:

$$mg = BIL \Rightarrow m = \frac{BIL}{g} = \frac{BUL}{gR} \Rightarrow m_{\max} = \frac{B U_{\max} L}{gR} = \frac{1{,}5 \cdot 17{,}5 \cdot 0{,}6}{10 \cdot 50} = 0{,}0315\ \text{kg}.$$

Vậy khối lượng lớn nhất mà thiết bị này có thể cân được là $$0{,}0315\ \text{kg}$$.

**Nhận xét.** Chúc mừng các bạn Đinh Văn Trường, Trương Khánh Toàn (11 Lý, THPT chuyên Hà Tĩnh, Hà Tĩnh) đã có lời giải đúng.

*NGUYỄN XUÂN QUANG*
