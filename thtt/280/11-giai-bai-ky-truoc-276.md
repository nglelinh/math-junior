---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 276)"
slug: "11-giai-bai-ky-truoc-276"
section: "Giải bài kì trước"
author: ""
issue: 280
month: "10"
year: 2000
magazine_pages: "14–21"
pages: "14–21"
lang: vi
permalink: /thtt/280/11-giai-bai-ky-truoc-276/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/280/photos/banner-giai-bai-ky-truoc.webp' | relative_url }}" alt="Giải bài kì trước">
</figure>

## Bài T1/276

**Đề bài.** Lập dãy số nguyên $(a_n)$ ($n = 1, 2, 3, \dots$) như sau: $a_1 = 2$; số $a_n$ bằng tổng các lũy thừa bậc $10$ của tất cả các chữ số của số $a_{n-1}$ với mọi $n = 2, 3, \dots$ Chứng minh rằng trong dãy số đó tồn tại $2$ số bằng nhau.

**Lời giải** *(của Vũ Đình Thế, 9A, THCS Phả Lại, Chí Linh, Hải Dương)*.

Ta có $a_1 = 2$, $a_2 = 2^{10} = 1024$, $a_3 = 1^{10} + 0^{10} + 2^{10} + 4^{10} \le 4\cdot 9^{10}$. Ta sẽ chứng minh rằng mọi số trong dãy đều nhỏ hơn $10^{11}$.

Thật vậy, với $a_1, a_2, a_3$ đều đúng. Giả sử đúng với $k$ ($k \ge 1$), nghĩa là $a_k = \overline{c_m c_{m-1} \dots c_1} < 10^{11}$ thì $c_m 10^{m-1} \le a_k < 10^{11}$ nên $m \le 11$. Từ đó:
$$a_{k+1} = c_m^{10} + c_{m-1}^{10} + \dots + c_1^{10} \le 11\cdot 9^{10} < 99\cdot 10^9 < 10^{11},$$
nghĩa là mệnh đề cũng đúng với $k + 1$. Theo nguyên lí quy nạp kết luận được $a_n < 10^{11}$ với mọi $n = 1, 2, 3, \dots$

Nếu lấy $10^{11}$ số trong dãy số $a_n$ thì vì dãy số này chỉ lấy không quá $10^{11} - 1$ giá trị nên trong $10^{11}$ số phải có ít nhất hai số bằng nhau. *(TỐ NGUYÊN)*

## Bài T2/276

**Đề bài.** Đa thức $P(x)$ bậc $4$ có hệ số bậc cao nhất là $1$ và thỏa mãn $P(1) = 3$, $P(3) = 11$, $P(5) = 27$. Tính giá trị của $P(-2) + 7P(6)$.

**Lời giải.** Nhận xét rằng $f(x) = x^2 + 2$ thỏa mãn điều kiện $f(1) = 3$, $f(3) = 11$ và $f(5) = 27$. Suy ra đa thức $Q(x) = P(x) - x^2 - 2$ là đa thức bậc $4$ có $3$ nghiệm $x = 1$, $x = 3$ và $x = 5$. Vậy $Q(x) = (x - 1)(x - 3)(x - 5)(x - a)$. Ta có:
$$P(-2) = Q(-2) + f(-2) = 216 + 105a; \qquad P(6) = Q(6) + f(6) = 128 - 15a.$$
(Lưu ý bản in gõ nhầm dấu trừ ở $Q(-2) - f(-2)$ nhưng tính giá trị đúng: $Q(-2) = (-3)(-5)(-7)(-2-a) = 210 + 105a$, cộng $f(-2) = 6$ được $216 + 105a$; $Q(6) = 5\cdot 3\cdot 1\cdot(6-a) = 90 - 15a$, cộng $f(6) = 38$ được $128 - 15a$). Suy ra:
$$P(-2) + 7P(6) = 216 + 105a + 7(128 - 15a) = 1112.$$

