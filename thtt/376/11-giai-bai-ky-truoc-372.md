---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 372) & Đọc lại cho đúng"
slug: "11-giai-bai-ky-truoc-372"
section: "Giải bài kì trước"
author: "Nhiều tác giả"
issue: 376
month: "10"
year: 2008
magazine_pages: "18–27"
pages: "18–27"
lang: vi
permalink: /thtt/376/11-giai-bai-ky-truoc-372/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/376/photos/muc-giai-bai-ky-truoc.webp' | relative_url }}" alt="Chuyên mục Giải bài kì trước">
</figure>

## Bài T1/372
*Cho tổng gồm $2007$ số hạng $A = \dfrac{1}{1^2} + \dfrac{1}{2^3} + \dfrac{1}{3^4} + \dots + \dfrac{1}{2007^{2008}}$. Chứng minh rằng giá trị của $A$ là số không nguyên.*

**Lời giải.** Số nguyên tố lớn nhất không vượt quá $2007$ là $2003$. Quy đồng mẫu số ta được $A = \dfrac{B}{C}$ với $C = 1^2 \cdot 2^3 \cdot 3^4 \cdots 2007^{2008}$ chia hết cho $2003^{2004}$. Tử số của số hạng $\dfrac{1}{2003^{2004}}$ không chia hết cho $2003$, còn tử số của tất cả các số hạng còn lại đều chia hết cho $2003^{2004}$, do đó $B$ không chia hết cho $2003$. Vậy $A$ không phải là số nguyên.

*Nhận xét (Việt Hải).* Nhiều bạn còn dùng bất đẳng thức $\dfrac{1}{n^{n+1}} < \dfrac{1}{n^2} < \dfrac{1}{n(n - 1)} = \dfrac{1}{n - 1} - \dfrac{1}{n}$ ($n \ge 2$) để suy ra $1 < A < 2$, nên $A$ không nguyên.

## Bài T2/372
*Cho đa thức bậc ba $P(x) = x^3 - 7x^2 + 14x - 8$. Chứng minh rằng với mỗi số tự nhiên $n$ đều tồn tại bộ ba số nguyên phân biệt $a_1, a_2, a_3$ thỏa mãn: i) $|a_i - a_j| < 5$ với mọi $i, j \in \{1, 2, 3\}$; ii) $P(a_i) \ne 0$ và $P(a_i) \mathrel{\vdots} 5^n$ với mọi $i \in \{1, 2, 3\}$.*

**Lời giải.** Phân tích $P(x) = (x - 1)(x - 2)(x - 4)$.
- Với $n = 0$ ($5^0 = 1$): chọn $a_1 = 5, a_2 = 6, a_3 = 7$, thỏa mãn cả hai điều kiện.
- Với $n \ge 1$: chọn $a_1 = 5^n + 1, a_2 = 5^n + 2, a_3 = 5^n + 4$. Dễ thấy $|a_i - a_j| < 5$; vì $5^n \ge 5$ nên $a_i - 1, a_i - 2, a_i - 4 > 0 \Rightarrow P(a_i) > 0$. Đồng thời $P(a_1) \mathrel{\vdots} (a_1 - 1) = 5^n$, $P(a_2) \mathrel{\vdots} (a_2 - 2) = 5^n$, $P(a_3) \mathrel{\vdots} (a_3 - 4) = 5^n$.

*Nhận xét (Nguyễn Xuân Bình).* Mấu chốt của bài toán là phân tích $P(x)$ thành nhân tử.

## Bài T3/372
*Tìm các số nguyên $x, y$ thỏa mãn $\underbrace{\sqrt[n]{x + \sqrt[n]{x + \dots + \sqrt[n]{x}}}}_{m\text{ dấu căn}} = y$ $(1)$ với $m, n$ là các số tự nhiên lớn hơn $2$.*

**Lời giải.** Nhận xét nếu $(1)$ có nghiệm âm $(x; y)$ ($n$ lẻ) thì $(-x; -y)$ là nghiệm dương.
- $(x; y) = (0; 0)$ là một nghiệm.
- Giả sử có nghiệm dương $x > 0, y > 0$. Khi đó $x < y^n$ và $\underbrace{\sqrt[n]{x + \dots + \sqrt[n]{x}}}_{m - 1\text{ dấu căn}} = y^n - x$ là số nguyên dương. Lặp lại lập luận suy ra $a = \sqrt[n]{x}$ và $b = \sqrt[n]{x + \sqrt[n]{x}}$ đều là các số nguyên dương. Do $n > 2$ nên $(a + 1)^n > a^n + a > a^n$, hay $a + 1 > \sqrt[n]{a^n + a} > a$, tức là $a + 1 > b > a$ (vô lí với $a, b \in \mathbb{N}^*$).

