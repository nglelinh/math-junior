---
layout: thtt_article
title: "Giải bài kỳ trước (Số 538)"
slug: giai-bai-ky-truoc-538
section: "Giải bài kỳ trước"
author: "Nhiều tác giả"
issue: 542
month: 8
year: 2022
magazine_pages: "21–30"
pages: "23–32"
lang: vi
permalink: /thtt/542/giai-bai-ky-truoc-538/
---

<figure class="thtt-fig thtt-sec-banner">
  <img src="{{ '/public/thtt/542/photos/sec-giai-bai.webp' | relative_url }}" alt="Giải bài kỳ trước">
</figure>

## Bài T1/538
*Tìm tất cả các cặp số nguyên $(x; y)$ sao cho $x^2 + y = y^{2023}$.*

**Lời giải.** Từ $x^2 + y = y^{2023}$ suy ra:
$$x^2 = y^{2023} - y = y(y^{2022} - 1).$$
Nếu $x = 0$ thì hoặc $y = 0$ hoặc $y^{2022} - 1 = 0$.

Từ $y^{2022} = 1$ suy ra hoặc $y = 1$ hoặc $y = -1$.

Nếu $x$ khác $0$ thì $x^2 > 0$ nên $y(y^{2022} - 1) > 0$ và hai số $y$ và $y^{2022} - 1$ phải cùng dấu, hơn nữa số $y$ khác $1$, khác $-1$ nên $y^{2022} - 1 > 0$ và $y > 0$.

Gọi số nguyên dương $a$ là ước số chung lớn nhất của $y$ và $y^{2022} - 1$ thì $a$ là ước số của $y^{2022}$ nên $a$ là ước số của $y^{2022} - (y^{2022} - 1) = 1$, do đó $a = 1$.

Vì $y(y^{2022} - 1) = x^2$ nên mỗi ước số nguyên tố $p$ của $y^{2022} - 1$ cũng là ước số nguyên tố của $x^2$ nhưng không là ước số của $y$, do đó số mũ cao nhất của $p$ trong $y^{2022} - 1$ phải là số chẵn. Xét tất cả các ước số nguyên tố $p$ như thế của $y^{2022} - 1$ ta có $y^{2022} - 1 = n^2$. Từ đó $y^{2022} - n^2 = 1$, hay là
$$(y^{1011} + n)(y^{1011} - n) = 1.$$
Mỗi thừa số ở vế trái đẳng thức này đều là số nguyên nên chỉ xảy ra một trong hai trường hợp:
1) $y^{1011} + n = 1$ và $y^{1011} - n = 1$ hoặc
2) $y^{1011} + n = -1$ và $y^{1011} - n = -1$.

Trong trường hợp 1 thì $n = y^{1011} - 1 = -n$ nên số nguyên $n = 0$.

Trong trường hợp 2 thì $n = y^{1011} + 1 = -n$ nên số nguyên $n = 0$.

Thay $n = 0$ vào $y^{2022} - n^2 = 1$ được $y^{2022} - 1 = 0$, suy ra $x^2 = y(y^{2022} - 1) = 0$, trái với số $x^2 > 0$ (loại).

Vậy chỉ có các cặp số nguyên $(x; y)$ sau thỏa mãn điều kiện của bài toán: $(0; 0)$, $(0; 1)$, $(0; -1)$.

**Nhận xét.** Trong lời giải trên, thực chất ta đã chứng minh một kết quả hay dùng là: *Nếu tích của hai số nguyên dương nguyên tố cùng nhau là một số chính phương thì hai số nguyên đó là hai số chính phương.* Hoan nghênh bạn Lê Tuấn Hiệp, 6C, THCS Đoàn Thị Điểm, Yên Mỹ, Hưng Yên đã cho lời giải đúng.

*NGUYỄN VIỆT HẢI*

---

## Bài T2/538
*Cho tam giác $ABC$ có $\widehat{BAC} = 75^\circ$, $\widehat{ABC} = 45^\circ$. $D$ là một điểm thuộc đoạn $AB$ sao cho $AD = 2BD$. Tính số đo góc $\widehat{BCD}$.*

**Lời giải.** Trên cạnh $AB$ ta lấy $D'$ sao cho $\widehat{BD'C} = 120^\circ$. Trên tia đối của tia $D'B$ chọn $A'$ sao cho $DA' = 2BD'$ (tức $D'A' = 2BD'$). Gọi $G$ là hình chiếu của $A'$ lên $D'C$, $H$ là trung điểm của $D'A'$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/542/figures/fig-06-1.svg' | relative_url }}" alt="Hình vẽ giải bài T2/538">
</figure>

Trong tam giác vuông $D'GA'$ ta có $HD' = HG = HA'$. Tam giác cân $HD'G$ có góc $\widehat{GD'H} = 60^\circ$ cho nên là tam giác đều, cho nên góc $\widehat{D'HG} = \widehat{HD'G} = 60^\circ$. Do đó $BD' = D'H = D'G$, cho nên tam giác $BGH$ vuông tại $G$. Tam giác vuông $BGH$ bằng tam giác vuông $A'GD'$ (g.c.g), cho nên $GB = GA'$. Mặt khác, trong tam giác cân $D'BG$ ta có $\widehat{D'GB} = \widehat{D'BG} = 30^\circ$ do $\widehat{A'D'G} = 60^\circ$. Do $\widehat{B} = 45^\circ$ cho nên $\widehat{GBC} = 15^\circ$. Do $\widehat{B} = 45^\circ$ và $\widehat{BD'C} = 120^\circ$ nên $\widehat{GCB} = 15^\circ$. Tam giác $GBC$ cân tại $G$. Ta có $GB = GC$. Kết hợp với $GB = GA'$, ta có tam giác $GA'C$ là tam giác vuông cân. Ta có $\widehat{GA'C} = 45^\circ$. Do $\widehat{D'A'G} = 30^\circ$ cho nên $\widehat{D'A'C} = 75^\circ$. Vậy $A'$ trùng với $A$, cho nên $D'$ trùng với $D$. Ta có: $\widehat{BCD} = \widehat{BCD'} = 15^\circ$.

