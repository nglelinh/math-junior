---
layout: thtt_article
title: "Giải bài kỳ trước (Kỳ 532)"
slug: "07-giai-bai-ky-truoc-532"
section: "Giải bài kỳ trước"
author: "Ban Biên tập & Cộng tác viên"
issue: 536
month: 2
year: 2022
magazine_pages: "23–31"
pages: "23–31"
lang: vi
permalink: /thtt/536/07-giai-bai-ky-truoc-532/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/536/photos/sec-giai-bai-ky-truoc.webp' | relative_url }}" alt="Giải bài kỳ trước — Số 536">
</figure>

## Bài T1/532

*Tìm nghiệm nguyên của phương trình $x^2 + (x+1)^2 = y^4 + (y+1)^4$.*

**Lời giải.** Từ $x^2 + (x+1)^2 = y^4 + (y+1)^4$ (1), khi cho $x = 0$ hoặc $x = -1$ thì (1) trở thành $y^4 + (y+1)^4 = 1$. Do các số $y^4$ và $(y+1)^4$ đều là số nguyên không âm nên chỉ xảy ra $y = 0$ hoặc $y = -1$, đều thỏa mãn đề bài.

Xét với $x \ge 1$ hoặc $x < -1$. Ta biến đổi:

$$y^4 + (y+1)^4 = y^4 + (y^2 + 2y + 1)^2 = 2y^4 + 4y^3 + 6y^2 + 4y + 1,$$

thay vào (1) được $2x^2 + 2x + 1 = 2y^4 + 4y^3 + 6y^2 + 4y + 1$, hay $x^2 + x = y^4 + 2y^3 + 3y^2 + 2y$, hay

$$x^2 + x + 1 = (y^4 + y^3 + y^2) + (y^3 + y^2 + y) + (y^2 + y + 1) = (y^2 + y + 1)^2,$$

suy ra $x^2 + x + 1$ là số chính phương.
- Với $x \ge 1$ thì $x^2 < x^2 + x + 1 < x^2 + 2x + 1 = (x+1)^2$ nên không tồn tại số nguyên $x$ để $x^2 + x + 1$ là số chính phương.
- Với $x < -1$ thì $x^2 > x^2 + x + 1 > x^2 + 2x + 1 = (x+1)^2$ nên cũng không tồn tại số nguyên $x$.

Vậy phương trình (1) có các nghiệm nguyên $(x;y)$ là: $(0;0), (0;-1), (-1;0), (-1;-1)$.

*Nhận xét (Nguyễn Việt Hải):* Các bạn có lời giải đúng gồm Lê Tuấn Hiệp (Hưng Yên), Lưu Trọng Phúc (Nghệ An), Đặng Ngọc Duy (Sóc Trăng).

---

## Bài T2/532

*Cho tam giác $ABC$ có $\widehat{A} = 120^\circ$; $\widehat{B} = 40^\circ$. Trên cạnh $AC$ lấy điểm $M$ sao cho $AB = AM$. Trên tia đối của tia $AB$ lấy điểm $N$ sao cho $\widehat{AMN} = 40^\circ$. Tính số đo góc $\widehat{BNC}$.*

**Lời giải** *(của nhiều bạn).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/536/figures/fig-07-t2.svg' | relative_url }}" alt="Hình minh họa lời giải Bài T2/532">
  <figcaption>Hình 1 — Bài T2/532: dựng điểm $E \in BC$ sao cho $AE \perp BM$.</figcaption>
</figure>

Ta lấy $E$ trên cạnh $BC$ sao cho $AE \perp BM$. Do tam giác $AMB$ cân tại $A$, nên $AE$ là phân giác góc $A$ và là trung trực của $BM$. Từ sự đối xứng qua $AE$, ta có $\widehat{AME} = \widehat{B} = 40^\circ$ và $\widehat{BAE} = \widehat{EAC} = \widehat{CAN} = 60^\circ$.

Từ $\widehat{A} = 120^\circ$, $\widehat{B} = 40^\circ$, $AB = AM$, $\widehat{AMN} = 40^\circ$, suy ra $\triangle BAE = \triangle MAN$ (g.c.g). Do đó $AE = AN, BE = NM$. Vì $EM = BE$ nên $ME = MN$. Do $AN = AE$ và $ME = MN$, suy ra $AC$ là trung trực $NE$, do đó $\widehat{NCA} = \widehat{C}$.

