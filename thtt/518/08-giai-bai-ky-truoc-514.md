---
layout: thtt_article
title: "Giải bài kỳ trước (Bài T1/514 – T12/514, L1/514 – L2/514)"
slug: "08-giai-bai-ky-truoc-514"
section: "Giải bài kỳ trước"
author: "Nhiều tác giả"
issue: 518
month: 8
year: 2020
magazine_pages: "22–31"
pages: "22–31"
lang: vi
permalink: /thtt/518/08-giai-bai-ky-truoc-514/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/518/photos/sec-giai-bai-ky-truoc.webp' | relative_url }}" alt="Chuyên mục Giải bài kỳ trước">
</figure>

## Bài T1/514

*Trên bảng đen ta viết $2019$ dấu cộng $(+)$ và $2020$ dấu trừ $(-)$. Cho phép xóa hai dấu tùy ý và thay vào đó một dấu cộng nếu hai dấu đã xóa là như nhau, một dấu trừ nếu hai dấu đã xóa là khác nhau. Thực hiện phép toán đó $4038$ lần. Hỏi trên bảng còn lại là dấu gì?*

**Lời giải.** Sau mỗi lần xóa dấu thì trên bảng bớt đi một dấu. Khi xóa hai dấu cộng, hoặc khi xóa một dấu cộng với một dấu trừ thì số dấu trừ được giữ nguyên và bớt đi một dấu cộng. Khi xóa hai dấu trừ thì số dấu trừ giảm đi $2$ và thêm một dấu cộng. Như vậy, sau mỗi lần xóa dấu thì số dấu trừ hoặc không giảm, hoặc có giảm thì luôn giảm đi một số chẵn. Ban đầu số dấu trừ bằng $2020$, là một số chẵn, nên sau khi xóa $4037$ lần (vì $2019 + 2020 - 4037 = 2$) thì trên bảng chỉ còn hai dấu, do đó hoặc còn hai dấu trừ, hoặc không còn dấu trừ nào. Vậy sau khi xóa $4038$ lần thì trên bảng chỉ còn lại một dấu cộng.

**Nhận xét.**
1. Một số bạn cho xóa các dấu cộng trước, hoặc cho xóa các dấu trừ trước, như thế chỉ nêu ra một cách xóa, trong khi bài toán yêu cầu mỗi lần xóa hai dấu tùy ý và thêm một dấu.
2. Có thể giải bài toán bằng cách thay dấu cộng bởi số $1$ và thay dấu trừ bởi số $-1$, việc thay hai dấu chuyển thành thay bằng tích của chúng do $(+1)(+1) = (+1)$; $(-1)(-1) = (+1)$; $(+1)(-1) = (-1)$. Ban đầu tích của $2020$ số $-1$ bằng $1$, còn tích các số $1$ bằng $1$. Sau mỗi lần xóa hai số và thay bằng số mới thì bớt đi một số nhưng tích của chúng không đổi, cuối cùng còn lại số $1$.
3. Trong lời giải trên ta chỉ chú ý số các dấu trừ là số chẵn hay số lẻ, còn số các dấu cộng là tùy ý. *Bài toán tổng quát:* Trên bảng cho $m$ dấu cộng và $n$ dấu trừ. Thực hiện phép xóa dấu như đề ra. Sau khi thực hiện $m + n - 1$ lần phép xóa dấu thì trên bảng còn lại dấu gì?

*Bạn đọc giải đúng tiêu biểu:* Vĩnh Phúc (Nguyễn Huy Hoàng Sơn), Hà Nội (Hoàng Tuấn Anh), Nghệ An (Nguyễn Thái Hoàng Anh), Quảng Trị (Võ Nguyên Thăng). — *NGUYỄN VIỆT HẢI*

## Bài T2/514

*Cho tam giác $ABC$ có $\widehat{A} = 60^\circ$ và $AB + AC = 2BC$. Chứng minh rằng các đường trung tuyến $AM$, đường cao $BH$ và đường phân giác $CI$ của tam giác $ABC$ đồng quy.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/518/figures/fig-08-t2.svg' | relative_url }}" alt="Hình vẽ Bài T2/514">
</figure>

**Lời giải** *(Dựa trên ý giải của nhiều bạn).* Ta chứng minh tam giác $ABC$ thỏa mãn giả thiết bài toán phải là tam giác đều và kết luận của bài toán là hiển nhiên đúng.

Thật vậy, ta hạ $BE, CF$ vuông góc với đường phân giác góc $\widehat{A} = 60^\circ$, các tam giác vuông $ABE, CAF$ là các nửa tam giác đều, cho nên ta có $BE = \frac{AB}{2}$ và $CF = \frac{AC}{2}$. Từ $AB + AC = 2BC$ ta có $BE + CF = BC$, điều này chỉ xảy ra khi $E \equiv F$ (do cạnh huyền trên $BC$ của các tam giác vuông lớn hơn cạnh góc vuông $BE, CF$), tức là khi $BC$ vuông góc với phân giác của góc $A$. Khi đó tam giác $ABC$ là tam giác đều (điều phải chứng minh).

