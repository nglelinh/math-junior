---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 309)"
slug: "08-giai-bai-ky-truoc-309"
section: "Giải bài kì trước"
author: "Ban biên tập THTT"
issue: 313
month: "07"
year: 2003
magazine_pages: "12–20"
pages: "12–20"
lang: vi
permalink: /thtt/313/08-giai-bai-ky-truoc-309/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/313/photos/banner-giai-bai-ky-truoc.webp' | relative_url }}" alt="Giải bài kì trước">
</figure>

## Bài T1/309 (Lớp 6)

*So sánh giá trị của biểu thức $A = \dfrac{3}{4} + \dfrac{8}{9} + \dfrac{15}{16} + \dots + \dfrac{9999}{10000}$ với các số $98$ và $99$.*

**Lời giải.** Biến đổi:
$$A = \left(1 - \frac{1}{4}\right) + \left(1 - \frac{1}{9}\right) + \left(1 - \frac{1}{16}\right) + \dots + \left(1 - \frac{1}{10000}\right)$$
$$= \left(1 - \frac{1}{2^2}\right) + \left(1 - \frac{1}{3^2}\right) + \left(1 - \frac{1}{4^2}\right) + \dots + \left(1 - \frac{1}{100^2}\right) = 99 - B$$
trong đó $B = \dfrac{1}{2^2} + \dfrac{1}{3^2} + \dfrac{1}{4^2} + \dots + \dfrac{1}{100^2}$.

Vì $B > 0$ nên $A < 99$.

Dựa vào hệ thức $\dfrac{1}{k(k-1)} = \dfrac{1}{k-1} - \dfrac{1}{k} \ (*)$ với mọi $k \ge 2$, ta có:
$$B = \frac{1}{2^2} + \frac{1}{3^2} + \frac{1}{4^2} + \dots + \frac{1}{100^2} < \frac{1}{1 \cdot 2} + \frac{1}{2 \cdot 3} + \frac{1}{3 \cdot 4} + \dots + \frac{1}{99 \cdot 100}$$
$$= \left(1 - \frac{1}{2}\right) + \left(\frac{1}{2} - \frac{1}{3}\right) + \left(\frac{1}{3} - \frac{1}{4}\right) + \dots + \left(\frac{1}{99} - \frac{1}{100}\right) = 1 - \frac{1}{100} < 1.$$
Từ đó $A = 99 - B > 99 - 1 = 98$. Vậy $98 < A < 99$.

*Nhận xét:* 1) Rất nhiều bạn đã giải đúng; một số bạn đã chứng minh bài toán tổng quát $n - 2 < \dfrac{3}{4} + \dfrac{8}{9} + \dfrac{15}{16} + \dots + \dfrac{n^2 - 1}{n^2} < n - 1$ với $n \ge 2$. 2) Nếu đặt $B = \dfrac{1}{4} + \dfrac{1}{9} + \dfrac{1}{16} + C = \dfrac{61}{144} + C$ rồi ước lượng giá trị của $C$ nhờ $(*)$ và $\dfrac{1}{k(k+1)} < \dfrac{1}{k^2} < \dfrac{1}{k(k-1)}$ ta có $0,19 < C < 0,24$, suy ra $0,61 < B < 0,67$ và được $98,33 < A < 98,39$. *(Tổng hợp & ghi nhận nhiều bạn giải tốt từ Phú Thọ, Vĩnh Phúc, Hà Nội, Bắc Ninh, Hưng Yên, Hà Nam, Nam Định, Thái Bình, Hải Phòng, Thanh Hóa, Nghệ An, Hà Tĩnh, Quảng Bình, Quảng Nam, Quảng Ngãi, Bình Định, Khánh Hòa, TP. Hồ Chí Minh — VÂN KHANH).*

## Bài T2/309 (Lớp 7)

*Tam giác $ABC$ có $\widehat{ABC} = 30^\circ$, $\widehat{ACB} = 20^\circ$. Đường trung trực của $AC$ cắt $BC$ ở $E$ và cắt tia $BA$ ở $F$. Chứng minh rằng $AF = EF$ và $AC = BE$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/313/figures/t2-309-tam-giac-abc.svg' | relative_url }}" alt="Hình vẽ bài T2/309">
  <figcaption>Hình vẽ bài T2/309</figcaption>
</figure>

**Lời giải** *(của đa số các bạn)*.
a) Gọi $K$ là giao điểm của $AC$ và $EF$. $\triangle EAC$ cân tại $E \Rightarrow \widehat{EAK} = \widehat{ECK} = 20^\circ$. Mặt khác, $\widehat{FAC} = \widehat{ABC} + \widehat{ACB} = 50^\circ \Rightarrow \widehat{FAE} = 70^\circ \ (1)$.
   $\widehat{AEK} = \widehat{KEC} = 90^\circ - \widehat{KCE} = 70^\circ \ (2)$.
   Từ $(1)$ và $(2)$ suy ra $\triangle FAE$ cân tại $F \Rightarrow AF = EF$.

