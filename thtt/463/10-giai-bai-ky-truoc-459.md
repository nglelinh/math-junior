---
layout: thtt_article
title: "Giải bài kì trước (Các bài của Số 459)"
slug: "10-giai-bai-ky-truoc-459"
section: "Giải bài kì trước"
author: "Nhiều tác giả"
issue: 463
month: "01"
year: 2016
magazine_pages: "18–26"
pages: "18–26"
lang: vi
permalink: /thtt/463/10-giai-bai-ky-truoc-459/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/463/photos/header-giaibaikytruoc.webp' | relative_url }}" alt="Giải bài kỳ trước">
</figure>

## Bài T1/459

*Gọi $A = \dfrac{1}{1 \cdot 2^2} + \dfrac{1}{2 \cdot 3^2} + \dfrac{1}{3 \cdot 4^2} + \dots + \dfrac{1}{49 \cdot 50^2}$, $B = \dfrac{1}{2^2} + \dfrac{1}{3^2} + \dfrac{1}{4^2} + \dots + \dfrac{1}{50^2}$. Hãy so sánh $A, B$ với $\dfrac{1}{2}$.*

**Lời giải.** Sử dụng hệ thức $\dfrac{1}{n(n + 1)} = \dfrac{1}{n} - \dfrac{1}{n + 1}$ với $n$ bằng $3, 4, \dots, 49$, ta tính được tổng:

$$C = \frac{1}{3 \cdot 4} + \frac{1}{4 \cdot 5} + \dots + \frac{1}{49 \cdot 50} = \frac{1}{3} - \frac{1}{4} + \frac{1}{4} - \frac{1}{5} + \dots + \frac{1}{49} - \frac{1}{50} = \frac{1}{3} - \frac{1}{50}. \quad (*)$$

Áp dụng $(*)$ để xét $A$ và $B$:

- Xét $B = \dfrac{1}{2^2} + \dfrac{1}{3^2} + \dfrac{1}{4^2} + \dots + \dfrac{1}{49^2} + \dfrac{1}{50^2} > \dfrac{1}{4} + \dfrac{1}{3 \cdot 4} + \dfrac{1}{4 \cdot 5} + \dots + \dfrac{1}{49 \cdot 50} + \dfrac{1}{50^2} = \dfrac{1}{4} + \dfrac{1}{3} - \dfrac{1}{50} + \dfrac{1}{50^2} = \dfrac{1}{4} + \dfrac{1}{4} + \dfrac{1}{12} - \dfrac{1}{50} + \dfrac{1}{50^2} > \dfrac{1}{2}$.
- Xét $$A = \dfrac{1}{1 \cdot 2^2} + \dfrac{1}{2 \cdot 3^2} + \dfrac{1}{3 \cdot 4^2} + \dots + \dfrac{1}{49 \cdot 50^2} < \dfrac{1}{2^2} + \dfrac{1}{2 \cdot 3^2} + \dfrac{1}{3}\left(\dfrac{1}{3 \cdot 4} + \dfrac{1}{4 \cdot 5} + \dots + \dfrac{1}{49 \cdot 50}\right) = \dfrac{1}{4} + \dfrac{1}{18} + \dfrac{1}{3}\left(\dfrac{1}{3} - \dfrac{1}{50}\right) < \dfrac{1}{4} + \dfrac{1}{18} + \dfrac{1}{9} = \dfrac{15}{36} < \dfrac{1}{2}$$.

Vậy $A < \dfrac{1}{2} < B$. $\blacksquare$

*Nhận xét.* Có thể tính tổng $A$ bằng cách áp dụng bất đẳng thức $\dfrac{1}{n(n + 1)^2} < \dfrac{1}{(n - 1)n(n + 1)} = \dfrac{1}{2}\left(\dfrac{1}{(n - 1)n} - \dfrac{1}{n(n + 1)}\right)$ khi cho $n = 2, 3, \dots, 49$, hoặc tính tổng $A = \dfrac{1}{2}\left(\dfrac{1}{1} - \dfrac{1}{2}\right) + \dfrac{1}{3}\left(\dfrac{1}{2} - \dfrac{1}{3}\right) + \dots + \dfrac{1}{50}\left(\dfrac{1}{49} - \dfrac{1}{50}\right) = \dfrac{1}{1 \cdot 2} + \dfrac{1}{2 \cdot 3} + \dots + \dfrac{1}{49 \cdot 50} - B$, rồi áp dụng $(*)$ và thay $B > \dfrac{1}{2}$ sẽ suy ra $A < \dfrac{1}{2}$. *(Nhiều bạn ở Vĩnh Phúc, Nghệ An, Hà Tĩnh, Quảng Ngãi có lời giải đúng và gọn).* — **Việt Hải**

## Bài T2/459

*Biết $a$ và $b$ là các số thực thay đổi sao cho đa thức $A(x) = x^2 - 2ax + 2a^2 + b^2 - 5$ có nghiệm. Hãy tìm giá trị nhỏ nhất của biểu thức $P = (a + 1)(b + 1)$.*

**Lời giải.** Biến đổi ta được $A(x) = (x - a)^2 + (a^2 + b^2 - 5)$ $(*)$.

Từ $(*)$, ta thấy $A(x)$ có nghiệm khi và chỉ khi $a^2 + b^2 \le 5$ $(1)$.

