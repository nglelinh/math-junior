---
layout: thtt_article
title: "Giải bài kỳ trước (Số 542)"
slug: "giai-bai-ky-truoc-542"
section: "Giải bài kỳ trước"
author: "Nhiều tác giả"
issue: 546
month: 12
year: 2022
magazine_pages: "24–31"
pages: "24–31"
lang: vi
permalink: /thtt/546/giai-bai-ky-truoc-542/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/546/photos/sec-giai-bai-ky-truoc.webp' | relative_url }}" alt="Giải bài kỳ trước">
</figure>

## Bài T1/542

**Đề bài.** Tìm các số tự nhiên $n$ thỏa mãn đẳng thức
$$\dfrac{n + 2}{n + 1} + \dfrac{n + 3}{n + 2} + \dots + \dfrac{n + 2024}{n + 2023} = \dfrac{n - 2024}{n - 2023} + \dfrac{n - 2025}{n - 2024} + \dots + \dfrac{n - 4046}{n - 4045}.$$

**Lời giải.** Để các phân số trong đẳng thức đề bài có nghĩa thì cần có $0 \le n \le 2022$ hoặc $n \ge 4046$. Biến đổi đẳng thức đề bài như sau:
$$\begin{aligned}
0 &= \dfrac{n + 2}{n + 1} + \dfrac{n + 3}{n + 2} + \dots + \dfrac{n + 2024}{n + 2023} - \dfrac{n - 2023 - 1}{n - 2023} - \dfrac{n - 2024 - 1}{n - 2024} - \dots - \dfrac{n - 4045 - 1}{n - 4045} \\
  &= 1 + \dfrac{1}{n + 1} + 1 + \dfrac{1}{n + 2} + \dots + 1 + \dfrac{1}{n + 2023} + \dfrac{1}{n - 2023} - 1 + \dfrac{1}{n - 2024} - 1 + \dots + \dfrac{1}{n - 4045} - 1 \\
  &= \left(\dfrac{1}{n + 1} + \dfrac{1}{n - 2023}\right) + \left(\dfrac{1}{n + 2} + \dfrac{1}{n - 2024}\right) + \dots + \left(\dfrac{1}{n + 2023} + \dfrac{1}{n - 4045}\right) \\
  &= (2n - 2022)\left(\dfrac{1}{(n + 1)(n - 2023)} + \dfrac{1}{(n + 2)(n - 2024)} + \dots + \dfrac{1}{(n + 2023)(n - 4045)}\right).
\end{aligned}$$

Suy ra $2n - 2022 = 0$ hoặc
$$A = \dfrac{1}{(n + 1)(n - 2023)} + \dfrac{1}{(n + 2)(n - 2024)} + \dots + \dfrac{1}{(n + 2023)(n - 4045)} = 0.$$

- Nếu $2n - 2022 = 0$, lúc đó $n = 1011$. Thử lại thấy thỏa mãn đẳng thức đề bài.
- Nếu $0 \le n \le 2022$ và $n \ne 1011$ thì $2n - 2022 \ne 0$ và $n - 4045 < n - 4044 < \dots < n - 2024 < n - 2023 < 0$ nên $A < 0$, không thỏa mãn.
- Nếu $n \ge 4046$ thì $n - 2023 > n - 2024 > \dots > n - 4045 > 0$ nên $A > 0$ và $2n - 2022 > 0$, không thỏa mãn.

Vậy chỉ có số $n = 1011$ thỏa mãn đẳng thức đề bài.

*Nhận xét.* Bạn Nhữ Đại Thành (6D, THPT chuyên Hà Nội – Amsterdam) có lời giải đúng. — *Nguyễn Việt Hải*

## Bài T2/542

**Đề bài.** Cho tam giác cân $ABC$ có $\widehat{A} = 100^\circ$, phân giác $BD$. Trên cạnh $BC$ lấy điểm $N$ sao cho $BN = BD$. Chứng minh rằng $NA + NC = BD$.

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/546/figures/fig-06-t2.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T2/542">
</figure>

Do $\widehat{A} = 100^\circ$, cho nên $\widehat{B} = \widehat{C} = 40^\circ$.

Do $BN = BD$ và do $\widehat{DBC} = \dfrac{\widehat{B}}{2} = 20^\circ$ ta có $\widehat{BDN} = \widehat{DNB} = 80^\circ$. Mặt khác do $\widehat{BDA} = \widehat{DBC} + \widehat{DCB} = 20^\circ + 40^\circ = 60^\circ$, cho nên $\widehat{ADN} = 60^\circ + 80^\circ = 140^\circ$.

Hạ $DH \perp BC$, $DG \perp AB$. Do $\widehat{A} = 100^\circ$ ta có $\widehat{DAG} = 80^\circ$. Hai tam giác vuông $ADG$ và $NDH$ bằng nhau vì $DG = DH$ (do $BD$ là phân giác góc $B$) và $\widehat{DAG} = \widehat{DNB} = 80^\circ$. Do đó $DA = DN$.

Trong tam giác cân $DAN$ có $\widehat{ADN} = 140^\circ$ cho nên ta có $\widehat{DNA} = \widehat{DAN} = 20^\circ$. Ta có $\widehat{ANB} = \widehat{DNB} - \widehat{DNA} = 80^\circ - 20^\circ = 60^\circ$.

