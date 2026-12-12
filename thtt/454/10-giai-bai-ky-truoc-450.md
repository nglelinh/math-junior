---
layout: thtt_article
title: "Giải bài kì trước (Các bài của Số 450)"
slug: "10-giai-bai-ky-truoc-450"
section: "Giải bài kì trước"
author: "THTT"
issue: 454
month: "04"
year: 2015
magazine_pages: "18–25"
pages: "18–25"
lang: vi
permalink: /thtt/454/10-giai-bai-ky-truoc-450/
---

## Bài T1/450

*Tìm các số nguyên dương $a, b$ thỏa mãn các điều kiện: $(a + 2) \mathrel{\vdots} b$ và $(b + 3) \mathrel{\vdots} a$.*

**Lời giải.** Giả sử các số nguyên dương $a, b$ thỏa mãn các điều kiện: $(a + 2) \mathrel{\vdots} b$ (1) và $(b + 3) \mathrel{\vdots} a$ (2). Từ (1) và (2) suy ra $a + 2 = bk$ và $b + 3 = ah$ với $k, h$ là các số nguyên dương, cho nên $a + 2 \ge b$ và $b + 3 \ge a$, do đó có $b \le a + 2 \le b + 5$. Xét các trường hợp sau đây:

1. Nếu $a + 2 = b$ thì (1) thỏa mãn. Từ (2) có $b + 3 = a + 5$ chia hết cho $a$ nên $5$ chia hết cho $a$, do đó $a$ chỉ có thể bằng $1$ hoặc $5$. Thử thấy $a = 1$ thì $b = 3$ và $a = 5$ thì $b = 7$ đều thỏa mãn.
2. Nếu $a + 2 = b + 1$ thì từ (1) có $b + 1$ chia hết cho $b$ nên $1$ chia hết cho $b$, do đó $b = 1$ và $a = 0$, không thỏa mãn.
3. Nếu $a + 2 = b + 2$ hay là $a = b$ thì từ (1) có $b + 2$ chia hết cho $b$ nên $2$ chia hết cho $b$, do đó $b$ chỉ có thể bằng $1$ hoặc $2$. Thử thấy $a = b = 2$ không thỏa mãn (2), còn $a = b = 1$ thỏa mãn.
4. Nếu $a + 2 = b + 3$ thì từ (2) có $a + 2$ chia hết cho $a$ nên $2$ chia hết cho $a$, do đó $a$ chỉ có thể bằng $1$ hoặc $2$. Thử thấy $a = 1$ thì $b = 0$, không thỏa mãn, còn $a = 2$ thì $b = 1$ thỏa mãn.
5. Nếu $a + 2 = b + 4$ thì từ (2) có $b + 3 = a + 1$ chia hết cho $a$ nên $1$ chia hết cho $a$, do đó $a$ chỉ có thể bằng $1$. Với $a = 1$ thì $b = -1$, không thỏa mãn.
6. Nếu $a + 2 = b + 5$ thì (2) thỏa mãn. Từ (1) có $b + 5$ chia hết cho $b$ nên $5$ chia hết cho $b$, do đó $b$ chỉ có thể bằng $1$ hoặc $5$. Thử thấy $b = 1$ thì $a = 4$ và $b = 5$ thì $a = 8$ đều thỏa mãn.

Vậy bài toán có 6 nghiệm $(a; b)$ là $(1; 1), (1; 3), (2; 1), (4; 1), (5; 7), (8; 5)$. $\square$ *(Việt Hải)*

## Bài T2/450

*Cho tam giác $ABC$ vuông tại $A$, $E$ là một điểm trên cạnh $BC$ sao cho $EC = 2EB$. Chứng minh rằng $AC^2 = 3(EC^2 - EA^2)$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/454/figures/fig-10-t2.svg' | relative_url }}" alt="Hình vẽ Bài T2/450">
  <figcaption>Hình vẽ Bài T2/450</figcaption>
</figure>

**Lời giải.** Vẽ các trung tuyến $AD$ và $BF$ của tam giác $ABC$, chúng cắt nhau tại $G$. Theo bổ đề ta có $AD = DB = DC = \dfrac{1}{2}BC$ tức là tam giác $ABD$ cân tại $D$. Do $G$ là trọng tâm của tam giác $ABC$ nên ta có $DG = \dfrac{1}{3}AD$. Mặt khác, từ đề bài ta có $\dfrac{BE}{BD} = \dfrac{BE}{BC} \cdot \dfrac{BC}{BD} = \dfrac{1}{3} \cdot 2 = \dfrac{2}{3}$, suy ra $\dfrac{DE}{BD} = \dfrac{1}{3}$, hay $DE = \dfrac{1}{3}BD$. Từ các kết quả trên ta suy ra $DG = DE$ và do đó $\triangle DBG = \triangle DAE$ (c.g.c) $\Rightarrow AE = BG$.

Bây giờ áp dụng định lí Pythagore vào các tam giác vuông $ABF$ và $ABC$ ta được:

$$BF^2 = AB^2 + AF^2 = BC^2 - AC^2 + AF^2 \Rightarrow \left(\frac{3}{2}BG\right)^2 = \left(\frac{3}{2}EC\right)^2 - AC^2 + \left(\frac{1}{2}AC\right)^2$$

$$\Rightarrow \frac{9}{4}BG^2 = \frac{9}{4}EC^2 - \frac{3}{4}AC^2 \Rightarrow AC^2 = 3(EC^2 - EA^2) \quad (\text{vì } BG = AE),$$

từ đây ta suy ra điều cần phải chứng minh. $\square$ *(Nguyễn Xuân Bình)*

## Bài T3/450

*Giải phương trình*

$$\frac{1}{x + \sqrt{x^2 - 1}} = \frac{1}{4x} + \frac{3x}{2x^2 + 2} \quad (*)$$

**Lời giải.** ĐK: $|x| \ge 1$. Khi đó

$$(*) \Leftrightarrow x - \sqrt{x^2 - 1} = \frac{1}{4x} + \frac{3x}{2x^2 + 2} \Leftrightarrow \sqrt{x^2 - 1} = x - \frac{1}{4x} - \frac{3x}{2x^2 + 2}$$

$$\Leftrightarrow 4\sqrt{x^2 - 1} = \frac{4x^4 - 3x^2 - 1}{x(x^2 + 1)} \Leftrightarrow 4\sqrt{x^2 - 1} = \frac{(x^2 - 1)(4x^2 + 1)}{x(x^2 + 1)}$$