Do $\widehat{C} = 180^\circ - 120^\circ - 40^\circ = 20^\circ$ nên $\widehat{NCA} = 20^\circ$. Vậy $\widehat{BNC} = \widehat{A} - \widehat{NCA} = 120^\circ - 20^\circ = 100^\circ$.

*Nhận xét (Vũ Đình Hòa):* Nhiều bạn lớp 7 và lớp 8 tại Nghệ An, Sóc Trăng gửi lời giải đúng.

---

## Bài T3/532

*Tìm phần nguyên của biểu thức $A = \left(\sqrt{n} + \sqrt{n+1} + \sqrt{n+2}\right)^2$ với $n$ là số nguyên dương.*

**Lời giải.** Áp dụng bất đẳng thức $(a+b)^2 < 2(a^2+b^2)$ với $a \ne b$, ta có:

$$\left(\sqrt{n} + \sqrt{n+2}\right)^2 < 2(n + n + 2) = 4(n+1) \implies \sqrt{n} + \sqrt{n+2} < 2\sqrt{n+1} \quad (1).$$

Do đó $A = \left(\sqrt{n} + \sqrt{n+1} + \sqrt{n+2}\right)^2 < \left(3\sqrt{n+1}\right)^2 = 9n + 9$ (2).

Ta sẽ chứng minh $A = \left(\sqrt{n} + \sqrt{n+1} + \sqrt{n+2}\right)^2 > 9n + 8$ (3). Thật vậy:

$$(3) \iff 2\left(\sqrt{n(n+1)} + \sqrt{(n+1)(n+2)} + \sqrt{n(n+2)}\right) > 6n + 5.$$

Theo (1), ta có:

$$2\left(\sqrt{n(n+1)} + \sqrt{(n+1)(n+2)}\right) = 2\sqrt{n+1}\left(\sqrt{n} + \sqrt{n+2}\right) > \left(\sqrt{n} + \sqrt{n+2}\right)^2 = 2n + 2 + 2\sqrt{n(n+2)}.$$

Do đó $\text{VT} > 2n + 2 + 4\sqrt{n(n+2)}$. Ta chỉ cần chứng minh:

$$2n + 2 + 4\sqrt{n(n+2)} > 6n + 5 \iff 4\sqrt{n(n+2)} > 4n + 3 \iff 16n(n+2) > (4n+3)^2 \iff 8n > 9.$$

Bất đẳng thức đúng với mọi $n \ge 2$. Với $n = 1$: $A = (1 + \sqrt{2} + \sqrt{3})^2 > (1 + 1{,}41 + 1{,}73)^2 = 4{,}14^2 > 17$, nên (3) cũng đúng với $n = 1$.

Từ (2) và (3), với mọi số nguyên dương $n$ ta có $9n + 8 < A < 9n + 9$. Vậy $[A] = 9n + 8$.

*Nhận xét (Nguyễn Anh Dũng):* Cũng có thể dùng AM-GM để chứng minh $A > 9n + 8$ với $n \ge 3$ và thử trực tiếp $n = 1, 2$. Tuyên dương các bạn có bài giải tốt tại Hà Nội, Hà Tĩnh, Sóc Trăng.

---

## Bài T4/532

*Cho tứ giác $ABCD$ nội tiếp nửa đường tròn $(O)$ đường kính $AD$. Gọi $I$ là giao điểm của $AC$ và $BD$. Đường phân giác ngoài ở đỉnh $I$ của tam giác $BIC$ cắt $AB, CD$ lần lượt tại $E$ và $F$. Chứng minh rằng đường thẳng vuông góc với $AB$ tại $E$, đường thẳng vuông góc với $CD$ tại $F$ và đường thẳng $OI$ đồng quy.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/536/figures/fig-07-t4.svg' | relative_url }}" alt="Hình minh họa lời giải Bài T4/532">
  <figcaption>Hình 2 — Bài T4/532: chứng minh $I, K, O$ thẳng hàng.</figcaption>
</figure>

