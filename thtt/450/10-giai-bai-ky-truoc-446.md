---
layout: thtt_article
title: "Giải bài kì trước (Các bài của Số 446)"
slug: "10-giai-bai-ky-truoc-446"
section: "Giải bài kì trước"
author: "Nhiều tác giả"
issue: 450
month: "12"
year: 2014
magazine_pages: "18–25"
pages: "18–25"
lang: vi
permalink: /thtt/450/10-giai-bai-ky-truoc-446/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/450/photos/header-giai-bai-ky-truoc.webp' | relative_url }}" alt="Giải bài kỳ trước">
</figure>

## Bài T1/446 (Lớp 6)

*Tìm tất cả các số nguyên tố $p, q, r$ thỏa mãn phương trình: $(p + 1)(q + 2)(r + 3) = 4pqr$.*

**Lời giải.** Giả sử có các số nguyên tố $p, q, r$ thỏa mãn $(p + 1)(q + 2)(r + 3) = 4pqr$ (1). Xét ba trường hợp của $r$:
- **a) $r = 2$:** (1) $\Leftrightarrow 5(p + 1)(q + 2) = 8pq$ (2). Vì $(5, 8) = 1$ nên $p = 5$ hoặc $q = 5$.
  - $p = 5 \Rightarrow q = 6$ (loại).
  - $q = 5 \Rightarrow p = 7$ (thỏa mãn).
- **b) $r = 3$:** (1) $\Leftrightarrow (p + 1)(q + 2) = 2pq \Leftrightarrow (p - 1)(q - 2) = 4$. Do $p, q$ nguyên tố nên $q - 2 \notin \{2; 4\}$, suy ra $q - 2 = 1 \Rightarrow q = 3,\, p = 5$ (thỏa mãn).
- **c) $r > 3$:** Từ (1) có $4pqr = (p + 1)(q + 2)(r + 3) < 2r(p + 1)(q + 2) \Rightarrow (p - 1)(q - 2) < 4$, suy ra $p < 5 \Rightarrow p \in \{2; 3\}$.
  - $p = 2$: $3(q + 2)(r + 3) = 8qr$. Vì $(3, 8) = 1$ và $r > 3$ nên $q = 3 \Rightarrow r = 5$ (thỏa mãn).
  - $p = 3$: $(q + 2)(r + 3) = 3qr \Leftrightarrow (q - 1)(2r - 3) = 9$. Vì $2r - 3 > 3$ nên $2r - 3 = 9 \Rightarrow r = 6$ (loại).

Vậy phương trình có ba nghiệm $(p; q; r)$ là $(7; 5; 2),\, (5; 3; 3)$ và $(2; 3; 5)$. $\square$

*Nhận xét:* Các bạn ở Vĩnh Phúc, Nghệ An, Phú Thọ, Quảng Ngãi có lời giải đúng.
— **VIỆT HẢI**

## Bài T2/446 (Lớp 7)

*Cho tam giác $ABC$ có $\widehat{A} = 75^\circ, \widehat{B} = 45^\circ$. Trên cạnh $AB$ lấy điểm $D$ sao cho $\widehat{ACD} = 45^\circ$. Chứng minh rằng $DA = 2DB$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/450/figures/fig-10-t2-446.svg' | relative_url }}" alt="Hình vẽ Bài T2/446">
  <figcaption>Hình vẽ Bài T2/446</figcaption>
</figure>

**Lời giải.** Từ giả thiết suy ra $\widehat{ACB} = 60^\circ,\, \widehat{BCD} = 15^\circ,\, \widehat{ADC} = 60^\circ$.
Hạ $AH \perp DC$ ($H \in DC$). Tam giác $HAC$ vuông cân tại $H$ nên $\widehat{HCA} = \widehat{HAC} = 45^\circ$ và $HA = HC$, suy ra $\widehat{HAD} = 30^\circ$. Trong tam giác vuông $AHD$ có $HD = \dfrac{1}{2}AD$ hay $AD = 2HD$ (1).