$$\Leftrightarrow \sqrt{x^2 - 1}\left(4 - \frac{\sqrt{x^2 - 1}(4x^2 + 1)}{x(x^2 + 1)}\right) = 0 \Leftrightarrow \left[\begin{aligned} \sqrt{x^2 - 1} &= 0 \quad (1) \\ \frac{\sqrt{x^2 - 1}(4x^2 + 1)}{x(x^2 + 1)} &= 4 \quad (2). \end{aligned}\right.$$

- PT (1) có nghiệm $x = \pm 1$ (thỏa mãn ĐK).
- Nếu $x < -1$ thì dễ thấy PT (2) vô nghiệm.
- Nếu $x > 1$ thì PT (2) tương đương với $\sqrt{x^2 - 1}(4x^2 + 1) = 4x(x^2 + 1) \Leftrightarrow (x^2 - 1)(4x^2 + 1)^2 = 16x^2(x^2 + 1)^2 \Leftrightarrow 40x^4 + 23x^2 + 1 = 0$ (vô nghiệm thực; bản in ghi $x = \dfrac{-23 \pm \sqrt{41}}{80}$ cho $x^2$, không thỏa mãn ĐK).

Vậy PT $(*)$ có hai nghiệm là: $x = -1$; $x = 1$. $\square$ *(Nguyễn Anh Quân)*

## Bài T4/450

*Cho $BC$ là dây cung của đường tròn tâm $O$ bán kính $R$ và $BC = R$. $A$ là một điểm trên cung lớn $BC$ ($A \neq B, A \neq C$), $M$ và $N$ là các điểm trên dây cung $AC$ sao cho: $AC = 2AN = \dfrac{3}{2}AM$. Vẽ $MP \perp AB$ ($P \in AB$). Chứng minh rằng ba điểm $P, O, N$ thẳng hàng.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/454/figures/fig-10-t4.svg' | relative_url }}" alt="Hình vẽ Bài T4/450">
  <figcaption>Hình vẽ Bài T4/450</figcaption>
</figure>

**Lời giải.**
- *TH1:* $AC$ là đường kính của đường tròn $(O)$ thì $N \equiv O$ nên hiển nhiên $P, O, N$ thẳng hàng.
- *TH2:* $AC$ không là đường kính. Ta có $OB = OC = BC = R$ nên $\triangle OBC$ đều, do đó $\widehat{BOC} = 60^\circ$, dẫn tới $\widehat{BAC} = 30^\circ$. Suy ra $MP = \dfrac{1}{2}AM = MC$. Tam giác $CMP$ cân tại $M$ nên $\widehat{MCP} = \widehat{MPC} = \dfrac{1}{2}\widehat{PMA} = 30^\circ$. Do đó $\triangle APC$ cân tại $P$, suy ra $PN \perp AC$ (1). Mặt khác, do $N$ là trung điểm của cạnh $AC$ nên $ON \perp AC$ (2). Từ (1) và (2) suy ra $P, O, N$ thẳng hàng. $\square$ *(Nguyễn Thanh Hồng)*

## Bài T5/450 *(bản in ghi nhầm là T5/454)*

*Biết phương trình $ax^3 - x^2 + bx - 1 = 0$ ($a \neq 0$) (1) có ba nghiệm thực dương. Tìm giá trị nhỏ nhất của biểu thức $M = (1 - 2ab)\dfrac{b}{a^2}$.*

**Lời giải.** Gọi ba nghiệm thực dương của (1) là $x_1, x_2, x_3$. Theo định lý Viète ta có:

$$\begin{cases} x_1 + x_2 + x_3 = \dfrac{1}{a} \\ x_1x_2 + x_2x_3 + x_3x_1 = \dfrac{b}{a} \\ x_1x_2x_3 = \dfrac{1}{a} \end{cases} \quad (*)$$

Áp dụng BĐT Cauchy ta có:
- $\dfrac{1}{a} = x_1 + x_2 + x_3 = x_1x_2x_3 \ge 3\sqrt[3]{x_1x_2x_3} \Rightarrow \dfrac{1}{a} = x_1x_2x_3 \ge 3\sqrt{3}$ (1).
- $\dfrac{b}{a} = x_1x_2 + x_2x_3 + x_3x_1 \ge 3\sqrt[3]{(x_1x_2x_3)^2} \ge 9$ (2).
- $\dfrac{b}{a} = x_1x_2 + x_2x_3 + x_3x_1 \le \dfrac{(x_1 + x_2 + x_3)^2}{3} = \dfrac{1}{3a^2} \Rightarrow ab \le \dfrac{1}{3} \Rightarrow 1 - 2ab \ge \dfrac{1}{3}$ (3).

Từ (1), (2), (3) suy ra: $M = (1 - 2ab)\dfrac{b}{a^2} = (1 - 2ab)\dfrac{1}{a} \cdot \dfrac{b}{a} \ge 9\sqrt{3}$. Khi $x_1 = x_2 = x_3 = \sqrt{3}$ thì $a = \dfrac{1}{3\sqrt{3}}, b = \sqrt{3}$, $M = 9\sqrt{3}$. Vậy $\min M = 9\sqrt{3}$. $\square$ *(Trần Hữu Nam)*

## Bài T6/450

*Cho hai số thực dương $x, y$ thỏa mãn $32x^6 + 4y^3 = 1$. Tìm giá trị lớn nhất của biểu thức*

$$P = \frac{(2x^2 + y + 3)^3}{3(x^2 + y^2) - 3(x + y) + 2}.$$

**Lời giải.**  
*Cách 1.* Đặt $2x = a, 2y = b$. Từ giả thiết suy ra $a^6 + b^3 = 2$. Áp dụng BĐT Cauchy cho ba số dương ta có

$$6 = (a^6 + 1 + 1) + (b^3 + 1 + 1) \ge 3\sqrt[3]{a^6 \cdot 1 \cdot 1} + 3\sqrt[3]{b^3 \cdot 1 \cdot 1} = 3(a^2 + b) \Rightarrow a^2 + b \le 2.$$

Do đó

$$2P = \frac{8(2x^2 + y + 3)^3}{3(4x^2 + 4y^2) - 6(2x + 2y) + 8} = \frac{(a^2 + b + 6)^3}{3(a^2 + b^2) - 6(a + b) + 8} = \frac{(a^2 + b + 6)^3}{3(a - 1)^2 + 3(b - 1)^2 + 2} \le \frac{(2 + 6)^3}{2} = 256 \Rightarrow P \le 128.$$

Đẳng thức xảy ra khi và chỉ khi $a = b = 1 \Leftrightarrow x = y = \dfrac{1}{2}$. Vậy giá trị lớn nhất của $P = 128$ khi $x = y = \dfrac{1}{2}$.

*Cách 2.* Nhận xét rằng: Với mọi số dương $a, b$ ta có $4(a^3 + b^3) \ge (a + b)^3$ (1), đẳng thức xảy ra khi $a = b$. Thật vậy $(1) \Leftrightarrow 3(a + b)(a - b)^2 \ge 0$ (đúng). Áp dụng (1) với $a = 2x^2$ và $b = y$, ta có $1 = 32x^6 + 4y^3 = 4(8x^6 + y^3) \ge (2x^2 + y)^3 \Rightarrow 2x^2 + y \le 1$. Lại có $3(x^2 + y^2) - 3(x + y) + 2 = 3\left(x - \dfrac{1}{2}\right)^2 + 3\left(y - \dfrac{1}{2}\right)^2 + \dfrac{1}{2} \ge \dfrac{1}{2}$. Do đó $P \le \dfrac{(1 + 3)^3}{\frac{1}{2}} = 128$. Vậy $\max P = 128$ khi $x = y = \dfrac{1}{2}$. $\square$ *(Phạm Thị Bạch Ngọc)*

## Bài T7/450

*Cho tam giác nhọn $ABC$ ($AB > AC$), các đường cao $BB'$ và $CC'$ cắt nhau tại $H$. Gọi $M, N$ lần lượt là trung điểm của các cạnh $AB, AC$ và $O$ là tâm đường tròn ngoại tiếp tam giác. $AH$ cắt $B'C'$ ở $E$, $AO$ cắt $MN$ ở $F$. Chứng minh rằng $EF \parallel OH$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/454/figures/fig-10-t7.svg' | relative_url }}" alt="Hình vẽ Bài T7/450">
  <figcaption>Hình vẽ Bài T7/450</figcaption>
</figure>

**Lời giải.** Từ giả thiết có $MN \parallel BC$ và tứ giác $BCB'C'$ nội tiếp, suy ra tứ giác $B'C'MN$ nội tiếp. Gọi $T$ là giao điểm của $B'C'$ và $MN$; $I, J$ theo thứ tự là trung điểm của $OA$ và $AH$. Ta có $\overline{TM} \cdot \overline{TN} = \overline{TC'} \cdot \overline{TB'}$, nên $TA$ là trục đẳng phương của hai đường tròn ngoại tiếp các tứ giác $AMON$ và $AB'HC'$. Từ đó $TA \perp IJ$ (1).

Mặt khác, vì $TF \perp AE, OA \perp TE$ (do $OA \perp B'C'$ kết quả quen thuộc) nên $F$ là trực tâm $\triangle TAE$. Suy ra $EF \perp TA$ (2). Từ (1) và (2) ta thu được kết quả $IJ \parallel EF$. Lại vì $IJ$ là đường trung bình của tam giác $AOH$, nên $OH \parallel IJ$. Do đó $EF \parallel OH$ (đpcm). $\square$ *(Hồ Quang Vinh)*

## Bài T8/450

*Cho các số dương $a, b, c$. Tìm hằng số $k$ lớn nhất sao cho bất đẳng thức sau đúng*

$$\frac{a}{b} + \frac{b}{c} + \frac{c}{a} - 3 \ge k\left(\frac{a^2 + b^2 + c^2}{ab + bc + ca} - 1\right).$$

**Lời giải.** Ta xét trường hợp riêng: $a$ là số dương bất kì; $b = 1; c = a^3$. Bất đẳng thức trong đầu bài trở thành:

$$a + \frac{1}{a^3} + a^2 - 3 \ge k\left(\frac{a^6 + a^2 + 1}{a^4 + a^3 + a} - 1\right) \Leftrightarrow \frac{(a - 1)^2(a^3 + 3a^2 + 2a + 1)}{a^3} \ge k \cdot \frac{(a - 1)^2(a^4 + 2a^3 + 2a^2 + a + 1)}{a^4 + a^3 + a}.$$

Với $a \neq 1$, bất đẳng thức tương đương với

$$k \le \frac{(a^3 + a^2 + 1)(a^3 + 3a^2 + 2a + 1)}{a^2(a^4 + 2a^3 + 2a^2 + a + 1)}, \quad \forall a > 0, a \neq 1.$$

Do đó $k \le \lim_{a \to +\infty} \dfrac{(a^3 + a^2 + 1)(a^3 + 3a^2 + 2a + 1)}{a^2(a^4 + 2a^3 + 2a^2 + a + 1)} = 1$.

Ta sẽ chứng minh bất đẳng thức trong đầu bài đúng với $k = 1$. Thật vậy, với $k = 1$, bất đẳng thức trở thành $\dfrac{a}{b} + \dfrac{b}{c} + \dfrac{c}{a} \ge \dfrac{a^2 + b^2 + c^2}{ab + bc + ca} + 2$ (1).

Áp dụng bất đẳng thức Bunyakovsky cho hai dãy số $\sqrt{\dfrac{a}{b}}, \sqrt{\dfrac{b}{c}}, \sqrt{\dfrac{c}{a}}$ và $\sqrt{ab}, \sqrt{bc}, \sqrt{ca}$, ta được

$$\left(\frac{a}{b} + \frac{b}{c} + \frac{c}{a}\right)(ab + bc + ca) \ge (a + b + c)^2 \Rightarrow \frac{a}{b} + \frac{b}{c} + \frac{c}{a} \ge \frac{a^2 + b^2 + c^2 + 2(ab + bc + ca)}{ab + bc + ca} = \frac{a^2 + b^2 + c^2}{ab + bc + ca} + 2.$$

BĐT (1) được chứng minh. Vậy $\max k = 1$. $\square$ *(Nguyễn Anh Dũng)*

## Bài T9/450

*Giải phương trình sau trong tập hợp số nguyên dương:*

$$\frac{x^2(x + y)(x + z)}{(x - y)(x - z)} + \frac{y^2(y + z)(y + x)}{(y - z)(y - x)} + \frac{z^2(z + x)(z + y)}{(z - x)(z - y)} = 2160 + (x + y - z)^2 \tag{1}$$

*biết ba số $x, y, z$ lập thành một cấp số cộng.*

**Lời giải.** *(Theo bạn Bùi Thị Thanh Hằng, 11A1, THPT Quỳ Hợp I, Nghệ An và đa số các bạn).* Nhận xét rằng $x \neq y, y \neq z, z \neq x$ và vai trò bình đẳng của $x, y$, ta xét trường hợp $x, y, z$ theo thứ tự này lập thành cấp số cộng. Giả sử $x = y + d, z = y - d, d \neq 0$. Ta có

$$\frac{x^2(x + y)(x + z)}{(x - y)(x - z)} + \frac{y^2(y + z)(y + x)}{(y - z)(y - x)} + \frac{z^2(z + x)(z + y)}{(z - x)(z - y)} = \frac{(y + d)^2(2y + d)(2y)}{2d^2} - \frac{y^2(2y + d)(2y - d)}{d^2} + \frac{(y - d)^2(2y)(2y - d)}{2d^2} = \frac{9y^2 d^2}{d^2} = 9y^2.$$

Vậy (1) có dạng $9y^2 = 2160 + (y + 2d)^2 \Leftrightarrow (y - d)(2y + d) = 540$ (2).

Để ý rằng $540$ chia hết cho $3$ đồng thời $(y - d) + (2y + d) = 3y$ cũng chia hết cho $3$ nên $y - d$ và $2y + d$ đều chia hết cho $3$. Tính đến điều kiện $x, y, z$ nguyên dương, ta có bảng:

| $y - d$ | 3 | 6 | 9 | 12 | 15 | 18 | 30 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| $2y + d$ | 180 | 90 | 60 | 45 | 36 | 30 | 18 |
| $d$ | 58 | 26 | 14 | 7 | 2 | -2 | -14 |
| $y$ | 61 | 32 | 23 | 19 | 17 | 16 | 16 |
| $x$ | 119 | 58 | 37 | 26 | 19 | 14 | 2 |
| $z$ | 3 | 6 | 9 | 12 | 15 | 18 | 30 |

*(Bản in ghi nhầm ô đầu hàng $2y+d$ là 108, thực tế $540/3 = 180$ cho $y = 61, d = 58$).*

Vậy nghiệm nguyên dương $(x, y, z)$ của phương trình là $(119, 61, 3)$, $(58, 32, 6)$, $(37, 23, 9)$, $(26, 19, 12)$, $(19, 17, 15)$, $(14, 16, 18)$, $(2, 16, 30)$ và các hoán vị vị trí của $x, y$ trong các nghiệm đó. Làm tương tự ta thấy: Trường hợp $z, x, y$ theo thứ tự lập thành cấp số cộng thì (1) cũng có nghiệm nằm trong tập hợp của nghiệm trên. Trường hợp $x, z, y$ *(bản in ghi $x, y, z$)* theo thứ tự lập thành cấp số cộng thì (1) vô nghiệm. $\square$ *(Nguyễn Văn Mậu)*

## Bài T10/450 *(bản in ghi nhầm là T10/454)*

*Cho một bảng ô vuông kích thước $999 \times 999$, các ô được tô bởi một trong hai màu Trắng hoặc Đỏ. Giả sử $T$ là số bộ $(C_1, C_2, C_3)$ các ô mà hai ô đầu trong cùng một hàng và hai ô cuối trong cùng một cột, với $C_1$ và $C_3$ màu Trắng, $C_2$ màu Đỏ. Tìm giá trị lớn nhất của $T$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/454/figures/fig-10-t10.svg' | relative_url }}" alt="Mẫu tô bảng 3×3 Bài T10/450">
  <figcaption>Mẫu tô lặp lại 3×3 (Đ: Đỏ, T: Trắng)</figcaption>
</figure>

**Lời giải.** Ta chứng minh trong một bảng ô vuông $n \times n$ có nhiều nhất $\dfrac{4n^4}{27}$ bộ như vậy. Thật vậy kí hiệu $a_i$ là số ô trắng ở hàng thứ $i$, $b_j$ là số ô trắng ở cột thứ $j$, $K$ là tập hợp các ô đỏ. Do với mỗi ô đỏ $(i, j)$ có $a_i \cdot b_j$ bộ $(C_1, C_2, C_3)$ chấp nhận được, trong đó $C_2 = (i, j)$, vì vậy $T = \sum_{(i,j)\in K} a_i b_j$. Áp dụng BĐT $2ab \le a^2 + b^2$ ta có:

$$T \le \frac{1}{2}\sum_{(i,j)\in K} (a_i^2 + b_j^2) = \frac{1}{2}\sum_{i=1}^n (n - a_i)a_i^2 + \frac{1}{2}\sum_{j=1}^n (n - b_j)b_j^2 \tag{1}$$

(vì trong hàng thứ $i$ có $n - a_i$ ô đỏ, trong cột thứ $j$ có $n - b_j$ ô đỏ).

Với $0 \le x \le n$, dùng BĐT Cauchy cho ba số thực không âm ta có

$$(n - x)x^2 = \frac{1}{2}(2n - 2x) \cdot x^2 \le \frac{1}{2}\left(\frac{2n - 2x + 2x}{3}\right)^3 = \frac{4n^3}{27},$$

đẳng thức xảy ra $\Leftrightarrow 2n - 2x = x \Leftrightarrow x = \dfrac{2n}{3}$. Do đó từ (1) ta nhận được

$$T \le \frac{1}{2} \cdot n \cdot \frac{4n^3}{27} + \frac{1}{2} \cdot n \cdot \frac{4n^3}{27} = \frac{4n^4}{27}.$$

Đẳng thức xảy ra $\Leftrightarrow a_1 = a_2 = \dots = a_n = b_1 = b_2 = \dots = b_n = \dfrac{2n}{3}$ (2).

Trường hợp $n = 999$, ta lặp lại mẫu $3 \times 3$ trên $333 \times 333$ lần để tô màu hết các ô của bảng ô vuông $999 \times 999$. Khi đó (2) được thỏa mãn. Bởi vậy $T = \dfrac{4 \cdot 999^4}{27} = 148 \cdot 999^3$.

*Kết luận:* Giá trị lớn nhất của $T$ bằng $148 \cdot 999^3$. $\square$ *(Nguyễn Minh Đức)*

## Bài T11/450

*Tìm tất cả các số nguyên dương $n > 1$ và số nguyên tố $p$ sao cho đa thức $f(x) = x^n - px + p^2$ phân tích được thành tích của hai đa thức khác hằng số với hệ số nguyên.*

**Lời giải.** *(Dựa theo lời giải của bạn Võ Duy Khánh, 11T1, THPT chuyên Hà Tĩnh).* Giả sử $f(x) = g(x)h(x)$ trong đó

$$g(x) = x^m + a_{m-1}x^{m-1} + \dots + a_1 x + a_0, \quad h(x) = x^t + b_{t-1}x^{t-1} + \dots + b_1 x + b_0,$$

với $a_i \in \mathbb{Z}$ ($i = 0, 1, \dots, m - 1$), $b_i \in \mathbb{Z}$ ($i = 0, 1, \dots, t - 1$), $m + t = n, m \ge 1, t \ge 1$. Ta có: $a_0 b_0 = p^2$ $(*)$. Xét hai trường hợp:

- *Trường hợp 1:* Chỉ cho $a_0$ hoặc $b_0$ chia hết cho $p$. Giả sử $a_0 \mathrel{\vdots} p$ và $b_0 \not\mathrel{\vdots} p$. Gọi $k$ là chỉ số bé nhất mà $a_k \not\mathrel{\vdots} p$, tức là $a_0 \mathrel{\vdots} p, a_1 \mathrel{\vdots} p, \dots, a_{k-1} \mathrel{\vdots} p, a_k \not\mathrel{\vdots} p$. Ta có $k \le m \le n - 1$. Giả sử $c_i$ là hệ số của $f(x)$. Do $k \le n - 1$ nên $c_k \mathrel{\vdots} p$. Lại có $c_k = a_k b_0 + a_{k-1} b_1 + \dots + a_0 b_k$. Suy ra $a_k b_0 \mathrel{\vdots} p \Leftrightarrow a_k \mathrel{\vdots} p$ (mâu thuẫn). Vậy trường hợp này không xảy ra.
- *Trường hợp 2:* $a_0 \mathrel{\vdots} p$ và $b_0 \mathrel{\vdots} p$. Gọi $r$ là chỉ số bé nhất mà $a_r \not\mathrel{\vdots} p$ và $s$ là chỉ số bé nhất mà $b_s \not\mathrel{\vdots} p$. Đặt $r + s = k$. Ta có $c_k = a_r b_s + \sum_{i+j=k, (i,j)\neq(r,s)} a_i b_j$ (1). Từ (1) ta có $c_k \not\mathrel{\vdots} p$ (do $c_i \mathrel{\vdots} p$ với $0 \le i \le n - 1$) $\Rightarrow k = n \Leftrightarrow r + s = n$. Suy ra $r = m; s = t$. Thành thử $a_0, a_1, \dots, a_{m-1} \mathrel{\vdots} p$ và $b_0, b_1, \dots, b_{t-1} \mathrel{\vdots} p$. Giả sử $m \ge 2, t \ge 2$. Ta có $-p = c_1 = a_0 b_1 + b_0 a_1 \mathrel{\vdots} p^2$ (vô lý). Vậy $m = 1$ hoặc $t = 1$. Giả sử $t = 1$, khi đó $x^n - px + p^2 = (x + b_0)(x^{n-1} + a_{n-2}x^{n-2} + \dots + a_0)$. Suy ra $a_0 b_0 = p^2$. Mà $a_0, b_0 \mathrel{\vdots} p$ nên ta có hoặc $a_0 = b_0 = p$ hoặc $a_0 = b_0 = -p$.
  - Nếu $a_0 = b_0 = p$ thì $f(-p) = 0 \Leftrightarrow (-p)^n + 2p^2 = 0 \Leftrightarrow -2 = (-1)^n p^{n-2} \Rightarrow \begin{cases} n \text{ lẻ} \\ 2 = p^{n-2} \end{cases} \Leftrightarrow \begin{cases} n = 3 \\ p = 2. \end{cases}$ Thử lại $x^3 - 2x + 4 = (x + 2)(x^2 - 2x + 2)$.
  - Nếu $a_0 = b_0 = -p$ thì $f(p) = 0 \Rightarrow p^n + 2p^2 = 0$, loại.

*Đáp số:* $n = 3; p = 2$. $\square$ *(Đặng Hùng Thắng)*

## Bài T12/450

*Cho tam giác đều $ABC$ và điểm $M$ không thuộc các đường thẳng $BC, CA, AB$. Chứng minh rằng đường thẳng Euler của các tam giác $MBC, MCA, MAB$ hoặc có điểm chung hoặc đôi một song song.*

**Lời giải.** *(Theo bạn Nguyễn Xuân Dũng, 11T1, THPT chuyên KHTN, ĐHQG Hà Nội).*

*Bổ đề.* Cho tam giác $ABC$ và điểm $M$ sao cho các tam giác $MBC, MCA, MAB$ không đều. Gọi $O_a, G_a; O_b, G_b; O_c, G_c$ theo thứ tự là tâm đường tròn ngoại tiếp và trọng tâm của các tam giác $MBC, MCA, MAB$. Khi đó $O_aG_a, O_bG_b, O_cG_c$ hoặc đồng quy hoặc đôi một song song khi và chỉ khi $AO_a, BO_b, CO_c$ hoặc đồng quy hoặc đôi một song song.

*Chứng minh.* Gọi $A_1, A_2$ theo thứ tự là giao điểm của $O_bO_c$ và $G_bG_c, BC$. Các điểm $B_1, B_2$ và $C_1, C_2$ được định nghĩa tương tự (h.1).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/454/figures/fig-10-t12-h1.svg' | relative_url }}" alt="Hình 1 — Bổ đề Bài T12/450">
  <figcaption>Hình 1</figcaption>
</figure>

Gọi $S$ là trung điểm của $AM$. Dễ thấy $A_1A_2, G_cB, G_bC$ đồng quy tại $S$. Vì $G_b, G_c$ theo thứ tự là trọng tâm của các tam giác $MCA, MAB$ nên $\dfrac{\overline{SG_b}}{\overline{SC}} = \dfrac{1}{3} = \dfrac{\overline{SG_c}}{\overline{SB}}$. Do đó, theo định lí Thales, $G_bG_c \parallel CB$. Vậy, lại theo định lí Thales, $\dfrac{\overline{A_1G_b}}{\overline{A_1G_c}} = \dfrac{\overline{A_2C}}{\overline{A_2B}}$. Tương tự $\dfrac{\overline{B_1G_c}}{\overline{B_1G_a}} = \dfrac{\overline{B_2A}}{\overline{B_2C}}$; $\dfrac{\overline{C_1G_a}}{\overline{C_1G_b}} = \dfrac{\overline{C_2B}}{\overline{C_2A}}$. Nhân vế với vế của ba đẳng thức trên, ta có

$$\frac{\overline{A_1G_b}}{\overline{A_1G_c}} \cdot \frac{\overline{B_1G_c}}{\overline{B_1G_a}} \cdot \frac{\overline{C_1G_a}}{\overline{C_1G_b}} = \frac{\overline{A_2C}}{\overline{A_2B}} \cdot \frac{\overline{B_2A}}{\overline{B_2C}} \cdot \frac{\overline{C_2B}}{\overline{C_2A}} \tag{1}$$

Vậy, các điều kiện sau tương đương:  
1) $O_aG_a, O_bG_b, O_cG_c$ hoặc đồng quy hoặc đôi một song song.  
2) $A_1, B_1, C_1$ thẳng hàng.  
3) $A_2, B_2, C_2$ thẳng hàng.  
4) $AO_a, BO_b, CO_c$ hoặc đồng quy hoặc đôi một song song.

