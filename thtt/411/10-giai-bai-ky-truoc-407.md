---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 407)"
slug: "10-giai-bai-ky-truoc-407"
section: "Giải bài kì trước"
author: "Tòa soạn"
issue: 411
month: "09"
year: 2011
magazine_pages: "18–26"
pages: "18–26"
lang: vi
permalink: /thtt/411/10-giai-bai-ky-truoc-407/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/411/photos/header-giai-bai-ky-truoc.webp' | relative_url }}" alt="Giải bài kì trước">
</figure>

### Bài T1/407
*Kí hiệu $T(a)$ là số các chữ số của số tự nhiên $a$. Biết rằng $T(5^n) - T(2^n)$ là số chẵn. Hỏi số nguyên dương $n$ là số chẵn hay lẻ?*

**Lời giải.** Đặt $a = T(5^n)$ và $b = T(2^n)$. Theo định nghĩa số chữ số, ta có $10^{a-1} < 5^n < 10^a$ và $10^{b-1} < 2^n < 10^b$.

Nhân vế theo vế hai bất đẳng thức kép trên:

$$10^{a+b-2} < 5^n \cdot 2^n = 10^n < 10^{a+b} \Rightarrow a + b - 2 < n < a + b.$$

Vì $n$ và $a + b$ đều là số nguyên nên $n = a + b - 1$. Theo giả thiết $a - b$ chẵn nên $a, b$ cùng tính chẵn lẻ, kéo theo $a + b$ chẵn. Do đó $n = a + b - 1$ là **số lẻ**. $\blacksquare$

*Nhận xét (Việt Hải):* Nhiều học sinh ở Nam Định, Thanh Hóa, Nghệ An, Hà Tĩnh, Quảng Ngãi có lời giải tốt.

---

### Bài T2/407
*Cho tam giác $ABC$ có $\widehat{BAC} < 90^\circ$, trực tâm $H$ và $HA = BC$. Tính độ lớn của góc $\widehat{BAC}$.*

**Lời giải.**
- Nếu $\triangle ABC$ vuông, chẳng hạn tại $B$, thì $H \equiv B$, suy ra $BA = HA = BC$, nên $\triangle ABC$ vuông cân tại $B$ và $\widehat{BAC} = 45^\circ$.
- Xét trường hợp $\triangle ABC$ nhọn (trường hợp góc $B$ hoặc $C$ tù chứng minh tương tự). Vẽ hai đường cao $AE, CF$. Hai tam giác vuông $CBF$ và $AHF$ có $BC = HA$ (giả thiết) và $\widehat{BCF} = \widehat{HAF}$ (cùng phụ hai góc đối đỉnh $\widehat{H_1} = \widehat{H_2}$). Do đó $\triangle CBF = \triangle AHF$ (cạnh huyền – góc nhọn), suy ra $CF = AF$. Vậy $\triangle AFC$ vuông cân tại $F$, suy ra $\widehat{BAC} = 45^\circ$. $\blacksquare$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/411/figures/10-bai-t2-407.svg' | relative_url }}" alt="Hình vẽ Bài T2/407">
  <figcaption>Hình vẽ Bài T2/407</figcaption>
</figure>

*Nhận xét (Nguyễn Xuân Bình):* Cần xét riêng trường hợp tam giác vuông tại $B$ hoặc $C$; nếu thay giả thiết bằng $\widehat{BAC} > 90^\circ$ thì $\widehat{BAC} = 135^\circ$.

---

### Bài T3/407
*Tìm các số nguyên $x, y$ sao cho $7^x + 24^x = y^2$ (1).*

**Lời giải** *(Theo Lê Quang Dũng, 6D, THCS Nhữ Bá Sỹ, Hoằng Hóa, Thanh Hóa)*.
Vì $(x; y)$ là nghiệm khi và chỉ khi $(x; -y)$ là nghiệm nên ta chỉ cần xét $y \in \mathbb{N}$.

