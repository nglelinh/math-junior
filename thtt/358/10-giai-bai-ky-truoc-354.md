---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 354)"
slug: "10-giai-bai-ky-truoc-354"
section: "Giải bài kì trước"
author: "Nhiều tác giả"
issue: 358
month: "04"
year: 2007
magazine_pages: "18–27"
pages: "18–27"
lang: vi
permalink: /thtt/358/10-giai-bai-ky-truoc-354/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/358/photos/banner-giai-bai.webp' | relative_url }}" alt="Chuyên mục Giải bài kì trước">
</figure>

## Bài T1/354

*a) Tìm tất cả các số tự nhiên có thể viết được dưới dạng tổng hai số nguyên lớn hơn $1$ và nguyên tố cùng nhau.*
*b) Tìm tất cả các số tự nhiên có thể viết được dưới dạng tổng ba số nguyên lớn hơn $1$ và đôi một nguyên tố cùng nhau.*

**Lời giải.** *Nhận xét:* Với các số $a, b$ nguyên dương ($a > b$), nếu $(a, b) = d$ thì $d$ là ước của $a - b$. Từ đó suy ra: $(k, k+1) = 1$; $(2k+1, 2k+3) = 1$; $(2k-1, 2k+3) = 1$; $(2k-3, 2k+1) = 1$; $(3k-2, 3k+4) = 1$ và $(3k-4, 3k+2) = 1$ với $k$ lẻ; $(3k-5, 3k+7) = 1$ và $(3k-7, 3k+5) = 1$ với $k$ chẵn; số $3$ nguyên tố cùng nhau với $3k \pm r$ ($r \in \{2, 4, 5, 7\}$).

a) Xét $n = a + b$: $5 = 2 + 3$ thỏa mãn, $n = 6$ không thỏa mãn. Với $n \ge 7$:
- $n = 2k + 1 = k + (k + 1)$;
- $n = 4k = (2k - 1) + (2k + 1)$;
- $n = 4k + 2 = (2k - 1) + (2k + 3)$.

Vậy các số nguyên dương $n$ cần tìm là $n = 5$ và mọi $n \ge 7$.

b) Xét $n = a + b + c$: $10 = 2+3+5$, $12 = 2+3+7$, $14 = 2+5+7$, $15 = 3+5+7$, $16 = 2+5+9$, còn $9, 11, 13, 17$ không thỏa mãn. Với $n \ge 18$:
- $n = 4k = 2 + (2k - 3) + (2k + 1)$ ($k \ge 3$);
- $n = 4k + 2 = 2 + (2k - 1) + (2k + 1)$ ($k \ge 3$);
- $n = 6k + 1 = 3 + (3k - 4) + (3k + 2)$ ($k$ lẻ, $k \ge 3$) hoặc $3 + (3k - 7) + (3k + 5)$ ($k$ chẵn, $k \ge 4$);
- $n = 6k + 3 = (2k - 1) + (2k + 1) + (2k + 3)$ ($k \ge 2$);
- $n = 6k + 5 = 3 + (3k - 2) + (3k + 4)$ ($k$ lẻ, $k \ge 3$) hoặc $3 + (3k - 5) + (3k + 7)$ ($k$ chẵn, $k \ge 4$).

Vậy các số nguyên dương $n$ cần tìm là $10, 12, 14, 15, 16$ và mọi $n \ge 18$. $\square$

*Nhận xét:* Có thể giải bằng cách xét $18k + r = (6k+t) + (6k+u) + (6k+v)$. Khen ngợi 3 bạn giải đúng ở Hà Nội và Hải Dương. — *VIỆT HẢI*

## Bài T2/354

*Cho tam giác $ABC$ có góc $\widehat{ABC}$ nhọn. Cho $K$ là một điểm thuộc cạnh $AB$ và $H$ là hình chiếu vuông góc của nó trên $BC$. Một tia $Bx$ cắt đoạn $KH$ tại $E$, cắt đường thẳng đi qua $K$ và song song với $BC$ tại $F$. Chứng minh rằng $\widehat{ABC} = 3\widehat{CBF}$ khi và chỉ khi $EF = 2BK$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/358/figures/gbkt-t2-354.svg' | relative_url }}" alt="Hình bài T2/354 — Tam giác ABC với K, H, E, F, I">
  <figcaption>Hình bài T2/354</figcaption>
</figure>

**Lời giải.** Dùng bổ đề: *Trong tam giác vuông độ dài trung tuyến ứng với cạnh huyền bằng nửa cạnh huyền.*

Theo giả thiết, $KF \parallel BC$, mà $KH \perp BC \Rightarrow KH \perp KF$. Gọi $I$ là trung điểm của $EF$. Trong tam giác vuông $KEF$ ta có $IK = IE = IF = \dfrac{EF}{2}$.

