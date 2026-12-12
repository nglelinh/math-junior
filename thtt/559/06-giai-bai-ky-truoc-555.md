---
layout: thtt_article
title: "Giải bài kỳ trước (Số 555)"
slug: "06-giai-bai-ky-truoc-555"
section: "Giải bài kỳ trước"
author: "Nhiều tác giả"
issue: 559
month: 1
year: 2024
magazine_pages: "23–31"
pages: "23–31"
lang: vi
permalink: /thtt/559/06-giai-bai-ky-truoc-555/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/559/photos/sec-giai-bai.webp' | relative_url }}" alt="Chuyên mục Giải bài kỳ trước">
</figure>

## Bài T1/555

*Tìm số có bốn chữ số $\overline{abcd}$ biết $a + b + c + d = 7$, $\overline{cd} - \overline{ab} = 3$ và $7 \cdot \overline{abcd}$ là một số chính phương.*

**Lời giải.** Đặt $n = \overline{abcd}$. Từ $\overline{cd} - \overline{ab} = 3$ có:
$$10c + d - 10a - b = 3 \quad \text{hay} \quad 10(c - a) = b - d + 3.$$
Do $b < 10$ nên chỉ có thể $b - d + 3 = 10$ hoặc $b - d + 3 = 0$.
- Nếu $b - d + 3 = 10$ hay là $b = d + 7$, mà $a \ge 1$ thì từ $7 = a + b + c + d$ có $7 \ge 1 + 7 + 2d + c$, điều này không xảy ra vì $c \ge 0$ và $d \ge 0$.
- Vậy chỉ có thể là $b - d + 3 = 0$, hay là $b + 3 = d$ và $c = a$.

Từ $7 = a + b + c + d$ có $7 = 3 + 2b + a + c$ hay là $4 = 2b + 2a$. Từ $\overline{cd} - \overline{ab} = 3$ thì $c = a \ge 1$, lúc đó $4 \ge 2b + 2$, hay là $2 \ge 2b$, suy ra $b = 0$ hoặc $b = 1$.
- Nếu $b = 1$ thì từ $4 = 2b + 2a$ có $2 = 2a$ nên chỉ có thể $a = c = 1$, tức là $n = 1114$. Để $7 \cdot \overline{abcd} = 7n$ là một số chính phương thì $n = 1114$ phải chia hết cho $7$, nhưng điều này không xảy ra nên $n = 1114$ không thỏa mãn đề bài.
- Nếu $b = 0$ thì $d = 3$. Từ $4 = 2b + 2a$ có $a = c = 2$, tức là $n = 2023$.

Xét $7 \cdot \overline{abcd} = 7n = 7 \cdot 2023 = 7^2 \cdot 289 = 7^2 \cdot 17^2 = 119^2$ là một số chính phương, thỏa mãn đề bài. Vậy $n = 2023$ là số cần tìm.

*Nhận xét (Nguyễn Việt Hải):* Một vài bạn đưa ra khẳng định về các chữ số nhưng không lập luận chi tiết. Các bạn gửi lời giải đúng tiêu biểu đến từ Vĩnh Phúc, Nghệ An và TP. Graz (Áo).

## Bài T2/555

*Cho tam giác $ABC$ có $\widehat{BAC} = 125^\circ$, $\widehat{ABC} = 25^\circ$. Lấy điểm $D$ sao cho $A$ và $D$ nằm về hai phía của đường thẳng $BC$, ngoài ra $\widehat{BAD} = 40^\circ$, $\widehat{CBD} = 75^\circ$. Tính số đo của góc $\widehat{ADC}$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/559/figures/fig-06-1.svg' | relative_url }}" alt="Hình vẽ giải bài T2/555">
</figure>

Ta có: $\widehat{ADB} = 180^\circ - \widehat{DBA} - \widehat{BAD} = 180^\circ - (40^\circ + 25^\circ + 75^\circ) = 40^\circ$.
Vậy tam giác $ABD$ cân tại $B$. Lấy $I$ đối xứng với $A$ qua $BC$, có $\widehat{ABI} = 2\widehat{ABC} = 50^\circ$ và $BA = BI$.
Ta có: $\widehat{IBD} = \widehat{ABD} - \widehat{ABI} = (\widehat{ABC} + \widehat{CBD}) - \widehat{ABI} = (25^\circ + 75^\circ) - 50^\circ = 50^\circ$.
Suy ra $\triangle ABI = \triangle DBI$ (c.g.c). Từ đó ta có $IA = ID$ $(*)$.