Ta có $P = a + b + ab + 1$ nên $2P = 2(a + b) + 2ab + 2$ $(2)$.

Suy ra $2P + a^2 + b^2 = a^2 + b^2 + 2ab + 2a + 2b + 2 = (a + b + 1)^2 + 1 \ge 1 \Rightarrow 2P \ge 1 - (a^2 + b^2) \ge -4$ (do $(1)$) $\Rightarrow P \ge -2$.

Dấu "=" xảy ra khi và chỉ khi $\begin{cases} a^2 + b^2 = 5 \\ a + b + 1 = 0 \end{cases} \Leftrightarrow \left[\begin{aligned} &a = -2,\; b = 1 \\ &a = 1,\; b = -2. \end{aligned}\right.$

Vậy $\min P = -2$, đạt được khi $(a; b) = (-2; 1)$ hoặc $(a; b) = (1; -2)$. $\blacksquare$

*Nhận xét.* Bài toán không khó, hầu hết các bạn đều tìm ra đúng kết quả, tuy nhiên cần nêu rõ điều kiện xảy ra dấu "=" trước khi kết luận. *(Nhiều bạn ở Vĩnh Phúc, Phú Thọ, Hà Nội, Hà Tĩnh có lời giải tốt).* — **Nguyễn Xuân Bình**

## Bài T3/459

*Giả sử $a_1, a_2, \dots, a_n$ là các số nguyên dương phân biệt thỏa mãn $\dfrac{1}{a_1} + \dfrac{1}{a_2} + \dots + \dfrac{1}{a_n} = 1$ và số lớn nhất trong các số $a_i$ có dạng $2p$, với $p$ là số nguyên tố nào đó. Hãy xác định $a_i$ ($i = \overline{1, n}$).*

**Lời giải.** Không mất tính tổng quát, giả sử $a_1 = \max\{a_i\}$ với $i = \overline{1, n}$. Khi đó $a_1 = 2p$ và:

$$\frac{2p - 1}{2p} = 1 - \frac{1}{2p} = 1 - \frac{1}{a_1} = \frac{1}{a_2} + \frac{1}{a_3} + \dots + \frac{1}{a_n} = \frac{b}{a_2 a_3 \dots a_n}$$

với $b \in \mathbb{Z}^+$. Suy ra $2pb = (2p - 1)a_2 a_3 \dots a_n \Rightarrow p$ là ước của $(2p - 1)a_2 a_3 \dots a_n \Rightarrow p$ là ước của $a_2 a_3 \dots a_n \Rightarrow$ tồn tại $a_j$ ($2 \le j \le n$) sao cho $p$ là ước của $a_j$ (do $p$ nguyên tố). Để thuận tiện, giả sử $p$ là ước của $a_2$. Do $a_1 > a_2$ và $a_1 = 2p$ suy ra $a_2 = p$.

Ta có:

$$\frac{2p - 3}{2p} = 1 - \frac{1}{2p} - \frac{1}{p} = 1 - \frac{1}{a_1} - \frac{1}{a_2} = \frac{1}{a_3} + \frac{1}{a_4} + \dots + \frac{1}{a_n} = \frac{c}{a_3 a_4 \dots a_n}$$

với $c \in \mathbb{Z}^+$. Suy ra $2pc = (2p - 3)a_3 a_4 \dots a_n \Rightarrow p$ là ước của $(2p - 3)a_3 a_4 \dots a_n$. Mặt khác, các số $a_i$ phân biệt nên trong các số $a_3, a_4, \dots, a_n$ không có số nào chia hết cho $p$. Do đó $p$ là ước của $2p - 3$, suy ra $p = 3 \Rightarrow a_1 = 6;\; a_2 = 3$.

Theo giả thiết, các số $a_i$ còn lại thuộc tập hợp $\{1; 2; 4; 5\}$. Mặt khác $\dfrac{1}{a_3} + \dfrac{1}{a_4} + \dots + \dfrac{1}{a_n} = 1 - \dfrac{1}{6} - \dfrac{1}{3} = \dfrac{1}{2}$. Do đó chỉ có duy nhất khả năng $a_3 = 2$ xảy ra.

Vậy có ba số thỏa mãn là $2;\; 3;\; 6$. $\blacksquare$

*(Nhiều bạn ở Nghệ An, Phú Thọ, TP. Hồ Chí Minh, Thanh Hóa, Hà Nội, Nam Định có lời giải tốt).* — **Nguyễn Anh Quân**

## Bài T4/459

*Cho tam giác vuông cân $ABC$ ($AB = BC$), $O$ là trung điểm $AC$. Qua $C$ kẻ đường thẳng $d$ vuông góc với $BC$. Gọi $Cx$ là tia đối của tia $CB$, $M$ là điểm bất kỳ thuộc $Cx$. Gọi $E$ là giao điểm của $d$ và $AM$, $I$ là giao điểm của $BE$ và $OM$. Chứng minh rằng khi $M$ chuyển động trên $Cx$ thì $I$ luôn thuộc một đường cố định.*

**Lời giải.** Trên tia đối của tia $BA$ lấy điểm $N$ sao cho $BN = CM$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/463/figures/t4-459.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T4/459">
</figure>

Xét hai tam giác $OBN$ và $OCM$ có $OB = OC$, $BN = CM$ và $\widehat{OBN} = \widehat{OCM} = 135^\circ$.

Suy ra $\triangle OBN = \triangle OCM$ (c.g.c), nên $OM = ON$ và $\widehat{BON} = \widehat{COM}$, suy ra $\widehat{MON} = 90^\circ$.

Vậy $\triangle MON$ vuông cân tại $O$, ta có $\widehat{OMN} = 45^\circ$.

Lại có $BM = MC + BC = NB + BA = AN$, ta có $\dfrac{ME}{MA} = \dfrac{MC}{MB} = \dfrac{NB}{NA}$.

Theo định lí Thales đảo, $BE \parallel MN$. Do đó $\widehat{EIM} = \widehat{IMN} = 45^\circ$, suy ra tứ giác $BCIO$ nội tiếp vì có $\widehat{BIO} = \widehat{BCO} = 45^\circ$.

Từ đó suy ra $I$ thuộc đường tròn đường kính $BC$ cố định. $\blacksquare$

*Nhận xét.* Đa số các bạn đều cho lời giải đúng; một số bạn dùng định lí Menelaus để chứng minh $O, I', M$ thẳng hàng ($I'$ là hình chiếu của $C$ trên $BE$). *(Tuyên dương các bạn ở Phú Thọ, Vĩnh Phúc, Nghệ An).* — **Nguyễn Thanh Hồng**

