---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 363)"
slug: "09-giai-bai-ky-truoc-363"
section: "Giải bài kì trước"
author: "Ban Biên tập THTT"
issue: 367
month: "01"
year: 2008
magazine_pages: "18–26"
pages: "18–26"
lang: vi
permalink: /thtt/367/09-giai-bai-ky-truoc-363/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/367/photos/banner-giaibai.webp' | relative_url }}" alt="Chuyên mục Giải bài kì trước">
</figure>

### Bài T1/363

*Cho 100 số tự nhiên liên tiếp từ 1 đến 100. Xếp một cách tùy ý 100 số trên nối tiếp nhau thành một dãy các chữ số ta được số $A$. Hỏi rằng $A$ có chia hết cho 2007 không?*

**Lời giải.** Trong số $A$ được tạo thành từ 100 số liên tiếp từ 1 đến 100, có 21 chữ số 1, 20 chữ số mỗi loại từ 2 đến 9 và 11 chữ số 0. Do đó tổng các chữ số của $A$ là:

$$S(A) = 21 + 20(2 + 3 + \cdots + 9) = 901.$$

Giả sử $A \vdots 2007$. Vì $2007 \vdots 3$ nên $A \vdots 3$, kéo theo $S(A) \vdots 3$. Mâu thuẫn vì $S(A) = 901 \not\vdots 3$. Vậy $A$ không chia hết cho 2007. $\square$

*Nhận xét (Hoàng Trọng Hảo):* Nhiều bạn học sinh lớp 6 trên cả nước (Lạng Sơn, Phú Thọ, Vĩnh Phúc, Bắc Ninh, Hà Nội, Nam Định, Nghệ An, Hà Tĩnh) có lời giải đúng và gọn.

### Bài T2/363

*Cho tam giác $ABC$ không cân với $AB$ là cạnh ngắn nhất. Trên tia đối của tia $BA$ lấy điểm $D$ sao cho $BD = BC$. Chứng minh rằng góc $\widehat{ACD}$ là nhọn.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/367/figures/fig-09-t2.svg' | relative_url }}" alt="Hình vẽ Bài T2/363">
</figure>

**Lời giải** *(theo Nguyễn Văn Bảo, 7D, THCS Lý Nhật Quang, Đô Lương, Nghệ An).* Trên tia $BA$ lấy điểm $M$ sao cho $BM = BC$. Vì $BA < BC = BM$ nên $A$ nằm giữa $B$ và $M$, kéo theo $A$ nằm giữa $D$ và $M$ (do $D$ thuộc tia đối của tia $BA$). Do đó:

$$\widehat{ACD} < \widehat{MCD}. \tag{1}$$

Vì $BD = BC$ nên $\triangle BDC$ cân tại $B \Rightarrow \widehat{BDC} = \widehat{BCD}$ (2). Tương tự $BM = BC$ nên $\triangle BMC$ cân tại $B \Rightarrow \widehat{BMC} = \widehat{BCM}$ (3). Từ (2) và (3):

$$\widehat{BCD} + \widehat{BCM} = \widehat{BDC} + \widehat{BMC} = \frac{1}{2}\left(\widehat{MBC} + \widehat{DBC}\right) = 90^\circ,$$

tức là $\widehat{MCD} = 90^\circ$ (4). Từ (1) và (4) suy ra $\widehat{ACD} < 90^\circ$ (nhọn). $\square$

*Nhận xét (Hồ Quang Vinh):* Giả thiết "tam giác $ABC$ không cân và $AB$ là cạnh ngắn nhất" là quá mạnh; chỉ cần điều kiện yếu hơn $AB < BC$. Tất cả lời giải gửi về Tòa soạn đều đúng.

### Bài T3/363

*Cho $a, b, c$ là các số thực dương có tổng bằng $1$. Chứng minh rằng*

$$\left(a + \frac{1}{b}\right)\left(b + \frac{1}{c}\right)\left(c + \frac{1}{a}\right) \ge \left(\frac{10}{3}\right)^3.$$

*Đẳng thức xảy ra khi nào?*