Mặt khác $\widehat{ACB} = 180^\circ - \widehat{BAC} - \widehat{ABC} = 30^\circ$, cho nên $IAC$ là tam giác đều, do đó $IA = IC = AC$.
Do $(*)$ nên ta có $IA = ID = IC$. Lấy $D'$ đối xứng với $D$ qua $I$. Do góc ngoài tại đỉnh tam giác cân gấp đôi các góc trong còn lại nên ta có:
$$\widehat{ADD'} = \frac{1}{2}\widehat{AID'}, \qquad \widehat{CDD'} = \frac{1}{2}\widehat{CID'}.$$
Suy ra: $\widehat{ADC} = \dfrac{1}{2}\widehat{AIC} = 30^\circ$.

*Nhận xét (Vũ Đình Hòa):* Các bạn gửi bài từ Nghệ An, Hà Nội, Nam Định, Thanh Hóa đều có đáp số đúng.

## Bài T3/555

*Chứng minh rằng tồn tại vô số số tự nhiên $n$ thỏa mãn $2024^n + 2 \vdots n$.*

**Nhận xét (Tạ Duy Phượng).** Do sơ suất, nên khi chọn bài chúng tôi đã không phát hiện ra một "lỗ hổng" trong chứng minh của tác giả. Không có bạn nào giải được bài toán này. Và đây vẫn còn là bài toán mở chờ lời giải của bạn đọc: *Tồn tại hay không vô số số tự nhiên $n$ thỏa mãn $(2024^n + 2) \vdots n$?*

Tuy nhiên sử dụng định lý Fermat bé, một số bạn có nhận xét sau: *Tồn tại vô số số tự nhiên $n$ để $2024^{n-1} - 1$ chia hết cho $n$.* Thật vậy, với $p$ là số nguyên tố, với mọi $a \in \mathbb{N}^*,\ (a, p) = 1$, theo định lý Fermat bé ta có $a^{p-1} \equiv 1 \pmod p$, hay $(a^{p-1} - 1) \vdots p$. Do tồn tại vô số các số nguyên tố $p$ nguyên tố cùng nhau với $2024 = 2^3 \cdot 11 \cdot 23$ nên chọn $n = p$ thì ta được nhận xét trên.

## Bài T4/555

*Cho $BC$ là dây cung cố định của đường tròn $(O; R)$ ($BC \ne 2R$). $A$ là điểm chuyển động trên cung lớn $BC$ sao cho tam giác $ABC$ nhọn. $H$ là trực tâm tam giác $ABC$. Đường thẳng qua $H$ vuông góc với tia phân giác góc $\widehat{BAC}$ cắt $AB, AC$ lần lượt tại $D, E$. Gọi $I$ là tâm đường tròn ngoại tiếp tam giác $ADE$, $K$ là trung điểm $AH$. Chứng minh $KI$ luôn đi qua một điểm cố định.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/559/figures/fig-06-2.svg' | relative_url }}" alt="Hình vẽ giải bài T4/555">
</figure>

Kẻ đường cao $BN, CM$ của tam giác $ABC$. Gọi $F$ là giao điểm thứ hai của đường tròn $(K)$ đường kính $AH$ với đường tròn $(O)$.
Ta có: $\widehat{FMB} = \widehat{FNC}$ và $\widehat{FBM} = \widehat{FCN}$, suy ra $\triangle FMB \sim \triangle FNC$ (g.g), dẫn đến:
$$\frac{FM}{FN} = \frac{MB}{NC} \quad (1).$$
Lại có $\triangle ADE$ cân tại $A$, do đó ta có các cặp tam giác đồng dạng: $\triangle MHD \sim \triangle NHE$ (g.g); $\triangle MHB \sim \triangle NHC$ (g.g). Từ đó:
$$\frac{MD}{NE} = \frac{MH}{NH} = \frac{MB}{NC} \quad (2).$$
Từ $(1), (2)$, ta có $\widehat{FMD} = \widehat{FNE}$ và $\dfrac{MF}{NF} = \dfrac{MD}{NE}$, nên $\triangle MDF \sim \triangle NEF$.
Suy ra $\widehat{FDA} = \widehat{FEA}$, do đó tứ giác $AFDE$ nội tiếp.
Theo tính chất đường nối tâm – dây cung chung của hai đường tròn ta có: $OI \perp AF$ và $OK \perp AF$.
Từ đó suy ra $O, K, I$ thẳng hàng. Do đó $KI$ luôn đi qua điểm $O$ cố định.

*Nhận xét (Nguyễn Thanh Hồng):* Các bạn có lời giải tốt: Nguyễn Bảo Khánh (Thanh Hóa), Trịnh Bá Hiếu (Nghệ An).

## Bài T5/555

*Cho $x, y$ là các số thực thỏa mãn*
$$\begin{cases} x + y = 2 \\ x^2 + y^2 \le 10 \end{cases}$$
*Tìm giá trị lớn nhất và giá trị nhỏ nhất của biểu thức $P = x^3(x - 1) + y^3(y - 1)$.*

