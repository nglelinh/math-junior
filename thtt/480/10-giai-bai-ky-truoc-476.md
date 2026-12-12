---
layout: thtt_article
title: "Giải bài kì trước (Các bài của Số 476)"
slug: 10-giai-bai-ky-truoc-476
section: "Giải bài kì trước"
author: "Nhiều tác giả"
issue: 480
month: "06"
year: 2017
magazine_pages: "18–26"
pages: [20, 21, 22, 23, 24, 25, 26, 27, 28]
lang: vi
permalink: /thtt/480/10-giai-bai-ky-truoc-476/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/480/photos/header-giai-bai-ky-truoc.webp' | relative_url }}" alt="Giải bài kì trước — Số 480">
</figure>

## Bài T1/476

*Cho tổng*

$$\frac{1}{n} + \frac{1}{n + 1} + \frac{1}{n + 2} + \ldots + \frac{1}{n + 9} = \frac{p}{q}$$

*với $\dfrac{p}{q}$ là phân số tối giản (mẫu số ở các số hạng trong tổng là $10$ số tự nhiên liên tiếp). Tìm số tự nhiên $n$ nhỏ nhất để $q$ chia hết cho $2006$.*

**Lời giải.** Đặt $M = n(n + 1)(n + 2)\ldots(n + 9) = n \cdot m_1 = (n + 1)m_2 = (n + 2)m_3 = \ldots = (n + 9)m_{10}$ thì

$$\frac{1}{n} + \frac{1}{n + 1} + \frac{1}{n + 2} + \ldots + \frac{1}{n + 9} = \frac{p}{q} = \frac{m}{M} = \frac{m_1 + m_2 + \ldots + m_{10}}{M}$$

trong đó mẫu số chung là $M = qd$, tử số là $m = m_1 + m_2 + m_3 + \ldots + m_{10} = pd$, còn $(M, m) = d$ và $(p, q) = 1$. Để $q$ chia hết cho $2006 = 2 \cdot 17 \cdot 59$ thì $M = qd = n(n + 1)(n + 2)\ldots(n + 9)$ phải chia hết cho $59$. Do $59$ là số nguyên tố nên $59$ phải là ước của một thừa số $n + r$ của $M$ với $0 \le r \le 9$. Số $n$ nhỏ nhất thỏa mãn điều này là $n = 50$ khi $n + 9 = 59$, lúc đó

$$M = 50 \cdot 51 \cdot 52 \cdot 53 \cdot 54 \cdot 55 \cdot 56 \cdot 57 \cdot 58 \cdot 59 = 50m_1 = 51m_2 = 52m_3 = \ldots = 59m_{10}.$$

Ta sẽ chứng minh rằng khi số $n = 50$ thì $q$ chia hết cho $2006$.

- Số $m_{10} = 50 \cdot 51 \cdot 52 \cdot 53 \cdot 54 \cdot 55 \cdot 56 \cdot 57 \cdot 58$ không chia hết cho $59$, còn $9$ số còn lại $m_1, m_2, \ldots, m_9$ đều chia hết cho $59$ nên $m = m_1 + m_2 + \ldots + m_9 + m_{10}$ không chia hết cho $59$, suy ra $59$ không là ước số chung của $m$ và $M$, do đó $q$ chia hết cho $59$ (1).
- Số $m_2 = 50 \cdot 52 \cdot 53 \cdot 54 \cdot 55 \cdot 56 \cdot 57 \cdot 58 \cdot 59$ không chia hết cho $17$, còn $9$ số còn lại $m_1, m_3, \ldots, m_{10}$ đều chia hết cho $51 = 3 \cdot 17$ nên $m = m_1 + m_2 + \ldots + m_9 + m_{10}$ không chia hết cho $17$, suy ra $17$ không là ước số chung của $m$ và $M$, do đó $q$ chia hết cho $17$ (2).
- Xét lũy thừa của $2$: Số $50 = 2 \cdot 25$, $52 = 2^2 \cdot 13$, $54 = 2 \cdot 27$, $56 = 2^3 \cdot 7$, $58 = 2 \cdot 29$ nên $M = 50 \cdot 51 \cdot 52 \cdot 53 \cdot 54 \cdot 55 \cdot 56 \cdot 57 \cdot 58 \cdot 59 = 2^8 \cdot h$ với số $h$ lẻ, số $m_7$ chỉ chia hết cho $2^5$, còn các số $m_1, m_2, m_3, m_4, m_5, m_6, m_8, m_9, m_{10}$ đều chia hết cho $2^6$ nên $m$ chỉ chia hết cho $2^5$ mà không chia hết cho $2^6$, do đó $q$ chia hết cho $2^3$ (3).

Từ (1), (2), (3) và các số $2, 17, 59$ đều là số nguyên tố suy ra $q$ chia hết cho $2 \cdot 17 \cdot 59 = 2006$.

Vậy số tự nhiên $n$ nhỏ nhất để $q$ chia hết cho $2006$ là $n = 50$. $\square$