Gọi $K$ là giao điểm của các đường thẳng qua $E, F$ lần lượt vuông góc với $AB, CD$ (trong bài báo ghi nhầm $AC$). Ta có $KE \perp AB$, $KF \perp CD$ (1). Bài toán trở thành chứng minh ba điểm $I, K, O$ thẳng hàng.

Gọi $M = EK \cap AC$, $N = FK \cap BD$. Vì $AD$ là đường kính đường tròn $(O)$ nên $BD \perp AB$ và $AC \perp CD$ (2). Từ (1), (2) suy ra $EK \parallel BD$, $FK \parallel AC$.

Xét hai tam giác $BIA$ và $CID$ có $\widehat{ABI} = \widehat{DCI} = 90^\circ$, $\widehat{BIA} = \widehat{CID}$ (đối đỉnh), nên $\triangle ABI \sim \triangle DCI$ (g.g). Lại có $IE, IF$ là hai tia phân giác tương ứng của hai tam giác trên, suy ra $\dfrac{EB}{EA} = \dfrac{FC}{FD}$.

Áp dụng định lí Thales cho $\triangle ABI$ và $\triangle CDI$ ta có $\dfrac{EB}{EA} = \dfrac{MI}{MA}$, $\dfrac{FC}{FD} = \dfrac{NI}{ND}$. Do đó $\dfrac{MI}{MA} = \dfrac{NI}{ND} \implies MN \parallel AD$ (định lí Thales đảo). Mặt khác, tứ giác $IMKN$ là hình bình hành nên $IK$ đi qua trung điểm của $MN$. Vì $MN \parallel AD$, theo hệ quả định lí Thales suy ra $IK$ đi qua trung điểm $O$ của $AD$. Vậy $I, K, O$ thẳng hàng.

*Nhận xét (Nguyễn Thanh Hồng):* Tuyên dương các bạn THCS tại Sóc Trăng, Hà Tĩnh, Nghệ An có lời giải tốt.

---

## Bài T5/532

*Giải hệ phương trình*

$$\begin{cases} x^2(x-y) + 3y^2 + x(1-3y) = y & (1) \\ 3\sqrt{3x^2 - 9y + 2} + \sqrt[3]{y^3 - 21} + 3 = x & (2) \end{cases}$$

**Lời giải.** Điều kiện: $3x^2 - 9y + 2 \ge 0$. Biến đổi phương trình (1):

$$x^2(x-y) - 3y(x-y) + x - y = 0 \iff (x-y)(x^2 - 3y + 1) = 0 \iff x = y$$

(vì $3x^2 - 9y + 2 \ge 0 \implies 3x^2 - 9y + 3 > 0 \implies x^2 - 3y + 1 > 0$).

Thay $x = y$ vào (2), ta được $3\sqrt{3x^2 - 9x + 2} + \sqrt[3]{x^3 - 21} + 3 = x$. Do $3\sqrt{3x^2 - 9x + 2} \ge 0$ nên:

$$\sqrt[3]{x^3 - 21} + 3 \le x \iff x^3 - 21 \le (x-3)^3 \iff 9x^2 - 27x + 6 \le 0 \iff 3x^2 - 9x + 2 \le 0 \quad (3).$$

Kết hợp với điều kiện $3x^2 - 9x + 2 \ge 0$ (4), từ (3) và (4) suy ra:

$$3x^2 - 9x + 2 = 0 \iff x_1 = \frac{9 - \sqrt{57}}{6}, \quad x_2 = \frac{9 + \sqrt{57}}{6}.$$

Vậy hệ phương trình có hai nghiệm $(x;y)$ là $\left(\dfrac{9-\sqrt{57}}{6}; \dfrac{9-\sqrt{57}}{6}\right)$ và $\left(\dfrac{9+\sqrt{57}}{6}; \dfrac{9+\sqrt{57}}{6}\right)$.

*Nhận xét (Phạm Thị Bạch Ngọc):* Tuyên dương hai bạn Trần Việt Anh (Hà Nội) và Lê Tuấn Nghĩa (Hưng Yên).

---

## Bài T6/532

*Cho $n$ số thực dương $a_1, a_2, \dots, a_n$ ($n \in \mathbb{N}, n \ge 3$). Chứng minh rằng*