## Bài T5/459

*Giải phương trình $x^2 - 2x = 2\sqrt{2x - 1}$ $(1)$.*

**Lời giải.**

*Cách 1.* Điều kiện $\begin{cases} 2x - 1 \ge 0 \\ x^2 - 2x \ge 0 \end{cases} \Leftrightarrow \begin{cases} x \ge \dfrac{1}{2} \\ x \ge 2 \vee x \le 0 \end{cases} \Leftrightarrow x \ge 2$.

Biến đổi PT $(1)$ thành $x^2 = 2x - 1 + 2\sqrt{2x - 1} + 1 \Leftrightarrow x^2 = (\sqrt{2x - 1} + 1)^2$ $(2)$.

Với ĐK $x \ge 2$, PT $(2)$ tương đương với:

$$\begin{cases} x \ge 2 \\ x = \sqrt{2x - 1} + 1 \end{cases} \Leftrightarrow \begin{cases} x \ge 2 \\ x^2 - 4x + 2 = 0 \end{cases} \Leftrightarrow \begin{cases} x \ge 2 \\ \left[\begin{aligned} x &= 2 + \sqrt{2} \\ x &= 2 - \sqrt{2} \end{aligned}\right. \end{cases} \Leftrightarrow x = 2 + \sqrt{2}.$$

Vậy PT $(1)$ có nghiệm duy nhất $x = 2 + \sqrt{2}$.

*Cách 2.* ĐK để PT $(1)$ có nghĩa là $2x - 1 \ge 0 \Leftrightarrow x \ge \dfrac{1}{2}$.

Đặt $y - 1 = \sqrt{2x - 1}$ với $y \ge 1$, ta được hệ phương trình:

$$\begin{cases} x^2 - 2x = 2(y - 1) \\ y^2 - 2y = 2(x - 1) \end{cases} \Leftrightarrow \begin{cases} x^2 = 2x + 2y - 2 \\ y^2 = 2x + 2y - 2 \end{cases} \Leftrightarrow \begin{cases} x^2 = y^2 \\ x^2 = 2x + 2y - 2. \end{cases} \quad (3)$$

Do ĐK $x \ge \dfrac{1}{2}$ và $y \ge 1$ nên $x^2 = y^2 \Leftrightarrow x = y$. Thay $x = y$ vào PT $(3)$ ta được $x^2 - 4x + 2 = 0 \Leftrightarrow x = 2 \pm \sqrt{2}$.

Với $x = 2 + \sqrt{2}$ thì $y = 2 + \sqrt{2}$ (thỏa mãn ĐK); với $x = 2 - \sqrt{2}$ thì $y = 2 - \sqrt{2}$ (không thỏa mãn ĐK $y \ge 1$).

Vậy PT $(1)$ có nghiệm duy nhất $x = 2 + \sqrt{2}$. $\blacksquare$

*(Tuyên dương nhiều bạn ở Hà Nội, Vĩnh Phúc, Phú Thọ, Nam Định, Nghệ An, Thanh Hóa, Quảng Trị, Bình Thuận).* — **Phạm Thị Bạch Ngọc**

## Bài T6/459

*Giải bất phương trình $\dfrac{2x^3 + 3x}{7 - 2x} > \sqrt{2 - x}$.*

**Lời giải.** *(Theo bạn Nguyễn Trọng Bằng và bạn Lê Trương Thái Bảo, 9A2, THCS Thị trấn Quán Hành, Nghi Lộc, Nghệ An).*

ĐK: $x \le 2$. Ta có $7 - 2x \ge 3 > 0$. Do đó BPT tương đương với:

$$2x^3 + 3x > (7 - 2x)\sqrt{2 - x}. \quad (1)$$

Nhận xét:
- Nếu $x \le 1$ thì $2x^3 + 3x \le 2 + 3 = 5$, $(7 - 2x)\sqrt{2 - x} \ge 5 \cdot 1 = 5$. Khi đó $(1)$ sai.
- Nếu $1 < x \le 2$ thì $2x^3 + 3x > 5$, $(7 - 2x)\sqrt{2 - x} < 5 \cdot 1 = 5$. Khi đó $(1)$ đúng.

Vậy nghiệm của BPT là $\{x \in \mathbb{R},\; 1 < x \le 2\}$. $\blacksquare$

*(Nhiều bạn ở Vĩnh Phúc, Thanh Hóa, Nghệ An, Kon Tum có lời giải đúng).* — **Nguyễn Minh Đức**

## Bài T7/459

*Cho tam giác $ABC$ nhọn, không cân có các đường cao $AH, BE, CF$ ($H \in BC, E \in AC, F \in AB$). Gọi $I, R$ lần lượt là tâm đường tròn nội tiếp, bán kính đường tròn ngoại tiếp tam giác $ABC$; $M, N, P$ lần lượt là trung điểm $BC, CA, AB$; $K, J, L$ theo thứ tự là giao điểm của các đường thẳng $MI$ và $AH$, $NI$ và $BE$, $PI$ và $CF$. Chứng minh rằng $\dfrac{1}{HK} + \dfrac{1}{EJ} + \dfrac{1}{FL} > \dfrac{3}{R}$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/463/figures/t7-459.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T7/459">
</figure>

Gọi $r$ là bán kính đường tròn nội tiếp $\triangle ABC$, đặt $BC = a, AC = b, AB = c$, $p = \dfrac{1}{2}(a + b + c)$. Áp dụng BĐT Cauchy và chú ý rằng $\triangle ABC$ không cân, ta có:

$$(p - a)(p - b) < \left(\frac{p - a + p - b}{2}\right)^2 = \frac{c^2}{4},$$

tương tự $(p - b)(p - c) < \dfrac{a^2}{4}$, $(p - c)(p - a) < \dfrac{b^2}{4}$. Từ đó:

$$(p - a)(p - b)(p - c) < \frac{abc}{8} \Rightarrow S_{ABC} < \sqrt{\frac{p \cdot abc}{8}} \Rightarrow S_{ABC} < \sqrt{\frac{S_{ABC} \cdot abc}{8r}} \Rightarrow 2r < \frac{abc}{4S_{ABC}} = R. \quad (1)$$

Tiếp theo gọi $Q$ là giao điểm thứ hai của $AI$ với đường tròn ngoại tiếp $\triangle ABC$, dễ thấy $\triangle QBI$ cân tại $Q$, suy ra $QI = QB = \dfrac{QM}{\sin \frac{A}{2}}$.

Mặt khác $AH \parallel QM$, nên:

$$\frac{AK}{QM} = \frac{IA}{QI} = \frac{\dfrac{r}{\sin \frac{A}{2}}}{\dfrac{QM}{\sin \frac{A}{2}}} = \frac{r}{QM} \Rightarrow AK = r.$$

Từ đây $HK = AH - r \Rightarrow \dfrac{r}{HK} = \dfrac{r}{AH - r} = \dfrac{\dfrac{S_{ABC}}{p}}{\dfrac{2S_{ABC}}{a} - \dfrac{S_{ABC}}{p}} = \dfrac{a}{b + c}$.

Tương tự $\dfrac{r}{EJ} = \dfrac{b}{c + a}$; $\dfrac{r}{FL} = \dfrac{c}{a + b}$. Suy ra:

$$r\left(\frac{1}{HK} + \frac{1}{EJ} + \frac{1}{FL}\right) = \frac{a}{b + c} + \frac{b}{c + a} + \frac{c}{a + b} > \frac{3}{2} \quad (\text{theo BĐT Nesbitt}). \quad (2)$$

Từ $(1)$ và $(2)$ ta thu được $\dfrac{1}{HK} + \dfrac{1}{EJ} + \dfrac{1}{FL} > \dfrac{3}{2r} > \dfrac{3}{R}$ (đpcm). $\blacksquare$

*(Nhiều bạn ở Hà Nội, Vĩnh Phúc, Phú Thọ, Hưng Yên, Thanh Hóa, Nghệ An, Hà Tĩnh, Phú Yên có lời giải gọn).* — **Hồ Quang Vinh**

## Bài T8/459

*Cho $a, b, c$ là độ dài ba cạnh của một tam giác có chu vi bằng $3$. Tìm giá trị nhỏ nhất của biểu thức $T = a^3 + b^3 + c^3 + \sqrt{5}abc$.*

**Lời giải.** Ta nhận thấy trong ba số $a - 1, b - 1, c - 1$ luôn tồn tại hai số không trái dấu nhau. Giả sử hai số đó là $a - 1, b - 1$. Suy ra $(a - 1)(b - 1) \ge 0 \Rightarrow ab \ge a + b - 1 = 2 - c$. Do đó $abc \ge c(2 - c)$.

Lại có $a^3 + b^3 \ge \dfrac{(a + b)^3}{4} = \dfrac{(3 - c)^3}{4}$. Suy ra:

$$T = a^3 + b^3 + c^3 + \sqrt{5}abc \ge \frac{(3 - c)^3}{4} + c^3 + \sqrt{5}c(2 - c) = f(c) \quad \text{với } c \in \left(0; \frac{3}{2}\right).$$

Xét hàm số $f(c) = \dfrac{3}{4}c^3 + \left(\dfrac{9}{4} - \sqrt{5}\right)c^2 + \left(2\sqrt{5} - \dfrac{27}{4}\right)c + \dfrac{27}{4}$;

$$f'(c) = \frac{9}{4}c^2 + \left(\frac{9}{2} - 2\sqrt{5}\right)c + 2\sqrt{5} - \frac{27}{4}.$$

Ta nhận thấy phương trình $f'(c) = 0$ có hai nghiệm phân biệt $c_1 < 0$ và $c_2 = 1$. Qua nghiệm $c_2 = 1$, $f'(c)$ đổi dấu từ âm sang dương do đó với $c \in \left(0; \dfrac{3}{2}\right)$, ta có $\min f(c) = f(1) = 3 + \sqrt{5}$.

Do đó $T \ge f(c) \ge 3 + \sqrt{5}$. Đẳng thức xảy ra khi và chỉ khi $\begin{cases} (a - 1)(b - 1) = 0 \\ c = 1 \\ a + b + c = 3 \end{cases} \Leftrightarrow a = b = c = 1$.

Vậy $\min T = 3 + \sqrt{5}$ khi $a = b = c = 1$. $\blacksquare$

*Nhận xét.* Có thể viết trực tiếp $T \ge (c - 1)^2\left(\dfrac{3c + 15}{4} - \sqrt{5}\right) + 3 + \sqrt{5} \ge 3 + \sqrt{5}$. *(Nhiều bạn ở Hà Nội, Phú Yên, Nam Định, Phú Thọ, Nghệ An, Đồng Tháp, Quảng Ngãi, Bến Tre, Cần Thơ có lời giải tốt).* — **Nguyễn Anh Dũng**

## Bài T9/459

*Chứng minh rằng với mọi số nguyên dương $n$ thì các số sau đây đều là số chính phương:*

$$10\left(\left[(4 + \sqrt{15})^n\right] + 1\right)\left(\left[(4 + \sqrt{15})^{n+1}\right] + 1\right) - 60,$$
$$6\left(\left[(4 + \sqrt{15})^n\right] + 1\right)\left(\left[(4 + \sqrt{15})^{n+1}\right] + 1\right) - 60,$$
$$15\left(\left[(4 + \sqrt{15})^n\right] + 1\right)^2 - 60,$$

*trong đó ký hiệu $[x]$ là số nguyên lớn nhất không vượt quá $x$.*

**Lời giải.** *(Theo bạn Dương Hồng Sơn, 11A9, THPT Dương Quảng Hàm, Văn Giang, Hưng Yên).*

Đặt $x_1 = 4 + \sqrt{15}$, $x_2 = 4 - \sqrt{15}$, $S_n = x_1^n + x_2^n$. Ta có $x_1 + x_2 = 8;\; x_1 x_2 = 1$. Từ đó chứng minh bằng quy nạp ta được $S_{n+2} = 8S_{n+1} - S_n$ $(1)$ với $S_0 = 2, S_1 = 8$.

Ta có $0 < 4 - \sqrt{15} < 1$ do đó $0 < (4 - \sqrt{15})^n < 1$. Vì $(4 + \sqrt{15})^n = S_n - (4 - \sqrt{15})^n$ nên suy ra $S_n - 1 < (4 + \sqrt{15})^n < S_n$ $(2)$.

Từ $(1)$ ta có $S_n \in \mathbb{Z}$. Từ $(2)$ suy ra $\left[(4 + \sqrt{15})^n\right] = S_n - 1$. Như vậy bài toán quy về chứng minh $10 S_n S_{n+1} - 60$, $6 S_n S_{n+1} - 60$ và $15 S_n^2 - 60$ là các số chính phương.

Từ $(1)$, bằng quy nạp ta dễ chứng minh được $S_n S_{n+2} - S_{n+1}^2 = 60$, suy ra $S_n S_{n+2} = S_{n+1}^2 + 60$ $(3)$. Từ $(1)$ ta có $S_n + S_{n+2} = 8S_{n+1}$ $(4)$.

Từ $(3)$ và $(4)$ suy ra $S_n$ và $S_{n+2}$ là các nghiệm nguyên của phương trình bậc hai $X^2 - 8S_{n+1}X + S_{n+1}^2 + 60 = 0$. Do đó $\Delta' = 16S_{n+1}^2 - S_{n+1}^2 - 60 = 15S_{n+1}^2 - 60$ phải là số chính phương (và kiểm tra trực tiếp cho $n = 1$: $15S_1^2 - 60 = 900 = 30^2$).

Lại có:

$$\begin{aligned}
10 S_n S_{n+1} - 60 &= 10 S_n S_{n+1} - (S_n S_{n+2} - S_{n+1}^2) = 10 S_n S_{n+1} - S_n(8S_{n+1} - S_n) + S_{n+1}^2 = (S_n + S_{n+1})^2, \quad (5) \\
6 S_n S_{n+1} - 60 &= 6 S_n S_{n+1} - (S_n S_{n+2} - S_{n+1}^2) = 6 S_n S_{n+1} - S_n(8S_{n+1} - S_n) + S_{n+1}^2 = (S_n - S_{n+1})^2. \quad (6)
\end{aligned}$$

Từ $(5), (6)$ và chú ý rằng $S_n \in \mathbb{Z},\; \forall n$ ta suy ra $10S_n S_{n+1} - 60$ và $6S_n S_{n+1} - 60$ là các số chính phương. $\blacksquare$

*(Nhiều bạn ở Nam Định, Phú Yên, Phú Thọ, Hà Nội, Long An có lời giải tốt).* — **Đặng Hùng Thắng**

## Bài T10/459

*Cho đa thức $f(x) = x^3 - 3x^2 + 1$.*

*a) Tìm số các nghiệm thực khác nhau của phương trình $f(f(x)) = 0$.*