Lấy trên $BC$ điểm $F$ sao cho $BF = NC$, ta có $\widehat{AFC} = \widehat{ANF} = 60^\circ$ (vì tam giác $ABC$ cân tại $A$). Vậy tam giác $AFN$ là tam giác đều và do đó $NF = AN$. Từ đó có:
$$NA + NC = NF + FB = BN = BD.$$

*Nhận xét.* Nhiều bạn ở Hưng Yên, Nghệ An có lời giải đúng. — *Vũ Đình Hòa*

## Bài T3/542

**Đề bài.** Cho $a, b, c$ là các số nguyên thỏa mãn $ab - bc - ca$ chia hết cho $3$. Chứng minh rằng nếu $a^3 + b^3 + c^3$ chia hết cho $3$ thì $a^3 + b^3 + c^3$ chia hết cho $27$.

**Lời giải.** *Nhận xét:* Với mọi số nguyên $x$ ta có $x^3 - x = x(x^2 - 1) = (x - 1)x(x + 1) \vdots 3$ (vì trong ba số nguyên liên tiếp $x - 1, x, x + 1$ có một số chia hết cho $3$). Do đó:
$$a^3 + b^3 + c^3 - (a + b + c) = (a^3 - a) + (b^3 - b) + (c^3 - c) \vdots 3.$$

Bởi vậy từ giả thiết $a^3 + b^3 + c^3 \vdots 3$ ta suy ra $a + b + c \vdots 3$.

Kết hợp với giả thiết $ab - bc - ca \vdots 3$ ta có:
$$(a + b)(a + b + c) = a^2 + b^2 + (bc + ca - ab) + 3ab \vdots 3 \implies a^2 + b^2 \vdots 3.$$

Chú ý: Với mọi số nguyên $x$ thì $x^2$ chia cho $3$ dư $0$ hoặc $1$. Từ đó ta suy ra $a \vdots 3,\; b \vdots 3 \implies c \vdots 3 \implies a^3 + b^3 + c^3 \vdots 27$. Khẳng định của bài toán đã được chứng minh.

*Nhận xét.* Đây là bài toán số học dạng cơ bản, hay; nhiều học sinh tại Điện Biên, Phú Thọ, Thái Bình, Nghệ An, Hà Tĩnh, Bình Định, TP. Hồ Chí Minh gửi lời giải đúng. — *Nguyễn Minh Đức*

## Bài T4/542

**Đề bài.** Cho tam giác $ABC$ có $\widehat{ABC} = 30^\circ$. Dựng bên ngoài tam giác $ABC$ tam giác $ACD$ vuông cân tại $D$. Chứng minh rằng
$$2BD^2 = BA^2 + BC^2 + BA \cdot BC.$$

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/546/figures/fig-06-t4.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T4/542">
</figure>

Dựng tam giác $BDK$ vuông cân tại $D$ sao cho $K$ và $A$ nằm khác phía so với $BD$. Xét hai tam giác $DAB$ và $DCK$ có:
$$DA = DC, \quad DB = DK, \quad \widehat{ADB} = \widehat{CDK} = 90^\circ - \widehat{CDB}$$
suy ra $\triangle DAB = \triangle DCK$ (c.g.c). Từ đó suy ra $AB = CK$ và $\widehat{DAB} = \widehat{DCK}$.

Vậy:
$$\widehat{BCK} = 360^\circ - \widehat{DCK} - \widehat{DCB} = 360^\circ - \widehat{DAB} - \widehat{DCB} = \widehat{ADC} + \widehat{ABC} = 120^\circ.$$

Hạ $KE \perp BC$ tại $E$, suy ra $\widehat{ECK} = 60^\circ$ dẫn đến $KC = 2EC$. Tam giác $BDK$ vuông cân nên $2BD^2 = BK^2$. Áp dụng định lý Pythagoras cho tam giác vuông $KEB$ ta có:
$$\begin{aligned}
KB^2 &= KE^2 + BE^2 = KE^2 + (BC + CE)^2 \\
     &= KE^2 + CE^2 + BC^2 + 2BC \cdot CE \\
     &= KC^2 + BC^2 + BC \cdot CK = AB^2 + BC^2 + AB \cdot BC \quad (\text{đpcm}).
\end{aligned}$$

*Nhận xét.* Nhiều bạn tại Thái Bình, Phú Thọ, Điện Biên, Nghệ An, Sơn La, Bình Định có lời giải tốt. — *Nguyễn Thanh Hồng*

## Bài T5/542

**Đề bài.** Cho các cặp số thực $(x; y)$ thỏa mãn $2x + y - xy = 1 \; (*)$. Gọi các cặp số $(a; b)$ và $(m; n)$ thỏa mãn đẳng thức $(*)$ sao cho $a > 1 > m$. Tìm giá trị nhỏ nhất của biểu thức $P = (a - m)^2 + (b - n)^2$.

**Lời giải.** Do các cặp $(a, b)$ và $(m, n)$ thỏa mãn đẳng thức $(*)$ nên $2a + b - ab = 1$ và $2m + n - mn = 1$. Từ đó suy ra:
$$b = \dfrac{2a - 1}{a - 1} = 2 + \dfrac{1}{a - 1}; \quad n = \dfrac{2m - 1}{m - 1} = 2 - \dfrac{1}{1 - m}; \quad b - n = \dfrac{1}{a - 1} + \dfrac{1}{1 - m}.$$