*Nhận xét.* Có thể xét mẫu số là bội số chung nhỏ nhất của $50, 51, \ldots, 59$ và làm tương tự như trên. Tòa soạn tuyên dương $2$ bạn có lời giải đúng đến từ Vĩnh Phúc và Hà Nội. *(Việt Hải)*

## Bài T2/476

*Cho tam giác $ABC$ vuông cân tại $A$. Lấy điểm $M$ nằm trong tam giác $ABC$ sao cho $BM = BA$ và $\widehat{ABM} = 30^\circ$. Chứng minh: $MA = MC$.*

**Lời giải.** *Cách 1 (của đa số các bạn).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/480/figures/hinh-24-t2-476.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T2/476">
</figure>

Tam giác $AMB$ cân tại $B$ có $\widehat{ABM} = 30^\circ$ nên $\widehat{BAM} = \widehat{BMA} = 75^\circ \Rightarrow \widehat{CAM} = 15^\circ$. Dựng tam giác đều $AMD$ ($D$ nằm trong tam giác $ABM$), ta có $DA = DM$, suy ra $\triangle ABD = \triangle MBD$ (c.c.c), do đó $\widehat{ABD} = \widehat{MBD} = 15^\circ$. Lại có $\widehat{BAD} = 15^\circ$ nên tam giác $BAD$ cân tại $D$. Mặt khác, $\triangle BAD = \triangle CAM$ (c.g.c) suy ra tam giác $CAM$ cân tại $M$, tức là $MA = MC$ (đpcm).

*Cách 2.* Dựng tam giác đều $BCD$ sao cho $A$ và $D$ nằm cùng nửa mặt phẳng bờ $BC$.

*Cách 3.* Dựng tam giác đều $ACD$ sao cho $B$ và $D$ nằm khác phía đối với $AC$.

Bạn đọc tự vẽ hình và chứng minh theo các cách 2 và 3, tương tự cách 1. $\square$

*Nhận xét.* Đây là bài toán đơn giản và có nhiều cách giải, tất cả đều vẽ thêm hình phụ (tam giác đều). Tòa soạn tuyên dương nhiều bạn có lời giải tốt đến từ Sơn La, Vĩnh Phúc, Phú Thọ, Nghệ An, Hà Tĩnh, Bình Phước, Cần Thơ. *(Nguyễn Xuân Bình)*

## Bài T3/476

*Cho các số thực dương $a, b, c$ thỏa mãn $a + b + c = 3$. Tìm giá trị lớn nhất của biểu thức: $P = 2(ab + bc + ca) - abc$.*

**Lời giải.** *Cách 1.* Theo nguyên lý Dirichlet, trong $3$ số $a - 1$, $b - 1$, $c - 1$ luôn có $2$ số có tích không âm. Vì vai trò của $a, b, c$ như nhau nên ta có thể giả sử $(a - 1)(b - 1) \ge 0$ (1). Khi đó:

$$(1) \Leftrightarrow ab \ge a + b - 1 \Leftrightarrow abc \ge ac + bc - c.$$

Áp dụng BĐT Cauchy và sử dụng giả thiết $a + b + c = 3$, ta có:

$$P = 2(ab + bc + ca) - abc \le 2(ab + bc + ca) - ac - bc + c = 2ab + c(a + b) + c$$

$$\le 2 \cdot \frac{(a + b)^2}{4} + c(a + b) + c = \frac{(3 - c)^2}{2} + c(3 - c) + c = \frac{c^2}{2} - 3c + \frac{9}{2} + 3c - c^2 + c = 5 - \frac{(c - 1)^2}{2} \le 5.$$

$P = 5 \Leftrightarrow a = b = c = 1$. Vậy $\max P = 5$.

*Cách 2.* Vì $P$ là đa thức đối xứng theo $3$ biến $a, b, c$ nên ta có thể giả thiết $a \ge b \ge c$. Khi đó

$$3a \ge a + b + c \ge 3c \Leftrightarrow 3a \ge 3 \ge 3c \Leftrightarrow a \ge 1 \ge c \Rightarrow (a - 1)(c - 1) \le 0$$

$$\Rightarrow 0 < ac \le a + c - 1 = 3 - b - 1 = 2 - b.$$

Ta có:

$$P = 2(ab + bc + ca) - abc = 2b(a + c) + 2ac - abc = 2b(3 - b) + ac(2 - b) \le 2b(3 - b) + (2 - b)^2 = -b^2 + 2b + 4 = 5 - (b - 1)^2 \le 5.$$

$P = 5 \Leftrightarrow a = b = c = 1$. Vậy $\max P = 5$. $\square$

*Nhận xét.* Đa số các bạn giải theo một trong hai cách trên. Tòa soạn tuyên dương nhiều bạn có lời giải tốt đến từ Hà Nội, Phú Thọ, Sơn La, Thanh Hóa, Nghệ An, Hà Tĩnh, Phú Yên, Bến Tre, Đồng Tháp, Vĩnh Long. *(Trần Hữu Nam)*

## Bài T4/476

