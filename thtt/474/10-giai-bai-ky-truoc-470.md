---
layout: thtt_article
title: "Giải bài kì trước (Các bài của Số 470 & T12/469)"
slug: 10-giai-bai-ky-truoc-470
section: "Giải bài kì trước"
author: "Việt Hải, Lê Mai, Vũ Đình Hòa, Nguyễn Thanh Hồng, Phạm Thị Bạch Ngọc, Nguyễn Minh Đức, Như Hoàng, Hồ Quang Vinh, Nguyễn Văn Mậu, Đặng Hùng Thắng, Trần Hữu Nam, Nguyễn Minh Hà, Nguyễn Xuân Quang, Đinh Thị Thái Quỳnh"
issue: 474
month: "12"
year: 2016
magazine_pages: "18–26"
pages: [20, 21, 22, 23, 24, 25, 26, 27, 28]
lang: vi
permalink: /thtt/474/10-giai-bai-ky-truoc-470/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/474/photos/header-giai-bai-ky-truoc.webp' | relative_url }}" alt="Chuyên mục Giải bài kì trước">
</figure>

## Bài T1/470
Tìm các số nguyên dương $x, y, z, t$ sao cho $38(xyzt + xy + xt + zt + 1) = 49(yzt + y + t)$.

**Lời giải.** Từ giả thiết suy ra:

$$38(zt + 1) = (49 - 38x)(yzt + y + t) \qquad (1)$$

$$\Leftrightarrow (zt + 1) = \left(\frac{49}{38} - x\right)(yzt + y + t).$$

Vì $y, z, t$ là các số nguyên dương nên $yzt + y + t > zt + 1 > 0$ $(*)$, do đó:

$$0 < \frac{49}{38} - x < 1 \Leftrightarrow \frac{11}{38} < x < \frac{49}{38}, \quad \text{suy ra } x = 1.$$

Thay vào $(1)$ được $38(zt + 1) = 11(yzt + y + t) \Leftrightarrow (38 - 11y)(zt + 1) = 11t$:

$$\Leftrightarrow \left(\frac{38}{11} - y\right)(zt + 1) = t \qquad (2)$$

Vì $zt + 1 > t > 0$ $(**)$ nên $0 < \dfrac{38}{11} - y < 1 \Leftrightarrow \dfrac{27}{11} < y < \dfrac{38}{11}$, suy ra $y = 3$. Thay vào $(2)$ được $5(zt + 1) = 11t \Leftrightarrow t(11 - 5z) = 5$, suy ra $z = 2$ và $t = 5$. Bài toán có một nghiệm là $(x; y; z; t) = (1; 3; 2; 5)$. $\square$

*Nhận xét.* Một số bạn biến đổi đến dạng liên phân số $1 + \dfrac{1}{3 + \dfrac{1}{2 + \dfrac{1}{5}}} = x + \dfrac{1}{y + \dfrac{1}{z + \dfrac{1}{t}}}$ rồi viết sự phân tích trên là duy nhất nhưng chưa chứng minh tính duy nhất đó; để chứng minh phải sử dụng các bất đẳng thức $(*), (**)$ nêu trên. *(Tòa soạn tuyên dương các bạn có lời giải đúng ở Hà Nội và Nghệ An.)* — **Việt Hải**

## Bài T2/470
Cho tam giác $ABC$ cân tại $A$. Điểm $M$ nằm trong tam giác sao cho $\widehat{AMB} > \widehat{AMC}$, điểm $N$ nằm giữa $A$ và $M$. Chứng minh rằng $\widehat{ANB} > \widehat{ANC}$.

**Lời giải.** Trước tiên với giả thiết $\widehat{AMB} > \widehat{AMC}$, ta sẽ chỉ ra $M$, và do đó cả $N$ đều nằm trong $\triangle HAB$ (h.2) trong đó $H$ là chân đường vuông góc kẻ từ $A$ đến cạnh $BC$.

Giả sử $M$ nằm trong $\triangle HAC$ (h.1). Gọi $P$ là giao điểm của $BM$ với $AH$ thì $MB = MP + PB = MP + PC > MC$, suy ra $\widehat{MBC} < \widehat{MCB} \Rightarrow \widehat{ABM} > \widehat{ACM}$, mà $\widehat{BAM} > \widehat{HAB} = \widehat{HAC} > \widehat{CAM}$, nên $\widehat{ABM} + \widehat{BAM} > \widehat{ACM} + \widehat{CAM} \Rightarrow \widehat{AMB} < \widehat{AMC}$ (trái với giả thiết). Vậy $M$ và $N$ đều nằm trong $\triangle HAB$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/474/figures/hinh-12-t2-470.svg' | relative_url }}" alt="Hình 1 và Hình 2 — Bài T2/470">
  <figcaption>Hình 1 &amp; Hình 2 (Bài T2/470)</figcaption>
</figure>

Tiếp theo, gọi $Q$ là điểm đối xứng với $N$ qua $AH$ (h.2), thì $AN = AQ$ và $\widehat{NAH} = \widehat{QAH} \Rightarrow \widehat{BAQ} = \widehat{CAN}$, kết hợp với $AB = AC$ ta có $\triangle NAC = \triangle QAB \text{ (c.g.c)} \Rightarrow \widehat{ANC} = \widehat{AQB}$.