Ta chứng minh $HB = HA = HC$. Giả sử $HB > HA = HC$, khi đó trong $\triangle HAB$ có $\widehat{HBA} < \widehat{HAB}$, trong $\triangle HBC$ có $\widehat{HBC} < \widehat{HCB}$. Cộng lại suy ra $\widehat{ABC} < \widehat{HAB} + \widehat{HCB} = 30^\circ + 15^\circ = 45^\circ$, vô lí. Tương tự không thể có $HB < HA$.
Vậy $HB = HA = HC$, suy ra $\widehat{HBC} = \widehat{HCB} = 15^\circ \Rightarrow \widehat{DHB} = 30^\circ = \widehat{DBH} \Rightarrow \triangle DHB$ cân tại $D$, tức $DB = DH$ (2).
Từ (1) và (2) suy ra $AD = 2DB$ (đpcm). $\square$

*Nhận xét:* Nhiều bạn ở Phú Thọ, Thanh Hóa, Nghệ An, Hà Tĩnh, Quảng Ngãi có lời giải tốt.
— **NGUYỄN XUÂN BÌNH**

## Bài T3/446

*Giải hệ phương trình:*
$$\begin{cases} \sqrt{x + y + 2} + x + y = 2(x^2 + y^2) \qquad (1) \\ \dfrac{1}{x} + \dfrac{1}{y} = \dfrac{1}{x^2} + \dfrac{1}{y^2} \qquad (2) \end{cases}$$

**Lời giải.** ĐK: $x + y \ge -2;\, xy \ne 0$ $(*)$.
Từ (2) $\Leftrightarrow xy(x + y) = x^2 + y^2$. Thay vào (1):
$$\sqrt{x + y + 2} = (x + y)(2xy - 1) \Leftrightarrow \begin{cases} x + y + 2 = (x + y)^2(2xy - 1)^2 \quad (3) \\ (x + y)(2xy - 1) \ge 0 \quad (**) \end{cases}$$
Biến đổi (3) bằng cách thay $(x + y)^2 = x^2 + y^2 + 2xy = xy(x + y + 2)$:
$$(x + y + 2)\left[xy(4x^2 y^2 - 4xy + 1) - 1\right] = 0 \Leftrightarrow (x + y + 2)(xy - 1)(4x^2 y^2 + 1) = 0.$$
- Nếu $x + y = -2$: (1) $\Leftrightarrow -2 = 2(x^2 + y^2)$ (vô nghiệm).
- Nếu $xy = 1$: (1) $\Leftrightarrow \sqrt{x + y + 2} = x + y \Leftrightarrow x + y = 2$.
Giải $\begin{cases} xy = 1 \\ x + y = 2 \end{cases}$ được $x = y = 1$ (thỏa mãn ĐK). Vậy HPT có nghiệm $(x; y) = (1; 1)$.

*Nhận xét:* Nhiều bạn trên cả nước giải đúng và mạch lạc.
— **NGUYỄN ANH QUÂN**

## Bài T4/446

*Cho tam giác $ABC$ có $(I), (J)$ lần lượt là đường tròn nội tiếp, đường tròn bàng tiếp của góc $A$. Đường tròn $(J)$ lần lượt tiếp xúc với các đường thẳng $BC, CA, AB$ tại $D, E, F$. Đường thẳng $JD$ cắt đường thẳng $EF$ tại $N$. Đường thẳng qua $I$ và vuông góc với đường thẳng $BC$ cắt đường thẳng $AN$ tại $P$. Gọi $M$ là trung điểm của $BC$. Chứng minh rằng $MN = MP$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/450/figures/fig-10-t4-446.svg' | relative_url }}" alt="Hình vẽ Bài T4/446">
  <figcaption>Hình vẽ Bài T4/446</figcaption>
</figure>

**Lời giải.**