$$\frac{a_1^2}{a_2(a_1+a_2)} + \frac{a_2^2}{a_3(a_2+a_3)} + \dots + \frac{a_n^2}{a_1(a_n+a_1)} \ge \frac{n}{2}.$$

**Lời giải.** Theo bất đẳng thức Cauchy ta có:

$$\frac{a_1^2}{a_2(a_1+a_2)} + \frac{a_1+a_2}{4a_2} \ge 2\sqrt{\frac{a_1^2}{a_2(a_1+a_2)}\cdot\frac{a_1+a_2}{4a_2}} = \frac{a_1}{a_2} \implies \frac{a_1^2}{a_2(a_1+a_2)} \ge \frac{3}{4}\cdot\frac{a_1}{a_2} - \frac{1}{4}.$$

Thiết lập các bất đẳng thức tương tự rồi cộng theo vế:

$$\sum_{\text{cyc}} \frac{a_1^2}{a_2(a_1+a_2)} \ge \frac{3}{4}\left(\frac{a_1}{a_2} + \frac{a_2}{a_3} + \dots + \frac{a_n}{a_1}\right) - \frac{n}{4} \ge \frac{3n}{4} - \frac{n}{4} = \frac{n}{2}$$

(do $\dfrac{a_1}{a_2} + \dots + \dfrac{a_n}{a_1} \ge n$ theo bất đẳng thức Cauchy). Đẳng thức xảy ra $\iff a_1 = a_2 = \dots = a_n$.

*Nhận xét (Trần Hữu Nam):* Rất nhiều học sinh từ Hưng Yên, Bắc Ninh, Hà Nội, Hà Tĩnh, Nghệ An, Quảng Bình, Thừa Thiên Huế, Long An, Đắk Nông, Bà Rịa – Vũng Tàu, Vĩnh Long, Sóc Trăng, Lâm Đồng, Quảng Trị gửi lời giải đúng.

---

## Bài T7/532

*Cho $x, y, z$ là các số thực thỏa mãn $x^2 + y^2 + z^2 = 1$. Tìm giá trị lớn nhất và giá trị nhỏ nhất của biểu thức $P = xy(x+y) + yz(y+z) + zx(z+x)$.*

**Lời giải.** Đặt $a = |x|, b = |y|, c = |z|$. Ta có $a, b, c \ge 0$, $a^2 + b^2 + c^2 = 1$ và:
- $|P| \le |xy(x+y)| + |yz(y+z)| + |zx(z+x)| \le ab(a+b) + bc(b+c) + ca(c+a)$.
- $2(a^2+b^2+c^2)(a+b+c) - 3\big[ab(a+b) + bc(b+c) + ca(c+a)\big] = (a+b)(a-b)^2 + (b+c)(b-c)^2 + (c+a)(c-a)^2 \ge 0$.
- $3(a^2+b^2+c^2) - (a+b+c)^2 = (a-b)^2 + (b-c)^2 + (c-a)^2 \ge 0 \implies a+b+c \le \sqrt{3}$.

Từ các kết quả trên suy ra:

$$|P| \le \frac{2}{3}(a^2+b^2+c^2)(a+b+c) = \frac{2}{3}(a+b+c) \le \frac{2\sqrt{3}}{3}.$$

Suy ra $-\dfrac{2\sqrt{3}}{3} \le P \le \dfrac{2\sqrt{3}}{3}$.
- $P = \dfrac{2\sqrt{3}}{3} \iff x = y = z = \dfrac{\sqrt{3}}{3}$.
- $P = -\dfrac{2\sqrt{3}}{3} \iff x = y = z = -\dfrac{\sqrt{3}}{3}$.

Vậy $\max P = \dfrac{2\sqrt{3}}{3}$ và $\min P = -\dfrac{2\sqrt{3}}{3}$.

*Nhận xét (Nguyễn Minh Đức):* Nhiều bạn học sinh trên cả nước có lời giải đúng.

---

## Bài T8/532