**Nhận xét.** Không có bạn nào giải được bài toán này.

*VŨ ĐÌNH HÒA*

---

## Bài T3/538
*Tìm số nguyên dương $n$ thỏa mãn: mỗi số $\dfrac{n + 3}{2}; n - 5; 2n + 1$ là lập phương của một số nguyên.*

**Lời giải.** Vì $\dfrac{n + 3}{2}$ là số nguyên nên $n$ là số lẻ.

Đặt $n = 2k + 1$, ta có: $\dfrac{n + 3}{2} = k + 2; n - 5 = 2k - 4; 2n + 1 = 4k + 3$ với $k$ là số nguyên không âm.

Vì mỗi số $k + 2; 2k - 4; 4k + 3$ là lập phương của một số nguyên nên tích của chúng là lập phương của một số nguyên $a$:
$$(k + 2)(2k - 4)(4k + 3) = a^3 \Leftrightarrow 8k^3 + 6k^2 - 32k - 24 = a^3.$$
Nếu $k \in \{0, 1, 2, 3, 4, 5\}$ thì $1 < k + 2 < 8$, nên $k + 2$ không phải là lập phương của một số nguyên, không thỏa mãn bài toán.

Với $k \ge 6$, dễ thấy:
$$(2k - 1)^3 = 8k^3 - 12k^2 + 6k - 1 < 8k^3 + 6k^2 - 32k - 24 < (2k + 1)^3 = 8k^3 + 12k^2 + 6k + 1.$$
Nghĩa là $(2k - 1)^3 < a^3 < (2k + 1)^3 \Rightarrow a = 2k$.

Ta được: $8k^3 + 6k^2 - 32k - 24 = 8k^3 \Leftrightarrow 6k^2 - 32k - 24 = 0 \Leftrightarrow 2(k - 6)(3k + 2) = 0$.

Vì $k$ là số nguyên không âm nên $k = 6 \Rightarrow n = 13$.

Thử lại: với $n = 13$ có: $\dfrac{n + 3}{2} = 2^3; n - 5 = 2^3; 2n + 1 = 3^3$ thỏa mãn bài toán.

Vậy $n = 13$ là giá trị duy nhất phải tìm.

**Nhận xét.** 1) Điều then chốt của bài toán là tìm ra dãy bất đẳng thức kẹp: $(2k - 1)^3 < a^3 < (2k + 1)^3$; suy ra $a = 2k$.
2) Với $k \ge 6$, bất đẳng thức $8k^3 - 12k^2 + 6k - 1 < 8k^3 + 6k^2 - 32k - 24 \Leftrightarrow 18k^2 - 38k - 23 > 0$ đúng vì $18k^2 - 38k - 23 > 18k(k - 6) + 4(k - 6) \ge 0$; vế phải hiển nhiên.
*Các bạn có lời giải tốt:* Lê Tuấn Nghĩa (Hưng Yên), Trần Minh Hoàng (Hà Tĩnh), Trần Lan Anh (Phú Thọ), Trần Việt Anh (Hà Nội).

*NGUYỄN ANH DŨNG*

---

## Bài T4/538
*Gọi $I$ là giao điểm các đường phân giác trong của tam giác $ABC$ vuông tại $A$; $M$ là trung điểm của $BC$; $N$ là giao điểm của $MI$ với $AB$. Biết rằng $\widehat{BNM} = 75^\circ$, hãy tính số đo góc $\widehat{ABC}$.*

**Lời giải.** *(Theo bạn Nguyễn Nguyên Thịnh, 8A4, THCS P. Bình Định; Bình Định).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/542/figures/fig-06-2.svg' | relative_url }}" alt="Hình vẽ giải bài T4/538">
</figure>

Ta có $MB = MA = MC$ (tính chất tam giác vuông), suy ra $\widehat{AMC} = 90^\circ + \dfrac{\widehat{ABC}}{2}$.

Mà $\widehat{AIC} = 180^\circ - \widehat{IAC} - \widehat{ICA} = 90^\circ + \dfrac{\widehat{ABC}}{2}$, vậy $\widehat{AMC} = \widehat{AIC}$, nên tứ giác $AIMC$ nội tiếp.

Suy ra:
$$\widehat{NIA} = \widehat{MCA} \text{ (tính chất)} \quad (1).$$
Mặt khác,
$$\widehat{NIA} = \widehat{BNM} - \widehat{NAI} = 75^\circ - 45^\circ = 30^\circ \quad (2).$$
Từ (1) và (2) suy ra $\widehat{ACB} = 30^\circ$.

Do đó $\widehat{ABC} = 90^\circ - \widehat{ACB} = 60^\circ$.

**Nhận xét.** Ngoài bạn Thịnh, chỉ có bạn Trần Minh Hoàng (Hà Tĩnh) cho lời giải đúng nhưng hơi dài.

*NGUYỄN THANH HỒNG*

---

## Bài T5/538
*Cho các số thực dương $x, y$ thỏa mãn $x^3 y^3 + 12xy^2 + 8 \le 8y^3$. Tìm giá trị nhỏ nhất của biểu thức $Q = \dfrac{x^4 + 3x^2 y^2 + 2y^4}{xy^3}$.*