*Cách 1.* Gọi $K = AJ \cap BC$.
- Tứ giác $AEJF$ nội tiếp $\Rightarrow \widehat{NEJ} = \widehat{KAB} = \widehat{KAC}$ (1).
- Tứ giác $JECD$ nội tiếp $\Rightarrow \widehat{ACK} = \widehat{NJE}$ (2).
Từ (1) và (2) suy ra $\triangle NJE \sim \triangle KCA \Rightarrow \dfrac{NE}{JE} = \dfrac{AK}{AC}$ (3). Tương tự $\dfrac{NF}{JF} = \dfrac{AK}{AB}$ (4).
Từ (3) và (4) suy ra $\dfrac{NE}{NF} = \dfrac{AB}{AC}$.
Gọi $M' = AN \cap BC$, xét tỉ số diện tích:
$$\frac{M'B}{M'C} = \frac{S_{ABM'}}{S_{ACM'}} = \frac{AB \cdot AM'}{AN \cdot AF}\cdot\frac{NF}{NE}\cdot\frac{AN \cdot AE}{AC \cdot AM'} = \frac{AB}{AC}\cdot\frac{NF}{NE} = 1 \Rightarrow M' \equiv M.$$
Mặt khác do $MH = MD = \dfrac{|AB - AC|}{2}$ ($H$ là tiếp điểm của $(I)$ trên $BC$), suy ra $\triangle PHM = \triangle NDM$ (g.c.g), dẫn tới $MN = MP$.

*Cách 2.* Qua $N$ kẻ đường thẳng song song với $BC$ cắt $AB, AC$ tại $Q, L$. Dễ thấy $JN \perp QL$. Các tứ giác $JNQF, JNEL$ nội tiếp nên $\widehat{JQL} = \widehat{JFN} = \widehat{JEN} = \widehat{JLQ} \Rightarrow \triangle JQL$ cân tại $J \Rightarrow N$ là trung điểm $QL$. Do $BC \parallel QL$ nên $AN$ đi qua trung điểm $M$ của $BC$, suy ra $MN = MP$ như Cách 1. $\square$

*Nhận xét:* Có 10 bạn ở Thanh Hóa, Phú Thọ, Vĩnh Yên giải đúng.
— **NGUYỄN THANH HỒNG**

## Bài T5/446

*Giải phương trình nghiệm nguyên $x^3 = 4y^3 + x^2 y + y + 13$ (1).*

**Lời giải.**

*Cách 1.* Đặt $x = 2y + k$ ($k \in \mathbb{Z}$), thay vào (1) được:
$$8ky^2 + (5k^2 - 1)y + k^3 - 13 = 0 \tag{2}$$
- $k = 0 \Rightarrow y = -13,\, x = -26$.
- $k \ne 0$: xét biệt thức $\Delta = (5k^2 - 1)^2 - 32k(k^3 - 13) = -7k^4 - 10k^2 + 416k + 1$.
  - Với $k \ge 4$ hoặc $k \le -1$ ta đều có $\Delta < 0$.
  - Với $k = 1$: $8y^2 + 4y - 12 = 0 \Rightarrow y = 1 \Rightarrow x = 3$.
  - Với $k = 2$: $\Delta = 681$; với $k = 3$: $\Delta = 592$ (đều không chính phương).

*Cách 2.* Viết lại (1) thành $(x - 2y)(x^2 + xy + 2y^2) = y + 13$.
- $y = -13 \Rightarrow x = -26$.
- $y \ne -13$: suy ra $|y + 13| \ge x^2 + xy + 2y^2 = \left(x + \dfrac{y}{2}\right)^2 + \dfrac{7y^2}{4} \ge \dfrac{7y^2}{4} \Rightarrow y \in \{-2, -1, 0, 1, 2, 3\}$. Thử trực tiếp chỉ được $y = 1, x = 3$.
Vậy phương trình có hai nghiệm nguyên $(-26; -13)$ và $(3; 1)$. $\square$