*Cho hình chóp $S.ABCD$ có $O$ là giao điểm của $AC$ và $BD$. Gọi $h_1, h_2, h_3, h_4$ theo thứ tự là khoảng cách từ điểm $O$ đến các mặt phẳng $(SAB), (SBC), (SCD), (SDA)$. Chứng minh rằng hai mặt phẳng $(SAC)$ và $(SBD)$ vuông góc với nhau khi và chỉ khi $\dfrac{1}{h_1^2} + \dfrac{1}{h_3^2} = \dfrac{1}{h_2^2} + \dfrac{1}{h_4^2}$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/536/figures/fig-07-t8.svg' | relative_url }}" alt="Hình minh họa lời giải Bài T8/532">
  <figcaption>Hình 3 — Bài T8/532: thiết diện $(\alpha) \perp SO$ qua $O$.</figcaption>
</figure>

Gọi $(\alpha)$ là mặt phẳng đi qua $O$ và vuông góc với $SO$, $(\alpha)$ cắt các đường thẳng $SA, SB, SC, SD$ theo thứ tự tại $M, N, P, Q$. Đặt $\beta = \widehat{MON} = \widehat{POQ}$ thì $\widehat{NOP} = \widehat{QOM} = 180^\circ - \beta$.

Gọi $K$ là chân đường cao kẻ từ $O$ của $\triangle OPQ$ và $H$ là chân đường cao kẻ từ $O$ của $\triangle SOK$. Khi đó $OH \perp (SPQ)$ hay $OH \perp (SCD)$, suy ra $h_3 = d(O,(SCD)) = OH$. Kí hiệu $k_1, k_2, k_3, k_4$ là độ dài đường cao kẻ từ $O$ của các tam giác $OMN, ONP, OPQ, OQM$. Tam giác $SOK$ vuông tại $O$ có đường cao $OH$ nên $\dfrac{1}{h_3^2} = \dfrac{1}{SO^2} + \dfrac{1}{k_3^2}$; tương tự cho $h_1, h_2, h_4$. Suy ra:

$$\frac{1}{h_1^2} + \frac{1}{h_3^2} = \frac{1}{h_2^2} + \frac{1}{h_4^2} \iff \frac{1}{k_1^2} + \frac{1}{k_3^2} = \frac{1}{k_2^2} + \frac{1}{k_4^2}.$$

Đặt $m = OM, n = ON, p = OP, q = OQ$. Theo định lí hàm số côsin:

$$\frac{1}{k_1^2} = \frac{m^2+n^2-2mn\cos\beta}{m^2n^2\sin^2\beta}, \qquad \frac{1}{k_2^2} = \frac{n^2+p^2+2np\cos\beta}{n^2p^2\sin^2\beta},$$

$$\frac{1}{k_3^2} = \frac{p^2+q^2-2pq\cos\beta}{p^2q^2\sin^2\beta}, \qquad \frac{1}{k_4^2} = \frac{q^2+m^2+2qm\cos\beta}{q^2m^2\sin^2\beta}.$$

Quy đồng mẫu chung $m^2n^2p^2q^2\sin^2\beta$, đẳng thức $\dfrac{1}{k_1^2} + \dfrac{1}{k_3^2} = \dfrac{1}{k_2^2} + \dfrac{1}{k_4^2}$ tương đương với:

$$(mn + pq + mq + np)\cos\beta = 0 \iff \cos\beta = 0 \iff \beta = 90^\circ \iff MP \perp NQ \iff (SAC) \perp (SBD).$$

*Nhận xét (Hồ Quang Vinh):* Hai bạn có lời giải đúng là Trần Thị Thanh Thư và Phạm Ngọc Long (THPT chuyên Quốc học Huế).

---

## Bài T9/532

*Cho tam giác $ABC$ có độ dài các cạnh $BC, CA, AB$ lần lượt là $a, b, c$. Gọi $r_a, r_b, r_c$ lần lượt là bán kính đường tròn bàng tiếp các góc $A, B, C$ tương ứng. Chứng minh rằng*

$$\frac{r_a}{a\sin A} + \frac{r_b}{b\sin B} + \frac{r_c}{c\sin C} \ge 3 \quad (1).$$

**Lời giải** *(của Trần Việt Anh, lớp 8 và nhiều bạn).* Ta có $S_{ABC} = (p-a)r_a = \dfrac{1}{2}bc\sin A$, suy ra $\dfrac{r_a}{a\sin A} = \dfrac{bc}{a(b+c-a)}$ (2). Tương tự cho $b, c$. Áp dụng bất đẳng thức Cauchy:

$$P := \frac{bc}{a(b+c-a)} + \frac{ac}{b(a+c-b)} + \frac{ab}{c(a+b-c)} \ge 3\sqrt[3]{\frac{abc}{(b+c-a)(a+c-b)(a+b-c)}}.$$

Mà $a^2 \ge a^2 - (b-c)^2 = (a+b-c)(a-b+c)$, tương tự cho $b^2, c^2$. Nhân vế với vế được $abc \ge (a+b-c)(a-b+c)(b+c-a)$, suy ra $P \ge 3$. Đẳng thức xảy ra $\iff \triangle ABC$ đều.

*Lời bình (Tạ Duy Phượng):* Cũng có thể dùng trực tiếp bất đẳng thức Cauchy cùng 4 bổ đề quen thuộc ($r_ar_br_c = p^2r$, $abc = 4pRr$, $\sin A\sin B\sin C = \dfrac{pr}{2R^2}$, và $R \ge 2r$) để có $\text{VT} \ge 3\sqrt[3]{\dfrac{R}{2r}} \ge 3$. Nhiều bạn học sinh trên cả nước có lời giải đúng.

---

## Bài T10/532

*Tìm tất cả các số nguyên dương $n$ sao cho $n!$ chia hết cho $2^{n-1}$.*

**Lời giải** *(của Trần Minh Hoàng, 9E, THCS Nguyễn Trãi, Nghi Xuân, Hà Tĩnh).* Giả sử $n! = 2^s m$ với $m$ lẻ. Khi đó $2^{n-1} \mid n! \iff s \ge n-1$. Theo công thức Legendre:

$$s = v_2(n!) = \sum_{i=1}^k \left\lfloor \frac{n}{2^i} \right\rfloor \le \sum_{i=1}^k \frac{n}{2^i} = n\left(1 - \frac{1}{2^k}\right) = n - \frac{n}{2^k} \le n - 1,$$

trong đó $k$ là số nguyên dương lớn nhất mà $2^k \le n$. Do đó phải xảy ra dấu bằng: $s = n-1 \iff n = 2^k$ với $k$ là số nguyên dương.

*Nhận xét (Đặng Hùng Thắng):* Tuyên dương 6 bạn từ Hà Nội, Bà Rịa – Vũng Tàu, Quảng Bình, Bình Định, Thừa Thiên Huế, Lâm Đồng có lời giải tốt.

---

## Bài T11/532

*Cho $f: \mathbb{R} \to \mathbb{R}$ là hàm số liên tục thỏa mãn $f(x+y) = f(f(x))\cdot f(y)$ (1) với mọi số thực $x$ và $y$. Chứng minh rằng $f$ là hàm hằng.*

**Lời giải** *(theo đa số các bạn).* Nếu tồn tại $x_0 \in \mathbb{R}$ để $f(x_0) = 0$ thì từ (1) suy ra $f(x + x_0) = f(f(x_0))f(x_0) = 0, \forall x \in \mathbb{R}$, tức là $f(t) \equiv 0$.

Xét trường hợp $f(x) \ne 0, \forall x \in \mathbb{R}$. Từ (1) và tính liên tục của $f$ suy ra $f(x) > 0, \forall x \in \mathbb{R}$. Thay $y = 0$ vào (1) được $f(f(x)) = \dfrac{f(x)}{f(0)}$. Kết hợp với (1) ta thu được:

$$f(x+y) = \frac{f(x)}{f(0)}f(y) \iff g(x+y) = g(x)g(y), \quad \text{với } g(x) = \frac{f(x)}{f(0)} > 0.$$

Vì $g$ liên tục nên $g(x) = a^x$ ($a > 0$), suy ra $f(x) = ba^x$ ($b = f(0) > 0$). Nếu $a \ne 1$, thế vào (1) được $ba^{x+y} = ba^{f(x)}\cdot ba^y \iff a^x = ba^{f(x)} \iff x = ba^x + \log_a b$. Với $x = \log_a b$ suy ra $0 = ba^{\log_a b}$, mâu thuẫn. Vậy $a = 1$, thế $f(x) \equiv b$ vào (1) được $b = 1$. Kết luận: chỉ có $f(x) \equiv 0$ và $f(x) \equiv 1$ thỏa mãn.