**Lời giải.** Đặt $S = x^2 + y^2$. Ta có:
$$2S = 2(x^2 + y^2) \ge (x + y)^2 = 4 \Rightarrow 2 \le S \le 10; \qquad 2xy = (x + y)^2 - (x^2 + y^2) = 4 - S \Rightarrow xy = \frac{4 - S}{2}.$$
Do đó:
$$x^3 + y^3 = (x + y)(x^2 + y^2 - xy) = 2\left(S - \frac{4 - S}{2}\right) = 3S - 4;$$
$$x^4 + y^4 = (x^2 + y^2)^2 - 2x^2y^2 = S^2 - 2\left(\frac{4 - S}{2}\right)^2 = \frac{S^2 + 8S - 16}{2}.$$
Ta được:
$$P = x^4 + y^4 - (x^3 + y^3) = \frac{S^2 + 8S - 16}{2} - (3S - 4) = \frac{S^2 + 2S - 8}{2}.$$
Vì $2 \le S \le 10$ nên $8 \le S^2 + 2S \le 120 \Rightarrow 0 \le P \le 56$.
- Vậy $\max P = 56$, giá trị đó đạt được khi $S = 10 \Rightarrow xy = -3$, tức $(x; y) = (-1; 3)$ hoặc $(3; -1)$.
- $\min P = 0$ khi $S = 2 \Rightarrow xy = 1$, tức $x = y = 1$.

*Nhận xét (Nguyễn Anh Dũng):* Có thể giải bằng cách đặt $t = xy$ (chứng minh $-3 \le t \le 1$, $P = 2t^2 - 10t + 8 = 2(1 - t)(4 - t)$) hoặc thế $y = 2 - x$ với $-1 \le x \le 3$. Nhiều bạn từ Phú Thọ, Nghệ An, Thanh Hóa, Hưng Yên, TP. Hồ Chí Minh có bài giải tốt.

## Bài T6/555

*Tìm tất cả các cặp số tự nhiên $(m; n)$ để phương trình*
$$x^4 - mnx^3 + (m^2 + m + n + 1)x^2 - (m^3n + mn)x + m^3 + m^2n + m + n = 0 \quad (*)$$
*có nghiệm nguyên.*

**Lời giải.** Biến đổi phương trình $(*)$ về dạng:
$$x^2(x^2 - mnx + m + n) + m^2(x^2 - mnx + m + n) + (x^2 - mnx + m + n) = 0$$
$$\Leftrightarrow (x^2 - mnx + m + n)(x^2 + m^2 + 1) = 0 \quad (1).$$
Do $x^2 + m^2 + 1 > 0$ nên từ $(1)$ dẫn đến: $x^2 - mnx + m + n = 0$ $(2)$.
Phương trình $(*)$ có nghiệm nguyên khi và chỉ khi phương trình $(2)$ có nghiệm nguyên, gọi hai nghiệm nguyên của $(2)$ là $x_1, x_2$ ($x_1 \ge x_2$). Theo định lí Viète, ta có $x_1 + x_2 = mn$ và $x_1x_2 = m + n$. Suy ra:
$$x_1 + x_2 - x_1x_2 = mn - m - n \Leftrightarrow (x_1 - 1)(x_2 - 1) + (m - 1)(n - 1) = 2 \quad (3).$$
Do $m, n \in \mathbb{N}$ nên $x_1 + x_2 \in \mathbb{N}$ và $x_1x_2 \in \mathbb{N}$, vì vậy $x_1, x_2 \in \mathbb{N}$.
- Nếu $mn = 0 \Leftrightarrow m = 0$ hoặc $n = 0$ thì $(2)$ trở thành $x^2 = -n$ hoặc $x^2 = -m$. Để phương trình có nghiệm nguyên thì $n = 0$ hoặc $m = 0$, khi đó $x_1 = x_2 = 0 \Rightarrow m = n = 0$.
- Nếu $mn \ge 1$ thì $m \ge 1,\ n \ge 1$, do đó $x_1 + x_2 \ge 1$ và $x_1x_2 \ge 2 \Rightarrow x_1 \ge 1,\ x_2 \ge 1$. Vì vậy $(x_1 - 1)(x_2 - 1)$ và $(m - 1)(n - 1)$ là các số tự nhiên. Kết hợp với $(3)$ có $3$ trường hợp:
  - a) $(m - 1)(n - 1) = 0$ và $(x_1 - 1)(x_2 - 1) = 2 \Rightarrow x_1 = 3,\ x_2 = 2 \Rightarrow mn = 5,\ m + n = 6 \Rightarrow (m; n) \in \{(1; 5), (5; 1)\}$.
  - b) $(m - 1)(n - 1) = 2$ và $(x_1 - 1)(x_2 - 1) = 0 \Rightarrow (m; n) \in \{(3; 2), (2; 3)\}$ (khi đó $x_1 = 5,\ x_2 = 1$).
  - c) $(m - 1)(n - 1) = 1$ và $(x_1 - 1)(x_2 - 1) = 1 \Rightarrow m = n = 2$ (khi đó $x_1 = x_2 = 2$).