*Nhận xét.* Rất nhiều bạn ở khắp các tỉnh thành có lời giải tốt. *(NGUYỄN VĂN MẬU)*

## Bài T3/276

**Đề bài.** Tìm giá trị lớn nhất của biểu thức $\dfrac{a^3 + b^3 + c^3}{abc}$, trong đó $a, b, c$ là các số thực thuộc $[1; 2]$.

**Lời giải.** Ta sẽ chứng minh $F = \dfrac{a^3 + b^3 + c^3}{abc} \le 5$ với $a, b, c \in [1; 2]$. Thật vậy, do vai trò bình đẳng của $a, b, c$ nên chỉ cần xét trường hợp $1 \le c \le b \le a \le 2$.

Xét $F_1 = a^3 + b^3 + c^3 - 5abc$ và $F_2 = a^3 + b^3 + 1 - 5ab$. Ta có:
$$F_2 - F_1 = (1 - c^3) + 5ab(c - 1) = (c - 1)(5ab - c^2 - c - 1).$$
Vì $c \ge 1$ và $5ab - c^2 - c - 1 > 3ab - c^2 - c - 1 = (ab - c^2) + (ab - c) + (ab - 1) > 0$ do $a \ge b \ge c \ge 1$ nên $F_2 - F_1 \ge 0 \implies F_2 \ge F_1$.

Xét $F_3 = a^3 + 1 + 1 - 5a$, ta có $F_3 - F_2 = (1 - b^3) + 5a(b - 1) = (b - 1)(5a - b^2 - b - 1)$. Vì $b \ge 1$ và $5a - b^2 - b - 1 > (2a - b^2) + (a - b) + (a - 1) \ge 0$ do $2 \ge a \ge b \ge 1$ nên $F_3 - F_2 \ge 0 \implies F_3 \ge F_2$.

Do đó $F_3 \ge F_2 \ge F_1$. Nhưng $F_3 = a^3 - 5a + 2 = (a - 2)(a^2 + 2a - 1) \le 0 \implies F_1 \le F_2 \le F_3 \le 0 \implies F \le 5$. Đẳng thức xảy ra $\iff a = 2; \, b = c = 1$.

Vậy giá trị lớn nhất của $F$ là $5 \iff (a, b, c) \in \{(2; 1; 1), (1; 2; 1), (1; 1; 2)\}$.

*Cách giải đẹp của bạn Hoàng Ngọc Minh (9C, THCS Việt Trì, Phú Thọ):* Ta có $F = \dfrac{a^2}{bc} + \dfrac{b^2}{ca} + \dfrac{c^2}{ab}$. Giả sử $1 \le a \le b \le c \le 2$. Khi đó $(a - b)(b^2 - c^2) \ge 0 \implies b^3 \le ab^2 + bc^2 - ac^2 \implies \dfrac{b^2}{ca} \le \dfrac{b}{c} + \dfrac{c}{a} - \dfrac{c}{b}$ $(1)$. Mặt khác $\dfrac{a^2}{bc} \le \dfrac{a^2}{ac} = \dfrac{a}{c}$ $(2)$ và $\dfrac{c^2}{ab} \le \dfrac{2c}{ab} \le \dfrac{2c}{b}$ $(3)$. Từ $(1), (2), (3)$ suy ra $F \le \left(\dfrac{b}{c} + \dfrac{c}{b}\right) + \left(\dfrac{a}{c} + \dfrac{c}{a}\right)$ $(4)$. Vì $b \le c \le 2 \le 2b$ nên $\left(\dfrac{2b}{c} - 1\right)\left(\dfrac{c}{b} - \dfrac{1}{2}\right) \ge 0 \implies \dfrac{b}{c} + \dfrac{c}{b} \le \dfrac{5}{2}$ $(5)$; tương tự $\dfrac{a}{c} + \dfrac{c}{a} \le \dfrac{5}{2}$. Suy ra $F \le 5$. *(LÊ THỐNG NHẤT)*

## Bài T4/276