*b) Gọi $\alpha$ là nghiệm thực dương lớn nhất của đa thức $f(x)$. Chứng minh rằng $[\alpha^{2020}]$ chia hết cho $17$ (ký hiệu $[x]$ biểu thị phần nguyên của $x$).*

**Lời giải.**

a) Do $f(x)$ liên tục trên $\mathbb{R}$ và $f(-1) = -3 < 0$, $f(0) = 1 > 0$, $f(1) = -1 < 0$, $f(3) = 1 > 0$ nên $f(x)$ có ba nghiệm phân biệt $\alpha, \beta, \gamma$ thỏa mãn $-1 < \gamma < 0 < \beta < 1 < \alpha < 3$.

Ta có bảng biến thiên của hàm $f(x)$:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/463/figures/t10-459-bbt.svg' | relative_url }}" alt="Bảng biến thiên của f(x) = x^3 - 3x^2 + 1">
</figure>

Ta có $f(f(x)) = 0 \Leftrightarrow \left[\begin{aligned} f(x) &= \alpha \\ f(x) &= \beta \\ f(x) &= \gamma. \end{aligned}\right.$

Từ bảng biến thiên ta thấy PT $f(x) = \gamma$ có 3 nghiệm phân biệt, PT $f(x) = \beta$ có 3 nghiệm phân biệt, PT $f(x) = \alpha$ có duy nhất một nghiệm. Rõ ràng các nghiệm này đôi một phân biệt nên PT $f(f(x)) = 0$ có $7$ nghiệm phân biệt.

b) Ta có $\gamma \in (-1; 0)$, $\beta \in (0; 1)$ và dễ thấy $\alpha$ không những thuộc khoảng $(1; 3)$ mà còn thuộc khoảng chặt hơn $(2\sqrt{2}; 3)$.

