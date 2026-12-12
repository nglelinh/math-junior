---
layout: thtt_article
title: "Giải bài kỳ trước (Bài T1/537 – T12/537, L1/537, L2/536)"
slug: "06-giai-bai-ky-truoc-537"
section: "Giải bài kỳ trước"
author: "Nhiều tác giả"
issue: 541
month: 7
year: 2022
magazine_pages: "23–31"
pages: "23–31"
lang: vi
permalink: /thtt/541/06-giai-bai-ky-truoc-537/
---

<figure class="thtt-fig thtt-sec-banner">
  <img src="{{ '/public/thtt/541/photos/sec-giai-bai-ky-truoc.webp' | relative_url }}" alt="Chuyên mục Giải bài kỳ trước">
</figure>

## Bài T1/537
*Tìm tất cả các số tự nhiên $a, b, c$ thỏa mãn $a^3 + a + 2 = 2^b$ và $a^2 = 2^c + 1$.*

**Lời giải.** Từ $a^2 = 2^c + 1$ thì số tự nhiên $c > 0$ nên số tự nhiên $a > 1$ và $a$ là số lẻ.

*Cách 1.* Từ $2^c = a^2 - 1 = (a + 1)(a - 1)$ nên $a + 1$ và $a - 1$ chỉ là lũy thừa của $2$. Đặt $a + 1 = 2^d$ và $a - 1 = 2^e$ với các số tự nhiên $d, e$ thỏa mãn $d > e > 0$. Từ đó $2^d - 2^e = 2$, hay là $2^e(2^{d - e} - 1) = 2$, suy ra $e = 1$ và $d = 2$.

Khi đó $a = 3$ và $2^c = a^2 - 1 = 2^3$ nên $c = 3$. Ta có $2^b = a^3 + a + 2 = 32 = 2^5$, suy ra $b = 5$.

Vậy $a = 3; b = 5; c = 3$.

*Cách 2.* Từ $2^b(a^2 - 1) = 2^c(a^3 + a + 2) = 2^c\left[a(a^2 - 1) + 2(a + 1)\right]$, giản ước cho số $a + 1 > 0$ được $2^b(a - 1) = 2^c\left[a(a - 1) + 2\right]$, hay là $2^{b - c}(a - 1) = a(a - 1) + 2$, suy ra số $a - 1$ là ước số của $2$, mà số $a$ lẻ, $a > 1$ nên $a = 3$. Lúc đó $2^c = a^2 - 1 = 8$ nên $c = 3$ và $2^b = a^3 + a + 2 = 2^5$, suy ra $b = 5$.

*Nhận xét.* Các bạn có lời giải đúng: Lê Tuấn Nghĩa (Hưng Yên); Phan Thùy Linh, Bùi Thái Hải Linh, Hoàng Trường Phúc (Nghệ An). — **Nguyễn Việt Hải**

## Bài T2/537
*Cho tam giác $ABC$ có $\widehat{CAB} = 30^\circ, \widehat{CBA} = 100^\circ$. Trên cạnh $AB$ lấy điểm $D$ sao cho $CD = AB$. Tính số đo góc $\widehat{CDB}$.*

**Lời giải.** Ta có $\widehat{ACB} = 180^\circ - 30^\circ - 100^\circ = 50^\circ$. Dựng tam giác đều $ABE$ (xem hình vẽ).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/541/figures/fig-06-t2.svg' | relative_url }}" alt="Hình vẽ Bài T2/537">
</figure>

Do $\widehat{CAB} = 30^\circ$ cho nên $AC$ là trung trực $EB$, tam giác $CEB$ cân tại $C$. Lấy $D'$ trên $AB$ sao cho $\widehat{CD'B} = 40^\circ$.

Có $\widehat{D'CB} = \widehat{ACB} - \widehat{ACD'} = 50^\circ - (40^\circ - 30^\circ) = 40^\circ$. Tam giác $D'CB$ cân tại $B$.

Mặt khác $\widehat{EBC} = \widehat{ABC} - \widehat{ABE} = 100^\circ - 60^\circ = 40^\circ$. Trong tam giác cân $ECB$ có:
$$\widehat{ECB} = 180^\circ - 2 \cdot 40^\circ = 100^\circ = \widehat{CBD'}.$$

Suy ra hai tam giác cân $CBD'$ và $ECB$ bằng nhau (c.g.c), cho nên $CD' = EB = AB$. Suy ra $D'$ trùng với $D$ và $\widehat{CDB} = \widehat{CD'B} = 40^\circ$.

*Nhận xét.* Hai bạn giải đúng: Phạm Nguyễn Nam Anh (Hà Nội), Mã An Khánh (Thanh Hóa). — **Vũ Đình Hòa**

## Bài T3/537
*Cho các số nguyên dương $a, b, n$ thỏa mãn $\dfrac{a^n - 1}{b^n - 1}$ và $\dfrac{a^{n + 1} - 1}{b^{n + 1} - 1}$ đều là các số nguyên tố. Chứng minh rằng $n = 1$.*

**Lời giải.** Từ giả thiết ta có $a > b > 1$. Giả sử $\dfrac{a^n - 1}{b^n - 1} = p$, $\dfrac{a^{n + 1} - 1}{b^{n + 1} - 1} = q$ với $p, q$ là các số nguyên tố. Giả sử $n > 1$.