Đặt $a - 1 = x,\; 1 - m = y$. Do $a > 1 > m$ nên $x > 0,\; y > 0$. Khi đó $a - m = x + y;\; b - n = \dfrac{1}{x} + \dfrac{1}{y}$. Ta có:
$$P = (a - m)^2 + (b - n)^2 = (x + y)^2 + \left(\dfrac{1}{x} + \dfrac{1}{y}\right)^2.$$

Áp dụng bất đẳng thức $\dfrac{1}{p} + \dfrac{1}{q} \ge \dfrac{4}{p + q}$ ($p > 0, q > 0$) và bất đẳng thức Cauchy ta có:
$$P = (x + y)^2 + \left(\dfrac{1}{x} + \dfrac{1}{y}\right)^2 \ge (x + y)^2 + \left(\dfrac{4}{x + y}\right)^2 \ge 2\sqrt{(x + y)^2 \cdot \dfrac{4^2}{(x + y)^2}} = 8.$$

$P = 8$ khi $x = y = 1$, tức là $a = 2, m = 0, b = 3, n = 1$. Vậy $\min P = 8$ khi $(a, b) = (2, 3)$ và $(m, n) = (0, 1)$.

*Nhận xét.* Tuyên dương các bạn Lê Anh Triết (Hà Nội) và Trần Diệu Linh (Hà Tĩnh) có lời giải lập luận chặt chẽ và ngắn gọn. — *Phạm Thị Bạch Ngọc*

## Bài T6/542

**Đề bài.** Cho $100$ số nguyên dương $a_1, a_2, \dots, a_{100}$ thỏa mãn các điều kiện sau:
1) $1 \le a_1 < a_2 < \dots < a_{99} < a_{100}$.
2) $a_{i+1} = a_i^3 + 2006$ với $i = 1, 2, \dots, 99$.

Chứng minh rằng trong $100$ số đã cho chỉ có nhiều nhất một số là số chính phương.

**Lời giải.** Bằng cách xét từng số dư $0, 1, 2, 3, 4, 5, 6 \pmod 7$, ta dễ dàng thấy rằng nếu $a$ là số nguyên dương thì:
$$\begin{aligned}
a^2 &\equiv 0, 1, 2, 4 \pmod 7 && (1) \\
a^3 &\equiv 0, 1, 6 \pmod 7 && (2) \\
a^3 + 2006 &\equiv 4, 5, 3 \pmod 7 && (3)
\end{aligned}$$

Bây giờ giả sử $a_k$ là số chính phương với $2 \le k \le 100$. Theo nhận xét $(1)$ và $(3)$ ta có $a_k \equiv 0, 1, 2, 4 \pmod 7$ và $a_k = a_{k-1}^3 + 2006 \equiv 4, 5, 3 \pmod 7$. Suy ra $a_k \equiv 4 \pmod 7$. Do đó:
$$a_{k-1}^3 = a_k - 2006 \equiv 0 \pmod 7 \implies a_{k-1} \equiv 0 \pmod 7.$$
Nếu $k > 2$ thì $a_{k-2}^3 = a_{k-1} - 2006 \equiv 3 \pmod 7$, vô lý vì trái với nhận xét $(2)$. Do đó $k = 2$. Như vậy trong dãy số đã cho nếu có hai số chính phương thì chỉ có thể là $a_1, a_2$.

Giả sử $a_1 = x^2,\; a_2 = y^2$ ($x, y \in \mathbb{N}^*$). Theo giả thiết ta có $a_2 = a_1^3 + 2006 \implies y^2 = x^6 + 2006$ hay $(y - x^3)(y + x^3) = 2006$.

Từ hệ thức trên suy ra $x, y$ là hai số cùng chẵn hoặc cùng lẻ (nếu $x, y$ khác tính chẵn lẻ thì vế trái là số lẻ, không thỏa mãn). Do đó hai thừa số $y - x^3$ và $y + x^3$ cùng là số chẵn nên vế trái $(y - x^3)(y + x^3)$ chia hết cho $4$, còn vế phải $2006$ không chia hết cho $4$. Mâu thuẫn.

Vậy trong $100$ số đã cho có nhiều nhất một số là số chính phương. Bài toán được chứng minh.

*Nhận xét.* 1) Có thể xét hai trường hợp $a_1 \vdots 7$ và $a_1 \not\vdots 7$, cả hai đều suy ra $a_3, a_4, \dots, a_{100} \equiv 3 \pmod 7$ không phải số chính phương. 2) Cũng có thể thấy $y^2 = x^6 + 2006$ vô nghiệm theo modulo $4$ vì $y^2 \equiv 0, 1 \pmod 4$ còn $x^6 + 2006 \equiv 2, 3 \pmod 4$. Các bạn Lê Anh Triết (Hà Nội), Nguyễn Huy Hoàng (Bình Định), Nguyễn Thị Thu Phương (Quảng Bình) có bài giải tốt. — *Nguyễn Anh Dũng*

## Bài T7/542

**Đề bài.** Cho tam giác nhọn $ABC$. Tìm giá trị nhỏ nhất của biểu thức
$$P = \sin A + \sin B + \sin C + \tan A + \tan B + \tan C.$$