Đặt $S_n = \alpha^n + \beta^n + \gamma^n$ thì $S_0 = S_1 = 3, S_2 = 9$, và ta có:

$$S_{n+3} = \alpha^{n+3} + \beta^{n+3} + \gamma^{n+3} = \alpha^n(3\alpha^2 - 1) + \beta^n(3\beta^2 - 1) + \gamma^n(3\gamma^2 - 1) = 3S_{n+2} - S_n.$$

Do đó dãy $\{S_n\}$ là dãy các số nguyên. Xét dãy $S_n \pmod{17}$, ta có: $S_0 \equiv 3$, $S_1 \equiv 3$, $S_2 \equiv 9$, $S_3 \equiv 7$, $S_4 \equiv 1$, $S_5 \equiv 11$, $S_6 \equiv 9$, $S_7 \equiv 9$, $S_8 \equiv 16$, $S_9 \equiv 5$, $S_{10} \equiv 6$, $S_{11} \equiv 2$, $S_{12} \equiv 1$, $S_{13} \equiv 14$, $S_{14} \equiv 6$, $S_{15} \equiv 0$, $S_{16} \equiv 3$, $S_{17} \equiv 3$, $S_{18} \equiv 9, \dots$

Suy ra dãy $\{S_n\}$ có chu kỳ $16$ khi chia cho $17$, nghĩa là $S_{n+16} \equiv S_n \pmod{17}$.