- Giả sử $\widehat{ABC} = 3\widehat{CBF}$. Khi đó $\widehat{KBF} = 2\widehat{CBF}$. Vì $\widehat{CBF} = \widehat{KFB}$ (so le trong) nên $\widehat{KBF} = 2\widehat{KFB}$ (1). Tam giác $IKF$ cân tại $I$ nên $\widehat{IKF} = \widehat{IFK}$ (2). Từ (1) và (2) suy ra $\widehat{KBF} = \widehat{IKF} + \widehat{IFK}$ (3). Ta lại có $\widehat{KIB} = \widehat{IKF} + \widehat{IFK}$ (4). Từ (3) và (4) suy ra $\widehat{KBF} = \widehat{KIB}$, tức $\triangle KBI$ cân tại $K$, do đó $BK = IK$ hay $EF = 2BK$.
- Ngược lại, giả sử $EF = 2BK$. Khi đó $IK = BK$, suy ra $\triangle KBI$ cân tại $K \Rightarrow \widehat{KBI} = \widehat{KIB}$ (5). Ta lại có $\widehat{KIB} = \widehat{IFK} + \widehat{IKF} = 2\widehat{IFK} = 2\widehat{CBF}$ (6). Từ (5) và (6) suy ra $\widehat{KBI} = 2\widehat{CBF}$ hay $\widehat{ABC} = 3\widehat{CBF}$. $\square$

*Nhận xét:* Nhiều bạn giải đúng ở Phú Thọ, Vĩnh Phúc, Bắc Ninh, Nam Định, Hải Dương, Hải Phòng, Thanh Hóa, Nghệ An, Hà Tĩnh, Bình Định, Khánh Hòa. — *NGUYỄN XUÂN BÌNH*

## Bài T3/354

*Tìm tất cả các số tự nhiên $n$ sao cho tích các chữ số của nó bằng $(n - 86)^2(n^2 - 85n + 40)$.*

**Lời giải.** Giả sử $n = \overline{a_1 a_2 \dots a_m}$ là số tự nhiên có $m$ chữ số. Khi $m > 1$, có $n \ge a_1\cdot 10^{m-1} > a_1 a_2 \dots a_m$. Do đó với mọi số tự nhiên $n = \overline{a_1 a_2 \dots a_m}$ ta đều có $n \ge a_1 a_2 \dots a_m$ (đẳng thức khi $m = 1$).

Từ đó suy ra

$$0 \le (n - 86)^2(n^2 - 85n + 40) \le n \qquad (1).$$

Nhận thấy $n = 86$ có tích các chữ số bằng $48 \neq 0$, không thỏa mãn. Với $n \neq 86$, có $(n - 86)^2 \ge 1$, nên từ (1) suy ra $0 \le n^2 - 85n + 40 \le n$.
- Từ $n^2 - 85n + 40 \ge 0$ có $n^2 - 85n + 84 > 0 \Rightarrow (n - 1)(n - 84) > 0 \Rightarrow n < 1$ hoặc $n > 84$ (2).
- Từ $n^2 - 85n + 40 \le n \Rightarrow n^2 - 86n + 40 \le 0 \Rightarrow n(n - 86) < 0 \Rightarrow 0 < n < 86$ (3).

Từ (2) và (3) suy ra $n = 85$. Thử lại thấy $n = 85$ thỏa mãn ($8\cdot 5 = 40 = (-1)^2(85^2 - 85^2 + 40)$). $\square$

*Nhận xét:* Rất nhiều bạn giải đúng; nhiều bạn có lời giải tốt từ Thái Nguyên, Vĩnh Phúc, Hà Nội, Hà Tây, Quảng Ninh, Hải Dương, Thanh Hóa, Nghệ An, Quảng Bình, Quảng Ngãi, Phú Yên, TP. Hồ Chí Minh, Bạc Liêu. — *NGUYỄN ANH DŨNG*

## Bài T4/354

*Chứng minh rằng $ab + bc + ca < \sqrt{3}\,d^2$, trong đó $a, b, c, d$ là các số thực thỏa mãn:*
i) $0 < a, b, c < d$;
ii) $\dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c} - \sqrt{\dfrac{1}{a^2} + \dfrac{1}{b^2} + \dfrac{1}{c^2}} = \dfrac{2}{d}$.

**Lời giải.**

*Cách 1.* Từ ii) ta có $ab + bc + ca - \sqrt{a^2 b^2 + b^2 c^2 + c^2 a^2} = \dfrac{2abc}{d}$, suy ra

$$\sqrt{a^2 b^2 + b^2 c^2 + c^2 a^2} = ab + bc\left(1 - \frac{a}{d}\right) + ca\left(1 - \frac{b}{d}\right) \qquad (1).$$

Từ i) ta có $1 - \dfrac{a}{d} > 0$, $1 - \dfrac{b}{d} > 0$ (2). Từ (1) và (2) suy ra