**Lời giải.** Vì $a + b + c = 1$, khai triển vế trái:

$$P = \left(a + \frac{1}{b}\right)\left(b + \frac{1}{c}\right)\left(c + \frac{1}{a}\right) = abc + \frac{1}{abc} + \frac{1}{a} + \frac{1}{b} + \frac{1}{c} + 1.$$

Theo bất đẳng thức Cauchy cho ba số dương:

$$\frac{1}{3} = \frac{a + b + c}{3} \ge \sqrt[3]{abc} \implies abc \le \frac{1}{27}. \tag{1}$$

Đặt $p = abc$, khi đó $0 < p \le \dfrac{1}{27}$. Ta có:

$$p + \frac{1}{p} - 27 - \frac{1}{27} = \frac{(27 - p)(1 - 27p)}{27p} \ge 0 \implies abc + \frac{1}{abc} \ge \frac{730}{27}. \tag{2}$$

Mặt khác, $(a + b + c)\left(\dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c}\right) \ge 9 \Rightarrow \dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c} \ge 9$. Suy ra:

$$P \ge \frac{730}{27} + 10 = \frac{1000}{27} = \left(\frac{10}{3}\right)^3.$$

Đẳng thức xảy ra khi và chỉ khi $a = b = c = \dfrac{1}{3}$. $\square$

*Nhận xét (Nguyễn Anh Dũng):* Bất đẳng thức (2) có thể chứng minh nhanh bằng điểm rơi Cauchy: $abc + \dfrac{1}{abc} = \left(abc + \dfrac{1}{27^2 abc}\right) + \dfrac{27^2 - 1}{27^2 abc} \ge \dfrac{2}{27} + \dfrac{728}{27} = \dfrac{730}{27}$.

### Bài T4/363

*Giải phương trình*

$$\left(x^4 + 5x^3 + 8x^2 + 7x + 5\right)^4 + \left(x^4 + 5x^3 + 8x^2 + 7x + 3\right)^4 = 16.$$

**Lời giải.** Đặt $t = x^4 + 5x^3 + 8x^2 + 7x + 4$, phương trình trở thành $(t + 1)^4 + (t - 1)^4 = 16 \iff t^4 + 6t^2 - 7 = 0 \iff t^2 = 1$ (vì $t^2 = -7$ vô nghiệm).

1. **Với $t = 1$:** $x^4 + 5x^3 + 8x^2 + 7x + 3 = 0 \iff (x + 1)(x + 3)(x^2 + x + 1) = 0$. Do $x^2 + x + 1 = \left(x + \dfrac{1}{2}\right)^2 + \dfrac{3}{4} > 0$, phương trình có hai nghiệm $x_1 = -1$ và $x_2 = -3$.
2. **Với $t = -1$:** $f(x) = x^4 + 5x^3 + 8x^2 + 7x + 5 = (x + 1)(x + 3)(x^2 + x + 1) + 2 = 0$.
   Vì $f(-1) = f(-3) = 2 > 0$ và $f(-2) = -1 < 0$ (còn $f(x) > 0$ với $x < -3$ hoặc $x > -1$), $f(x)$ có ít nhất hai nghiệm thực vô tỉ thuộc $(-3; -2)$ và $(-2; -1)$. Dùng hệ số bất định phân tích $f(x) = (x^2 + ax + b)(x^2 + cx + d) + s$ với sai số $s \approx 0$:
   $$\begin{cases} a + c = 5, \\ b + d + ac = 8, \\ ad + bc = 7, \\ bd + s = 5. \end{cases}$$
   Chọn $a = \dfrac{1}{2}, c = \dfrac{9}{2}$ ta được $b = \dfrac{33}{32}, d = \dfrac{151}{32}$ với $s = \dfrac{137}{1024} \approx 0{,}134$:
   $$f(x) = \left(x^2 + \frac{1}{2}x + \frac{33}{32}\right)\left(x^2 + \frac{9}{2}x + \frac{151}{32}\right) + \frac{137}{1024}.$$
   Nhân tử đầu luôn dương; nhân tử thứ hai cho hai nghiệm gần đúng:
   $$x_3 = \frac{-18 + \sqrt{22}}{8} \approx -1{,}7, \qquad x_4 = \frac{-18 - \sqrt{22}}{8} \approx -2{,}8.$$

