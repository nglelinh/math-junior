---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 303)"
slug: "10-giai-bai-ky-truoc-303"
section: "Giải bài kì trước"
author: "Các tác giả & Ban biên tập THTT"
issue: 307
month: "01"
year: 2003
magazine_pages: "14–21, tiếp tr. 23"
pages: "14–21, 23"
lang: vi
permalink: /thtt/307/10-giai-bai-ky-truoc-303/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/307/photos/banner-giai-bai-ky-truoc.webp' | relative_url }}" alt="Chuyên mục Giải bài kì trước">
</figure>

## Bài T1/303

*Tìm mọi cặp số nguyên $x, y$ thỏa mãn:*
$$x^4 + (x + 1)^4 = y^2 + (y + 1)^2. \qquad (1)$$

**Lời giải.** Giả sử cặp số nguyên $(x, y)$ thỏa mãn $(1)$. Khai triển và rút gọn hai vế ta có:
$$\begin{aligned}
(1) &\iff x^4 + 2x^3 + 3x^2 + 2x = y^2 + y \\
&\iff x^4 + 2x^3 + 3x^2 + 2x + 1 = y^2 + y + 1 \\
&\iff (x^2 + x + 1)^2 = y^2 + y + 1. \qquad (2)
\end{aligned}$$
Hệ thức $(2)$ chứng tỏ $y^2 + y + 1$ là một số chính phương. Mặt khác:
- Nếu $y > 0$ thì $y^2 < y^2 + y + 1 < (y + 1)^2$.
- Nếu $y < -1$ thì $(y + 1)^2 < y^2 + y + 1 < y^2$.

Cả hai trường hợp trên đều chứng tỏ $y^2 + y + 1$ không thể là số chính phương. Do đó:
$$(2) \implies y = 0 \text{ hoặc } y = -1 \text{ và } (x^2 + x + 1)^2 = 1. \qquad (3)$$
Do $x^2 + x + 1 = \left(x + \dfrac{1}{2}\right)^2 + \dfrac{3}{4}$ luôn dương nên:
$$(x^2 + x + 1)^2 = 1 \iff x^2 + x + 1 = 1 \iff x = 0 \text{ hoặc } x = -1. \qquad (4)$$
Từ $(3)$ và $(4)$ suy ra $(x; y)$ là một trong 4 cặp số: $(0; 0)$, $(0; -1)$, $(-1; 0)$ và $(-1; -1)$.

Thử lại, ta thấy cả 4 cặp số trên đều thỏa mãn điều kiện của bài toán.

*Nhận xét (Nguyễn Huy Đoan):* Trong số 225 bài gửi đến tòa soạn, có tới 54 bài giải sai hoặc chưa đầy đủ (nhiều bạn quên số nguyên âm, quên thử lại khi biến đổi suy ra, hoặc nhầm cách diễn đạt "4 cặp nghiệm" thay vì "4 cặp số $(x; y)$"). Có rất nhiều bạn học sinh THCS trên cả nước (Hà Giang, Bắc Ninh, Phú Thọ, Vĩnh Phúc, Hải Phòng, Hưng Yên, Hải Dương, Hà Nội, Hà Tây, Nam Định, Thái Bình, Ninh Bình, Thanh Hóa, Nghệ An, Hà Tĩnh, Huế, Quảng Trị, Đắc Lắc, Đà Nẵng, Khánh Hòa, Quảng Ngãi, Bình Định, TP. Hồ Chí Minh, Đồng Tháp...) giải đúng.

## Bài T2/303

*Giải phương trình:*
$$\sqrt{\frac{1 - x}{x}} = \frac{2x + x^2}{1 + x^2}. \qquad (*)$$

**Lời giải.** Điều kiện để PT có nghĩa là $x \ne 0$ và $(1 - x)x \ge 0$, hay là $0 < x \le 1$.

Ta có:
$$(*) \iff \sqrt{\frac{1 - x}{x}} = 1 + \frac{2x - 1}{1 + x^2}.$$
Thử thấy $x = \dfrac{1}{2}$ là nghiệm của PT $(*)$.
- Với $0 < x < \dfrac{1}{2}$ thì $1 - x > x > 0$ và $2x - 1 < 0$ suy ra $\sqrt{\dfrac{1 - x}{x}} > 1 > 1 + \dfrac{2x - 1}{1 + x^2}$.
- Với $\dfrac{1}{2} < x \le 1$ thì $0 \le 1 - x < x$ và $2x - 1 > 0$ suy ra $\sqrt{\dfrac{1 - x}{x}} < 1 < 1 + \dfrac{2x - 1}{1 + x^2}$.

Thử thấy $x = \dfrac{1}{2}$ là nghiệm duy nhất của PT $(*)$.