*Nhận xét:* Nhiều bạn đọc lớp 6–7 từ Vĩnh Phúc, Phú Thọ, Thái Nguyên, Hà Nội, Hưng Yên, Sóc Trăng, Hà Tĩnh, Nghệ An có lời giải đúng. — *VŨ ĐÌNH HÒA*

## Bài T3/514

*Cho các số thực dương $a, b, c$ thỏa mãn $a + b + c = abc$. Chứng minh rằng*
$$\frac{a}{a^2 + 1} + \frac{b}{b^2 + 1} \le \frac{c}{\sqrt{c^2 + 1}} \quad (1).$$

**Lời giải.**

*Cách 1.* Từ $a + b + c = abc$ suy ra $c = \frac{a + b}{ab - 1}$ và $ab > 1$. Ta có:
$$\frac{c}{\sqrt{c^2 + 1}} = \frac{\dfrac{a + b}{ab - 1}}{\sqrt{\left(\dfrac{a + b}{ab - 1}\right)^2 + 1}} = \frac{\dfrac{a + b}{ab - 1}}{\sqrt{\dfrac{a^2 b^2 + a^2 + b^2 + 1}{(ab - 1)^2}}} = \frac{a + b}{\sqrt{(a^2 + 1)(b^2 + 1)}} = \frac{(a + b)\sqrt{(a^2 + 1)(b^2 + 1)}}{(a^2 + 1)(b^2 + 1)}.$$
Áp dụng BĐT Bunyakovsky ta có:
$$(a^2 + 1)(b^2 + 1) \ge (ab + 1)^2 \Leftrightarrow \sqrt{(a^2 + 1)(b^2 + 1)} \ge ab + 1.$$
Do đó:
$$\frac{c}{\sqrt{c^2 + 1}} = \frac{(a + b)\sqrt{(a^2 + 1)(b^2 + 1)}}{(a^2 + 1)(b^2 + 1)} \ge \frac{(a + b)(ab + 1)}{(a^2 + 1)(b^2 + 1)} = \frac{a^2 b + ab^2 + a + b}{(a^2 + 1)(b^2 + 1)} = \frac{a}{a^2 + 1} + \frac{b}{b^2 + 1}.$$
Vậy BĐT $(1)$ được chứng minh, đẳng thức xảy ra khi $a = b > 1$, $c = \frac{2a}{a^2 - 1}$.

*Cách 2.* Đặt $x = \frac{1}{a}, y = \frac{1}{b}, z = \frac{1}{c}$ (với $x, y, z > 0$). Khi đó ta có $xy + yz + zx = 1$. Ta có:
$$\frac{a}{a^2 + 1} = \frac{\frac{1}{a}}{1 + \frac{1}{a^2}} = \frac{x}{1 + x^2}.$$
Tương tự: $\frac{b}{b^2 + 1} = \frac{y}{1 + y^2}$; $\frac{c}{\sqrt{1 + c^2}} = \frac{1}{\sqrt{1 + z^2}}$.

Do đó BĐT $(1)$ trở thành
$$\frac{x}{1 + x^2} + \frac{y}{1 + y^2} \le \frac{1}{\sqrt{1 + z^2}} \quad (2).$$
Vì $xy + yz + zx = 1$ nên $1 + x^2 = xy + yz + zx + x^2 = (x + y)(x + z)$; $1 + y^2 = (x + y)(y + z)$; $1 + z^2 = (x + z)(y + z)$. Do đó BĐT $(2)$ trở thành:
$$\frac{x}{(x + y)(x + z)} + \frac{y}{(x + y)(y + z)} \le \frac{1}{\sqrt{(x + z)(y + z)}}$$
$$\Leftrightarrow \frac{2xy + yz + xz}{(x + y)(y + z)(z + x)} \le \frac{1}{\sqrt{(x + z)(y + z)}}$$
$$\Leftrightarrow (x + y)\sqrt{(x + z)(y + z)} \ge 2xy + (x + y)z \Leftrightarrow \sqrt{(x + z)(y + z)} \ge \frac{2xy}{x + y} + z \quad (3).$$
Áp dụng BĐT Cauchy, ta có $x + y \ge 2\sqrt{xy}$ nên
$$\sqrt{(x + z)(y + z)} = \sqrt{xy + z^2 + (x + y)z} \ge \sqrt{xy + z^2 + 2\sqrt{xy}z} = \sqrt{xy} + z \ge \frac{2xy}{x + y} + z.$$
Vậy BĐT $(3)$ đúng, do đó BĐT $(1)$ được chứng minh. Đẳng thức xảy ra khi $x = y < 1$ và $z = \frac{1 - x^2}{2x}$, tức là $a = b > 1$ và $c = \frac{2a}{a^2 - 1}$.