*Nhận xét:* Các bạn ở Phú Thọ, Thanh Hóa, Quảng Bình, Quảng Ngãi có lời giải tốt.
— **PHẠM THỊ BẠCH NGỌC**

## Bài T6/446

*Cho $f(x) = \dfrac{4^{x+2}}{4^x + 2}$. Tính $S = f(0) + f\left(\dfrac{1}{2014}\right) + f\left(\dfrac{2}{2014}\right) + \dots + f\left(\dfrac{2013}{2014}\right) + f(1)$.*

**Lời giải.** Nhận thấy $f(1 - x) = \dfrac{4^{3-x}}{4^{1-x} + 2} = \dfrac{32}{4^x + 2}$, nên $f(x) + f(1 - x) = \dfrac{16(4^x + 2)}{4^x + 2} = 16$ (1).
Ghép cặp đối xứng:
$$S = \bigl(f(0) + f(1)\bigr) + \left(f\left(\frac{1}{2014}\right) + f\left(\frac{2013}{2014}\right)\right) + \dots + \left(f\left(\frac{1006}{2014}\right) + f\left(\frac{1008}{2014}\right)\right) + f\left(\frac{1007}{2014}\right).$$
Có $1007$ cặp bằng $16$ và số hạng giữa $f(1/2) = 8$, nên $S = 1007 \cdot 16 + 8 = 16\,120$. $\square$

*Nhận xét:* Nhiều bạn trên cả nước có bài giải tốt.
— **NGUYỄN ANH DŨNG**

## Bài T7/446

*Cho tứ diện $ABCD$. Gọi $d_1, d_2, d_3$ lần lượt là khoảng cách giữa các cặp cạnh đối diện $AB$ và $CD$, $AC$ và $BD$, $AD$ và $BC$. Chứng minh rằng: $V_{ABCD} \ge \dfrac{1}{3}d_1 d_2 d_3$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/450/figures/fig-10-t7-446.svg' | relative_url }}" alt="Hình vẽ Bài T7/446">
  <figcaption>Hình vẽ Bài T7/446</figcaption>
</figure>

**Lời giải.** Ngoại tiếp tứ diện $ABCD$ bởi hình hộp xiên $AEDF.MBNC$ thể tích $V$. Dễ thấy $V_{BAED} = V_{DBNC} = V_{CDAF} = V_{MABC} = \dfrac{1}{6}V$, suy ra $V_{ABCD} = V - \dfrac{4}{6}V = \dfrac{1}{3}V$ (1).
Mặt khác:
$$V = S_{BMCN} \cdot d((AEDF); (MBNC)) = S_{BMCN} \cdot d_3 = BN \cdot d(M; BN) \cdot d_3$$
$$\ge BN \cdot d(M; (EDNB)) \cdot d_3 = BN \cdot d((AMCF); (EDNB)) \cdot d_3 = BN \cdot d_2 \cdot d_3 \ge d((AEBM); (FDNC)) \cdot d_2 \cdot d_3 = d_1 d_2 d_3 \tag{2}$$
Từ (1) và (2) suy ra $V_{ABCD} \ge \dfrac{1}{3}d_1 d_2 d_3$. Đẳng thức xảy ra khi $AEDF.MBNC$ là hình hộp chữ nhật, tức $ABCD$ là tứ diện gần đều. $\square$

*Nhận xét:* Hai bạn Trần Mạnh Hùng (Hà Nội) và Đặng Thanh Huy (Quảng Ngãi) có lời giải tốt.
— **HỒ QUANG VINH**

## Bài T8/446

*Cho $n$ số thực dương $a_1, a_2, \dots, a_n$ ($n \ge 2$) thỏa mãn $\dfrac{1}{a_1} + \dfrac{1}{a_2} + \dots + \dfrac{1}{a_n} = 1$. Chứng minh rằng:*
$$a_1^{a_2} + a_2^{a_3} + \dots + a_{n-1}^{a_n} + a_n^{a_1} + a_1 + a_2 + \dots + a_n > n^3 + n.$$