**Lời giải.** Đặt $xy = a, 2y = b$. Từ giả thiết ta có $a, b$ là các số thực dương và
$$\begin{aligned}
0 &\ge x^3 y^3 + 12xy^2 + 8 - 8y^3 = a^3 + 6ab + 8 - b^3 \\
&= (a - b)^3 + 3ab(a - b + 2) + 8 \\
&= (a - b + 2)\big[(a - b)^2 - 2(a - b) + 4 + 3ab\big] \\
&= (a - b + 2)\big[(a - b - 1)^2 + 3 + 3ab\big] \\
&\Rightarrow 0 \ge a - b + 2 = xy - 2y + 2 \Rightarrow \frac{2y - 2}{y^2} \ge \frac{x}{y} \\
&\Rightarrow \frac{1}{2} - 2\left(\frac{1}{y} - \frac{1}{2}\right)^2 \ge c
\end{aligned}$$
(trong đó ta ký hiệu $c = \dfrac{x}{y}$) $\Rightarrow \dfrac{1}{2} \ge c > 0$.

Mặt khác
$$Q = \frac{x^4 + 3x^2 y^2 + 2y^4}{xy^3} = \frac{x^3}{y^3} + 3\frac{x}{y} + 2\frac{y}{x} = c^3 + 3c + \frac{2}{c}$$
và
$$\begin{aligned}
c^3 + 3c + \frac{2}{c} - \frac{1}{8} - \frac{3}{2} - 4 &= \left(c^3 - \frac{1}{2^3}\right) + 3\left(c - \frac{1}{2}\right) - \frac{4\left(c - \frac{1}{2}\right)}{c} \\
&= \left(c - \frac{1}{2}\right)\left(c^2 + \frac{c}{2} + \frac{1}{4} + 3 - \frac{4}{c}\right) \ge 0
\end{aligned}$$
(do $c - \dfrac{1}{2} \le 0, c^2 + \dfrac{c}{2} + \dfrac{1}{4} + 3 - \dfrac{4}{c} \le \dfrac{1}{4} + \dfrac{1}{4} + \dfrac{1}{4} + 3 - 8 < 0$).

Từ đó ta suy ra: $Q \ge \dfrac{1}{8} + \dfrac{3}{2} + 4 = \dfrac{45}{8}$.

$Q = \dfrac{45}{8}$ khi và chỉ khi $\dfrac{1}{y} - \dfrac{1}{2} = 0$ và $c = \dfrac{x}{y} = \dfrac{1}{2} \Leftrightarrow x = 1, y = 2$.

Vậy giá trị nhỏ nhất của $Q$ bằng $\dfrac{45}{8}$.

**Nhận xét.** Đây là bài toán cực trị có nhiều biến đổi đại số đẹp. *Các bạn có lời giải tốt:* Lương Hữu Bách (Sơn La), Lê Tuấn Nghĩa (Hưng Yên), Trần Việt Anh (Hà Nội), Nguyễn Hải Triều (Nghệ An), Trần Minh Hoàng, Trần Diệu Linh (Hà Tĩnh).

*NGUYỄN MINH ĐỨC*

---

## Bài T6/538
*Cho $p$ là số nguyên tố, $p > 3$ và $n = \dfrac{2^{2p} - 1}{3}$. Hãy tìm ước chung lớn nhất của hai số $2^{2^n - 1} - 2$ và $2^n - 1$.*

**Lời giải.** *Nhận xét:* Với $n, x, y$ là các số nguyên dương sao cho $x$ chia hết cho $y$ thì $2^x - 1$ chia hết cho $2^y - 1$.

Thật vậy, do $x$ chia hết cho $y$ nên $x = ky$ ($k \in \mathbb{N}^*$). Ta có:
$$2^x - 1 = 2^{ky} - 1 = (2^y - 1)(2^{y(k-1)} + 2^{y(k-2)} + \dots + 2^y + 1)$$
nên $2^x - 1$ chia hết cho $2^y - 1$ (đpcm).

Từ $n = \dfrac{2^{2p} - 1}{3}$ suy ra:
$$3n = 2^{2p} - 1 \Leftrightarrow 3(n - 1) = (2^p - 2)(2^p + 2) \quad (*).$$
Do $p$ là số nguyên tố lớn hơn $3$ nên $p$ lẻ. Đặt $p = 2k + 1$ ($k \in \mathbb{N}^*, k > 1$) thì $2^p = 2^{2k+1} = 4^k \cdot 2$ chia cho $3$ dư $2$, suy ra $2^p - 2$ chia hết cho $3$ (1).

Theo định lí Fermat nhỏ, ta có $2^p - 2$ chia hết cho $p$ (2). Từ (1), (2) và do $(p, 3) = 1$ suy ra $2^p - 2$ chia hết cho $3p$.

Lại có $2^p + 2$ chia hết cho $2$, nên $(2^p - 2)(2^p + 2)$ chia hết cho $6p$. Kết hợp với $(*)$ suy ra $3(n - 1)$ chia hết cho $6p$, do đó $n - 1$ chia hết cho $2p$. Từ nhận xét trên suy ra $2^{n-1} - 1$ chia hết cho $2^{2p} - 1$. Mà $2^{2p} - 1 = 3n$, nên $2^{n-1} - 1$ chia hết cho $n$.

Lại sử dụng nhận xét trên, ta có $2^{2^{n-1} - 1} - 1$ chia hết cho $2^n - 1$. Ta có:
$$2^{2^n - 1} - 2 = 2(2^{2^n - 2} - 1) = 2\left(2^{2(2^{n-1} - 1)} - 1\right) = 2\left(2^{2^{n-1} - 1} - 1\right)\left(2^{2^{n-1} - 1} + 1\right),$$
mà $2^{2^{n-1} - 1} - 1$ chia hết cho $2^n - 1$ nên $2^{2^n - 1} - 2$ chia hết cho $2^n - 1$.