*Nhận xét:* Đa số các bạn gửi bài đều tìm ra kết quả và cách làm tương tự theo một trong hai cách trên (tuyên dương các bạn từ Sóc Trăng, Hà Tĩnh, Quảng Trị, Hưng Yên, Hà Nội, Vĩnh Phúc). — *PHẠM THỊ BẠCH NGỌC*

## Bài T4/514

*Cho tam giác nhọn $ABC$ nội tiếp đường tròn tâm $O$. Kẻ đường cao $AD$, gọi $E, F$ lần lượt là hình chiếu vuông góc của $D$ trên các cạnh $AB$ và $AC$. Giả sử hai đoạn thẳng $OA$ và $EF$ cắt nhau tại $I$. Chứng minh rằng $AB \cdot AC \cdot AI = AD^3$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/518/figures/fig-08-t4.svg' | relative_url }}" alt="Hình vẽ Bài T4/514">
</figure>

**Lời giải.** Áp dụng hệ thức lượng trong tam giác vuông $ADB$ và $ADC$ ta có:
$$AD^2 = AE \cdot AB = AF \cdot AC.$$
Suy ra: $AD^4 = AE \cdot AF \cdot AB \cdot AC$ $(1)$.

Lại có, tứ giác $AEDF$ nội tiếp, suy ra $\widehat{AEF} = \widehat{ADF}$. Hơn nữa
$$\widehat{OAC} = \frac{180^\circ - \widehat{AOC}}{2} = 90^\circ - \widehat{ABC} = \widehat{BAD}$$
suy ra $\triangle DAE \sim \triangle FAI \text{ (g.g)}$. Do đó:
$$\frac{AD}{AF} = \frac{AE}{AI} \quad \text{hay} \quad AD \cdot AI = AE \cdot AF \quad (2).$$
Từ $(1)$ và $(2)$ ta có: $AD^4 = AD \cdot AI \cdot AB \cdot AC$. Do đó $AB \cdot AC \cdot AI = AD^3$ (đpcm).

*Nhận xét:* Tuyên dương các bạn có lời giải tốt từ Vĩnh Phúc, Hưng Yên, Nghệ An, Hà Tĩnh, Quảng Trị, Hà Nội, Thanh Hóa, Phú Thọ. — *NGUYỄN THANH HỒNG*

## Bài T5/514

*Cho đa thức $f(x) = (x + a)(x + b)$ trong đó $a, b$ là các số nguyên. Chứng minh rằng luôn tồn tại số nguyên $m$ sao cho $f(m) = f(2020) \cdot f(2021)$.*

**Lời giải.** Ta có:
$$\begin{aligned}
f(2020)f(2021) &= (2020 + a)(2020 + b)(2021 + a)(2021 + b) \\
&= (2020 + a)(2021 + b) \cdot (2020 + b)(2021 + a) \\
&= (2020 \cdot 2021 + 2020b + 2021a + ab)(2020 \cdot 2021 + 2020a + 2021b + ab) \\
&= (2020 \cdot 2021 + 2020b + 2020a + ab + a)(2020 \cdot 2021 + 2020a + 2020b + ab + b) \\
&= f(2020 \cdot 2021 + 2020b + 2020a + ab).
\end{aligned}$$
Đặt $m = 2020 \cdot 2021 + 2020b + 2020a + ab$, ta có $m$ là số nguyên thỏa mãn $f(m) = f(2020)f(2021)$. Bài toán được chứng minh.

**Nhận xét.** Một số bạn đã giải bài toán bằng cách chứng minh hệ thức
$$f(x)f(x + 1) = f(f(x) + x), \quad \forall x$$
(bạn đọc tự kiểm tra); với $x = 2020$, ta có: $f(2020)f(2021) = f(f(2020) + 2020)$; đặt $m = f(2020) + 2020$ suy ra điều phải chứng minh.

*Bạn đọc giải tốt:* Hà Tĩnh, Phú Thọ, Vĩnh Phúc, Nghệ An, Hải Phòng, Thái Nguyên, Quảng Trị, Thanh Hóa, Sóc Trăng. — *NGUYỄN ANH DŨNG*

## Bài T6/514

*Cho $a, b, c, d$ là các số thực không âm có tổng bằng $1$. Tìm giá trị lớn nhất và giá trị nhỏ nhất của biểu thức*
$$P = \frac{a}{b + 1} + \frac{b}{c + 1} + \frac{c}{d + 1} + \frac{d}{a + 1}.$$

