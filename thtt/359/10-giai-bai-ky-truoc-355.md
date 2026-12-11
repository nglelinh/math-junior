---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 355)"
slug: "10-giai-bai-ky-truoc-355"
section: "Giải bài kì trước"
author: "Việt Hải, Nguyễn Xuân Bình, Nguyễn Anh Dũng, Trần Hữu Nam, Vũ Kim Thủy, Đặng Hùng Thắng, Nguyễn Minh Đức, Nguyễn Văn Mậu, Hồ Quang Vinh, Nguyễn Xuân Quang"
issue: 359
month: "05"
year: 2007
magazine_pages: "18–24"
pages: "18–24"
lang: vi
permalink: /thtt/359/10-giai-bai-ky-truoc-355/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/359/photos/banner-giai-bai.webp' | relative_url }}" alt="Chuyên mục Giải bài kỳ trước">
</figure>

### Bài T1/355

*Cho $a, b$ là các số tự nhiên thỏa mãn $2006a^2 + a = 2007b^2 + b$ (1). Chứng minh rằng $a - b$ là một số chính phương.*

**Lời giải.**

- Nếu $a < b$ thì vế trái của (1) nhỏ hơn vế phải nên chỉ xét $a \ge b$.
- Với $a = b$ thì từ (1) suy ra $a = b = 0$, lúc đó $a - b = 0$ là số chính phương (*).
- Với $a > b$, biến đổi (1) về dạng:

$$b^2 = 2006(a^2 - b^2) + (a - b) \Leftrightarrow b^2 = (a - b)(2006a + 2006b + 1) \qquad (2).$$

Đặt $d = (a, b)$ thì có $a = md, b = nd$ với $(m, n) = 1$, $m - n = t > 0$. Giả sử $(t, n) = u$ thì $n \;\vdots\; u, t \;\vdots\; u$ nên $m \;\vdots\; u$, suy ra $u = 1$, nghĩa là $(t, n) = 1$. Thay $b = nd, a - b = td$ vào (2) được:

$$n^2 d = t(2006dt + 4012dn + 1) \Leftrightarrow n^2 d = 2006dt^2 + 4012dtn + t \qquad (3).$$

Từ (3) có $n^2 d \;\vdots\; t$ mà $(t, n) = 1$ nên $d \;\vdots\; t$. Mặt khác từ (3) thì $t \;\vdots\; d$, do đó $d = t$. Lúc đó $a - b = td = d^2$ là số chính phương (**). Từ (*) và (**) có điều phải chứng minh. $\square$

*Nhận xét:* 1) Có thể tìm cặp nghiệm nguyên dương nhỏ nhất của (1) là $(a; b) = (16054; 16050)$ (từ $(v - 1)(v + 1) = 2006 \cdot 2007 d^2$ với $v = n - 2006d$). 2) Các bạn Lê Đức Lương (6A, THCS Lập Thạch, Vĩnh Phúc) và Nguyễn Văn Tiến (6A, THCS Cao Xuân Huy, Diễn Châu, Nghệ An) đã giải bài toán tổng quát với $na^2 + a = (n + 1)b^2 + b$. — *Việt Hải*

### Bài T2/355

*Cho tam giác $ABC$ vuông tại $A$ và $\widehat{ABC} = 60^\circ$. Lấy điểm $M$ thuộc cạnh $BC$ sao cho $AB + BM = AC + CM$. Tính độ lớn góc $\widehat{CAM}$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/359/figures/giai-t2-355.svg' | relative_url }}" alt="Hình bài T2/355 — Tam giác vuông ABC với góc B = 60 độ và điểm M trên BC">
  <figcaption>Hình bài T2/355</figcaption>
</figure>

**Lời giải.** Kẻ $AH \perp BC$ ($H \in BC$). Theo tính chất của tam giác vuông có một góc $30^\circ$, ta có:

$$BC = 2AB, \quad AB = 2HB, \quad AC = 2AH \qquad (1).$$

Theo giả thiết $AB + BM = AC + CM \Rightarrow AB + 2BM = AC + (CM + BM) \Rightarrow AB + 2BM = AC + BC$ (2).

Từ (1) và (2) suy ra $AB + 2BM = 2AH + 2AB \Rightarrow 2BM = 2AH + 2BH \Rightarrow 2(BM - BH) = 2AH \Rightarrow HM = HA$. Vậy tam giác $HAM$ vuông cân tại $H$ nên $\widehat{HAM} = 45^\circ$. Từ đó $\widehat{CAM} = 90^\circ - 30^\circ - 45^\circ = 15^\circ$. $\square$

*Nhận xét:* Các bạn có lời giải đúng và ngắn gọn đến từ Phú Thọ, Vĩnh Phúc, Hải Dương, Nghệ An, Quảng Bình, Bình Định, Khánh Hòa. — *Nguyễn Xuân Bình*

### Bài T3/355

*Tìm tất cả các số $x, y$ nguyên dương lớn hơn $1$ sao cho $2xy - 1$ chia hết cho $(x - 1)(y - 1)$.*

**Lời giải.** Đặt $a = x - 1, b = y - 1$ với $a, b$ là các số nguyên dương. Ta được:

$$2xy - 1 = 2(a + 1)(b + 1) - 1 = 2a + 2b + 2ab + 1.$$

$(2xy - 1) \;\vdots\; ab \Leftrightarrow (2a + 2b + 1) \;\vdots\; ab$, suy ra $(2a + 1) \;\vdots\; b$ và $(2b + 1) \;\vdots\; a$. Không mất tính tổng quát, ta có thể giả thiết $a \ge b$.

- Nếu $a = b$ thì $(2a + 1) \;\vdots\; a \Rightarrow 1 \;\vdots\; a \Rightarrow a = b = 1 \Rightarrow x = 2; y = 2$.
- Nếu $a > b$ thì vì $(2b + 1)$ là số lẻ nhỏ hơn $3a$ nên khi chia $2b + 1$ cho $a$, ta có thương là một số lẻ, nhỏ hơn $3$. Do đó $2b + 1 = a \Rightarrow 2a + 1 = (4b + 3) \;\vdots\; b \Rightarrow 3 \;\vdots\; b$. Ta được $b = 1$ hoặc $b = 3$.
  - Nếu $b = 1$ thì $a = 3 \Rightarrow x = 4; y = 2$.
  - Nếu $b = 3$ thì $a = 7 \Rightarrow x = 8; y = 4$.

Vì vai trò của $x, y$ như nhau nên ta được các nghiệm $(x; y)$ là $(2; 2), (4; 2), (2; 4), (8; 4), (4; 8)$. Thử lại, ta thấy 5 nghiệm trên đều thỏa mãn. $\square$

*Nhận xét:* Lưu ý rằng $\dfrac{2a + 2b + 1}{ab} = \dfrac{2}{a} + \dfrac{2}{b} + \dfrac{1}{ab}$ là số nguyên không suy ra từng phân thức là số nguyên. Nhiều bạn ở Thái Nguyên, Vĩnh Phúc, Hà Tây, Hải Dương, Thái Bình, Thanh Hóa, Nghệ An, Khánh Hòa, Bình Định, Vĩnh Long, Kiên Giang có lời giải tốt. — *Nguyễn Anh Dũng*

### Bài T4/355

*Chứng minh rằng*

$$\frac{a^4 b}{2a + b} + \frac{b^4 c}{2b + c} + \frac{c^4 a}{2c + a} \ge 1,$$

*trong đó $a, b, c$ là ba số dương thỏa mãn $ab + bc + ca \le 3abc$. Đẳng thức xảy ra khi nào?*