b) *Cách 1.* Hạ $EH \perp AF$ ($H \in AF$). Ta có $AK = EH$ (do $\triangle FAE$ cân). Trong tam giác vuông $BHE$ có $\widehat{B} = 30^\circ \Rightarrow EH = \dfrac{1}{2}BE$. Mặt khác, $AK = \dfrac{1}{2}AC$ suy ra $AC = BE$.

   *Cách 2.* Trên tia $KE$ lấy điểm $P$ sao cho $\triangle PAC$ là tam giác đều. Ta có:
   $$\widehat{FAP} = \widehat{FAC} + \widehat{CAP} = \widehat{ABC} + \widehat{ACB} + \widehat{CAP} = 50^\circ + 60^\circ = 110^\circ,$$
   $$\widehat{FEB} = 90^\circ + \widehat{ECK} = 110^\circ \Rightarrow \widehat{FAP} = \widehat{FEB}.$$
   Từ đó suy ra $\triangle FAP = \triangle FEB$ (c.g.c) $\Rightarrow BE = AP = AC$ (đpcm).

*Nhận xét:* Tất cả các bạn tham gia gửi bài đều có lời giải đúng. *(Ghi nhận các bạn có lời giải tốt từ Phú Thọ, Vĩnh Phúc, Bắc Ninh, Hà Tây, Hưng Yên, Thái Bình, Ninh Bình, Thanh Hóa, Nghệ An, Bình Định, Quảng Ngãi, Bạc Liêu — NGUYỄN XUÂN BÌNH).*

## Bài T3/309

*Tìm các số nguyên $x, y$ sao cho $\dfrac{x + 2y}{x^2 + y^2} = \dfrac{7}{20} \ (1)$.*

**Lời giải.** Với $x^2 + y^2 \ne 0$ thì $x + 2y > 0$ và $(1) \iff 20(x + 2y) = 7(x^2 + y^2) \ (2)$.
Do $(20, 7) = 1$, từ $(2)$ suy ra
$$\begin{cases} x + 2y = 7k \\ x^2 + y^2 = 20k \end{cases} \qquad (3)$$
với $k$ là số nguyên dương.

Ta có:
$$5(x^2 + y^2) = x^2 + 4y^2 + 4xy + 4x^2 + y^2 - 4xy = (x + 2y)^2 + (2x - y)^2 \qquad (4)$$
Thay $(3)$ vào $(4)$ được:
$$(2x - y)^2 = k(100 - 49k) \qquad (5)$$
Mặt khác từ $(4)$ có $(x + 2y)^2 \le 5(x^2 + y^2) = \dfrac{5 \cdot 20}{7}(x + 2y) \Rightarrow 0 < x + 2y < 15$.
Từ đó và $(3)$ thì $k = 1$ hoặc $k = 2$.
- Với $k = 1$ thay vào $(5)$ được $(2x - y)^2 = 51 \Rightarrow$ vô nghiệm nguyên.
- Với $k = 2$ thay vào $(5)$ được $(2x - y)^2 = 4 \Rightarrow 2x - y = 2$ hoặc $2x - y = -2$. Kết hợp với $x + 2y = 14$ suy ra $x = 2, y = 6$.

Vậy PT $(1)$ có nghiệm nguyên $x = 2, y = 6$.

*Nhận xét:* Nhiều bạn dùng BĐT Côsi – Bu-nhi-a-cốp-xki để có $(x + 2y)^2 \le 5(x^2 + y^2) \Rightarrow 0 < x + 2y < 15$ rồi giải các hệ PT tương ứng với $k = 1, 2$. *(Ghi nhận nhiều bạn giải tốt — VIỆT HẢI).*

## Bài T4/309

*Chứng minh rằng*
$$\frac{a + b}{2} \ge \sqrt{ab} + \frac{(a - b)^2(3a + b)(a + 3b)}{8(a + b)(a^2 + 6ab + b^2)} \qquad (1)$$
*trong đó $a, b$ là các số dương.*

**Lời giải.** Với $a = b$ thì $(1)$ đúng. Giả sử $a \ne b$.
$$(1) \iff \frac{a + b}{2} - \sqrt{ab} \ge \frac{(a - b)^2(3a + b)(a + 3b)}{8(a + b)(a^2 + 6ab + b^2)}$$
$$\iff (\sqrt{a} - \sqrt{b})^2 \left[1 - \frac{(\sqrt{a} + \sqrt{b})^2(3a + b)(a + 3b)}{4(a + b)(a^2 + 6ab + b^2)}\right] \ge 0$$
$$\iff 4(a + b)(a^2 + 6ab + b^2) - (a + b + 2\sqrt{ab})(3a^2 + 3b^2 + 10ab) \ge 0 \qquad (2)$$
Đặt $x = a + b$, $y = \sqrt{ab}$ thì $a^2 + b^2 = x^2 - 2y^2$. Ta có:
$$(2) \iff 4x(x^2 + 4y^2) - (x + 2y)(3x^2 + 4y^2) \ge 0 \iff (x - 2y)^3 \ge 0 \iff x \ge 2y \iff a + b \ge 2\sqrt{ab} \qquad (3)$$
$(3)$ đúng suy ra $(1)$ đúng và đẳng thức chỉ xảy ra khi $a = b$.