**Lời giải** *(của tác giả Nguyễn Việt Hùng kết hợp với lời giải của một số bạn).*

1) *Tìm giá trị nhỏ nhất:* Áp dụng bất đẳng thức Schwarz ta có:
$$P = \frac{a^2}{a(b + 1)} + \frac{b^2}{b(c + 1)} + \frac{c^2}{c(d + 1)} + \frac{d^2}{d(a + 1)} \ge \frac{(a + b + c + d)^2}{ab + bc + cd + da + a + b + c + d}$$
$$= \frac{1}{(a + c)(b + d) + 1} \ge \frac{1}{\left(\dfrac{a + b + c + d}{2}\right)^2 + 1} = \frac{4}{5}.$$
Do đó $\min P = \frac{4}{5} \Leftrightarrow a = b = c = d = \frac{1}{4}$.

2) *Tìm giá trị lớn nhất:* Do $a, b, c, d$ không âm nên $ab, bc, cd, da \ge 0$ và $a + 1, b + 1, c + 1, d + 1 \ge 1$. Suy ra:
$$1 - P = a + b + c + d - \left(\frac{a}{b + 1} + \frac{b}{c + 1} + \frac{c}{d + 1} + \frac{d}{a + 1}\right)$$
$$= \left(a - \frac{a}{b + 1}\right) + \left(b - \frac{b}{c + 1}\right) + \left(c - \frac{c}{d + 1}\right) + \left(d - \frac{d}{a + 1}\right) \ge 0.$$
Vậy $\max P = 1$. Dấu bằng xảy ra khi và chỉ khi
$$\begin{cases} a = c = 0 \\ b + d = 1 \end{cases} \quad \text{hoặc} \quad \begin{cases} b = d = 0 \\ a + c = 1. \end{cases}$$

*Nhận xét:* Tuy đề ra cho bậc THPT, nhưng nhiều bạn lớp 7, 8, 9 cũng tham gia giải và giải tốt (lời giải chuẩn từ Hà Nội, Thừa Thiên Huế, Thanh Hóa; nhiều bạn khác từ Bình Định, Cần Thơ, Đắk Lắk, Đồng Tháp, Hà Nội, Hà Tĩnh, Thừa Thiên Huế, Hưng Yên, Quảng Bình, Quảng Trị, Sóc Trăng, Thanh Hóa giải đúng nhưng còn thiếu sót khi chỉ ra điều kiện dấu bằng của giá trị lớn nhất).

## Bài T7/514

*Cho hệ phương trình*
$$\begin{cases} a_{11} x_1 + a_{12} x_2 + \dots + a_{1n} x_n = 0 \\ a_{21} x_1 + a_{22} x_2 + \dots + a_{2n} x_n = 0 \\ \dots \\ a_{n1} x_1 + a_{n2} x_2 + \dots + a_{nn} x_n = 0 \end{cases} \quad (1)$$
*có các hệ số thỏa mãn:*
1) $a_{ii} > 0, \forall i = \overline{1, n}$;
2) $a_{ij} < 0, \forall i \ne j, \forall i, j = \overline{1, n}$;
3) $\sum_{k = 1}^{n} a_{ik} > 0, \forall i = \overline{1, n}$.

*Chứng minh rằng hệ phương trình có nghiệm duy nhất $x_1 = x_2 = \dots = x_n = 0$.*

**Lời giải** *(Theo đa số các bạn).* Giả sử $(x_1, x_2, \dots, x_n)$ thỏa mãn $(1)$. Không mất tính tổng quát, giả thiết rằng
$$|x_1| = \max\{|x_1|, |x_2|, \dots, |x_n|\} \quad (2).$$
Từ phương trình đầu của hệ $(1)$ ta có:
$$a_{11} x_1 = -a_{12} x_2 - \dots - a_{1n} x_n.$$
Do đó:
$$|a_{11} x_1| = |a_{12} x_2 + \dots + a_{1n} x_n| \le |a_{12} x_2| + \dots + |a_{1n} x_n|$$
hay
$$a_{11} |x_1| = -a_{12} |x_2| - \dots - a_{1n} |x_n| \le -a_{12} |x_1| - \dots - a_{1n} |x_1|.$$
Suy ra:
$$a_{11} |x_1| \le -(a_{12} + \dots + a_{1n})|x_1| \Leftrightarrow (a_{11} + a_{12} + \dots + a_{1n})|x_1| \le 0.$$
Từ giả thiết 3) thì $a_{11} + a_{12} + \dots + a_{1n} > 0$, suy ra $|x_1| \le 0 \Leftrightarrow x_1 = 0$. Từ $(2)$ suy ra $x_2 = x_3 = \dots = x_n = 0$.