**Lời giải.** Từ giả thiết suy ra $a_k > 1$ với mọi $k$ và $1 = \sum \dfrac{1}{a_k} \ge n\sqrt[n]{\dfrac{1}{a_1 a_2 \dots a_n}} \Rightarrow a_1 a_2 \dots a_n \ge n^n$ (2).
Áp dụng bất đẳng thức Bernoulli $a^b + b - 1 > ab$ ($\forall a, b > 1$):
$$a_1^{a_2} + a_2 > a_1 a_2 + 1, \quad \dots, \quad a_n^{a_1} + a_1 > a_n a_1 + 1.$$
Cộng $n$ bất đẳng thức lại được $\text{VT} > a_1 a_2 + a_2 a_3 + \dots + a_n a_1 + n$ (3).
Theo BĐT Cauchy và (2): $a_1 a_2 + \dots + a_n a_1 \ge n\sqrt[n]{(a_1 a_2 \dots a_n)^2} \ge n \cdot n^2 = n^3$ (4).
Từ (3) và (4) suy ra đpcm. $\square$

*Nhận xét:* Nhiều bạn trên cả nước có lời giải đúng.
— **NGUYỄN VĂN MẬU**

## Bài T9/446

*Giả sử $T$ là tập hợp gồm $n$ phần tử. Xét các tập con khác nhau của $T$ sao cho mỗi tập con này có ba phần tử và không có hai tập con nào rời nhau. Hãy tìm số lớn nhất các tập con khác nhau của $T$.*

**Lời giải.** *(Theo bạn Vũ Bá Sang, 11 Toán 1, THPT chuyên Nguyễn Huệ, Hà Nội)*
Gọi $k(n)$ là số lớn nhất cần tìm.
- Với $1 \le n < 3$: $k(n) = 0$.
- Với $3 \le n \le 5$: mọi tập con 3 phần tử đều giao nhau nên $k(n) = C_n^3$.
- Với $n \ge 6$: chọn tất cả $C_{n-1}^2$ tập 3 phần tử chứa phần tử $1$ cho thấy $k(n) \ge C_{n-1}^2 = \dfrac{(n - 1)(n - 2)}{2}$.

Ta chứng minh $k(n) \le C_{n-1}^2$ bằng quy nạp theo $n \ge 6$ (với $n = 6$ kiểm tra trực tiếp). Giả sử $\mathcal{S}$ là họ tập con thỏa mãn, với $A = \{1, 2, 3\} \in \mathcal{S}$. Nếu mọi tập thuộc $\mathcal{S}$ chứa ít nhất 2 phần tử của $A$ thì $|\mathcal{S}| \le 1 + 3(n - 3) < C_{n-1}^2$ ($n \ge 7$). Ngược lại, tồn tại $B = \{1, 4, 5\} \in \mathcal{S}$. Nếu mọi tập đều chứa $1$ thì $|\mathcal{S}| \le C_{n-1}^2$; nếu tồn tại $C = \{2, 4, 6\} \in \mathcal{S}$ không chứa $1$, chú ý $C_{n-1}^2 - C_{n-2}^2 = n - 2$. Khi $n \ge 8$, bất kỳ phần tử nào (ví dụ $7$) thuộc nhiều nhất 6 tập giao cả $A, B, C$ ($\{1,2,7\}, \{1,4,7\}, \{1,6,7\}, \{2,4,7\}, \{2,5,7\}, \{3,4,7\}$), mà $6 \le n - 2$, nên bỏ phần tử $7$ và dùng giả thiết quy nạp ta có đpcm. Với $n = 7$ lập luận tương tự cho phần tử $6$.

Vậy $k(n) = \begin{cases} 0 & \text{khi } 1 \le n < 3 \\ C_n^3 & \text{khi } 3 \le n \le 5 \\ C_{n-1}^2 & \text{khi } n \ge 6. \end{cases}$ $\square$