Vậy phương trình có bốn nghiệm $x_1 = -1$, $x_2 = -3$, $x_3 \approx -1{,}7$ và $x_4 \approx -2{,}8$. $\square$

*Nhận xét (Việt Hải):* Dùng phần mềm MATHEMATICA 6.2 cho $x_3 \approx -1{,}70203$ và $x_4 \approx -2{,}82105$. Nhiều bạn nhầm tưởng phương trình $t = -1$ vô nghiệm; riêng bạn Lê Viết Quân (9A6, THCS Quang Trung, TP. Thanh Hóa) đã tìm đúng xấp xỉ $f(x) \approx \left(x^2 + \dfrac{1}{2}x + 0{,}99\right)(x + 1{,}7)(x + 2{,}8)$.

### Bài T5/363

*Giả sử $AH$ là đường cao của tam giác $ABC$ vuông tại $A$ và $AH^2 = 4AM \cdot AN$, trong đó $M, N$ lần lượt là chân đường vuông góc hạ từ $H$ đến $AB, AC$. Tính số đo các góc nhọn của tam giác $ABC$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/367/figures/fig-09-t5.svg' | relative_url }}" alt="Hình vẽ Bài T5/363">
</figure>

**Lời giải.** Tứ giác $AMHN$ là hình chữ nhật nên $AM = HN$. Theo giả thiết: $AH^2 = 4AM \cdot AN$ (1). Trong tam giác vuông $AHC$ có đường cao $HN$, ta có $AH^2 = AN \cdot AC$ (2). Từ (1) và (2) suy ra $AC = 4AM = 4HN$ (3).

Gọi $E$ là trung điểm $AC$ thì $EH = EA = EC = \dfrac{AC}{2}$ (4). Từ (3) và (4) suy ra $HE = 2HN$. Vì $\widehat{HNE} = 90^\circ$ nên $\widehat{HEN} = 30^\circ$. Tam giác $EHC$ cân tại $E$ nên $\widehat{ACB} = \dfrac{1}{2}\widehat{HEN} = 15^\circ$, suy ra $\widehat{ABC} = 75^\circ$.

Vậy các góc nhọn của $\triangle ABC$ là $15^\circ$ và $75^\circ$. $\square$ *(Nhận xét: Nguyễn Xuân Bình)*

### Bài T6/363

*Tìm tất cả các cặp số nguyên $(x; y)$ thỏa mãn*

$$x^{2007} = y^{2007} - y^{1338} - y^{669} + 2. \tag{1}$$

**Lời giải.** Đặt $u = x^{669}$, $v = y^{669}$ ($u, v \in \mathbb{Z}$), phương trình trở thành $u^3 = v^3 - v^2 - v + 2$.

- **Cách 1:** Ta có $u^3 = (v - 1)^3 + 2(v - 1)^2 + 1 > (v - 1)^3$ và $u^3 = v^3 - (v - 1)(v + 2)$.
  - Nếu $v > 1$ hoặc $v < -2$ thì $(v - 1)(v + 2) > 0 \Rightarrow (v - 1)^3 < u^3 < v^3$, vô lí vì $u, v \in \mathbb{Z}$.
  - Xét $v \in \{-2; -1; 0; 1\}$: chỉ có $v = -1 \Rightarrow u = 1$ (cho $x = 1, y = -1$) và $v = 1 \Rightarrow u = 1$ (cho $x = 1, y = 1$) là thỏa mãn *(với $v = -2$ hay $v = 0$ thì $y^{669} = -2$ hoặc $x^{669} = 2$ không có nghiệm nguyên)*.
- **Cách 2:** Kẹp $(v - 1)^3 < u^3 \le (v + 2)^3$ và xét ba trường hợp $u = v$, $u = v + 1$, $u = v + 2$.