$$\sqrt{a^2 b^2 + b^2 c^2 + c^2 a^2} < ab + bd\left(1 - \frac{a}{d}\right) + ad\left(1 - \frac{b}{d}\right) = bd + ad - ab = d^2 - (d - a)(d - b) < d^2 \qquad (3).$$

Áp dụng bất đẳng thức Bunhiacovski và kết hợp với (3), ta có $ab + bc + ca \le \sqrt{3}\sqrt{a^2 b^2 + b^2 c^2 + c^2 a^2} < \sqrt{3}\,d^2$.

*Cách 2.* Đặt $x = \dfrac{d}{a}, y = \dfrac{d}{b}, z = \dfrac{d}{c} > 1$, rồi đặt $x_1 = x - 1, x_2 = y - 1, x_3 = z - 1 > 0$. Điều kiện ii) tương đương với $x_1 x_2 + x_2 x_3 + x_3 x_1 = 1$. Cần chứng minh $\dfrac{x_1 + x_2 + x_3 + 3}{(x_1+1)(x_2+1)(x_3+1)} < \sqrt{3} \Leftrightarrow x_1 + x_2 + x_3 + 3 < \sqrt{3}(x_1 + x_2 + x_3) + 2\sqrt{3} + \sqrt{3}x_1 x_2 x_3$, luôn đúng. $\square$

*Nhận xét:* Các bạn có lời giải tốt đến từ Phú Thọ, Nam Định, Thanh Hóa. — *TRẦN HỮU NAM*

## Bài T5/354

*Giải phương trình*

$$x^4 + 2x^3 + 2x^2 - 2x + 1 = (x^3 + x)\sqrt{\frac{1 - x^2}{x}} \qquad (1).$$

**Lời giải.** Ta thấy $x^4 + 2x^3 + 2x^2 - 2x + 1 = x^2(1 + x)^2 + (1 - x)^2 > 0$ với mọi $x$ nên điều kiện là $x > 0$ và $\dfrac{1 - x^2}{x} > 0$, tức $0 < x < 1$. Khi đó (1) tương đương với

$$(x(1 + x))^2 + (1 - x)^2 = (x^2 + 1)\sqrt{x(1 + x)(1 - x)} \qquad (2).$$

Đặt $u = x(1 + x) > 0, v = 1 - x > 0$ thì $u + v = x^2 + 1$. Ta viết (2) dưới dạng

$$u^2 + v^2 = (u + v)\sqrt{uv} \Leftrightarrow (\sqrt{u} - \sqrt{v})^2(u + v + \sqrt{uv}) = 0 \Leftrightarrow u = v.$$

Với $u = v$ thì $x(1 + x) = 1 - x \Leftrightarrow x^2 + 2x - 1 = 0$, có nghiệm $x = -1 \pm \sqrt{2}$. Đối chiếu điều kiện $0 < x < 1$ chỉ có $x = -1 + \sqrt{2}$ thỏa mãn. Vậy PT (1) có nghiệm duy nhất $x = -1 + \sqrt{2}$. $\square$

*Nhận xét:* Nhiều bạn giải tốt ở Bắc Giang, Bắc Ninh, Vĩnh Phúc, Hải Phòng, Phú Thọ, Hà Tây, Hà Tĩnh, Thanh Hóa, Nghệ An, Phú Yên, Khánh Hòa, Đắk Lắk. — *PHẠM THỊ BẠCH NGỌC*

## Bài T6/354

*Cho hình vuông $ABCD$ có cạnh bằng $a$. Trên cạnh $AD$ lấy điểm $M$ sao cho $AM = 3MD$. Kẻ tia $Bx$ cắt cạnh $CD$ tại $I$ sao cho $\widehat{ABM} = \widehat{MBI}$. Kẻ tia phân giác $BN$ ($N \in CD$) của góc $\widehat{CBI}$. Tính diện tích tam giác $BMN$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/358/figures/gbkt-t6-354.svg' | relative_url }}" alt="Hình bài T6/354 — Hình vuông ABCD và tam giác BMN">
  <figcaption>Hình bài T6/354</figcaption>
</figure>

**Lời giải.** Trên tia $BI$, lấy điểm $H$ sao cho $BH = a$. Khi đó $BH = AB = BC$ nên $\triangle ABM = \triangle HBM$ (c.g.c) và $\triangle CBN = \triangle HBN$ (c.g.c). Do đó $MH = AM$, $NH = CN$, $\widehat{BHM} = \widehat{BAM} = 90^\circ$ và $\widehat{BHN} = \widehat{BCN} = 90^\circ$. Suy ra $M, H, N$ thẳng hàng, $BI \perp MN$ tại $H$ và $MN = AM + NC$.