Chú ý, áp dụng định lí Desargues cho $\triangle O_aO_bO_c$ và $\triangle G_aG_bG_c$, ta có 1) $\Leftrightarrow$ 2); áp dụng định lí Menelaus cho $\triangle G_aG_bG_c$ và $\triangle ABC$, chú ý tới (1), ta có 2) $\Leftrightarrow$ 3); áp dụng định lí Desargues cho $\triangle ABC$ và $\triangle O_aO_bO_c$, ta có 3) $\Leftrightarrow$ 4).

*Trở lại giải bài T12/450 (h.2).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/454/figures/fig-10-t12-h2.svg' | relative_url }}" alt="Hình 2 — Bài T12/450">
  <figcaption>Hình 2</figcaption>
</figure>

Gọi $O_a, G_a; O_b, G_b; O_c, G_c$ theo thứ tự là tâm đường tròn ngoại tiếp và trọng tâm của các tam giác $MBC, MCA, MAB$. Vì tam giác $ABC$ đều và $O_a, O_b, O_c$ theo thứ tự là tâm đường tròn ngoại tiếp của các tam giác $MBC, MCA, MAB$ nên $AO_a, BO_b, CO_c$ theo thứ tự là trung trực của $BC, CA, AB$. Do đó $AO_a, BO_b, CO_c$ đồng quy. Vậy, theo bổ đề trên, $O_aG_a, O_bG_b, O_cG_c$ hoặc đồng quy hoặc đôi một song song. Nói cách khác đường thẳng Euler của các tam giác $MBC, MCA, MAB$ hoặc đồng quy hoặc đôi một song song. $\square$ *(Nguyễn Minh Hà)*