Ta có:
$$a^n - 1 = p(b - 1)(b^{n - 1} + b^{n - 2} + \dots + 1) \quad (1);$$
$$a^{n + 1} - 1 = q(b - 1)(b^n + b^{n - 1} + \dots + 1) \quad (2).$$

Suy ra $a^n - 1 \vdots b - 1$, $a^{n + 1} - 1 \vdots b - 1$. Do đó $a^{n + 1} - 1 - a(a^n - 1) \vdots b - 1 \Rightarrow a - 1 \vdots b - 1$.

Đặt $a - 1 = m(b - 1)$ với $m$ là số tự nhiên lớn hơn $1$. Thay vào (1), (2) ta được:
$$m(a^{n - 1} + a^{n - 2} + \dots + 1) = p(b^{n - 1} + b^{n - 2} + \dots + 1) \quad (3);$$
$$m(a^n + a^{n - 1} + \dots + 1) = q(b^n + b^{n - 1} + \dots + 1) \quad (4).$$

Vì $a^{n - 1} + a^{n - 2} + \dots + 1 > b^{n - 1} + b^{n - 2} + \dots + 1$ nên từ (3) suy ra $m < p$, lại vì $p$ là số nguyên tố nên:
$$b^{n - 1} + b^{n - 2} + \dots + 1 \vdots m \quad (5).$$

Lý luận tương tự, từ (4) suy ra:
$$b^n + b^{n - 1} + \dots + 1 \vdots m \quad (6).$$

Từ (5), (6) có $b^n + b^{n - 1} + \dots + 1 - b(b^{n - 1} + b^{n - 2} + \dots + 1) \vdots m \Rightarrow 1 \vdots m$, vô lý. Vậy phải có $n = 1$. Bài toán được chứng minh.

*Nhận xét.* 1) Nhờ giả thiết phản chứng $n > 1$, ta mới có (1) từ đó dẫn đến mâu thuẫn $m > 1, 1 \vdots m$. 2) Với $n = 1$ có nhiều cặp số nguyên dương $(a, b)$ thỏa mãn bài toán như $(4, 2)$ hoặc $(5, 3)$, ... Các bạn có bài giải tốt: Lê Tuấn Nghĩa (Hưng Yên), Mã An Khánh (Thanh Hóa), Trần Minh Hoàng (Hà Tĩnh), Trần Việt Anh (Hà Nội). — **Nguyễn Anh Dũng**

## Bài T4/537
*Cho tam giác $ABC$ cân tại $A$, nội tiếp đường tròn $(O; R)$. $M$ là điểm di động trên cung $BC$ (không chứa $A$). Các điểm $D$ và $E$ lần lượt là hình chiếu vuông góc của $M$ trên $AB$ và $AC$. Xác định vị trí điểm $M$ để tổng $MA + MB + MC + MD + ME$ đạt giá trị lớn nhất.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/541/figures/fig-06-t4.svg' | relative_url }}" alt="Hình vẽ Bài T4/537">
</figure>

Gọi $N$ là giao điểm của $AM$ và $BC$. Vì $AB = AC$ nên $\widehat{AMB} = \widehat{AMC}$. Áp dụng tính chất góc nội tiếp, ta có $\widehat{ABC} = \widehat{AMC} = \widehat{AMB}$.

Từ đó suy ra $\triangle ABN \sim \triangle AMB$, ta có $\dfrac{AB}{AM} = \dfrac{BN}{MB} \Rightarrow MB \cdot AB = MA \cdot BN$ (1).

Tương tự ta có $MC \cdot AC = MA \cdot CN$ (2).

Từ (1) và (2), theo giả thiết $AC = AB$, ta có:
$$MB + MC = \dfrac{BC}{AB} \cdot MA \quad (*).$$

Từ đó ta có:
$$MA + MB + MC + MD + ME \le MA + 2(MB + MC) = MA\left(1 + \dfrac{2BC}{AB}\right) \le 2R\left(1 + \dfrac{2BC}{AB}\right) \text{ (không đổi)}.$$

Đẳng thức xảy ra khi và chỉ khi $M$ là điểm chính giữa cung $BC$ không chứa $A$.

*Nhận xét.* Đẳng thức $(*)$ là trường hợp riêng của đẳng thức Ptolemy. Các bạn có lời giải tốt: Hà Phương Anh (Phú Thọ), Nguyễn Ngọc Diệp (Điện Biên), Trần Minh Hoàng (Hà Tĩnh), Trần Việt Anh (Hà Nội). — **Nguyễn Thanh Hồng**

## Bài T5/537
*Cho ba số thực $a, b, c$ thuộc đoạn $[0; k]$ với $k$ là số thực dương cho trước sao cho $a + b + c = 2k$. Tìm giá trị nhỏ nhất của biểu thức $A = ab(a + k) + bc(b + k) + ca(c + k)$.*

**Lời giải.** Do $0 \le a, b \le k \Rightarrow a(a - k)(b - k) \ge 0 \Rightarrow a(ab - ka - kb + k^2) \ge 0 \Rightarrow ab(a + k) \ge ka^2 + 2kab - k^2 a$.