Vậy $S_{BMN} = \dfrac{1}{2}BH\cdot MN = \dfrac{1}{2}a(AM + NC)$. Vì $AM = 3MD$ nên $MD = \dfrac{1}{4}a, AM = \dfrac{3}{4}a$. Đặt $NC = x$, áp dụng định lí Pythagore cho tam giác vuông $MDN$, ta có

$$MN^2 = MD^2 + DN^2 \Leftrightarrow (AM + NC)^2 = MD^2 + (DC - NC)^2 \Leftrightarrow \left(\frac{3}{4}a + x\right)^2 = \frac{a^2}{16} + (a - x)^2 \Leftrightarrow x = \frac{a}{7}.$$

Suy ra $S_{BMN} = \dfrac{1}{2}a\left(\dfrac{3}{4}a + \dfrac{a}{7}\right) = \dfrac{25}{56}a^2$. $\square$

*Nhận xét:* 1) Tổng quát với $\dfrac{AM}{MD} = k$ ta có $S_{BMN} = \dfrac{k^2 + (k + 1)^2}{2(k + 1)(2k + 1)}a^2$ (bạn Tạ Đức Thành, Phú Thọ). 2) Nhiều bạn giải tốt ở Thái Nguyên, Phú Thọ, Vĩnh Phúc, Hà Tây, Hải Dương, Hải Phòng, Thanh Hóa, Nghệ An, Hà Tĩnh, Phú Yên, Vĩnh Long. — *PHAN THỊ MINH NGUYỆT*

## Bài T7/354

*Cho $BC$ là dây cung cố định (không là đường kính) của đường tròn. Trên cung lớn $BC$ lấy một điểm $A$ bất kì không trùng với $B$ và $C$. Gọi $H$ là trực tâm tam giác $ABC$. Giao điểm thứ hai của đường thẳng $BC$ với các đường tròn ngoại tiếp tam giác $ABH$ và $ACH$ lần lượt là $E$ và $F$. $EH$ cắt cạnh $AC$ tại $M$, $FH$ cắt cạnh $AB$ tại $N$. Hãy xác định vị trí điểm $A$ sao cho độ dài đoạn $MN$ là ngắn nhất.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/358/figures/gbkt-t7-354.svg' | relative_url }}" alt="Hình bài T7/354 — Dây cung BC cố định và đoạn MN">
  <figcaption>Hình bài T7/354</figcaption>
</figure>

**Lời giải.** Giả sử $AB \le AC$ (trường hợp ngược lại xét tương tự). Khi đó $B$ nằm trên đoạn $EC$, $F$ nằm trên đoạn $BC$. Ta có $\widehat{E_1} = \widehat{A_1} = \widehat{C_1}$, tương tự $\widehat{F_1} = \widehat{B_1}$, suy ra $\widehat{H_1} = \widehat{H_2}$.

Gọi $BK, CD$ là các đường cao của $\triangle ABC$. Ta có $\widehat{DHN} = \widehat{H_2} = \widehat{H_1} = \widehat{MHK}$. Từ đó $\triangle DHN \sim \triangle KHM$, nên $\dfrac{HD}{HK} = \dfrac{HN}{HM}$. Do đó $\triangle DHK \sim \triangle NHM$ hay $MN = \dfrac{HN}{HD}\cdot DK$. Vậy $MN \ge DK$ (1).

Đặt $\widehat{BAC} = \alpha$ (không đổi). Ta có $\triangle ADK \sim \triangle ACB$ suy ra $DK = BC\cdot\dfrac{AK}{AB} = BC\cos\alpha$ (2). Từ (1) và (2) suy ra $MN \ge BC\cos\alpha$ (không đổi). Đẳng thức xảy ra khi và chỉ khi $N \equiv D, M \equiv K$, tức $A$ là điểm chính giữa cung lớn $BC$. $\square$

*Nhận xét:* Các bạn có lời giải đúng và gọn đến từ Phú Thọ, Vĩnh Phúc, Thanh Hóa, Nghệ An, TP. Hồ Chí Minh. — *BÍNH NAM HÀ*

## Bài T8/354

*Có bao nhiêu số tự nhiên có $9$ chữ số, trong đó có $3$ chữ số lẻ khác nhau và $3$ chữ số chẵn khác nhau mà mỗi chữ số chẵn có mặt đúng hai lần?*

**Lời giải** *(Theo bạn Võ Xuân Quang, Quảng Ngãi và Đào Phúc Quang Trị, Lâm Đồng).*
i) Tính số các số thỏa mãn kể cả chữ số $0$ đứng đầu ($A$): Chọn $3$ chữ số lẻ có $C_5^3$ cách, chọn $3$ chữ số chẵn có $C_5^3$ cách; số hoán vị là $\dfrac{9!}{2!2!2!}$. Vậy $A = C_5^3\cdot C_5^3\cdot\dfrac{9!}{2!2!2!} = 4.536.000$.
ii) Tính số các số có chữ số $0$ đứng đầu ($B$): Chọn $3$ chữ số lẻ có $C_5^3$ cách, chọn $2$ chữ số chẵn khác $0$ có $C_4^2$ cách; số cách xếp $8$ chữ số còn lại (chữ số $0$ còn 1 lần, 2 chữ số chẵn khác mỗi số 2 lần) là $\dfrac{8!}{2!2!}$. Vậy $B = C_5^3\cdot C_4^2\cdot\dfrac{8!}{2!2!} = 604.800$.