*Nhận xét:* Khá nhiều bạn giải bài toán này bằng cách tương tự như trên và có lời giải đúng *(VŨ ĐÌNH HÒA)*.

## Bài T5/309

*Giải bất phương trình:*
$$(x - 1)\sqrt{x^2 - 2x + 5} - 4x\sqrt{x^2 + 1} \ge 2(x + 1) \qquad (1)$$

**Lời giải.**

*Cách 1* (của bạn Nguyễn Duy Mạnh, THCS Lê Quý Đôn, Hải Dương).
$$(1) \iff (x - 1)\left(\sqrt{(x - 1)^2 + 4} + 2\right) \ge 2x\left(\sqrt{(2x)^2 + 4} + 2\right) \qquad (2)$$
- Nếu $x \le -1$ thì $0 > x - 1 \ge 2x$. Do đó $0 < \sqrt{(x - 1)^2 + 4} + 2 \le \sqrt{(2x)^2 + 4} + 2$. Vậy $(x - 1)(\sqrt{(x - 1)^2 + 4} + 2) \ge 2x(\sqrt{(2x)^2 + 4} + 2)$, BPT $(2)$ được nghiệm đúng.
- Nếu $-1 < x \le 0$ thì $x - 1 < 2x \le 0$. Suy ra $\sqrt{(x - 1)^2 + 4} + 2 > \sqrt{(2x)^2 + 4} + 2$. Từ đó $(x - 1)(\sqrt{(x - 1)^2 + 4} + 2) < 2x(\sqrt{(2x)^2 + 4} + 2)$, BPT $(2)$ vô nghiệm.
- Nếu $x > 0$, thì từ $(2)$ suy ra $x - 1 > 0$, hay $x > 1$. Do đó $0 < x - 1 < 2x$. Vậy $0 < \sqrt{(x - 1)^2 + 4} + 2 < \sqrt{(2x)^2 + 4} + 2$. Suy ra $(x - 1)(\sqrt{(x - 1)^2 + 4} + 2) < 2x(\sqrt{(2x)^2 + 4} + 2)$, mâu thuẫn với $(2)$.

Kết luận: Nghiệm của bất phương trình đã cho là $x \le -1$.

*Cách 2* (của nhiều bạn).
$$(1) \iff (x + 1)\left(2 + \sqrt{x^2 - 2x + 5}\right) + 2x\left(2\sqrt{x^2 + 1} - \sqrt{x^2 - 2x + 5}\right) \le 0$$
$$\iff (x + 1)\left(2 + \sqrt{x^2 - 2x + 5}\right) + \frac{2x(x + 1)(3x - 1)}{2\sqrt{x^2 + 1} + \sqrt{x^2 - 2x + 5}} \le 0$$
$$\iff (x + 1)\left(4\sqrt{x^2 + 1} + 2\sqrt{x^2 - 2x + 5} + 2\sqrt{x^2 + 1}\sqrt{x^2 - 2x + 5} + 7x^2 - 4x + 5\right) \le 0.$$
Do $7x^2 - 4x + 5 = (x - 2)^2 + 6x^2 + 1 > 0$ với mọi $x$, nên biểu thức trong dấu ngoặc luôn có giá trị dương. Vậy $(1) \iff x + 1 \le 0 \iff x \le -1$.

*Nhận xét:* Hầu hết các bạn có lời giải đúng và giải theo hai cách trên. Bạn Dương Bảo Nhân (9, THCS Đại Hòa, Quảng Trị) đã khái quát bài toán thành: Cho $a, b, c, d, m, k \in \mathbb{R}$, khi đó $(ax + b)(\sqrt{(ax + b)^2 + k^2} + m^2) \ge (cx + d)(\sqrt{(cx + d)^2 + k^2} + m^2) \iff ax + b \ge cx + d \iff (a - c)x \ge d - b$. *(TRẦN HỮU NAM).*

## Bài T6/309

*Trên một đường thẳng lấy ba điểm $A, B, C$ theo thứ tự. Từ điểm $A$ kẻ các tiếp tuyến $AD, AE$ với đường tròn đường kính $BC$ ($D, E$ là các tiếp điểm). Kẻ $DH \perp CE$ tại $H$. Gọi $P$ là trung điểm của $DH$. Đường thẳng $CP$ cắt đường tròn lần nữa tại $Q$. Chứng minh rằng đường tròn đi qua ba điểm $A, D, Q$ tiếp xúc với đường thẳng $AC$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/313/figures/t6-309-duong-tron-tiep-tuyen.svg' | relative_url }}" alt="Hình vẽ bài T6/309">
  <figcaption>Hình vẽ bài T6/309</figcaption>
</figure>