Vậy ước số chung lớn nhất của hai số $2^{2^n - 1} - 2$ và $2^n - 1$ là $2^n - 1$.

**Nhận xét.** Tuyên dương các bạn có lời giải chặt chẽ: Trần Việt Anh (Hà Nội), Trần Minh Hoàng (Hà Tĩnh), Nguyễn Đức Khải (Nam Định), Phạm Mai Uyên (Tuyên Quang), Nguyễn Thị Thu Phương, Nguyễn Trần Hoàng (Quảng Bình), Phạm Ngọc Long, Trần Thị Thanh Thư (Thừa Thiên Huế).

*PHẠM THỊ BẠCH NGỌC*

---

## Bài T7/538
*Cho tam giác $ABC$ với độ dài các cạnh $BC = a, CA = b, AB = c$. Gọi $S, R$ lần lượt là diện tích và bán kính đường tròn ngoại tiếp tam giác $ABC$. Chứng minh rằng:*
$$a\cos^3 A + b\cos^3 B + c\cos^3 C \ge \frac{S}{2R} \quad (1).$$

**Lời giải.** *(Của Nguyễn Trần Hoàng).* Các bạn có thể tự chứng minh hoặc xem trong [1] các công thức dưới đây:
1) [1], Mục 1.2.9, Chương 1, trang 16: $\sin 2A + \sin 2B + \sin 2C = 4\sin A \sin B \sin C$.
2) [1], Bài 4.2.14, trang 290: $\sin 4A + \sin 4B + \sin 4C = -4\sin 2A \sin 2B \sin 2C$.
3) [1], Bài 4.2.10b, trang 289: $\cos A \cos B \cos C \le \dfrac{1}{8}$ (2).
4) [1], Mục 1.4.2, trang 40: $S = \dfrac{abc}{4R} = 2R^2 \sin A \sin B \sin C$.

*[1] Tạ Duy Phượng, Hoàng Minh Quân, Phương trình bậc ba với các hệ thức hình học và lượng giác trong tam giác, NXB Giáo dục Việt Nam, 2017.*