Số các số thỏa mãn đề bài là $A - B = 4.536.000 - 604.800 = 3.931.200$. $\square$

*Nhận xét:* Có 22 bạn có lời giải sai; khen ngợi các bạn giải tốt ở Yên Bái, Nghệ An, Bình Định, Đà Nẵng, Kiên Giang. — *ĐẶNG HÙNG THẮNG*

## Bài T9/354

*Với mỗi số nguyên dương $n$, ta xét hàm số $f_n$ trên $\mathbb{R}$ xác định bởi $f_n(x) = x^{2n} + x^{2n-1} + \dots + x^2 + x + 1$.*
*a) Chứng minh rằng hàm số $f_n$ đạt giá trị nhỏ nhất tại một điểm duy nhất.*
*b) Gọi giá trị nhỏ nhất của hàm số $f_n$ là $S_n$ đạt tại điểm $x_n$. Chứng minh rằng: i) $S_n > \dfrac{1}{2}$ với mọi $n$ và không tồn tại $a > \dfrac{1}{2}$ sao cho $S_n > a$ với mọi $n$; ii) $(S_n)$ là dãy giảm và $\lim S_n = \dfrac{1}{2}$; iii) $\lim x_n = -1$.*

**Lời giải** *(Theo bạn Nguyễn Minh Hằng, 11A0, THPT Yên Phong I, Bắc Ninh và đa số các bạn).*

a) Ta có $f_n(x) \ge 1$ khi $x \ge 0$ và $f_n(x) = \displaystyle\sum_{j=1}^{n} x^{2j-1}(x + 1) + 1 \ge 1$ với mọi $x \le -1$. Vậy GTNN của $f_n(x)$ đạt được trong $[-1; 0]$. Trên $[-1; 0]$,

$$f_n(x) = \frac{1 - x^{2n+1}}{1 - x}, \qquad f'_n(x) = \frac{2nx^{2n+1} - (2n+1)x^{2n} + 1}{(1 - x)^2}.$$

Xét $g_n(x) = 2nx^{2n+1} - (2n+1)x^{2n} + 1$ trên $[-1; 0]$: $g_n(0) = 1$, $g_n(-1) = -4n < 0$, $g'_n(x) = 2n(2n+1)x^{2n-1}(x - 1) \ge 0$. Vậy $g_n(x) = 0$ có nghiệm duy nhất $x_n \in (-1; 0)$, suy ra $f_n(x)$ đạt GTNN duy nhất tại $x_n \in [-1; 0]$.

b) i) Vì $-1 \le x_n < 0$ nên $S_n = f_n(x_n) = \dfrac{1 - x_n^{2n+1}}{1 - x_n} > \dfrac{1}{1 - x_n} \ge \dfrac{1}{2}$. Nếu tồn tại $a > \dfrac{1}{2}$ sao cho $S_n > a, \forall n \ge 1$ thì $\dfrac{1 - x^{2n+1}}{1 - x} > a, \forall x \in (-1; 0], n \ge 1$. Cho $n \to \infty$ được $\dfrac{1}{1 - x} \ge a, \forall x \in (-1; 0]$, cho $x \to -1$ dẫn tới mâu thuẫn.

ii) Với $x \in [-1; 0]$ thì $f_{n+1}(x) = x^{2n+2} + x^{2n+1} + f_n(x) \le f_n(x)$, nên $S_{n+1} = f_{n+1}(x_{n+1}) \le f_{n+1}(x_n) \le f_n(x_n) = S_n$. Dãy $(S_n)$ giảm và bị chặn dưới bởi $\dfrac{1}{2}$ nên hội tụ về $S \ge \dfrac{1}{2}$; theo i) suy ra $S = \dfrac{1}{2}$.

iii) Từ $f_{n+1}(x) = f_n(x)x^2 + x + 1$, có $S_{n+1} = f_n(x_{n+1})x_{n+1}^2 + x_{n+1} + 1 > \dfrac{1}{2}x_{n+1}^2 + x_{n+1} + 1 = \dfrac{1}{2}(x_{n+1} + 1)^2 + \dfrac{1}{2}$, suy ra $0 \le \dfrac{1}{2}(x_{n+1} + 1)^2 < S_{n+1} - \dfrac{1}{2} \to 0$. Vậy $\lim x_n = -1$. $\square$

