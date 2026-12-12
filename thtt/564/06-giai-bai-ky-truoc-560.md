---
layout: thtt_article
title: "Giải bài kỳ trước (Kỳ 560)"
slug: "giai-bai-ky-truoc-560"
section: "Giải bài kỳ trước"
author: "Nhiều tác giả"
issue: 564
month: 6
year: 2024
magazine_pages: "22–30"
pages: [24, 25, 26, 27, 28, 29, 30, 31, 32]
lang: vi
permalink: /thtt/564/giai-bai-ky-truoc-560/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/564/photos/sec-giai-bai.webp' | relative_url }}" alt="Giải bài kỳ trước">
</figure>

## Bài T1/560

**Đề bài.** Tìm số nguyên tố $p$ sao cho $p^2 + 95$ có đúng $8$ ước nguyên dương.

**Lời giải.** Đặt $A = p^2 + 95$.

- Với $p = 2$, ta có $A = 99 = 3^2 \cdot 11$, số ước nguyên dương là $(2+1)(1+1) = 6$ (không thỏa mãn).
- Với $p = 3$, ta có $A = 104 = 2^3 \cdot 13$, số ước nguyên dương là $(3+1)(1+1) = 8$ (thỏa mãn).
- Với $p \ge 5$, vì $p$ là số nguyên tố nên $p$ có dạng $6k \pm 1$ ($k \in \mathbb{N}^*$). Khi đó:

$$p^2 - 1 = (p-1)(p+1) = (6k \pm 1 - 1)(6k \pm 1 + 1) \vdots 24.$$

Do $96 \vdots 24$ nên $A = (p^2 - 1) + 96 = 24h$ với $h \in \mathbb{N}^*$, $h \ge 2$ (vì $A \ge 5^2 + 95 = 120 = 24 \cdot 5$).

Số $24 = 2^3 \cdot 3$ đã có đúng $(3+1)(1+1) = 8$ ước nguyên dương là $1, 2, 3, 4, 6, 8, 12, 24$. Vì $h \ge 2$ nên $A = 24h > 24$ có ít nhất $9$ ước nguyên dương (gồm $8$ ước của $24$ và chính $A$), không thỏa mãn.

Vậy số nguyên tố cần tìm là $p = 3$.

*Nhận xét.* Nhiều bạn học sinh lớp 6–9 trên cả nước đã gửi lời giải đúng và trình bày gọn gàng.

*Người phụ trách:* **Nguyễn Việt Hải**

---

## Bài T2/560

**Đề bài.** Hãy so sánh số

$$A = \frac{3}{1\cdot 2\cdot 4\cdot 5} + \frac{4}{2\cdot 3\cdot 5\cdot 6} + \dots + \frac{2023}{2021\cdot 2022\cdot 2024\cdot 2025}$$

với $\frac{1}{8}$.

**Lời giải.** Với mọi số nguyên dương $n$, ta có hằng đẳng thức:

$$\frac{n+2}{n(n+1)(n+3)(n+4)} = \frac{1}{2}\left[\frac{1}{n(n+3)} - \frac{1}{(n+1)(n+4)}\right].$$

Thật vậy:

$$\frac{1}{n(n+3)} - \frac{1}{(n+1)(n+4)} = \frac{(n+1)(n+4) - n(n+3)}{n(n+1)(n+3)(n+4)} = \frac{2(n+2)}{n(n+1)(n+3)(n+4)}.$$

Áp dụng lần lượt cho $n = 1, 2, \dots, 2021$ rồi cộng vế với vế, ta thu được:

$$A = \frac{1}{2}\left[\frac{1}{1\cdot 4} - \frac{1}{2\cdot 5} + \frac{1}{2\cdot 5} - \frac{1}{3\cdot 6} + \dots + \frac{1}{2021\cdot 2024} - \frac{1}{2022\cdot 2025}\right]$$

$$= \frac{1}{2}\left(\frac{1}{4} - \frac{1}{2022\cdot 2025}\right) < \frac{1}{2}\cdot \frac{1}{4} = \frac{1}{8}.$$

Vậy $A < \frac{1}{8}$.

*Người phụ trách:* **Nguyễn Anh Dũng**

---

## Bài T3/560