Ta có:
$$\begin{aligned}
(1) &\Leftrightarrow 2R\sin A \cos^3 A + 2R\sin B \cos^3 B + 2R\sin C \cos^3 C \ge \frac{S}{2R} \\
&\Leftrightarrow \sin 2A \cos^2 A + \sin 2B \cos^2 B + \sin 2C \cos^2 C \ge \frac{abc}{8R^3} \\
&\Leftrightarrow \sin 2A \cos^2 A + \sin 2B \cos^2 B + \sin 2C \cos^2 C \ge \sin A \sin B \sin C \\
&\Leftrightarrow 4\sin 2A \cos^2 A + 4\sin 2B \cos^2 B + 4\sin 2C \cos^2 C \ge \sin 2A + \sin 2B + \sin 2C \quad (1').
\end{aligned}$$
Ta cũng có:
$$4\sin 2A \cos^2 A - \sin 2A = 2\sin 2A(1 + \cos 2A) - \sin 2A = 2\sin 2A \cos 2A + \sin 2A = \sin 4A + \sin 2A.$$
Suy ra:
$$\begin{aligned}
(1') &\Leftrightarrow \sin 4A + \sin 2A + \sin 4B + \sin 2B + \sin 4C + \sin 2C \ge 0 \\
&\Leftrightarrow -4\sin 2A \sin 2B \sin 2C + 4\sin A \sin B \sin C \ge 0 \\
&\Leftrightarrow \sin A \sin B \sin C (1 - 8\cos A \cos B \cos C) \ge 0.
\end{aligned}$$
Theo (2), bất đẳng thức cuối cùng đúng, vậy (1) đúng. Dấu bằng xảy ra khi và chỉ khi $ABC$ là tam giác đều.

**Nhận xét.** Chỉ có 5 bạn gửi bài và đều đúng: Lê Quang Dũng (Bình Phước), Nguyễn Thanh Hậu (Bình Định), Trần Việt Anh (Hà Nội), Trần Minh Hoàng (Hà Tĩnh), Nguyễn Trần Hoàng (Quảng Bình).

*TẠ DUY PHƯỢNG*

---

## Bài T8/538
*Cho đường tròn $(O; R)$ có hai đường kính $AB$ và $CD$ vuông góc với nhau. $E$ là điểm thay đổi trên cung nhỏ $AC$. $BE$ cắt $DC$ tại $N$, $DE$ cắt $AB$ tại $M$. Chứng minh rằng*
$$\frac{1}{MB} + \frac{1}{ND} \ge \frac{\sqrt{2}}{R}.$$

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/542/figures/fig-06-3.svg' | relative_url }}" alt="Hình vẽ giải bài T8/538">
</figure>

Ta có: $\triangle EBM \sim \triangle EDA$ (g.g)
$$\Rightarrow \frac{EB}{MB} = \frac{ED}{DA} \Rightarrow \frac{1}{MB} = \frac{ED}{EB} \cdot \frac{1}{R\sqrt{2}};$$
$\triangle EDN \sim \triangle EBC$ (g.g)
$$\Rightarrow \frac{ED}{ND} = \frac{EB}{BC} \Rightarrow \frac{1}{ND} = \frac{EB}{ED} \cdot \frac{1}{R\sqrt{2}}.$$
Từ đó:
$$\frac{1}{MB} + \frac{1}{ND} = \frac{1}{R\sqrt{2}} \cdot \left(\frac{ED}{EB} + \frac{EB}{ED}\right) \ge \frac{\sqrt{2}}{R}.$$
Đẳng thức xảy ra $\Leftrightarrow EB = ED \Leftrightarrow EA = EC$, nghĩa là lúc đó $E$ là điểm chính giữa của cung nhỏ $AC$.

**Nhận xét.** Bài toán không khó; các bạn có lời giải tốt: Nguyễn Đức Khải (Nam Định), Trần Minh Hoàng (Hà Tĩnh), Nguyễn Trần Hoàng (Quảng Bình), Phạm Ngọc Long, Trần Thị Thanh Thư (Thừa Thiên Huế), Nguyễn Thành Hậu, Nguyễn Hữu Trí (Bình Định), Lê Quang Dũng (Bình Phước), Dương Thạnh Duy (Kiên Giang).

*HỒ QUANG VINH*

---

## Bài T9/538
*Cho bốn số thực dương $a, b, c, d$ và $n$ là số nguyên dương. Chứng minh rằng*
$$\frac{a^n}{\sqrt[n]{b^n + c^n + d^n}} + \frac{b^n}{\sqrt[n]{c^n + d^n + a^n}} + \frac{c^n}{\sqrt[n]{d^n + a^n + b^n}} + \frac{d^n}{\sqrt[n]{a^n + b^n + c^n}} \ge \frac{a^{n-1} + b^{n-1} + c^{n-1} + d^{n-1}}{\sqrt[n]{3}}.$$

**Lời giải.** *(Theo bạn Trần Minh Hoàng, 9E, THCS Nguyễn Trãi, Nghi Xuân, Hà Tĩnh).*

Gọi biểu thức ở vế trái BĐT cần chứng minh là $A$. Vì bất đẳng thức đối xứng, không mất tính tổng quát ta giả sử $a \ge b \ge c \ge d > 0$, khi đó ta dễ thấy:
$$a^n \ge b^n \ge c^n \ge d^n;$$
$$\frac{1}{\sqrt[n]{b^n + c^n + d^n}} \ge \frac{1}{\sqrt[n]{c^n + d^n + a^n}} \ge \frac{1}{\sqrt[n]{d^n + a^n + b^n}} \ge \frac{1}{\sqrt[n]{a^n + b^n + c^n}}.$$
Áp dụng bất đẳng thức Chebyshev cho hai dãy cùng chiều ở trên ta có:
$$A \ge \frac{1}{4}(a^n + b^n + c^n + d^n)\left(\frac{1}{\sqrt[n]{b^n + c^n + d^n}} + \frac{1}{\sqrt[n]{c^n + d^n + a^n}} + \frac{1}{\sqrt[n]{d^n + a^n + b^n}} + \frac{1}{\sqrt[n]{a^n + b^n + c^n}}\right).$$
Theo BĐT Schwarz ta có:
$$A \ge (a^n + b^n + c^n + d^n) \cdot \frac{4}{\sqrt[n]{b^n + c^n + d^n} + \sqrt[n]{c^n + d^n + a^n} + \sqrt[n]{d^n + a^n + b^n} + \sqrt[n]{a^n + b^n + c^n}}.$$
Theo BĐT Hölder ta có:
$$\left(\sqrt[n]{b^n + c^n + d^n} + \sqrt[n]{c^n + d^n + a^n} + \sqrt[n]{d^n + a^n + b^n} + \sqrt[n]{a^n + b^n + c^n}\right)^n \le 4^{n-1} \cdot 3(a^n + b^n + c^n + d^n)$$
$$\Rightarrow \sqrt[n]{b^n + c^n + d^n} + \sqrt[n]{c^n + d^n + a^n} + \sqrt[n]{d^n + a^n + b^n} + \sqrt[n]{a^n + b^n + c^n} \le 4\sqrt[n]{\frac{3}{4}(a^n + b^n + c^n + d^n)}$$
$$\Rightarrow A \ge \sqrt[n]{\frac{4}{3}(a^n + b^n + c^n + d^n)^{n-1}}.$$
Cũng theo BĐT Hölder thì
$$(a^n + b^n + c^n + d^n)^{n-1}(1 + 1 + 1 + 1) \ge (a^{n-1} + b^{n-1} + c^{n-1} + d^{n-1})^n.$$
Do đó: $A \ge \dfrac{a^{n-1} + b^{n-1} + c^{n-1} + d^{n-1}}{\sqrt[n]{3}}$.

Dấu đẳng thức xảy ra khi và chỉ khi $a = b = c = d$. Bài toán được chứng minh.

**Nhận xét.** 1) Bài toán có thể mở rộng hơn cho $n, m \in \mathbb{Z}^+, n \ge m$:
$$\frac{a^n}{\sqrt[m]{b^m + c^m + d^m}} + \frac{b^n}{\sqrt[m]{c^m + d^m + a^m}} + \frac{c^n}{\sqrt[m]{d^m + a^m + b^m}} + \frac{d^n}{\sqrt[m]{a^m + b^m + c^m}} \ge \frac{a^{n-1} + b^{n-1} + c^{n-1} + d^{n-1}}{\sqrt[m]{3}}.$$
2) Ngoài bạn Hoàng, các bạn có lời giải tốt: Nguyễn Trần Hoàng (Quảng Bình), Tiết Trọng Khiêm (Sóc Trăng).

---

## Bài T10/538
*Tìm các số nguyên dương $n$ sao cho $\dfrac{n^{2021n - 2020} - 2021n + 2019}{2021n - 2020}$ là một số nguyên.*

**Lời giải.** *(Của bạn Nguyễn Trần Hoàng, 11 Toán 2, THPT chuyên Võ Nguyên Giáp, Quảng Bình).*