Tương tự có:
$$bc(b + k) \ge kb^2 + 2kbc - k^2 b; \quad ca(c + k) \ge kc^2 + 2kca - k^2 c.$$

Cộng theo vế ba bất đẳng thức trên ta nhận được:
$$A = ab(a + k) + bc(b + k) + ca(c + k) \ge k(a^2 + 2ab + b^2 + 2bc + c^2 + 2ca) - k^2(a + b + c)$$
$$= k(a + b + c)^2 - k^2(a + b + c) = k(2k)^2 - k^2 \cdot 2k = 2k^3.$$

$A = 2k^3 \Leftrightarrow a(a - k)(b - k) = b(b - k)(c - k) = c(c - k)(a - k) = 0 \Leftrightarrow$ trong ba số $a, b, c$ có một số bằng $0$ và hai số bằng $k$. Vậy giá trị nhỏ nhất của $A$ bằng $2k^3$.

*Nhận xét.* Các bạn có lời giải đúng: Hà Phương Anh (Phú Thọ), Lê Tuấn Nghĩa (Hưng Yên), Phạm Minh Anh, Trần Việt Anh (Hà Nội), Trần Minh Hoàng (Hà Tĩnh). — **Nguyễn Minh Đức**

## Bài T6/537
*Có bao nhiêu tập $A$ mà các phần tử của nó gồm $2020$ số dương phân biệt, trong đó có hai số $1, 2$ và thỏa mãn tính chất: Với hai phần tử phân biệt bất kỳ $x$ và $y$ thuộc tập $A$ thì ít nhất một trong hai số $|x - y|$ và $x + y$ cũng thuộc tập $A$?*

**Lời giải.** Giả sử tập $A = \{x_1, x_2, \dots, x_{2019}, x_{2020}\}$, không mất tính tổng quát, ta coi các phần tử của tập $A$ được sắp xếp như sau:
$$0 < x_1 < x_2 < \dots < x_{2019} < x_{2020}.$$

Với hai số $x_{2020}$ và $x_i$ ($i = 1, \dots, 2019$) thì $x_{2020} + x_i > x_{2020}$ nên $x_{2020} + x_i$ không thuộc tập $A$. Từ giả thiết suy ra $x_{2020} - x_i$ ($i = 1, \dots, 2019$) thuộc tập $A$.

Mà $0 < x_{2020} - x_{2019} < \dots < x_{2020} - x_2 < x_{2020} - x_1 < x_{2020}$, nên:
$$x_{2020} - x_i = x_{2020 - i} \quad (i = 1, \dots, 2019) \quad (1).$$

Tương tự, với hai số $x_{2019}$ và $x_i$ ($i = 2, \dots, 2018$) thì $x_{2019} + x_i > x_{2019} + x_1 = x_{2020}$ nên $x_{2019} + x_i$ không thuộc tập $A$. Suy ra $x_{2019} - x_i$ ($i = 2, \dots, 2018$) thuộc tập $A$.

Mà $0 < x_{2019} - x_{2018} < \dots < x_{2019} - x_2 < x_{2019} - x_1 < x_{2019}$, nên:
$$x_{2019} - x_i = x_{2019 - i} \quad (i = 2, \dots, 2018) \quad (2).$$

Từ (1) và (2) suy ra $x_{2020} - x_{i + 1} = x_{2019} - x_i\ (i = 1, \dots, 2018)$ hay $x_{i + 1} - x_i = x_{2020} - x_{2019} = x_1$. Suy ra $x_i = i \cdot x_1$.

Từ đó tập $A$ có dạng $\{d, 2d, \dots, 2019d, 2020d\}$. Do $1, 2$ thuộc $A$ nên $d = \dfrac{1}{i}$ ($i = 1, \dots, 1010$). Vậy có $1010$ tập $A_i$ ($i = 1, \dots, 1010$) với $d = \dfrac{1}{i}$ thỏa mãn.

*Nhận xét.* Các bạn tham gia gửi bài nhưng đều nhầm rằng các phần tử của tập hợp đều là số nguyên nên chỉ tìm được duy nhất tập $A = \{1, 2, \dots, 2019, 2020\}$. — **Phạm Thị Bạch Ngọc**

## Bài T7/537
*Chứng minh rằng với mọi tam giác $ABC$ thì*
$$\dfrac{r_a}{a} + \dfrac{r_b}{b} + \dfrac{r_c}{c} \ge \sqrt{\dfrac{3}{2} \cdot \dfrac{4R + r}{R}} \quad (1),$$
*trong đó $a = BC, b = AC, c = AB$; $R, r, r_a, r_b, r_c$ lần lượt là bán kính đường tròn ngoại tiếp, nội tiếp, các bán kính đường tròn bàng tiếp ứng với các đỉnh $A, B, C$ của tam giác $ABC$.*

**Lời giải 1** *(của bạn Trần Việt Anh).* Kí hiệu $S$ và $p$ lần lượt là diện tích và nửa chu vi tam giác $ABC$. Trước tiên ta phát biểu một số Bổ đề.