**Lời giải.** Ta có $ID = IE$, mà $PD = PH$ nên $IP \parallel EH$. Suy ra $\widehat{IPD} = 90^\circ$ và $\widehat{QPI} = \widehat{QCE} = \widehat{QDI}$. Do đó tứ giác $DQIP$ nội tiếp. Ta có $\widehat{DQI} = 90^\circ$. Từ đó $\widehat{QIA} = \widehat{QDI}$ (cùng phụ với $\widehat{QID}$). Nên $\widehat{QIA} = \widehat{QEA}$, tức là tứ giác $QIEA$ nội tiếp được. Khi đó $\widehat{QAC} = \widehat{QED} = \widehat{QDA}$. Vì $\widehat{QAC} = \widehat{QDA}$ nên $AC$ là tiếp tuyến của đường tròn đi qua 3 điểm $A, D, Q$ (đpcm).

*Nhận xét:* Bạn Trần Như Hải (9B, THCS Trần Phú, Hà Nam) đã chuyển bài toán thành $ABC$ là cát tuyến và điều phải chứng minh thành điều kiện cần và đủ: $AC$ tiếp xúc với đường tròn $(A, D, Q) \iff P$ là trung điểm $DH$. *(Ghi nhận nhiều bạn giải tốt — VŨ KIM THỦY).*

## Bài T7/309

*Trên đường tròn tâm $I$ nội tiếp tam giác $ABC$ lấy điểm $M$. Gọi $K, H, J$ lần lượt là hình chiếu của điểm $M$ trên các đường thẳng $AB, BC, CA$. Hãy xác định vị trí của điểm $M$ để tổng $MK + MH + MJ$ đạt:*
a) *giá trị lớn nhất;*
b) *giá trị nhỏ nhất.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/313/figures/t7-309-duong-tron-noi-tiep.svg' | relative_url }}" alt="Hình vẽ bài T7/309">
  <figcaption>Hình vẽ bài T7/309</figcaption>
</figure>

**Lời giải** *(của bạn Nguyễn Xuân Trường, 9A, THCS Giấy, Phong Châu, Phù Ninh, Phú Thọ)*. Đặt $T = MK + MH + MJ$.

- **Trường hợp 1.** $\triangle ABC$ đều thì $T$ bằng độ dài đường cao $\triangle ABC$ nên $T$ không đổi.
- **Trường hợp 2.** $\triangle ABC$ không đều. Nếu không kể đến sự sai khác về kí hiệu thì xảy ra ba trường hợp: a) $AB < BC < CA$; b) $AB = BC < CA$; c) $AB < BC = CA$. Tuy nhiên lời giải bài toán trong ba trường hợp trên hoàn toàn tương tự. Vì vậy, để cho đơn giản, ta chỉ giải bài toán trong trường hợp a).

Lấy $E, F$ thuộc $BC, CA$ (xem hình) sao cho $BE = AF = BA$; $BI$ cắt $AC$ ở $D$. Tứ giác $ABED$ nhận $BD$ làm trục đối xứng. Vì đường tròn $(I)$ tiếp xúc với $AD$ nên đường tròn $(I)$ tiếp xúc với $ED \ (1)$.

Mặt khác, $\widehat{ADB} = \widehat{DBC} + \widehat{DCB} > \widehat{DBC} = \widehat{DBA}$ suy ra $AB > AD \Rightarrow AF > AD \ (2)$.

Từ $(1), (2)$ suy ra đoạn $EF$ không cắt đường tròn $(I) \ (3)$.

Gọi $M_1, M_2$ là giao của đường tròn $(I)$ với đường thẳng qua $I$, vuông góc với $EF$. Kí hiệu $d(M, EF)$ là khoảng cách từ điểm $M$ đến đường thẳng $EF$. Theo $(3)$, $\forall M \in (I)$, ta có:
$$\begin{cases} d(M, EF) \ge d(M_1, EF) & (*) \\ d(M, EF) \le d(M_2, EF) & (**) \end{cases}$$
Đẳng thức xảy ra ở $(*) \iff M \equiv M_1$; đẳng thức xảy ra ở $(**) \iff M \equiv M_2$.

Xét:
$$\begin{aligned}
\frac{AB \cdot T}{2} &= \frac{AB \cdot MK + BE \cdot MH + AF \cdot MJ}{2} \\
&= S(MAB) + S(MBE) + S(MAF) \\
&= S(ABC) - S(CEF) - S(MEF) = S(ABC) - S(CEF) - \frac{EF}{2} \cdot d(M, EF).
\end{aligned}$$
Vì $S(ABC), S(CEF), AB, EF$ không đổi nên:
$$T_{\max} \iff M \equiv M_1; \qquad T_{\min} \iff M \equiv M_2.$$

*Nhận xét:* Bài toán này cũng có thể giải rất ngắn gọn bằng tích vô hướng của hai véctơ (vượt quá chương trình THCS). *(NGUYỄN MINH HÀ).*

## Bài T8/309

*Hãy xác định tất cả các dãy số nguyên dương $(x_n)$ ($n = 1, 2, 3, \dots$) thỏa mãn: $x_1 = 1$, $x_2 > 1$, $x_{n+2} = \dfrac{1 + x_{n+1}^4}{x_n}$ với mọi $n = 1, 2, 3, \dots$*