Với $n = 1$ ta thấy thỏa mãn.

Xét $n > 1$. Đặt $a = 2021n - 2020 > 1$. Ta có:
$$\frac{n^{2021n - 2020} - 2021n + 2019}{2021n - 2020} = \frac{n^a - 1}{a} - 1 \in \mathbb{Z} \Rightarrow \frac{n^a - 1}{a} \in \mathbb{Z} \Rightarrow a \mid n^a - 1.$$
Gọi $p$ là ước nguyên tố nhỏ nhất của $a$. Suy ra $n^a \equiv 1 \pmod p$. Gọi $h$ là cấp của $n \pmod p$. Theo tính chất của cấp ta có $h \mid a$. Rõ ràng $(n, p) = 1$. Theo định lý Fermat nhỏ thì $n^{p-1} \equiv 1 \pmod p$. Vậy $h \mid p - 1$.

Nếu $h > 1$: Gọi $q$ là ước nguyên tố của $h$. Khi đó $q \mid h \mid a$. Lại có $q \mid h \mid p - 1 \Rightarrow q \le h \le p - 1 < p$. Điều này trái với giả thiết $p$ là ước nguyên tố nhỏ nhất của $a$. Vậy $h = 1$, tức là $n \equiv 1 \pmod p$.

Vậy $0 \equiv a = 2021n - 2020 \equiv 1 \pmod p$. Vô lý.

Thành thử $n = 1$ là giá trị duy nhất thỏa mãn đầu bài.

**Nhận xét.** Bài này có 6 bạn tham gia giải, trong đó bạn Trần Minh Hoàng (Hà Tĩnh) và Nguyễn Đức Khải (Nam Định) có lời giải tốt.

*ĐẶNG HÙNG THẮNG*

---

## Bài T11/538
*Cho các số thực $x, y$. Tìm giá trị nhỏ nhất của biểu thức:*
$$P = \sin^4 x \left(\sin^4 y + \cos^4 y + \frac{9}{8}\cos^2 x \cdot \sin^2 2y\right) + \cos^4 x \quad (1).$$

**Lời giải.** *(Theo đa số các bạn).* Sử dụng đẳng thức $\sin^4 y + \cos^4 y = 1 - 2\sin^2 y \cos^2 y$ và $\sin^4 x = (1 - \cos^2 x)^2$, ta viết (1) dưới dạng:
$$\begin{aligned}
P &= \sin^4 x\left(1 - 2\sin^2 y \cos^2 y + \frac{9}{8}\cos^2 x \sin^2 2y\right) + \cos^4 x \\
&= (1 - \cos^2 x)^2\left(1 - \frac{1}{2}\sin^2 2y + \frac{9}{8}\cos^2 x \sin^2 2y\right) + \cos^4 x
\end{aligned}$$
hay $P = (1 - v)^2\left(1 - \dfrac{1}{2}u + \dfrac{9}{8}uv\right) + v^2$, trong đó $u = \sin^2 2y$ với $0 \le u \le 1$ và $v = \cos^2 x$ với $0 \le v \le 1$.

Ta có: $P = (1 - v)^2\left[1 - \dfrac{1}{2}u\left(1 - \dfrac{9}{4}v\right)\right] + v^2$ (2).

- Nếu $1 - \dfrac{9}{4}v \ge 0$ hay $0 \le v \le \dfrac{4}{9}$ thì $u\left(1 - \dfrac{9}{4}v\right) \le 1 - \dfrac{9}{4}v$ nên
$$P \ge (1 - v)^2\left[1 - \frac{1}{2}\left(1 - \frac{9}{4}v\right)\right] + v^2 = (1 - v)^2\left(\frac{1}{2} + \frac{9}{8}v\right) + v^2 = \frac{1}{2} + \frac{1}{8}v(3v - 1)^2 \ge \frac{1}{2}.$$
Dấu đẳng thức xảy ra khi $(u, v) = (1, 0)$ hoặc $(u, v) = \left(1, \dfrac{1}{3}\right)$.

- Nếu $1 - \dfrac{9}{4}v \le 0$ hay $\dfrac{4}{9} \le v \le 1$ thì
$$P = (1 - v)^2\left[1 - \frac{1}{2}u\left(1 - \frac{9}{4}v\right)\right] + v^2 \ge (1 - v)^2 + v^2 = \frac{1}{2} + 2\left(v - \frac{1}{2}\right)^2 \ge \frac{1}{2}.$$
Dấu đẳng thức xảy ra khi $(u, v) = \left(0, \dfrac{1}{2}\right)$.

**Kết luận:** Giá trị nhỏ nhất của biểu thức $P$ xác định theo (1) bằng $\dfrac{1}{2}$ khi:
- hoặc $(u, v) = (1, 0)$, tức là $\begin{cases} y = \dfrac{\pi}{4} + \dfrac{k\pi}{2}, \, k \in \mathbb{Z} \\ x = \dfrac{\pi}{2} + n\pi, \, n \in \mathbb{Z} \end{cases}$
- hoặc $(u, v) = \left(1, \dfrac{1}{3}\right)$, tức là $\begin{cases} y = \dfrac{\pi}{4} + \dfrac{k\pi}{2}, \, k \in \mathbb{Z} \\ x = \pm \dfrac{\alpha}{2} + n\pi, \, n \in \mathbb{Z} \end{cases}$ với $\cos\alpha = -\dfrac{1}{3}$,
- hoặc $(u, v) = \left(0, \dfrac{1}{2}\right)$, tức là $\begin{cases} y = \dfrac{k\pi}{2}, \, k \in \mathbb{Z} \\ x = \dfrac{\pi}{4} + \dfrac{n\pi}{2}, \, n \in \mathbb{Z}. \end{cases}$