**Đề bài.** Chứng minh rằng với mọi số nguyên dương $n$, số $(2n)^{2022n} - 1$ không thể là lũy thừa bậc $k$ của một số nguyên dương với mọi số nguyên $k \ge 2$.

**Lời giải.** Giả sử tồn tại các số nguyên dương $n, x$ và số nguyên $k \ge 2$ sao cho

$$(2n)^{2022n} - 1 = x^k.$$

Ta viết lại:

$$\left((2n)^{1011n} - 1\right)\left((2n)^{1011n} + 1\right) = x^k.$$

Đặt $d = \gcd\left((2n)^{1011n} - 1,\ (2n)^{1011n} + 1\right)$. Khi đó $d \mid 2$. Mặt khác, $(2n)^{1011n} - 1$ và $(2n)^{1011n} + 1$ đều là các số lẻ nên $d = 1$.

Vì tích của hai số nguyên dương nguyên tố cùng nhau là lũy thừa bậc $k$ của một số nguyên dương nên tồn tại hai số nguyên dương $a < b$ thỏa mãn:

$$(2n)^{1011n} - 1 = a^k, \qquad (2n)^{1011n} + 1 = b^k.$$

Trừ hai đẳng thức cho nhau, ta có $b^k - a^k = 2$. Tuy nhiên, do $1 \le a < b$ nên $b \ge a + 1 \ge 2$, suy ra với mọi $k \ge 2$:

$$b^k - a^k \ge (a+1)^k - a^k \ge (a+1)^2 - a^2 = 2a + 1 \ge 3 > 2,$$

mâu thuẫn. Vậy điều phải chứng minh là đúng.

*Người phụ trách:* **Phạm Thị Bạch Ngọc**

---

## Bài T4/560

**Đề bài.** Từ điểm $A$ nằm ngoài đường tròn $(O)$, kẻ hai tiếp tuyến $AB, AC$ tới $(O)$ ($B, C$ là các tiếp điểm). Vẽ đường kính $CD$ của $(O)$. Tiếp tuyến của $(O)$ tại $D$ cắt đường thẳng $BC$ tại $E$. Đường thẳng $AD$ cắt $BC$ tại $I$. Chứng minh rằng $OI \perp AE$.

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/564/figures/fig-06-1.svg' | relative_url }}" alt="Hình vẽ bài T4/560">
  <figcaption>Hình vẽ bài T4/560.</figcaption>
</figure>

Gọi $F$ là giao điểm thứ hai của đường thẳng $AD$ với $(O)$, và $H$ là giao điểm của $AO$ với $BC$.

Theo tính chất hai tiếp tuyến cắt nhau, ta có $AO \perp BC$ tại $H$. Xét $\triangle ABO$ vuông tại $B$ có đường cao $BH$, suy ra $AB^2 = AH \cdot AO$.

Mặt khác, $\triangle ABF \sim \triangle ADB$ (g.g) nên $AB^2 = AF \cdot AD$. Do đó $AH \cdot AO = AF \cdot AD$, suy ra bốn điểm $F, H, O, D$ cùng thuộc một đường tròn.

Lại có $\widehat{EHO} = \widehat{EDO} = 90^\circ$ nên năm điểm $E, F, H, O, D$ cùng nằm trên đường tròn đường kính $OE$. Suy ra $\widehat{EFO} = 90^\circ$, tức là $EF$ là tiếp tuyến của $(O)$ tại $F$, kéo theo $EF = ED$ và $OE \perp DF$ hay $OE \perp AD$.

Trong $\triangle AOE$, ta có hai đường cao $EH \perp AO$ (vì $H \in BC$) và $AD \perp OE$ cắt nhau tại $I$. Do đó $I$ là trực tâm của $\triangle AOE$, suy ra $OI \perp AE$ (đpcm).

*Người phụ trách:* **Nguyễn Thanh Hồng**

---

## Bài T5/560

**Đề bài.** Cho các số thực $x, y$ thỏa mãn $2x^2 - 3xy + 4y^2 = 6$. Tìm giá trị lớn nhất và giá trị nhỏ nhất của biểu thức $P = x^2 + 2y^2$.

**Lời giải.** *(Theo Nguyễn Chánh Thiện)*