*Nhận xét (Việt Hải):* Bạn Phạm Văn Khiêm (9A, THCS Nguyễn Trực, Thanh Oai, Hà Tây) đã giải phương trình tổng quát $\sqrt{\dfrac{a - bx}{cx}} = \dfrac{x^2 + (b + c)x}{x^2 + a}$ với $a, b, c > 0$. Một số bạn biến đổi $(*) \iff \dfrac{\sqrt{1 - x} - \sqrt{x}}{\sqrt{x}} = \dfrac{2x - 1}{1 + x^2}$ và dùng đẳng thức $(\sqrt{1 - x} - \sqrt{x})(\sqrt{1 - x} + \sqrt{x}) = 1 - 2x$. Đông đảo bạn đọc THCS trên cả nước có lời giải tốt.

## Bài T3/303

*Tìm giá trị nhỏ nhất của biểu thức $ab + bc + 2ca$, trong đó $a, b, c$ là các số thực thỏa mãn điều kiện $a^2 + b^2 + c^2 \le 8$.*

**Lời giải.**

*Cách 1.*
$$8 + ab + bc + 2ca \ge a^2 + b^2 + c^2 + ab + bc + 2ca = \left(a + \frac{b}{2} + c\right)^2 + \frac{3b^2}{4} \ge 0 \implies ab + bc + 2ca \ge -8.$$
Đẳng thức xảy ra chỉ khi $b = 0$; $a + \dfrac{b}{2} + c = 0$; $a^2 + b^2 + c^2 = 8 \iff (a, b, c)$ bằng $(2, 0, -2)$ hoặc $(-2, 0, 2)$.

Vậy giá trị nhỏ nhất của $ab + bc + 2ca$ là $-8$ với $(a, b, c)$ như trên.

*Cách 2.* Ta có $(a + b + c)^2 = a^2 + b^2 + c^2 + 2(ab + bc + ca) \ge 0 \implies ab + bc + ca \ge -\dfrac{a^2 + b^2 + c^2}{2}$, mà $a^2 + b^2 + c^2 \le 8$ nên $ab + bc + ca \ge -4 \quad (1)$, đẳng thức xảy ra chỉ khi $a + b + c = 0$ và $a^2 + b^2 + c^2 = 8$.

Lại có $(a + c)^2 = a^2 + c^2 + 2ac \ge 0 \implies ac \ge -\dfrac{a^2 + c^2}{2} \ge -\dfrac{a^2 + b^2 + c^2}{2} \ge -4 \implies ac \ge -4 \quad (2)$, đẳng thức xảy ra chỉ khi $b = 0$ và $a = -c = \pm 2$.

Cộng theo từng vế hai bất đẳng thức $(1)$ và $(2)$ ta có $ab + bc + 2ca \ge -8$, đẳng thức xảy ra chỉ khi $b = 0$, $|a| = |c| = 2$ và $a, c$ trái dấu nhau. Ta có kết luận như ở cách 1.

*Nhận xét (Vũ Đình Hòa):* Rất nhiều bạn gửi lời giải cho bài toán này và giải đúng.

## Bài T4/303

*Từ điểm $G$ nằm trong tam giác $ABC$ lần lượt kẻ các đường thẳng vuông góc với $BC, CA, AB$ tại $D, E, F$. Trên các tia $GD, GE, GF$ lấy các điểm $A_1, B_1, C_1$ tương ứng sao cho $\dfrac{GA_1}{BC} = \dfrac{GB_1}{CA} = \dfrac{GC_1}{AB}$. Chứng minh rằng $G$ là trọng tâm của tam giác $A_1 B_1 C_1$.*

**Lời giải.**

*Cách 1.* Kẻ qua $G$ đường thẳng $d \parallel BC$. Hạ $B_1 I \perp d$, $C_1 K \perp d$. $AH$ là đường cao của $\triangle ABC$. $M$ là giao của $B_1 C_1$ và $A_1 G$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/307/figures/t4-303-cach-1.svg' | relative_url }}" alt="Hình Bài T4/303 Cách 1">
  <figcaption>Hình Bài T4/303 — Cách 1</figcaption>
</figure>

Ta có $\widehat{HAC} = \widehat{B_1 G I}$. Suy ra 2 tam giác vuông $HAC$ và $GIB_1$ đồng dạng với nhau. Do đó $\dfrac{GB_1}{AC} = \dfrac{GI}{AH}$. Tương tự $\dfrac{GC_1}{AB} = \dfrac{GK}{AH}$.

Từ giả thiết $\dfrac{GB_1}{AC} = \dfrac{GC_1}{AB}$ nên $\dfrac{GI}{AH} = \dfrac{GK}{AH}$ hay $GI = GK$.