**Đề bài.** Cho tam giác $ABC$ với $BC = a, CA = b, AB = c$. Gọi $R$ và $r$ lần lượt là bán kính đường tròn ngoại tiếp và nội tiếp của $\triangle ABC$. Chứng minh rằng
$$\frac{a^3 + b^3 + c^3}{abc} \ge 4 - \frac{2r}{R}.$$
Đẳng thức xảy ra khi nào?

**Lời giải** *(theo bạn Trần Xuân Dũng, 7A, PTNK Trần Phú, Hải Phòng)*.

Đặt $p = \dfrac{a+b+c}{2}$. Sử dụng các công thức quen thuộc $S_{ABC} = \dfrac{abc}{4R} = pr = \sqrt{p(p-a)(p-b)(p-c)}$, ta có:
$$\frac{2r}{R} = \frac{8S_{ABC}^2}{pabc} = \frac{8p(p-a)(p-b)(p-c)}{pabc} = \frac{(2p-2a)(2p-2b)(2p-2c)}{abc}$$
$$= \frac{(b+c-a)(a+c-b)(a+b-c)}{abc} = \frac{a^2b + ab^2 + b^2c + bc^2 + a^2c + ac^2 - a^3 - b^3 - c^3 - 2abc}{abc}$$
$$\implies 4 - \frac{2r}{R} = \frac{a^3 + b^3 + c^3}{abc} + 6 - \left(\frac{a}{b} + \frac{b}{a} + \frac{a}{c} + \frac{c}{a} + \frac{b}{c} + \frac{c}{b}\right) \le \frac{a^3 + b^3 + c^3}{abc}$$
do áp dụng BĐT $\dfrac{x}{y} + \dfrac{y}{x} \ge 2$ với các số dương $x, y$. Đẳng thức xảy ra $\iff a = b = c \iff \triangle ABC$ đều. *(VIỆT HẢI)*

## Bài T5/276

**Đề bài.** Cho tam giác $ABC$. Lấy điểm $P$ trên cạnh $BC$. Gọi $H, K$ lần lượt là hình chiếu của $P$ lên $AB, AC$. Gọi $M, N$ là các điểm trên $AB, AC$ tương ứng sao cho $PM \parallel AC$ và $PN \parallel AB$. So sánh diện tích các tam giác $PHK$ và $PMN$.

**Lời giải.** Ta có $\angle HPK = 180^\circ - \angle A$. Kí hiệu $S$ là diện tích thì
$$S_{PHK} = \frac{1}{2} HP \times PK \times \sin(180^\circ - \angle A) = \frac{1}{2} HP \times PK \times \sin\angle A \le \frac{1}{2} MP \times PN \times \sin\angle A = \frac{1}{2} MP \times PN \times \sin\angle MPN = S_{PMN}$$
(do $MP \ge HP$, $PN \ge PK$ và $PM \parallel AC$, $PN \parallel AB$). Vậy $S_{PHK} \le S_{PMN}$. Dấu đẳng thức xảy ra khi $M \equiv H, N \equiv K$, tức $\angle A$ vuông.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/280/figures/fig-11-t5-276.svg' | relative_url }}" alt="Hình vẽ minh họa bài T5/276">
</figure>

*Nhận xét.* Bài này có thể rút bớt giả thiết $PM \parallel AC$, kết quả vẫn không đổi. *(VŨ KIM THỦY)*

## Bài T6/276

**Đề bài.** Chứng minh rằng $a(a + b)^3 + b(b + c)^3 + c(c + a)^3 \ge 0$, trong đó $a, b, c$ là các số thực.