*Cho nửa đường tròn tâm $O$, đường kính $AB$ cố định. Vẽ tia $Ax$ là tiếp tuyến tại $A$ của nửa đường tròn (tia $Ax$ thuộc nửa mặt phẳng chứa nửa đường tròn có bờ là đường thẳng $AB$). Gọi $M$ là điểm thay đổi trên tia $Ax$ ($M$ không trùng với $A$). Đoạn thẳng $MB$ cắt nửa đường tròn tại điểm $K$ khác $B$. Trên tia $AB$ xác định điểm $N$ sao cho $AN = AM$. Chứng minh rằng khi $M$ thay đổi thì đường thẳng đi qua $K$ và vuông góc với $KN$ luôn đi qua một điểm cố định.*

**Lời giải.** Giả sử $AM < AB$, khi đó $N$ nằm trên đoạn $AB$. Trường hợp $AM \ge AB$ hoàn toàn tương tự.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/480/figures/hinh-25-t4-476.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T4/476">
</figure>

Kẻ tiếp tuyến $(d)$ tại $B$ của đường tròn $(O)$. Gọi $H$ là giao điểm của $(d)$ với đường thẳng qua $K$, vuông góc với $KN$.

Vì $\widehat{NKH} = \widehat{NBH} = 90^\circ$ nên tứ giác $HKNB$ nội tiếp. Suy ra

$$\widehat{ANK} = \widehat{BHK} \quad (1)$$

Mặt khác, theo tính chất của góc tạo bởi tia tiếp tuyến và dây cung ta có

$$\widehat{NAK} = \widehat{HBK} \quad (2)$$

Từ (1) và (2) suy ra $\triangle ANK \backsim \triangle BHK$, ta có

$$\frac{BH}{AN} = \frac{BK}{AK} \quad (3)$$

$\triangle AKB \backsim \triangle MKA$, ta có

$$\frac{BK}{AK} = \frac{AB}{AM} \quad (4)$$

Từ (3) và (4) suy ra $\dfrac{BH}{AN} = \dfrac{AB}{AM}$.

Mà $AM = AN$ nên $BH = AB$. Từ đó suy ra $H$ cố định. Vậy đường thẳng qua $K$, vuông góc với $KN$ luôn đi qua điểm $H$ cố định. $\square$

*Nhận xét.* Tòa soạn tuyên dương các bạn có lời giải tốt đến từ Phú Thọ, Sơn La, Hà Tĩnh, Thanh Hoá, Phú Yên. *(Nguyễn Thanh Hồng)*

## Bài T5/476

*Giải phương trình sau:*

$$\sqrt{2x^3 - 2x^2 + x} + 2\sqrt[4]{3x - 2x^2} = x^4 - x^3 + 3 \quad (*)$$

**Lời giải.** Điều kiện xác định

$$\begin{cases} 2x^3 - 2x^2 + x \ge 0 \\ 3x - 2x^2 \ge 0 \end{cases} \Leftrightarrow \begin{cases} x\left((x - 1)^2 + x^2\right) \ge 0 \\ x(3 - 2x) \ge 0 \end{cases} \Leftrightarrow 0 \le x \le \frac{3}{2}.$$

*Cách 1.* Áp dụng BĐT Cauchy cho $2$ số và $4$ số không âm, ta có

$$\sqrt{2x^3 - 2x^2 + x} = \sqrt{(2x^3 - 2x^2 + x) \cdot 1} \le \frac{2x^3 - 2x^2 + x + 1}{2} \quad (1)$$

$$2\sqrt[4]{3x - 2x^2} = 2\sqrt[4]{(3x - 2x^2) \cdot 1 \cdot 1 \cdot 1} \le 2 \cdot \frac{3x - 2x^2 + 1 + 1 + 1}{4} = \frac{3x - 2x^2 + 3}{2} \quad (2)$$

Đẳng thức ở (1) và (2) xảy ra đồng thời khi và chỉ khi

$$\begin{cases} 2x^3 - 2x^2 + x = 1 \\ 3x - 2x^2 = 1 \end{cases} \Leftrightarrow \begin{cases} (x - 1)(2x^2 + 1) = 0 \\ (x - 1)(2x - 1) = 0 \end{cases} \Leftrightarrow x = 1.$$

Cộng theo vế của (1) và (2), ta có

$$\sqrt{2x^3 - 2x^2 + x} + 2\sqrt[4]{3x - 2x^2} \le \frac{2x^3 - 2x^2 + x + 1}{2} + \frac{3x - 2x^2 + 3}{2} = x^3 - 2x^2 + 2x + 2.$$

Mặt khác, ta có $(x^4 - x^3 + 3) - (x^3 - 2x^2 + 2x + 2) = (x^2 + 1)(x - 1)^2 \ge 0$ nên $x^4 - x^3 + 3 \ge x^3 - 2x^2 + 2x + 2$, đẳng thức xảy ra $\Leftrightarrow x = 1$. Vì vậy

$$\sqrt{2x^3 - 2x^2 + x} + 2\sqrt[4]{3x - 2x^2} \le x^4 - x^3 + 3.$$