*Kết luận:* Hệ có nghiệm duy nhất $(x_1, x_2, \dots, x_n) = (0, 0, \dots, 0)$.

*Nhận xét:* Đây là dạng toán về hệ phương trình tổng quát của đại số tuyến tính nên có ít bạn tham gia giải (các bạn giải đúng từ Bà Rịa – Vũng Tàu, Bến Tre, Hà Nội). — *NGUYỄN VĂN MẬU*

## Bài T8/514

*Cho đường tròn tâm $O$ và điểm $M$ nằm ngoài đường tròn. Vẽ cát tuyến $MAB$ biến thiên đến đường tròn ($A$ nằm giữa $M$ và $B$). Các tiếp tuyến tại $A$ và $B$ cắt nhau ở $C$. Vẽ $CD$ vuông góc với $MO$, $DE$ vuông góc với $CA$, $DF$ vuông góc với $CB$. Chứng minh rằng đường thẳng $EF$ luôn đi qua một điểm cố định.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/518/figures/fig-08-t8.svg' | relative_url }}" alt="Hình vẽ Bài T8/514">
</figure>

**Lời giải.** Gọi $K$ là giao điểm của $CO$ và $AB$. Khi đó
$$OD \cdot OM = OK \cdot OC = OB^2, \quad \text{suy ra } OD = \frac{OB^2}{OM} \text{ (không đổi).}$$
Vì vậy điểm $D$ cố định. Giả sử đường thẳng $EF$ cắt $OM$ tại $H$. Chú ý rằng năm điểm $A, B, C, D, O$ cùng nằm trên đường tròn đường kính $OC$. Từ đó nếu kẻ $DG$ vuông góc với $AB$ ($G$ thuộc $AB$) thì $G$ thuộc đường thẳng $EF$ (đường thẳng Simson của tam giác $ABC$ ứng với điểm $D$) và $DG \parallel OC$. Ta có $\widehat{GDH} = \widehat{COH}$ (do $DG \parallel OC$) $= \widehat{CBD}$ (do bốn điểm $C, B, O, D$ cùng nằm trên một đường tròn) $= \widehat{HGD}$ (do bốn điểm $G, F, B, D$ cùng nằm trên một đường tròn). Do đó tam giác $HGD$ cân tại $H$. Trong tam giác vuông $MGD$ có $HG = HD$ nên $HM = HD$ hay $H$ là trung điểm của $MD$. Suy ra $H$ là điểm cố định mà đường thẳng $EF$ luôn đi qua, ta có điều cần chứng minh.

*Nhận xét:* Nhiều bạn đọc từ Hà Nội, Quảng Bình, Quảng Trị, Thừa Thiên Huế, Lâm Đồng, Đồng Tháp, Bình Định, Sóc Trăng, Cần Thơ, Bà Rịa – Vũng Tàu, Bến Tre, Tiền Giang có lời giải tốt. — *HỒ QUANG VINH*

## Bài T9/514

*Cho các số thực dương $x, y$ thỏa mãn*
$$x < \sqrt{2}y, \quad x\sqrt{y^2 - \frac{x^2}{2}} = 2\sqrt{y^2 - \frac{x^2}{4}} + x.$$
*Tìm giá trị nhỏ nhất của biểu thức $P = x^2\sqrt{y^2 - \frac{x^2}{2}}$.*

**Lời giải.** Đặt $a = \sqrt{y^2 - \frac{x^2}{2}}$. Từ giả thiết ta suy ra $a > 0$ và
$$x \cdot a = 2\sqrt{a^2 + \frac{x^2}{4}} + x \Leftrightarrow x(a - 1) = 2\sqrt{a^2 + \frac{x^2}{4}}$$
$$\Leftrightarrow a > 1, \; x^2(a - 1)^2 = 4\left(a^2 + \frac{x^2}{4}\right) = 4a^2 + x^2$$
$$\Leftrightarrow x^2(a^2 - 2a) = 4a^2 \Leftrightarrow (x^2 - 4)a = 2x^2 \Leftrightarrow x > 2, \; a = \frac{2x^2}{x^2 - 4}.$$
Do đó
$$P = x^2\sqrt{y^2 - \frac{x^2}{2}} = x^2 \cdot \frac{2x^2}{x^2 - 4} = 2 \cdot \frac{((x^2 - 4) + 4)^2}{x^2 - 4} = 2 \cdot \frac{(x^2 - 8)^2 + 16(x^2 - 4)}{x^2 - 4} = 2 \cdot \frac{(x^2 - 8)^2}{x^2 - 4} + 32 \ge 32.$$
$$P = 32 \Leftrightarrow x^2 = 8, \; a = \frac{2x^2}{x^2 - 4} \Leftrightarrow x^2 = 8, \; y^2 = 20 \Leftrightarrow x = 2\sqrt{2}, \; y = 2\sqrt{5}.$$
Vậy giá trị nhỏ nhất của $P$ bằng $32$.