**Lời giải.** Đặt $x_2 = a > 1$ ta có $x_3 = a^4 + 1$. Suy ra $x_4 = \dfrac{x_3^4 + 1}{x_2} = \dfrac{aM + 2}{a}$ ($M \in \mathbb{N}^*$).
$x_4 \in \mathbb{N}^* \Rightarrow a = 2$. Tiếp theo ta chứng minh rằng dãy $(x_n)$ xác định bởi $x_1 = 1$, $x_2 = 2$,
$$x_{n+2} = \frac{x_{n+1}^4 + 1}{x_n} \qquad (1)$$
thì $x_n \in \mathbb{N}^*$ với mọi $n$.

Chứng minh bằng quy nạp: với $n = 3$, $x_3 = 17 \in \mathbb{N}^*$. Với $n > 3$: giả sử $x_1, \dots, x_n \in \mathbb{N}^*$. Ta chứng minh $x_{n+1} \in \mathbb{N}^*$. Ta có $x_n = \dfrac{x_{n-1}^4 + 1}{x_{n-2}}$, do đó:
$$x_n^4 + 1 = \frac{(x_{n-1}^4 + 1)^4}{x_{n-2}^4} + 1 = \frac{x_{n-1}^{16} + 4x_{n-1}^{12} + 6x_{n-1}^8 + 4x_{n-1}^4 + x_{n-3}x_{n-1}}{x_{n-3}x_{n-1} - 1}.$$
Vậy $(x_n^4 + 1)(x_{n-3}x_{n-1} - 1)$ chia hết cho $x_{n-1}$. Nhưng $x_{n-1}$ và $x_{n-3}x_{n-1} - 1$ là nguyên tố cùng nhau. Do đó:
$$(x_n^4 + 1) \vdots x_{n-1} \iff x_{n+1} = \frac{x_n^4 + 1}{x_{n-1}} \in \mathbb{N}^*.$$
Tóm lại chỉ có duy nhất một dãy thỏa mãn điều kiện đầu bài: đó là dãy cho bởi công thức $(1)$.

*Nhận xét:* Nhiều bạn mở rộng đúng cho $x_{n+2} = \dfrac{x_{n+1}^k + 1}{x_n}$ ($k \in \mathbb{N}^*$): chỉ có duy nhất dãy với $x_1 = 1, x_2 = 2$ (tăng khi $k > 1$, và tuần hoàn $1, 2, 3, 2, 1, 2, 3, 2, \dots$ khi $k = 1$). *(ĐẶNG HÙNG THẮNG).*

## Bài T9/309

*Giải hệ phương trình:*
$$\begin{cases} \log_2(1 + 3\cos x) = \log_3(\sin y) + 2 \\ \log_2(1 + 3\sin y) = \log_3(\cos x) + 2 \end{cases} \qquad (1)$$

**Lời giải** *(của đa số các bạn)*. Điều kiện có nghĩa: $\cos x > 0$, $\sin y > 0$. Từ hệ đã cho, ta có:
$$\log_2(1 + 3\cos x) + \log_3(\cos x) = \log_2(1 + 3\sin y) + \log_3(\sin y) \qquad (2)$$
Xét hàm số $f(t) = \log_2(1 + 3t) + \log_3 t$, với $t > 0$. Ta có:
$$f'(t) = \frac{3}{(1 + 3t)\ln 2} + \frac{1}{t\ln 3} > 0, \quad \forall t > 0.$$
Do vậy, $f(t)$ là hàm đồng biến trên $(0, +\infty)$. Từ $(2)$ có $f(\cos x) = f(\sin y)$, suy ra $\sin y = \cos x$.

Thay vào hệ PT $(1)$ ta được:
$$\log_2(1 + 3\cos x) - \log_3(\cos x) = 2 \qquad (3)$$
Xét hàm số $g(v) = \log_2(1 + 3v) - \log_3 v$, với $v = \cos x \in (0, 1]$. Ta có:
$$g'(v) = \frac{3}{(1 + 3v)\ln 2} - \frac{1}{v\ln 3} \quad \text{và } g'(v) = 0 \text{ khi } v = v_0 = \frac{\ln 2}{3(\ln 3 - \ln 2)} \in (0, 1).$$
Lập bảng biến thiên, ta thấy $g(v)$ nghịch biến từ $+\infty$ đến $g(v_0)$ trên $(0, v_0]$ và đồng biến từ $g(v_0)$ đến $2$ trên $[v_0, 1]$. Từ đây ta nhận được 2 nghiệm của $(3)$ theo $\cos x$ là $\cos x = 1$ và $\cos x = \dfrac{1}{3}$. Vậy hệ đã cho tương đương với 2 hệ:
$$\begin{cases} \cos x = 1 \\ \sin y = 1 \end{cases} \ (4) \qquad \text{và} \qquad \begin{cases} \cos x = \dfrac{1}{3} \\ \sin y = \dfrac{1}{3}. \end{cases} \ (5)$$
Giải các hệ $(4)$ và $(5)$ ta được nghiệm:
$$\begin{cases} x = 2k\pi \\ y = \dfrac{\pi}{2} + 2n\pi \end{cases} \quad \text{và} \quad \begin{cases} x = \pm \arccos\left(\dfrac{1}{3}\right) + 2k\pi \\ y = (-1)^n \arcsin\left(\dfrac{1}{3}\right) + n\pi \end{cases} \quad (k, n \in \mathbb{Z}).$$