Theo định lí Talet suy ra $MC_1 = MB_1$ tức $G$ thuộc trung tuyến của $\triangle A_1 B_1 C_1$ hạ từ đỉnh $A_1$. Tương tự $G$ nằm trên đường trung tuyến hạ từ đỉnh $B_1$ của $A_1 B_1 C_1$. Vậy $G$ là trọng tâm $\triangle A_1 B_1 C_1$.

*Cách 2.* Lấy $A_2$ đối xứng với $A_1$ qua $G$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/307/figures/t4-303-cach-2.svg' | relative_url }}" alt="Hình Bài T4/303 Cách 2">
  <figcaption>Hình Bài T4/303 — Cách 2</figcaption>
</figure>

Từ giả thiết $\dfrac{GA_1}{BC} = \dfrac{GB_1}{AC}$ suy ra $\dfrac{GA_2}{BC} = \dfrac{GB_1}{AC}$. Mà $\widehat{A_2 G B_1} = \widehat{ACB} = 180^\circ - \widehat{EGD}$. Do đó $\triangle A_2 G B_1 \backsim \triangle BCA$. Suy ra $\dfrac{A_2 B_1}{AB} = \dfrac{GB_1}{AC} = \dfrac{GC_1}{AB}$. Từ đó $A_2 B_1 = GC_1$.

Ta có $\widehat{B_1 A_2 G} = \widehat{ABC} = 180^\circ - \widehat{FGD} = \widehat{C_1 G A_2}$, suy ra $A_2 B_1 \parallel GC_1$. Từ 2 kết quả trên ta suy ra $B_1 A_2 C_1 G$ là hình bình hành. Do vậy $GA_2$ qua trung điểm của $B_1 C_1$ tức $A_1 G$ đi qua trung điểm của $B_1 C_1$. Tương tự $B_1 G$ đi qua trung điểm của $A_1 C_1$. Vậy $G$ là trọng tâm $\triangle A_1 B_1 C_1$.

*Nhận xét (Vũ Kim Thủy):* Nhiều bạn đọc ở Vĩnh Phúc, Hưng Yên, Hải Phòng, Hải Dương, Nghệ An, Đắc Lắc, Tp. Hồ Chí Minh, Bạc Liêu giải tốt bài này.

## Bài T5/303

*Cho tam giác $ABC$ có $BC < BA$ với đường trung tuyến $BD$, đường phân giác $BE$. Đường thẳng qua $C$, vuông góc với $BE$ ở $F$ và cắt $BD$ ở $G$. Chứng minh rằng $DF$ đi qua trung điểm của đoạn thẳng $GE$.*

**Lời giải.** Gọi $K$ là giao điểm của $CG$ với $AB$, khi đó $\triangle BCK$ cân ở $B$ nên $F$ là trung điểm của $CK$. Từ đó $FD \parallel AB$ và $FD = \dfrac{1}{2} AK$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/307/figures/t5-303.svg' | relative_url }}" alt="Hình Bài T5/303">
  <figcaption>Hình Bài T5/303</figcaption>
</figure>

Từ $\dfrac{GB}{GD} = \dfrac{BK}{FD}$ suy ra:
$$\frac{GB}{BD} = \frac{BK}{FD + BK} = \frac{2BK}{AK + 2BK} = \frac{2BC}{BC + AB}. \qquad (1)$$
Áp dụng tính chất đường phân giác trong tam giác $ABC$ có:
$$\frac{BC}{BA} = \frac{EC}{EA} \implies \frac{2BC}{BC + AB} = \frac{2EC}{CA} = \frac{EC}{CD}. \qquad (2)$$
Từ $(1), (2)$ suy ra $\dfrac{GB}{BD} = \dfrac{EC}{CD} \implies GE \parallel BC$. Vì $DF$ đi qua trung điểm của $BC$ (và $CK$) nên nó cũng đi qua trung điểm của $GE$ (đpcm).

*Nhận xét (Hồ Quang Vinh):* Một số bạn nhận xét kết quả vẫn đúng cho trường hợp $BC > AB$ (lúc đó sửa thành *Đường thẳng qua $C$, vuông góc với $BE$ ở $F$ và cắt đường thẳng $BD$ ở $G$*). Nhiều bạn học sinh THCS trên cả nước có lời giải tốt.

## Bài T6/303

*Trong một phòng thi gồm có 9 thí sinh được xếp ngồi xung quanh một bàn tròn. Trong ngân hàng đề có 9 loại đề khác nhau, mỗi loại có nhiều bản. Một cách phát đề được gọi là hợp lệ nếu mỗi thí sinh được nhận chỉ 1 đề và hai thí sinh bất kì ngồi cạnh nhau thì nhận được 2 loại đề khác nhau. Hỏi có tất cả bao nhiêu cách phát đề hợp lệ?*