Vậy $x = 0, y = 0$ là nghiệm nguyên duy nhất. *(Nhận xét: Trần Hữu Nam).*

## Bài T4/372
*Cho $x > 2$. Chứng minh rằng $\dfrac{x}{2} + \dfrac{8x^3}{(x - 2)(x + 2)^2} > 9$ $(1)$.*

**Lời giải.**
*Cách 1.* Với $x > 2$ thì $(x - 2)(x + 2)^2 > 0$, nên

$$(1) \Leftrightarrow x^4 - 40x^2 + 64x + 144 > 0 \Leftrightarrow (x - 4)^2(x + 4)^2 - 8(x - 4)^2 + 16 > 0$$

$$\Leftrightarrow (x - 4)^2(x^2 + 8x + 8) + 16 > 0 \quad (\text{luôn đúng với } x > 2).$$

*Cách 2.* Đặt $M = x^4 - 40x^2 + 64x + 144$:
- Nếu $x > 4$: $M > x^4 - 40x^2 + 64 \cdot 4 + 144 = (x^2 - 20)^2 \ge 0$.
- Nếu $2 < x \le 4$: $M = (x^2 - 12)^2 + 16x(4 - x) > 0$.

*(Nhận xét: Phạm Thị Bạch Ngọc).*

## Bài T5/372
*Cho ngũ giác $ABCDE$ nội tiếp đường tròn tâm $O$ bán kính $R$ với $AB = CD = EA = R$. Gọi $M, N$ theo thứ tự là trung điểm của $BC$ và $DE$. Chứng minh rằng tam giác $AMN$ là tam giác đều.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/376/figures/11-t5-372.svg' | relative_url }}" alt="Hình vẽ Bài T5/372">
  <figcaption>Hình vẽ Bài T5/372</figcaption>
</figure>

**Lời giải.** Từ giả thiết có $\widehat{AOB} = \widehat{COD} = \widehat{EOA} = 60^\circ$, suy ra $\widehat{BOC} + \widehat{EOD} = 180^\circ$. Do $M, N$ là trung điểm $BC, DE$ nên $\widehat{BOM} + \widehat{EON} = 90^\circ$.

Hai tam giác vuông $BOM$ và $OEN$ có $BO = OE = R$, $\widehat{BOM} = \widehat{OEN}$ (cùng phụ $\widehat{EON}$) nên bằng nhau, suy ra $OM = EN$. Xét $\triangle AOM$ và $\triangle AEN$ có $AO = AE = R$, $OM = EN$ và $\widehat{AOM} = 60^\circ + \widehat{BOM} = \widehat{AEO} + \widehat{OEN} = \widehat{AEN}$, suy ra $\triangle AOM = \triangle AEN$ (c.g.c). Do đó $AM = AN$ và $\widehat{MAO} = \widehat{NAE}$, suy ra $\widehat{MAN} = \widehat{EAO} = 60^\circ$. Vậy $\triangle AMN$ đều.

*Nhận xét (Phan Thị Minh Nguyệt).* Bạn Nguyễn Văn Huyện (11A2, THPT Nguyễn Trung Trực, Tri Tôn, An Giang) mở rộng bài toán: chu vi lớn nhất của $\triangle AMN$ là $\dfrac{3R(1 + \sqrt{3})}{2}$ khi $BC = R\sqrt{2}$.

## Bài T6/372
*Tồn tại hay không hai số nguyên dương phân biệt $a, b$ sao cho $b^n + n$ chia hết cho $a^n + n$ với mọi số nguyên dương $n$?*

**Lời giải.** Giả sử tồn tại $a, b$ như vậy thì $b > a$. Chọn số nguyên tố $p > b$ và đặt $n = (a + 1)(p - 1) + 1 = (a + 1)p - a$, suy ra $n \equiv -a \pmod{p}$ $(1)$.

Vì $a < b < p$ nên $(a, p) = (b, p) = 1$. Theo định lí nhỏ Fermat: $a^{p-1} \equiv 1 \pmod{p} \Rightarrow a^n = a^{(a+1)(p-1)+1} \equiv a \pmod{p}$ $(2)$, và tương tự $b^n \equiv b \pmod{p}$ $(3)$.