*Nhận xét:* Có đến hơn 200 bài giải gửi đến tòa soạn có lời giải đúng và hầu hết đều được giải theo cách trên *(NGUYỄN VĂN MẬU)*.

## Bài T10/309

*Cho số nguyên dương $n$, tìm số $t = t(n)$ nhỏ nhất sao cho với mọi số thực $x_1, x_2, \dots, x_n$ luôn có*
$$\sum_{k=1}^{n} (x_1 + x_2 + \dots + x_k)^2 \le t(x_1^2 + x_2^2 + \dots + x_n^2).$$

**Lời giải** *(của các bạn Hoàng Trọng Bắc, 11B1, THPT Lê Văn Hưu, Thanh Hóa; Lê Hùng Việt Bảo, 11A, ĐHKHTN, ĐHQG Hà Nội; Nguyễn Hoàng Thanh, 12A1, PTCTT, ĐHSP Hà Nội)*.

Đặt $\alpha = \dfrac{\pi}{2n + 1}$, suy ra $\sin n\alpha = \sin(n + 1)\alpha$, $c_i = \sin i\alpha - \sin(i - 1)\alpha$, $i = 1, 2, \dots, n$, $c_i > 0$ do $0 \le (i - 1)\alpha < i\alpha < \dfrac{\pi}{2}$, $S_k = \displaystyle\sum_{i=1}^{k} c_i = \sin k\alpha$, $k = 1, 2, \dots, n$.

Với mọi $x_1, x_2, \dots, x_n \in \mathbb{R}$, áp dụng BĐT Côsi – Bu-nhi-a-cốp-xki:
$$(x_1 + x_2 + \dots + x_k)^2 \le (c_1 + c_2 + \dots + c_k)\left(\frac{x_1^2}{c_1} + \frac{x_2^2}{c_2} + \dots + \frac{x_k^2}{c_k}\right).$$
Do đó:
$$\sum_{k=1}^{n} (x_1 + x_2 + \dots + x_k)^2 \le \sum_{k=1}^{n} S_k \left(\frac{x_1^2}{c_1} + \frac{x_2^2}{c_2} + \dots + \frac{x_k^2}{c_k}\right) = \sum_{k=1}^{n} \frac{S_k + S_{k+1} + \dots + S_n}{c_k} \cdot x_k^2.$$
Ta sẽ chứng minh:
$$\frac{S_1 + S_2 + \dots + S_n}{c_1} = \frac{S_2 + S_3 + \dots + S_n}{c_2} = \dots = \frac{S_n}{c_n} = \frac{1}{4\sin^2\dfrac{\alpha}{2}}.$$
Thật vậy:
$$\begin{aligned}
\frac{S_k + S_{k+1} + \dots + S_n}{c_k} &= \frac{\sin k\alpha + \sin(k+1)\alpha + \dots + \sin n\alpha}{\sin k\alpha - \sin(k-1)\alpha} \\
&= \frac{2\sin\dfrac{\alpha}{2}(\sin k\alpha + \sin(k+1)\alpha + \dots + \sin n\alpha)}{2\sin\dfrac{\alpha}{2} \cdot 2\sin\dfrac{\alpha}{2} \cdot \cos\left(k - \dfrac{1}{2}\right)\alpha} \\
&= \frac{\cos\left(k - \dfrac{1}{2}\right)\alpha - \cos\left(n + \dfrac{1}{2}\right)\alpha}{4\sin^2\dfrac{\alpha}{2} \cdot \cos\left(k - \dfrac{1}{2}\right)\alpha} = \frac{1}{4\sin^2\dfrac{\alpha}{2}}
\end{aligned}$$
vì $\cos\left(n + \dfrac{1}{2}\right)\alpha = \cos\dfrac{\pi}{2} = 0$.

Vậy $\displaystyle\sum_{k=1}^{n} (x_1 + x_2 + \dots + x_k)^2 \le \dfrac{1}{4\sin^2\dfrac{\pi}{4n + 2}}(x_1^2 + x_2^2 + \dots + x_n^2)$.

Đẳng thức xảy ra khi và chỉ khi $\dfrac{x_1}{c_1} = \dfrac{x_2}{c_2} = \dots = \dfrac{x_n}{c_n}$, ví dụ $x_i = c_i, \ \forall i, \ 1 \le i \le n$. Do đẳng thức có xảy ra nên $t = t(n) = \dfrac{1}{4\sin^2\dfrac{\pi}{4n + 2}}$.

*Nhận xét:* Đây là bài toán thuộc "Phương pháp cân bằng hệ số". Tòa soạn nhận được lời giải của 18 bạn, nhưng chỉ có ba bạn trên giải đúng *(NGUYỄN MINH ĐỨC)*.

## Bài T11/309

*Chứng minh rằng trong tam giác $ABC$ bất kì có $\sin A \cos B + \sin B \cos C + \sin C \cos A \le \dfrac{3\sqrt{3}}{4}$. Đẳng thức xảy ra khi nào?*