Vì $N$ nằm trong $\triangle QAB$, nên $\widehat{AQB} < \widehat{ANB}$. Do đó $\widehat{ANB} > \widehat{ANC}$ (đpcm). $\square$

*Nhận xét.* Số lời giải gửi về Tòa soạn không nhiều. *(Tòa soạn tuyên dương các bạn có lời giải tốt ở Nghệ An, Quảng Ngãi, Phú Yên.)* — **Lê Mai**

## Bài T3/470
Tìm số $k$ lớn nhất sao cho tồn tại $k$ số nguyên dương không vượt quá $100$ có tính chất là không có hai số nào trong chúng mà số này là lũy thừa của số kia.

**Lời giải.** *Đáp số:* $k = 91$.

1) Tập hợp $91$ số nguyên dương $\{1, 11, 12, \dots, 100\}$ có tính chất là không có $2$ số nào trong chúng là lũy thừa của nhau, vì $11^2 > 100$.

2) Bây giờ ta chứng minh rằng trong một tập hợp $A$ gồm $92$ số nguyên dương tùy ý không vượt quá $100$ luôn có $2$ số là lũy thừa của nhau. Thật vậy, xét các tập hợp rời nhau:

$$A_1 = \{2, 32\},\; A_2 = \{3, 27\},\; A_3 = \{4, 16\},\; A_4 = \{5, 25\},\; A_5 = \{6, 36\},\; A_6 = \{7, 49\},\; A_7 = \{8, 64\},\; A_8 = \{9, 81\},\; A_9 = \{10, 100\}.$$

Giả sử $A$ không chứa $2$ số nào là lũy thừa của nhau, thì trong mỗi tập hợp trên, $A$ chỉ chứa nhiều lắm $1$ phần tử của nó, và do đó $|A| \le 100 - 9 = 91$, mâu thuẫn với giả thiết $|A| \ge 92$.

*Nhận xét.* Bài này nhiều bạn gửi lời giải, nhưng đa số giải sai hoặc không chỉ ra $91$ số thỏa mãn đầu bài. Chỉ có $4$ bạn ở Hà Nội giải chính xác. — **Vũ Đình Hòa**

## Bài T4/470
Cho tam giác $ABC$ vuông tại $A$ nội tiếp nửa đường tròn tâm $O$ đường kính $BC$. Hai tiếp tuyến vẽ từ $A$ và $B$ với nửa đường tròn cắt nhau tại $D$. Chứng minh rằng $DC$ đi qua trung điểm $I$ của đường cao $AH$ của tam giác $ABC$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/474/figures/hinh-13-t4-470.svg' | relative_url }}" alt="Minh họa Bài T4/470">
</figure>

**Lời giải.** Kéo dài $CA$ cắt $BD$ tại $K$, $M$ là giao điểm của $OD$ với $AB$. Theo tính chất hai tiếp tuyến cắt nhau, ta có $DA = DB$ và $DO$ là trung trực của $AB$. Suy ra $M$ là trung điểm của $AB$ và $DM \parallel AC$ (cùng vuông góc với $AB$).

Vậy $DM$ là đường trung bình của tam giác $ABK$, nên $D$ là trung điểm của $KB$. Áp dụng định lí Thales cho $\triangle CDK$ và $\triangle CDB$ ta có:

$$\frac{AI}{KD} = \frac{HI}{BD} \left(= \frac{CI}{CD}\right).$$

Suy ra $\dfrac{AI}{HI} = \dfrac{KD}{BD} = 1$, do đó $I$ là trung điểm của $AH$. Ta có điều phải chứng minh. $\square$

*Nhận xét.* Có nhiều bạn tham gia giải bài toán này và đa số cho lời giải đúng. Có thể lấy $L$ là giao điểm của $CA$ với tiếp tuyến tại $C$ của $(O)$, rồi sử dụng định lí Thales cho hình thang $BCLD$, hoặc có thể chứng minh bài toán trực tiếp bằng các tam giác đồng dạng. *(Tòa soạn tuyên dương nhiều bạn giải tốt ở Vĩnh Phúc, Phú Thọ, Hà Nội, Hải Dương, Thanh Hóa, Quảng Ngãi, Quảng Trị, Nghệ An, Vĩnh Long, Bình Thuận, Sơn La.)* — **Nguyễn Thanh Hồng**

## Bài T5/470
Tìm nghiệm nguyên dương của phương trình: $xyz = x + 2y + 3z - 5$ $(1)$.

**Lời giải.**

*Cách 1.*
- Với $x = 1$ thì $(1)$ có dạng $yz = 2y + 3z - 4 \Leftrightarrow (y - 3)(z - 2) = 2$.
  Do $y, z \in \mathbb{N}^*$ nên $y - 3 \ge -2$, $z - 2 \ge -1$ và $y - 3, z - 2$ là số nguyên. Ta có bảng sau:

| $y - 3$ | $1$ | $2$ | $-2$ |
|---|---|---|---|
| $z - 2$ | $2$ | $1$ | $-1$ |
| $y$ | $4$ | $5$ | $1$ |
| $z$ | $4$ | $3$ | $1$ |

Do đó $(x, y, z)$ là $(1, 4, 4); (1, 5, 3); (1, 1, 1)$.