Từ đó $S_{2020} = S_{16 \cdot 126 + 4} \equiv S_4 \equiv 1 \pmod{17}$. Suy ra $\alpha^{2020} + \beta^{2020} + \gamma^{2020} \equiv 1 \pmod{17}$.

Mặt khác ta có $\gamma \in (-1; 0)$, $\beta \in (0; 1)$, $\alpha \in (2\sqrt{2}; 3)$, nên:

$$0 < \beta^{2020} + \gamma^{2020} < \beta^2 + \gamma^2 = 9 - \alpha^2 < 9 - (2\sqrt{2})^2 = 1.$$

Vậy $[\alpha^{2020}] = S_{2020} - 1 \equiv 0 \pmod{17}$ hay $[\alpha^{2020}] \vdots 17$. $\blacksquare$

*(Tuyên dương các bạn ở Hà Nội, Hưng Yên, Khánh Hòa, Phú Yên).* — **Trần Hữu Nam**

## Bài T11/459

*Cho dãy số $(u_n)$ có $u_1 = 2, u_2 = 20, u_3 = 56$, $u_{n+3} = 7u_{n+2} - 11u_{n+1} + 5u_n - 3 \cdot 2^n$ với mọi $n \in \mathbb{N}^*$. Tìm số dư khi chia $u_{2011}$ cho $2011$.*

**Lời giải.** *(Theo đa số các bạn)* Đặt $u_n - 2^n = v_n$, ta thu được dãy mới $v_1 = 0, v_2 = 16, v_3 = 48$ và:

$$v_{n+3} = 7v_{n+2} - 11v_{n+1} + 5v_n,\; \forall n \in \mathbb{N}^* \Leftrightarrow v_{n+3} - 2v_{n+2} + v_{n+1} = 5(v_{n+2} - 2v_{n+1} + v_n),\; \forall n \in \mathbb{N}^*.$$