**Lời giải** *(của Nguyễn Huy Hoàng, Trần Minh Hoàng, Lê Anh Triết)*. Xét hàm số $f(x) = \sin x + \tan x$ với $0 < x < \dfrac{\pi}{2}$. Ta có:
$$f'(x) = \cos x + \dfrac{1}{\cos^2 x}; \quad f''(x) = -\sin x + \dfrac{2\sin x}{\cos^3 x} = \dfrac{\sin x}{\cos^3 x}(2 - \cos^3 x) > 0$$
với mọi $0 < x < \dfrac{\pi}{2}$. Chứng tỏ $f(x)$ là hàm lồi trên khoảng $\left(0, \dfrac{\pi}{2}\right)$. Áp dụng bất đẳng thức lồi cho ba biến $A, B, C$ ta được:
$$f(A) + f(B) + f(C) \ge 3f\!\left(\dfrac{A + B + C}{3}\right) \implies P \ge 3f\!\left(\dfrac{\pi}{3}\right) = 3\left(\dfrac{\sqrt{3}}{2} + \sqrt{3}\right) = \dfrac{9\sqrt{3}}{2}.$$

Dấu bằng xảy ra $P = \dfrac{9\sqrt{3}}{2}$ khi $A = B = C = \dfrac{\pi}{3}$ hay $ABC$ là tam giác đều. Vậy $\min P = \dfrac{9\sqrt{3}}{2}$.

*Nhận xét.* Nhiều bạn tại Bình Định, Hà Nội, Hà Tĩnh, Hưng Yên, Quảng Bình, Thừa Thiên Huế gửi bài giải đúng. — *Tạ Duy Phượng*

## Bài T8/542

**Đề bài.** Cho tam giác nhọn $ABC$ có trực tâm $H$ và tâm đường tròn nội tiếp $I$. Kéo dài $AH, BH, CH$ theo thứ tự cắt đường tròn ngoại tiếp tam giác $ABC$ tại $A_2, B_2, C_2$. Chứng minh rằng
$$\dfrac{1}{HA_2} + \dfrac{1}{HB_2} + \dfrac{1}{HC_2} \ge \dfrac{1}{IA} + \dfrac{1}{IB} + \dfrac{1}{IC}.$$

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/546/figures/fig-06-t8.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T8/542">
</figure>

Đặt $BC = a, CA = b, AB = c$. Gọi $R, r$ lần lượt là bán kính đường tròn ngoại tiếp, bán kính đường tròn nội tiếp tam giác $ABC$; $O$ là tâm đường tròn ngoại tiếp tam giác $ABC$; $M$ là trung điểm của $AB$; $D$ là giao điểm thứ hai của $BI$ với đường tròn $(O)$; $A_1$ là giao điểm của $AH$ với $BC$. Khi đó:
$$HA_2 = 2HA_1 = 2HC \cdot \sin\widehat{HCB} = 2 \cdot 2OM \cdot \sin\widehat{HAB} = 4(R\cos C)\cos B = 4R\cos B\cos C.$$
Tương tự: $HB_2 = 4R\cos C\cos A$; $HC_2 = 4R\cos A\cos B$.

Bằng biến đổi góc dễ chứng minh $DA = DI = DC$, hay $D$ là tâm đường tròn ngoại tiếp tam giác $AIC$. Kết hợp với định lý sin trong tam giác này và tam giác $ABC$ ta được:
$$IA = 2AD\sin\dfrac{C}{2} = 2\left(2R\sin\dfrac{B}{2}\right)\sin\dfrac{C}{2} = 4R\sin\dfrac{B}{2}\sin\dfrac{C}{2}.$$
Tương tự: $IB = 4R\sin\dfrac{C}{2}\sin\dfrac{A}{2}$; $IC = 4R\sin\dfrac{A}{2}\sin\dfrac{B}{2}$.

Do đó bất đẳng thức cần chứng minh tương đương với:
$$\dfrac{1}{\cos A\cos B} + \dfrac{1}{\cos B\cos C} + \dfrac{1}{\cos C\cos A} \ge \dfrac{1}{\sin\dfrac{A}{2}\sin\dfrac{B}{2}} + \dfrac{1}{\sin\dfrac{B}{2}\sin\dfrac{C}{2}} + \dfrac{1}{\sin\dfrac{C}{2}\sin\dfrac{A}{2}} \quad (*).$$

Ta có:
$$\dfrac{1}{\cos A\cos B} = \dfrac{2}{2\cos A\cos B} = \dfrac{2}{\cos(A - B) + \cos(A + B)} \ge \dfrac{2}{1 - \cos C} = \dfrac{1}{\sin^2\dfrac{C}{2}}.$$
Tương tự: $\dfrac{1}{\cos B\cos C} \ge \dfrac{1}{\sin^2\dfrac{A}{2}}$; $\dfrac{1}{\cos C\cos A} \ge \dfrac{1}{\sin^2\dfrac{B}{2}}$.

Từ đó:
$$\dfrac{1}{\cos A\cos B} + \dfrac{1}{\cos B\cos C} + \dfrac{1}{\cos C\cos A} \ge \dfrac{1}{\sin^2\dfrac{A}{2}} + \dfrac{1}{\sin^2\dfrac{B}{2}} + \dfrac{1}{\sin^2\dfrac{C}{2}} \ge \dfrac{1}{\sin\dfrac{A}{2}\sin\dfrac{B}{2}} + \dfrac{1}{\sin\dfrac{B}{2}\sin\dfrac{C}{2}} + \dfrac{1}{\sin\dfrac{C}{2}\sin\dfrac{A}{2}}.$$