**Nhận xét.** Đây là dạng toán cơ bản về cực trị hàm số lượng giác. *Các bạn có lời giải đúng:* Nguyễn Thanh Hậu (Bình Định), Đào Quang Anh, Hoàng Quốc Việt (Hà Nội), Trần Minh Hoàng (Hà Tĩnh), Phạm Ngọc Long, Trần Thị Thanh Thư (Thừa Thiên Huế), Nguyễn Trần Hoàng (Quảng Bình).

*NGUYỄN VĂN MẬU*

---

## Bài T12/538
*Cho tam giác $ABC$, $(O)$ là đường tròn ngoại tiếp. Điểm $P$ thay đổi trên $(O)$. $Q$ là điểm đối xứng của $P$ qua $BC$. $E, F$ theo thứ tự là giao điểm của $BQ, CQ$ và $AC, AB$. Chứng minh rằng tâm đường tròn Euler của tam giác $AEF$ chạy trên một đường thẳng cố định.*

**Lời giải.** Ta cần có hai bổ đề.

**Bổ đề 1.** *Cho tam giác $ABC$, $(O)$ là đường tròn ngoại tiếp. $M$ là trung điểm của $BC$. $L$ là giao điểm thứ hai của $AM$ và $(O)$. $K$ là điểm đối xứng của $L$ qua $M$. Điểm $P$ thuộc $(O)$. $Q$ là điểm đối xứng của $P$ qua $BC$. $E, F$ theo thứ tự là giao điểm của $BQ, CQ$ và $AC, AB$. Khi đó $A, K, E, F$ cùng thuộc một đường tròn.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/542/figures/fig-06-4.svg' | relative_url }}" alt="Hình vẽ Bổ đề 1 bài T12/538">
</figure>

*Chứng minh.* Dễ thấy
$$(QE, QF) \equiv (QB, QC) \equiv (PC, PB) \equiv (AC, AB) \equiv (AE, AF) \pmod\pi.$$
Do đó $A, Q, E, F$ cùng thuộc một đường tròn (1).

Dễ thấy $(QB, QC) \equiv (PC, PB) \equiv (LC, LB) \equiv (KB, KC) \pmod\pi$.

Do đó $B, C, Q, K$ cùng thuộc một đường tròn. Từ đó, chú ý rằng $BKCL$ là hình bình hành, suy ra
$$(KQ, KA) \equiv (KQ, KB) + (CL, AL) \equiv (CQ, CB) + (CB, AB) \equiv (CQ, AB) \equiv (FQ, FA) \pmod\pi.$$
Do đó $A, K, Q, F$ cùng thuộc một đường tròn (2).

Từ (1) và (2) suy ra $A, K, E, F$ cùng thuộc một đường tròn.

**Bổ đề 2.** *Cho tam giác $ABC$, $O, N$ theo thứ tự là tâm đường tròn ngoại tiếp và tâm đường tròn Euler. $O'$ là điểm đối xứng của $O$ qua $BC$. Khi đó $N$ là trung điểm của $AO'$.*

Phép chứng minh bổ đề 2 rất đơn giản, không trình bày ở đây. Trở lại giải bài toán trên.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/542/figures/fig-06-5.svg' | relative_url }}" alt="Hình vẽ chứng minh bài T12/538">
</figure>

Gọi $N$ là tâm đường tròn Euler của tam giác $AEF$; $M$ là trung điểm của $BC$; $L$ là giao điểm thứ hai của $AM$ và $(O)$; $K$ là điểm đối xứng của $L$ qua $M$; $S$ là tâm đường tròn $(AEF)$; $T$ là điểm đối xứng của $S$ qua $EF$, $d$ là trung trực của $AK$.

Theo bổ đề 1, $K$ thuộc đường tròn $(AEF)$. Do đó $S$ thuộc $d$.

Dễ thấy $(\overrightarrow{SE}, \overrightarrow{SF}) \equiv 2(AE, AF) \equiv 2(AC, AB) \equiv (\overrightarrow{OC}, \overrightarrow{OB}) \pmod{2\pi}$.

Kết hợp với $\dfrac{SE}{SF} = 1$, suy ra các tam giác $SEF$ luôn đồng dạng cùng hướng với chính nó (1).

Dễ thấy:
$$(EK, EF) \equiv (AK, AF) \equiv (AM, AB) \pmod\pi; \quad (FK, FE) \equiv (AK, AE) \equiv (AM, AC) \pmod\pi.$$
Do đó tam giác $KEF$ luôn đồng dạng cùng hướng với chính nó (2).

Từ (1) và (2), chú ý rằng $T$ là điểm đối xứng của $S$ qua $EF$, suy ra tam giác $KST$ luôn đồng dạng cùng hướng với chính nó.

Do đó $(\overrightarrow{KS}, \overrightarrow{KT}) \equiv \alpha \pmod{2\pi}$ và $\dfrac{KT}{KS} = k$, trong đó $\alpha$ và $k$ là những số thực không đổi khi $P$ thay đổi trên $(O)$. Theo bổ đề 2, $N$ là ảnh của $T$ qua phép vị tự $V_A^{1/2}$. Vậy
$$N = V_A^{1/2}(T) = V_A^{1/2}\big(V_K^k \circ Q_K^\alpha(S)\big) \in V_A^{1/2}\big(V_K^k \circ Q_K^\alpha(d)\big) = d'.$$
Tóm lại $N$ luôn thuộc đường thẳng cố định $d'$.

**Nhận xét.** Bài toán khá khó, chỉ có bốn bạn tham gia giải: Trần Minh Hoàng (Hà Tĩnh), Nguyễn Thị Thu Phương, Nguyễn Trần Hoàng (Quảng Bình), Phạm Nguyên Khang (Sóc Trăng).