*Nhận xét:* Các bạn có lời giải tốt đến từ Hải Dương, Thanh Hóa, Bình Định. — *NGUYỄN VĂN MẬU*

## Bài T10/354

*Cho $A = \sqrt{x^2 + \sqrt{4x^2 + \sqrt{16x^2 + \sqrt{100x^2 + 39x + \sqrt{3}}}}}$. Hãy tìm số nguyên lớn nhất không vượt quá $A$ khi $x = 20062007$.*

**Lời giải.** Với số thực $x > 0$ ta có:

$$A < \sqrt{x^2 + \sqrt{4x^2 + \sqrt{16x^2 + \sqrt{100x^2 + 40x + 4}}}} = \sqrt{x^2 + \sqrt{4x^2 + \sqrt{16x^2 + 10x + 2}}} < \sqrt{x^2 + \sqrt{4x^2 + \sqrt{16x^2 + 16x + 4}}}$$

$$= \sqrt{x^2 + \sqrt{4x^2 + 4x + 2}} < \sqrt{x^2 + 4x + 4} = x + 2$$

và

$$A > \sqrt{x^2 + \sqrt{4x^2 + \sqrt{16x^2 + \sqrt{64x^2 + 16x + 1}}}} = \sqrt{x^2 + \sqrt{4x^2 + \sqrt{16x^2 + 8x + 1}}} = \sqrt{x^2 + \sqrt{4x^2 + 4x + 1}} = \sqrt{x^2 + 2x + 1} = x + 1.$$

Vậy $x + 1 < A < x + 2$. Với $x = 20062007$ thì $[A] = 20062008$. $\square$

*Nhận xét:* Tất cả các bạn tham gia đều giải đúng; hoan nghênh các bạn lớp 7, lớp 8 ở Vĩnh Phúc, Hải Dương, Hà Tĩnh, Quảng Bình, Phú Yên, Đắk Lắk, Quảng Ngãi. — *NGUYỄN MINH ĐỨC*

## Bài T11/354

*Cho tam giác $ABC$ với các cạnh $BC = a, CA = b, AB = c$ và đường tròn tâm $I$ bán kính $r$ nội tiếp tam giác. Gọi $A_1, B_1, C_1$ lần lượt là tiếp điểm của đường tròn $(I)$ với các cạnh $BC, CA, AB$. Các tia $IA, IB, IC$ cắt đường tròn $(I)$ tại $A_2, B_2, C_2$ theo thứ tự. Đặt $B_i C_i = a_i, C_i A_i = b_i, A_i B_i = c_i$ ($i = 1, 2$). Chứng minh rằng $\dfrac{a_2^3 b_2^3 c_2^3}{a_1^2 b_1^2 c_1^2} \ge \dfrac{216 r^6}{abc}$. Đẳng thức xảy ra khi nào?*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/358/figures/gbkt-t11-354.svg' | relative_url }}" alt="Hình bài T11/354 — Đường tròn nội tiếp (I) và hai tam giác A1B1C1, A2B2C2">
  <figcaption>Hình bài T11/354</figcaption>
</figure>

**Lời giải** *(Theo bạn Nguyễn Ngọc Trung, 9A1, THCS Lâm Thao, Phú Thọ).*

Dễ thấy $A_2 = \dfrac{B_1 + C_1}{2}$, $B_2 = \dfrac{C_1 + A_1}{2}$, $C_2 = \dfrac{A_1 + B_1}{2}$. Suy ra

$$a_2 b_2 c_2 = 8r^3\sin A_2\sin B_2\sin C_2 = 8r^3\sin\frac{B_1+C_1}{2}\sin\frac{C_1+A_1}{2}\sin\frac{A_1+B_1}{2}$$

$$\ge r^3(\sin B_1 + \sin C_1)(\sin C_1 + \sin A_1)(\sin A_1 + \sin B_1) \ge 8r^3\sin A_1\sin B_1\sin C_1 = a_1 b_1 c_1.$$

Suy ra $\dfrac{a_2^3 b_2^3 c_2^3}{a_1^2 b_1^2 c_1^2} \ge a_1 b_1 c_1 = 8r^3\sin A_1\sin B_1\sin C_1 = 8r^3\cos\dfrac{A}{2}\cos\dfrac{B}{2}\cos\dfrac{C}{2} = 8r^3\dfrac{pS}{abc} = \dfrac{8r^4}{abc}\cdot p^2$.

Do $p \ge 3\sqrt{3}\,r$, ta có $\dfrac{a_2^3 b_2^3 c_2^3}{a_1^2 b_1^2 c_1^2} \ge \dfrac{216 r^6}{abc}$. Đẳng thức xảy ra khi và chỉ khi $\triangle ABC$ đều. $\square$