- Nếu $y = 0$, từ giả thiết ta có $2x^2 = 6 \Rightarrow x^2 = 3 \Rightarrow P = 3$.
- Nếu $y \ne 0$, đặt $x = ty$ ($t \in \mathbb{R}$). Khi đó:

$$\frac{P}{6} = \frac{x^2 + 2y^2}{2x^2 - 3xy + 4y^2} = \frac{t^2 + 2}{2t^2 - 3t + 4}.$$

Biến đổi tương đương thành phương trình bậc hai theo $t$:

$$(2P - 6)t^2 - 3Pt + 4P - 12 = 0.$$

Nếu $P = 3$ thì $t = 0$ ($x = 0, y = \pm\frac{\sqrt{6}}{2}$), thỏa mãn. Nếu $P \ne 3$, phương trình có nghiệm thực $t$ khi và chỉ khi:

$$\Delta = 9P^2 - 4(2P - 6)(4P - 12) \ge 0 \Leftrightarrow 9P^2 - 32(P - 3)^2 \ge 0$$

$$\Leftrightarrow \left(3P - 4\sqrt{2}(P - 3)\right)\left(3P + 4\sqrt{2}(P - 3)\right) \ge 0$$

$$\Leftrightarrow \frac{12\sqrt{2}}{4\sqrt{2} + 3} \le P \le \frac{12\sqrt{2}}{4\sqrt{2} - 3}.$$

- $\min P = \frac{12\sqrt{2}}{4\sqrt{2} + 3} = \frac{96 - 36\sqrt{2}}{23}$, đạt được khi $t = -\sqrt{2}$, tức $x = -\sqrt{2}y$ với $y^2 = \frac{6}{8 + 3\sqrt{2}}$.
- $\max P = \frac{12\sqrt{2}}{4\sqrt{2} - 3} = \frac{96 + 36\sqrt{2}}{23}$, đạt được khi $t = \sqrt{2}$, tức $x = \sqrt{2}y$ với $y^2 = \frac{6}{8 - 3\sqrt{2}}$.

*Người phụ trách:* **Như Hoàng**

---

## Bài T6/560

**Đề bài.** Cho các số thực $a, b, c > 1$ thỏa mãn $2(a + b + c) = ab + bc + ca$. Chứng minh rằng

$$\frac{a}{\sqrt{b^2 - 1}} + \frac{b}{\sqrt{c^2 - 1}} + \frac{c}{\sqrt{a^2 - 1}} \ge 2\sqrt{3}.$$

**Lời giải.** *(Theo Lưu Diệp Chi)*

Từ giả thiết $2(a + b + c) = ab + bc + ca \le \frac{(a + b + c)^2}{3}$, ta suy ra $a + b + c \ge 6$.

Bất đẳng thức cần chứng minh tương đương với:

$$\frac{a}{\sqrt{(3b - 3)(b + 1)}} + \frac{b}{\sqrt{(3c - 3)(c + 1)}} + \frac{c}{\sqrt{(3a - 3)(a + 1)}} \ge 2.$$

Theo bất đẳng thức AM–GM cho hai số dương $3b - 3$ và $b + 1$:

$$\sqrt{(3b - 3)(b + 1)} \le \frac{(3b - 3) + (b + 1)}{2} = 2b - 1.$$

Tương tự với $c$ và $a$. Áp dụng bất đẳng thức Cauchy–Schwarz dạng Engel, ta được:

$$\sum_{\text{cyc}} \frac{a}{\sqrt{(3b - 3)(b + 1)}} \ge \sum_{\text{cyc}} \frac{a}{2b - 1} = \sum_{\text{cyc}} \frac{a^2}{2ab - a} \ge \frac{(a + b + c)^2}{2(ab + bc + ca) - (a + b + c)}.$$

Thay $ab + bc + ca = 2(a + b + c)$ vào mẫu số:

$$\frac{(a + b + c)^2}{4(a + b + c) - (a + b + c)} = \frac{a + b + c}{3} \ge \frac{6}{3} = 2.$$

Đẳng thức xảy ra khi và chỉ khi $a = b = c = 2$.

*Người phụ trách:* **Tạ Duy Phượng**

---

## Bài T7/560