Vậy có $6$ cặp số tự nhiên $(m; n)$ thỏa mãn điều kiện bài toán là: $(0; 0),\ (1; 5),\ (5; 1),\ (2; 2),\ (2; 3),\ (3; 2)$.

*Nhận xét (Phạm Thị Bạch Ngọc):* Tuyên dương các bạn có lời giải chặt chẽ từ Thanh Hóa, Gia Lai, Quảng Bình.

## Bài T7/555

*Cho tập $X = \{1, 2, 3, \dots, n\}$ gồm $n$ số nguyên dương đầu tiên.*
- a) *Với $n = 10$, hãy chỉ ra $10$ tập con của $X$, mỗi tập có đúng $3$ phần tử và $2$ tập bất kỳ trong $10$ tập này có chung nhau không quá $1$ phần tử.*
- b) *Với $n = 15$, chứng minh rằng tồn tại ít nhất $333$ tập con của $X$, mỗi tập có đúng $6$ phần tử và $2$ tập bất kỳ trong đó có không quá $4$ phần tử chung.*

**Lời giải.**
a) Ví dụ về $10$ tập hợp thỏa mãn điều kiện đề bài là:
$$A_1 = \{1, 2, 3\},\ A_2 = \{1, 4, 5\},\ A_3 = \{1, 6, 7\},\ A_4 = \{1, 9, 8\},\ A_5 = \{5, 7, 9\},$$
$$A_6 = \{2, 4, 10\},\ A_7 = \{2, 6, 9\},\ A_8 = \{2, 5, 8\},\ A_9 = \{3, 4, 9\},\ A_{10} = \{3, 10, 5\}.$$

b) Có tất cả là $C_{15}^6 = 5005$ tập con $6$ phần tử của $X$. Ta chia $5005$ tập con này thành $15$ nhóm, nhóm thứ $i$, kí hiệu là $N_i$, gồm các tập con mà khi chia tổng phần tử của mỗi tập con cho $15$ được số dư là $i$ với $i = 0, 1, 2, \dots, 14$.
Kí hiệu $|N_i|$ là số tập con trong nhóm $N_i$ và ta có $\sum_{i=0}^{14} |N_i| = 5005$. Ta chứng minh với hai tập hợp bất kỳ $Y, Z$ cùng thuộc một nhóm $N_i$ thì $|Y \cap Z| \le 4$. Thật vậy, rõ ràng $|Y \cap Z| \ne 6$ nên ta chỉ cần xét $|Y \cap Z| = 5$, tức là $Y, Z$ chung nhau đúng $5$ phần tử. Gọi hai phần tử tương ứng còn lại của $Y, Z$ là $y, z\ (y \ne z)$. Theo định nghĩa của nhóm $N_i$ thì $y \equiv z \pmod{15}$, tức là $y - z$ chia hết cho $15$. Mà $0 \le |y - z| < 15$ nên phải có $y = z$, mâu thuẫn.

Vì $\sum_{i=0}^{14} |N_i| = 5005$ nên tồn tại $i\ (0 \le i \le 14)$ sao cho $|N_i| \ge \left\lceil\dfrac{5005}{15}\right\rceil > 333$. Từ đây suy ra tồn tại ít nhất $333$ tập con của $X$ mà hai tập con bất kỳ có không quá $4$ phần tử chung.

*Nhận xét (Nguyễn Tiến Lâm):* Các bạn có lời giải tốt đến từ Trường THPT chuyên Võ Nguyên Giáp, Quảng Bình.

## Bài T8/555

*Cho đường tròn $(I)$ tiếp xúc trong với đường tròn $(O)$ tại $T$. Dây cung $AB$ của $(O)$ tiếp xúc với $(I)$ tại $E$. $TA$ cắt $(I)$ tại điểm $N$ khác $T$ và $TB$ cắt $(I)$ tại điểm $M$ khác $T$. Biết $AM$ cắt $BN$ tại $J$. Chứng minh rằng $TE$ là phân giác của góc $\widehat{ATB}$ và $EI$ là phân giác của góc $\widehat{TEJ}$.*