Đẳng thức xảy ra khi và chỉ khi $x = 1$. Vậy phương trình đã cho có nghiệm duy nhất $x = 1$.

*Cách 2.* Áp dụng BĐT $ab \le \dfrac{(a + b)^2}{4}$, và xét với $0 \le x \le \dfrac{3}{2}$ ta có

$$\sqrt{2x^3 - 2x^2 + x} = \sqrt{x(2x^2 - 2x + 1)} \le \sqrt{\frac{(2x^2 - x + 1)^2}{4}} = \frac{2x^2 - x + 1}{2} \quad (3)$$

$$2\sqrt[4]{3x - 2x^2} = 2\sqrt[4]{x(3 - 2x)} \le 2\sqrt[4]{\frac{(3 - x)^2}{4}} = \sqrt{2(3 - x)} \le \sqrt{\frac{(5 - x)^2}{4}} = \frac{5 - x}{2} \quad (4)$$

Cộng theo vế của (3) và (4), ta có

$$\sqrt{2x^3 - 2x^2 + x} + 2\sqrt[4]{3x - 2x^2} \le \frac{2x^2 - x + 1}{2} + \frac{5 - x}{2} = x^2 - x + 3.$$

Kết hợp với $(*)$ ta thu được $x^4 - x^3 + 3 \le x^2 - x + 3 \Leftrightarrow x(x - 1)^2(x + 1) \le 0 \Leftrightarrow \left[\begin{array}{l} x = 1 \\ x = 0 \end{array}\right.$ (do $0 \le x \le \dfrac{3}{2}$).

Nhận thấy, $x = 0$ không thỏa mãn $(*)$, khi $x = 1$ thì hai vế của $(*)$ bằng nhau. Vậy phương trình đã cho có nghiệm duy nhất $x = 1$. $\square$

*Nhận xét.* Đây là bài toán ứng dụng bất đẳng thức để giải phương trình bằng cách đánh giá vế trái không lớn hơn vế phải. Đa số các bạn gửi bài đều giải theo một trong hai cách trên. Tòa soạn tuyên dương các bạn có lời giải tốt đến từ Hà Nội, Phú Thọ, Sơn La, Phú Yên, Bến Tre, Đồng Tháp. *(Phạm Thị Bạch Ngọc)*

## Bài T6/476

*Giải hệ phương trình:*

$$\begin{cases} 3^x + 2^y = 5 \\ 3^y + 2^x = 5. \end{cases}$$

**Lời giải.** Giả sử $(x, y)$ là nghiệm của hệ, suy ra

$$3^x - 2^x = 3^y - 2^y \quad (1)$$

Nếu $x \le 0$ thì $3^x \le 2^x \Rightarrow 3^x - 2^x = 3^y - 2^y \le 0 \Rightarrow y \le 0$. Với $x \le 0$; $y \le 0 \Rightarrow 3^x + 2^y \le 3^0 + 2^0 < 5$ không thỏa mãn hệ.

Do đó nếu $(x, y)$ là nghiệm của hệ thì $x > 0$. Khi đó $3^x - 2^x = 3^y - 2^y > 0 \Rightarrow y > 0$.

Xét hàm số $f(t) = 3^t - 2^t$, $t \in (0; +\infty)$:

$$f'(t) = 3^t\ln 3 - 2^t\ln 2 > 0, \quad \forall t \in (0; +\infty).$$

Hàm số $f(t) = 3^t - 2^t$ đồng biến trong $(0; +\infty)$. Với $x > 0$; $y > 0$, từ (1) ta có

$$f(x) = f(y) \Leftrightarrow x = y.$$

Thay vào một phương trình trong hệ, ta được

$$3^x + 2^x = 5 \quad (2)$$

Hàm số $g(x) = 3^x + 2^x$ đồng biến trên $\mathbb{R}$ và $g(1) = 5$ nên phương trình (2) có nghiệm duy nhất $x = 1$, suy ra $x = y = 1$.

Với $x = y = 1$, cả hai phương trình trong hệ đều thỏa mãn. Vậy hệ phương trình trong đầu bài có nghiệm duy nhất $(x; y) = (1; 1)$. $\square$

*Nhận xét.* Một số bạn xét hàm số $f(t) = 3^t - 2^t$ và cho rằng $f'(t) = 3^t\ln 3 - 2^t\ln 2 > 0, \ \forall t \in \mathbb{R}$ để suy ra hàm số $f(t) = 3^t - 2^t$ luôn đồng biến là không đúng. Dễ thấy bất phương trình $3^t\ln 3 - 2^t\ln 2 < 0$ có nghiệm. Tòa soạn tuyên dương các bạn có lời giải tốt đến từ Bắc Ninh, Quảng Nam, Nam Định. *(Nguyễn Anh Dũng)*

## Bài T7/476

*Cho $a_1, a_2, \ldots, a_n$ ($n \ge 2$) là các số dương. Đặt $S = a_1^n + a_2^n + \ldots + a_n^n$, $P = a_1a_2\ldots a_n$. Chứng minh rằng:*

$$\frac{1}{S - a_1^n + P} + \frac{1}{S - a_2^n + P} + \ldots + \frac{1}{S - a_n^n + P} \le \frac{1}{P}.$$

**Lời giải** *(Của nhiều bạn).* Áp dụng BĐT Cauchy cho $n$ số $a_2^n, a_2^n, a_3^n, \ldots, a_n^n$, ta có:

$$2a_2^n + a_3^n + \ldots + a_n^n \ge n\sqrt[n]{a_2^n \cdot a_2^n \cdot a_3^n \cdots a_n^n} = n \cdot a_2^2 a_3 \cdots a_n.$$

Tương tự, ta có:

$$a_2^n + 2a_3^n + \ldots + a_n^n \ge n\sqrt[n]{a_2^n \cdot a_3^{2n} \cdots a_n^n} = n \cdot a_2 a_3^2 \cdots a_n$$

$$\ldots\ldots\ldots\ldots\ldots\ldots\ldots\ldots\ldots\ldots\ldots\ldots\ldots\ldots$$

$$a_2^n + \ldots + a_{n-1}^n + 2a_n^n \ge n\sqrt[n]{a_2^n \cdot a_3^n \cdots a_n^{2n}} = n \cdot a_2 a_3 \cdots a_n^2.$$

Cộng theo vế các BĐT, ta có

$$n(a_2^n + a_3^n + \ldots + a_n^n) \ge n a_2 a_3 \cdots a_n (a_2 + a_3 + \ldots + a_n).$$

Áp dụng BĐT này, ta có

$$\frac{1}{S - a_1^n + P} = \frac{1}{a_2^n + a_3^n + \ldots + a_n^n + a_1 a_2 \cdots a_n} \le \frac{1}{a_2 a_3 \cdots a_n (a_2 + \ldots + a_n) + a_1 a_2 \cdots a_n}$$

$$= \frac{1}{a_2 a_3 \cdots a_n (a_1 + a_2 + \ldots + a_n)} = \frac{a_1}{a_1 a_2 a_3 \cdots a_n (a_1 + a_2 + \ldots + a_n)}.$$

Tương tự cho $i = \overline{2, n}$ ta có

$$\frac{1}{S - a_i^n + P} \le \frac{a_i}{a_1 a_2 a_3 \cdots a_n (a_1 + a_2 + \ldots + a_n)}.$$

Cộng theo vế các BĐT, ta được bất đẳng thức cần chứng minh. $\square$

*Nhận xét.* Nhiều bạn gửi lời giải bài toán này. Vài bạn sơ suất khi giải, ví dụ dùng BĐT Chebyshev mà không đặt điều kiện về dãy phải đơn điệu. Tòa soạn tuyên dương nhiều bạn có lời giải tốt đến từ Hưng Yên, Quảng Nam, Nam Định, Đắk Nông, Lâm Đồng, Thanh Hóa, Vĩnh Phúc, Vĩnh Long, Nghệ An, Hà Nội, Sóc Trăng. *(Vũ Đình Hòa)*

## Bài T8/476

*Cho tam giác $ABC$. Chứng minh rằng:*

$$2(\sin A + \sin B + \sin C)\left(\cos\frac{A}{2} + \cos\frac{B}{2} + \cos\frac{C}{2}\right) \le \frac{45}{4} + (\cos A + \cos B + \cos C)\left(\sin\frac{A}{2} + \sin\frac{B}{2} + \sin\frac{C}{2}\right).$$

**Lời giải.** Ta có $\sin A + \sin B = 2\sin\dfrac{A + B}{2}\cos\dfrac{A - B}{2} = 2\cos\dfrac{C}{2}\cos\dfrac{A - B}{2} \le 2\cos\dfrac{C}{2}$. Tương tự có $\sin B + \sin C \le 2\cos\dfrac{A}{2}$; $\sin C + \sin A \le 2\cos\dfrac{B}{2}$.

Từ đó

$$0 < \sin A + \sin B + \sin C \le \cos\frac{A}{2} + \cos\frac{B}{2} + \cos\frac{C}{2} \quad (1)$$

Chứng minh tương tự ta có

$$0 < \cos A + \cos B + \cos C \le \sin\frac{A}{2} + \sin\frac{B}{2} + \sin\frac{C}{2} \quad (2)$$

(lưu ý: $\cos A + \cos B + \cos C = 1 + 4\sin\dfrac{A}{2}\sin\dfrac{B}{2}\sin\dfrac{C}{2} > 0$).

Từ (1) và (2) kết hợp với BĐT Bunyakovsky thu được

$$(\sin A + \sin B + \sin C)\left(\cos\frac{A}{2} + \cos\frac{B}{2} + \cos\frac{C}{2}\right) \le \left(\cos\frac{A}{2} + \cos\frac{B}{2} + \cos\frac{C}{2}\right)^2$$

$$\le 3\left(\cos^2\frac{A}{2} + \cos^2\frac{B}{2} + \cos^2\frac{C}{2}\right) = \frac{3}{2}(3 + \cos A + \cos B + \cos C)$$

và

$$(\cos A + \cos B + \cos C)^2 \le (\cos A + \cos B + \cos C)\left(\sin\frac{A}{2} + \sin\frac{B}{2} + \sin\frac{C}{2}\right).$$

Từ đây ta thấy BĐT ở đề bài được chứng minh nếu ta chứng minh được

$$3(3 + \cos A + \cos B + \cos C) \le \frac{45}{4} + (\cos A + \cos B + \cos C)^2.$$

Thật vậy, đặt $T = \cos A + \cos B + \cos C$ thì BĐT trên tương đương với

$$3(3 + T) \le \frac{45}{4} + T^2 \Leftrightarrow \left(T - \frac{3}{2}\right)^2 \ge 0 \quad \text{(BĐT này đúng).}$$

Vậy BĐT ở đề bài được chứng minh, đẳng thức xảy ra $\Leftrightarrow$ tam giác $ABC$ đều. $\square$

*Nhận xét.* Tất cả các lời giải gửi về Tòa soạn đều đúng, tuy nhiên nhiều bạn trình bày lời giải còn dài. Tòa soạn tuyên dương các bạn có lời giải gọn hơn cả đến từ Hà Nội, Lào Cai, Nam Định, Nghệ An, Quảng Bình, Quảng Nam, Vĩnh Long. *(Hồ Quang Vinh)*

## Bài T9/476

*1) Tìm $\min\limits_{a, b}\left\{\max\limits_{-1 \le x \le 1} |ax^2 + bx + 1|\right\}$.*