Đặt $v_{n+2} - 2v_{n+1} + v_n = x_n$, ta thu được $x_1 = 16$, $x_{n+1} = 5x_n,\; \forall n \in \mathbb{N}^*$ nên $(x_n)$ là cấp số nhân và $x_n = 16 \cdot 5^{n-1}$. Suy ra $v_{n+2} - 2v_{n+1} + v_n = 16 \cdot 5^{n-1},\; \forall n \in \mathbb{N}^*$.

Đặt $v_n - 5^{n-1} = y_n$, ta thu được $y_1 = -1, y_2 = 11$ và $y_{n+2} - 2y_{n+1} + y_n = 0,\; \forall n \in \mathbb{N}^* \Leftrightarrow y_{n+2} - y_{n+1} = y_{n+1} - y_n \Leftrightarrow y_{n+1} - y_n = 12 \Leftrightarrow y_n = -1 + 12(n - 1) = 12n - 13,\; \forall n \in \mathbb{N}^*$.

Do đó $v_n = 5^{n-1} + y_n = 5^{n-1} + 12n - 13$ và $u_n = 2^n + 5^{n-1} + 12n - 13,\; \forall n \in \mathbb{N}^*$.

Áp dụng định lí nhỏ Fermat với số nguyên tố $p = 2011$, ta thu được:

$$2^{2010} = 2^{2011-1} \equiv 1 \pmod{2011},\quad 5^{2010} = 5^{2011-1} \equiv 1 \pmod{2011}.$$

Suy ra $u_{2011} = 2^{2011} + 5^{2010} + 12 \cdot 2011 - 13 \equiv 2 + 1 - 13 = -10 \equiv 2001 \pmod{2011}$.

*Kết luận:* Vậy số dư khi chia $u_{2011}$ cho $2011$ là $2001$. $\blacksquare$

*(Rất nhiều bạn ở các tỉnh thành trên cả nước có lời giải đúng).* — **Nguyễn Văn Mậu**

## Bài T12/459

*Cho $\triangle ABC$ và đường thẳng $d$ bất kỳ. Gọi $A_1, B_1, C_1$ lần lượt là hình chiếu của $A, B, C$ trên $d$. Khi đó các đường thẳng qua $A_1$ và vuông góc với $BC$, qua $B_1$ và vuông góc với $AC$, qua $C_1$ và vuông góc với $AB$ đồng quy tại một điểm và điểm này được gọi là cực trực giao của đường thẳng $d$ đối với $\triangle ABC$. Chứng minh rằng trong một tam giác, đường thẳng Simson ứng với một điểm nằm trên đường tròn ngoại tiếp thì chia đôi đoạn thẳng nối điểm đó và cực trực giao của đường thẳng này đối với tam giác đã cho.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/463/figures/t12-459.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T12/459">
</figure>

Gọi $P$ là điểm thuộc đường tròn ngoại tiếp tam giác $ABC$; $d$ là đường thẳng Simson của $P$ đối với tam giác $ABC$; $d'$ là đường thẳng qua $P$ song song với $d$; $A_1, B_1, C_1$ theo thứ tự là giao điểm của $d$ và $BC, CA, AB$; $A_2, B_2, C_2$ theo thứ tự là hình chiếu của $A, B, C$ trên $d$; $A_3, B_3, C_3$ theo thứ tự là hình chiếu của $A, B, C$ trên $d'$.

Dễ thấy $P, B, A_1, B_3, C_1$ cùng thuộc một đường tròn (đường kính $BP$). Kết hợp với $A_1 C_1 \equiv d \parallel d' \equiv PB_3$, suy ra $PA_1 C_1 B_3$ là hình thang cân với hai đáy là $A_1 C_1$ và $PB_3$.

Tương tự $PA_1 B_1 C_3$ là hình thang cân với hai đáy là $A_1 B_1$ và $PC_3$.

Vậy $B_1 C_1 B_3 C_3$ là hình bình hành. Từ đó, chú ý rằng $C_2 B_2 B_3 C_3$ là hình chữ nhật, suy ra $\overrightarrow{B_1 C_1} = \overrightarrow{C_3 B_3} = \overrightarrow{C_2 B_2}$. Do đó $B_1 B_2$ và $C_1 C_2$ có cùng trung điểm.

Tương tự $C_1 C_2$ và $A_1 A_2$ có cùng trung điểm. Gọi $K$ là trung điểm chung của $A_1 A_2, B_1 B_2, C_1 C_2$; $Q$ là điểm đối xứng của $P$ qua $K$.

Đương nhiên $QA_1 PA_2, QB_1 PB_2, QC_1 PC_2$ là các hình bình hành. Từ đó, chú ý rằng $PA_1, PB_1, PC_1$ theo thứ tự vuông góc với $BC, CA, AB$, suy ra $QA_2, QB_2, QC_2$ theo thứ tự vuông góc với $BC, CA, AB$. Nói cách khác $Q$ là cực trực giao của $d$ đối với tam giác $ABC$.

Kết hợp với $K$ thuộc $d$, suy ra đpcm. $\blacksquare$

*Nhận xét.* Bài toán này khá khó, số bạn tham gia giải không nhiều. Trừ bạn Ngô Quang Dương (12A2, THPT chuyên KHTN, ĐHQG Hà Nội), tất cả các bạn khác đều không khắc phục được tình trạng phép chứng minh phụ thuộc hình vẽ. *(Nêu tên các bạn có lời giải tương đối tốt ở Hà Nội, Phú Thọ, Bắc Ninh, Thanh Hóa, Nghệ An, Long An).* — **Nguyễn Minh Hà**