**Lời giải** *(Theo bạn Lê Thành Đạt, 11 Toán 1, THPT chuyên Lê Quý Đôn, TP. Vũng Tàu, Bà Rịa – Vũng Tàu)*.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/559/figures/fig-06-3.svg' | relative_url }}" alt="Hình vẽ giải bài T8/555">
</figure>

Gọi $X$ là giao điểm thứ hai của $TE$ với $(O)$, $d$ là tiếp tuyến tại $X$ của $(O)$. $TJ$ cắt $MN, AB$ theo thứ tự tại $H, G$.
- Do $(I)$ tiếp xúc trong với đường tròn $(O)$ tại điểm $T$, nên tồn tại phép vị tự tâm $T$ biến đường tròn $(I)$ thành đường tròn $(O)$. Kí hiệu phép biến hình đó là $f_T$. Ta có $f_T: N \mapsto A,\ M \mapsto B,\ E \mapsto X$, suy ra $f_T: MN \mapsto AB$ và đường $AB \mapsto d$, suy ra $MN \parallel AB \parallel d$.
  Ta có $OX \perp d \Rightarrow OX \perp AB \Rightarrow X$ là điểm chính giữa cung $\wideparen{AB}$ không chứa $T$ của đường tròn $(O) \Rightarrow TE$ là phân giác của góc $\widehat{ATB}$.
- Xét hình thang $ABMN$. Áp dụng bổ đề hình thang ta thu được $H, G$ lần lượt là trung điểm các đoạn thẳng $MN, AB$. Từ đó suy ra ba điểm $I, H, E$ thẳng hàng.
  Xét tứ giác toàn phần $TMJN.BA$ với ba đường chéo $TJ, MN, AB$ ta có hàng điểm điều hòa cơ bản sau:
  $$(GH; JT) = -1 \Rightarrow E(TJ; IB) = (TJ; HG) = -1.$$
  Suy ra $(EG, EI, EJ, ET) = -1$. Mà $EI \perp EB$, nên theo tính chất của chùm điều hòa ta thấy $EI$ là phân giác của góc $\widehat{TEJ}$ (đpcm).

*Nhận xét (Hồ Quang Vinh):* Tất cả các bài gửi về Tòa soạn đều sử dụng tính chất hàng điểm điều hòa, chùm điều hòa và Bổ đề hình thang. Nhiều bạn từ Quảng Ninh, Thanh Hóa, Nghệ An, Hà Tĩnh, Quảng Bình, Thừa Thiên Huế, Bà Rịa – Vũng Tàu, Đà Nẵng, Kiên Giang, Vĩnh Long có lời giải tốt.

## Bài T9/555

*Xét các số dương $a, b, c$ thỏa mãn điều kiện $\dfrac{1}{1 + a + b} + \dfrac{1}{1 + b + c} + \dfrac{1}{1 + c + a} = 1$. Chứng minh rằng $\dfrac{a}{b} + \dfrac{b}{c} + \dfrac{c}{a} \ge a + b + c$.*

**Lời giải.**

*Cách 1.* Ta có:
$$\frac{1}{1 + a + b} + \frac{1}{1 + b + c} + \frac{1}{1 + c + a} = 1 \Leftrightarrow 2 = \frac{a + b}{1 + a + b} + \frac{b + c}{1 + b + c} + \frac{c + a}{1 + c + a}.$$
Do $a, b, c$ dương và theo BĐT Schwarz ta có:
$$2 = \frac{(a + b)^2}{a + b + (a + b)^2} + \frac{(b + c)^2}{b + c + (b + c)^2} + \frac{(c + a)^2}{c + a + (c + a)^2} \ge \frac{4(a + b + c)^2}{2(a + b + c) + 2(a^2 + b^2 + c^2) + 2(ab + bc + ca)}$$
$$\Leftrightarrow a + b + c \ge ab + bc + ca \quad (1).$$
Đến đây, lại áp dụng BĐT Schwarz ta có:
$$\frac{a}{b} + \frac{b}{c} + \frac{c}{a} = \frac{a^2}{ab} + \frac{b^2}{bc} + \frac{c^2}{ca} \ge \frac{(a + b + c)^2}{ab + bc + ca} \ge \frac{(a + b + c)^2}{a + b + c} = a + b + c.$$
Dấu đẳng thức xảy ra khi $a = b = c = 1$.