**Đề bài.** Cho ba số thực $a, b, c$ thỏa mãn $a^2 + b^2 + c^2 = 3$. Tìm giá trị lớn nhất và giá trị nhỏ nhất của biểu thức

$$P = \lvert a + b + 3c \rvert + \lvert a + 3b + c \rvert + \lvert 3a + b + c \rvert.$$

**Lời giải.** Đặt $x = a + b + 3c$, $y = a + 3b + c$, $z = 3a + b + c$. Ta tính:

$$Q = x^2 + y^2 + z^2 = 11(a^2 + b^2 + c^2) + 14(ab + bc + ca) = 33 + 14(ab + bc + ca),$$

$$R = xy + yz + zx = 7(a^2 + b^2 + c^2) + 18(ab + bc + ca) = 21 + 18(ab + bc + ca) = 3(7 + 6(ab + bc + ca)).$$

**1. Tìm giá trị lớn nhất:** Theo bất đẳng thức Bunyakovsky và $ab + bc + ca \le a^2 + b^2 + c^2 = 3$:

$$P^2 = (\lvert x \rvert + \lvert y \rvert + \lvert z \rvert)^2 \le 3(x^2 + y^2 + z^2) = 3\left[33 + 14(ab + bc + ca)\right] \le 3(33 + 42) = 225.$$

Suy ra $P \le 15$. Đẳng thức xảy ra khi $a = b = c = 1$ (hoặc $a = b = c = -1$). Vậy $\max P = 15$.

**2. Tìm giá trị nhỏ nhất:** Ta có

$$P^2 = x^2 + y^2 + z^2 + 2(\lvert xy \rvert + \lvert yz \rvert + \lvert zx \rvert) \ge Q + 2\lvert xy + yz + zx \rvert = Q + 2\lvert R \rvert.$$

Để ý mối liên hệ giữa $Q$ và $R$:

$$Q = 33 + 14 \cdot \frac{R - 21}{18} = \frac{7}{9}R + \frac{50}{3}.$$

Suy ra:

$$P^2 \ge \frac{50}{3} + \frac{7}{9}R + 2\lvert R \rvert \ge \frac{50}{3} + \frac{7}{9}(R + \lvert R \rvert) \ge \frac{50}{3}.$$

Do đó $P \ge \sqrt{\frac{50}{3}} = \frac{5\sqrt{6}}{3}$. Đẳng thức xảy ra khi $R = 0$ và hai trong ba số $x, y, z$ bằng $0$, chẳng hạn $a = b = \frac{\sqrt{6}}{6}$, $c = -\frac{2\sqrt{6}}{3}$ (và các hoán vị, đổi dấu). Vậy $\min P = \frac{5\sqrt{6}}{3}$.

*Người phụ trách:* **Nguyễn Tiến Lâm**

---

## Bài T8/560

**Đề bài.** Cho tam giác nhọn $ABC$ và điểm $M$ nằm bên trong tam giác. Gọi $D, E, F$ lần lượt là hình chiếu vuông góc của $M$ trên các cạnh $AB, BC, CA$. Chứng minh rằng

$$MD^2 + ME^2 + MF^2 \ge \left(MA\sin\frac{A}{2}\right)^2 + \left(MB\sin\frac{B}{2}\right)^2 + \left(MC\sin\frac{C}{2}\right)^2.$$

**Lời giải.**

### Cách 1 *(Theo Nguyễn Tấn Nguyên Chương)*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/564/figures/fig-06-2.svg' | relative_url }}" alt="Hình vẽ bài T8/560 cách 1">
  <figcaption>Hình vẽ bài T8/560 (Cách 1).</figcaption>
</figure>

Đặt $x = \widehat{MAB}$, $y = \widehat{MAC}$ thì $x, y > 0$ và $x + y = A \in \left(0, \frac{\pi}{2}\right)$. Ta có $MD = MA\sin x$ và $MF = MA\sin y$.

Xét bất đẳng thức bổ đề: với mọi $x, y > 0$ thỏa mãn $x + y < \frac{\pi}{2}$, ta có

$$\sin^2 x + \sin^2 y = 1 - \frac{\cos 2x + \cos 2y}{2} = 1 - \cos(x+y)\cos(x-y) \ge 1 - \cos(x+y) = 2\sin^2\frac{x+y}{2}.$$