**Lời giải.** Xét $E = a(a + b)^3 + b(b + c)^3 + c(c + a)^3$. Đặt $x = a + b$, $y = b + c$, $z = c + a$, khi đó:
$$4E = 2(x + z - y)x^3 + 2(y + x - z)y^3 + 2(z + y - x)z^3$$
$$= 2(x^4 + y^4 + z^4) + 2(zx^3 - yx^3 + xy^3 - zy^3 + yz^3 - xz^3)$$
$$= x^4 + y^4 + 2xy(y^2 - x^2) + y^4 + z^4 + 2yz(z^2 - y^2) + z^4 + x^4 + 2zx(x^2 - z^2)$$
$$= (y^2 - x^2 + xy)^2 + x^2 y^2 + (z^2 - y^2 + yz)^2 + y^2 z^2 + (x^2 - z^2 + zx)^2 + z^2 x^2 \ge 0.$$
Từ đó $E \ge 0$. Đẳng thức xảy ra khi và chỉ khi $x = y = z = 0 \iff a = b = c = 0$.

*Nhận xét.* Bạn Ngô Quốc Anh (11A Toán, PTCT ĐHKHTN Hà Nội) nhận xét rằng bằng cách chứng minh tương tự ta có $a(a+b)^5 + b(b+c)^5 + c(c+a)^5 \ge 0$ với mọi số thực $a, b, c$. *(VŨ ĐÌNH HÒA)*

## Bài T7/276

**Đề bài.** Chứng minh rằng
$$\frac{1}{2} \int_0^{\pi} x^{1999} e^{2x}\,dx > \frac{\pi^{2001}}{2001} + \frac{\pi^{2002}}{2002}.$$

**Lời giải.** Trước hết chúng ta chứng minh bất đẳng thức $e^{2x} > 2(x^2 + x)$ với mọi $x > 0$.

Thật vậy, xét hàm số $f(x) = e^{2x} - 2(x^2 + x)$, $x \ge 0$. Ta có $f(0) = 1 > 0$ và với $x \ge 0$:
$$f'(x) = 2e^{2x} - 4x - 2, \qquad f''(x) = 4e^{2x} - 4.$$
Từ $f''(x) > 0$ ($\forall x > 0$) suy ra $f'(x)$ là hàm số tăng thực sự, do đó $f'(x) > f'(0) = 0$ $\forall x > 0$. Bởi vậy $f(x)$ với $x \ge 0$ là hàm số tăng, hệ quả là $f(x) > f(0) = 1$ ($\forall x > 0$).

Áp dụng ta có:
$$\frac{1}{2}\int_0^{\pi} x^{1999} e^{2x}\,dx > \int_0^{\pi} x^{1999}(x^2 + x)\,dx = \frac{\pi^{2002}}{2002} + \frac{\pi^{2001}}{2001} \quad (\text{đpcm}).$$

*(NGUYỄN MINH ĐỨC)*

## Bài T8/276

**Đề bài.** Có bao nhiêu số tự nhiên gồm $6$ chữ số khác nhau trong đó hai chữ số kề nhau không cùng là số lẻ.

**Lời giải** *(Dựa theo ý của bạn Trần Trung Duy)*.

Gọi số đó là $A = \overline{a_1 a_2 a_3 a_4 a_5 a_6}$. Vì $A$ có $6$ chữ số khác nhau và không có $2$ chữ số lẻ kề nhau nên $A$ hoặc có $1, 2$ hay $3$ chữ số lẻ.
- **a) $A$ có $1$ chữ số lẻ:**
  - Nếu $a_1$ lẻ: số các số $A$ là $5\cdot 5\cdot 4\cdot 3\cdot 2\cdot 1 = 600$.
  - Nếu $a_1$ chẵn: $a_1$ có $4$ khả năng chọn trong tập $\{2, 4, 6, 8\}$. Số cách chọn $a_2a_3a_4a_5a_6$ trong đó có đúng $1$ số lẻ là $5\cdot 5\cdot 4\cdot 3\cdot 2 = 600$. Vậy có $4\cdot 600 = 2400$ số $A$ với $a_1$ chẵn.
  - Tổng cộng có $2400 + 600 = 3000$ số $A$.