*Cách 2.* Theo BĐT Bunyakovsky ta có:
$$(ab + bc + ca)^2 = (1 \cdot ab + \sqrt{b} \cdot \sqrt{b}c + \sqrt{c} \cdot \sqrt{c}a)^2 \le (1 + b + c)(a^2b^2 + bc^2 + ca^2) \Leftrightarrow \frac{1}{1 + b + c} \le \frac{a^2b^2 + bc^2 + ca^2}{(ab + bc + ca)^2}.$$
Tương tự: $\dfrac{1}{1 + c + a} \le \dfrac{b^2c^2 + ca^2 + ab^2}{(ab + bc + ca)^2}$ và $\dfrac{1}{1 + a + b} \le \dfrac{c^2a^2 + ab^2 + bc^2}{(ab + bc + ca)^2}$. Cộng các BĐT trên ta được:
$$1 \le \frac{a^2b^2 + b^2c^2 + c^2a^2 + 2(ab^2 + bc^2 + ca^2)}{(ab + bc + ca)^2} \Leftrightarrow ab^2c + abc^2 + a^2bc \le ab^2 + bc^2 + ca^2 \Leftrightarrow \frac{a}{b} + \frac{b}{c} + \frac{c}{a} \ge a + b + c\ (\text{đpcm}).$$

*Nhận xét (Trần Hữu Nam):* Có thể chứng minh $(1)$ trực tiếp bằng Bunyakovsky: $(1 + a + b)(c^2 + a + b) \ge (a + b + c)^2$. Rất nhiều bạn trên cả nước có lời giải tốt.

## Bài T10/555

*Cho hai dãy số $(x_n)$ và $(y_n)$ thỏa mãn $x_0, y_0 \in \mathbb{R}$ và với mọi $n \in \mathbb{N}$,*
$$\begin{cases} 2\sqrt{2}x_{n+1} = (\sqrt{3} + 1)x_n - (\sqrt{3} - 1)y_n \\ 2\sqrt{2}y_{n+1} = (\sqrt{3} - 1)x_n + (\sqrt{3} + 1)y_n \end{cases} \quad (1).$$
*Chứng minh rằng tồn tại $T \in \mathbb{N}^*$ sao cho $x_{n+T} = x_n,\ y_{n+T} = y_n$ với mọi $n \in \mathbb{N}$.*

**Lời giải** *(Theo đa số các bạn)*. Nhận xét rằng từ đẳng thức $\dfrac{\sqrt{3} }{2} = \cos\dfrac{\pi}{6} = 2\cos^2\dfrac{\pi}{12} - 1 = 1 - 2\sin^2\dfrac{\pi}{12}$ ta có $\cos\dfrac{\pi}{12} = \dfrac{\sqrt{3} + 1}{2\sqrt{2} },\ \sin\dfrac{\pi}{12} = \dfrac{\sqrt{3} - 1}{2\sqrt{2} }$. Ta viết $(1)$ dưới dạng:
$$\begin{cases} x_{n+1} = \cos\dfrac{\pi}{12}x_n - \sin\dfrac{\pi}{12}y_n \\ y_{n+1} = \sin\dfrac{\pi}{12}x_n + \cos\dfrac{\pi}{12}y_n \end{cases} \quad (2).$$
Tiếp theo, ta chứng minh bằng phương pháp quy nạp công thức sau:
$$\begin{cases} x_{n+1} = \cos\dfrac{(n + 1)\pi}{12}x_0 - \sin\dfrac{(n + 1)\pi}{12}y_0 \\ y_{n+1} = \sin\dfrac{(n + 1)\pi}{12}x_0 + \cos\dfrac{(n + 1)\pi}{12}y_0 \end{cases},\quad n \in \mathbb{N} \quad (3).$$
Khi $n = 0$ thì $(3)$ hiển nhiên đúng. Giả sử $(3)$ đúng khi $n = k \in \mathbb{N}$. Khi đó:
$$\begin{aligned}
x_{k+2} &= \cos\frac{\pi}{12}\left(\cos\frac{(k + 1)\pi}{12}x_0 - \sin\frac{(k + 1)\pi}{12}y_0\right) - \sin\frac{\pi}{12}\left(\sin\frac{(k + 1)\pi}{12}x_0 + \cos\frac{(k + 1)\pi}{12}y_0\right) \\
&= \cos\frac{(k + 2)\pi}{12}x_0 - \sin\frac{(k + 2)\pi}{12}y_0.
\end{aligned}$$
Tương tự: $y_{k+2} = \sin\dfrac{(k + 2)\pi}{12}x_0 + \cos\dfrac{(k + 2)\pi}{12}y_0$. Vậy $(3)$ được chứng minh. Từ $(3)$ ta chỉ cần chọn $T = 24$ thì hiển nhiên $x_{n+24} = x_n$ và $y_{n+24} = y_n$ với mọi $n \in \mathbb{N}$.

*Nhận xét (Nguyễn Văn Mậu):* Đây là dạng toán về dãy số tuần hoàn giải bằng phương pháp biến đổi lượng giác. Các bạn có lời giải đúng đến từ Kiên Giang và Quảng Bình.

## Bài T11/555