- Với $x \ge 2$ thì từ $(1)$ suy ra $2y + 3z = x(yz - 1) + 5 \ge 2(yz - 1) + 5 \Leftrightarrow (1 - z)(2y - 3) \ge 0$ $(2)$.
  + Với $z = 1$ thì $(1)$ có dạng $xy = x + 2y - 2 \Leftrightarrow (y - 1)(x - 2) = 0 \Leftrightarrow \left[\begin{aligned} &y = 1 \\ &x = 2 \end{aligned}\right.$.
  + Với $z \ge 2$ thì $1 - z < 0$, từ $(2)$ suy ra $2y - 3 \le 0$, nên $y = 1$ (do $y \in \mathbb{N}^*$). Thay $y = 1$ vào $(1)$ được $xz = x + 3z - 3 \Leftrightarrow (z - 1)(x - 3) = 0 \Leftrightarrow x = 3$ (do $z \ge 2$).

Vậy các nghiệm nguyên dương $(x, y, z)$ của phương trình $(1)$ là: $(m, 1, 1); (1, 4, 4); (1, 5, 3); (2, n, 1); (3, 1, p)$ với $m, n, p$ là các số nguyên dương tùy ý.

*Cách 2.* Đặt $x = 1 + a; y = 1 + b; z = 1 + c$ ($a, b, c \in \mathbb{N}$). Thay vào $(1)$ và biến đổi dẫn đến:

$$abc + ab + bc + ca = b + 2c \qquad (3)$$

- Với $a = 0$ thì $(3)$ có dạng $bc = b + 2c \Leftrightarrow (b - 2)(c - 1) = 2$. Do $b, c \in \mathbb{N}$ nên $b - 2 \ge -2$, $c - 1 \ge -1$, lập bảng $(b - 2, c - 1) \in \{(1, 2), (2, 1), (-2, -1)\}$ được $(b, c) \in \{(3, 3), (4, 2), (0, 0)\}$, tức $(x, y, z) \in \{(1, 4, 4); (1, 5, 3); (1, 1, 1)\}$.
- Với $a = 1$ thì $(3)$ có dạng $bc + b + bc + c = b + 2c \Leftrightarrow c(2b - 1) = 0 \Leftrightarrow c = 0$ (do $2b - 1 \neq 0$). Do đó $(x, y, z) = (2, 1 + b, 1)$.
- Với $a \ge 2$ thì từ $(3)$ suy ra $2bc + 2b + 2c + bc \le b + 2c \Leftrightarrow b(1 + 3c) \le 0 \Leftrightarrow b = 0$ (do $1 + 3c \neq 0$). Thay $b = 0$ vào $(3)$ ta được $ac = 2c \Leftrightarrow \left[\begin{aligned} &c = 0 \\ &a = 2 \end{aligned}\right.$. Do đó $(x, y, z)$ là $(1 + a, 1, 1), (3, 1, 1 + c)$.

Vậy các nghiệm nguyên dương $(x, y, z)$ của phương trình $(1)$ là $(1 + a, 1, 1); (1, 4, 4); (1, 5, 3); (2, 1 + b, 1); (3, 1, 1 + c)$ với $a, b, c \in \mathbb{N}$. $\square$

*Nhận xét.* Đa số các bạn tham gia gửi bài đều giải theo một trong hai cách trên. Một số bạn nhầm lẫn cho rằng vai trò $x, y, z$ là như nhau nên đã giả sử $x \le y \le z$ và tìm còn thiếu nghiệm. *(Tòa soạn tuyên dương các bạn giải tốt ở Hà Nội, Vĩnh Phúc, Nghệ An.)* — **Phạm Thị Bạch Ngọc**

## Bài T6/470
Cho $a, b, c$ là các số thực thỏa mãn $|a + b| + |b + c| + |c + a| = 8$. Tìm giá trị lớn nhất, giá trị nhỏ nhất của biểu thức $P = a^2 + b^2 + c^2$.

**Lời giải.** *Giá trị nhỏ nhất.* Với $x, y, z$ là các số thực bất kì ta có:

$$3(x^2 + y^2 + z^2) - (x + y + z)^2 = (x - y)^2 + (y - z)^2 + (z - x)^2 \ge 0.$$

Do đó:

$$3P = 3(a^2 + b^2 + c^2) = 3(|a|^2 + |b|^2 + |c|^2) \ge (|a| + |b| + |c|)^2 = \left(\frac{|a| + |b|}{2} + \frac{|b| + |c|}{2} + \frac{|c| + |a|}{2}\right)^2$$

$$\ge \left(\frac{|a + b| + |b + c| + |c + a|}{2}\right)^2 = 16.$$

Suy ra $P \ge \dfrac{16}{3}$. Đẳng thức xảy ra $\Leftrightarrow |a| = |b| = |c|$, các số $a, b, c$ cùng dấu $\Leftrightarrow a = b = c = \pm\dfrac{4}{3}$. Vậy giá trị nhỏ nhất của $P$ bằng $\dfrac{16}{3}$.

*Giá trị lớn nhất.* Áp dụng tính chất của giá trị tuyệt đối ta có:

$$8 = |a + b| + |b + c| + |c + a| \ge |a + b + b + c - c - a| = 2|b| \Rightarrow 4 \ge |b|.$$

Tương tự $4 \ge |c|, 4 \ge |a|$. Do đó $P = a^2 + b^2 + c^2 \le 4^2 \cdot 3 = 48$. Đẳng thức xảy ra khi và chỉ khi $|a| = |b| = |c| = 4$, $|a + b| + |b + c| + |c + a| = 8 \Leftrightarrow (a, b, c)$ là hoán vị hoặc của ba số $(4, 4, -4)$ hoặc của ba số $(4, -4, -4)$. Vậy giá trị lớn nhất của $P$ bằng $48$. $\square$

*Nhận xét.* Bài toán có giá trị tuyệt đối trên thuộc dạng cơ bản. *(Tòa soạn tuyên dương nhiều học sinh có lời giải tốt trên cả nước.)* — **Nguyễn Minh Đức**

## Bài T7/470
Giải hệ phương trình $\begin{cases} x = 2^{1 - y} \\ y = 2^{1 - x} \end{cases}$.

**Lời giải.** Điều kiện: $x > 0, y > 0$. Ta chứng minh hệ phương trình có nghiệm duy nhất $x = y = 1$. Giả sử trái lại $(x; y) \neq (1; 1)$ là một nghiệm nào đó của hệ. Từ các phương trình của hệ ta thấy nếu $x > 1$ thì $y < 1$ và ngược lại. Do đó, không mất tính tổng quát giả sử $x > 1$. Khi đó $0 < y < 1$ và ta có $1 < x < 2$.

Từ hai phương trình của hệ ta suy ra $x\cdot 2^{1 - x} = y\cdot 2^{1 - y}$ hay $f(x) = f(y)$ với $f(t) = t\cdot 2^{1 - t}$. Xét hàm $f(t)$ trên đoạn $[0; 2]$, ta có $f'(t) = 2^{1 - t}(1 - t\ln 2)$. Hàm số tăng trên khoảng $\left(0; \dfrac{1}{\ln 2}\right)$ và giảm trên khoảng $\left(\dfrac{1}{\ln 2}; 2\right)$. Ngoài ra $f(0) = 0$, $f(1) = f(2) = 1$. Từ đó suy ra $f(t) < 1$ với $0 < t < 1$; $f(t) > 1$ với $1 < t < 2$. Vì $0 < y < 1 < x < 2$ nên khi đó $f(y) < 1 < f(x)$: mâu thuẫn. Vậy điều giả sử trên là sai, nghĩa là hệ phương trình có nghiệm duy nhất $x = y = 1$. $\square$

*Nhận xét.* Đa số các bạn đều chứng minh tính duy nhất của nghiệm bằng cách xét tính đồng biến hoặc nghịch biến của hàm số. Tuy nhiên do cách đặt hàm số không khéo nên lời giải của một số bạn còn dài. Một số bạn còn bị nhầm khi tính đạo hàm của hàm mũ. *(Tòa soạn tuyên dương các bạn có lời giải ngắn gọn.)* — **Như Hoàng**

## Bài T8/470
Cho tam giác $ABC$ không có góc tù. Chứng minh bất đẳng thức:

$$\cos A \cos B + \cos B \cos C + \cos C \cos A > 2\sqrt{\cos A \cos B \cos C} \qquad (1)$$

**Lời giải.**

*Trường hợp 1.* Tam giác $ABC$ vuông. Không mất tính tổng quát, giả sử $\widehat{BAC} = 90^\circ$. Khi đó $(1) \Leftrightarrow \cos B \cos C > 0$ (bất đẳng thức này đúng, vì $\widehat{B}, \widehat{C}$ là các góc nhọn).

*Trường hợp 2.* Tam giác $ABC$ nhọn. Ta thấy:

$$\frac{\tan C}{\tan A + \tan B} = \frac{\cos A \cos B \sin C}{\sin(A + B)\cos C} = \frac{\cos A \cos B}{\cos C}.$$

Tương tự: $\dfrac{\cos A \cos C}{\cos B} = \dfrac{\tan B}{\tan A + \tan C}$; $\dfrac{\cos B \cos C}{\cos A} = \dfrac{\tan A}{\tan B + \tan C}$.

Đặt $x = \tan A, y = \tan B, z = \tan C$ ($x, y, z > 0$).

$$(1) \Leftrightarrow \sqrt{\frac{\cos A \cos B}{\cos C}} + \sqrt{\frac{\cos A \cos C}{\cos B}} + \sqrt{\frac{\cos B \cos C}{\cos A}} > 2 \Leftrightarrow \sqrt{\frac{x}{y + z}} + \sqrt{\frac{y}{x + z}} + \sqrt{\frac{z}{x + y}} > 2 \qquad (2)$$

Áp dụng bất đẳng thức Cauchy cho hai số dương, ta có:

$$\sqrt{\frac{x}{y + z}} = \frac{2x}{2\sqrt{x(y + z)}} \ge \frac{2x}{x + y + z}.$$

Tương tự: $\sqrt{\dfrac{y}{x + z}} \ge \dfrac{2y}{x + y + z}$; $\sqrt{\dfrac{z}{x + y}} \ge \dfrac{2z}{x + y + z}$. Từ đó $\sqrt{\dfrac{x}{y + z}} + \sqrt{\dfrac{y}{x + z}} + \sqrt{\dfrac{z}{x + y}} \ge 2$. Đẳng thức xảy ra khi và chỉ khi $x = y + z; y = x + z; z = x + y \Leftrightarrow x + y + z = 0$ (trái với điều kiện). Tóm lại bất đẳng thức $(2)$ đúng, suy ra bất đẳng thức $(1)$ đúng (đpcm). $\square$

*Nhận xét.* *(Tòa soạn tuyên dương các bạn có lời giải tốt hơn cả trong nước và bạn đọc quốc tế Kevin Soto Palacios.)* — **Hồ Quang Vinh**

## Bài T9/470
Cho $n$ số thực không âm $x_i, i = 1, 2, \dots, n$ thỏa mãn $x_1 + x_2 + \dots + x_n = 1$. Chứng minh rằng:

$$\frac{1}{n}\left(\frac{x_1}{1 + x_1} + \frac{x_2}{1 + x_2} + \dots + \frac{x_n}{1 + x_n}\right) < \frac{x_1^2}{1 + x_1^2} + \frac{x_2^2}{1 + x_2^2} + \dots + \frac{x_n^2}{1 + x_n^2} \qquad (1)$$

**Lời giải.** *(Theo đa số các bạn)*

*Cách 1.* (Sử dụng bất đẳng thức Chebyshev). Không mất tính tổng quát, từ giả thiết có thể giả sử $1 \ge x_1 \ge x_2 \ge \dots \ge x_n \ge 0$. Khi đó, với $i < j$ thì:

$$\frac{x_i}{x_i^2 + 1} \ge \frac{x_j}{x_j^2 + 1} \Leftrightarrow (x_i - x_j)(1 - x_i x_j) \ge 0, \quad \text{hiển nhiên.}$$

Vậy nên $\dfrac{x_1}{x_1^2 + 1} \ge \dfrac{x_2}{x_2^2 + 1} \ge \dots \ge \dfrac{x_n}{x_n^2 + 1}$. Áp dụng bất đẳng thức Chebyshev cho hai dãy cùng chiều, ta được:

$$n\left(x_1\cdot\frac{x_1}{x_1^2 + 1} + x_2\cdot\frac{x_2}{x_2^2 + 1} + \dots + x_n\cdot\frac{x_n}{x_n^2 + 1}\right) \ge \left(\sum_{k=1}^n x_k\right)\left(\sum_{k=1}^n \frac{x_k}{x_k^2 + 1}\right) = \sum_{k=1}^n \frac{x_k}{x_k^2 + 1} \qquad (2)$$

Mặt khác, vì $0 \le x_k \le 1$ nên $\dfrac{x_k}{x_k^2 + 1} \ge \dfrac{x_k}{x_k + 1}$, $k = 1, 2, \dots, n$. Dấu đẳng thức xảy ra khi $x_k \in \{0, 1\}$. Suy ra $\displaystyle\sum_{k=1}^n \frac{x_k}{x_k^2 + 1} \ge \sum_{k=1}^n \frac{x_k}{x_k + 1}$ $(3)$.

Từ $(2)$ và $(3)$ suy ra $(1)$. Dấu đẳng thức ở $(3)$ xảy ra khi có $1$ phần tử $x_k = 1$, các phần tử còn lại bằng $0$, điều này dẫn đến dấu đẳng thức không xảy ra ở $(1)$ (với $n \ge 2$; riêng $n = 1$ thì vế trái bằng vế phải bằng $\dfrac{1}{2}$).

*Cách 2.* Sử dụng bất đẳng thức Schwarz, ta có:

$$\sum_{k=1}^n \frac{x_k}{x_k + 1} = n - \sum_{k=1}^n \frac{1}{x_k + 1} \le n - \frac{n^2}{n + \sum_{k=1}^n x_k} = n - \frac{n^2}{n + 1} = \frac{n}{n + 1} \qquad (*)$$

và

$$\sum_{k=1}^n \frac{x_k^2}{x_k^2 + 1} \ge \sum_{k=1}^n \frac{x_k^2}{x_k + 1} \ge \frac{\left(\sum_{k=1}^n x_k\right)^2}{n + \sum_{k=1}^n x_k} = \frac{1}{n + 1} \qquad (**)$$

Từ $(*)$ và $(**)$ suy ra đpcm. $\square$

*Nhận xét.* Đây là dạng toán về chứng minh bất đẳng thức có thể giải bằng nhiều cách (quy nạp, khảo sát hàm số,...). *(Tòa soạn tuyên dương nhiều bạn có lời giải đúng.)* — **Nguyễn Văn Mậu**

## Bài T10/470
*(Trong báo in nhầm thành Bài T10/147)* Một số tự nhiên được gọi là $k$-success nếu tổng các chữ số của nó bằng $k$. Gọi $a_{ik}$ là số các số $k$-success có $i$ chữ số. Tính tổng $\displaystyle\sum_{k=1}^m \sum_{i=1}^n a_{ik}$.

**Lời giải.** *(Của bạn Lê Thành Lâm, 10T1, THPT chuyên Lương Văn Chánh, Phú Yên).* Để giải bài toán ta sử dụng bổ đề sau đây (khá quen thuộc với các bạn học chuyên).

*Bổ đề:* Cho $m, n \in \mathbb{N}^*$. Số nghiệm nguyên không âm của phương trình $x_1 + \dots + x_n = m$ là $C_{m+n-1}^{n-1}$.

Nếu $m > 9n$ ta có $\displaystyle\sum_{k=1}^m \sum_{i=1}^n a_{ik} = \sum_{k=1}^{9n} \sum_{i=1}^n a_{ik}$.

Xét trường hợp $m \le 9n$: Các số thỏa mãn điều kiện là các số có $i$ chữ số ($1 \le i \le n$) và tổng các chữ số của chúng không vượt quá $m$. Tức là các số có dạng $\overline{x_1 x_2 \dots x_n}$ ($0 \le x_i \le 9, 1 \le i \le n$) sao cho $1 \le x_1 + \dots + x_n \le m$.

Do $1 \le \displaystyle\sum_{i=1}^n x_i \le m$ nên $\exists\, x_{n+1} \in \mathbb{Z}$ ($0 \le x_{n+1} \le m - 1$) sao cho $\displaystyle\sum_{i=1}^{n+1} x_i = m$. Đặt:

$$A = \left\{(x_1, \dots, x_n) \;\middle|\; \sum_{i=1}^{n+1} x_i = m;\; 0 \le x_i \le 9, i = 1, \dots, n;\; x_{n+1} \ge 0\right\}.$$

Vậy $\displaystyle\sum_{k=1}^m \sum_{i=1}^n a_{ik} = |A| - 1$ (ta bỏ đi trường hợp $x_1 = \dots = x_n = 0, x_{n+1} = m$).

Đặt $S = \left\{(x_1, \dots, x_n, x_{n+1}) \;\middle|\; \displaystyle\sum_{i=1}^{n+1} x_i = m,\; x_i \ge 0\right\}$, $A_j = \left\{(x_1, \dots, x_{n+1}) \;\middle|\; \displaystyle\sum_{i=1}^{n+1} x_i = m;\; x_i \ge 0;\; x_j \ge 10\right\}$ ($j = \overline{1, n}$) và $q = \left[\dfrac{m}{10}\right] \le \left[\dfrac{m}{9}\right] \le n$.

Ta có $\displaystyle\bigcap_{i=1}^k A_i = \varnothing,\; \forall k \ge q + 1$, và $S = A \cup \bigcup_{i=1}^n A_i$, $A \cap A_i = \varnothing$ ($i = 1, \dots, n$). Theo nguyên lý bù trừ:

$$|A| = |S| - \left|\bigcup_{i=1}^n A_i\right| = |S| + \sum_{k=1}^q (-1)^k \sum_{1 \le j_1 < \dots < j_k \le n} \left|\bigcap_{r=1}^k A_{j_r}\right| \qquad (1)$$

Theo bổ đề $|S| = C_{m+n}^n$. Với mỗi $k \le q$, để tính $\left|\displaystyle\bigcap_{i=1}^k A_i\right|$ ta đặt $y_i = x_i - 10$ ($i = 1, \dots, k$), dẫn đến phương trình $\displaystyle\sum_{i=1}^k y_i + \sum_{j=k+1}^{n+1} x_j = m - 10k$. Theo bổ đề, $\left|\displaystyle\bigcap_{i=1}^k A_i\right| = C_{(m - 10k) + n}^n$, và tổng theo mọi bộ $k$ chỉ số bằng $C_n^k C_{(m - 10k) + n}^n$.

Thành thử:

$$\sum_{k=1}^m \sum_{i=1}^n a_{ik} = |A| - 1 = C_{m+n}^n + \sum_{i=1}^q (-1)^i C_n^i C_{(m - 10i) + n}^n - 1 = \sum_{i=0}^q (-1)^i C_n^i C_{(m - 10i) + n}^n - 1.$$

Kết hợp hai trường hợp $m > 9n$ và $m \le 9n$ ta có:

$$\sum_{k=1}^m \sum_{i=1}^n a_{ik} = \sum_{i=0}^q (-1)^i C_n^i C_{(M - 10i) + n}^n - 1, \quad \text{ở đó } M = \min\{m, 9n\},\; q = \left[\frac{\min\{m, 9n\}}{10}\right]. \quad \square$$

*Nhận xét.* Đây là một bài toán tổ hợp rất khó nên chỉ có duy nhất bạn Lâm tham gia giải. — **Đặng Hùng Thắng**

## Bài T11/470
Tìm tất cả các bộ ba $(x; y; p)$ gồm hai số nguyên không âm $x, y$ và số nguyên tố $p$ thỏa mãn $p^x - y^p = 1$ $(1)$. *(Trong đề bài gốc hỏi số nguyên dương; lời giải xét cả trường hợp $x = 0$ hoặc $y = 0$.)*

**Lời giải.** *(Theo đa số các bạn)* Ta thấy:
- Với $x = 0 \Rightarrow y = 0$, $p$ là số nguyên tố tùy ý.
- Với $y = 0 \Rightarrow x = 0$, $p$ là số nguyên tố tùy ý.
- Với $x, y > 0$, xét hai trường hợp:

1) Khi $p = 2$ thì $(1)$ có dạng $2^x - 2 = y^2 - 1 = (y - 1)(y + 1)$, suy ra $(y - 1)(y + 1)$ chia hết cho $2$. Do $y - 1$ và $y + 1$ cùng tính chẵn lẻ nên $(y - 1)(y + 1)$ chia hết cho $4$, kéo theo $2^x - 2$ chia hết cho $4$. Do đó $x = 1$ và suy ra $y = 1$. Bộ $(x; y; p) = (1, 1, 2)$ thỏa mãn $(1)$.

2) Khi $p > 2$ thì $p$ là số nguyên tố lẻ và $y > 1$. Khi đó, viết $(1)$ dưới dạng:

$$p^x = y^p + 1 = (y + 1)T, \quad T = y^{p-1} - y^{p-2} + \dots - y + 1 > 1 \qquad (2)$$

Từ $(2)$ suy ra $(y + 1)$ chia hết cho $p$.
- i) Nếu $y + 1 = p$ thì từ $(1)$ suy ra $p^x - (p - 1)^p = 1$ $(3)$.
  + Ta thấy $x = 1$ thì $(p - 1)^p = p - 1$, không xảy ra.
  + Xét $x = 2$ thì từ $(1)$ suy ra $p^2 = (p - 1)^p + 1 \Leftrightarrow (p - 1)^p = (p - 1)(p + 1)$ nên $2$ chia hết cho $p - 1$. Do đó $p = 3$ và $y = 2$. Ta được bộ $(x; y; p) = (2; 2; 3)$ thỏa mãn.
  + Xét $x \ge 3$ thì từ $(3)$ suy ra $(p - 1)^p + 1$ chia hết cho $p^3$. Điều này không xảy ra vì $(p - 1)^p + 1 = p^p - C_p^1 p^{p-1} + \dots + C_p^{p-3} p^3 - C_p^2 p^2 + p^2$ chỉ chia hết cho $p^2$.
- ii) Nếu $\begin{cases} y + 1 = p^k \\ T = p^{x - k},\; x > k \in \mathbb{N}^* \end{cases}$ thì do $y \equiv -1 \pmod{p^k}$ nên $y^{p-1} - y^{p-2} + \dots - y + 1 \equiv p \pmod{p^k}$. Suy ra $p^{x - k} = p < y + 1$, vô lí vì $T = p^{x - k} > y + 1$.