*2) Tìm $\min\limits_{a, b}\left\{\max\limits_{-1 \le x \le 1} |ax^2 + x + b|\right\}$.*

**Lời giải.**

**1)** Kí hiệu $f(a, b) = \max\limits_{-1 \le x \le 1} |ax^2 + bx + 1|$.

Ta có $|a \cdot 0^2 + b \cdot 0 + 1| = 1 \Rightarrow f(a, b) \ge 1$, với mọi $a, b \in \mathbb{R}$. Mặt khác $f(0, 0) = 1$.

Vậy $\min\limits_{a, b} f(a, b) = 1$.

**2)** Kí hiệu $g(a, b) = \max\limits_{-1 \le x \le 1} |ax^2 + x + b|$.

Ta có $|a \cdot 1^2 + 1 + b| = |a + b + 1|$, $|a \cdot (-1)^2 + (-1) + b| = |a + b - 1|$ và

$$\max\{|a + b + 1|, |a + b - 1|\} = |a + b| + 1 \ge 1.$$

Suy ra $g(a, b) \ge 1$, với mọi $a, b \in \mathbb{R}$.

Chú ý $g(0, 0) = 1$. Vậy $\min\limits_{a, b} g(a, b) = 1$. $\square$

*Nhận xét.* Đây là bài toán về giá trị tuyệt đối dạng cơ bản, đơn giản. Nhiều học sinh rất "ngại" các bài toán về phần này. Trong số các bạn gửi lời giải tới Tòa soạn chỉ có hai bạn có lời giải đúng (đến từ Nghệ An và Quảng Nam). *(Nguyễn Minh Đức)*