Vậy bất đẳng thức $(*)$ được chứng minh, do đó bất đẳng thức ở đề bài được chứng minh. Đẳng thức xảy ra khi và chỉ khi tam giác $ABC$ đều.

*Nhận xét.* Các bạn Lê Tuấn Nghĩa (Hưng Yên), Nguyễn Hữu Trí (Bình Định), Nguyễn Trần Hoàng (Quảng Bình), Trần Minh Hoàng (Hà Tĩnh) có lời giải tốt. — *Hồ Quang Vinh*

## Bài T9/542

**Đề bài.** Chứng minh rằng với mọi số thực $x, y, z$ ta luôn có:
$$(x^2 - x + 1)(y^2 - y + 1)(z^2 - z + 1) \ge (x - y)(y - z)(z - x).$$
Đẳng thức xảy ra khi nào?

**Lời giải** *(theo bạn Trần Minh Hoàng, 10T1, THPT chuyên Hà Tĩnh, Hà Tĩnh)*. Đổi biến $a = 2x - 1,\; b = 2y - 1,\; c = 2z - 1$. Không mất tính tổng quát, giả sử $c = \max\{a, b, c\}$. Khi đó bất đẳng thức cần chứng minh trở thành:
$$(a^2 + 3)(b^2 + 3)(c^2 + 3) \ge 8(a - b)(b - c)(c - a)$$
$$\iff b^2(a^2 + 3)(c^2 + 3) + 3(a^2 + 3)(c^2 + 3) + 8\big[b^2 - b(a + c) + ac\big](c - a) \ge 0$$
$$\iff b^2\big[(a^2 + 3)(c^2 + 3) + 8(c - a)\big] - 8(c^2 - a^2)b + 3(a^2 + 3)(c^2 + 3) + 8ac(c - a) \ge 0 \quad (1).$$

Xem vế trái của $(1)$ là tam thức bậc hai theo $b$. Vì $(a^2 + 3)(c^2 + 3) + 8(c - a) > 0$ nên để chứng minh $(1)$ ta cần chứng minh:
$$\Delta' = 16(c^2 - a^2)^2 - \big[(a^2 + 3)(c^2 + 3) + 8(c - a)\big]\big[3(a^2 + 3)(c^2 + 3) + 8ac(c - a)\big] \le 0 \quad (2).$$

Biến đổi tương đương:
$$(2) \iff 16(c - a)^2(c + a)^2 \le 3(a^2 + 3)^2(c^2 + 3)^2 + 8(a^2 + 3)(c^2 + 3)(c - a)(ca + 3) + 64ca(c - a)^2$$
$$\iff 16(c - a)^4 \le 3(a^2 + 3)^2(c^2 + 3)^2 + 8(a^2 + 3)(c^2 + 3)(c - a)(ca + 3).$$

Đặt $s = ca + 3,\; t = c - a$ thì $s^2 + 3t^2 = (a^2 + 3)(c^2 + 3)$. Do đó ta cần chứng minh:
$$16t^4 \le 3(s^2 + 3t^2)^2 + 8st(s^2 + 3t^2) \quad (3).$$
Ta có $(3) \iff (s + t)^2(3s^2 + 2st + 11t^2) \ge 0$. Bất đẳng thức cuối này luôn đúng với mọi $s, t \in \mathbb{R}$. Vậy bất đẳng thức đã cho được chứng minh. Dấu đẳng thức xảy ra khi, chẳng hạn $(x; y; z) = \left(-1; \dfrac{1}{2}; 2\right)$ và các hoán vị vòng quanh.

*Nhận xét.* Biểu thức chỉ đối xứng hoán vị vòng quanh nên chỉ được giả sử một số là max hoặc min, không được giả sử $x \ge y \ge z$. Hai bạn Trần Minh Hoàng (Hà Tĩnh) và Nguyễn Huy Hoàng (Bình Định) giải đúng bài này. — *Trần Hữu Nam*

## Bài T10/542

**Đề bài.** Chứng minh rằng với mọi số nguyên dương $m$, $2m^2 + 4m + 4$ không có ước nào có dạng $2^n - 1$, với $n$ là số nguyên dương lớn hơn $1$.

**Lời giải** *(của bạn Vũ Tiến Đạt, 12T, THPT chuyên Lê Quý Đôn, Bình Định)*. Ta có nhận xét sau: *Cho $p$ là số nguyên tố dạng $4k + 3$. Giả sử $p \mid a^2 + b^2$. Khi đó $p \mid a$ và $p \mid b$.*

*Chứng minh nhận xét.* Giả sử trái lại, khi đó dễ thấy $(a, p) = (b, p) = 1$. Theo định lý Fermat nhỏ, theo modulo $p$ với $p = 4k + 3$ ta có:
$$a^{p-1} \equiv b^{p-1} \equiv 1 \implies a^{4k+2} \equiv b^{4k+2} \implies (a^2)^{2k+1} \equiv (b^2)^{2k+1} \quad (1).$$
Vì $a^2 \equiv -b^2$ nên thay vào $(1)$ ta được $-b^{4k+2} \equiv b^{4k+2} \implies 2b^{4k+2} \equiv 0 \implies b \equiv 0$, mâu thuẫn. Nhận xét được chứng minh.