*Nhận xét:* Chỉ có 3 bạn tham gia và duy nhất bạn Sang giải đúng.
— **ĐẶNG HÙNG THẮNG**

## Bài T10/446

*Cho $p$ là một số nguyên tố. Tìm tất cả các đa thức $f(x)$ với hệ số nguyên sao cho với mọi số nguyên dương $n$, $f(n)$ là ước của $p^n - 1$.*

**Lời giải.** Kí hiệu $A$ là tập tất cả các ước nguyên của $p - 1$. Mọi đa thức hằng $f(x) \equiv b$ ($b \in A$) đều thỏa mãn vì $p^n - 1 \mathrel{\vdots} (p - 1) \mathrel{\vdots} b$.
Giả sử phản chứng tồn tại đa thức $f(x)$ bậc dương thỏa mãn bài toán. Với mọi $n \in \mathbb{N}^*$ và ước nguyên tố $q$ bất kì của $f(n)$, ta có $f(n + q) \equiv f(n) \equiv 0 \pmod q$. Suy ra $p^n - 1$ và $p^{n+q} - 1$ đều chia hết cho $q$, dẫn đến $p^n(p^q - 1) \mathrel{\vdots} q \Rightarrow p^q - 1 \mathrel{\vdots} q$. Theo Định lí Fermat nhỏ $p^q \equiv p \pmod q$, suy ra $p - 1 \mathrel{\vdots} q$ (1).

Chọn $n \in \mathbb{N}^*$ sao cho $n - 1 \mathrel{\vdots} (p - 1)$. Có vô hạn số $n$ như vậy, trong khi $A$ hữu hạn và $\deg f \ge 1$, nên tồn tại $n$ sao cho $f(n) \notin A$. Mặt khác $p^n - 1 = (p - 1)B$ với $B = p^{n-1} + \dots + p + 1 \equiv n \equiv 1 \pmod{p - 1} \Rightarrow (p - 1, B) = 1$. Do $f(n) \notin A$ nên tồn tại ước nguyên tố $q$ của $f(n)$ mà $q \mid B$, suy ra $q \nmid (p - 1)$, mâu thuẫn với (1). $\square$

*Nhận xét:* Ba bạn Nguyễn Việt Anh (Hà Nội), Trần Hậu Mạnh Cường (Hà Tĩnh) và Mai Tiến Luật (Bình Định) giải đúng.
— **NGUYỄN MINH ĐỨC**

## Bài T11/446

*Kí hiệu $[a]$ là số nguyên lớn nhất không vượt quá $a$. Cho $x, y$ là các số thực dương thỏa mãn $[x]\cdot[y] = 30^4$. Tìm giá trị lớn nhất và nhỏ nhất của biểu thức $P = [x[x]] + [y[y]]$.*

**Lời giải.** Do $[x][y] = 30^4$ và $x, y > 0$ nên $[x], [y] \ge 1$. Ta có:
$$P = [([x] + \{x\})[x]] + [([y] + \{y\})[y]] = [x]^2 + [\{x\}[x]] + [y]^2 + [\{y\}[y]] \ge 2[x][y] = 2\cdot 30^4.$$
Dấu bằng xảy ra $\Leftrightarrow [x] = [y] = 30^2$ và $0 \le \{x\}, \{y\} < \dfrac{1}{30^2}$, tức $x, y \in \left[30^2;\, 30^2 + \dfrac{1}{30^2}\right)$.

Mặt khác, dùng $n[\alpha] \le [n\alpha] \le n[\alpha] + n - 1$:
$$P \le [x]^2 + [x] - 1 + [y]^2 + [y] - 1 = [x]^2 + [y]^2 + [x] + [y] - 2.$$
Do $[x] \ge 1,\, [y] \ge 1$ nên $[x] + [y] \le [x][y] + 1 = 30^4 + 1$ và $[x]^2 + [y]^2 \le [x]^2[y]^2 + 1 = 30^8 + 1$, suy ra $P \le 30^8 + 30^4$.
Dấu bằng xảy ra $\Leftrightarrow x \in [1; 2),\, y \in \left[30^4 + 1 - \dfrac{1}{30^4};\, 30^4 + 1\right)$ hoặc ngược lại.
Vậy $\max P = 30^8 + 30^4$, $\min P = 2 \cdot 30^4$. $\square$