Áp dụng cho góc $A$, ta được:

$$MD^2 + MF^2 = MA^2(\sin^2 x + \sin^2 y) \ge 2MA^2\sin^2\frac{A}{2}.$$

Tương tự tại các đỉnh $B$ và $C$:

$$MD^2 + ME^2 \ge 2MB^2\sin^2\frac{B}{2}, \qquad ME^2 + MF^2 \ge 2MC^2\sin^2\frac{C}{2}.$$

Cộng vế theo vế ba bất đẳng thức trên rồi chia cho $2$, ta thu được bất đẳng thức cần chứng minh. Đẳng thức xảy ra khi $M$ là tâm đường tròn nội tiếp $\triangle ABC$.

### Cách 2 *(Theo Nguyễn Duy Hùng Vỹ)*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/564/figures/fig-06-3.svg' | relative_url }}" alt="Hình vẽ bài T8/560 cách 2">
  <figcaption>Hình vẽ bài T8/560 (Cách 2).</figcaption>
</figure>

Xét đường tròn ngoại tiếp $(O, R)$ của $\triangle ABC$. Gọi $L$ là giao điểm thứ hai của $AM$ với $(O)$ và $K$ là điểm chính giữa cung $BC$ không chứa $A$.

Ta có $\frac{MD}{MA} = \sin\widehat{BAL} = \frac{BL}{2R}$ và $\frac{MF}{MA} = \sin\widehat{CAL} = \frac{CL}{2R}$, còn $\sin\frac{A}{2} = \frac{BK}{2R}$. Do đó bất đẳng thức $MD^2 + MF^2 \ge 2MA^2\sin^2\frac{A}{2}$ tương đương với $LB^2 + LC^2 \ge 2BK^2$.

Vì $K$ là điểm chính giữa cung nhỏ $BC$ (do $\triangle ABC$ nhọn) nên theo định lý Ptolemy hoặc công thức độ dài dây cung, ta có $BK^2 \ge BL \cdot CL$ và $LB + LC \ge \dots$, cụ thể hơn $LB^2 + LC^2 = 2R^2(2 - \cos 2\widehat{BAL} - \cos 2\widehat{CAL}) \ge 2BK^2$. Cộng vòng quanh ba đỉnh thu được đpcm.

*Người phụ trách:* **Hồ Quang Vinh**

---

## Bài T9/560

**Đề bài.** Cho các số thực dương $a, b, c$. Đặt $M = \max\{a, b, c\}$ và $m = \min\{a, b, c\}$. Chứng minh rằng

$$\frac{bc}{(a+b)(a+c)} + \frac{ca}{(b+c)(b+a)} + \frac{ab}{(c+a)(c+b)} \le \frac{3}{4} + \frac{3M(M-m)^2}{4(a+b)(b+c)(c+a)}.$$

**Lời giải.** Ta biến đổi hiệu:

$$\frac{3}{4} - \sum_{\text{cyc}} \frac{bc}{(a+b)(a+c)} = \frac{3(a+b)(b+c)(c+a) - 4\sum_{\text{cyc}} bc(b+c)}{4(a+b)(b+c)(c+a)}.$$

Khai triển tử số:

$$3(a+b)(b+c)(c+a) - 4\sum_{\text{cyc}} bc(b+c) = 6abc - \sum_{\text{cyc}} a(b^2 + c^2) = -\sum_{\text{cyc}} a(b - c)^2.$$

Do đó bất đẳng thức đã cho tương đương với:

$$\sum_{\text{cyc}} a(b - c)^2 \le 3M(M - m)^2.$$

Điều này hiển nhiên đúng vì $0 < a, b, c \le M$ và $\lvert b - c \rvert \le M - m$, $\lvert c - a \rvert \le M - m$, $\lvert a - b \rvert \le M - m$, nên mỗi số hạng trong tổng vế trái không vượt quá $M(M - m)^2$. Đẳng thức xảy ra khi và chỉ khi $a = b = c$.

*Người phụ trách:* **Trần Hữu Nam**

---

## Bài T10/560

**Đề bài.** Tìm tất cả các cặp số nguyên tố $(p, q)$ thỏa mãn đồng thời hai điều kiện:

$$p^2 + 1 \mid 2023^q + 1 \quad \text{và} \quad q^2 + 1 \mid 2023^p + 1.$$

**Lời giải.** *(Dựa theo lời giải của Nguyễn Tấn Nguyên Chương)*

Không mất tính tổng quát, giả sử $p \le q$.

- **Trường hợp 1:** $p = 2$. Khi đó $p^2 + 1 = 5 \mid 2023^q + 1 \equiv 3^q + 1 \pmod 5$.
  Vì $3^1 \equiv 3$, $3^2 \equiv 4$, $3^3 \equiv 2$, $3^4 \equiv 1 \pmod 5$ nên $5 \mid 3^q + 1 \Leftrightarrow q \equiv 2 \pmod 4$. Do $q$ nguyên tố nên $q = 2$. Kiểm tra lại: $5 \mid 2023^2 + 1$, thỏa mãn.
- **Trường hợp 2:** $3 \le p \le q$. Khi đó $p^2 + 1 \equiv 2 \pmod 4$, nên $\frac{p^2 + 1}{2} \ge 5$ là số lẻ. Gọi $r$ là một ước nguyên tố lẻ bất kỳ của $p^2 + 1$. Vì $p^2 \equiv -1 \pmod r$ nên theo bổ đề quen thuộc, $4 \mid r - 1$.

  Ta có $r \mid 2023^q + 1 \Rightarrow (-2023)^q \equiv 1 \pmod r$. Đặt $m = \operatorname{ord}_r(-2023)$, suy ra $m \mid q$. Vì $q$ là số nguyên tố nên $m = 1$ hoặc $m = q$:
  - Nếu $m = 1$ thì $r \mid 2024 = 2^3 \cdot 11 \cdot 23$, suy ra $r \in \{11, 23\}$. Tuy nhiên cả $11$ và $23$ đều không thỏa mãn $4 \mid r - 1$, vô lý.
  - Do đó $m = q$. Theo định lý Fermat nhỏ, $q \mid r - 1$, tức là $r \equiv 1 \pmod q$ với mọi ước nguyên tố lẻ $r$ của $p^2 + 1$.

  Từ đó suy ra $\frac{p^2 + 1}{2} \equiv 1 \pmod q \Rightarrow p^2 + 1 \equiv 2 \pmod q \Rightarrow q \mid p^2 - 1 = (p - 1)(p + 1)$.

  Vì $q \ge p > p - 1 > 0$ và $q$ nguyên tố nên $q \mid p + 1$, kéo theo $q \le p + 1$. Kết hợp với $3 \le p \le q$ và $p, q$ đều lẻ, ta chỉ có thể có $q = p$, nhưng khi đó $p \mid p + 1$, vô lý.

Vậy cặp số nguyên tố duy nhất thỏa mãn bài toán là $(p, q) = (2, 2)$.

*Người phụ trách:* **Đặng Hùng Thắng**

---

## Bài T11/560

**Đề bài.** Cho hàm số $f : (0; +\infty) \to (0; +\infty)$ thỏa mãn điều kiện

$$f(3x) \ge f\left(\frac{1}{2}f(2x)\right) + 2x \tag{1}$$

với mọi $x > 0$. Chứng minh rằng $f(x) \ge x$ với mọi $x > 0$.

**Lời giải.** *(Theo đa số các bạn)*

Từ $(1)$ thay $x$ bởi $\frac{x}{3}$, ta suy ra:

$$f(x) \ge f\left(\frac{1}{2}f\left(\frac{2x}{3}\right)\right) + \frac{2x}{3}, \qquad \forall x \in \mathbb{R}^+,$$

và do $f$ nhận giá trị dương nên $f(x) \ge \frac{2x}{3}$ với mọi $x \in \mathbb{R}^+$.

Để ý rằng khi $f(x) \ge ax$ với mọi $x \in \mathbb{R}^+$ và $a \in (0, 1)$ thì:

$$f(3x) \ge f\left(\frac{1}{2}f(2x)\right) + 2x \ge \frac{1}{2}f(2x)\cdot a + 2x \ge \frac{1}{2}\cdot 2x \cdot a^2 + 2x = (a^2 + 2)x,$$

nên $f(x) \ge \frac{a^2 + 2}{3}x$ với mọi $x \in \mathbb{R}^+$.