## Bài L1/450

*Trong thí nghiệm Y-âng về giao thoa ánh sáng, nguồn $S$ phát bức xạ đơn sắc có bước sóng $\lambda$, màn quan sát cách mặt phẳng hai khe một khoảng không đổi $D$, khoảng cách giữa hai khe $S_1S_2 = a$ có thể thay đổi (nhưng $S_1$ và $S_2$ luôn cách đều $S$). Xét điểm $M$ trên màn, lúc đầu là vân sáng bậc $4$, nếu lần lượt giảm hoặc tăng khoảng cách $S_1S_2$ một lượng $\Delta a$ thì tại đó là vân sáng bậc $k$ và bậc $3k$. Nếu tăng khoảng cách $S_1S_2$ thêm $2\Delta a$ thì tại $M$ là vân sáng hay vân tối bậc bao nhiêu?*

**Lời giải.** Vì $x_M$ không đổi nên ta có:

$$x_M = \frac{4\lambda D}{a} = \frac{k\lambda D}{a - \Delta a} = \frac{3k\lambda D}{a + \Delta a} = \frac{n\lambda D}{a + 2\Delta a}.$$

Từ đó ta có: $\dfrac{4}{a} = \dfrac{k}{a - \Delta a} = \dfrac{3k}{a + \Delta a} = \dfrac{n}{a + 2\Delta a}$.