*Nhận xét:* Nhiều bạn ở Hà Nội, Thái Nguyên, Yên Bái, Nam Định, Nghệ An, Long An có lời giải tốt.
— **TRẦN HỮU NAM**

## Bài T12/446

*Cho tam giác $ABC$. $E, F$ lần lượt thuộc các đoạn $CA, AB$ sao cho $EF \parallel BC$. Trung trực của $BC$ cắt $AC$ tại $M$; trung trực của $EF$ cắt $AB$ tại $N$. Đường tròn ngoại tiếp tam giác $BCM$ cắt $CF$ tại $P$ khác $C$. Đường tròn ngoại tiếp tam giác $EFN$ cắt $CF$ tại $Q$ khác $F$. Chứng minh rằng trung trực của $PQ$ đi qua trung điểm của $MN$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/450/figures/fig-10-t12-446.svg' | relative_url }}" alt="Hình vẽ Bài T12/446">
  <figcaption>Hình vẽ Bài T12/446</figcaption>
</figure>

**Lời giải.** *(Theo bạn Nguyễn Anh Hào, 9A1, THCS Lâm Thao, Phú Thọ)*
Gọi $H, K$ thứ tự là hình chiếu của $M, N$ trên $CF$; $S, T, U, V$ thứ tự là trung điểm của $MN, HK, BC, EF$.
Các tứ giác $MCBP, NEFQ$ nội tiếp. Kết hợp $\widehat{MHP} = \widehat{MUB} = 90^\circ = \widehat{NKQ} = \widehat{NVE}$, suy ra $\triangle MHP \sim \triangle MUB$ và $\triangle NKQ \sim \triangle NVE$, do đó:
$$HP = \frac{BC}{2}\cdot\frac{MP}{MB}; \qquad KQ = \frac{EF}{2}\cdot\frac{NQ}{NE} \tag{1}$$
Vì $MCBP, NEFQ$ nội tiếp và $BC \parallel EF$ nên $\triangle MBP \sim \triangle FCE$ và $\triangle NQE \sim \triangle CBF$, suy ra:
$$\frac{MP}{MB} = \frac{FE}{FC}; \qquad \frac{NQ}{NE} = \frac{CB}{CF} \tag{2}$$
Từ (1) và (2) suy ra $HP = \dfrac{BC \cdot EF}{2CF} = KQ$. Kết hợp với $TH = TK$ ta được $TP = TQ$. Mà $MH \parallel NK$ và $SM = SN$ nên $ST \parallel MH \parallel NK \Rightarrow ST \perp PQ$, tức $ST$ là trung trực của $PQ$ (đpcm). $\square$

*Nhận xét:* Bài toán khó, chỉ duy nhất bạn Hào tham gia giải.
— **NGUYỄN MINH HÀ**

## Bài L1/446

*Trong một xi lanh cao, cách nhiệt, đặt thẳng đứng, ở dưới pittông có một lượng khí hêli ở nhiệt độ $T_1 = 240\text{ K}$. Ở trên pittông, người ta đặt một vật nặng có khối lượng bằng một nửa khối lượng pittông. Sau đó người ta đột ngột lấy vật nặng đi và đợi cho hệ trở về trạng thái cân bằng. Xác định nhiệt độ của khí. Biết rằng bên trên pittông không có khí. Bỏ qua mọi ma sát và trao đổi nhiệt.*