Vậy các bộ số $(x; y; p)$ thỏa mãn $(1)$ là $(1; 1; 2), (2; 2; 3)$ (và $(0; 0; p)$ với $p$ là số nguyên tố tùy ý nếu xét $x, y \in \mathbb{N}$). $\square$

*Nhận xét.* Nhiều bạn đã biết sử dụng định lí nhỏ Fermat, bổ đề LTE để lời giải gọn gàng hơn. *(Tòa soạn tuyên dương các bạn có lời giải ngắn gọn.)* — **Trần Hữu Nam**

## Bài T12/469
Cho tam giác $ABC$, $H$ là một điểm trong tam giác sao cho $\widehat{ABH} = \widehat{ACH}$. Một đường tròn đi qua $B$ và $C$ cắt đường tròn đường kính $AH$ tại hai điểm phân biệt $X, Y$. $AH$ cắt $BC$ tại $D$. Gọi $K$ là chân đường vuông góc vẽ từ $D$ xuống $XY$. Chứng minh rằng $\widehat{BKD} = \widehat{CKD}$.

**Lời giải.**

*Bổ đề 1.* Nếu bốn điểm $A, B, C, D$ cùng thuộc đường tròn $(O)$ và $AB, AC, AD$ theo thứ tự cắt $CD, DB, BC$ tại $P, Q, R$ thì $O$ là trực tâm tam giác $PQR$.