Từ $(1)$ và $(2)$ suy ra $a^n + n \equiv 0 \pmod{p}$, do đó $b^n + n \equiv 0 \pmod{p}$. Mặt khác từ $(1)$ và $(3)$ suy ra $b^n + n \equiv b - a \pmod{p}$, dẫn đến $(b - a) \mathrel{\vdots} p$ (vô lí vì $0 < b - a < p$). Vậy không tồn tại hai số nguyên dương $a, b$ thỏa mãn đề bài. *(Nhận xét: Nguyễn Anh Dũng).*

## Bài T7/372
*Gọi $S$ là tập hợp các cặp số thực $(\alpha, \beta)$ thỏa mãn phương trình $x^3 - 6x^2 + \alpha x - \beta = 0$ có ba nghiệm thực (không nhất thiết phân biệt) lớn hơn $1$. Tìm giá trị lớn nhất của $T = 8\alpha - 3\beta$ khi $(\alpha, \beta) \in S$.*

**Lời giải.** Gọi $a, b, c$ là ba nghiệm thực; theo định lí Viète có $a + b + c = 6$, $ab + bc + ca = \alpha$, $abc = \beta$.

*Cách 1.* Theo BĐT Cauchy có $bc \le \dfrac{(b + c)^2}{4} = \dfrac{(6 - a)^2}{4}$. Giả sử $a \le b \le c$ thì $a \le 2 \Rightarrow 8 - 3a > 0$, nên

$$T = 8\alpha - 3\beta = 8a(6 - a) + bc(8 - 3a) \le 8a(6 - a) + \frac{(6 - a)^2}{4}(8 - 3a) = -\frac{3a(a - 2)^2}{4} + 72 \le 72.$$

*Cách 2.* Dùng BĐT quen thuộc $(a + b - c)(a - b + c)(b + c - a) \le abc$ với $a + b + c = 6$: $(6 - 2a)(6 - 2b)(6 - 2c) \le abc \Leftrightarrow 3abc \ge -72 + 8(ab + bc + ca) \Leftrightarrow 8\alpha - 3\beta \le 72$.

Đẳng thức xảy ra khi và chỉ khi $a = b = c = 2$, tức $\alpha = 12, \beta = 8$. Vậy $T_{\max} = 72$. *(Nhận xét: Nguyễn Thanh Hồng).*

## Bài T8/372
*Cho tam giác nhọn $ABC$ với $Q$ là tâm đường tròn Euler của nó. Đường tròn ngoại tiếp tam giác $ABC$ bán kính $R$ cắt $AQ, BQ, CQ$ lần nữa tại $M, N, P$ theo thứ tự. Chứng minh rằng $\dfrac{1}{QM} + \dfrac{1}{QN} + \dfrac{1}{QP} \ge \dfrac{3}{R}$.*

**Lời giải** *(Theo bạn Trần Văn Hạnh, 11A5, THPT Ninh Giang, Hải Dương)*. Gọi $G, H$ là trọng tâm và trực tâm $\triangle ABC$. Ta có $O, G, Q, H$ thẳng hàng, $\overrightarrow{OG} = \dfrac{1}{3}\overrightarrow{OH}$ và $\overrightarrow{OQ} = \dfrac{1}{2}\overrightarrow{OH}$, suy ra $OG \le OQ$ $(1)$.

Mặt khác $AQ \cdot QM = R^2 - OQ^2$, nên

$$\frac{R}{QM} = \frac{AQ \cdot AO}{R^2 - OQ^2} \ge \frac{\overrightarrow{AQ} \cdot \overrightarrow{AO}}{R^2 - OQ^2}.$$

Tương tự cho $QN, QP$ rồi cộng lại:

$$\frac{R}{QM} + \frac{R}{QN} + \frac{R}{QP} \ge \frac{\sum (\overrightarrow{AO} + \overrightarrow{OQ})\cdot\overrightarrow{AO}}{R^2 - OQ^2} = \frac{3R^2 + \overrightarrow{OQ}\cdot(\overrightarrow{AO} + \overrightarrow{BO} + \overrightarrow{CO})}{R^2 - OQ^2}$$

$$= \frac{3R^2 + 3\overrightarrow{OQ}\cdot\overrightarrow{GO}}{R^2 - OQ^2} = \frac{3R^2 - 3OQ \cdot OG}{R^2 - OQ^2} \ge \frac{3R^2 - 3OQ^2}{R^2 - OQ^2} = 3.$$