*Nhận xét (Nguyễn Văn Mậu):* Nhiều bạn học sinh gửi lời giải đúng.

---

## Bài T12/532

*Gọi $(O), (I)$ lần lượt là đường tròn ngoại tiếp (tâm $O$), nội tiếp (tâm $I$) của tam giác $ABC$. Đường tròn $(D)$ tiếp xúc trong với $(O)$ tại $X$ đồng thời tiếp xúc với các cạnh $AB, AC$. $M$ là giao điểm của đường thẳng vuông góc với $AX$ kẻ từ $X$ và tiếp tuyến của $(D)$ song song với $BC$ (tiếp tuyến này nằm cùng phía với $X$ so với $BC$). Chứng minh $AM, BC$ và $OI$ đồng quy.*

**Lời giải** *(theo Tô Gia Bảo, 12T, THPT chuyên Thăng Long, TP. Đà Lạt, Lâm Đồng).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/536/figures/fig-07-t12.svg' | relative_url }}" alt="Hình minh họa lời giải Bài T12/532">
  <figcaption>Hình 4 — Bài T12/532: cấu hình đường tròn mixtilinear $(D)$ và chứng minh đồng quy.</figcaption>
</figure>

**Bổ đề** *(quen thuộc).* *Cho tam giác $ABC$, $(O), (I)$ lần lượt là đường tròn ngoại tiếp và nội tiếp. Đường tròn $(D)$ tiếp xúc với $AB, AC$ và tiếp xúc trong với $(O)$ tại $X$. $Q$ là trung điểm cung $\wideparen{BAC}$ của $(O)$. Khi đó $I, X, Q$ thẳng hàng.*

Gọi $H$ là tiếp điểm của $(D)$ và đường thẳng qua $M$ song song với $BC$; $L$ là tiếp điểm của $(I)$ với $BC$; $N$ là điểm đối xứng của $H$ qua $D$; $P$ là giao điểm thứ hai của $AI$ với $(O)$; $Q$ là giao điểm thứ hai của $PO$ với $(O)$; $J$ là điểm đối xứng của $H$ qua $DM$; $K$ là giao điểm thứ hai của $XJ$ với $(O)$; $Z$ là giao điểm thứ hai của $MX$ với $(D)$; $T$ là giao điểm của $OI$ và $BC$; $A'$ là điểm đối xứng của $A$ qua $O$.

Dễ thấy $\overrightarrow{DH} \uparrow\uparrow \overrightarrow{OP}$. Vì $X$ là tâm vị tự ngoài biến $(D)$ thành $(O)$ nên $X, H, P$ thẳng hàng. Vì $\widehat{AXA'} = \widehat{AXM} = 90^\circ$ nên $X, M, A'$ thẳng hàng; kết hợp $Z \in MX$ suy ra $X, Z, A'$ thẳng hàng. Dễ thấy $MJ$ tiếp xúc với $(D)$, do đó tứ giác $HZJX$ điều hòa. Lại có $IL \parallel QP$ và $OP = OQ$ nên $I(LOPQ) = -1$. Vậy:

$$Q(PKA'X) = X(PKA'X) = X(HJZX) = -1 = I(LOPQ).$$

Ta có $QP \parallel IL$, $QA' \parallel AP \equiv IP$, và theo bổ đề $QX \equiv IQ$, suy ra $QK \parallel IO$ (1).

Vì $\overrightarrow{DN} \uparrow\uparrow \overrightarrow{OQ}$ nên $X, N, Q$ thẳng hàng. Phép vị tự tâm $X$ biến $(O)$ thành $(D)$ biến $Q, K$ thành $N, J$, suy ra $QK \parallel NJ$ (2). Từ (1), (2) suy ra $NJ \parallel IO$. Kết hợp $MD \perp HJ$ và $HJ \perp NJ$ suy ra $MD \parallel IO \equiv TI$.

Kết hợp $MH \parallel TL$ và $DH \parallel IL$, hai tam giác $MHD$ và $TLI$ có các cạnh tương ứng song song, nên $MT, HL, DI$ đồng quy (3). Lại có $\overrightarrow{IL} \uparrow\uparrow \overrightarrow{DH}$ nên $A$ là tâm vị tự ngoài biến $(I)$ thành $(D)$, suy ra $A, L, H$ thẳng hàng, tức $A = HL \cap DI$ (4). Từ (3) và (4) suy ra $A \in MT$, nghĩa là $AM, OI$ và $BC$ đồng quy.

*Nhận xét (Nguyễn Minh Hà):* Bài toán khá khó; ngoài bạn Bảo còn 4 bạn từ Hưng Yên, Hà Tĩnh, Sóc Trăng gửi bài giải.

---

## Bài L1/532

*Sóng dừng trên một sợi dây có dạng $u = 2\sin\left(\dfrac{\pi}{4}x\right)\cos\left(20\pi t + \varphi - \dfrac{\pi}{2}\right)$ (cm), với $x$ đo bằng cm, $t$ đo bằng s.*  
a) *Tính vận tốc truyền sóng dọc theo sợi dây.*  
b) *Xác định những vị trí trên dây có biên độ dao động bằng $1\text{ cm}$.*