*Nhận xét:* Đa số các bạn giải đúng; khen ngợi các bạn giải tốt ở Vĩnh Phúc, Hòa Bình, Hà Nam, Hải Dương, Thanh Hóa, Nghệ An, Quảng Ngãi, Bình Định, Vĩnh Long, TP. Hồ Chí Minh. — *NGUYỄN MINH HÀ*

## Bài T12/354

*Cho tứ diện $OABC$ có $\widehat{AOB} + \widehat{BOC} + \widehat{COA} = 180^\circ$. Gọi $OA_1, OB_1, OC_1$ theo thứ tự là đường phân giác trong của các tam giác $OBC, OCA, OAB$. Gọi $OA_2, OB_2, OC_2$ theo thứ tự là đường phân giác trong của các tam giác $OAA_1, OBB_1, OCC_1$. Chứng minh rằng*

$$\left(\frac{AA_1}{A_2 A_1}\right)^2 + \left(\frac{BB_1}{B_2 B_1}\right)^2 + \left(\frac{CC_1}{C_2 C_1}\right)^2 \ge (2 + \sqrt{3})^2.$$

*Đẳng thức xảy ra khi nào?*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/358/figures/gbkt-t12-354.svg' | relative_url }}" alt="Hình bài T12/354 — Tứ diện OABC và các đường phân giác OA1, OA2">
  <figcaption>Hình bài T12/354</figcaption>
</figure>

**Lời giải** *(Theo nhiều bạn).* Đặt $OA = a, OB = b, OC = c$, $\widehat{BOC} = \alpha, \widehat{COA} = \beta, \widehat{AOB} = \gamma$ ($\alpha + \beta + \gamma = 180^\circ$). Theo tính chất đường phân giác trong tam giác $OAA_1$: $\dfrac{AA_2}{A_2 A_1} = \dfrac{a}{OA_1} \Rightarrow \dfrac{AA_1}{A_2 A_1} = 1 + \dfrac{a}{OA_1}$. Tương tự cho $\dfrac{BB_1}{B_2 B_1}$ và $\dfrac{CC_1}{C_2 C_1}$.

Đặt vế trái là $P$, theo BĐT Bunhiacovski và Cauchy:

$$P \ge \frac{1}{3}\left(3 + \frac{a}{OA_1} + \frac{b}{OB_1} + \frac{c}{OC_1}\right)^2 \ge \frac{1}{3}\left(3 + 3\sqrt[3]{\frac{abc}{OA_1\cdot OB_1\cdot OC_1}}\right)^2.$$

Mặt khác $OA_1\cdot OB_1\cdot OC_1 = \dfrac{8a^2 b^2 c^2 \cos\frac{\alpha}{2}\cos\frac{\beta}{2}\cos\frac{\gamma}{2}}{(a+b)(b+c)(c+a)}$. Do $(a+b)(b+c)(c+a) \ge 8abc$ và $\cos\dfrac{\alpha}{2}\cos\dfrac{\beta}{2}\cos\dfrac{\gamma}{2} \le \dfrac{3\sqrt{3}}{8}$, suy ra $\dfrac{abc}{OA_1\cdot OB_1\cdot OC_1} \ge \dfrac{8}{3\sqrt{3}}$. Từ đó

$$P \ge \frac{1}{3}\left(3 + 3\sqrt[3]{\frac{8}{3\sqrt{3}}}\right)^2 = (2 + \sqrt{3})^2.$$

Đẳng thức xảy ra khi và chỉ khi $a = b = c$ và $\alpha = \beta = \gamma = 60^\circ$, hay $OABC$ là tứ diện đều. $\square$

*Nhận xét:* Tất cả lời giải gửi về đều đúng; khen ngợi các bạn giải gọn ở Vĩnh Phúc, Bắc Ninh, Hà Nội, Hòa Bình, Nam Định, Hải Dương, Hải Phòng, Thanh Hóa, Nghệ An, Hà Tĩnh, Bình Định, Bà Rịa – Vũng Tàu, Đồng Nai, Vĩnh Long. — *HỒ QUANG VINH*

## Bài L1/354

*Một người đang chạy với vận tốc $\vec{v}$ trên mặt đất, ném một hòn đá với vận tốc ban đầu $\vec{u}$ so với người đó. Biết $u = v$, hãy tìm góc $\beta$ hợp bởi vectơ $\vec{u}$ với phương ngang để tầm ném xa theo phương ngang của hòn đá là lớn nhất. Bỏ qua sức cản không khí và chiều cao người.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/358/figures/gbkt-l1-354.svg' | relative_url }}" alt="Hình bài L1/354 — Tổng hợp vận tốc v0 = v + u">
  <figcaption>Hình bài L1/354</figcaption>
</figure>

**Lời giải.** Gọi $\vec{v}_0 = \vec{v} + \vec{u}$ là vận tốc ban đầu của hòn đá so với mặt đất, $\alpha$ là góc hợp bởi $\vec{v}_0$ với phương ngang. Tầm xa là $x_0 = \dfrac{v_0^2\sin 2\alpha}{g}$.