*Bổ đề 2.* Cho bốn điểm $A, B, C, D$ cùng thuộc đường tròn $(O)$ và $AB, AC, AD$ theo thứ tự cắt $CD, DB, BC$ tại $P, Q, R$. Nếu $K$ là giao điểm của $OQ$ và $PR$ thì bốn điểm $A, D, P, K$ cùng thuộc một đường tròn. *(Bạn đọc tự chứng minh.)*

*Trở lại giải bài toán T12.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/474/figures/hinh-14-t12-469.svg' | relative_url }}" alt="Minh họa Bài T12/469">
</figure>

Bỏ qua trường hợp đơn giản $AB = AC$. Kí hiệu $E = BH \cap AC$; $F = CH \cap AB$.

Gọi $(O), (O_1), (O_2)$ theo thứ tự là đường tròn chứa các bộ bốn điểm $(B, C, E, F)$; $(B, C, X, Y)$; $(A, H, X, Y)$; $S = BC \cap EF$; $Z = SH \cap AO$; $T = SA \cap OH$. Vì $\widehat{ABE} = \widehat{ABH} = \widehat{ACH} = \widehat{ACF}$ nên bốn điểm $B, C, E, F$ cùng thuộc một đường tròn. Từ đó, áp dụng bổ đề 1 cho bốn điểm $B, C, E, F$, suy ra $\widehat{AZH} = \widehat{ATH} = 90^\circ$.