Trở lại bài toán. Giả sử trái lại $2m^2 + 4m + 4$ có ước dạng $2^n - 1$. Vì $2^n - 1$ là số lẻ có dạng $4k + 3$ nên $2^n - 1$ phải có ít nhất một ước nguyên tố lẻ $p$ dạng $4k + 3$ (vì nếu ngược lại thì mọi ước của $2^n - 1$ đều có dạng $4k + 1$, khi đó $2^n - 1 \equiv 1 \pmod 4$, vô lý).

Khi đó $p \mid 2m^2 + 4m + 4 \implies p \mid 2(m^2 + 2m + 2) \implies p \mid m^2 + 2m + 2 = (m + 1)^2 + 1 \implies p \mid 1$ (theo nhận xét trên), điều này mâu thuẫn.

Vậy $2m^2 + 4m + 4$ không có ước dạng $2^n - 1$.

*Nhận xét.* Ngoài bạn Đạt, các bạn Võ Trần Hiên (Tiền Giang), Lê Anh Triết (Hà Nội), Lê Quang (Đồng Nai), Trần Minh Hoàng (Hà Tĩnh), Nguyễn Thị Thu Phương (Quảng Bình) cũng có lời giải tốt. — *Đặng Hùng Thắng*

## Bài T11/542

**Đề bài.** Cho các số thực $a, b, c$ thỏa mãn $a + b + c = 3$. Chứng minh rằng
$$\dfrac{1}{\sqrt{a^2 + 3}} + \dfrac{1}{\sqrt{b^2 + 3}} + \dfrac{1}{\sqrt{c^2 + 3}} \le \dfrac{3}{2}.$$

**Lời giải.** Không mất tính tổng quát, coi $a \ge b \ge c$ thì $a - 1 \ge b - 1 \ge c - 1$ và $(a - 1) + (b - 1) + (c - 1) = 0$ nên tồn tại hai trong ba số $a - 1, b - 1, c - 1$ có tích không âm. Giả sử $(a - 1)(b - 1) \ge 0$. Ta đưa bài toán chứng minh bất đẳng thức đã cho về bất đẳng thức theo biến $c$. Áp dụng bất đẳng thức Schwarz ta có:
$$\begin{aligned}
\dfrac{2}{a^2 + 3} + \dfrac{2}{b^2 + 3} &= \dfrac{4}{3} - \dfrac{1}{3}\left(\dfrac{2a^2}{a^2 + 3} + \dfrac{2b^2}{b^2 + 3}\right) \le \dfrac{4}{3} - \dfrac{1}{3} \cdot \dfrac{2(a + b)^2}{a^2 + b^2 + 6} \\
&= \dfrac{4}{3} - \dfrac{1}{3} \cdot \dfrac{2(a + b)^2}{7 + (a + b - 1)^2 - 2(a - 1)(b - 1)} \le \dfrac{4}{3} - \dfrac{1}{3} \cdot \dfrac{2(a + b)^2}{7 + (a + b - 1)^2} \\
&= \dfrac{4}{3} - \dfrac{1}{3} \cdot \dfrac{2(3 - c)^2}{7 + (2 - c)^2} = \dfrac{2(c^2 - 2c + 13)}{3(c^2 - 4c + 11)} \quad (1).
\end{aligned}$$

Và:
$$\begin{aligned}
\left(\dfrac{1}{\sqrt{a^2 + 3}} + \dfrac{1}{\sqrt{b^2 + 3}} + \dfrac{1}{\sqrt{c^2 + 3}}\right)^2
&= \left(\dfrac{\sqrt{2}}{\sqrt{a^2 + 3}}\cdot\dfrac{1}{\sqrt{2}} + \dfrac{\sqrt{2}}{\sqrt{b^2 + 3}}\cdot\dfrac{1}{\sqrt{2}} + \dfrac{1}{\sqrt{2}}\cdot\dfrac{\sqrt{2}}{\sqrt{c^2 + 3}}\right)^2 \\
&\le \left(\dfrac{2}{a^2 + 3} + \dfrac{2}{b^2 + 3} + \dfrac{1}{2}\right)\left(\dfrac{1}{2} + \dfrac{1}{2} + \dfrac{2}{c^2 + 3}\right) \\
&= \left(\dfrac{2}{a^2 + 3} + \dfrac{2}{b^2 + 3} + \dfrac{1}{2}\right)\left(1 + \dfrac{2}{c^2 + 3}\right).
\end{aligned}$$

Sử dụng $(1)$ ta chỉ cần chứng minh:
$$\left(\dfrac{2(c^2 - 2c + 13)}{3(c^2 - 4c + 11)} + \dfrac{1}{2}\right)\left(1 + \dfrac{2}{c^2 + 3}\right) \le \dfrac{9}{4} \iff \dfrac{7c^2 - 20c + 85}{6(c^2 - 4c + 11)} \cdot \dfrac{c^2 + 5}{c^2 + 3} \le \dfrac{9}{4}$$
$$\iff 27(c^2 + 3)(c^2 - 4c + 11) \ge 2(c^2 + 5)(7c^2 - 20c + 85)$$
$$\iff 13c^4 - 68c^3 + 138c^2 - 124c + 41 \ge 0 \iff (c - 1)^2(13c^2 - 42c + 41) \ge 0.$$