**Bổ đề 1.** $S = \sqrt{p(p - a)(p - b)(p - c)} = pr = \dfrac{abc}{4R}$. *(Chứng minh: xem [1] Tạ Duy Phượng, Hoàng Minh Quân, Phương trình bậc ba với các hệ thức hình học và lượng giác trong tam giác, NXBGD Việt Nam, 2017, trang 40–43.)*

**Bổ đề 2.** $r_a = p\tan\dfrac{A}{2} = \dfrac{S}{p - a} = \sqrt{\dfrac{p(p - b)(p - c)}{p - a}}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/541/figures/fig-06-t7.svg' | relative_url }}" alt="Hình vẽ Bài T7/537: Đường tròn bàng tiếp góc A">
</figure>

*Chứng minh.* Ta có (xem hình vẽ): $AM = AB + BM = AB + BP$; $AN = AC + CN = AC + CP$;
$$AM = \dfrac{AM + AN}{2} = \dfrac{AB + BP + PC + CA}{2} = p.$$
Suy ra $r_a = EM = AM\tan\dfrac{A}{2} = p\tan\dfrac{A}{2}$.

Mặt khác, ta có:
$$S = S_{EAB} + S_{EAC} - S_{EBC} = \dfrac{AB \cdot EM}{2} + \dfrac{AC \cdot EN}{2} - \dfrac{BC \cdot EP}{2} = \dfrac{r_a}{2}(c + b - a) = r_a \cdot (p - a).$$
Suy ra $r_a = \dfrac{S}{p - a} = \dfrac{\sqrt{p(p - a)(p - b)(p - c)}}{p - a} = \sqrt{\dfrac{p(p - b)(p - c)}{p - a}}$.

Tương tự ta có $r_b = \sqrt{\dfrac{p(p - a)(p - c)}{p - b}}$; $r_c = \sqrt{\dfrac{p(p - b)(p - a)}{p - c}}$.

**Bổ đề 3.** $\dfrac{r_a r_b}{ab} + \dfrac{r_b r_c}{bc} + \dfrac{r_c r_a}{ca} = \dfrac{4R + r}{2R}$.

*Chứng minh.* Đặt $p - a = x, p - b = y, p - c = z$. Khi ấy $p = x + y + z$; $a = y + z; b = z + x; c = x + y$. Theo bổ đề 1 và bổ đề 2, ta có:
$$\dfrac{r_a r_b}{ab} + \dfrac{r_b r_c}{bc} + \dfrac{r_c r_a}{ca} = \dfrac{p(p - c)}{ab} + \dfrac{p(p - a)}{bc} + \dfrac{p(p - b)}{ca} = (x + y + z) \cdot \dfrac{z(x + y) + x(y + z) + y(z + x)}{(x + y)(y + z)(z + x)}$$
$$= \dfrac{2(x + y + z)(xz + yz + xy)}{(x + y)(y + z)(z + x)} = \dfrac{2\left[(x + y)(y + z)(z + x) + xyz\right]}{(x + y)(y + z)(z + x)}$$
$$= 2 + \dfrac{2xyz}{(x + y)(y + z)(z + x)} = 2 + \dfrac{2xyz}{abc} = 2 + \dfrac{2xyz}{4prR} = 2 + \dfrac{2pxyz}{4p^2 r R} = 2 + \dfrac{2p^2 r^2}{4p^2 r R} = 2 + \dfrac{r}{2R} = \dfrac{4R + r}{2R}.$$

Quay lại bài toán: Từ bổ đề 3 và bất đẳng thức $(x + y + z)^2 \ge 3(xy + yz + zx)$ ta suy ra:
$$\dfrac{r_a}{a} + \dfrac{r_b}{b} + \dfrac{r_c}{c} \ge \sqrt{3\left(\dfrac{r_a r_b}{ab} + \dfrac{r_b r_c}{bc} + \dfrac{r_c r_a}{ca}\right)} = \sqrt{\dfrac{3}{2} \cdot \dfrac{4R + r}{R}}.$$

**Lời giải 2** *(của tác giả Nguyễn Việt Hùng).* Dùng **Bổ đề 4** ($l_A = \dfrac{2bc\cos\frac{A}{2}}{b + c} = \dfrac{2\sqrt{bcp(p - a)}}{b + c}$), **Hệ quả 1** ($\dfrac{p(p - a)}{bc} = \cos^2\dfrac{A}{2} = \dfrac{1 + \cos A}{2}$) và **Bổ đề 5** ($\cos A + \cos B + \cos C = 1 + \dfrac{r}{R}$). Khi đó:
$$\dfrac{r_a r_b}{ab} = \dfrac{S^2}{ab(p - a)(p - b)} = \dfrac{p(p - c)}{ab} = \cos^2\dfrac{C}{2} = \dfrac{1 + \cos C}{2}.$$
Tương tự cho $\dfrac{r_b r_c}{bc}$ và $\dfrac{r_c r_a}{ca}$, suy ra $\dfrac{r_a r_b}{ab} + \dfrac{r_b r_c}{bc} + \dfrac{r_c r_a}{ca} = \dfrac{3 + \cos A + \cos B + \cos C}{2} = \dfrac{4R + r}{2R}$, từ đó suy ra (1).