## Bài L1/459

*Đặt điện áp $u = U_0 \cos \omega t$ (với $U_0$ không đổi, $\omega = 314\text{ rad/s}$) vào hai đầu một đoạn mạch gồm tụ điện $C$ mắc nối tiếp với biến trở $R$. Biết $\dfrac{1}{U_R^2} = \dfrac{2}{U_0^2} + \dfrac{2}{U_0^2 \omega^2 C^2} \cdot \dfrac{1}{R^2}$, với $U_R$ là điện áp giữa hai đầu $R$. Dựa vào đồ thị dưới đây hãy tính giá trị điện dung $C$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/463/figures/l1-459-dothi.svg' | relative_url }}" alt="Đồ thị phụ thuộc của 1/U_R^2 theo 10^-6/R^2">
</figure>

**Lời giải.** Ta có:

$$U_R = RI = \frac{RU_0}{\sqrt{2}\sqrt{R^2 + Z_C^2}} \Rightarrow U_R\sqrt{R^2 + Z_C^2} = \frac{RU_0}{\sqrt{2}} \Rightarrow U_R^2(R^2 + Z_C^2) = \frac{R^2 U_0^2}{2}$$

$$\Rightarrow \frac{U_0^2}{2} = U_R^2\left(1 + \frac{Z_C^2}{R^2}\right) \Rightarrow \frac{1}{U_R^2} = \frac{2}{U_0^2}\left(1 + \frac{1}{\omega^2 C^2 R^2}\right) \Rightarrow \frac{1}{U_R^2} = \frac{2}{U_0^2 \omega^2 C^2} \cdot \frac{1}{R^2} + \frac{2}{U_0^2}.$$

Đặt $y = \dfrac{1}{U_R^2}$; $X = \dfrac{1}{R^2}$; $a = \dfrac{2}{U_0^2 \omega^2 C^2}$; $b = \dfrac{2}{U_0^2}$. Khi đó $y = aX + b$, đồ thị của $y$ là đường thẳng. Theo đồ thị ở đề bài ta có:

- Khi $\dfrac{1}{U_R^2} = 0,0015$ thì $\dfrac{10^{-6}}{R^2} = 0$, suy ra $b = \dfrac{2}{U_0^2} = 0,0015$.
- Khi $\dfrac{1}{U_R^2} = 0,0095$ thì $\dfrac{10^{-6}}{R^2} = 2,00$, suy ra:

$$0,0095 = 0,0015 + \frac{0,0015}{314^2 C^2} \cdot 2 \cdot 10^6 \Rightarrow C = \sqrt{\frac{0,0015 \cdot 2 \cdot 10^{-6}}{314^2 \cdot (0,0095 - 0,0015)}} \cdot 10^6 \approx 1,95 \cdot 10^{-6}\text{ F} = 1,95\text{ }\mu\text{F}. \;\blacksquare$$

*(Các bạn ở Nam Định, Đồng Nai, Bình Phước, Hà Nội, Hưng Yên có lời giải đúng).* — **Đinh Thị Thái Quỳnh**

## Bài L2/459

*Một vật nhỏ bắt đầu trượt xuống trên mặt của nêm đang nằm yên trên mặt bàn nằm ngang như hình vẽ dưới đây. Nêm có góc nghiêng $\alpha$, vật có khối lượng $m$, nêm có khối lượng $M$. Bỏ qua ma sát giữa nêm và mặt bàn. Hãy tìm vận tốc của nêm đối với bàn tại thời điểm vật $m$ có:*

*a) vận tốc $\vec{v}$ đối với nêm.*

*b) vận tốc $\vec{v}_0$ đối với bàn.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/463/figures/l2-459-nem.svg' | relative_url }}" alt="Hình vẽ vật nhỏ trượt trên mặt nêm">
</figure>

**Lời giải.** Gọi vận tốc của nêm đối với bàn là $\vec{v}_1$, vận tốc của vật đối với nêm và với bàn lần lượt là $\vec{v}$ và $\vec{v}_0$.

a) Ta có $\vec{v}_0 = \vec{v} + \vec{v}_1 \Rightarrow v\cos\alpha = v_{0x} + v_1$ $(1)$.

Bảo toàn động lượng theo phương ngang: $mv_{0x} = Mv_1$ $(2)$.

Từ $(1)$ và $(2)$ suy ra $v_1 = \dfrac{v\cos\alpha}{M/m + 1}$.

b) Ta có $\vec{v}_0 = \vec{v} + \vec{v}_1 \Rightarrow v_{0y} = (v_{0x} + v_1)\tan\alpha$ $(3)$.

Bảo toàn động lượng theo phương ngang: $mv_{0x} = Mv_1$ $(4)$. Mặt khác: $v_0^2 = v_{0x}^2 + v_{0y}^2$ $(5)$.

Từ $(3), (4)$ và $(5)$ suy ra:

$$v_1 = \frac{m}{M\sqrt{\left(1 + \dfrac{m}{M}\right)^2 \tan^2\alpha + 1}} v_0. \;\blacksquare$$

*(Các bạn ở Hà Nội, Nam Định, Hà Tĩnh có lời giải đúng).* — **Nguyễn Xuân Quang**