Vậy $Z, T$ cùng thuộc đường tròn đường kính $AH$. Áp dụng bổ đề 2 cho bốn điểm $B, C, E, F$, suy ra bốn điểm $A, B, C, T$ cùng thuộc một đường tròn.

Vậy $\mathcal{P}_{S/(O_1)} = \overline{SA}\cdot\overline{ST} = \overline{SB}\cdot\overline{SC} = \mathcal{P}_{S/(O_2)}$. Điều đó có nghĩa là $S$ thuộc $XY$ $(1)$.

Vì $AD, BE, CF$ đồng quy nên $K(BCDS) = (BCDS) = -1$ $(2)$.

Từ $(1)$ và $(2)$, chú ý rằng $KD \perp KS$, suy ra $\widehat{BKD} = \widehat{CKD}$. $\square$

*Nhận xét.* Bài toán này không khó, khá nhiều bạn tham gia giải. *(Tòa soạn tuyên dương các bạn có lời giải tương đối tốt.)* — **Nguyễn Minh Hà**

## Bài L1/470
Đặt điện áp $u = 400\cos 100\pi t\text{ (V)}$ vào hai đầu đoạn mạch mắc nối tiếp gồm cuộn cảm thuần có độ tự cảm $L$, điện trở $R$ và tụ điện có điện dung $C$ thay đổi được. Khi $C = C_1 = \dfrac{10^{-3}}{8\pi}\text{ F}$ hoặc $C = \dfrac{2}{3}C_1$ thì công suất của đoạn mạch có cùng giá trị. Khi $C = C_2 = \dfrac{10^{-3}}{15\pi}\text{ F}$ hoặc $C = 0{,}5C_2$ thì điện áp hiệu dụng giữa hai đầu tụ điện có cùng giá trị. Khi nối một ampe kế xoay chiều (lí tưởng) với hai đầu tụ điện thì số chỉ của ampe kế là bao nhiêu?