*Nhận xét.* Các bạn giải đúng: Nguyễn Thành Hậu (Bình Định), Trần Minh Hoàng (Hà Tĩnh), Trần Việt Anh (Hà Nội). — **Tạ Duy Phượng**

## Bài T8/537
*Cho tam giác $ABC$, $(I)$ là đường tròn nội tiếp tam giác. $E, F$ theo thứ tự là tiếp điểm của $(I)$ với $AB, AC$. Các điểm $M, N$ theo thứ tự thuộc các đoạn $AB, AC$ sao cho $MN$ tiếp xúc với $(I)$. Chứng minh rằng*
$$\dfrac{EB}{EA} \cdot \dfrac{MA}{MB} + \dfrac{FC}{FA} \cdot \dfrac{NA}{NC} = 1.$$

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/541/figures/fig-06-t8.svg' | relative_url }}" alt="Hình vẽ Bài T8/537">
</figure>

Gọi $P, Q$ theo thứ tự là giao điểm của $CM, BN$ và đường thẳng qua $A$ song song với $BC$; $R$ là giao điểm của $EP$ và $FQ$.

Ta có $EF, CM, BN$ đồng quy (đây là kết quả quen thuộc, có thể chứng minh bằng định lý La Hire, tính chất cực – đối cực xét đối với đường tròn $(I)$ và định lý Pascal).

Do đó từ phép biến đổi tỷ số kép:
$$P(BCRQ) = (BMEA) = (NCFA) = Q(BCRP),$$
ta suy ra ba điểm $B, C, R$ thẳng hàng. Từ đó:
$$\dfrac{EB}{EA} \cdot \dfrac{MA}{MB} + \dfrac{FC}{FA} \cdot \dfrac{NA}{NC} = \dfrac{RB}{PA} \cdot \dfrac{PA}{BC} + \dfrac{RC}{QA} \cdot \dfrac{QA}{BC} = \dfrac{RB}{BC} + \dfrac{RC}{BC} = \dfrac{RB + RC}{BC} = \dfrac{BC}{BC} = 1.$$

*Nhận xét.* Các bạn có lời giải đúng: Nguyễn Thành Hậu, Nguyễn Hữu Trí (Bình Định), Phạm Nguyên Khang (Sóc Trăng), Trần Minh Hoàng (Hà Tĩnh). — **Hồ Quang Vinh**

## Bài T9/537
*Cho $x, y \ge 1$. Chứng minh rằng*
$$\dfrac{x^3 + y}{y^3 + x} - 1 \ge \ln\dfrac{(x^2 + 1)^2}{x} - \ln\dfrac{(y^2 + 1)^2}{y}.$$

**Lời giải.** **Bổ đề.** 1) Với mọi $x$ ta có $e^x \ge 1 + x$ (1). 2) Với mọi $x \ge 0$ ta có $e^x \ge 1 + x + \dfrac{x^2}{2}$ (2).

BĐT cần chứng minh tương đương với:
$$e^{\frac{x^3 + y}{y^3 + x} - 1} \ge \dfrac{(x^2 + 1)^2 y}{(y^2 + 1)^2 x} \quad (3).$$

Ta có $(x^3 + y) - (y^3 + x) = (x - y)(x^2 + xy + y^2 - 1)$. Xét hai trường hợp:

**TH1:** $1 \le x \le y$. Áp dụng (1) ta được $e^{\frac{x^3 + y}{y^3 + x} - 1} \ge \dfrac{x^3 + y}{y^3 + x}$. Ta sẽ chứng minh:
$$\dfrac{x^3 + y}{y^3 + x} \ge \dfrac{(x^2 + 1)^2 y}{(y^2 + 1)^2 x} \quad (4).$$
Thật vậy, $(4) \Leftrightarrow x(x^3 + y)(y^2 + 1)^2 \ge y(y^3 + x)(x^2 + 1)^2 \Leftrightarrow (x - y)^3(x + y)(1 - xy) \ge 0$, luôn đúng với mọi $1 \le x \le y$.

**TH2:** Nếu $x > y$, thì theo (2) ta có $e^{\frac{x^3 + y}{y^3 + x} - 1} \ge 1 + \left(\dfrac{x^3 + y}{y^3 + x} - 1\right) + \dfrac{1}{2}\left(\dfrac{x^3 + y}{y^3 + x} - 1\right)^2$. Ta sẽ chứng minh:
$$\dfrac{x^3 + y}{y^3 + x} + \dfrac{1}{2}\left(\dfrac{x^3 + y}{y^3 + x} - 1\right)^2 \ge \dfrac{(x^2 + 1)^2 y}{(y^2 + 1)^2 x}.$$
Biến đổi tương đương BĐT này ta được:
$$(x^2 + xy + y^2 - 1)^2 x(y^2 + 1) \ge 2(x + y^3)(x^2 - y^2)(xy - 1).$$
$$\text{VT} \ge x^2(x + y)^2(x + y^3) \ge (x + y^3)(x + y)(x - y)(xy - 1) = \text{VP}.$$

Vậy ta có điều phải chứng minh.

*Nhận xét.* Bạn Trần Minh Hoàng (Hà Tĩnh) dùng phương pháp đạo hàm cũng giải đúng bài này. — **Trần Hữu Nam**