*NGUYỄN MINH HÀ*

---

## Bài L1/538
*Hai điểm $A, B$ nằm trên cùng đường thẳng đi qua một nguồn âm và ở cùng phía so với nguồn âm. Biết mức cường độ âm tại $A$ và tại trung điểm của $AB$ lần lượt là $60\text{ dB}$ và $55\text{ dB}$. Mức cường độ âm tại $B$ là bao nhiêu?*

**Lời giải.** Ta có:
$$\begin{cases}
I_A = \dfrac{P}{4\pi R_A^2} \Leftrightarrow R_A = \sqrt{\dfrac{P}{4\pi}}\dfrac{1}{\sqrt{I_A}} = \dfrac{\alpha}{\sqrt{I_A}} \\
I_B = \dfrac{P}{4\pi R_B^2} \Leftrightarrow R_B = \sqrt{\dfrac{P}{4\pi}}\dfrac{1}{\sqrt{I_B}} = \dfrac{\alpha}{\sqrt{I_B}} \\
I_C = \dfrac{P}{4\pi R_C^2} \Leftrightarrow R_C = \sqrt{\dfrac{P}{4\pi}}\dfrac{1}{\sqrt{I_C}} = \dfrac{\alpha}{\sqrt{I_C}} \\
R_C = \dfrac{R_A + R_B}{2} \Leftrightarrow 2R_C = R_A + R_B
\end{cases} \Leftrightarrow \frac{2}{\sqrt{I_C}} = \frac{1}{\sqrt{I_A}} + \frac{1}{\sqrt{I_B}} \Leftrightarrow \frac{1}{\sqrt{I_B}} = \frac{2}{\sqrt{I_C}} - \frac{1}{\sqrt{I_A}};$$
$$L_A = 10\lg\frac{I_A}{I_0} = 60 \Leftrightarrow I_A = 10^{-12} \cdot 10^6 = 10^{-6}\text{ W/m}^2;$$
$$L_C = 10\lg\frac{I_C}{I_0} = 55 \Leftrightarrow I_C = 10^{-12} \cdot 10^{5{,}5} = 10^{-6{,}5}\text{ W/m}^2;$$
$$\frac{1}{\sqrt{I_B}} = \frac{2}{\sqrt{I_C}} - \frac{1}{\sqrt{I_A}} = \frac{2}{\sqrt{10^{-6{,}5}}} - \frac{1}{\sqrt{10^{-6}}} \Leftrightarrow I_B = 1{,}53 \cdot 10^{-7}\text{ W/m}^2.$$
Vậy mức cường độ âm tại $B$ là:
$$L_B = 10\lg\frac{I_B}{I_0} = 10\lg\frac{1{,}53 \cdot 10^{-7}}{10^{-12}} \approx 51{,}9\text{ dB}.$$

**Nhận xét.** Rất tiếc đã không có bạn nào có câu trả lời đúng cho đề ra kì này.

*ĐINH THỊ THÁI QUỲNH*

---

## Bài L2/538
*Một đoạn mạch gồm ba phần tử $R, L, C$ mắc nối tiếp. Biết cường độ dòng điện qua đoạn mạch có biểu thức $i = 2\cos\left(100\pi t + \dfrac{\pi}{6}\right)$ (A). Tính từ thời điểm dòng điện qua mạch triệt tiêu, sau khoảng thời gian $\dfrac{1}{4}$ chu kì thì điện lượng chuyển qua tiết diện thẳng của đoạn mạch là bao nhiêu?*

**Lời giải.** Gọi $t_1$ là thời điểm cường độ dòng điện qua mạch triệt tiêu ta có:
$$0 = I_0\cos\left(100\pi t_1 + \frac{\pi}{6}\right) \text{ (A)} \Rightarrow 100\pi t_1 + \frac{\pi}{6} = \frac{\pi}{2} \Rightarrow t_1 = \frac{1}{300}\text{ s}.$$
Thời điểm $t_2$ sau $t_1$ là:
$$t_2 = t_1 + \frac{1}{4}T = \frac{1}{300} + \frac{1}{4}\frac{2\pi}{100\pi} = \frac{1}{120}\text{ s}.$$
Điện lượng chuyển qua tiết diện thẳng của đoạn mạch từ thời điểm $t_1$ đến $t_2$ là:
$$\begin{aligned}
\Delta q &= \left|\int_{t_1}^{t_2} i\,dt\right| = \left|\int_{t_1}^{t_2} I_0\cos\left(100\pi t + \frac{\pi}{6}\right)dt\right| \\
&= \left|\left.I_0\frac{1}{100\pi}\sin\left(100\pi t + \frac{\pi}{6}\right)\right|_{t_1}^{t_2}\right| \\
&= \frac{I_0}{100\pi}\left|\sin\left(100\pi\frac{1}{120} + \frac{\pi}{6}\right) - \sin\left(100\pi\frac{1}{300} + \frac{\pi}{6}\right)\right| \\
&= \frac{I_0}{100\pi}\left|\sin\pi - \sin\frac{\pi}{2}\right| = \frac{I_0}{100\pi} = \frac{2}{100\pi} = \frac{0{,}02}{\pi}\text{ (C)}.
\end{aligned}$$
Vậy điện lượng chuyển qua tiết diện thẳng của đoạn mạch sau khoảng thời gian $\dfrac{1}{4}$ chu kì là $\Delta q = \dfrac{0{,}02}{\pi}$ (C).

**Nhận xét.** Rất tiếc đã không có bạn nào có lời giải đúng cho bài này.

*NGUYỄN XUÂN QUANG*