- **b) $A$ có $2$ chữ số lẻ:**
  - Nếu $a_1$ lẻ: $a_1$ có $5$ cách chọn, $a_2$ có $5$ cách chọn, $a_3a_4a_5a_6$ có $4\cdot 4\cdot 3\cdot 2\cdot 4 = 384$ cách chọn. Vậy có $5\cdot 5\cdot 384 = 9600$ số $A$.
  - Nếu $a_1$ chẵn: có $4$ cách chọn $a_1$, có $6$ cách chọn hai vị trí không kề nhau của hai số lẻ trong $a_2a_3a_4a_5a_6$ mà số này còn lại $5\cdot 4\cdot 4\cdot 3\cdot 2 = 480$ cách chọn. Vậy có $4\cdot 6\cdot 480 = 11520$ số $A$.
  - Tổng cộng có $9600 + 11520 = 21120$ số $A$.
- **c) $A$ có $3$ chữ số lẻ:**
  - Nếu $a_1$ lẻ: có $5$ cách chọn $a_1$, $5$ cách chọn $a_2$, $3$ cách chọn hai vị trí không kề nhau của hai số lẻ trong $a_3a_4a_5a_6$. Vậy có $5\cdot 5\cdot 3\cdot 4\cdot 3\cdot 4\cdot 3 = 10800$ số $A$.
  - Nếu $a_1$ chẵn: có $4$ cách chọn $a_1$, $1$ cách chọn ba vị trí không kề nhau của ba số lẻ trong $a_2a_3a_4a_5a_6$. Vậy có $4\cdot 5\cdot 4\cdot 3\cdot 4\cdot 3 = 2880$ số $A$.
  - Tổng cộng có $10800 + 2880 = 13680$ số $A$.

Tóm lại có $3000 + 21120 + 13680 = 37800$ số $A$ thỏa mãn đề bài. *(ĐẶNG HÙNG THẮNG)*

## Bài T9/276

**Đề bài.** Cho tam giác $ABC$. Tìm giá trị nhỏ nhất của biểu thức
$$T = \frac{\sqrt{1 + 2\cos^2 A}}{\sin B} + \frac{\sqrt{1 + 2\cos^2 B}}{\sin C} + \frac{\sqrt{1 + 2\cos^2 C}}{\sin A}.$$

**Lời giải** *(của Nguyễn Trung Kiên, 10A2, PTCT, ĐHSP Hà Nội)*.

Theo bất đẳng thức Bunhiacốpxki ta có:
$$1 + 2\cos^2 x = \frac{1}{2} + \frac{1}{2} + 2\cos^2 x \ge \frac{1}{3}\left(\frac{1}{\sqrt{2}} + \frac{1}{\sqrt{2}} + \sqrt{2}\cos x\right)^2 = \frac{2}{3}(1 + \cos x)^2 = \frac{8}{3}\cos^4\left(\frac{x}{2}\right). \qquad (*)$$
Vậy, theo bất đẳng thức Côsi ta có:
$$T \ge 3\sqrt[3]{\frac{\sqrt{(1 + 2\cos^2 A)(1 + 2\cos^2 B)(1 + 2\cos^2 C)}}{\sin A \sin B \sin C}} \ge \sqrt{6}\sqrt[3]{\operatorname{cotg}\frac{A}{2}\operatorname{cotg}\frac{B}{2}\operatorname{cotg}\frac{C}{2}}$$
do áp dụng $(*)$ và $\sin 2x = 2\sin x \cos x$. Theo bất đẳng thức quen thuộc $\operatorname{cotg}\dfrac{A}{2}\operatorname{cotg}\dfrac{B}{2}\operatorname{cotg}\dfrac{C}{2} \ge 3\sqrt{3}$ ta có $T \ge \sqrt{6}\sqrt[3]{3\sqrt{3}} = \sqrt{6}\cdot\sqrt{3} = 3\sqrt{2}$.

Đẳng thức xảy ra khi và chỉ khi $\triangle ABC$ đều và giá trị $T$ nhỏ nhất bằng $3\sqrt{2}$. *(NGUYỄN MINH HÀ)*