Vậy nghiệm nguyên của phương trình là $(1; 1)$ và $(1; -1)$. $\square$

*Nhận xét (Phạm Thị Bạch Ngọc):* Bài toán có thể tổng quát cho $x^{3n} = y^{3n} - y^{2n} - y^n + 2$ ($n \in \mathbb{N}^*$) với cùng tập nghiệm $(1; 1)$ và $(1; -1)$.

### Bài T7/363

*Cho dãy số $(x_n)$ xác định bởi $x_1 = 5$, $x_{n+1} = x_n^2 - 2$ ($n = 1, 2, \dots$). Tìm $\displaystyle\lim_{n \to +\infty} \frac{x_{n+1}}{x_1 x_2 \cdots x_n}$.*

**Lời giải.** Dễ thấy $x_n > 2$ với mọi $n$ và dãy $(x_n)$ tăng không bị chặn trên, nên $\lim x_n = +\infty$ (1). Ta có:

$$x_{n+1}^2 - 4 = (x_n^2 - 2)^2 - 4 = x_n^2(x_n^2 - 4) = x_n^2 x_{n-1}^2 \cdots x_1^2 (x_1^2 - 4) = 21 x_1^2 x_2^2 \cdots x_n^2.$$

Suy ra:

$$\left(\frac{x_{n+1}}{x_1 x_2 \cdots x_n}\right)^2 = 21 + \frac{4}{(x_1 x_2 \cdots x_n)^2}.$$

Do $0 < \dfrac{4}{(x_1 x_2 \cdots x_n)^2} < \dfrac{4}{4^n} \to 0$, lấy giới hạn hai vế ta thu được $\displaystyle\lim_{n \to +\infty} \frac{x_{n+1}}{x_1 x_2 \cdots x_n} = \sqrt{21}$. $\square$ *(Nhận xét: Trần Hữu Nam)*

### Bài T8/363

*Kí hiệu $a, b, c$; $h_a, h_b, h_c$ và $r_a, r_b, r_c$ là độ dài các cạnh, các đường cao và bán kính các đường tròn bàng tiếp của tam giác $ABC$. Chứng minh rằng*

$$\frac{a}{h_a + r_a} + \frac{b}{h_b + r_b} + \frac{c}{h_c + r_c} \ge \sqrt{3}. \tag{*}$$

**Lời giải** *(dựa theo Tăng Văn Bình, 10A1, THPT Phan Bội Châu, Nghệ An).* Từ $2S = ah_a = 2(p - a)r_a$, đặt $x = 2(p - a), y = 2(p - b), z = 2(p - c) > 0$ thì $2a = y + z, 2b = z + x, 2c = x + y$ và $S = \dfrac{1}{4}\sqrt{xyz(x + y + z)}$. Bất đẳng thức $(*)$ trở thành:

$$\sum_{\text{cyc}} \frac{x(y + z)^2}{2x + y + z} \ge \sqrt{3xyz(x + y + z)}. \tag{1}$$

Đặt $X = \dfrac{x(y + z)^2}{2x + y + z}$ và tương tự cho $Y, Z$. Vì $(X + Y + Z)^2 \ge 3(XY + YZ + ZX)$, ta chứng minh bất đẳng thức mạnh hơn:

$$XY + YZ + ZX \ge xyz(x + y + z). \tag{2}$$

Đổi biến $u = \dfrac{x}{x + y + z}$, $v = \dfrac{y}{x + y + z}$, $w = \dfrac{z}{x + y + z}$ ($u, v, w > 0$, $u + v + w = 1$). Khi đó (2) tương đương với:

$$F(u, v, w) = \sum_{\text{cyc}} \frac{(1 - u)^2(1 - v)^2}{(1 + u)(1 + v)w} \ge 1. \tag{4}$$

Áp dụng bất đẳng thức Cauchy–Bunyakovsky–Schwarz:

$$F(u, v, w) \ge \frac{\left(\sum (1 - u)(1 - v)\right)^2}{\sum (1 + u)(1 + v)w} = 1 + \frac{(uv + vw + wu)^2 - 3uvw}{2(uv + vw + wu) + 3uvw + 1}. \tag{5}$$