*Nhận xét:* Bài toán cực trị có ràng buộc trên có nhiều cách khác nhau. Cách giải trên thông qua đặt ẩn phụ $a$ để biểu diễn biểu thức $P$ theo $x$. Nhiều bạn đọc từ Hà Nội, Hà Tĩnh, Quảng Bình, Quảng Trị, Lâm Đồng, Bà Rịa – Vũng Tàu, Bình Định, Đồng Tháp, Sóc Trăng, Bến Tre, Cần Thơ có lời giải tốt. — *NGUYỄN MINH ĐỨC*

## Bài T10/514

*Cho $S = 1!2!\dots 100!$. Chứng minh rằng tồn tại số nguyên $k$ với $1 \le k \le 100$ sao cho thương $\frac{S}{k!}$ là số chính phương. Số $k$ như thế có là duy nhất hay không? (kí hiệu $n! = 1 \cdot 2 \cdot 3 \dots n$ với $n \in \mathbb{N}^*$ và quy ước $0! = 1$).*

**Lời giải** *(Dựa theo lời giải của bạn Lê Mỹ Duyên, 11 Toán 1, THPT chuyên Võ Nguyên Giáp, Quảng Bình và của tác giả bài toán).*

Ta có $\frac{S}{50!} = (2^{98} \cdot 3^{98} \cdot 4^{96} \dots 99^2) \cdot 2^{50}$. Do đó với $k = 50$ thì $\frac{S}{k!}$ là số chính phương. Giả sử tồn tại $k$, $1 \le k \le 100$ và $k \ne 50$ thỏa mãn điều kiện.

*Trường hợp 1:* $1 \le k < 50$. Ta có $\frac{S}{k!} = \frac{S}{50!} \cdot \frac{50!}{k!}$. Suy ra $\frac{50!}{k!}$ là số chính phương. Khi phân tích $50!$ ra thừa số nguyên tố thì $v_{47}(50!) = 1$. Do đó $k \ge 47$. Thử với $k = 47, 48, 49$ ta thấy $\frac{50!}{k!}$ không là số chính phương.

*Trường hợp 2:* $50 < k \le 100$. Ta có $\frac{k!}{50!} = \frac{S / 50!}{S / k!}$. Do đó $\frac{k!}{50!}$ là số chính phương (do $\frac{S}{50!}$ và $\frac{S}{k!}$ đều là số chính phương). Với $k = 51, 52$ thì $\frac{k!}{50!}$ không là số chính phương. Với $53 \le k \le 100$ ta thấy $\frac{k!}{50!}$ chia hết cho $53$ và $\frac{k!}{50!}$ không chia hết cho $53^2$ do đó $\frac{k!}{50!}$ không là số chính phương.

*Kết luận:* $k = 50$ là số duy nhất để $\frac{S}{k!}$ là số chính phương.

*Nhận xét:* Có ít bạn tham gia giải bài này, tất cả các bạn đều có lời giải đúng (Hà Tĩnh, Quảng Bình, Bà Rịa – Vũng Tàu, Bình Dương, Thừa Thiên Huế). — *ĐẶNG HÙNG THẮNG*

## Bài T11/514

*Cho hàm số $f(x)$ xác định và không là hàm hằng trên $\mathbb{R}$. Chứng minh rằng luôn tồn tại một số thực $a$, một tập $A$ khác rỗng là tập con thực sự của $\mathbb{R}$ và hai hàm số $g(x), h(x)$ thỏa mãn $g(x) \ge a, \forall x \in A$ và $h(x) < a, \forall x \in \overline{A}$ ($\overline{A} = \mathbb{R} \setminus A$) sao cho:*
$$f(x) = g(x) + h(x), \quad \forall x \in \mathbb{R}.$$

**Lời giải.** Vì $f(x)$ không là hàm hằng nên tồn tại $x_1, x_2$ ($x_1 \ne x_2$) sao cho $f(x_1) > f(x_2)$.

Đặt $a = \frac{f(x_1) + f(x_2)}{2}$. Xét các tập hợp:
$$A = \{x \in \mathbb{R} \mid f(x) \ge a\} \quad \text{và} \quad \overline{A} = \{x \in \mathbb{R} \mid f(x) < a\}.$$
Dễ thấy $x_1 \in A$, $x_2 \in \overline{A}$, $A \cup \overline{A} = \mathbb{R}$ và $A$ là tập con thực sự của $\mathbb{R}$.