Điều này là hiển nhiên vì $13c^2 - 42c + 41 > 0$ (có $\Delta' = 21^2 - 13 \cdot 41 = -92 < 0$).

Vậy bất đẳng thức được chứng minh. Dấu đẳng thức xảy ra khi và chỉ khi $a = b = c = 1$.

*Nhận xét.* Đây là dạng toán ước lượng với kỹ thuật tương đối phức tạp nên rất ít bạn tham gia giải. — *Nguyễn Văn Mậu*

## Bài T12/542

**Đề bài.** Cho tam giác nhọn $ABC$, $\omega, \gamma$ theo thứ tự là đường tròn ngoại tiếp và đường tròn nội tiếp tam giác. $D$ là tiếp điểm của $\gamma$ với $BC$. $M$ là điểm thay đổi trên cung nhỏ $BC$ của $\omega$. Từ $M$ kẻ các tiếp tuyến $ME, MF$ với $\gamma$ ($E, F$ là các tiếp điểm). $P$ đối xứng với $D$ qua tâm của $\gamma$. $H$ là trực tâm tam giác $PEF$.

a) Chứng minh rằng $H$ luôn thuộc một đường tròn cố định.

b) Lấy $B_1, C_1$ lần lượt thuộc tia đối của các tia $CA, CB$ ($B_1 \ne C,\; C_1 \ne B$). Qua $B_1$ kẻ tiếp tuyến (khác $AC$) với $\gamma$, cắt $BC, BA$ lần lượt tại $A_1, C_2$. Qua $C_1$ kẻ tiếp tuyến (khác $AB$) với $\gamma$, cắt $CB, CA$ lần lượt tại $A_2, B_2$. Giả sử $B_1 C_2,\; C_1 B_2,\; AM$ đồng quy và đường tròn ngoại tiếp các tam giác $MA_1 A_2,\; MB_1 B_2,\; MC_1 C_2$ theo thứ tự cắt $\omega$ lần thứ hai tại $X, Y, Z$. Chứng minh rằng $AX, BY, CZ$ đồng quy.

**Lời giải** *(theo bạn Trần Minh Hoàng, 10T1, THPT chuyên Hà Tĩnh, Hà Tĩnh)*.

a) Gọi $Q$ là trung điểm của $EF$; $r$ là bán kính của $\gamma$; $N_I^{r^2}$ là phép nghịch đảo tâm $I$ phương tích $r^2$; $V_D^2$ là phép vị tự tâm $D$ tỉ số $2$.

Dễ thấy $H = V_D^2(Q) = V_D^2\big(N_I^{r^2}(M)\big) \in V_D^2(\omega) = \omega'$. Điều đó có nghĩa là $H$ luôn thuộc đường tròn $\omega'$ xác định như trên.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/546/figures/fig-06-t12a.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T12/542 phần a">
</figure>

b) Kết quả cần chứng minh là hệ quả trực tiếp của bổ đề sau.

*Bổ đề.* Cho tam giác $ABC$, $(O)$ là đường tròn ngoại tiếp, điểm $M$ thuộc $(O)$. Các đường thẳng $d_1, d_2$ không đi qua $A, B, C$. $A_1, B_1, C_1$ theo thứ tự là giao điểm của $d_1$ và $BC, CA, AB$. $A_2, B_2, C_2$ theo thứ tự là giao điểm của $d_2$ và $BC, CA, AB$. $X, Y, Z$ theo thứ tự là giao điểm thứ hai của $(O)$ và các đường tròn $(MA_1 A_2), (MB_1 B_2), (MC_1 C_2)$. Khi đó $AX, BY, CZ$ đồng quy.

*Chứng minh.* Gọi $A_3, B_3, C_3$ theo thứ tự là giao điểm của $BC, CA, AB$ và $MX, MY, MZ$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/546/figures/fig-06-t12b.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T12/542 phần b">
</figure>

Dễ thấy $\overline{A_3 B}\cdot\overline{A_3 C} = \overline{A_3 M}\cdot\overline{A_3 X} = \overline{A_3 A_1}\cdot\overline{A_3 A_2}$. Do đó:
$$\dfrac{\overline{A_3 B}}{\overline{A_3 A_1}} = \dfrac{\overline{A_3 A_2}}{\overline{A_3 C}} = -\dfrac{\overline{A_3 A_2} - \overline{A_3 B}}{\overline{A_3 A_1} - \overline{A_3 C}} = -\dfrac{\overline{BA_2}}{\overline{CA_1}}; \quad \dfrac{\overline{A_3 C}}{\overline{A_3 A_1}} = \dfrac{\overline{A_3 A_2}}{\overline{A_3 B}} = -\dfrac{\overline{A_3 A_2} - \overline{A_3 C}}{\overline{A_3 A_1} - \overline{A_3 B}} = -\dfrac{\overline{CA_2}}{\overline{BA_1}}.$$
Vậy $\dfrac{\overline{A_3 B}}{\overline{A_3 C}} = \dfrac{\overline{BA_2}\cdot\overline{BA_1}}{\overline{CA_1}\cdot\overline{CA_2}}$. Tương tự: $\dfrac{\overline{B_3 C}}{\overline{B_3 A}} = \dfrac{\overline{CB_2}\cdot\overline{CB_1}}{\overline{AB_1}\cdot\overline{AB_2}}$; $\dfrac{\overline{C_3 A}}{\overline{C_3 B}} = \dfrac{\overline{AC_2}\cdot\overline{AC_1}}{\overline{BC_1}\cdot\overline{BC_2}}$.