Xét dãy $(x_n)$ xác định bởi $x_1 = \frac{2}{3}$ và

$$x_n = \frac{x_{n-1}^2 + 2}{3}, \qquad n = 2, 3, \dots \tag{3}$$

Bằng quy nạp, ta có $f(x) \ge x_n \cdot x$ với mọi $x > 0$ và mọi $n \ge 1$. Do với $a \in (0, 1)$ ta có $1 > \frac{a^2 + 2}{3} > a$ nên $x_n > x_{n-1}$, tức dãy $(x_n)$ đơn điệu tăng và bị chặn trên bởi $1$.

Suy ra dãy $(x_n)$ hội tụ. Giả sử $\lim_{n \to +\infty} x_n = b$ thì $b \le 1$ và từ $(3)$ cho $n \to +\infty$ ta có:

$$b = \frac{b^2 + 2}{3} \Leftrightarrow b^2 - 3b + 2 = 0 \Leftrightarrow b = 1.$$

Chuyển qua giới hạn trong bất đẳng thức $f(x) \ge x_n \cdot x$, ta suy ra $f(x) \ge x$ với mọi $x \in \mathbb{R}^+$.

*Nhận xét.* Đây là dạng toán ước lượng bất phương trình hàm một biến tương đối phức tạp khi phải vận dụng nguyên lý hội tụ Weierstrass đối với dãy đơn điệu. Các bạn có lời giải đúng: *Phú Thọ:* Nguyễn Duy Hùng Vỹ, Lê Gia Huy (10CT, THPT chuyên Hùng Vương); *Phú Yên:* Huỳnh Trần Gia Huy, Đinh Quốc Duy (10 Toán 1), Nguyễn Tấn Nguyên Chương (11 Toán 1, THPT chuyên Lương Văn Chánh).

*Người phụ trách:* **Nguyễn Văn Mậu**

---

## Bài T12/560

**Đề bài.** Cho tam giác $ABC$ nội tiếp đường tròn $(O)$ và một điểm $P$ bất kỳ nằm trong tam giác $ABC$. Giả sử $BP$ cắt $AC$ tại $E$, $CP$ cắt $AB$ tại $F$, $EF$ cắt $BC$ tại $D$ và $AD$ cắt lại $(O)$ tại một điểm $Q$ khác $A$. Gọi $R$ là giao điểm của $PQ$ và $EF$. Chứng minh rằng đường tròn đường kính $DR$ và đường tròn $(O)$ trực giao.

*(Hai đường tròn được gọi là trực giao nếu chúng cắt nhau và tiếp tuyến của hai đường tròn tại mỗi giao điểm vuông góc với nhau.)*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/564/figures/fig-06-4.svg' | relative_url }}" alt="Hình vẽ bài T12/560">
  <figcaption>Hình vẽ bài T12/560.</figcaption>
</figure>

Gọi $U, V$ là các giao điểm của $EF$ và $(O)$; $K, L, S, N$ theo thứ tự là giao điểm thứ hai của $BE, CF, QP, AP$ với $(O)$; $J$ là giao điểm của $EF$ và $KL$.

Áp dụng định lý Pascal đảo cho sáu điểm $\binom{ALB}{KAC}$, chú ý rằng $J, E, F$ thẳng hàng, suy ra $JA$ tiếp xúc với $(O)$ $(1)$.

Qua phép nghịch đảo tâm $P$ giữ nguyên đường tròn $(O)$, các điểm $Q, N, K, L$ theo thứ tự biến thành các điểm $S, A, B, C$.

Từ đó, chú ý rằng phép nghịch đảo bảo toàn tỉ số kép, ta có:

$$(SAKL) = (QNBC) = A(QNBC) = A(DPBC) = -1. \tag{2}$$

Từ $(1)$ và $(2)$ suy ra $JS$ tiếp xúc với $(O)$. Do đó:

$$(UVDR) = Q(UVDR) = Q(UVAS) = (UVAS) = -1.$$

*(Chú ý rằng $JA, JS$ tiếp xúc với đường tròn $(O)$ thì $AVSU$ là tứ giác điều hòa.)*

Vậy đường tròn đường kính $DR$ trực giao với đường tròn $(O)$.