Đặt
$$\lambda_A(x) = \begin{cases} 1 & \text{nếu } x \in A \\ 0 & \text{nếu } x \notin A \end{cases}; \qquad \lambda_{\overline{A}}(x) = \begin{cases} 1 & \text{nếu } x \in \overline{A} \\ 0 & \text{nếu } x \notin \overline{A}. \end{cases}$$
Xét các hàm số:
$$g(x) = f(x)\lambda_A(x), \qquad h(x) = f(x)\lambda_{\overline{A}}(x), \quad \forall x \in \mathbb{R}.$$
Ta có: $g(x) = f(x)\lambda_A(x) \ge a, \forall x \in A$; $h(x) = f(x)\lambda_{\overline{A}}(x) < a, \forall x \in \overline{A}$.

Ta sẽ kiểm tra: $f(x) = g(x) + h(x), \forall x \in \mathbb{R}$. Thật vậy:
- Xét trường hợp $x \in A$, ta có: $g(x) + h(x) = f(x)\lambda_A(x) + f(x)\lambda_{\overline{A}}(x) = f(x) \cdot 1 + f(x) \cdot 0 = f(x)$.
- Xét trường hợp $x \in \overline{A}$, ta có: $g(x) + h(x) = f(x)\lambda_A(x) + f(x)\lambda_{\overline{A}}(x) = f(x) \cdot 0 + f(x) \cdot 1 = f(x)$.

Vậy $f(x) = g(x) + h(x), \forall x \in \mathbb{R}$. Yêu cầu của bài toán được chứng minh.

*Nhận xét:* Đây là bài toán có sử dụng đến kiến thức về tập hợp, rất tiếc là không có bạn nào tham gia giải bài này. — *TRẦN HỮU NAM*

## Bài T12/514

*Cho tam giác $ABC$ nhọn. Hai điểm $M, N$ nằm trên cạnh $BC$ sao cho $M, N$ không trùng với $B, C$ đồng thời $BM = CN$. Đường thẳng qua $M$ vuông góc với $CA$, cắt đường thẳng $AB$ tại $F$. Đường thẳng qua $N$ vuông góc với $AB$, cắt đường thẳng $AC$ tại $E$. $MF$ cắt $NE$ tại $P$. Trên đường tròn ngoại tiếp tam giác $PEF$ lấy $Q$ sao cho $PQ \parallel BC$. Gọi $R$ là điểm đối xứng với $Q$ qua trung điểm của $BC$. Chứng minh rằng $AR \perp BC$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/518/figures/fig-08-t12.svg' | relative_url }}" alt="Hình vẽ Bài T12/514">
</figure>

**Lời giải.** Gọi $D, G, T$ theo thứ tự là trung điểm của $BC, EF, AQ$; $S$ là điểm đối xứng của $A$ qua $G$; $K, L$ thứ tự là hình chiếu của $F, E$ trên $BC$. Dễ thấy $AFSE$ là hình bình hành. Do đó:
$$FS \parallel AE \equiv AC; \qquad ES \parallel AF \equiv AB.$$
Kết hợp với $FP \perp AC; EP \perp AB$, suy ra $FP \perp FS; EP \perp ES$. Do đó $P, S, E, F$ cùng thuộc đường tròn đường kính $PS$. Từ đó, chú ý rằng $Q$ thuộc đường tròn $(PEF)$, suy ra $QP \perp QS$. Kết hợp với $QP \parallel BC$, suy ra $BC \perp QS$.

Vì $T, G$ theo thứ tự là trung điểm của $AQ, AS$ nên $TG \parallel QS$. Vậy $BC \perp TG$ $(1)$.

Vì $FB \equiv AB \perp NE; FK \perp BC \equiv NL$ nên $\widehat{BFK} = \widehat{ENL}$. Do đó các tam giác vuông $FKB, NLE$ đồng dạng. Tương tự các tam giác vuông $ELC, MKF$ đồng dạng. Chú ý rằng $MB = NC$; $DB = DC$, ta có:
$$\frac{KB}{CL} = \frac{KB}{KF} \cdot \frac{KF}{LC} = \frac{LE}{LN} \cdot \frac{KM}{LE} = \frac{KM}{LN} = \frac{KM - KB}{LN - CL} = \frac{MB}{NC} = 1 = \frac{DB}{DC} = \frac{DB + KB}{DC + LC} = \frac{DK}{DL}.$$
Kết hợp với $GF = GE$, suy ra $\frac{DK}{DL} = \frac{GF}{GE}$. Kết hợp với $FK \parallel EL \perp BC$, theo định lí Thales đảo, suy ra $GD \perp BC$ $(2)$.

Từ $(1)$ và $(2)$ suy ra $TD \perp BC$. Từ đó, chú ý rằng $TA = TQ; DR = DQ$, suy ra $AR \perp BC$.