Lại có $(uv + vw + wu)^2 - 3uvw = (uv + vw + wu)^2 - uvw(u + v + w) = \dfrac{1}{2}\left[(uv - vw)^2 + (vw - wu)^2 + (wu - uv)^2\right] \ge 0$ (6). Từ (5) và (6) suy ra (4), do đó $(*)$ đúng. Đẳng thức xảy ra khi và chỉ khi $\triangle ABC$ đều. $\square$ *(Nhận xét: Nguyễn Đăng Phất)*

### Bài T9/363

*Giả sử tứ giác $ABCD$ có $AD = BC$, $AC$ và $BD$ cắt nhau ở $O$, phân giác các góc $\widehat{DAB}$ và $\widehat{CBA}$ cắt nhau ở $I$. Chứng minh rằng trung điểm của các đoạn thẳng $AB, CD$ và $OI$ cùng thuộc một đường thẳng.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/367/figures/fig-09-t9.svg' | relative_url }}" alt="Hình vẽ Bài T9/363">
</figure>

**Lời giải** *(của Nguyễn Huy Hoàng, 11A1, THPT chuyên Vĩnh Phúc).*

*Nhận xét:* Trong tứ giác $ABCD$, tập hợp các điểm đồng thời thuộc nửa mặt phẳng bờ $AD$ chứa $BC$, nửa mặt phẳng bờ $BC$ chứa $AD$ và cách đều hai đường thẳng $AD, BC$ cùng nằm trên một đường thẳng.

Dựng các hình bình hành $AOBE$ và $COFD$ *(trong bản in gốc viết tên theo giao điểm $E, F$ với $DB \parallel AE$, $AC \parallel BE$ và $CF \parallel OD$, $DF \parallel OC$)*. Khi đó $E, F, I$ cùng thuộc miền giao của hai nửa mặt phẳng nói trên (1).

Gọi $H, K$ là hình chiếu của $E$ lên $AD, BC$. Ta có:

$$S_{DAE} = S_{BAE} \text{ (vì } DB \parallel AE\text{)} = S_{BCE} \text{ (vì } AC \parallel BE\text{)} \implies \frac{1}{2}AD \cdot EH = \frac{1}{2}BC \cdot EK \implies EH = EK \text{ (vì } AD = BC\text{)}. \tag{2}$$

Tương tự $F$ cách đều $AD, BC$ (3), và theo tính chất hai đường phân giác $\widehat{DAB}, \widehat{CBA}$ thì $I$ cũng cách đều $AD, BC$ (4). Từ (1)–(4) suy ra $E, F, I$ thẳng hàng. Phép vị tự tâm $O$ tỉ số $\dfrac{1}{2}$ biến $E, F, I$ lần lượt thành trung điểm của $AB, CD, OI$, nên ba trung điểm này thẳng hàng. $\square$ *(Nhận xét: Nguyễn Minh Hà)*

### Bài T10/363

*Chứng minh rằng với mọi $a, b, c \ge 1$:*

$$\left(a - \frac{1}{b}\right)\left(b - \frac{1}{c}\right)\left(c - \frac{1}{a}\right) \ge \left(a - \frac{1}{a}\right)\left(b - \frac{1}{b}\right)\left(c - \frac{1}{c}\right). \tag{1}$$

**Lời giải.** Quy đồng mẫu dương $abc$, bất đẳng thức (1) tương đương với:

$$(ab - 1)(bc - 1)(ca - 1) \ge (a^2 - 1)(b^2 - 1)(c^2 - 1)$$

$$\iff 2(a^2b^2 + b^2c^2 + c^2a^2) - 2abc(a + b + c) \ge 2(a^2 + b^2 + c^2) - 2(ab + bc + ca)$$

$$\iff (ab - bc)^2 + (bc - ca)^2 + (ca - ab)^2 \ge (a - b)^2 + (b - c)^2 + (c - a)^2$$

$$\iff (a - c)^2(b^2 - 1) + (a - b)^2(c^2 - 1) + (b - c)^2(a^2 - 1) \ge 0. \tag{2}$$