**Lời giải.** *Nhận xét:* Với $x \in \left(0, \dfrac{\pi}{2}\right)$ thì $f(x) = \sin x + \dfrac{1}{2}\sin 2x \le \dfrac{3\sqrt{3}}{4}$. Thật vậy, ta có $f'(x) = \cos x + \cos 2x = (\cos x + 1)(2\cos x - 1)$. $f'(x) \ge 0 \iff \cos x \ge \dfrac{1}{2} \iff x \in \left(0, \dfrac{\pi}{3}\right]$, suy ra $f(x) \le f\left(\dfrac{\pi}{3}\right) = \dfrac{3\sqrt{3}}{4}, \ \forall x \in \left(0, \dfrac{\pi}{2}\right)$, bổ đề được chứng minh.

Trở lại bài toán, đặt $P = \sin A \cos B + \sin B \cos C + \sin C \cos A$. Không mất tính tổng quát chúng ta có thể giả sử rằng $A = \min\{A, B, C\}$. Xảy ra các khả năng:
1. $A \le B \le C$. Khi đó $(\sin A - \sin B)(\cos B - \cos C) \le 0$ và $0 < B < \dfrac{\pi}{2}$. Vậy $P \le \sin A \cos C + \sin C \cos A + \sin B \cos B = \sin B + \dfrac{1}{2}\sin 2B \le \dfrac{3\sqrt{3}}{4}$ (theo nhận xét trên).
2. $A \le C \le B$. Khi đó $(\sin B - \sin C)(\cos C - \cos A) \le 0$ và $0 < C < \dfrac{\pi}{2}$. Suy ra $P \le \sin A \cos B + \sin B \cos A + \sin C \cos C = \sin C + \dfrac{1}{2}\sin 2C \le \dfrac{3\sqrt{3}}{4}$.

Tóm lại trong cả hai khả năng trên ta đều có $P \le \dfrac{3\sqrt{3}}{4}$, dấu đẳng thức xảy ra khi và chỉ khi $\triangle ABC$ đều. *(HỒ QUANG VINH).*

## Bài T12/309

*Trong không gian cho $n$ điểm phân biệt $A_1, A_2, \dots, A_n$ ($n \ge 2$) và $n$ điểm $K_1, K_2, \dots, K_n$ sao cho $K_i$ không trùng $A_i$ với mọi $i = 1, 2, \dots, n$. Chứng minh rằng tồn tại $n$ hình cầu (bán kính dương) $S_i$ ($i = 1, 2, \dots, n$) thỏa mãn đồng thời hai điều kiện:*
1. *Các hình cầu $S_i$ đôi một không giao nhau.*
2. *Tích $\mathscr{P}_{A_i / S_i} \cdot \mathscr{P}_{K_i / S_i}$ là số âm với mọi $i = 1, 2, \dots, n$ trong đó $\mathscr{P}$ chỉ phương tích của điểm đối với hình cầu.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/313/figures/t12-309-hinh-1-hai-hinh-cau.svg' | relative_url }}" alt="Hình 1 bài T12/309">
  <figcaption>Hình 1 — Các hình cầu tâm $A_i, A_j$ bán kính $r < d/2$</figcaption>
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/313/figures/t12-309-hinh-2-phuong-tich.svg' | relative_url }}" alt="Hình 2 bài T12/309">
  <figcaption>Hình 2 — Hình cầu $S_i(A_i, \rho_i)$ chứa $A_i$ và không chứa $K_i$</figcaption>
</figure>

**Lời giải.** Gọi $d$ là khoảng cách nhỏ nhất trong số các khoảng cách $A_i A_j$ giữa các điểm $A_1, A_2, \dots, A_n$ phân biệt ($i \ne j$). Dĩ nhiên $d > 0$. Ta chọn một số $r$, sao cho $0 < r < \dfrac{d}{2}$. Thế thì $n$ hình cầu tâm $A_i$ có cùng bán kính $r$, đôi một không có điểm chung.

Lại vì $A_i$ và $K_i$ không trùng nhau với mọi $i \in \{1, 2, \dots, n\}$, ta đặt $r_i = \min\{r, A_i K_i\}$, $i = 1, 2, \dots, n$ rồi chọn $\rho_i$ sao cho $0 < \rho_i < r_i$ ($i = 1, 2, \dots, n$).

Như vậy các hình cầu $S_i(A_i, \rho_i)$ có tâm ở $A_i$ và bán kính $\rho_i$, đôi một cũng không có điểm chung (và do đó, thỏa mãn điều kiện 1) (Hình 1). Vì $A_i \in S_i$ và $K_i \notin S_i$ (do $\rho_i < r_i \le A_i K_i$) với mọi $i = 1, 2, \dots, n$, nên:
$$\mathscr{P}_{A_i / S_i} = -\rho_i^2 < 0 \quad \text{và} \quad \mathscr{P}_{K_i / S_i} = A_i K_i^2 - \rho_i^2 > 0 \quad (\forall i)$$
và từ đó ta được $\mathscr{P}_{A_i / S_i} \cdot \mathscr{P}_{K_i / S_i} < 0$ với mọi $i \in \{1, 2, \dots, n\}$ và điều kiện 2 được thỏa mãn (Hình 2).