## Bài T10/537
*Cho số nguyên dương $n > 1$. Chứng minh rằng nếu $4^n - 2^n + 1$ là số nguyên tố thì tất cả các ước nguyên tố của $n$ phải nhỏ hơn $5$.*

**Lời giải** *(của bạn Trần Minh Hoàng, 9E, THCS Nguyễn Trãi, Nghi Xuân, Hà Tĩnh).*

**Bổ đề.** Cho $x, a, b$ là các số nguyên dương ($x > 1$). Khi đó nếu $x^b + 1 \mid x^a + 1$ thì $b \mid a$.

*Chứng minh bổ đề.* Đặt $a = bq + r\ (0 \le r < b)$. Theo modulo $x^b + 1$ ta có:
$$0 \equiv x^a + 1 = x^{bq + r} + 1 = (x^b)^q \cdot x^r + 1 \equiv (-1)^q x^r + 1 \Rightarrow x^b + 1 \mid (-1)^q x^r + 1.$$
Vì $0 \le r < b$ nên $|(-1)^q x^r + 1| < x^b + 1$. Vậy $(-1)^q x^r + 1 = 0 \Rightarrow r = 0$. Vậy $b \mid a$.

*Trở lại bài toán.* Đặt $p = 4^n - 2^n + 1$, giả sử trái lại $n$ có ước nguyên tố lớn hơn $5$. Khi đó $n = 2^\alpha 3^\beta m = Am$ ở đó $m > 1, (m, 2) = (m, 3) = 1$.

Ta có $p(2^n + 1) = 2^{3n} + 1 = 2^{3Am} + 1$ chia hết cho $2^{3A} + 1$ vì $(m, 2) = 1$.

Nếu $(p, 2^{3A} + 1) = 1$ thì $2^{3A} + 1 \mid 2^n + 1$. Theo bổ đề suy ra $3A \mid n = Am$ hay $3 \mid m$, vô lý vì $(m, 3) = 1$. Vậy $(p, 2^{3A} + 1) > 1$.

Do $p$ là số nguyên tố nên $p \mid 2^{3A} + 1 = (2^A + 1)(4^A - 2^A + 1)$.

- Nếu $p \mid 2^A + 1 \Rightarrow 2^A + 1 \ge p = 4^n - 2^n + 1 \Rightarrow 2^A \ge 2^n(2^n - 1) > 2^n \Rightarrow A > n$, vô lý.
- Nếu $p \mid 4^A - 2^A + 1 \Rightarrow 4^A - 2^A + 1 \ge p = 4^n - 2^n + 1 \Rightarrow 2^A(2^A - 1) \ge 2^n(2^n - 1)$. Vì $A < n$ nên $2^A < 2^n, 2^A - 1 < 2^n - 1 \Rightarrow 2^A(2^A - 1) < 2^n(2^n - 1)$, mâu thuẫn, ta có đpcm.

*Nhận xét.* Hai bạn giải đúng: Trần Minh Hoàng (Hà Tĩnh) và Nguyễn Văn Khiêm (Hưng Yên). — **Đặng Hùng Thắng**

## Bài T11/537
*Cho hàm số $f(x) = \dfrac{2033 \cdot 25^x}{25^x + 5}, x \in \mathbb{R}$. Tính tổng $S = \sum_{k = 1}^{2020} \left[\dfrac{\left[f\left(\dfrac{k}{2021}\right)\right]}{19}\right]$, với $[x]$ là số nguyên lớn nhất không vượt quá $x$.*

**Lời giải.** Để ý rằng:
$$f(x) + f(1 - x) = \dfrac{2033 \times 25^x}{25^x + 5} + \dfrac{2033 \times 25^{1 - x}}{25^{1 - x} + 5} = 2033 \times \left[\dfrac{5^{2x}}{5^{2x} + 5} + \dfrac{5^{2 - 2x}}{5^{2 - 2x} + 5}\right] = 2033.$$

Ta sử dụng các nhận xét sau:
1) Khi $a, b \notin \mathbb{Z}, a + b \in \mathbb{Z}$ thì $a + b = [a] + [b] + 1$. Thật vậy, $a = [a] + \{a\}, b = [b] + \{b\}$ với $\{a\}, \{b\} \in (0, 1)$ nên $a + b \in \mathbb{Z}$ khi $\{a\} + \{b\} = 1$.
2) Khi $m \in \mathbb{Z}^+$ thì $\left[\dfrac{[a]}{m}\right] = \left[\dfrac{a}{m}\right], \forall a \in \mathbb{R}$. Thật vậy, đặt $\left[\dfrac{a}{m}\right] = b \in \mathbb{Z}$ thì $b \le \dfrac{a}{m} < b + 1$ nên $bm \le a < (b + 1)m$. Suy ra $bm \le [a] \le a < (b + 1)m$ hay $b \le \dfrac{[a]}{m} \le \dfrac{a}{m} < b + 1$ (đpcm).