**Lời giải** *(của Nguyễn Chí Hiệp, 12A1, ĐHSP Hà Nội).* Kí hiệu $P_n$ là số cách phát đề hợp lệ cho $n$ học sinh $a_1, a_2, \dots, a_n$ ngồi theo vòng tròn. Ta viết $a_i = a_j$ ($i \ne j$) nếu $a_i$ và $a_j$ có cùng loại đề và $a_i \ne a_j$ nếu trái lại. Ta chứng minh công thức:
$$P_{n+1} = 7P_n + 8P_{n-1}. \qquad (1)$$
Thật vậy, xét một cách phát đề hợp lệ cho $(n + 1)$ thí sinh $a_1, a_2, \dots, a_n, a_{n+1}$:
- Nếu $a_1 \ne a_n$ thì bỏ thí sinh $a_{n+1}$ đi ta có một cách phát đề hợp lệ cho $n$ thí sinh $(a_1, \dots, a_n)$. Và $a_{n+1}$ có thể có $9 - 2 = 7$ cách phát đề (lấy 1 trong 7 đề khác với $a_1, a_n$).
- Nếu $a_1 = a_n$ thì bỏ $a_{n+1}$ và $a_n$ đi ta có một cách phát đề hợp lệ cho $n - 1$ thí sinh $(a_1, \dots, a_{n-1})$. Đảo lại mỗi cách phát đề hợp lệ cho $(n - 1)$ thí sinh $(a_1, \dots, a_{n-1})$ ta có 8 cách phát đề cho $(a_n, a_{n+1})$ để hợp lệ với $a_n = a_1$ (cụ thể cho $a_n = a_1$ và phát cho $a_{n+1}$ chọn trong 8 đề khác với $a_n$).

Mặt khác dễ thấy:
$$\begin{cases} P_2 = 9 \cdot 8 = 72 \\ P_3 = 9 \cdot 8 \cdot 7 = 504. \end{cases}$$
Dãy $(P_n)$ thỏa mãn $(1)$ là dãy truy hồi cấp 2 có dạng $P_n = C_1 8^n + C_2 (-1)^n$. Từ điều kiện $P_2 = 72, P_3 = 504$ suy ra $C_1 = 1, C_2 = 8$. Vậy $P_n = 8^n + 8(-1)^n$.

Nói riêng $P_9 = 8^9 - 8 = 134\,217\,720$.

*Nhận xét (Đặng Hùng Thắng):* Đây là một bài toán hay về tổ hợp; nhiều bạn gửi lời giải nhưng đa số cho lời giải sai dẫn đến nhiều đáp số khác nhau. Các bạn có lời giải tốt đến từ Thanh Hóa, Đồng Tháp, Phú Yên, Nghệ An, Tp. Hồ Chí Minh, Đà Nẵng, Hà Tây, Khánh Hòa, Quảng Ngãi.

## Bài T7/303

*Giải phương trình:*
$$(a - x)^k + (x - b)^k = (a - b)^k \qquad (1)$$
*với $a \ne b$, $k$ là số nguyên khác 0.*

**Lời giải** *(Dựa trên lời giải của bạn Hoàng Ngọc Minh, 12A1, THPT chuyên Hùng Vương, Phú Thọ).*

a) Với $k = 1$ thì $(1)$ đúng với mọi $x$. Do đó phương trình có nghiệm là $\forall x \in \mathbb{R}$.

b) Với $k > 1$, $(1) \iff \left(\dfrac{a - x}{a - b}\right)^k + \left(\dfrac{x - b}{a - b}\right)^k = 1 \quad (2)$.

Đặt $t = \dfrac{a - x}{a - b}$, $(1) \iff t^k + (1 - t)^k = 1 \quad (3)$.

Xét hàm số $f(t) = t^k + (1 - t)^k - 1$;
$$f'(t) = k\left[t^{k-1} - (1 - t)^{k-1}\right] \implies f'(t) = 0 \iff t = \frac{1}{2}.$$
Vậy theo định lí Roll phương trình $f(t) = 0$ có nhiều nhất hai nghiệm. Dễ thấy $t = 0, t = 1$ là nghiệm. Vậy nghiệm của $(1)$ là $x = a, x = b$.

c) Với $k < 0$. Ta CM rằng nếu $k$ lẻ thì phương trình vô nghiệm. Thật vậy ta vẫn có $(1) \iff (3)$ nhưng bây giờ $t \ne 0, 1$.
- Nếu $t < 0$ thì $t^k + (1 - t)^k < (1 - t)^k < 1$ (do $k < 0$).
- Nếu $0 < t < 1$ thì $t^k + (1 - t)^k > t^k > 1$.
- Nếu $t > 1$ thì $t^k + (1 - t)^k < t^k < 1$.