- Với $x \le -1$: $0 < 7^x \le \dfrac{1}{7} < \dfrac{1}{2}$ và $0 < 24^x \le \dfrac{1}{24} < \dfrac{1}{2} \Rightarrow 0 < y^2 < 1$, loại.
- Với $x = 0$: $y^2 = 2$, không có nghiệm nguyên.
- Với $x \in \mathbb{N}^*$: $y^2$ là số chính phương lẻ nên $y^2 \equiv 1 \pmod 8$. Mà $24^x \equiv 0 \pmod 8 \Rightarrow 7^x \equiv 1 \pmod 8$, kéo theo $x$ chẵn, đặt $x = 2k$ ($k \in \mathbb{N}^*$). Phương trình viết thành

$$(y - 24^k)(y + 24^k) = 7^{2k}.$$

Do $7$ nguyên tố và $y \in \mathbb{N}$, tồn tại $m \in \mathbb{N}$ ($m \le k$) sao cho $y - 24^k = 7^m$ và $y + 24^k = 7^{2k-m}$. Trừ vế theo vế:

$$7^m(7^{2k-2m} - 1) = 2\cdot 24^k.$$

Vì $2\cdot 24^k$ không chia hết cho $7$ nên $7^m = 1 \Rightarrow m = 0$, tức $y = 24^k + 1$. Thay lại vào $(1)$:

$$7^{2k} + 24^{2k} = (24^k + 1)^2 \Leftrightarrow 2\cdot 24^k + 1 = 49^k > 48^k.$$

Với $k \ge 2$ thì $48^k - 2\cdot 24^k = 24^k(2^k - 2) > 1$, vô lí. Vậy $k = 1 \Rightarrow x = 2, y = 25$.

Kết luận: $(x; y) \in \{(2; 25), (2; -25)\}$. $\blacksquare$

*Nhận xét (Trần Hữu Nam):* Ít bạn tham gia giải bài này; nhiều bạn trình bày chưa thật chặt chẽ.

---

### Bài T4/407
*Cho $x, y, z$ là các số thực dương. Chứng minh rằng*

$$\frac{x^2 - z^2}{y + z} + \frac{z^2 - y^2}{x + y} + \frac{y^2 - x^2}{z + x} \ge 0 \quad (1).$$

*Đẳng thức xảy ra khi nào?*

**Lời giải.** Gọi $A$ là vế trái của $(1)$.

- *Cách 1:* Biến đổi tương đương theo $x^2, y^2, z^2$:

$$A = x^2\left(\frac{1}{y + z} - \frac{1}{z + x}\right) + y^2\left(\frac{1}{z + x} - \frac{1}{x + y}\right) + z^2\left(\frac{1}{x + y} - \frac{1}{y + z}\right)$$

$$= \frac{x^2(x^2 - y^2) + y^2(y^2 - z^2) + z^2(z^2 - x^2)}{(x + y)(y + z)(z + x)} = \frac{(x^2 - y^2)^2 + (y^2 - z^2)^2 + (z^2 - x^2)^2}{2(x + y)(y + z)(z + x)} \ge 0.$$

Dấu bằng xảy ra $\Leftrightarrow x = y = z$.

- *Cách 2:* Do tính đối xứng hoán vị vòng quanh, giả sử $x = \max\{x, y, z\}$. Khi đó:

$$A = \left(\frac{x^2 - z^2}{y + z} - (x - z)\right) + \left(\frac{z^2 - y^2}{x + y} - (z - y)\right) + \left(\frac{y^2 - x^2}{z + x} - (y - x)\right)$$

$$= \frac{(x - z)(x - y)}{y + z} + \frac{(z - x)(z - y)}{x + y} + \frac{(y - x)(y - z)}{z + x} = \frac{(x - z)(x - y)}{x + y} + \frac{(y - z)^2(y + z)}{(x + y)(z + x)} \ge 0.$$

Dấu bằng xảy ra $\Leftrightarrow x = y = z$. $\blacksquare$

*Nhận xét (Phạm Thị Bạch Ngọc):* Có thể đặt $x + y = a, y + z = b, z + x = c$ để đưa về $\dfrac{ab}{c} + \dfrac{bc}{a} + \dfrac{ca}{b} \ge a + b + c$; lưu ý không được giả sử $x \ge y \ge z > 0$ vì bất đẳng thức chỉ hoán vị vòng quanh.

---