Vì $a, b, c \ge 1$, bất đẳng thức (2) hiển nhiên đúng. Đẳng thức xảy ra khi và chỉ khi $a = b = c$ (hoặc hai trong ba số bằng $1$). $\square$ *(Nhận xét: Nguyễn Văn Mậu)*

### Bài T11/363

*Một dãy $a_1 a_2 \dots a_n$ với $a_i \in \{0; 1\}$ gọi là xâu nhị phân độ dài $n$. Hỏi có bao nhiêu xâu nhị phân độ dài $n$ ($n \ge 4$) chứa đúng hai lần xuất hiện của $01$?*

**Lời giải** *(theo Trịnh Ngọc Dương, 12A1, ĐHKHTN, ĐHQG Hà Nội).*

*Bổ đề:* Với $k, n \in \mathbb{N}$ ($k \le n$), số nghiệm nguyên dương của phương trình $x_1 + x_2 + \cdots + x_k = n$ là $C_{n-1}^{k-1}$ *(tương ứng song ánh với cách đặt $k - 1$ chữ số $0$ vào $n - 1$ khe giữa $n$ chữ số $1$)*.

Mỗi xâu nhị phân chứa đúng hai lần xuất hiện $01$ có một trong bốn dạng: $ABABA$, $ABABAB$, $BABA$, $BABAB$, trong đó $A$ là khối toàn chữ số $1$, $B$ là khối toàn chữ số $0$, mỗi khối dài ít nhất $1$. Áp dụng bổ đề cho số khối tương ứng ($5, 6, 4, 5$):

- Số xâu dạng $ABABA$: $C_{n-1}^4$;
- Số xâu dạng $ABABAB$: $C_{n-1}^5$;
- Số xâu dạng $BABA$: $C_{n-1}^3$;
- Số xâu dạng $BABAB$: $C_{n-1}^4$.

Tổng số xâu thỏa mãn là:

$$\left(C_{n-1}^3 + C_{n-1}^4\right) + \left(C_{n-1}^4 + C_{n-1}^5\right) = C_n^4 + C_n^5 = C_{n+1}^5. \quad \square$$

*(Nhận xét: Đặng Hùng Thắng)*

### Bài T12/363

*Cho hàm số $f: \mathbb{N}^* \to \mathbb{R}$ thỏa mãn $f(1) = \dfrac{2007}{6}$ và*

$$\frac{f(1)}{1} + \frac{f(2)}{2} + \cdots + \frac{f(n)}{n} = \frac{n + 1}{2}f(n) \quad (\forall n \in \mathbb{N}^*).$$

*Tìm $\displaystyle\lim_{n \to +\infty} (2008 + n)f(n)$.*

**Lời giải.** Với mọi $n \in \mathbb{N}^*$, viết đẳng thức cho $n + 1$ rồi trừ đi đẳng thức cho $n$:

$$\frac{n + 2}{2}f(n + 1) - \frac{f(n + 1)}{n + 1} = \frac{n + 1}{2}f(n) \implies \frac{n(n + 3)}{2(n + 1)}f(n + 1) = \frac{n + 1}{2}f(n) \implies f(n + 1) = \frac{(n + 1)^2}{n(n + 3)}f(n). \tag{1}$$

Lùi liên tiếp từ (1):

$$f(n) = \frac{n^2}{(n - 1)(n + 2)}f(n - 1) = \cdots = \frac{(n(n - 1) \cdots 2)^2}{(n - 1)!\,((n + 2)(n + 1) \cdots 4)}f(1) = \frac{6n}{(n + 1)(n + 2)} \cdot \frac{2007}{6} = \frac{2007n}{(n + 1)(n + 2)}.$$

Suy ra:

$$\lim_{n \to +\infty} (2008 + n)f(n) = \lim_{n \to +\infty} \frac{2007n(n + 2008)}{(n + 1)(n + 2)} = 2007. \quad \square$$

*(Nhận xét: Nguyễn Minh Đức)*

### Bài L1/363