d) Với $k < 0$, $k$ chẵn:
1) Nếu $t < 0$: $f'(t) = k\left[t^{k-1} - (1 - t)^{k-1}\right] > 0$. Vậy $f(t)$ đồng biến. Lại có $\lim_{t \to -\infty} f(t) = -1$, $\lim_{t \to 0^-} f(t) = +\infty$ do đó trong khoảng $(-\infty, 0)$ phương trình $f(t) = 0$ có nghiệm duy nhất.
2) Nếu $0 < t < 1$: $f'(t) = 0$ tại $t_0 = \dfrac{1}{2}$ và $f''(t_0) = k(k - 1)\left[t_0^{k-2} + (1 - t_0)^{k-2}\right] > 0$. Vậy $t_0 = \dfrac{1}{2}$ là điểm cực tiểu. Do đó $f(t) \ge f\left(\dfrac{1}{2}\right) = 2^{1-k} - 1 > 0$. Vậy phương trình $f(t) = 0$ không có nghiệm trong $(0, 1)$.
3) Nếu $t > 1$: $f'(t) = k\left[t^{k-1} - (1 - t)^{k-1}\right] < 0$ do đó $f(t)$ nghịch biến. Lại có $\lim_{t \to 1^+} f(t) = +\infty$ và $\lim_{t \to +\infty} f(t) = -1$ do đó trong khoảng $(1, +\infty)$ phương trình $(3)$ có nghiệm duy nhất.

*Kết luận:*
- $k > 1$: phương trình $(3)$ có hai nghiệm $x = a, x = b$.
- $k = 1$: $\forall x \in \mathbb{R}$ là nghiệm.
- $k < 0$, $k$ lẻ: vô nghiệm.
- $k < 0$, $k$ chẵn: có đúng hai nghiệm. Tuy nhiên ở trường hợp này rất tiếc là ta không tìm được chính xác hai nghiệm đó. Chỉ với $k = -2$ ta tìm được hai nghiệm của $(3)$ là $t_{1,2} = \dfrac{1}{2} \pm \dfrac{1}{2}\sqrt{5 + 4\sqrt{2}}$ rồi suy ra nghiệm $x$. Ngoài ra chú ý rằng vì $f(2)f(3) = 2^k(3^k + 2^k - 1) < 0$ do đó $t_1 \in (2, 3)$ và $t_2 = 1 - t_1 \in (-2, -1)$.

*Nhận xét (Đặng Hùng Thắng):* Do sơ xuất đề bài toán đã in là $k \in \mathbb{Z}$ mà lẽ ra phải là $k \in \mathbb{N}^*$. Tòa soạn xin cáo lỗi cùng các bạn, đồng thời có lời khen ngợi em Hoàng Ngọc Minh.

## Bài T8/303

*Dãy số thực dương $(a_n)$ ($n = 1, 2, 3, \dots$) thỏa mãn các điều kiện: $a_1 = \dfrac{1}{6}$ và $\displaystyle\sum_{i=n+1}^{2n} a_i \le \frac{1}{n}\left(\sum_{i=1}^{n} a_i\right)$ với $n = 1, 2, 3, \dots$. Chứng minh rằng $\displaystyle\sum_{i=1}^{2^n} a_i < 1$ với mỗi $n$.*

**Lời giải.**

*Cách 1* *(Bùi Ngọc Khôi, 9A, THPT NK Trần Phú, Hải Phòng và nhiều bạn khác).* Từ giả thiết ta có $\displaystyle\sum_{i=k+1}^{2k} a_i \le \frac{1}{k}\left(\sum_{i=1}^{k} a_i\right)$.
- Với $k = 2^0 = 1$ thì $a_2 \le a_1$.
- Với $k = 2^1 = 2$ thì $a_3 + a_4 \le \dfrac{1}{2}(a_1 + a_2) \le a_1$.
- Với $k = 2^2$ thì $\displaystyle\sum_{i=5}^{8} a_i \le \frac{1}{4}\left(\sum_{i=1}^{4} a_i\right)$.
- ...
- Với $k = 2^{n-1}$ thì $\displaystyle\sum_{i=2^{n-1}+1}^{2^n} a_i \le \frac{1}{2^{n-1}}\left(\sum_{i=1}^{2^{n-1}} a_i\right)$.

Cộng các vế tương ứng ta thu được:
$$\begin{aligned}
\left(\sum_{i=1}^{2^{n-1}} a_i\right) - a_1 &\le 2a_1 + \left(\sum_{i=2}^{n-1} \frac{1}{2^i}\right)\left(\sum_{i=1}^{4} a_i\right) + \left(\sum_{i=3}^{n-1} \frac{1}{2^i}\right)\left(\sum_{i=5}^{8} a_i\right) + \dots + \frac{1}{2^{n-1}}\left(a_{2^{n-2}+1} + \dots + a_{2^{n-1}}\right)
\end{aligned}$$
hay
$$\sum_{i=1}^{2^{n-1}} a_i < 3a_1 + \left(\sum_{i=2}^{n-1} \frac{1}{2^i}\right)\left(\sum_{i=1}^{2^{n-1}} a_i\right) < \frac{1}{2} + \frac{1}{2}\left(\sum_{i=1}^{2^{n-1}} a_i\right).$$
Từ đây ta thu được đpcm.