### Bài T5/407
*Từ điểm $M$ ở ngoài đường tròn $(O)$ kẻ tiếp tuyến $MA$ và cát tuyến $MBC$ ($B$ nằm giữa $M$ và $C$). Gọi $H$ là hình chiếu của $A$ trên $MO$, $K$ là giao điểm của đoạn thẳng $MO$ với $(O)$. Chứng minh:*
*a) Tứ giác $OHBC$ nội tiếp.*
*b) $BK$ là tia phân giác của góc $\widehat{HBM}$.*

**Lời giải.**
a) Từ $\triangle MAB \sim \triangle MCA$ (g.g) suy ra $MA^2 = MB \cdot MC$. Trong tam giác vuông $MAO$ có $MA^2 = MH \cdot MO$. Do đó $MB \cdot MC = MH \cdot MO \Rightarrow \dfrac{MC}{MO} = \dfrac{MH}{MB}$, suy ra $\triangle MCO \sim \triangle MHB$ (c.g.c). Vậy $\widehat{MHB} = \widehat{MCO}$, dẫn đến $\widehat{MCO} + \widehat{BHO} = 180^\circ$, nên tứ giác $OHBC$ nội tiếp.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/411/figures/10-bai-t5-407.svg' | relative_url }}" alt="Hình vẽ Bài T5/407">
  <figcaption>Hình vẽ Bài T5/407</figcaption>
</figure>

b) Gọi $N$ là giao điểm thứ hai của $MO$ với $(O)$. Ta có $\widehat{MBK} = \widehat{MNC} = \widehat{NCO} = \dfrac{1}{2}\widehat{COH}$. Mặt khác tứ giác $OHBC$ nội tiếp nên $\widehat{COH} = \widehat{MBH}$ (cùng bù với $\widehat{HBC}$). Suy ra $\widehat{MBH} = 2\widehat{MBK}$, hay $BK$ là tia phân giác góc $\widehat{HBM}$. $\blacksquare$

*Nhận xét (Quang Phúc):* Các lời giải gửi về đều đúng; một số bạn dùng phương tích vượt chương trình THCS.

---

### Bài T6/407
*Giải hệ phương trình*

$$\begin{cases} \sqrt{\dfrac{x^2 + y^2}{2}} + \sqrt{\dfrac{x^2 + xy + y^2}{3}} = x + y & (1) \\ x\sqrt{2xy + 5x + 3} = 4xy - 5x - 3 & (2) \end{cases}$$

**Lời giải.** Từ $(1)$ có $x + y \ge 0$. Sử dụng phân tích bình phương:

$$\frac{x^2 + xy + y^2}{3} = \frac{1}{4}(x + y)^2 + \frac{1}{12}(x - y)^2 \ge \frac{1}{4}(x + y)^2 \Rightarrow \sqrt{\frac{x^2 + xy + y^2}{3}} \ge \frac{1}{2}(x + y),$$

$$\frac{x^2 + y^2}{2} = \frac{1}{4}(x + y)^2 + \frac{1}{4}(x - y)^2 \ge \frac{1}{4}(x + y)^2 \Rightarrow \sqrt{\frac{x^2 + y^2}{2}} \ge \frac{1}{2}(x + y).$$

Cộng hai bất đẳng thức trên suy ra vế trái $(1) \ge x + y$, dấu bằng xảy ra khi và chỉ khi $x = y \ge 0$. Thay $y = x$ vào $(2)$:

$$x\sqrt{2x^2 + 5x + 3} = 4x^2 - 5x - 3 \quad (5).$$

Đặt $t = \sqrt{2x^2 + 5x + 3} \ge 0$, khi đó $xt = 6x^2 - t^2 \Leftrightarrow (3x + t)(2x - t) = 0 \Leftrightarrow t = 2x$ (loại $t = -3x$ vì $t \ge 0, x \ge 0$ và $x = 0 \Rightarrow t = \sqrt{3} \ne 0$). Giải $2x = \sqrt{2x^2 + 5x + 3}$ với $x \ge 0$ được $2x^2 - 5x - 3 = 0 \Leftrightarrow x = 3$.

Vậy hệ có nghiệm duy nhất $(x; y) = (3; 3)$ *(bản in ghi nhầm $(x; y; z) = (3; 3; 3)$)*. $\blacksquare$

*Nhận xét (Nguyễn Anh Dũng):* Mấu chốt là đánh giá bất đẳng thức để suy ra $x = y \ge 0$; phương trình $(5)$ cũng có thể giải bằng cách chia hai vế cho $x^2 > 0$.