## Bài T10/276

**Đề bài.** Cho tứ diện $ABCD$ vuông ở $D$. Gọi $\alpha, \beta, \gamma$ lần lượt là góc giữa đường cao $DH$ với các cạnh $DA, DB, DC$. Tìm giá trị nhỏ nhất của biểu thức
$$p = \frac{\cos\alpha + \cos\beta}{\cos^2\gamma} + \frac{\cos\beta + \cos\gamma}{\cos^2\alpha} + \frac{\cos\gamma + \cos\alpha}{\cos^2\beta}.$$

**Lời giải 1** *(của Nguyễn Hoa Cương, 11 Toán, THPT Lê Quý Đôn, Nha Trang, Khánh Hòa)*.

Đặt $x = \cos\alpha = \dfrac{DH}{DA}$, $y = \cos\beta = \dfrac{DH}{DB}$, $z = \cos\gamma = \dfrac{DH}{DC}$, ta được $x^2 + y^2 + z^2 = 1$ (vì $\dfrac{1}{DA^2} + \dfrac{1}{DB^2} + \dfrac{1}{DC^2} = \dfrac{1}{DH^2}$), với $0 < x, y, z < 1$. Ta có:
$$(x + y + z)p = (x + y + z)\left(\frac{y+z}{x^2} + \frac{z+x}{y^2} + \frac{x+y}{z^2}\right)$$
$$= \frac{y+z}{x} + \frac{z+x}{y} + \frac{x+y}{z} + \left(\frac{y+z}{x}\right)^2 + \left(\frac{z+x}{y}\right)^2 + \left(\frac{x+y}{z}\right)^2$$
$$\ge \left(\frac{y}{z} + \frac{z}{y}\right) + \left(\frac{z}{x} + \frac{x}{z}\right) + \left(\frac{x}{y} + \frac{y}{x}\right) + \frac{1}{3}\left(\frac{y+z}{x} + \frac{z+x}{y} + \frac{x+y}{z}\right)^2 \ge 2 + 2 + 2 + \frac{1}{3}\cdot 6^2 = 18. \quad (1)$$
Mặt khác $0 < x + y + z \le \sqrt{3(x^2 + y^2 + z^2)} = \sqrt{3}$ $(2)$. Từ $(1)$ và $(2)$ suy ra $p \ge \dfrac{18}{\sqrt{3}} = 6\sqrt{3}$. Đẳng thức xảy ra $\iff x = y = z \iff DA = DB = DC$ (tứ diện $ABCD$ vuông cân ở $D$).

**Lời giải 2** *(Phạm Đức Hiệp, Nguyễn Văn Thắng, Nguyễn Xuân Trường)*. Đặt $q = 2(x + y + z)$, theo Bunhiacốpxki:
$$pq = [(y+z) + (z+x) + (x+y)]\left[\frac{y+z}{x^2} + \frac{z+x}{y^2} + \frac{x+y}{z^2}\right] \ge \left(\frac{y+z}{x} + \frac{z+x}{y} + \frac{x+y}{z}\right)^2 \ge 6^2 = 36 \implies p \ge 6\sqrt{3}.$$

**Lời giải 3** *(Trần Thế Phiên, 10A1, THPT Bình Sơn, Quảng Ngãi)*. Xét $p + \left(\dfrac{1}{x} + \dfrac{1}{y} + \dfrac{1}{z}\right) = (x+y+z)\left(\dfrac{1}{x^2} + \dfrac{1}{y^2} + \dfrac{1}{z^2}\right) \ge \dfrac{1}{3}(x+y+z)\left(\dfrac{1}{x} + \dfrac{1}{y} + \dfrac{1}{z}\right)^2 \ge 3\left(\dfrac{1}{x} + \dfrac{1}{y} + \dfrac{1}{z}\right)$, suy ra $p \ge 2\left(\dfrac{1}{x} + \dfrac{1}{y} + \dfrac{1}{z}\right) \ge \dfrac{18}{x+y+z} \ge 6\sqrt{3}$. *(NGUYỄN ĐĂNG PHÁT)*