Do đó $\dfrac{1}{QM} + \dfrac{1}{QN} + \dfrac{1}{QP} \ge \dfrac{3}{R}$. Đẳng thức xảy ra khi và chỉ khi $\triangle ABC$ đều. *(Nhận xét: Nguyễn Minh Hà).*

## Bài T9/372
*Tìm phần nguyên của $A = \sqrt[n]{1 - \dfrac{x}{2008}} + \sqrt[m]{1 + \dfrac{x}{2008}}$ với $x \in [-2008; 2008]$ và $m, n \in \mathbb{N}$, $m \ge n \ge 2$.*

**Lời giải.**
- Nếu $x = 2008$ hoặc $x = -2008$ thì $[A] = 1$.
- Nếu $x = 0$ thì $[A] = 2$.
- Nếu $-2008 < x < 2008, x \ne 0$: đặt $y = \dfrac{x}{2008} \in (-1; 1) \setminus \{0\}$, ta có $A = \sqrt[n]{1 - y} + \sqrt[m]{1 + y} > 1$ $(1)$. Áp dụng BĐT Cauchy có $\sqrt[n]{1 - y} < 1 - \dfrac{y}{n}$ và $\sqrt[m]{1 + y} < 1 + \dfrac{y}{m}$, suy ra $A < 2 + y\left(\dfrac{1}{m} - \dfrac{1}{n}\right)$ $(2)$.
  - Với $m = n$ hoặc $0 < y < 1$: $1 < A < 2 \Rightarrow [A] = 1$.
  - Với $m > n \ge 2$ và $-1 < y < 0$: $2 + y\left(\dfrac{1}{m} - \dfrac{1}{n}\right) = 2 + |y|\left(\dfrac{1}{n} - \dfrac{1}{m}\right) < 2 + \dfrac{1}{2} < 3$, nên $[A] \in \{1; 2\}$ tùy theo $x, m, n$ (chẳng hạn $x = -2007, n = 2$: $[A] = 1$ nếu $3 \le m \le 14$, và $[A] = 2$ nếu $m \ge 15$). *(Nhận xét: Việt Hải).*

## Bài T10/372
*Cho bộ $n$ ($n > 1$) số thực $(a_1, \dots, a_n)$ thỏa mãn $3\sum\limits_{i=1}^{n} a_i^2 = 502$ $(1)$.*
*a) Chứng minh rằng $\min\limits_{1 \le i < j \le n} |a_j - a_i| \le \sqrt{\dfrac{2008}{n(n^2 - 1)}}$ $(2)$.*
*b) Xây dựng bộ số đạt dấu bằng.*

**Lời giải.** Giả sử $a_1 \le a_2 \le \dots \le a_n$ và đặt $p = \min\limits_{1 \le i \le n-1}(a_{i+1} - a_i)$. Khi đó $a_j - a_i \ge (j - i)p$, suy ra

$$\sum_{1 \le i < j \le n} (a_j - a_i)^2 \ge \left(\sum_{1 \le i < j \le n} (j - i)^2\right) p^2. \qquad (3)$$

Ta có $\sum\limits_{1 \le i < j \le n} (a_j - a_i)^2 = n\sum\limits_{i=1}^{n} a_i^2 - \left(\sum\limits_{i=1}^{n} a_i\right)^2 \le \dfrac{502n}{3}$ $(4)$, và

$$\sum_{1 \le i < j \le n} (j - i)^2 = n\sum_{i=1}^{n} i^2 - \left(\sum_{i=1}^{n} i\right)^2 = \frac{n^2(n^2 - 1)}{12}. \qquad (5)$$

Từ $(3), (4), (5)$ suy ra $\dfrac{502n}{3} \ge \dfrac{n^2(n^2 - 1)}{12}p^2 \Rightarrow p^2 \le \dfrac{2008}{n(n^2 - 1)}$.

b) Dấu bằng xảy ra khi và chỉ khi $a_i$ lập thành cấp số cộng công sai $d = \sqrt{\dfrac{2008}{n(n^2 - 1)}}$ và $\sum a_i = 0$, tức là $a_i = \left(i - \dfrac{n + 1}{2}\right)d$ ($i = 1, \dots, n$). *(Nhận xét: Nguyễn Minh Đức).*