*Cách 2* *(của đa số các bạn).* Kí hiệu $T_k = \displaystyle\sum_{i=1}^{2^k} a_i$. Khi đó ta có $T_0 = \dfrac{1}{6}$ và
$$T_n = T_{n-1} + \sum_{i=2^{n-1}+1}^{2^n} a_i \le T_{n-1} + \frac{1}{2^{n-1}} T_{n-1} = \left(1 + \frac{1}{2^{n-1}}\right) T_{n-1}.$$
Vậy (theo quy nạp) ta có:
$$T_n \le \left(1 + \frac{1}{2^{n-1}}\right)\cdots\left(1 + \frac{1}{2^2}\right)\left(1 + \frac{1}{2}\right) T_0.$$
Theo bất đẳng thức Côsi thì:
$$\left(1 + \frac{1}{2^{n-1}}\right)\cdots\left(1 + \frac{1}{2^2}\right)\left(1 + \frac{1}{2}\right) \le \left[\frac{(n - 1) + \frac{1}{2^{n-1}} + \dots + \frac{1}{2^2} + \frac{1}{2}}{n - 1}\right]^{n-1} = \left(\frac{n - 1 + 1 - \frac{1}{2^{n-1}}}{n - 1}\right)^{n-1} \le \left(1 + \frac{1}{n - 1}\right)^{n-1} < e. \qquad (*)$$
Vậy nên $T_n < 1$ với mỗi $n \in \mathbb{N}$, đpcm.

*Nhận xét (Nguyễn Văn Mậu):* Một số bạn dùng hệ thức $1 + x \le \dfrac{1}{1 - x}$ với $0 < x < 1$ để ước lượng $(*)$ đơn giản:
$$\left(1 + \frac{1}{2^2}\right)\left(1 + \frac{1}{2^3}\right)\cdots\left(1 + \frac{1}{2^{n-1}}\right) < \frac{1}{\left(1 - \frac{1}{2^2}\right)\cdots\left(1 - \frac{1}{2^{n-1}}\right)} < \frac{1}{1 - \left(\frac{1}{2^2} + \dots + \frac{1}{2^{n-1}}\right)} = \frac{1}{\frac{1}{2} + \frac{1}{2^{n-1}}} < 2.$$
Các bài gửi tới tòa soạn đều có lời giải đúng.

## Bài T9/303

*Chứng minh rằng $\dfrac{1}{R} + \dfrac{1}{r} \ge \dfrac{9\sqrt{3}}{2p}$, trong đó $p, R, r$ lần lượt là nửa chu vi, bán kính đường tròn ngoại tiếp và bán kính đường tròn nội tiếp của một tam giác. Đẳng thức xảy ra khi nào?*

**Lời giải** *(Lê Thái Sơn, 10A, PTCT Tin – ĐHKHTN – ĐHQG Hà Nội).* Gọi độ dài ba cạnh của tam giác là $a, b, c$. Ta có hệ thức $abc = 4RS = 4Rrp \quad (*)$.

Sử dụng bất đẳng thức Côsi ta có:
$$(a + b + c)^3 \ge 27abc \implies 8p^3 \ge 27 \cdot 4Rrp \text{ (theo } (*)\text{)} \implies p^2 \ge \frac{27}{2} Rr. \qquad (1)$$
Lại có $p \ge 3\sqrt{3} r \quad (2)$ (bất đẳng thức quen thuộc). Từ $(1), (2)$ suy ra:
$$p^3 \ge \frac{81\sqrt{3} Rr^2}{2} \implies \sqrt[3]{\frac{1}{4Rr^2}} \ge \frac{3\sqrt{3}}{2p}. \qquad (3)$$
Sử dụng bất đẳng thức Côsi cho ba số dương, ta có:
$$\frac{1}{R} + \frac{1}{r} = \frac{1}{R} + \frac{1}{2r} + \frac{1}{2r} \ge 3\sqrt[3]{\frac{1}{4Rr^2}}. \qquad (4)$$
Từ $(3), (4)$ suy ra $\dfrac{1}{R} + \dfrac{1}{r} \ge \dfrac{9\sqrt{3}}{2p}$.

Đẳng thức xảy ra $\iff \begin{cases} a = b = c \\ p = 3\sqrt{3} r \\ R = 2r \end{cases} \iff$ Tam giác đã cho là đều.