## Bài T10/476

*Cho số tự nhiên $a \ge 2$. Chứng minh rằng tồn tại vô số số tự nhiên $n$ sao cho $a^n + 1$ chia hết cho $n$.*

**Lời giải** *(Của bạn Đỗ Trung Phương, 11A1, THPT chuyên Vĩnh Phúc).* Ta có hai trường hợp:

- **TH1:** $a + 1$ có ước nguyên tố lẻ $p$.

Ta chứng minh $a^{p^k} + 1 \vdots p^k$, $\forall k \in \mathbb{N}^*$ (1).

Quy nạp với $k = 1$, $a^p + 1 \vdots a + 1 \vdots p$. Vậy (1) đúng với $k = 1$. Giả sử (1) đúng với $k = l$. Ta chứng minh (1) đúng với $k = l + 1$.

Ta có $a^{p^{l+1}} + 1 = (a^{p^l})^p + 1 = (m + 1)(m^{p-1} - m^{p-2} + \ldots - m + 1) = (m + 1)B$, ở đây $m = a^{p^l}$. Theo giả thiết quy nạp $m + 1 \vdots p^l$. Lại có $m + 1 \vdots p \Rightarrow m \equiv -1 \pmod{p}$. Vậy

$$B = m^{p-1} - m^{p-2} + \ldots - m + 1 \equiv 1 + 1 + \ldots + 1 = p \equiv 0 \pmod{p}.$$

Do đó $(m + 1)B \vdots p^{l+1}$, tức là $a^{p^{l+1}} + 1 \vdots p^{l+1}$. Vậy (1) đúng cho $k = l + 1$. Do đó với $n = p^k$ ($k \in \mathbb{N}^*$) thì $a^n + 1 \vdots n$.