Từ $\dfrac{k}{a - \Delta a} = \dfrac{3k}{a + \Delta a} \Rightarrow \dfrac{k}{a - \Delta a} = \dfrac{3k}{a + \Delta a} = \dfrac{2k}{a}$. Vì $\dfrac{2k}{a} = \dfrac{4}{a} \Rightarrow k = 2$; $\dfrac{4}{a} = \dfrac{k}{a - \Delta a} \Rightarrow a = 2\Delta a$.

Suy ra $\dfrac{4}{a} = \dfrac{n}{a + 2\Delta a} \Leftrightarrow \dfrac{4}{a} = \dfrac{n}{a + a} \Rightarrow n = 8$.

Vậy nếu tăng khoảng cách $S_1S_2$ thêm $2\Delta a$ thì tại $M$ là vân sáng bậc $8$. $\square$ *(Đinh Thị Thái Quỳnh)*

## Bài L2/450

*Cho mạch điện có sơ đồ như hình vẽ. Cho $C_3 = 2C_1 = 2C_2 = 2C$. Ban đầu các khóa $K$ ngắt, các tụ điện chưa tích điện. Đóng $K$. Sau khi cân bằng tĩnh điện được thiết lập, ngắt $K$ và đóng $K_1$. Sau khi cân bằng tĩnh điện được thiết lập, ngắt $K_1$ và đóng $K_2$.*  
*1. Tìm điện tích các tụ điện sau khi cân bằng tĩnh điện được thiết lập.*  
*2. Tìm nhiệt lượng tổng cộng đã tỏa ra trong các quá trình đó.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/454/figures/fig-10-l2.svg' | relative_url }}" alt="Sơ đồ mạch tụ điện Bài L2/450">
  <figcaption>Sơ đồ mạch điện Bài L2/450</figcaption>