---

### Bài T7/407
*Cho dãy số $(x_n)$ xác định bởi $3x_{n+1} = x_n^3 - 2$ ($n = 1, 2, \dots$). Xác định $x_1$ để dãy số $(x_n)$ hội tụ và tìm giới hạn trong trường hợp đó.*

**Lời giải.** Nếu $\lim_{n\to+\infty} x_n = l$ thì $3l = l^3 - 2 \Leftrightarrow l = -1$ hoặc $l = 2$ (1).

Biến đổi hệ thức truy hồi:

$$x_{n+1} - 2 = \frac{1}{3}(x_n - 2)(x_n^2 + 2x_n + 4) \quad (2), \qquad x_{n+1} + 1 = \frac{1}{3}(x_n^3 + 1) \quad (3),$$

$$x_{n+1} - x_n = \frac{1}{3}(x_n + 1)^2(x_n - 2) \quad (4).$$

- Nếu $x_1 > 2$: từ $(4)$ có $x_{n+1} > x_n > 2$ với mọi $n$, dãy tăng và không thể hội tụ về $-1$ hay $2$, nên $\lim x_n = +\infty$.
- Nếu $x_1 = 2$: $x_n = 2$ với mọi $n \Rightarrow \lim x_n = 2$.
- Nếu $-1 < x_1 < 2$: từ $(2), (3), (4)$ suy ra $-1 < x_{n+1} < x_n < 2$, dãy giảm và bị chặn dưới bởi $-1$, nên hội tụ và từ $(1)$ có $\lim x_n = -1$.
- Nếu $x_1 = -1$: $x_n = -1$ với mọi $n \Rightarrow \lim x_n = -1$.
- Nếu $x_1 < -1$: từ $(4)$ có $x_{n+1} < x_n < -1$, dãy giảm không hội tụ nên $\lim x_n = -\infty$.

Kết luận: Dãy hội tụ khi và chỉ khi $-1 \le x_1 \le 2$; với $x_1 = 2$ thì $l = 2$, với $-1 \le x_1 < 2$ thì $l = -1$. $\blacksquare$

*Nhận xét (Nguyễn Thanh Hồng):* Đông đảo bạn đọc tham gia giải đúng theo hướng xét từng khoảng của $x_1$.

---

### Bài T8/407
*Cho hình chóp $S.ABC$ có đáy $ABC$ là tam giác cân tại $A$, cạnh bên $SA \perp (ABC)$, $D$ là trung điểm $BC$. Gọi $\alpha$ là góc giữa $SB$ với $(ABC)$ và $\beta$ là góc giữa $SB$ với $(SAD)$. Chứng minh $\cos^2\alpha + \cos^2\beta > 1$.*

**Lời giải.** Ta có $\widehat{SBA} = \alpha$. Vì $\triangle ABC$ cân tại $A$ nên $BC \perp AD$; lại có $SA \perp (ABC) \Rightarrow BC \perp SA$, suy ra $BC \perp (SAD)$. Do đó $D$ là hình chiếu vuông góc của $B$ lên $(SAD)$, kéo theo $\widehat{BSD} = \beta$.

Vì $SD > SA$ (đường xiên lớn hơn đường vuông góc) nên

$$\cos^2\alpha + \cos^2\beta = \frac{AB^2 + SD^2}{SB^2} > \frac{AB^2 + SA^2}{SB^2} = 1 \quad \text{(đpcm). } \blacksquare$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/411/figures/10-bai-t8-407.svg' | relative_url }}" alt="Hình vẽ Bài T8/407">
  <figcaption>Hình vẽ Bài T8/407</figcaption>
</figure>

*Nhận xét (Hồ Quang Vinh):* Rất nhiều bạn đọc gửi lời giải đúng và ngắn gọn.

---

### Bài T9/407
*Cho $x, y, z > 0$ thỏa mãn $x^2 + y^2 + z^2 + 2xyz = 1$. Chứng minh rằng*

$$8(x + y + z)^3 \le 10(x^3 + y^3 + z^3) + 11(x + y + z)(1 + 4xyz) - 12xyz \quad (*).$$