- **TH2:** $a + 1 = 2^s$. Khi đó $a^2 + 1$ có một ước nguyên tố lẻ $p$. Thật vậy nếu trái lại $a^2 + 1 = 2^t$. Do $a \ge 2$ nên $t \ge 2$. Vậy $a^2 + 1 \equiv 0 \pmod{4} \Rightarrow a^2 \equiv 3 \pmod{4}$ vô lý. Đặt $b = a^2$. Ta có $b + 1 \vdots p$. Theo trường hợp 1 ta có $b^{p^k} + 1 \vdots p^k$, $\forall k \in \mathbb{N}^*$ hay $a^{2p^k} + 1 \vdots p^k$. Mặt khác $a$ lẻ nên $a^{2p^k} + 1 \vdots 2$. Do đó $a^{2p^k} + 1 \vdots 2p^k$, $\forall k \in \mathbb{N}^*$.

Vậy $n = 2p^k$ ($k \in \mathbb{N}^*$) thì $a^n + 1 \vdots n$. $\square$

*Nhận xét.* Không có nhiều bạn tham gia giải bài toán này. Tuy nhiên tất cả các bạn gửi đều giải đúng và chính xác. Tòa soạn tuyên dương các bạn có lời giải tốt đến từ Quảng Nam, Nghệ An, Quảng Bình, Nam Định. *(Đặng Hùng Thắng)*

## Bài T11/476

*Cho số thực $a$ khác $0$, khác $-1$. Tìm tất cả các hàm số $f: \mathbb{R} \to \mathbb{R}$ thỏa mãn điều kiện*

$$f(f(x) + ay) = (a^2 + a)x + f(f(y) - x), \quad \forall x, y \in \mathbb{R} \quad (1)$$

**Lời giải** *(Theo đa số các bạn).* Ta chứng minh $f$ là song ánh. Trước tiên, ta chứng minh $f$ là toàn ánh. Thật vậy, ứng với mỗi $y \in \mathbb{R}$ cho trước, đặt

$$u = \frac{f(0) - y}{a^2 + a}, \quad v = -\frac{f(u)}{a} \quad \text{và} \quad w = f(v) - u.$$

Khi đó, thế $x = u$, $y = v$ vào (1), ta thu được

$$f(w) = f(f(v) - u) = f(f(u) + av) - (a^2 + a)u = f(0) - (a^2 + a)u = f(0) - (f(0) - y) = y,$$

tức $f$ là toàn ánh.

Tiếp theo, ta chứng minh $f$ là đơn ánh. Giả sử $f(x_1) = f(x_2)$. Vì $f$ là toàn ánh nên ứng với mỗi cặp $x_1, x_2 \in \mathbb{R}$ luôn tồn tại $y \in \mathbb{R}$ để $f(y) = x_1 + x_2 \Leftrightarrow x_2 = f(y) - x_1$. Theo (1), ta thu được

$$(a^2 + a)x_1 + f(x_2) = (a^2 + a)x_1 + f(f(y) - x_1) = f(f(x_1) + ay) = f(f(x_2) + ay)$$

$$= (a^2 + a)x_2 + f(f(y) - x_2) = (a^2 + a)x_2 + f(x_1)$$

hay $(a^2 + a)x_1 + f(x_2) = (a^2 + a)x_2 + f(x_1) \Leftrightarrow x_1 = x_2$. Vậy nên $f$ là đơn ánh. Do đó $f$ là song ánh.

Thế $x = 0$ vào (1), ta thu được

$$f(f(0) + ay) = f(f(y)) \Leftrightarrow f(0) + ay = f(y) \Leftrightarrow f(y) = ay + f(0), \quad \forall y \in \mathbb{R}.$$

Vậy $f(t) = at + b$ với $b \in \mathbb{R}$ tùy ý. Thử lại, ta thấy hàm này thỏa mãn (1).

*Kết luận:* Vậy ta luôn có $f(t) = at + b$, $b \in \mathbb{R}$. $\square$

*Nhận xét.* Đây là bài toán về phương trình hàm một biến tự do, mở rộng bài toán đề nghị trong IMO shortlist 2002 (ứng với trường hợp $a = 1$). Tòa soạn tuyên dương các bạn có lời giải đúng đến từ Lâm Đồng, Nam Định, Nghệ An, Quảng Bình, Sóc Trăng. *(Nguyễn Văn Mậu)*

## Bài T12/476

*Cho tam giác nhọn $ABC$ với $AB < AC$ và đường cao $AD, BE, CF$; $EF$ cắt $BC$ tại $G$. $K$ là hình chiếu của $C$ trên $AG$. $AD$ cắt $CK$ tại $H$. $AC$ cắt $HF$ tại $L$. Chứng minh rằng $A$ là tâm đường tròn nội tiếp của tam giác $FKL$.*

**Lời giải** *(Theo bạn Nguyễn Minh Hiệu, 11T, THPT chuyên Lào Cai).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/480/figures/hinh-26-t12-476.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T12/476">
</figure>

Gọi $M = AG \cap FH$; $N = AB \cap CH$. Dễ thấy