*Nhận xét:* Có thể chọn chung $a = \min\{A_i K_i\}$ và bán kính $r$ chung thỏa $0 < r < \min\{d/2, a\}$. *(NGUYỄN ĐĂNG PHẤT).*

## Bài L1/309

*Một chất điểm bắt đầu chuyển động từ điểm $A_0(x_0, 0)$ theo chiều dương của trục $Ox$ với gia tốc không đổi $\vec{a}_1$. Cùng một lúc, chất điểm thứ hai từ điểm $B_0(0, y_0)$ cũng bắt đầu chuyển động theo chiều dương của trục $Oy$ với gia tốc không đổi $\vec{a}_2$. Hỏi sau bao lâu hai chất điểm lại gần nhau nhất và tính khoảng cách giữa chúng lúc đó. Với điều kiện nào của $a_1, a_2, x_0, y_0$ thì chúng có thể gặp nhau.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/313/figures/l1-309-hai-chat-diem.svg' | relative_url }}" alt="Hình vẽ bài L1/309">
  <figcaption>Hình vẽ bài L1/309</figcaption>
</figure>

**Lời giải.** Phương trình chuyển động của các chất điểm 1 và 2 tương ứng là $x = \dfrac{1}{2}a_1 t^2 + x_0 \ (1)$ và $y = \dfrac{1}{2}a_2 t^2 + y_0 \ (2)$. Khoảng cách $d$ giữa hai chất điểm ở thời điểm $t$:
$$d^2 = x^2 + y^2 = \frac{1}{4}(a_1^2 + a_2^2)z^2 + (a_1 x_0 + a_2 y_0)z + x_0^2 + y_0^2, \quad \text{với } z = t^2.$$
Suy ra:
$$d_{\min}^2 = \frac{4ac - b^2}{4a} = \frac{(a_1 y_0 - a_2 x_0)^2}{a_1^2 + a_2^2} \quad \text{hay} \quad d_{\min} = \frac{|a_1 y_0 - a_2 x_0|}{\sqrt{a_1^2 + a_2^2}} \qquad (3)$$
Từ đó $z = t^2 = -\dfrac{b}{2a} \Rightarrow t = \sqrt{\dfrac{-2(a_1 x_0 + a_2 y_0)}{a_1^2 + a_2^2}} \ (4)$.

Từ $(4)$ ta thấy để bài toán có nghiệm, phải có $\dfrac{x_0}{a_2} + \dfrac{y_0}{a_1} \le 0$ *(hay $a_1 x_0 + a_2 y_0 \le 0$)*. Muốn cho 2 chất điểm gặp nhau: $d_{\min} = 0 \Rightarrow \dfrac{a_1}{a_2} = \dfrac{x_0}{y_0}$. *(MAI ANH).*

## Bài L2/309

*Một thanh đồng chất, tiết diện đều có khối lượng $m$ được treo bằng 4 sợi dây đàn hồi giống nhau, song song với nhau và cách đều nhau (hình vẽ). Người ta bỏ sợi dây $a$ đi. Để giảm sự nguy hiểm có người nói phải bỏ bớt sợi dây $d$, điều đó có đúng không? Tìm lực căng của các sợi dây $b, c, d$ sau khi bỏ sợi dây $a$, cho biết các dây đàn hồi tuân theo định luật Húc.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/313/figures/l2-309-thanh-treo-bon-day.svg' | relative_url }}" alt="Hình vẽ bài L2/309">
  <figcaption>Hình vẽ bài L2/309</figcaption>
</figure>

**Lời giải.**
- Nếu bỏ dây $d$, ta có:
  $$T'_b = T'_c = \frac{mg}{2} \qquad (1)$$
- Nếu không bỏ dây $d$ ta có:
  $$T_b + T_c + T_d = mg \ (2), \quad \text{và} \quad mg\frac{l}{2} = T_b \frac{2l}{3} + T_c \frac{l}{3}$$
  (áp dụng quy tắc momen với trục quay qua $D$; $l$ là chiều dài của thanh). Suy ra $2T_b + T_c = \dfrac{3}{2}mg \ (3)$. Từ $(2)$ và $(3)$ tìm được $T_b = \dfrac{mg}{2} + T_d > \dfrac{mg}{2}$. Như vậy dây $b$ dễ đứt hơn khi không bỏ dây $d$. Tức là nên bỏ dây $d$.
- Giả sử độ giãn các dây $b, c, d$ tương ứng là $\Delta l_b, \Delta l_c, \Delta l_d$. Từ tính chất đường trung bình hình thang ta có $\Delta l_b + \Delta l_d = 2\Delta l_c$, hay $T_b + T_d = 2T_c \ (4)$. Từ $(2), (3)$ và $(4)$ tìm được:
  $$T_b = \frac{7}{12}mg; \qquad T_c = \frac{mg}{3}; \qquad T_d = \frac{mg}{12}.$$
*(MAI ANH).*