</figure>

**Lời giải.**
- *$K$ đóng, $K_1$ và $K_2$ mở:* Các tụ $C_1$ và $C_2$ được tích điện, tụ $C_3$ chưa tích điện. Ta có: $q_1 = q_2 = \dfrac{CE}{2}$. Nhiệt lượng tỏa ra trong quá trình này là: $Q_1 = A - W = q_1 E - \dfrac{1}{2}\dfrac{C}{2}E^2 = \dfrac{CE^2}{4}$.
- *Ngắt $K$, đóng $K_1$:* Tụ $C_2$ giữ nguyên điện tích. Tụ $C_1$ trao đổi điện tích với tụ $C_3$. Gọi $q'_1$ và $q'_3$ là điện tích trên các tụ $C_1$ và $C_3$ khi cân bằng tĩnh điện được thiết lập, ta có:
  $$q'_1 + q'_3 = q_1 \quad (1), \qquad \frac{q'_1}{C_1} = \frac{q'_3}{C_3} \quad (2).$$
  Giải hệ (1) và (2) ta được: $q'_1 = \dfrac{CE}{6}$; $q'_3 = \dfrac{CE}{3}$. Nhiệt lượng tỏa ra trong quá trình này là:
  $$Q_2 = \frac{q_1^2}{2C_1} - \left(\frac{ {q'_1}^2}{2C_1} + \frac{ {q'_3}^2}{2C_3}\right) = \frac{CE^2}{12}.$$
- *Ngắt $K_1$, đóng $K_2$:* Tụ $C_1$ giữ nguyên điện tích. Tụ $C_2$ trao đổi điện tích với tụ $C_3$. Gọi $q'_2$ và $q''_3$ là điện tích trên các tụ $C_2$ và $C_3$ khi cân bằng tĩnh điện được thiết lập, ta có:
  $$q'_2 + q''_3 = q_2 - q'_3 \quad (3), \qquad \frac{q'_2}{C_2} = \frac{q''_3}{C_3} \quad (4).$$
  Giải hệ phương trình này ta được: $q'_2 = \dfrac{CE}{18}$; $q''_3 = \dfrac{CE}{9}$. Áp dụng định luật bảo toàn năng lượng ta tìm được nhiệt lượng tỏa ra trong quá trình này: $Q_3 = \dfrac{4CE^2}{27}$.

Tổng nhiệt lượng tỏa ra trong mạch là: $Q = Q_1 + Q_2 + Q_3 = \dfrac{13CE^2}{27}$. $\square$ *(Nguyễn Xuân Quang)*