Áp dụng vào bài toán, ta có:
$$S = \sum_{k = 1}^{2020} \left[\dfrac{\left[f\left(\dfrac{k}{2021}\right)\right]}{19}\right] = \sum_{k = 1}^{2020} \left[\dfrac{f\left(\dfrac{k}{2021}\right)}{19}\right] = \left[\dfrac{f\left(\dfrac{1}{2021}\right)}{19}\right] + \left[\dfrac{f\left(\dfrac{2}{2021}\right)}{19}\right] + \dots + \left[\dfrac{f\left(\dfrac{2020}{2021}\right)}{19}\right].$$

Ta có:
$$\left[\dfrac{f\left(\dfrac{k}{2021}\right)}{19}\right] + \left[\dfrac{f\left(\dfrac{2021 - k}{2021}\right)}{19}\right] = \left[\dfrac{f\left(\dfrac{k}{2021}\right)}{19}\right] + \left[\dfrac{f\left(1 - \dfrac{k}{2021}\right)}{19}\right]$$
$$= \dfrac{f\left(\dfrac{k}{2021}\right)}{19} + \dfrac{f\left(1 - \dfrac{k}{2021}\right)}{19} - 1 = \dfrac{2033}{19} - 1 = 106,\ \forall k \in \{1, 2, \dots, 1010\}.$$

Suy ra $S = 106 \times 1010 = 107060$.

*Nhận xét.* Hai bạn giải đúng: Nguyễn Huy Hoàng, Vũ Tiến Đạt (Bình Định). — **Nguyễn Văn Mậu**

## Bài T12/537
*Cho tam giác $ABC$ nhọn, không cân, nội tiếp đường tròn $(O)$. Đường tròn tâm $C$ bán kính $CB$ cắt $BA$ tại $D$ khác $B$ và cắt $(O)$ tại $E$ khác $B$. $DE$ cắt $(O)$ tại $F$ khác $E$. $CO$ cắt $DE, AB$ lần lượt tại $G, L$. Gọi $Q$ là điểm đối xứng với $E$ qua trung điểm của $GF$. $P$ thuộc $EF$ sao cho $PL$ vuông góc với $BC$. Đường tròn ngoại tiếp tam giác $LPQ$ cắt $AB$ tại $R$ khác $L$. $K$ là điểm đối xứng với $R$ qua $CF$. Chứng minh rằng $FK \parallel BC$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/541/figures/fig-06-t12.svg' | relative_url }}" alt="Hình vẽ Bài T12/537">
</figure>

**Bổ đề 1** *(hệ thức Maclaurin mở rộng).* Nếu các điểm $A, B, C, K$ thẳng hàng thì $(ABCD) = (CDK) \Leftrightarrow \overline{AC} \cdot \overline{AD} = \overline{AB} \cdot \overline{AK}$.

**Bổ đề 2.** Cho tam giác $ABC$, $(O)$ là đường tròn ngoại tiếp, $AH \perp BC$. Khi đó $H$ là trực tâm của tam giác $ABC$ khi và chỉ khi điểm đối xứng của $H$ qua $BC$ thuộc $(O)$.

Trở lại bài toán trên. Gọi $H$ là giao điểm của $BE$ và $CF$. Dễ thấy $\widehat{FCB} = \widehat{FEB} = \widehat{DEB} = \dfrac{1}{2}\widehat{DCB}$.

Do đó $CF$ là phân giác của góc $\widehat{BCD}$. Vậy $\widehat{HCD} = \widehat{HCB} = \widehat{FCB} = \widehat{FEB} = \widehat{DEH} = \widehat{HED}$. Nói cách khác tứ giác $CHDE$ nội tiếp (1).

Dễ thấy $B, E$ đối xứng với nhau qua $OC \equiv LC$. Từ đó, chú ý rằng $B, D$ đối xứng với nhau qua $CF$, suy ra $\widehat{BDC} = \widehat{DBC} = \widehat{LBC} = \widehat{LEC}$. Do đó tứ giác $CDLE$ nội tiếp (2).

Từ (1) và (2) suy ra $C, D, E, H, L$ cùng thuộc một đường tròn, kí hiệu là $(X)$.

Kết hợp với $CB = CE$, suy ra $\widehat{HLG} = \widehat{HLC} = \widehat{HEC} = \widehat{BEC} = \widehat{EBC} = \widehat{EFC} = \widehat{GFH} = \widehat{HFG}$.

Do đó $F, H, G, L$ cùng thuộc một đường tròn, kí hiệu là $(Y)$. Dễ thấy $H$ là trực tâm của tam giác $LBC$. Kết hợp với $LP \perp BC$, suy ra $P$ thuộc $HL$.

Từ đó, chú ý rằng $HL$ là trục đẳng phương của $(X), (Y)$, suy ra $\overline{PG} \cdot \overline{PF} = \overline{PD} \cdot \overline{PE}$.

Vậy, theo bổ đề 1, chú ý rằng $E, Q$ đối xứng với nhau qua trung điểm của $GF$, ta có $(DPFG) = (PDGF) = (GFE) = (FGQ)$.

Từ đó, lại theo bổ đề 1, chú ý rằng $P, Q, L, R$ cùng thuộc một đường tròn, suy ra $\overline{DF} \cdot \overline{DG} = \overline{DP} \cdot \overline{DQ} = \overline{DR} \cdot \overline{DL}$.