Vì $v = u$ nên $\beta = 2\alpha$ và $v_0 = 2v\cos\alpha$. Do vậy $x_0 = \dfrac{8v^2}{g}\cos^3\alpha\sin\alpha$ (1).

Theo BĐT Cauchy: $1 = \dfrac{1}{3}\cos^2\alpha + \dfrac{1}{3}\cos^2\alpha + \dfrac{1}{3}\cos^2\alpha + \sin^2\alpha \ge 4\sqrt[4]{\dfrac{1}{27}\cos^6\alpha\sin^2\alpha} \Rightarrow \cos^3\alpha\sin\alpha \le \dfrac{3\sqrt{3}}{16}$ (2).

Từ (1) và (2) suy ra $x_{0\max} = \dfrac{3\sqrt{3}}{2}\cdot\dfrac{v^2}{g}$, đạt được khi $\dfrac{1}{3}\cos^2\alpha = \sin^2\alpha \Leftrightarrow \tan\alpha = \dfrac{1}{\sqrt{3}} \Rightarrow \alpha = 30^\circ$ dẫn đến $\beta = 60^\circ$. *(Bản in ghi nhầm $\alpha = 60^\circ$, đúng là $\alpha = 30^\circ$, $\beta = 2\alpha = 60^\circ$.)* $\square$

*Nhận xét:* Hầu hết các bạn giải đúng; khen ngợi các bạn trình bày sáng sủa ở Vĩnh Phúc, Hà Nội, Hà Tây, Hải Phòng, Nghệ An, Quảng Ngãi, Bà Rịa – Vũng Tàu. — *NGUYỄN XUÂN QUANG*

## Bài L2/354

*Cho mạch điện như hình vẽ. Đặt vào $A, B$ một hiệu điện thế xoay chiều có giá trị hiệu dụng $U = 220\text{V}$ và tần số $f = 50\text{Hz}$. Giữa $M$ và $B$ có thể mắc vào các bóng đèn giống nhau ghi $110\text{V}$–$55\text{W}$. Khi mắc vào giữa $M$ và $B$ hai bóng đèn thì các đèn sáng bình thường và công suất tiêu thụ trên toàn mạch là $P = 180\text{W}$. Hỏi có thể mắc vào giữa $M$ và $B$ bao nhiêu bóng đèn để công suất tiêu thụ trên toàn mạch là lớn nhất?*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/358/figures/gbkt-l2-354.svg' | relative_url }}" alt="Hình bài L2/354 — Mạch điện xoay chiều cuộn dây nối tiếp các bóng đèn song song">
  <figcaption>Hình bài L2/354</figcaption>
</figure>

**Lời giải.** Cường độ dòng điện định mức và điện trở của đèn là $I_{\text{đ}} = \dfrac{55}{110} = 0{,}5\text{ (A)}$; $R_{\text{đ}} = \dfrac{110^2}{55} = 220\,(\Omega)$.

Khi hai đèn sáng bình thường: $I = 2I_{\text{đ}} = 1\text{A}$; $P_d = P - 2P_{\text{đ}} = 180 - 110 = 70\text{ (W)}$. Điện trở thuần và cảm kháng của cuộn dây là $r = \dfrac{P_d}{I^2} = 70\,(\Omega)$, $Z = \dfrac{U}{I} = 220\,(\Omega) \Rightarrow Z_L = \sqrt{Z^2 - \left(\dfrac{R_{\text{đ}}}{2} + r\right)^2} = 40\sqrt{10}\,(\Omega)$.

Gọi $n \in \mathbb{N}^*$ là số bóng đèn mắc giữa $M$ và $B$. Công suất tiêu thụ toàn mạch là

$$P_n = \frac{U^2}{\left(\dfrac{R_{\text{đ}}}{n} + r\right) + \dfrac{Z_L^2}{\dfrac{R_{\text{đ}}}{n} + r}}.$$

Theo BĐT Cauchy, $P_n$ cực đại khi $\dfrac{R_{\text{đ}}}{n} + r = Z_L \Rightarrow \dfrac{220}{n} = 40\sqrt{10} - 70 \Rightarrow n \approx 3{,}89$. Thử $n = 3$ được $P_3 \approx 189{,}8\text{W}$; thử $n = 4$ được $P_4 \approx 191{,}3\text{W}$. Vậy mắc **4 bóng đèn** thì công suất tiêu thụ toàn mạch lớn nhất. $\square$

*Nhận xét:* Các bạn có lời giải tốt đến từ Nghệ An, Tiền Giang, Thanh Hóa, Hà Tĩnh, Vĩnh Phúc, Bắc Ninh, Hưng Yên, Ninh Bình, Thái Bình. — *NGUYỄN VĂN THUẬN*