**Lời giải.** Khi $Z_{C_1} = 80\;\Omega, Z_{C_2} = 120\;\Omega$ thì công suất của mạch có cùng giá trị nên:

$$Z_{C_1} + Z_{C_2} = 2Z_L \Rightarrow Z_L = 100\;\Omega.$$

Khi $Z_{C_3} = 150\;\Omega, Z_{C_4} = 300\;\Omega$ thì điện áp hiệu dụng hai đầu tụ điện có cùng giá trị nên:

$$\frac{1}{Z_{C_3}} + \frac{1}{Z_{C_4}} = \frac{1}{Z_{C_0}} \Rightarrow Z_{C_0} = 200\;\Omega.$$

Lại có $Z_{C_0} = \dfrac{R^2 + Z_L^2}{Z_L} \Rightarrow R = 100\;\Omega$.

Khi $C$ bị nối tắt bằng ampe kế lí tưởng thì số chỉ của nó bằng:

$$I = \frac{U}{\sqrt{R^2 + Z_L^2}} = \frac{200\sqrt{2}}{\sqrt{100^2 + 100^2}} = 2\text{ (A)}. \quad \square$$

*Nhận xét.* *(Tòa soạn tuyên dương các bạn có lời giải đúng ở Hưng Yên, Nam Định, Bạc Liêu.)* — **Nguyễn Xuân Quang**

## Bài L2/470
Trên một khu đất rộng và bằng phẳng, một em bé ném đi một viên sỏi. Xác định góc ném để đoạn đường viên sỏi bay đi trong không khí là lớn nhất. Bỏ qua mọi ma sát, chiều cao em bé không đáng kể.

**Lời giải.** Phương trình chuyển động của viên sỏi:

$$\begin{cases} x = (v\cos\alpha)t \\ y = (v\sin\alpha)t - \dfrac{gt^2}{2} \end{cases} \Rightarrow \begin{cases} dx = v\cos\alpha\,dt \\ dy = (v\sin\alpha - gt)\,dt \end{cases}$$

Thời gian để viên sỏi đạt $h_{\max}$ là $t = \dfrac{v\sin\alpha}{g}$. Suy ra chiều dài quỹ đạo viên sỏi:

$$L = 2\int_0^{\frac{v\sin\alpha}{g}} \sqrt{(v\cos\alpha)^2 + (v\sin\alpha - gt)^2}\,dt = 2v\cos\alpha \int_0^{\frac{v\sin\alpha}{g}} \sqrt{1 + \left(\tan\alpha - \frac{gt}{v\cos\alpha}\right)^2}\,dt.$$

Đổi biến $k = \tan\alpha - \dfrac{gt}{v\cos\alpha} \Rightarrow dt = -\dfrac{v\cos\alpha}{g}\,dk$. Đổi cận: $t = 0 \Rightarrow k = \tan\alpha$; $t = \dfrac{v\sin\alpha}{g} \Rightarrow k = 0$.

$$\Rightarrow L = \frac{2v^2\cos^2\alpha}{g}\int_0^{\tan\alpha} \sqrt{1 + k^2}\,dk = \frac{v^2\cos^2\alpha}{g}\left[k\sqrt{1 + k^2} + \ln\left|k + \sqrt{1 + k^2}\right|\right]_0^{\tan\alpha}$$

$$\Rightarrow L = \frac{v^2}{g}\left[\sin\alpha + \cos^2\alpha \cdot \ln\left(\frac{\sin\alpha + 1}{\cos\alpha}\right)\right].$$

Lấy đạo hàm của hàm $L$ theo $\alpha$, ta được:

$$L'(\alpha) = \frac{v^2}{g}\cdot 2\cos\alpha\left[1 - \sin\alpha\cdot\ln\left(\frac{\sin\alpha + 1}{\cos\alpha}\right)\right].$$

$$L'(\alpha) = 0 \Leftrightarrow 1 - \sin\alpha\cdot\ln\left(\frac{\sin\alpha + 1}{\cos\alpha}\right) = 0 \Rightarrow \alpha_c \approx 56^\circ 27'57''. \quad \square$$

*Nhận xét.* Rất tiếc không có bạn nào có lời giải đúng cho đề ra kì này. — **Đinh Thị Thái Quỳnh**