*Nhận xét.* Bài toán này khó, chỉ có hai bạn tham gia giải: Nguyễn Duy Hùng Vỹ (10CT, THPT chuyên Hùng Vương, Phú Thọ) và Nguyễn Tấn Chương (11 Toán 1, THPT chuyên Lương Văn Chánh, Phú Yên).

*Người phụ trách:* **Nguyễn Minh Hà**

---

## Bài L1/560

**Đề bài.** Một con lắc lò xo đặt trên mặt phẳng nằm ngang gồm lò xo nhẹ có độ cứng $20\text{ N/m}$ và vật nhỏ khối lượng $400\text{ g}$. Hệ số ma sát trượt giữa vật và mặt phẳng ngang là $0{,}1$. Ban đầu giữ vật ở vị trí lò xo bị dãn $6\text{ cm}$ rồi buông nhẹ để con lắc dao động tắt dần. Lấy $g = 10\text{ m/s}^2$. Kể từ lúc buông vật cho đến thời điểm tốc độ của vật bắt đầu giảm, thế năng của con lắc lò xo đã giảm một lượng bằng bao nhiêu?

**Lời giải.** Tại vị trí cân bằng tạm $O$ (nơi tốc độ đạt cực đại rồi bắt đầu giảm), ta có:

$$F_{\text{đh}} = F_{\text{mst}} \Leftrightarrow kx_0 = \mu mg \Rightarrow x_0 = \frac{\mu mg}{k} = \frac{0{,}1 \cdot 0{,}4 \cdot 10}{20} = 0{,}02\text{ m} = 2\text{ cm}.$$

Ngay khi qua vị trí cân bằng $O$ thì tốc độ bắt đầu giảm, thế năng của con lắc lò xo giảm một lượng:

$$\Delta W_t = \frac{1}{2}kA^2 - \frac{1}{2}kx_0^2 = \frac{1}{2}\cdot 20 \cdot (0{,}06)^2 - \frac{1}{2}\cdot 20 \cdot (0{,}02)^2 = 0{,}032\text{ J} = 32\text{ mJ}.$$

*Nhận xét.* Chúc mừng hai bạn đã có lời giải đúng: Phạm Xuân Khánh (11A2, THPT Tam Phước, Biên Hòa, Đồng Nai) và một bạn chưa ghi tên, địa chỉ.

*Người phụ trách:* **Đinh Thị Thái Quỳnh**

---

## Bài L2/560

**Đề bài.** Chiếu ánh sáng trắng có bước sóng từ $0{,}38\,\mu\text{m}$ đến $0{,}76\,\mu\text{m}$ vào hai khe trong thí nghiệm Y-âng. Tại vị trí ứng với vân sáng bậc $3$ của ánh sáng tím có bước sóng $\lambda_t = 0{,}4\,\mu\text{m}$ còn có vân sáng của ánh sáng có bước sóng bằng bao nhiêu?

**Lời giải.** Nếu tại $M$ có bức xạ khác cho vân sáng trùng với vân sáng bậc $3$ của bức xạ tím thì:

$$x = x_t \Leftrightarrow k\lambda = 3\lambda_t \Rightarrow \lambda = \frac{1{,}2 \cdot 10^{-6}}{k}. \tag{1}$$

Theo đề bài: $0{,}38 \cdot 10^{-6} \le \lambda \le 0{,}76 \cdot 10^{-6}$ $(2)$.

Từ $(1)$ và $(2)$ suy ra:

$$0{,}316 \le \frac{1}{k} \le 0{,}633 \Leftrightarrow 1{,}58 \le k \le 3{,}16.$$

Vì $k$ nguyên nên $k = 2$ hoặc $k = 3$ (ứng với bức xạ tím ban đầu). Vậy tại $M$ còn có thêm bức xạ cho vân sáng với bước sóng:

$$\lambda = \frac{1{,}2}{2} = 0{,}60\,\mu\text{m}.$$

*Nhận xét.* Có hai bạn giải đúng: Phạm Xuân Khánh (11A2, THPT Tam Phước, Biên Hòa, Đồng Nai) và một bạn chưa ghi họ tên, địa chỉ.

*Người phụ trách:* **Nguyễn Xuân Quang**