**Lời giải** *(Theo bạn Nguyễn Ngọc Trung, 9A1, THCS Lâm Thao, Phú Thọ).* Áp dụng bất đẳng thức Cauchy, ta có:

$$\begin{aligned}
P &= \frac{a^4 b}{2a + b} + \frac{b^4 c}{2b + c} + \frac{c^4 a}{2c + a} \ge 3\sqrt[3]{\frac{a^5 b^5 c^5}{(2a + b)(2b + c)(2c + a)}} \\
&= \frac{3a^2 b^2 c^2}{\sqrt[3]{(2ac + bc)(2ab + ca)(2bc + ab)}} \ge \frac{9a^2 b^2 c^2}{3(ab + bc + ca)} \ge abc \qquad (1).
\end{aligned}$$

Từ giả thiết và cũng theo bất đẳng thức Cauchy, ta có $3abc \ge ab + bc + ca \ge 3\sqrt[3]{a^2 b^2 c^2}$. Suy ra $abc \ge 1$ (2). Từ (1) và (2) suy ra $P \ge 1$. Dễ thấy đẳng thức xảy ra khi và chỉ khi $a = b = c = 1$. $\square$

*Nhận xét:* Nhiều bạn ở Vĩnh Phúc, Nam Định, Nghệ An, Tiền Giang, Khánh Hòa có lời giải ngắn gọn. — *Trần Hữu Nam*

### Bài T5/355

*Cho hai đường tròn $(O_1), (O_2)$ không bằng nhau và tiếp xúc ngoài với nhau tại $T$. Kẻ $O_1A$ tiếp xúc với $(O_2)$ tại $A$; $O_2B$ tiếp xúc với $(O_1)$ tại $B$ sao cho các điểm $A, B$ cùng thuộc một nửa mặt phẳng bờ $O_1O_2$. Lấy điểm $H$ thuộc $O_1A$ và điểm $K$ thuộc $O_2B$ sao cho $BH, AK$ cùng vuông góc với $O_1O_2$. $TH$ cắt $(O_1)$ lần nữa tại $E$, $TK$ cắt $(O_2)$ lần nữa tại $F$. $EF$ cắt $AB$ tại $S$. Chứng minh rằng ba đường thẳng $O_1A, O_2B$ và $TS$ đồng quy.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/359/figures/giai-t5-355.svg' | relative_url }}" alt="Hình bài T5/355 — Hai đường tròn (O1), (O2) tiếp xúc ngoài tại T">
  <figcaption>Hình bài T5/355</figcaption>
</figure>

**Lời giải.** Gọi $I$ là giao điểm của $O_1A$ và $O_2B$. Ta có tứ giác $O_1O_2AB$ nội tiếp được, suy ra $\triangle AIO_2 \sim \triangle BIO_1$. Từ đó:

$$\frac{O_1T}{O_2T} = \frac{O_1B}{O_2A} = \frac{IO_1}{IO_2}.$$

Do đó $IT$ là phân giác trong của góc $O_1IO_2$ (1).

Mặt khác $\widehat{O_1BH} = \widehat{O_1O_2B}$ (góc có cạnh tương ứng vuông góc), đồng thời $\widehat{O_1O_2B} = \widehat{O_1AB}$ (do tứ giác $O_1O_2AB$ nội tiếp được) nên $\triangle O_1BH \sim \triangle O_1AB$. Suy ra $\dfrac{O_1B}{O_1H} = \dfrac{O_1A}{O_1B}$ hay $\dfrac{O_1T}{O_1H} = \dfrac{O_1A}{O_1T}$. Do đó $\triangle O_1TH \sim \triangle O_1AT$. Suy ra $\widehat{O_1AT} = \widehat{O_1TH} = \widehat{O_1ET}$ hay tứ giác $O_1TAE$ nội tiếp được. Từ đó:

$$\widehat{EO_1A} = \widehat{ETA} = 180^\circ - \widehat{O_1TH} - \widehat{O_2TA} = 180^\circ - \widehat{O_1AT} - \widehat{O_2AT} = 90^\circ.$$