*Tìm số thực $a$ nhỏ nhất để $f_n(x) = \dfrac{1}{n + 3}x^{n+3} + \dfrac{2}{n + 2}x^{n+2} + \dfrac{1}{n + 1}x^{n+1} - x + 2024$ đồng biến trên $[a; +\infty)$ với mọi số nguyên dương $n$.*

**Lời giải** *(Dựa trên lời giải của bạn Phạm Thị Mỹ Hạnh, 12T2, THPT chuyên Võ Nguyên Giáp, Quảng Bình)*.
Giả sử $a$ là số thực thỏa mãn điều kiện bài toán. Suy ra $f_n'(x) = x^{n+2} + 2x^{n+1} + x^n - 1 \ge 0,\ \forall x \in (a; +\infty),\ n \in \mathbb{N}^*$.
Vậy với mọi $n \in \mathbb{N}^*$ thì:
$$\lim_{x \to a^+} (x^{n+2} + 2x^{n+1} + x^n - 1) = a^{n+2} + 2a^{n+1} + a^n - 1 \ge 0 \quad (1).$$
- Nếu $a \le 0$ thì $\forall n \in \mathbb{N}^*,\ a^n(a + 1)^2 - 1 \ge 0$. Lấy $n = 1$ ta có $a(a + 1)^2 \le 0 \Rightarrow -1 \ge a(a + 1)^2 - 1 \ge 0$, mâu thuẫn.
- Nếu $0 < a < 1$ thì từ $(1)$ cho $n \to \infty$ ta có $\lim(a^{n+2} + 2a^{n+1} + a^n - 1) = -1 \ge 0$, mâu thuẫn.

Thành thử $a \ge 1$. Với $\forall x \in (1, +\infty)$ ta có $f_n'(x) = x^{n+2} + 2x^{n+1} + x^n - 1 \ge 3 > 0$, do đó $f_n(x)$ đồng biến trên $[1, +\infty)$ với mọi số nguyên dương $n$. Vậy $a = 1$ là giá trị nhỏ nhất thỏa mãn điều kiện bài toán.

*Nhận xét (Đặng Hùng Thắng):* Các bạn có lời giải tốt đến từ Quảng Bình, Phú Yên, Đà Nẵng.

## Bài T12/555

*Cho tam giác $ABC$ nhọn, không cân nội tiếp đường tròn $(O)$, có $AD$ là đường phân giác góc $\widehat{BAC}$. Điểm $I$ thuộc $AD$ sao cho $BI$ cắt $AC$ tại $E$, $CI$ cắt $AB$ tại $F$ và $IE = IF$. Gọi $J$ là tâm đường tròn ngoại tiếp tam giác $AEF$ và $N$ là giao điểm của $AI$ và $EF$. Gọi $G$ là giao điểm của $EF$ với tiếp tuyến tại $A$ của đường tròn $(O)$; gọi $L$ là giao điểm thứ hai của hai đường tròn $(O)$ và $(J)$. Chứng minh $GL$ đi qua điểm chính giữa cung $\wideparen{EAF}$.*

**Lời giải.** Ta cần có một bổ đề: *Cho tam giác $ABC$ không cân tại $A$ và điểm $M$ thuộc phân giác góc $\widehat{BAC}$ sao cho $MB = MC$. Khi đó tứ giác $ABMC$ nội tiếp.* (Phép chứng minh bổ đề trên rất đơn giản, không trình bày tại đây.)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/559/figures/fig-06-4.svg' | relative_url }}" alt="Hình vẽ giải bài T12/555">
</figure>

Trở lại giải bài toán T12/555. Vì tam giác $ABC$ không cân tại $A$ nên tam giác $AEF$ không cân tại $A$. Do đó, theo bổ đề, tứ giác $AEIF$ nội tiếp $(1)$.
Từ đó, chú ý rằng $GA$ tiếp xúc với $(O)$; theo định lí sin; chú ý rằng $AD, BE, CF$ đồng quy; theo định lí Ceva; chú ý rằng $\widehat{DAB} = \widehat{DAC}$; các tam giác $BFL, CEL$ đồng dạng, suy ra:
$$\frac{GE}{GF} = \frac{S_{AGE} }{S_{AGF} } = \frac{AG \cdot AE\sin\widehat{GAE} }{AG \cdot AF\sin\widehat{GAF} } = \frac{AE}{AF} \cdot \frac{\sin\widehat{ABC} }{\sin\widehat{ACB} } = \frac{AE}{AF} \cdot \frac{AC}{AB} = \frac{AE}{CE} \cdot \frac{CD}{BD} \cdot \frac{BF}{AF} \cdot \frac{AC}{AB} \cdot \frac{BD}{CD} \cdot \frac{CE}{BF} = 1 \cdot \frac{DC}{DB} \cdot \frac{BD}{CD} \cdot \frac{CE}{BF} = \frac{CE}{BF} = \frac{LE}{LF}.$$
Điều đó có nghĩa rằng $LG$ là phân giác ngoài của tam giác $LEF$. Vậy $LG$ đi qua điểm chính giữa của cung $\wideparen{EAF}$.