**Lời giải.** Điều kiện cân bằng cơ học ở trạng thái đầu và cuối: $p_1 S = \left(m + \dfrac{m}{2}\right)g,\, p_2 S = mg$ ($m$ là khối lượng pittông).
Thay vào phương trình Clapeyron–Mendeleev: $\dfrac{3}{2}mgh_1 = \nu RT_1$ và $mgh_2 = \nu RT_2$.
Theo định luật bảo toàn năng lượng cho hệ kín pittông – khí (sau khi bỏ vật nặng):
$$mgh_1 + \frac{3}{2}\nu RT_1 = mgh_2 + \frac{3}{2}\nu RT_2 \Rightarrow \frac{2}{3}\nu RT_1 + \frac{3}{2}\nu RT_1 = \nu RT_2 + \frac{3}{2}\nu RT_2 \Rightarrow T_2 = \frac{13}{15}T_1 = 208\text{ K}. \quad \square$$

*Nhận xét:* Chỉ có bạn Phạm Ngọc Nam (lớp 11 Lý, THPT chuyên Lê Hồng Phong, Nam Định) giải đúng.
— **NGUYỄN XUÂN QUANG**

## Bài L2/446

*Mạch dao động gồm tụ điện thuần dung kháng và cuộn cảm thuần điện cảm đang thực hiện dao động điện từ tự do. Tụ điện có điện tích cực đại $Q_0$ và cường độ dòng điện qua cuộn cảm có giá trị cực đại $I_0$. Chọn gốc thời gian ($t = 0$) là lúc điện tích tụ điện có độ lớn $|q| = \dfrac{Q_0}{2}$ và có dấu như hình vẽ. Xác định thời điểm dòng điện qua cuộn cảm có chiều từ $A$ đến $B$ và có độ lớn $|i| = \dfrac{I_0}{2}$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/450/figures/fig-10-l2-446.svg' | relative_url }}" alt="Hình vẽ mạch dao động LC Bài L2/446">
  <figcaption>Mạch dao động LC — Bài L2/446</figcaption>
</figure>

**Lời giải.** Vì mạch dao động $LC$ lí tưởng: $q = Q_0\sin(\omega t + \varphi)$ và $i = I_0\cos(\omega t + \varphi)$ với $T = 2\pi\dfrac{Q_0}{I_0}$. Chọn chiều dương dòng điện qua cuộn cảm từ $A$ đến $B$. Tại $t = 0$: $|q| = \dfrac{Q_0}{2} \Rightarrow |i_0| = \dfrac{\sqrt{3}}{2}I_0$.
- **a) Tại $t = 0$, dòng điện có chiều từ $A$ sang $B$ (tụ nạp điện):** $i_0 = I_0\cos\varphi = \dfrac{\sqrt{3}}{2}I_0$ và $i' < 0 \Rightarrow \varphi = \dfrac{\pi}{6}$.
  Giải $i = I_0\cos\left(\dfrac{2\pi}{T}t + \dfrac{\pi}{6}\right) = \dfrac{I_0}{2}$ được:
  $$t = \left(k + \frac{1}{12}\right)T \quad (k = 0, 1, 2, \dots) \quad \text{hoặc} \quad t = \left(k - \frac{1}{4}\right)T \quad (k = 1, 2, \dots).$$
- **b) Tại $t = 0$, dòng điện có chiều từ $B$ sang $A$ (tụ phóng điện):** $i_0 = -\dfrac{\sqrt{3}}{2}I_0 \Rightarrow \varphi = \dfrac{5\pi}{6}$.
  Giải $i = I_0\cos\left(\dfrac{2\pi}{T}t + \dfrac{5\pi}{6}\right) = \dfrac{I_0}{2}$ được:
  $$t = \left(k - \frac{1}{4}\right)T \quad (k = 1, 2, \dots) \quad \text{hoặc} \quad t = \left(k - \frac{7}{12}\right)T \quad (k = 1, 2, \dots).$$

*Nhận xét:* Bài này không bạn nào có lời giải đầy đủ và chính xác.
— **ĐẶNG THANH HẢI**