Nên $EO_1 \parallel AO_2$. Tương tự $BO_1 \parallel FO_2$. Suy ra $\triangle O_1BE \sim \triangle O_2FA$. Cùng với $\triangle AIO_2 \sim \triangle BIO_1$ nên $\dfrac{EB}{AF} = \dfrac{O_1E}{O_2A} = \dfrac{O_1T}{O_2T} = \dfrac{IB}{IA}$ và $\widehat{O_1BE} = \widehat{O_2FA}$. Mà $O_1B \parallel O_2F$ dẫn đến $EB \parallel FA$. Áp dụng định lí Thalès $\dfrac{SB}{SA} = \dfrac{EB}{FA} = \dfrac{IB}{IA}$ hay $IS$ là phân giác trong của góc $AIB$ (2).

Từ (1) và (2) mà $\widehat{AIB}$ và $\widehat{O_1IO_2}$ đối đỉnh nên $T, I, S$ thẳng hàng. Nói cách khác ba đường thẳng $O_1A, O_2B, TS$ đồng quy. $\square$

*Nhận xét:* Biểu dương các bạn Nguyễn Ngọc Trung, Tạ Đức Thành (Phú Thọ), Võ Quốc Phòng (Hà Tĩnh), Nguyễn Đồng Tiến (Bình Định). — *Vũ Kim Thủy*

### Bài T6/355

*Cho $S$ là tập hợp gồm $43$ phần tử là các số nguyên dương không vượt quá $100$. Với mỗi tập con $X$ của $S$, đặt $t_X$ là tích các phần tử của $X$. Chứng minh rằng tồn tại hai tập con $A, B$ không giao nhau của $S$ sao cho $t_A t_B^2$ là lập phương của một số tự nhiên.*

**Lời giải** *(Theo bạn Vũ Việt Dũng, 12 Toán, THPT chuyên Hoàng Văn Thụ, Hòa Bình).* Với mỗi tập con $X$ của $S$ ta viết $t_X$ duy nhất dưới dạng $t_X = x^3 \cdot m_X$ trong đó $m_X = p_1^{\alpha_1} \dots p_{25}^{\alpha_{25}}$, $p_i$ ($1 \le i \le 25$) là tất cả các số nguyên tố bé hơn $100$ và $\alpha_i \in \{0; 1; 2\}$. Như vậy có nhiều nhất là $3^{25}$ giá trị có thể của $m_X$.

Mặt khác số các tập con khác rỗng của $S$ là $2^{43} - 1$. Vì $2^{43} - 1 > 2^{42} = 4 \cdot 32^8 > 3^{25}$ nên tồn tại hai tập con khác rỗng $A, B$ của $S$ sao cho $m_A = m_B = k$. Giả sử $t_A = a^3 k$; $t_B = b^3 k$. Khi đó $t_A t_B^2 = (ab^2 k)^3$.

- Nếu $A \cap B = \emptyset$ thì bài toán được giải.
- Nếu $A \cap B \ne \emptyset$ thì đặt $A_1 = A \setminus B$; $B_1 = B \setminus A$, ta có $A_1 \cap B_1 = \emptyset$. Chú ý rằng mỗi phần tử của $A \cap B$ xuất hiện $3$ lần trong tích $t_A t_B^2$ nên $t_A t_B^2 = t_{A_1} t_{B_1}^2 t_{A \cap B}^3$. Do $t_A t_B^2$ là lập phương của một số tự nhiên nên $t_{A_1} t_{B_1}^2 = \dfrac{t_A t_B^2}{t_{A \cap B}^3}$ cũng phải là lập phương của một số tự nhiên. (Dễ chứng minh nếu $\sqrt[3]{n}$ là số hữu tỉ thì $n = m^3$). $\square$