*Nhận xét:* Bài toán này không khó nhưng chỉ có 7 bạn tham gia giải (từ Hà Nội, Thừa Thiên Huế, Bình Định, Sóc Trăng). Bạn Nguyễn Anh Tuấn (10T, THPT Chu Văn An, Hà Nội) cho lời giải khá gọn bằng cách sử dụng tích vô hướng để chứng minh $GD \perp BC$. — *NGUYỄN MINH HÀ*

## Bài L1/514

*Tại $O$ trên mặt nước có một nguồn phát sóng với tần số $f = 80\text{ Hz}$, tốc độ truyền sóng là $1,6\text{ m/s}$. Ba điểm $A, B, O$ nằm trên mặt nước tạo thành tam giác vuông tại $O$. Biết $OA = 9\text{ cm}$; $OB = 12\text{ cm}$. Xác định số điểm dao động cùng pha với $A$ trên đoạn $BA$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/518/figures/fig-08-l1.svg' | relative_url }}" alt="Hình vẽ Bài L1/514">
</figure>

**Lời giải.** Ta có $\lambda = \frac{160}{80} = 2\text{ cm}$. Đường cao tam giác $OAB$ hạ từ $O$ là $OH = 7,2\text{ cm}$.

Lại có $OA = 9\text{ cm} = 4,5\lambda$ nên sóng tại điểm $A$ dao động ngược pha với $O$.

Gọi $P$ là điểm thuộc cạnh $AB$ dao động ngược pha với $O$. Khi đó:
$$OP = \left(k + \frac{1}{2}\right)\lambda = \left(k + \frac{1}{2}\right)2.$$
- Xét khi điểm $P$ trên đoạn $AH$, ta thấy không có giá trị nguyên nào của $k$ thỏa mãn (ngoài điểm $A$ ứng với $k = 4$).
- Xét khi điểm $P$ trên đoạn $HB$, ta có:
$$OH \le OP \le OB \quad \text{hay} \quad 7,2 \le \left(k + \frac{1}{2}\right)2 \le 12.$$
Có hai giá trị nguyên của $k$ ($k = 4$ hoặc $k = 5$) thỏa mãn. Do vậy trên $AB$ có $2$ điểm dao động cùng pha với $A$ (không kể $A$).

*Bạn đọc giải đúng:* Cao Trung Hiếu (Hưng Yên), Nguyễn Trần Quốc Thái (Cần Thơ). — *NGUYỄN XUÂN QUANG*

## Bài L2/514

*Đoạn mạch điện $AB$ gồm hai đoạn mạch $AM$ và $MB$ nối tiếp nhau. Trên đoạn $AM$ chứa biến trở và cuộn cảm thuần, trên đoạn $MB$ chỉ chứa tụ điện. Đặt vào hai đầu $A, B$ một điện áp xoay chiều $u_{AB} = U\sqrt{2}\cos\left(100\pi t - \frac{\pi}{3}\right)\text{ (V)}$ và điều chỉnh biến trở sao cho công suất tiêu thụ trên đoạn mạch $AB$ đạt cực đại $P_{\max} = 45\text{ W}$. Biết rằng khi đó điện áp trên đoạn mạch $AM$ có biểu thức là $u_{AM} = 120\sqrt{2}\cos\left(100\pi t + \frac{\pi}{4}\right)\text{ (V)}$. Xác định giá trị điện dung của tụ điện.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/518/figures/fig-08-l2.svg' | relative_url }}" alt="Sơ đồ mạch điện và giản đồ vectơ Bài L2/514">
</figure>

**Lời giải.** Khi công suất tiêu thụ trên $AB$ cực đại thì:
$$R = |Z_L - Z_C|, \qquad \widehat{NAB} = 45^\circ.$$
Theo đề bài $\widehat{MAB} = 105^\circ$. Suy ra $\widehat{MAN} = 60^\circ$.
$$U_R = U_{AM}\cos\widehat{MAN} = 120\cos 60^\circ = 60\text{ V};$$
$$R = \frac{U_R^2}{P_{\max}} = 80\ \Omega;$$
$$U_L = U_{AM}\sin\widehat{MAN} = 120\sin 60^\circ = 60\sqrt{3}\text{ V};$$
$$U_C = U_L + U_R = 60(\sqrt{3} + 1)\text{ V};$$
$$\frac{Z_C}{R} = \frac{U_C}{U_R} = \sqrt{3} + 1.$$
Suy ra: $Z_C \approx 218,6\ \Omega$ và $C \approx 15\ \mu\text{F}$.

*Bạn đọc giải đúng:* Cao Trung Hiếu (Hưng Yên), Nguyễn Trần Quốc Thái (Cần Thơ). — *ĐINH THỊ THÁI QUỲNH*