## Bài T11/372
*Cho hàm số $f(x)$ xác định trên $[1; +\infty)$ thỏa mãn $f(1) = \dfrac{1}{4 \cdot 2008}$ và $f(x) + 2007(f(x))^2 = f(x + 1)$ với mọi $x \ge 1$. Tìm $\lim\limits_{n \to +\infty}\left(\dfrac{f(1)}{f(2)} + \dfrac{f(2)}{f(3)} + \dots + \dfrac{f(n)}{f(n + 1)}\right)$.*

**Lời giải.** Viết lại $2007(f(x))^2 = f(x + 1) - f(x) \Rightarrow \dfrac{f(x)}{f(x + 1)} = \dfrac{1}{2007}\left(\dfrac{1}{f(x)} - \dfrac{1}{f(x + 1)}\right)$. Lấy tổng từ $1$ đến $n$ ta được

$$\sum_{k=1}^{n} \frac{f(k)}{f(k + 1)} = \frac{1}{2007}\left(\frac{1}{f(1)} - \frac{1}{f(n + 1)}\right) = \frac{4 \cdot 2008}{2007} - \frac{1}{2007 f(n + 1)}.$$

Dãy $(f(n))$ tăng và dương; nếu có giới hạn hữu hạn $a > 0$ thì $2007a^2 = a - a = 0 \Rightarrow a = 0$ (vô lí). Vậy $\lim f(n + 1) = +\infty$, do đó giới hạn cần tìm bằng $\dfrac{4 \cdot 2008}{2007}$. *(Nhận xét: Nguyễn Văn Mậu — đính chính đề T11/372 đã in sai ở số 372).*

## Bài T12/372
*Các đường phân giác trong $AA_1, BB_1, CC_1$ của $\triangle ABC$ chu vi $p$ cắt $B_1C_1, C_1A_1, A_1B_1$ tại $A_2, B_2, C_2$. Đường thẳng qua $A_2$ song song $BC$ cắt $AB, AC$ tại $A_3, A_4$; tương tự xác định $B_3, B_4$ và $C_3, C_4$. Chứng minh rằng $AB_4 + BC_4 + CA_4 + BA_3 + CB_3 + AC_3 \le p$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/376/figures/11-t12-372.svg' | relative_url }}" alt="Hình vẽ Bài T12/372">
  <figcaption>Hình vẽ Bài T12/372</figcaption>
</figure>

**Lời giải.** Đặt $BC = a, AC = b, AB = c$. Vì $A_3A_4 \parallel BC$ nên $\dfrac{BA_3 + CA_4}{b + c} = 1 - \dfrac{AA_2}{AA_1}$ $(1)$. Ta có $AC_1 = \dfrac{bc}{a + b}$, $AB_1 = \dfrac{bc}{a + c}$. Dùng công thức đường phân giác cho $\triangle ABC$ và $\triangle AB_1C_1$:

$$AA_1 = \frac{2bc\cos\frac{A}{2}}{b + c}, \qquad AA_2 = \frac{2AB_1 \cdot AC_1\cos\frac{A}{2}}{AB_1 + AC_1} \Rightarrow \frac{AA_2}{AA_1} = \frac{b + c}{2a + b + c}.$$

Từ đó theo BĐT Cauchy:

$$BA_3 + CA_4 = \frac{2a(b + c)}{2a + b + c} \le \frac{2a + b + c}{4}.$$

Viết hai bất đẳng thức tương tự rồi cộng vế theo vế thu được $AB_4 + BC_4 + CA_4 + BA_3 + CB_3 + AC_3 \le a + b + c = p$. Đẳng thức xảy ra khi và chỉ khi $\triangle ABC$ đều. *(Nhận xét: Hồ Quang Vinh).*

## Bài L1/372
*Về phía đầu một con tàu đang chuyển động với gia tốc không đổi $a = 2{,}00\,\text{m/s}^2$, một máy phóng bóng phóng quả bóng với vận tốc $v_0 = 25{,}0\,\text{m/s}$ đối với tàu hướng về phía đuôi tàu. Quả bóng đạt độ cao cực đại $h = 10{,}0\,\text{m}$. Tính góc ném $\alpha$ và tầm xa $x$ trên sàn tàu.*

**Lời giải.** Chọn hệ quy chiếu gắn với tàu ($Oy$ thẳng đứng lên trên, $Ox$ hướng về đuôi tàu):

$$x = v_0\cos\alpha \cdot t \pm \frac{1}{2}at^2, \qquad y = v_0\sin\alpha \cdot t - \frac{1}{2}gt^2$$