*Nhận xét:* Các bạn có lời giải tốt đến từ Thái Nguyên, Thanh Hóa, Đà Nẵng, Đắk Lắk. — *Đặng Hùng Thắng*

### Bài T7/355

*Tìm giá trị lớn nhất của biểu thức*

$$\frac{a}{c} + \frac{b}{d} + \frac{c}{a} + \frac{d}{b} - \frac{abcd}{(ab + cd)^2},$$

*trong đó $a, b, c, d$ là các số thực phân biệt thỏa mãn các điều kiện $\dfrac{a}{b} + \dfrac{b}{c} + \dfrac{c}{d} + \dfrac{d}{a} = 4$ và $ac = bd$.*

**Lời giải.** Đặt $x = \dfrac{a}{b}, y = \dfrac{b}{c}$. Ta có $x, y$ là các số khác $1$ và từ giả thiết $ac = bd$ ta suy ra $\dfrac{c}{d} = \dfrac{b}{a} = \dfrac{1}{x}$, $\dfrac{d}{a} = \dfrac{c}{b} = \dfrac{1}{y}$. Chú ý nếu $x > 0$ thì $u = x + \dfrac{1}{x} > 2$ (vì $x \ne 1$); nếu $x < 0$ thì $u = x + \dfrac{1}{x} \le -2$. Tương tự với $v = y + \dfrac{1}{y}$. Mặt khác, từ giả thiết:

$$4 = \frac{a}{b} + \frac{b}{c} + \frac{c}{d} + \frac{d}{a} = \left(x + \frac{1}{x}\right) + \left(y + \frac{1}{y}\right) = u + v,$$

ta suy ra trong hai số $x, y$ có một số dương, một số âm. Kí hiệu $P$ là biểu thức đã cho. Chú ý $\dfrac{a}{c} = xy, \dfrac{b}{d} = \dfrac{y}{x}, \dfrac{c}{a} = \dfrac{1}{xy}, \dfrac{d}{b} = \dfrac{x}{y}$ và

$$\frac{abcd}{(ab + cd)^2} = \frac{1}{\dfrac{ab}{cd} + 2 + \dfrac{cd}{ab}} = \frac{1}{\left(\dfrac{b}{c}\right)^2 + 2 + \left(\dfrac{c}{b}\right)^2} = \frac{1}{\left(y + \dfrac{1}{y}\right)^2}.$$

Do đó:

$$P = \left(x + \frac{1}{x}\right)\left(y + \frac{1}{y}\right) - \frac{1}{\left(y + \dfrac{1}{y}\right)^2} = uv - \frac{1}{v^2} = (4 - v)v - \frac{1}{v^2}.$$

- Nếu $x > 0, y < 0$ thì $v \le -2$, và ta có:

$$(4 - v)v - \frac{1}{v^2} - \left((4 + 2)(-2) - \frac{1}{2^2}\right) = (v + 2)\left(6 - v + \frac{v - 2}{4v^2}\right) \le 0$$

(do $v \le -2$ nên $v + 2 \le 0$ và $6 - v + \dfrac{v - 2}{4v^2} > 6 - v + v - 2 = 4 > 0$). Vậy $P \le -\dfrac{49}{4}$ (1).

- Nếu $x < 0, y > 0$ thì $u \le -2$ và $v = 4 - u \ge 6$. Khi đó:

$$(4 - v)v - \frac{1}{v^2} - \left((4 - 6)6 - \frac{1}{6^2}\right) = (v - 6)\left(4 - (v + 6) + \frac{v + 6}{36v^2}\right) \le 0$$

(do $v - 6 \ge 0$ và $-2 - v + \dfrac{v + 6}{36v^2} \le -2 - v + \dfrac{v + 6}{2} = 1 - \dfrac{v}{2} \le -2 < 0$). Trong trường hợp này $P \le -\dfrac{433}{36}$ (2).