*Nhận xét (Nguyễn Minh Hà):* Ngoài cách trên, khá nhiều bạn chuyển bất đẳng thức về dạng lượng giác $\sin A + \sin B + \sin C + \cot\dfrac{A}{2} + \cot\dfrac{B}{2} + \cot\dfrac{C}{2} \ge \dfrac{9\sqrt{3}}{2}$, thông qua hai bất đẳng thức:
$$\frac{4}{3}(\sin A + \sin B + \sin C) + \left(\frac{1}{\sin A} + \frac{1}{\sin B} + \frac{1}{\sin C}\right) \ge 4\sqrt{3},$$
$$\frac{2}{3}\left(\cot\frac{A}{2} + \cot\frac{B}{2} + \cot\frac{C}{2}\right) - \left(\frac{1}{\sin A} + \frac{1}{\sin B} + \frac{1}{\sin C}\right) \ge 0.$$

## Bài T10/303

*Cho hình lập phương $ABCD.A_1B_1C_1D_1$ cạnh $a$. Điểm $M$ thuộc đoạn $BC_1$, điểm $N$ thuộc đoạn $AB_1$, $MN$ tạo với mặt phẳng $(ABCD)$ góc $\alpha$. Chứng minh rằng:*
$$MN \ge \frac{a}{\sqrt{2}\cos\alpha + \sin\alpha}.$$
*Đẳng thức xảy ra khi nào?*

**Lời giải** *(Dựa theo Huỳnh Lâm Linh, 12T2, THPT Lương Văn Chánh, Phú Yên).* Gọi $M'$ và $N'$ lần lượt là hình chiếu (vuông góc) của $M$ và $N$ trên mặt phẳng $(ABCD)$, $P$ là giao điểm của $(MN)$ và $(M'N')$. Dễ thấy rằng $M'$ thuộc cạnh $BC$, $N'$ thuộc cạnh $AB$ và theo giả thiết, $\widehat{MPM'} = \alpha$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/307/figures/t10-303.svg' | relative_url }}" alt="Hình Bài T10/303 — Hình lập phương">
  <figcaption>Hình Bài T10/303</figcaption>
</figure>

Không mất tính tổng quát, giả sử rằng $M$ gần mặt phẳng $(ABCD)$ hơn $N$ (cũng có nghĩa là $MM' < NN'$). Ta có: $MM' = BM'$; $NN' = AN' = a - BN'$ và
$$MN\cos\alpha = (PN - PM)\cos\alpha = PN' - PM' = M'N' = \sqrt{BM'^2 + BN'^2}, \qquad (1)$$
$$MN\sin\alpha = PN\sin\alpha - PM\sin\alpha = NN' - MM' = a - (BM' + BN'). \qquad (2)$$
Từ $(1)$ và $(2)$ ta được:
$$MN(\sqrt{2}\cos\alpha + \sin\alpha) = \sqrt{2(BM'^2 + BN'^2)} + a - (BM' + BN') \ge (BM' + BN') + a - (BM' + BN') = a,$$
hay
$$MN \ge \frac{a}{\sqrt{2}\cos\alpha + \sin\alpha} = \frac{a}{\sqrt{3}\sin(\alpha + \varphi)} \qquad (3)$$
$\left(\tan\varphi = \sqrt{2},\; \cos\varphi = \dfrac{\sqrt{3}}{3},\; \sin\varphi = \sqrt{\dfrac{2}{3}}\right)$.

Đẳng thức xảy ra khi và chỉ khi $BM' = BN' \iff BM = B_1 N = BM'\sqrt{2}$. Do đó:
$$\begin{cases} MN\cos\alpha = BN'\sqrt{2} \\ MN\sin\alpha = a - 2BN' \end{cases} \implies BM' = BN' = \frac{a}{2 + \sqrt{2}\tan\alpha}. \qquad (4)$$
Vậy dấu đẳng thức xảy ra khi và chỉ khi:
$$BM = B_1 N = \frac{a}{\sqrt{2} + \tan\alpha}. \qquad (5)$$

*Nhận xét (Nguyễn Đăng Phất):* Hầu hết các bạn không quan niệm rằng $\alpha$ là một góc cho trước nên chỉ dừng ở tính chất định tính $BM' = BN'$ mà không chỉ ra giá trị cụ thể $(4)$–$(5)$, hoặc nhầm đây là bài toán cực trị nên kết luận sai rằng $M, N$ là tâm hai mặt bên (chỉ ứng với $\alpha = 0$).

## Bài L1/303

*Một dãy gồm $k$ vật giống nhau, mỗi vật có khối lượng $m$, được nối với nhau bằng sợi dây không dãn, có khối lượng không đáng kể. Các vật nằm trên mặt phẳng nằm ngang. Một ngoại lực $F_0$ tác dụng lên vật thứ nhất kéo vật theo phương ngang (hình vẽ). Tính lực căng của đoạn dây nối vật thứ $n$ với vật thứ $n + 1$ nếu như:*
a) *Không có ma sát giữa vật và mặt phẳng.*
b) *Hệ số ma sát giữa vật và mặt phẳng là $\mu$ ($F_0$ đủ lớn để truyền được gia tốc cho các vật dù có ma sát).*
*Có nhận xét gì về kết quả tìm được?*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/307/figures/l1-303.svg' | relative_url }}" alt="Hình Bài L1/303 — Dãy k vật nối bằng dây">
  <figcaption>Hình Bài L1/303</figcaption>