## Bài L1/276

**Đề bài.** Một thanh $AB$ đồng chất, thiết diện đều có chiều dài $l = 100\text{cm}$ và thiết diện $S = 50\text{cm}^2$. Đầu $A$ được gắn với một trục quay cố định cách mặt nước $h = 30\text{cm}$. Đầu $B$ được thả vào nước và có thể chuyển động trên mặt phẳng song song với dòng chảy. Ở trạng thái cân bằng thanh ngập $1/4$ chiều dài. Lấy $D_{\text{nước}} = 1000\text{kg/m}^3$; $g = 10\text{m/s}^2$.
1. Xác định khối lượng riêng $D_0$ của thanh.
2. Khi nước chảy với vận tốc đều ta thấy thanh bị ngập $1/3$ chiều dài. Biết rằng lực ép của nước chảy tác dụng vào thanh là $F_v = \mu v$, trong đó $v$ là vận tốc chảy của nước, $\mu = 0{,}5\text{kg/s}$. Hãy xác định chiều chảy và vận tốc của nước.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/280/figures/fig-11-l1-276.svg' | relative_url }}" alt="Thanh AB gắn trục quay A ngập trong nước bài L1/276">
</figure>

**Hướng dẫn giải.**
1. Trọng lực $\vec{P}$ của thanh đặt ở trung điểm $O$ của thanh, lực đẩy Ácsimét $\vec{F}_A$ đặt tại trung điểm của phần chìm trong nước, cách trục $A$ một đoạn $\dfrac{7l}{8}$. Áp dụng điều kiện cân bằng của thanh:
$$P\frac{l}{2}\sin\alpha = F_A \cdot \frac{7l}{8}\sin\alpha \implies P = \frac{7}{4}F_A \implies D_0 V g = \frac{7}{4} D_n \frac{V}{4} g \implies D_0 = \frac{7}{16}D_n = 437{,}5\,\text{kg/m}^3.$$
2. Thanh ngập sâu hơn nên lực ép của nước chảy $\vec{F}_v$ hướng về phía trục và có điểm đặt là trung điểm $O_1$ của phần chìm, cách $A$ một đoạn $\dfrac{5l}{6}$. Khi thanh cân bằng ta có:
$$P\cdot\frac{l}{2}\sin\beta + F_v \cdot \frac{5l}{6}\cos\beta = F'_A \cdot \frac{5l}{6}\sin\beta \implies F_v = \left(F'_A - \frac{3}{5}P\right)\operatorname{tg}\beta$$
$$= \left(\frac{D_n}{3} - \frac{3}{5}D_0\right) l S g \frac{\sqrt{\left(\dfrac{2l}{3}\right)^2 - h^2}}{h} \implies v = \frac{F_v}{\mu} = \frac{17}{720}\frac{D_n l S g}{\mu h}\sqrt{4l^2 - 9h^2} \approx 14{,}06\,\text{m/s}.$$
Nước chảy về phía đường thẳng đứng qua $A$ với vận tốc $v \approx 14{,}06\text{m/s}$. *(MAI ANH)*

## Bài L2/276

**Đề bài.** Cho mạch điện như hình vẽ: $R_1 = 6\,\Omega$; $R_2 = 12\,\Omega$; $R_A \approx 0$; $g = 6\,\Omega$; $I = 1{,}56\text{A}$; $E = 15{,}6\text{V}$; $r = 1\,\Omega$; $R_{BD} = 18\,\Omega$.
1. Khi $K$ mở, con chạy $C$ ở đầu trên $D$ của biến trở ($R_{CD} = 0$). Hãy tính $r'$ và điện trở tương đương của mạch ngoài từ $A$ đến $C$.
2. Đóng $K$, di chuyển con chạy $C$. Muốn giữ cho $I$ luôn luôn vẫn bằng $1{,}56\text{A}$ như ở câu (1), đồng thời biến đổi $R_{CD}$ người ta phải biến đổi cả $r'$. Tính $R_{CD}, R, I_1, I_2, I_g$ trong các trường hợp: a) Vẫn giữ $r'$ như ở câu (1); b) $r' = 0{,}6\,\Omega$; c) $r' = 2{,}4\,\Omega$. Chiều của dòng $I_g$ phụ thuộc $R_{CD}$ như thế nào?

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/280/figures/fig-11-l2-276.svg' | relative_url }}" alt="Sơ đồ mạch điện bài L2/276">
</figure>