*Một con lắc hình nón là một thanh đồng tính, tiết diện đều có chiều dài $l$ và khối lượng $m$, quay đều quanh một trục thẳng đứng với vận tốc góc $\omega$ (đầu trên gắn bản lề với trục quay). Tìm góc $\theta$ giữa thanh và phương thẳng đứng. Bỏ qua mọi ma sát.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/367/figures/fig-09-l1.svg' | relative_url }}" alt="Hình vẽ Bài L1/363 — Con lắc hình nón">
</figure>

**Lời giải.** Trong hệ quy chiếu quay với vận tốc góc $\omega$, xét phần tử thanh dài $\mathrm{d}x$ cách bản lề $O$ đoạn $x$, có khối lượng $\mathrm{d}m = \dfrac{m}{l}\,\mathrm{d}x$. Lực quán tính li tâm tác dụng lên phần tử là $\mathrm{d}F_{\text{qt}} = \omega^2 x \sin\theta\,\mathrm{d}m$. Momen của lực quán tính li tâm đối với trục ngang $\Delta$ qua $O$ là:

$$\mathrm{d}M_{\text{qt}} = x\cos\theta\,\mathrm{d}F_{\text{qt}} = \frac{m\omega^2 \sin\theta\cos\theta}{l}\,x^2\,\mathrm{d}x \implies M_{\text{qt}} = \int_{0}^{l} \mathrm{d}M_{\text{qt}} = \frac{m\omega^2 \sin\theta\cos\theta}{3}\,l^2.$$

Momen trọng lực đối với trục $\Delta$ là $M_P = \dfrac{mgl\sin\theta}{2}$. Để góc $\theta$ không đổi ($\sin\theta \ne 0$), ta cần $M_{\text{qt}} = M_P$:

$$\frac{m\omega^2 l^2 \sin\theta\cos\theta}{3} = \frac{mgl\sin\theta}{2} \implies \cos\theta = \frac{3g}{2\omega^2 l} \implies \theta = \arccos\frac{3g}{2\omega^2 l}. \quad \square$$

*(Nhận xét: Nguyễn Văn Thuận)*

### Bài L2/363

*Cho mạch điện như Hình 1. Nguồn có hiệu điện thế $U_0$, điện trở trong không đáng kể. Bốn phần tử phi tuyến giống nhau có quy luật $I = \alpha U^2$ ($\alpha > 0$). Tìm số chỉ ampe kế (coi điện trở ampe kế không đáng kể).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/367/figures/fig-09-l2-hinh1.svg' | relative_url }}" alt="Hình 1 — Bài L2/363">
  <figcaption>Hình 1</figcaption>
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/367/figures/fig-09-l2-hinh2.svg' | relative_url }}" alt="Hình 2 — Bài L2/363">
  <figcaption>Hình 2</figcaption>
</figure>

**Lời giải.** Kí hiệu dòng điện và nút $C, D, E$ như Hình 2. Hai phần tử nối tiếp ở nhánh ngoài cùng giống nhau nên $U_{CE} = \dfrac{U_{CD}}{2}$. Ta có:

$$I_1 = \alpha U_{CD}^2, \qquad I_2 = \alpha U_{CE}^2 = \alpha\left(\frac{U_{CD}}{2}\right)^2.$$

Mặt khác $I = I_1 + I_2$, suy ra:

$$\alpha(U_0 - U_{CD})^2 = \alpha U_{CD}^2 + \alpha\left(\frac{U_{CD}}{2}\right)^2 \implies U_{CD} = \frac{2U_0}{2 + \sqrt{5}}.$$

Vậy số chỉ ampe kế là:

$$I = \alpha(U_0 - U_{CD})^2 = \frac{5\alpha U_0^2}{9 + 4\sqrt{5}}. \quad \square$$

*(Nhận xét: Nguyễn Xuân Quang. Nhắn tin THTT: Đề nghị các bạn THPT ghi rõ tên lớp thay vì khóa học để Tòa soạn tiện thống kê Cuộc thi giải Toán và Vật lí hàng năm.)*