Nhân theo vế ba đẳng thức trên, chú ý rằng các bộ ba điểm $(A_1, B_1, C_1)$ và $(A_2, B_2, C_2)$ thẳng hàng, theo định lý Menelaus ta có:
$$\prod \dfrac{\overline{A_3 B}}{\overline{A_3 C}} = \prod \dfrac{\overline{BA_2}\cdot\overline{BA_1}}{\overline{CA_1}\cdot\overline{CA_2}} = \prod \dfrac{\overline{A_1 B}}{\overline{A_1 C}} \cdot \prod \dfrac{\overline{A_2 B}}{\overline{A_2 C}} = 1 \cdot 1 = 1.$$

Từ đó, lại theo định lý Menelaus đảo, suy ra $A_3, B_3, C_3$ thẳng hàng. Gọi $d$ là đường thẳng chứa $A_3, B_3, C_3$. Áp dụng định lý Pascal cho sáu điểm $\begin{pmatrix} M & A & B \\ C & Y & X \end{pmatrix}$, chú ý rằng $B_3 = AC \cap MY$, $A_3 = BC \cap MX$, suy ra $AX \cap BY \in A_3 B_3 \equiv d$. Tương tự $AX \cap CZ \in A_3 C_3 \equiv d$. Vậy $AX, BY, CZ$ đồng quy (tại một điểm thuộc $d$).

*Nhận xét.* Bài toán khó; ngoài bạn Hoàng còn có các bạn Nguyễn Thị Thu Phương, Nguyễn Trần Hoàng (Quảng Bình), Phạm Nguyên Khang (Sóc Trăng), Huỳnh Nguyên Vỹ (Thừa Thiên Huế) giải tốt. Bạn Thu Phương còn phát biểu nhận xét hay: $X, Y, Z$ là tiếp điểm của $\omega$ và các đường tròn Mixtilinear đối diện các đỉnh $A, B, C$. — *Nguyễn Minh Hà*

## Bài L1/542

**Đề bài.** Trên mặt nước có hai nguồn kết hợp $S_1, S_2$ cách nhau $6\sqrt{2}\text{ cm}$ dao động theo phương trình $u = a\cos 20\pi t$, với $t$ đo bằng giây. Biết tốc độ truyền sóng trên mặt nước là $40\text{ cm/s}$ và coi biên độ sóng không đổi trong quá trình truyền. Điểm gần nhất dao động ngược pha với các nguồn nằm trên đường trung trực của $S_1 S_2$ và cách $S_1 S_2$ một đoạn bằng bao nhiêu?

**Lời giải.** Gọi $M$ là điểm dao động ngược pha gần nguồn $S_1$ nhất. Ta có $MS_1 = d$, $\lambda = \dfrac{v}{f} = \dfrac{40}{10} = 4\text{ cm}$;
$$u_M = 2a\cos\!\left(20\pi t - \dfrac{2\pi d}{\lambda}\right).$$
Độ lệch pha của $M$ và nguồn $S_1$ là:
$$\Delta\varphi = \dfrac{2\pi d}{\lambda} = (2k + 1)\pi \implies d = \left(k + \dfrac{1}{2}\right)\lambda = 4k + 2.$$
Với điều kiện $d \ge OS_1 = 3\sqrt{2}\text{ cm} \implies 4k + 2 \ge 3\sqrt{2} \implies k \ge 0{,}56$. $d_{\min}$ ứng với $k = 1$, khi đó $d_{\min} = 6\text{ cm}$.

Vậy $OM = \sqrt{d^2 - OS_1^2} = 3\sqrt{2}\text{ cm}$.

*Đinh Thị Thái Quỳnh*

## Bài L2/542

**Đề bài.** Một đoạn mạch $A_1 B_1$ có $R_1, L_1, C_1$ mắc nối tiếp, cộng hưởng điện với tần số $f_1 = 30\text{ Hz}$. Một đoạn mạch khác $A_2 B_2$ có $R_2, L_2, C_2$ mắc nối tiếp, cộng hưởng điện với tần số $f_2 = 40\text{ Hz}$. Biết $C_1 = C_2$. Nếu mắc nối tiếp hai đoạn mạch đó với nhau thì đoạn mạch mới tạo thành sẽ cộng hưởng điện với tần số là bao nhiêu?

**Lời giải.** Ta có $\omega_1 = \dfrac{1}{\sqrt{L_1 C}};\; \omega_2 = \dfrac{1}{\sqrt{L_2 C}}$. Khi mắc nối tiếp: $L = L_1 + L_2$ và $C_{\text{mới}} = 0{,}5C$. Đoạn mạch cộng hưởng điện với:
$$\omega = \sqrt{\dfrac{1}{(L_1 + L_2)\dfrac{C}{2}}} = \sqrt{\dfrac{2}{L_1 C + L_2 C}} = \sqrt{\dfrac{2}{\dfrac{1}{\omega_1^2} + \dfrac{1}{\omega_2^2}}} = \dfrac{\omega_1 \omega_2 \sqrt{2}}{\sqrt{\omega_1^2 + \omega_2^2}} \implies f = \dfrac{f_1 f_2 \sqrt{2}}{\sqrt{f_1^2 + f_2^2}} = 24\sqrt{2}\text{ Hz}.$$

*Nguyễn Xuân Quang*