Do đó $R$ thuộc $(Y)$. Kết hợp với $LR \perp FH$ và $K$ là điểm đối xứng của $R$ qua $FH$, theo bổ đề 2, suy ra $K$ là trực tâm của tam giác $LFH$. Vậy $FK \parallel BC$ (vì $LH \perp BC$).

*Nhận xét.* Ba bạn tham gia giải: Phạm Gia Huy (Nghệ An), Phạm Nguyên Khang (Sóc Trăng), Trần Minh Hoàng (Hà Tĩnh). — **Nguyễn Minh Hà**

## Bài L1/537
*Tại $O$ trên mặt nước có một nguồn phát sóng với tần số $f = 80\text{ Hz}$, tốc độ truyền sóng là $1,6\text{ m/s}$. Ba điểm $A, B, O$ nằm trên mặt nước tạo thành tam giác vuông tại $O$. Biết $OA = 9\text{ cm}; OB = 12\text{ cm}$. Số điểm dao động cùng pha với $A$ trên đoạn $BA$ là bao nhiêu?*

**Lời giải.** $\lambda = \dfrac{160}{80} = 2\text{ cm}$. Đường cao của tam giác hạ từ $O$: $OH = 7,2\text{ cm}$. Ta có $OA = 9\text{ cm} = 4,5\lambda$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/541/figures/fig-06-l1.svg' | relative_url }}" alt="Hình vẽ Bài L1/537: Tam giác OAB vuông tại O">
</figure>

$\Rightarrow A$ dao động ngược pha với $O$. Gọi $P$ là điểm thuộc $AB$ thỏa mãn $P$ dao động cùng pha với $A \Rightarrow P$ dao động ngược pha với $O \Rightarrow OP = \left(k + \dfrac{1}{2}\right)\lambda$.

- Xét trên $AH$: $OH < OP < OA \Leftrightarrow 7,2 < \left(k + \dfrac{1}{2}\right)2 < 9 \Rightarrow$ không có giá trị nào của $k$ thỏa mãn.
- Xét trên $HB$: $OH < OP \le OB \Leftrightarrow 7,2 < \left(k + \dfrac{1}{2}\right)2 \le 12 \Rightarrow 3,1 < k \le 5,5 \Rightarrow$ có $2$ giá trị của $k$ thỏa mãn.

*Nhận xét.* Chúc mừng bạn duy nhất có câu trả lời đúng: Nguyễn Huy Hoàng (Bình Định). — **Đinh Thị Thái Quỳnh**

## Bài L2/536
*Điện năng được truyền từ nơi phát đến nơi tiêu thụ bằng đường dây một pha với tổng chiều dài là $160\text{ km}$. Vì công suất hao phí trên đường dây bằng $5\%$ công suất đưa lên nên nơi nhận công suất chỉ còn $47500\text{ kW}$ và điện áp nhận được là $190\text{ kV}$. Hệ số công suất đường dây bằng $1$. Nếu dùng dây đồng có điện trở suất $1,6 \cdot 10^{-8}\ \Omega\text{m}$, khối lượng riêng của đồng là $8800\text{ kg/m}^3$ thì khối lượng đồng dùng làm đường dây này bằng bao nhiêu?*

**Lời giải.** Phần trăm công suất hao phí trên đường dây được tính theo công thức:
$$h = \dfrac{\Delta \mathcal{P}}{\mathcal{P}} = \dfrac{\Delta \mathcal{P}}{\mathcal{P}_{tt} + \Delta \mathcal{P}} \Rightarrow \dfrac{5}{100} = \dfrac{\Delta \mathcal{P}}{47500 \cdot 10^3 + \Delta \mathcal{P}} \Rightarrow \Delta \mathcal{P} = 25 \cdot 10^5\text{ W};$$
$$\mathcal{P} = \mathcal{P}_{tt} + \Delta \mathcal{P} = 5 \cdot 10^7\text{ W}.$$
$$h = \dfrac{\Delta \mathcal{P}}{\mathcal{P}} = \dfrac{RI^2}{UI} = \dfrac{RI}{U} = \dfrac{U - U_{tt}}{U} \Rightarrow \dfrac{5}{100} = \dfrac{U - 190 \cdot 10^3}{U} \Rightarrow U = 2 \cdot 10^5\text{ V}.$$

Mà $\Delta \mathcal{P} = RI^2 = \dfrac{\mathcal{P}^2 R}{U^2} \Rightarrow R = \dfrac{\Delta \mathcal{P} \cdot U^2}{\mathcal{P}^2} = \dfrac{25 \cdot 10^5 \cdot 4 \cdot 10^{10}}{25 \cdot 10^{14}} = 40\ \Omega$.

Mặt khác $R = \rho\dfrac{l}{S} = \rho\dfrac{l^2}{Sl} = \rho\dfrac{l^2}{VD} D = \rho\dfrac{l^2}{m} D$, suy ra:
$$m = \rho\dfrac{l^2 D}{R} = \dfrac{1,6 \cdot 10^{-8} \cdot (160 \cdot 10^3)^2 \cdot 8800}{40} = 90112\text{ kg}.$$

*Nhận xét.* Rất tiếc là không có bạn nào giải được bài này. — **Nguyễn Xuân Quang**