**Lời giải.**
- *Bước 1:* Chứng minh $1 + 4xyz \ge 2(xy + yz + zx)$ (1).
  Trong ba số $x - \dfrac{1}{2}, y - \dfrac{1}{2}, z - \dfrac{1}{2}$ có hai số cùng dấu; giả sử $\left(x - \dfrac{1}{2}\right)\left(y - \dfrac{1}{2}\right) \ge 0$. Nhân với $4z > 0$ được $4xyz \ge 2yz + 2zx - z$, suy ra $1 + 4xyz \ge 2(xy + yz + zx) + (1 - 2xy - z)$ (2). Mặt khác từ giả thiết có $(z + xy)^2 = 1 - x^2 - y^2 + x^2 y^2 = (1 - xy)^2 - (x - y)^2 \le (1 - xy)^2 \Rightarrow z + xy \le 1 - xy \Rightarrow 1 - 2xy - z \ge 0$ (3). Từ $(2)$ và $(3)$ suy ra $(1)$.
- *Bước 2:* Áp dụng $(1)$ vào hiệu hai vế của $(*)$:

$$10(x^3 + y^3 + z^3) + 11(x + y + z)(1 + 4xyz) - 12xyz - 8(x + y + z)^3$$

$$\ge 10(x^3 + y^3 + z^3) + 22(x + y + z)(xy + yz + zx) - 12xyz - 8(x + y + z)^3$$

$$= 2\bigl(x(x - y)(x - z) + y(y - x)(y - z) + z(z - x)(z - y)\bigr) \ge 0$$

(đúng theo bất đẳng thức Schur bậc ba). Dấu bằng xảy ra $\Leftrightarrow x = y = z = \dfrac{1}{2}$. $\blacksquare$

*Nhận xét (Nguyễn Minh Đức):* Bài toán ghép hai bất đẳng thức quen thuộc (và là Câu 6 trong Đề dự bị Kì thi Toán Quốc gia Việt Nam năm 2008).

---

### Bài T10/407
*Cho $p$ là số nguyên tố lẻ, $n$ là số nguyên dương với $(n, p) = 1$. Tính số các bộ số $(a_1, a_2, \dots, a_{p-1})$ với $a_k \in \{0, 1, \dots, n - 1\}$ sao cho $\sum_{k=1}^{p-1} k a_k$ chia hết cho $p$.*

**Lời giải** *(Theo Nguyễn Văn Hoàng, 12T7, THPT Đô Lương I, Nghệ An)*.
Xét $P(x) = x^{p-1} + x^{p-2} + \dots + x + 1$ và một nghiệm phức $\alpha$ của $P(x)$. Khi đó tập nghiệm của $P(x)$ là $\{\alpha, \alpha^2, \dots, \alpha^{p-1}\}$. Do $(n, p) = 1$, bộ $(\alpha^n, \alpha^{2n}, \dots, \alpha^{(p-1)n})$ là một hoán vị của $(\alpha, \alpha^2, \dots, \alpha^{p-1})$.

Đặt $A = \{0, 1, \dots, n - 1\}^{p-1}$ ($|A| = n^{p-1}$) và phân hoạch $A$ thành $A_j = \left\{a \in A : S(a) = \sum_{k=1}^{p-1} k a_k \equiv j \pmod p\right\}$ với $j = 0, 1, \dots, p - 1$.

Với $F(x) = x^{n-1} + \dots + x + 1 = \dfrac{x^n - 1}{x - 1}$ ($x \ne 1$), ta có:

$$\prod_{j=1}^{p-1} F(\alpha^j) = \sum_{a \in A} \alpha^{S(a)} = \sum_{j=0}^{p-1} |A_j|\alpha^j.$$

Mặt khác,

$$\prod_{j=1}^{p-1} F(\alpha^j) = \frac{(\alpha^n - 1)(\alpha^{2n} - 1)\cdots(\alpha^{(p-1)n} - 1)}{(\alpha - 1)(\alpha^2 - 1)\cdots(\alpha^{p-1} - 1)} = 1.$$

Suy ra đa thức $Q(x) = \sum_{j=1}^{p-1} |A_j| x^j + (|A_0| - 1)$ có nghiệm $\alpha$ (và mọi nghiệm khác của $P(x)$), mà $\deg Q \le p - 1 = \deg P$, nên các hệ số của $Q$ tỉ lệ với $P$, tức $|A_1| = |A_2| = \dots = |A_{p-1}| = |A_0| - 1$. Do $\sum_{j=0}^{p-1} |A_j| = n^{p-1}$, suy ra