**Hướng dẫn giải.**
1. Khi $K$ mở và $C$ trùng $D$:
$$R = \frac{R_2(R_1 + R_{BD})}{R_2 + (R_1 + R_{BD})} = 8\,(\Omega); \qquad r' = \frac{E}{I} - (R + r) = 1\,(\Omega).$$
2. $K$ đóng và $I = 1{,}56\text{A}$:
$$U_{BD} = 6I_g = 12I_2 - 6(I - I_2) \implies I_2 = \frac{I_g + I}{3} \implies I_3 = I_2 + I_g = \frac{4I_g + I}{3};$$
$$U_{BD} = 6I_g = (18 - R_{CD})(I - I_3) - R_{CD}I_3 \implies I_g = \frac{I}{30}(12 - R_{CD}).$$
Ta thấy:
- Nếu $R_{CD} = 12\,\Omega \implies I_g = 0$;
- Nếu $R_{CD} > 12\,\Omega \implies I_g < 0$: dòng $I_g$ chạy từ $D$ đến $B$;
- Nếu $R_{CD} < 12\,\Omega \implies I_g > 0$: dòng $I_g$ chạy từ $B$ đến $D$.

Ta có $U_{AC} = R_{CD}I_3 + 12I_2 \implies R = \dfrac{U_{AC}}{I} = \dfrac{(12 - R_{CD})(4R_{CD} + 12)}{90} + \dfrac{R_{CD} + 12}{3} \implies 2R_{CD}^2 - 33R_{CD} - 252 + 45R = 0$ $(1)$.
- **a)** Với $r' = 1\,\Omega \implies R = 8\,\Omega$. Thay vào $(1)$: $2R_{CD}^2 - 33R_{CD} + 108 = 0 \implies R_{CD} = 12\,\Omega$ ($I_g = 0, I_2 = 0{,}52\text{A}, I_1 = 1{,}04\text{A}$) hoặc $R_{CD} = 4{,}5\,\Omega$ ($I_g = 0{,}39\text{A}, I_2 = 0{,}65\text{A}, I_1 = 0{,}91\text{A}$).
- **b)** Với $r' = 0{,}6\,\Omega \implies R = 8{,}4\,\Omega$. Thay vào $(1)$: $2R_{CD}^2 - 33R_{CD} + 126 = 0 \implies R_{CD} = 10{,}5\,\Omega$ ($I_g = 0{,}078\text{A}, I_2 = 0{,}546\text{A}, I_1 = 1{,}014\text{A}$) hoặc $R_{CD} = 6\,\Omega$ ($I_g = 0{,}312\text{A}, I_2 = 0{,}624\text{A}, I_1 = 0{,}936\text{A}$).
- **c)** Với $r' = 2{,}4\,\Omega \implies R = 6{,}6\,\Omega$. Thay vào $(1)$: $2R_{CD}^2 - 33R_{CD} + 45 = 0 \implies R_{CD} = 15\,\Omega$ ($I_g = -0{,}156\text{A}, I_2 = 0{,}468\text{A}, I_1 = 1{,}092\text{A}$) hoặc $R_{CD} = 1{,}5\,\Omega$ ($I_g = 0{,}546\text{A}, I_2 = 0{,}702\text{A}, I_1 = 0{,}858\text{A}$). *(MAI ANH)*