</figure>

**Lời giải.**
a) Áp dụng định luật II Niutơn cho hệ vật: $a = \dfrac{F_0}{km}$. Lực căng $T_n$ của đoạn dây nối vật thứ $n$ với vật thứ $n + 1$ truyền gia tốc cho $(k - n)$ vật:
$$T_n = (k - n)ma = \frac{(k - n)mF_0}{k} = F_0\left(1 - \frac{n}{k}\right).$$

b) Ta có $a = \dfrac{F_0 - kmg\mu}{km}$. Áp dụng định luật II Niutơn cho nhóm $k - n$ vật:
$$T'_n - (k - n)mg\mu = (k - n)ma \implies T'_n = F_0\left(1 - \frac{n}{k}\right) \implies T'_n = T_n.$$

Ta thấy lực căng $T_n$ không phụ thuộc vào việc có ma sát hay không. Hơn thế nữa, $T_n$ không phụ thuộc vào khối lượng các vật, mà chỉ phụ thuộc vào lực kéo $F_0$, vào số vật trong hệ ($k$) và vào vị trí đoạn dây nối với hai vật ($n$).

*Nhận xét (Mai Anh):* Nhiều bạn học sinh THPT tại Thái Bình, Nghệ An, Phú Thọ, Ninh Bình, Bình Định, Tp. Hồ Chí Minh, Thanh Hóa, Hà Nội, Bắc Ninh, Vĩnh Phúc có lời giải đúng và nhận xét đầy đủ.

## Bài L2/303

*Một cầu thủ đá quả bóng ở $B$ về phía đoạn $AC$ của khung thành với vận tốc ban đầu $v_0 = 25\text{m/s}$. Bóng được đặt trước mặt khung thành, cách xa khung thành $x_0 = 50\text{m}$. Xà ngang khung thành cao $3{,}44\text{m}$ (hình vẽ). Hỏi góc đá bóng $\theta$ phải có trị số nằm trong khoảng nào để bóng lọt vào khung thành. Bỏ qua kích thước quả bóng và lực đẩy của không khí. Cho $g = 9{,}8\text{m/s}^2$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/307/figures/l2-303.svg' | relative_url }}" alt="Hình Bài L2/303 — Quỹ đạo bóng vào khung thành">
  <figcaption>Hình Bài L2/303</figcaption>
</figure>

**Lời giải.** Lấy gốc tọa độ $O$ là điểm đặt bóng $B$, gốc thời gian $t$ là lúc sút bóng (xem hình). Phương trình chuyển động của bóng:
$$x = v_{0x} t = v_0 \cos\theta \cdot t \quad (1); \qquad y = -\frac{gt^2}{2} + v_0 \sin\theta \cdot t. \quad (2)$$
Từ $(1)$ và $(2)$ suy ra phương trình quỹ đạo của quả bóng:
$$y = -\frac{g}{2v_0^2 \cos^2\theta} x^2 + x\tan\theta = -\frac{g}{2v_0^2}(1 + \tan^2\theta) x^2 + x\tan\theta. \qquad (3)$$
Thay số: $x = 50\text{m}$ và $0 < y < 3{,}44\text{m}$, ta được:
$$0 < -7{,}84 \cdot 10^{-3} \cdot 50^2 (1 + \tan^2\theta) + 50\tan\theta < 3{,}44. \qquad (4)$$
Đặt $\tan\theta = z$, từ $(4)$ ta có 2 bất phương trình:
$$19{,}6 z^2 - 50z + 19{,}6 < 0 \qquad (5)$$
và
$$19{,}6 z^2 - 50z + 23{,}04 > 0. \qquad (6)$$
Từ $(5), (6)$ và $(4)$, tìm được:
$$25{,}8^\circ < \theta < 31{,}1^\circ \qquad (9)$$
và
$$62{,}8^\circ < \theta < 64{,}2^\circ. \qquad (10)$$
Như vậy phải đá bóng với góc sút $\theta$ thỏa mãn $(9)$ hoặc $(10)$ thì bóng mới vào khung thành.

*Nhận xét (Mai Anh):* Các em có lập luận và lời giải đúng (chú ý con số có nghĩa và không xét dấu "$=$"): Nguyễn Văn Tý (Hà Tĩnh), Trần Quang Vũ (Nghệ An), Trần Văn Hiếu, Trần Đình Cung (Vĩnh Phúc).