$$|A_0| - 1 = \frac{n^{p-1} - 1}{p} \Rightarrow |A_0| = \frac{n^{p-1} - 1}{p} + 1. \blacksquare$$

*Nhận xét (Đặng Hùng Thắng):* Bài toán hay, kết hợp đa thức, số phức, số học và tổ hợp.

---

### Bài T11/407
*Tìm tất cả các hàm số $f : \mathbb{R} \to \mathbb{R}$ thỏa mãn $f(x + y + f(y)) = f(f(x)) + 2y$ với mọi $x, y \in \mathbb{R}$ (1).*

**Lời giải.** Hoán vị $x, y$ trong $(1)$ thu được $f(y + x + f(x)) = f(f(y)) + 2x$ (2). Nếu $f(x) = f(y)$ thì từ $(1)$ và $(2)$ suy ra $2y = 2x \Rightarrow x = y$, nên $f$ là đơn ánh.

Thay $y = 0$ vào $(1)$ được $f(x + f(0)) = f(f(x))$ với mọi $x \in \mathbb{R}$. Do $f$ đơn ánh nên $f(x) = x + f(0) = x + a$ ($a \in \mathbb{R}$). Thử lại thấy mọi hàm $f(x) = x + a$ đều thỏa mãn. $\blacksquare$

*Nhận xét (Nguyễn Văn Mậu):* Dạng phương trình hàm quen thuộc, nhiều bạn đọc giải đúng.

---

### Bài T12/407
*Gọi $p, r, r_a, r_b, r_c$ lần lượt là nửa chu vi, bán kính đường tròn nội tiếp và các bán kính đường tròn bàng tiếp của tam giác $ABC$ có ba cạnh $a, b, c$. Chứng minh*

$$\sqrt{ab} + \sqrt{bc} + \sqrt{ca} \ge p + \sqrt{rr_a} + \sqrt{rr_b} + \sqrt{rr_c}.$$

**Lời giải** *(Theo Phan Đức Minh, 12A15, THPT Thái Phiên, Hải Phòng)*.
Đặt $p - a = x, p - b = y, p - c = z > 0$, khi đó $a = y + z, b = z + x, c = x + y, p = x + y + z$.

Từ $S = pr = (p - a)r_a$ và công thức Héron có $rr_a = \dfrac{S^2}{p(p - a)} = (p - b)(p - c) = yz$; tương tự $rr_b = zx, rr_c = xy$. Bất đẳng thức trở thành

$$\sqrt{(y + z)(z + x)} + \sqrt{(z + x)(x + y)} + \sqrt{(x + y)(y + z)} \ge x + y + z + \sqrt{yz} + \sqrt{zx} + \sqrt{xy}.$$

Theo bất đẳng thức Cauchy–Schwarz: $\sqrt{(x + z)(x + y)} \ge x + \sqrt{yz}$, và hai bất đẳng thức tương tự. Cộng vế theo vế thu được đpcm. Dấu bằng xảy ra $\Leftrightarrow a = b = c$ ($\triangle ABC$ đều). $\blacksquare$

*Nhận xét (Nguyễn Minh Hà):* Rất nhiều bạn đọc tham gia và giải đúng.

---

### Bài L1/407
*Ba vật nhỏ khối lượng $3m, 4m, 5m$ được thả từ ba điểm khác nhau bên trong một vỏ bán cầu nhẵn cố định bán kính $R$ có miệng nằm ngang. Tính nhiệt lượng lớn nhất tỏa ra khi các va chạm hoàn toàn không đàn hồi, cùng vị trí và thời điểm thả ban đầu tương ứng.*

**Lời giải.** Để nhiệt lượng tỏa ra cực đại, các vật phải va chạm đồng thời tại đáy với vận tốc lớn nhất trước va chạm (nên phải thả đồng thời từ miệng vỏ bán cầu, khi đó vận tốc ngay trước va chạm đều là $v = \sqrt{2gR}$) và đứng yên ngay sau va chạm. Khi đó toàn bộ động năng chuyển hóa thành nhiệt lượng:

$$Q = \frac{3mv^2}{2} + \frac{4mv^2}{2} + \frac{5mv^2}{2} = 6mv^2 = 12mgR.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/411/figures/10-bai-l1-407.svg' | relative_url }}" alt="Giản đồ vectơ động lượng Bài L1/407">
  <figcaption>Giản đồ vectơ động lượng ngay trước va chạm</figcaption>
</figure>

Bảo toàn động lượng ngay trước va chạm cho $\vec{p}_1 + \vec{p}_2 + \vec{p}_3 = \vec{0}$. Vì $p_1^2 + p_2^2 = (3mv)^2 + (4mv)^2 = (5mv)^2 = p_3^2$ nên $\vec{p}_1 \perp \vec{p}_2$. Góc $\alpha$ giữa $\vec{p}_1$ và $-\vec{p}_3$ thỏa mãn $\tan\alpha = \dfrac{p_2}{p_1} = \dfrac{4}{3} \Rightarrow \alpha \approx 53^\circ$.

Vậy ba vật $3m, 4m, 5m$ được thả đồng thời từ ba điểm $A, B, C$ trên miệng vỏ bán cầu (tâm $O$) sao cho $OA \perp OB$, $\widehat{AOC} = 180^\circ - \alpha \approx 127^\circ$ và $\widehat{BOC} = 90^\circ + \alpha \approx 143^\circ$ *(bản in ghi nhầm $\widehat{BOC} = \widehat{AOC} = 180^\circ - \alpha \approx 127^\circ$)*. $\blacksquare$

*Nhận xét (Nguyễn Xuân Quang):* Các bạn có lời giải tốt đến từ Hà Nam, Nam Định, Thái Bình.

---

### Bài L2/407
*Cho mạch điện như hình vẽ với $U_{AB} = 12\,\text{V}$, $R_1 = 5\,\Omega$, $R_2 = 25\,\Omega$, $R_3 = 20\,\Omega$, vôn kế có điện trở rất lớn. Khi mắc hai điện trở $r$ nối tiếp thì vôn kế chỉ $U_1$, khi mắc song song thì vôn kế chỉ $U_2 = 3U_1$. a) Tính $r$. b) Tính số chỉ vôn kế khi nhánh $DB$ chỉ có một điện trở $r$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/411/figures/10-bai-l2-407.svg' | relative_url }}" alt="Sơ đồ mạch điện Bài L2/407">
  <figcaption>Sơ đồ mạch điện Bài L2/407</figcaption>
</figure>

**Lời giải.**
a) Khi hai điện trở $r$ mắc nối tiếp: $V_C - V_D = I_3 R_3 - I_1 R_1 = U_1$ (1). Khi mắc song song: $V_C - V_D = I'_3 R_3 - I'_1 R_1 = 3U_1$ (2), trong đó:

$$I_1 = I'_1 = \frac{U_{AB}}{R_1 + R_2} = \frac{U_{AB}}{30}, \qquad I_3 = \frac{U_{AB}}{20 + 2r}, \qquad I'_3 = \frac{U_{AB}}{20 + \dfrac{r}{2}}.$$

Thay vào $(1), (2)$ được

$$\frac{20}{20 + 2r} - \frac{5}{30} = \frac{U_1}{U_{AB}}, \qquad \frac{20}{20 + \dfrac{r}{2}} - \frac{5}{30} = \frac{3U_1}{U_{AB}}.$$

Giải hệ trên (với $U_{AB} = 12\,\text{V}$) thu được $r = 20\,\Omega$.

b) Khi nhánh $DB$ chỉ có một điện trở $r$: $I_1 = \dfrac{12}{30} = 0{,}4\,\text{A}$, $I''_3 = \dfrac{12}{20 + 20} = 0{,}3\,\text{A}$. Suy ra $V_C - V_D = 0{,}3\cdot 20 - 0{,}4\cdot 5 = 4\,\text{V}$. Vậy vôn kế chỉ $4\,\text{V}$. $\blacksquare$

*Nhận xét (Nguyễn Văn Thuận):* Đông đảo học sinh ở Phú Thọ, Bắc Ninh, Thái Bình, Hưng Yên, Hà Nam, Thanh Hóa, Nghệ An, Vĩnh Long, Đồng Tháp có lời giải tốt.