Từ (1) và (2) ta suy ra giá trị lớn nhất của $P$ bằng $-\dfrac{433}{36}$, đạt được khi và chỉ khi $u = -2$ và $v = 6 \Leftrightarrow x = -1$, $y = 3 \pm 2\sqrt{2}$ (thí dụ $a = -(3 + 2\sqrt{2}), b = 3 + 2\sqrt{2}, c = 1, d = -1$). $\square$

*Nhận xét:* Các bạn có lời giải tốt đến từ Vĩnh Phúc, Hải Dương, Thái Bình, Nghệ An, Quảng Bình, Đắk Lắk, Bình Định, Phú Yên, Kiên Giang. — *Nguyễn Minh Đức*

### Bài T8/355

*1) Cho đa thức $f(x)$ có bậc $n$ với các hệ số thực và hệ số bậc cao nhất bằng $a$. Giả sử $f(x)$ có $n$ nghiệm phân biệt $x_1, x_2, \dots, x_n$ khác $0$. Chứng minh rằng*

$$\frac{(-1)^{n-1}}{ax_1x_2\dots x_n}\sum_{k=1}^n \frac{1}{x_k} = \sum_{k=1}^n \frac{1}{x_k^2 f'(x_k)}.$$

*2) Có tồn tại hay không một đa thức $f(x)$ bậc $n$ lẻ với hệ số bậc cao nhất $a = 1$ mà $f(x)$ có $n$ nghiệm phân biệt $x_1, x_2, \dots, x_n$ khác $0$ thỏa mãn*

$$\frac{1}{x_1 f'(x_1)} + \frac{1}{x_2 f'(x_2)} + \dots + \frac{1}{x_n f'(x_n)} + \frac{1}{x_1x_2\dots x_n} = 0\text{?}$$

**Lời giải** *(Theo đa số các bạn).*

1) Ta viết $f(x) = a\prod_{k=1}^n (x - x_k)$. Đặt $f(x) = (x - x_k)f_k(x)$ thì $f_k(x) = a\prod_{i=1, i\ne k}^n (x - x_i)$, $f'(x_k) = f_k(x_k)$ và $f_k(x_j) = 0$ khi $k \ne j$. Xét đa thức

$$P(x) := \sum_{k=1}^n \frac{f_k(x)}{f_k(x_k)} - 1.$$

Ta thấy bậc của $P(x)$ nhỏ hơn $n$ và $P(x_1) = P(x_2) = \dots = P(x_n) = 0$ nên $P(x) \equiv 0$. Hệ số tự do trong khai triển $P(x)$ là:

$$0 = a_0 = \sum_{k=1}^n (-1)^{n-1} a \frac{x_1x_2\dots x_n}{x_k f'(x_k)} - 1 \Rightarrow \frac{(-1)^{n-1}}{ax_1x_2\dots x_n} = \sum_{k=1}^n \frac{1}{x_k f'(x_k)} \qquad (1).$$

Xét hệ số bậc nhất của $P(x)$, ta có:

$$\sum_{k=1}^n \frac{1}{x_k f'(x_k)}\left(\sum_{i=1, i \ne k}^n \frac{1}{x_i}\right) = 0 \quad \text{hay} \quad \sum_{k=1}^n \frac{1}{x_k^2 f'(x_k)} = \sum_{k=1}^n \frac{1}{x_k f'(x_k)} \sum_{k=1}^n \frac{1}{x_k} \qquad (2).$$

Từ (1) và (2), ta có ngay đpcm.

2) Giả sử tồn tại đa thức $f(x)$ bậc $n$ lẻ với $a = 1$ thỏa mãn đề bài. Theo (1) (với $n$ lẻ nên $(-1)^{n-1} = 1$) thì $\sum_{k=1}^n \dfrac{1}{x_k f'(x_k)} = \dfrac{1}{x_1x_2\dots x_n}$. Dẫn đến $\dfrac{2}{x_1x_2\dots x_n} = 0$ (vô lí). *Kết luận:* Không tồn tại đa thức thỏa mãn điều kiện bài ra. $\square$

*Nhận xét:* Các bạn có lời giải đúng đến từ Hòa Bình, Hà Tây, Hải Phòng, Thanh Hóa, Hà Tĩnh, Bình Định, Bà Rịa – Vũng Tàu, Bến Tre. — *Nguyễn Văn Mậu*

### Bài T9/355

*Giả sử $AD, BE, CF$ là các đường cao và $H$ là trực tâm của tam giác nhọn $ABC$. Gọi $M, N$ lần lượt là giao điểm của các cặp đường thẳng $(DE, CF)$ và $(DF, BE)$. Chứng minh rằng đường thẳng qua $A$, vuông góc với đường thẳng $MN$ đi qua tâm đường tròn ngoại tiếp tam giác $BHC$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/359/figures/giai-t9-355.svg' | relative_url }}" alt="Hình bài T9/355 — Trực tâm H, đường tròn Euler và tâm O ngoại tiếp tam giác BHC">
  <figcaption>Hình bài T9/355</figcaption>
</figure>

**Lời giải** *(Theo bạn Đinh Ngọc Thái, 11 Toán, THPT chuyên Lê Quý Đôn, Bà Rịa – Vũng Tàu).* Giả sử $O$ là tâm đường tròn ngoại tiếp tam giác $BHC$; $P, Q$ lần lượt là trung điểm của $AH$ và $BC$; $T$ là tâm đường tròn Euler; $O'$ là tâm đường tròn ngoại tiếp tam giác $ABC$. Ta sử dụng hai kết quả quen thuộc: (i) $O'Q = \dfrac{1}{2}AH = AP$; (ii) $T$ là trung điểm của $PQ$.

Vì $O$ là tâm đường tròn ngoại tiếp tam giác $BHC$ nên $\widehat{BOC} = 2(180^\circ - \widehat{BHC}) = 2\widehat{BAC}$. Lại vì $O'$ là tâm đường tròn ngoại tiếp tam giác $ABC$ nên $\widehat{BO'C} = 2\widehat{BAC}$. Dẫn đến $\widehat{BOC} = \widehat{BO'C}$, từ đó $\triangle BO'C = \triangle BOC$, suy ra $OQ = O'Q = AP$. Do đó tứ giác $APOQ$ là hình bình hành. Vì $T$ là trung điểm của $PQ$ nên $T$ cũng là trung điểm của đoạn $OA$ (1).

Do tứ giác $BFHD$ nội tiếp nên $\mathscr{P}_{N/(BHC)} = \overline{NH}\cdot\overline{NB} = \mathscr{P}_{N/(BFHD)} = \overline{NF}\cdot\overline{ND} = \mathscr{P}_{N/(DEF)}$. Đẳng thức này chứng tỏ $N$ thuộc trục đẳng phương của đường tròn Euler $(DEF)$ và đường tròn ngoại tiếp tam giác $BHC$. Tương tự $M$ cũng thuộc trục đẳng phương đó. Nói cách khác $MN$ là trục đẳng phương của hai đường tròn $(T)$ và $(O)$, suy ra $MN \perp OT$ (2). Từ (1) và (2) ta có $OA \perp MN$ (đpcm). $\square$

*Nhận xét:* Có thể giải bằng vectơ nhờ nhận xét $A$ là trực tâm $\triangle BHC$ nên $\overrightarrow{OA} = \overrightarrow{OB} + \overrightarrow{OH} + \overrightarrow{OC}$. Biểu dương các bạn ở Hà Nội, Hải Phòng, Thái Nguyên, Hòa Bình, Nghệ An, Đồng Tháp, Bình Định. — *Hồ Quang Vinh*

### Bài L2/355

*Một bán cầu bán kính $R$ trượt đều theo phương ngang với vận tốc $\vec{v}$. Quả cầu nhỏ đặt cách mặt phẳng ngang đoạn bằng $R$ và ngay khi đỉnh bán cầu $A$ đi ngang qua thì nó được ném đi theo phương ngang với vận tốc ban đầu $\vec{v}_0$. Hãy tìm $v$ để quả cầu rơi chạm vào bán cầu trên cung $IB$ (với $I$ là điểm chính giữa của cung $AB$ như hình vẽ). Bỏ qua lực cản không khí. Áp dụng số: $R = 80\text{ cm}; v_0 = 150\text{ cm/s}; g = 10\text{ m/s}^2$. Xét hai trường hợp: a) $\vec{v}_0$ cùng phương, ngược chiều với $\vec{v}$; b) $\vec{v}_0$ cùng phương, cùng chiều với $\vec{v}$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/359/figures/giai-l2-355-de.svg' | relative_url }}" alt="Hình đề bài L2/355 — Quả cầu ném ngang từ đỉnh bán cầu A">
  <figcaption>Hình đề bài L2/355</figcaption>