(dấu $+$ khi tàu nhanh dần đều, dấu $-$ khi tàu chậm dần đều).
a) Tại độ cao cực đại $t_1 = \dfrac{v_0\sin\alpha}{g}$, suy ra $\sin\alpha = \dfrac{\sqrt{2gh}}{v_0} = \dfrac{2\sqrt{2}}{5} \Rightarrow \alpha \approx 34{,}45^\circ$ (với $g = 10\,\text{m/s}^2$).
b) Thời gian bay $t = 2t_1 = \dfrac{2v_0\sin\alpha}{g}$, thay vào $x$ được $x = \dfrac{v_0^2\sin 2\alpha}{g} \pm \dfrac{2av_0^2\sin^2\alpha}{g}$:
- Tàu nhanh dần đều: $x \approx 66{,}3\,\text{m}$.
- Tàu chậm dần đều: $x \approx 50{,}3\,\text{m}$.

*(Nhận xét: Nguyễn Xuân Quang — chỉ có bạn Nguyễn Ngọc Duy, 11 Lí, THPT chuyên Lê Khiết, Quảng Ngãi xét đủ hai trường hợp).*

## Bài L2/372
*Một xylanh thẳng đứng tiết diện $S = 40\,\text{cm}^2$ chia làm hai ngăn $B$ (trên) và $C$ (dưới) bởi pittông nặng $F = 60\,\text{N}$. Ban đầu mỗi ngăn có thể tích $V = 2{,}4\,\text{l}$, áp suất ngăn $B$ là $p_B = 1{,}5 \cdot 10^4\,\text{N/m}^2$. Tăng áp suất ngăn $B$ lên gấp đôi (nhiệt độ ngăn $C$ không đổi). Tính công mà khí ngăn $B$ thực hiện.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/376/figures/11-l2-372.svg' | relative_url }}" alt="Hình vẽ xylanh hai ngăn B và C — Bài L2/372">
  <figcaption>Hình vẽ Bài L2/372</figcaption>
</figure>

**Lời giải.** Áp suất do trọng lượng pittông là $p = \dfrac{F}{S}$, nên $p_C = p_B + p$ và $p_C' = 2p_B + p$.
- Công nén đẳng nhiệt khí ở ngăn $C$: $A_1 = p_C V_C \ln\dfrac{p_C'}{p_C} = \left(p_B + \dfrac{F}{S}\right) V_C \ln\left(\dfrac{2p_B S + F}{p_B S + F}\right)$.
- Công của trọng lực pittông: vì $V_C' = \dfrac{p_C}{p_C'}V_C$ nên $\Delta h = \dfrac{V_C - V_C'}{S} = \dfrac{p_B V_C}{S(2p_B + p)}$, suy ra $A_2 = F\Delta h = \dfrac{Fp_B V_C}{2p_B S + F}$.
- Công của khối khí ngăn $B$: $A = A_1 - A_2 \approx 17{,}2\,\text{J}$. *(Nhận xét: Nguyễn Văn Thuận).*

## Đọc lại cho đúng

Trong lời giải bài **T4/371** (THTT số 375), lập luận *"do vế trái không đổi trong phép hoán vị vòng quanh $a, b, c$ nên có thể giả thiết $a \ge b \ge c > 0$"* là chưa chính xác (chỉ được giả thiết $a = \max\{a, b, c\}$). Để lời giải đầy đủ, cần bổ sung trường hợp $a \ge c \ge b > 0$: khi đó $a^2 - b^2 \ge 0$, $c^2 - b^2 \ge 0$ và $\sqrt{a + c} \ge \sqrt{a + b} \ge \sqrt{b + c} > 0$, nên

$$\frac{a^2 - b^2}{\sqrt{b + c}} + \frac{b^2 - c^2}{\sqrt{c + a}} + \frac{c^2 - a^2}{\sqrt{a + b}} \ge \frac{a^2 - b^2}{\sqrt{a + b}} + \frac{b^2 - c^2}{\sqrt{c + a}} + \frac{c^2 - a^2}{\sqrt{a + b}} = \frac{c^2 - b^2}{\sqrt{a + b}} + \frac{b^2 - c^2}{\sqrt{c + a}} \ge \frac{c^2 - b^2}{\sqrt{a + c}} + \frac{b^2 - c^2}{\sqrt{c + a}} = 0.$$

*Thành thật xin lỗi bạn đọc — THTT.*