**Lời giải.** Biên độ dao động của sóng: $A = 2\left|\sin\left(\dfrac{\pi}{4}x\right)\right|$.

a) Tại nút sóng thì $A = 0 \implies \dfrac{\pi}{4}x = k\pi \implies x_k = 4k$. Khoảng cách giữa hai nút liên tiếp là $\dfrac{\lambda}{2} = x_{k+1} - x_k = 4\text{ cm} \implies \lambda = 8\text{ cm}$. Tần số $f = \dfrac{\omega}{2\pi} = \dfrac{20\pi}{2\pi} = 10\text{ Hz}$. Vậy vận tốc truyền sóng $v = \lambda f = 80\text{ cm/s}$.

b) Những điểm có biên độ bằng $1\text{ cm}$ thỏa mãn:

$$2\left|\sin\left(\frac{\pi}{4}x\right)\right| = 1 \iff \sin\left(\frac{\pi}{4}x\right) = \pm\frac{1}{2} \iff \frac{\pi}{4}x = \pm\frac{\pi}{6} + k\pi \iff x_k = \pm\frac{2}{3} + 4k \text{ (cm)},$$

với $k \in \mathbb{Z}$ sao cho $x_k > 0$ và nhỏ hơn chiều dài sợi dây.

*Nhận xét (Đinh Thị Thái Quỳnh):* Rất tiếc không có bạn nào có câu trả lời đúng cho đề ra kỳ này.

---

## Bài L2/532

*Đoạn mạch điện xoay chiều gồm điện trở thuần $R$ mắc nối tiếp với cuộn dây có điện trở $r$ hoạt động. Điện áp hiệu dụng ở hai đầu điện trở, cuộn dây và hai đầu đoạn mạch lần lượt là $35\text{ V}$, $85\text{ V}$ và $75\sqrt{2}\text{ V}$. Cuộn dây tiêu thụ công suất $40\text{ W}$. Xác định tổng điện trở thuần của toàn mạch.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/536/figures/fig-07-l2.svg' | relative_url }}" alt="Sơ đồ mạch điện và giản đồ vectơ điện áp Bài L2/532">
  <figcaption>Hình 5 — Bài L2/532: sơ đồ mạch và giản đồ vectơ điện áp.</figcaption>
</figure>

Ta có:

$$\cos\varphi = \frac{35^2 + (75\sqrt{2})^2 - 85^2}{2 \cdot 35 \cdot 75\sqrt{2}} = \frac{\sqrt{2}}{2} \implies U_{R+r} = U_{AE} = AB\cos\varphi = 75\text{ V} \implies U_r = 40\text{ V}$$

(bài báo in nhầm $45\text{ V}$; với $U_r = 75 - 35 = 40\text{ V}$). Từ $P_r = rI^2 = I\cdot U_r \implies I = \dfrac{P_r}{U_r} = \dfrac{40}{40} = 1\text{ A}$, suy ra $R + r = \dfrac{U_{R+r}}{I} = 75\ \Omega$.

*Nhận xét (Nguyễn Xuân Quang):* Hoan nghênh hai bạn Nguyễn Trường Duy (Đồng Tháp) và Lê Đình Minh Quân (TP. Hồ Chí Minh) có lời giải đúng.