$$F(HKNC) = (HKNC) = A(GDBC) = (GDBC) = -1.$$

Kết hợp với $FN \perp FC$, suy ra $FN$ và $FC$ là phân giác của các góc tạo bởi $FH$ và $FK$ (1).

Dễ thấy

$$K(LFHM) = (LFHM) = A(LFHM) = (CBDG) = -1.$$

Kết hợp với $KH \perp KM$, suy ra $KH$ và $KM$ là phân giác của các góc tạo bởi $KL$ và $KF$ (2).

Từ (1) và (2), chú ý rằng $A = FN \cap KM$, suy ra $A$ hoặc là tâm đường tròn nội tiếp hoặc là tâm đường tròn bàng tiếp của tam giác $FKL$. $\square$

*Nhận xét.* 1) Kết luận chính xác của bài toán này là "$A$ hoặc là tâm đường tròn nội tiếp hoặc là tâm đường tròn bàng tiếp của tam giác $FKL$". 2) Số bạn tham gia giải khá nhiều, tuy nhiên lời giải của một vài bạn hơi dài. 3) Tòa soạn tuyên dương các bạn có lời giải tương đối ngắn đến từ Vĩnh Phúc, Nam Định, Quảng Nam, Lâm Đồng, Sóc Trăng. *(Nguyễn Minh Hà)*

## Bài L1/476

*Khi tập luyện trong nhà thi đấu, cầu thủ sút đi một quả bóng theo đường thẳng với vận tốc ban đầu $v_0$, sao cho bóng chỉ trượt – không quay và không bị nẩy lên khỏi mặt sân. Giả thiết quả bóng là một hình cầu có mật độ khối lượng được phân bố đồng đều trên bề mặt. Ma sát lăn và lực cản của không khí không đáng kể, sân tập đủ rộng và phẳng. Xác định vận tốc của quả bóng, khi mà nó bắt đầu lăn không trượt.*

**Lời giải.** Gia tốc của tâm quả bóng:

$$a = -\frac{F_{ms}}{m} = -\frac{\mu mg}{m} = -\mu g.$$

Lực ma sát trượt cũng gây ra mômen làm quả bóng quay tâm với gia tốc góc $\gamma$:

$$\gamma = \frac{F_{ms} R}{I} = \frac{\mu mg \cdot R}{\dfrac{2}{3}mR^2} = \frac{3}{2}\frac{\mu g}{R}.$$

Khi quả bóng bắt đầu lăn không trượt, vận tốc của điểm tiếp xúc bằng $0$, hay:

$$v = \omega R \Leftrightarrow v_0 - \mu gt = \gamma \cdot t \cdot R = \frac{3}{2}\mu gt.$$

Suy ra thời điểm lăn không trượt: $t = \dfrac{2}{5}\dfrac{v_0}{\mu g}$.

Vận tốc tâm bóng khi lăn không trượt:

$$v = v_0 - \mu gt = \frac{3}{5}v_0. \quad \square$$

*Nhận xét.* Rất tiếc không có bạn nào gửi lời giải về Tòa soạn. *(Nguyễn Xuân Quang)*

## Bài L2/476

*Cho đoạn mạch điện có $R, L, C$ mắc nối tiếp, gồm điện trở $R = 100\,\Omega$, cuộn cảm thuần và tụ điện có điện dung $C$ thay đổi được. Điện áp xoay chiều đặt vào giữa hai đầu đoạn mạch có tần số $50\text{ Hz}$. Khi thay đổi $C$ thì thấy có hai giá trị $C_1$ và $3C_1$ đoạn mạch đều cho cùng một công suất và hai dòng điện vuông pha với nhau. Lấy $\pi^2 = 10$. Tính độ tự cảm $L$ của cuộn cảm thuần.*

**Lời giải.** Ta có $P = RI^2$, vì $R$ không đổi nên:

$$P_1 = P_2 \Leftrightarrow Z_1 = Z_2 \Leftrightarrow \frac{1}{C_1\omega} - Z_L = Z_L - \frac{1}{3C_1\omega} \Leftrightarrow Z_L = \frac{2}{3C_1\omega}.$$

Cường độ dòng điện trong hai trường hợp này vuông pha nhau tức là mỗi dòng điện đều lệch pha so với điện áp là $\dfrac{\pi}{4}$.

Vậy: $\tan\dfrac{\pi}{4} = \dfrac{Z_L - Z_C}{R}$ hay

$$\frac{\dfrac{2}{3C_1\omega} - \dfrac{1}{3C_1\omega}}{100} = 1 \Rightarrow \frac{1}{3C_1\omega} = 100.$$

Do đó $Z_L = \dfrac{2}{3C_1\omega} = 200 \Rightarrow L = \dfrac{Z_L}{\omega} = \dfrac{200}{100\pi} = \dfrac{2}{\pi}\text{ (H)}. \quad \square$

*Nhận xét.* Chúc mừng $3$ bạn đã có lời giải đúng đề ra kì này đến từ Nghệ An, Hải Dương, Vĩnh Long. *(Đặng Thị Thái Quỳnh)*