</figure>

**Lời giải.** Chọn hệ trục tọa độ $Oxy$ gắn với bán cầu như hình dưới. Trong hệ quy chiếu gắn với bán cầu, vật có vận tốc $\vec{v}_1 = \vec{v}_0 - \vec{v}$. Phương trình quỹ đạo của vật là:

$$y = R - \frac{g}{2v_1^2}x^2 \qquad (1).$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/359/figures/giai-l2-355-giai.svg' | relative_url }}" alt="Hình lời giải L2/355 — Hệ trục Oxy gắn với bán cầu">
  <figcaption>Hình lời giải L2/355</figcaption>
</figure>

Khi vật chạm vào bán cầu thì $x^2 + y^2 = R^2$ (2). Để vật chạm vào bán cầu tại một điểm trên cung $IB$ thì $x$ và $y$ phải thỏa mãn:

$$\begin{cases} \dfrac{R}{\sqrt{2}} \le x \le R \\ 0 \le y \le \dfrac{R}{\sqrt{2}} \end{cases} \qquad (3).$$

Từ (1), (2) và (3) ta có:

$$\sqrt{\frac{gR}{2}} \le v_1 \le \sqrt{\frac{gR(1 + \sqrt{2})}{2\sqrt{2}}} \qquad (4).$$

a) Nếu $\vec{v}_0$ cùng phương ngược chiều với $\vec{v}$ thì $v_1 = v_0 + v$. Do đó:

$$\sqrt{\frac{gR}{2}} - v_0 \le v \le \sqrt{\frac{gR(1 + \sqrt{2})}{2\sqrt{2}}} - v_0.$$

Thay số ta được $0{,}5 \le v \le 1{,}11\text{ (m/s)}$.

b) Nếu $\vec{v}_0$ cùng phương cùng chiều với $\vec{v}$ thì $v_1 = v_0 - v$. Do đó:

$$v_0 - \sqrt{\frac{gR(1 + \sqrt{2})}{2\sqrt{2}}} \le v \le v_0 - \sqrt{\frac{gR}{2}}.$$

Thay số ta được $v \le -0{,}5$ (không thỏa mãn vì $v$ phải có giá trị dương). Trong trường hợp này vật chỉ có thể chạm bán cầu tại một điểm trên cung $AI$. Như vậy vật sẽ chạm bán cầu tại một điểm trên cung $IB$ nếu $\vec{v}_0$ cùng phương, ngược chiều với $\vec{v}$ và $0{,}5 \le v \le 1{,}11\text{ (m/s)}$. $\square$

*Nhận xét:* Các bạn có lời giải tốt đến từ Bắc Ninh, Hà Nội, Hải Dương, Hải Phòng, Thanh Hóa, Nghệ An, Hà Tĩnh. — *Nguyễn Xuân Quang*