*Nhận xét (Nguyễn Minh Hà):* Bài toán này không khó, nhưng chỉ có $5$ bạn tham gia giải (từ Quảng Bình, Đà Nẵng, Phú Yên, Bà Rịa – Vũng Tàu).

## Bài L1/555

*Một con lắc đơn có chiều dài dây treo $l = 20\text{ cm}$, được treo tại một điểm cố định. Kéo con lắc khỏi phương thẳng đứng một góc bằng $0{,}1\text{ rad}$ về phía bên phải rồi truyền cho nó một vận tốc $14\text{ cm/s}$ theo phương vuông góc với dây về phía vị trí cân bằng. Coi con lắc dao động điều hoà, viết phương trình dao động đối với li độ dài của con lắc. Chọn gốc tọa độ tại vị trí cân bằng, chiều dương hướng từ vị trí cân bằng sang phía bên phải, gốc thời gian là lúc con lắc đi qua vị trí cân bằng lần thứ nhất. Cho gia tốc trọng trường $g = 9{,}8\text{ m/s}^2$.*

**Lời giải.** Phương trình dao động tổng quát của con lắc đơn: $s = S_0\cos(\omega t + \varphi)$.
Tần số góc: $\omega = \sqrt{\dfrac{g}{l} } = \sqrt{\dfrac{9{,}8}{0{,}2} } = 7\text{ rad/s}$.
Áp dụng định luật bảo toàn cơ năng:
$$W = W_{\text{đ}} + W_{\text{t}} \Leftrightarrow \frac{m\omega^2 s_0^2}{2} = \frac{m\omega^2 s^2}{2} + \frac{mv^2}{2} \Leftrightarrow s_0^2 = s^2 + \frac{v^2}{\omega^2}.$$
Với $s = \alpha l = 2\text{ cm},\ v = 14\text{ cm/s} \Rightarrow s_0 = 2\sqrt{2}\text{ cm}$.
Tại thời điểm $t = 0$ thì con lắc qua vị trí cân bằng lần thứ nhất nên $s = 0,\ v < 0$:
$$\begin{cases} s = s_0\cos\varphi = 0 \\ v = -\omega s_0\sin\varphi < 0 \end{cases} \Leftrightarrow \begin{cases} \cos\varphi = 0 \\ \sin\varphi > 0 \end{cases} \Rightarrow \varphi = \frac{\pi}{2}.$$
Vậy phương trình dao động của con lắc là: $s = 2\sqrt{2}\cos\left(7t + \dfrac{\pi}{2}\right)\ (\text{cm})$.

*Nhận xét (Đinh Thị Thái Quỳnh):* Chúc mừng các bạn có lời giải đúng từ Đồng Tháp, Thừa Thiên Huế, Bình Định, Quảng Bình, Đồng Nai.

## Bài L2/555

*Hiệu suất truyền tải điện năng một công suất $\mathcal{P}$ từ máy phát điện đến nơi tiêu thụ là $35\%$. Nếu sử dụng máy biến áp lí tưởng có tỉ số giữa cuộn thứ cấp và cuộn sơ cấp là $\dfrac{N_2}{N_1} = 5$ để tăng điện áp truyền tải thì hiệu suất truyền tải sau khi sử dụng máy biến áp này là bao nhiêu?*

**Lời giải.** Theo bài ra ta có: $\dfrac{U_2}{U_1} = \dfrac{N_2}{N_1} = 5$ $(1)$.
Mặt khác:
$$1 - H_1 = \frac{\mathcal{P} \cdot R}{U_1^2 \cos^2\varphi} \quad (2); \qquad 1 - H_2 = \frac{\mathcal{P} \cdot R}{U_2^2 \cos^2\varphi} \quad (3).$$
Từ $(2)$ và $(3)$ suy ra: $\dfrac{1 - H_1}{1 - H_2} = \left(\dfrac{U_2}{U_1}\right)^2$ $(4)$.
Thay $H_1 = 0{,}35$ vào $(4)$ và kết hợp với $(1)$ ta tìm được $H_2 = 0{,}974$.
Vậy hiệu suất truyền tải sau khi sử dụng máy biến áp là $97{,}4\%$.

*Nhận xét (Nguyễn Xuân Quang):* Chúc mừng các bạn có lời giải đúng từ Đồng Tháp, Thừa Thiên Huế, Bình Định, Quảng Bình, Tiền Giang.
