---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 358)"
slug: "11-giai-bai-ky-truoc-358"
section: "Giải bài kì trước"
author: "Tòa soạn THTT"
issue: 362
month: "08"
year: 2007
magazine_pages: "18–27, tiếp tr. 9"
pages: "18–27, 9"
lang: vi
permalink: /thtt/362/11-giai-bai-ky-truoc-358/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/362/photos/banner-giai-bai-ky-truoc.webp' | relative_url }}" alt="Chuyên mục Giải bài kì trước">
</figure>

### Bài T1/358 (Lớp 6)

*Cho các số dương $a, b, c$ thỏa mãn $a^3 + b^3 = c^3$. So sánh $a^{2007} + b^{2007}$ và $c^{2007}$.*

**Lời giải.** Chú ý rằng với số $x$ ta có: $0 < x < 1 \iff 0 < x^n < 1$ với mỗi số nguyên dương $n$, và lúc đó $x^n < x^m \iff m < n$.

Từ giả thiết $a^3 + b^3 = c^3$ với $a, b, c > 0$, ta có $a^3 < c^3$ hay $\left(\dfrac{a}{c}\right)^3 < 1$ nên $\dfrac{a}{c} < 1$ và $\left(\dfrac{a}{c}\right)^{2007} < \left(\dfrac{a}{c}\right)^3$. Tương tự $\left(\dfrac{b}{c}\right)^{2007} < \left(\dfrac{b}{c}\right)^3$.

Từ đó $\dfrac{a^{2007}}{c^{2007}} + \dfrac{b^{2007}}{c^{2007}} < \dfrac{a^3}{c^3} + \dfrac{b^3}{c^3} = 1$, suy ra $a^{2007} + b^{2007} < c^{2007}$. $\square$

*Nhận xét (Việt Hải).* Nhiều bạn tổng quát: nếu $a^n + b^n = c^n$ ($a,b,c > 0$) thì $a^m + b^m < c^m$ với mọi $m > n$ và $a^k + b^k > c^k$ với mọi $1 \le k < n$. Nhiều học sinh ở Phú Thọ, Vĩnh Phúc, Hà Nội, Hưng Yên, Nghệ An, Hà Tĩnh, Bạc Liêu có lời giải tốt.

### Bài T2/358 (Lớp 7)

*Cho tam giác $ABC$ cân tại $A$. Gọi $E$ là điểm tùy ý nằm giữa $B$ và $C$. Đường thẳng qua $E$ vuông góc với $AB$ và đường thẳng qua $C$ vuông góc với $AC$ cắt nhau ở $D$. Gọi $K$ là trung điểm của $BE$. Tính độ lớn của góc $AKD$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/362/figures/giai-t2-358.svg' | relative_url }}" alt="Hình vẽ lời giải bài T2/358">
  <figcaption>Hình vẽ bài T2/358</figcaption>
</figure>

**Lời giải** *(theo bạn Cao Thanh Tùng, 7A, THCS Nhữ Bá Sỹ, Hoằng Hóa, Thanh Hóa).*

Gọi $F$ là giao của $DE$ và $AB$. Ta có $\widehat{DCE} + \widehat{ACB} = 90^\circ$ (vì $DC \perp AC$), $\widehat{ACB} = \widehat{ABC}$ ($\triangle ABC$ cân tại $A$), $\widehat{FEB} + \widehat{ABC} = 90^\circ$ ($DE \perp AB$), và $\widehat{FEB} = \widehat{DEC}$ (đối đỉnh). Suy ra $\widehat{DCE} = \widehat{DEC} \implies \triangle DEC$ cân tại $D \implies DC = DE$ (1).

Trên tia đối của tia $KD$ lấy điểm $L$ sao cho $KL = KD$. Theo giả thiết $KB = KE$, nên $\triangle KBL = \triangle KED$ (c.g.c) $\implies BL = ED$ (2) và $\widehat{BLK} = \widehat{EDK}$ (3).

Từ (1) và (2) suy ra $DC = LB$. Từ (3) suy ra $LB \parallel ED \implies LB \perp AB \implies \widehat{LBA} = 90^\circ = \widehat{DCA}$. Mặt khác $AB = AC$ nên $\triangle ABL = \triangle ACD \implies AL = AD$. Vì $KL = KD$ nên $AK \perp LD$, vậy $\widehat{AKD} = 90^\circ$. $\square$

*Nhận xét (Nguyễn Minh Hà).* Các bạn ở Hà Nội, Nghệ An và tập thể lớp 7A, 7A1 THCS Yên Lạc (Vĩnh Phúc) có lời giải tốt.

### Bài T3/358

*Tìm số nguyên $n$ ($n > 1$) bé nhất sao cho $\dfrac{1^2 + 2^2 + \dots + n^2}{n}$ là một số chính phương.*

**Lời giải** *(theo bạn Lê Trọng Tín, 9A, THCS Yên Phong, Bắc Ninh).*

Ta có $\dfrac{1^2 + 2^2 + \dots + n^2}{n} = \dfrac{(n+1)(2n+1)}{6}$. Giả sử $(n+1)(2n+1) = 6k^2$ ($k \in \mathbb{N}^*$) (1).

Do $2n+1$ lẻ nên $n+1$ chẵn, vậy $n$ lẻ. Đặt $n = 2m + 1$ ($m \in \mathbb{N}^*$) và thay vào (1) ta có $(m+1)(4m+3) = 3k^2$.

Do $(m+1; 4m+3) = 1$ và $4m+3$ không phải số chính phương nên $m+1 = a^2, \, 4m+3 = 3b^2$ ($a, b \in \mathbb{N}^*, ab = k$). Từ đó $4a^2 - 3b^2 = 1 \iff (2a-1)(2a+1) = 3b^2$. Vì $(2a-1; 2a+1) = 1$ nên có hai khả năng:
- a) $2a-1 = 3a_1^2, \, 2a+1 = b_1^2 \implies b_1^2 = 3a_1^2 + 2$, vô lí (số chính phương chia 3 chỉ dư 0 hoặc 1).
- b) $2a-1 = a_2^2, \, 2a+1 = 3b_2^2 \implies 3b_2^2 - a_2^2 = 2 \implies a_2$ lẻ và không chia hết cho 3.

Dễ thấy với $a_2 = 5$ ($a = 13, m = 168$) thì $n = 337$ là số nguyên dương bé nhất thỏa mãn bài toán; khi đó $\dfrac{(337+1)(2 \cdot 337 + 1)}{6} = 195^2$. $\square$

*Nhận xét (Trần Hữu Nam).* Có thể đưa (1) về phương trình Pell $x^2 - 48k^2 = 1$ với $x = 4n + 3$, cho nghiệm $x = 1351 \implies n = 337$. Các bạn ở Bắc Ninh, Vĩnh Phúc, Thái Nguyên, Thanh Hóa có lời giải tốt.

### Bài T4/358

*Chứng minh rằng với $a, b, c$ là các số thực dương:*

$$\left(1 + \frac{2a}{b}\right)^2 + \left(1 + \frac{2b}{c}\right)^2 + \left(1 + \frac{2c}{a}\right)^2 \ge \frac{9(a+b+c)^2}{ab+bc+ca} \qquad (*)$$

**Lời giải.** Áp dụng BĐT Bunyakovski, ta có

$$\left(1 + \frac{2a}{b}\right)^2 + \left(1 + \frac{2b}{c}\right)^2 + \left(1 + \frac{2c}{a}\right)^2 \ge \frac{1}{3}\left(3 + 2\left(\frac{a}{b} + \frac{b}{c} + \frac{c}{a}\right)\right)^2 \qquad (1)$$

$$(ab+bc+ca)\left(\frac{a}{b} + \frac{b}{c} + \frac{c}{a}\right) = (ab+bc+ca)\left(\frac{a^2}{ab} + \frac{b^2}{bc} + \frac{c^2}{ca}\right) \ge (a+b+c)^2 \qquad (2)$$

Đặt $S = \dfrac{(a+b+c)^2}{ab+bc+ca} \ge 3$. Từ (1) và (2) ta chỉ cần chứng minh $\dfrac{1}{3}(3 + 2S)^2 \ge 9S \iff (S-3)(4S-3) \ge 0$, hiển nhiên đúng vì $S \ge 3$. Đẳng thức xảy ra khi và chỉ khi $a = b = c$. $\square$

*Nhận xét (Phạm Thị Bạch Ngọc).* Bài toán có thể tổng quát cho $k$ số dương với hằng số $m, n$ ($n > m$). Nhiều bạn ở Quảng Ninh, Hà Nội, Vĩnh Phúc, Thái Bình, Nam Định, Hà Tây, Bắc Ninh, Hải Dương, Thanh Hóa, Nghệ An, Phú Yên, Cần Thơ, TP. Hồ Chí Minh gửi lời giải tốt.

### Bài T5/358

*Giải phương trình $x^3 - \sqrt[3]{6 + \sqrt[3]{x + 6}} = 6$.*

**Lời giải.** Đặt $\sqrt[3]{x+6} = z$, $\sqrt[3]{z+6} = y$. Ta thu được hệ hoán vị vòng quanh:

$$\begin{cases} x^3 = y + 6 & (1) \\ y^3 = z + 6 & (2) \\ z^3 = x + 6 & (3) \end{cases}$$

Không mất tính tổng quát giả thiết $x = \max(x, y, z)$. Nếu $x > y$ thì từ (1), (2) suy ra $y + 6 = x^3 > y^3 = z + 6 \implies y > z$; từ (2), (3) suy ra $z + 6 = y^3 > z^3 = x + 6 \implies z > x$, mâu thuẫn. Tương tự không thể có $x > z$, do đó $x = y = z$.

Phương trình (1) trở thành $x^3 - x - 6 = 0 \iff (x-2)(x^2 + 2x + 3) = 0 \iff x = 2$. Thử lại thỏa mãn. Vậy phương trình có nghiệm duy nhất $x = 2$. $\square$

*Nhận xét (Nguyễn Anh Dũng).* Lưu ý chỉ được giả thiết $x \ge y, x \ge z$ (chứ không được giả thiết $x \ge y \ge z$ vì hệ chỉ đối xứng vòng quanh). Nhiều bạn trên toàn quốc giải tốt.

### Bài T6/358

*Cho tam giác $ABC$ vuông ở $A$. Vẽ đường tròn tâm $B$, bán kính $BA$. Trên đường thẳng $BC$ lấy các điểm $E$ và $F$ sao cho $B$ là trung điểm của $EF$. Vẽ đường kính $AD$. Các đường thẳng $DE$ và $DF$ cắt đường tròn $(B)$ lần nữa theo thứ tự tại các điểm $M$ và $N$. Chứng minh rằng ba điểm $C, M, N$ thẳng hàng.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/362/figures/giai-t6-358.svg' | relative_url }}" alt="Hình vẽ lời giải bài T6/358">
  <figcaption>Hình vẽ bài T6/358</figcaption>
</figure>

**Lời giải.** Gọi $K$ là giao điểm của đường thẳng $CD$ và đường tròn $(B; BA)$. Xét trường hợp $E, F$ nằm trong đường tròn. Ta có $\widehat{CMD} = 180^\circ - \widehat{MCD} - \widehat{MDC}$, hay

$$\text{sđ}\widehat{CMD} = 180^\circ - \frac{1}{2}\text{sđ}(\widehat{DN} - \widehat{MK}) - \frac{1}{2}\text{sđ}\widehat{MK} = 180^\circ - \frac{1}{2}\text{sđ}\widehat{DN}.$$

Mà $\text{sđ}\widehat{DMN} = \dfrac{1}{2}\text{sđ}\widehat{DN}$, nên $\text{sđ}\widehat{CMD} + \text{sđ}\widehat{DMN} = 180^\circ$. Vậy $C, M, N$ thẳng hàng. Trường hợp $E, F$ nằm ngoài đường tròn chứng minh tương tự. $\square$

*Nhận xét (Vũ Kim Thủy).* Các bạn ở Nam Định, Bắc Giang, Phú Thọ, Thanh Hóa, TP. Hồ Chí Minh có lời giải tốt.

### Bài T7/358

*Cho tam giác đều $ABC$ nội tiếp đường tròn tâm $O$. Vẽ đường tròn $(O_1)$ tiếp xúc với cạnh $BC$ và với cung nhỏ $\widehat{BC}$; đường tròn $(O_2)$ tiếp xúc với cạnh $CA$ và với cung nhỏ $\widehat{CA}$; đường tròn $(O_3)$ tiếp xúc với cạnh $AB$ và với cung nhỏ $\widehat{AB}$. Chứng minh rằng $AO_1 = BO_2 = CO_3$ khi và chỉ khi bán kính các đường tròn $(O_1), (O_2), (O_3)$ bằng nhau.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/362/figures/giai-t7-358.svg' | relative_url }}" alt="Hình vẽ lời giải bài T7/358">
  <figcaption>Hình vẽ bài T7/358</figcaption>
</figure>

**Lời giải.** Giả sử $(O_1)$ tiếp xúc với cung nhỏ $\widehat{BC}$ tại $D$, tiếp xúc với $BC$ tại $E$. Ta có $O, O_1, D$ thẳng hàng và $EO_1 \parallel AO$. Các tam giác $OAD$ và $O_1 ED$ cân, nên $\widehat{AOD} = \widehat{EO_1 D} \implies \widehat{ODA} = \widehat{O_1 DE} \implies A, E, D$ thẳng hàng.

Gọi $H$ là trung điểm của $DE$, ta có $O_1 H \perp AD$, do đó

$$AO_1^2 = AH^2 + HO_1^2 = AH^2 - HE^2 + HE^2 + HO_1^2 = (AH + HE)(AH - HE) + EO_1^2 = AE \cdot AD + R_1^2$$

($R_1$ là bán kính đường tròn $(O_1)$). Ta lại có $\widehat{ADB} = \widehat{ACB} = \widehat{ABC} = 60^\circ \implies \triangle ABD \sim \triangle AEB \implies AD \cdot AE = AB^2 = a^2$ ($a$ là cạnh tam giác đều $ABC$). Do đó

$$AO_1^2 = a^2 + R_1^2 \qquad (1)$$

Tương tự $BO_2^2 = a^2 + R_2^2$ (2), $CO_3^2 = a^2 + R_3^2$ (3). Từ (1), (2), (3) suy ra $AO_1 = BO_2 = CO_3 \iff R_1 = R_2 = R_3$. $\square$

*Nhận xét (Nguyễn Xuân Bình).* Các bạn ở Phú Thọ, Vĩnh Phúc, Hà Tây, Thái Bình, Thanh Hóa, Nghệ An, TP. Hồ Chí Minh có lời giải tốt.

### Bài T8/358

*Cho dãy số $(a_n)$ ($n = 0, 1, 2, \dots$) xác định bởi $a_0 = 29, a_1 = 105, a_2 = 381$ và $a_{n+3} = 3a_{n+2} + 2a_{n+1} + a_n$ với mọi $n = 0, 1, 2, \dots$ Chứng minh rằng với mỗi số nguyên dương $m$ luôn tồn tại số tự nhiên $n$ sao cho các số $a_n, a_{n+1} - 1, a_{n+2} - 2$ đều chia hết cho $m$.*

**Lời giải** *(theo bạn Vương Quốc Vũ, 11T, THPT chuyên An Giang).*

Mở rộng dãy $(a_n)$ cho mọi $n \in \mathbb{Z}$ theo công thức truy hồi $a_{n+3} = 3a_{n+2} + 2a_{n+1} + a_n$ (1). Tính lùi lại ta được $a_{-1} = 8, a_{-2} = 2, a_{-3} = 1, a_{-4} = 0$.

Giả sử $a_n \equiv r_n \pmod m$ với $0 \le r_n < m$. Xét các bộ ba $(r_n, r_{n+1}, r_{n+2})$ ($n \in \mathbb{Z}$). Vì có hữu hạn (không quá $m^3$) bộ ba khác nhau nên tồn tại $p < q \in \mathbb{Z}$ sao cho $(r_p, r_{p+1}, r_{p+2}) = (r_q, r_{q+1}, r_{q+2})$. Vì công thức truy hồi (1) có hệ số đầu và cuối bằng $1$ nên tính thuận và ngược đều bảo toàn đồng dư: $a_{k+t} \equiv a_k \pmod m$ với $t = q - p \in \mathbb{N}^*, \, \forall k \in \mathbb{Z}$. Do đó $a_{lt + k} \equiv a_k \pmod m$ với mọi $l \in \mathbb{N}^*$.

Nói riêng: $a_{lt - 4} \equiv a_{-4} = 0$, $a_{lt - 3} \equiv a_{-3} = 1$, $a_{lt - 2} \equiv a_{-2} = 2 \pmod m$. Chọn $l$ đủ lớn để $n = lt - 4 \in \mathbb{N}$ ta có điều phải chứng minh. $\square$

*Nhận xét (Đặng Hùng Thắng).* Các bạn ở Đà Nẵng, Thanh Hóa, Đăk Lăk có lời giải tốt.

### Bài T9/358

*Cho hàm số $f(x)$ liên tục trên $[0; 1]$ thỏa mãn: i) $f(0) = 0$; ii) $f(1) = 1$; iii) $6f\left(\dfrac{2x+y}{3}\right) = 5f(x) + f(y)$ với mọi $x, y \in [0; 1]$ mà $x \ge y$. Hãy tính $f\left(\dfrac{8}{23}\right)$.*

**Lời giải.** Ta có:

$$6f\left(\frac{8}{23}\right) = 6f\left(\frac{2 \cdot \frac{12}{23} + 0}{3}\right) = 5f\left(\frac{12}{23}\right) + f(0) = 5f\left(\frac{12}{23}\right) \qquad (1)$$

$$6f\left(\frac{12}{23}\right) = 6f\left(\frac{2 \cdot \frac{18}{23} + 0}{3}\right) = 5f\left(\frac{18}{23}\right) \qquad (2)$$

$$6f\left(\frac{18}{23}\right) = 6f\left(\frac{2 \cdot \frac{23}{23} + \frac{8}{23}}{3}\right) = 5f(1) + f\left(\frac{8}{23}\right) = 5 + f\left(\frac{8}{23}\right) \qquad (3)$$

Từ (1), (2), (3) suy ra $\dfrac{6^3}{5^2} f\left(\dfrac{8}{23}\right) = 5 + f\left(\dfrac{8}{23}\right) \iff f\left(\dfrac{8}{23}\right) = \dfrac{125}{191}$. $\square$

*Nhận xét (Nguyễn Văn Mậu).* Bài toán không cần dùng giả thiết liên tục và có thể mở rộng thành $f\left(\dfrac{m^3}{(m+n)^3 - nm^2}\right) = \dfrac{\alpha^3}{1 - \alpha^2 + \alpha^3}$. Rất nhiều bạn trên toàn quốc giải tốt.

### Bài T10/358

*Cho $a, b, c$ là các số thực không âm có tổng bằng $1$. Chứng minh rằng*

$$\sqrt{a + (b-c)^2} + \sqrt{b + (c-a)^2} + \sqrt{c + (a-b)^2} \ge \sqrt{3}.$$

**Lời giải.** Không mất tính tổng quát giả sử $a \ge b \ge c$, suy ra $a \ge \dfrac{1}{3}$. Với $x, y, u, v \ge 0$, xét BĐT:

$$\sqrt{x + u^2} + \sqrt{y + v^2} \ge \sqrt{2(x+y) + (u+v)^2} \qquad (1)$$

Bình phương hai vế và rút gọn, (1) tương đương với $4(u-v)(yu - xv) \ge (x-y)^2$. Với $x = a, y = b, u = b - c, v = a - c$ ta có

$$4(u-v)(yu - xv) = 4(b-a)\big(b(b-c) - a(a-c)\big) = 4(a-b)^2(a + b - c) \ge (a-b)^2$$

vì $4(a + b - c) \ge 4a \ge \dfrac{4}{3} > 1$. Áp dụng (1):

$$\begin{aligned}
\sqrt{a+(b-c)^2} + \sqrt{b+(c-a)^2} &\ge \sqrt{2(a+b) + (a+b-2c)^2} = \sqrt{2(1-c) + (1-3c)^2} \\
&= \sqrt{2(1-c) + \big((1-\sqrt{3c})(1+\sqrt{3c})\big)^2} \ge \sqrt{2(1-c) + (1-\sqrt{3c})^2} \\
&= \sqrt{3 + c - 2\sqrt{3c}} = \sqrt{3} - \sqrt{c}.
\end{aligned}$$

Do đó $\sqrt{a+(b-c)^2} + \sqrt{b+(c-a)^2} + \sqrt{c+(a-b)^2} \ge \sqrt{3} - \sqrt{c} + \sqrt{c} = \sqrt{3}$. Đẳng thức xảy ra khi $a = b = c = \dfrac{1}{3}$. $\square$

*Nhận xét (Nguyễn Minh Đức).* Nhiều bạn (kể cả học sinh THCS ở Phú Thọ, Hà Tây, Hà Nam, Thanh Hóa, Quảng Bình, Phú Yên) đã giải đúng.

### Bài T11/358

*Gọi $H$ và $I$ theo thứ tự là trực tâm và tâm đường tròn nội tiếp một tam giác nhọn $ABC$. Các đường thẳng $AH, BH, CH$ theo thứ tự cắt đường tròn ngoại tiếp các tam giác $HBC, HCA, HAB$ lần nữa tại $A_1, B_1, C_1$. Các đường thẳng $AI, BI, CI$ theo thứ tự cắt lại đường tròn ngoại tiếp các tam giác $IBC, ICA, IAB$ lần nữa tại $A_2, B_2, C_2$. Chứng minh rằng*

$$HA_1 \cdot HB_1 \cdot HC_1 + 64R^3 \ge 9 IA_2 \cdot IB_2 \cdot IC_2.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/362/figures/giai-t11-358.svg' | relative_url }}" alt="Hình vẽ lời giải bài T11/358">
  <figcaption>Hình vẽ bài T11/358</figcaption>
</figure>

**Lời giải.** Xét tứ giác nội tiếp $HBA_1C$, ta có $\widehat{CBA_1} = \widehat{CHA_1} = \widehat{CBA}$, nên $BA_1 = BA$; tương tự $CA_1 = CA$. Áp dụng định lí Ptolemy cho tứ giác nội tiếp $BHCA_1$ và BĐT Cauchy:

$$HA_1 = HB \cdot \frac{AC}{BC} + HC \cdot \frac{AB}{BC} \ge 2\sqrt{HB \cdot HC \cdot \frac{bc}{a^2}}.$$

Nhân ba BĐT tương tự ta được $HA_1 \cdot HB_1 \cdot HC_1 \ge 8 HA \cdot HB \cdot HC$. Ta chứng minh

$$8 HA \cdot HB \cdot HC + 64R^3 \ge 9 IA_2 \cdot IB_2 \cdot IC_2 \qquad (*)$$

Vì các đường tròn ngoại tiếp $\triangle HBC, \triangle HCA, \triangle HAB$ đều có bán kính bằng $R$, nên $HB = 2R\cos B$, v.v., suy ra $HA \cdot HB \cdot HC = 8R^3 \cos A \cos B \cos C$ (1).

Xét tứ giác nội tiếp $IBA_2C$ có $\widehat{IBA_2} = 90^\circ$, nên $IA_2$ là đường kính của $(IBC)$, suy ra $BC = IA_2 \cos\dfrac{A}{2} \implies IA_2 = 4R\sin\dfrac{A}{2}$. Từ đó $IA_2 \cdot IB_2 \cdot IC_2 = 64R^3 \sin\dfrac{A}{2}\sin\dfrac{B}{2}\sin\dfrac{C}{2}$ (2).

Từ (1) và (2), $(*)$ tương đương với

$$1 + \cos A \cos B \cos C \ge 9\sin\frac{A}{2}\sin\frac{B}{2}\sin\frac{C}{2} \qquad (3)$$

Áp dụng BĐT Cauchy cho ba số dương:

$$(\sin A + \sin B + \sin C)(\sin^2 A + \sin^2 B + \sin^2 C) \ge 9\sin A\sin B\sin C \qquad (4)$$

Thay $\sin A + \sin B + \sin C = 4\cos\dfrac{A}{2}\cos\dfrac{B}{2}\cos\dfrac{C}{2}$ và $\sin^2 A + \sin^2 B + \sin^2 C = 2 + 2\cos A\cos B\cos C$ vào (4) ta thu được (3). Đẳng thức xảy ra khi và chỉ khi $\triangle ABC$ đều. $\square$

*Nhận xét (Hồ Quang Vinh).* Nhiều học sinh trên toàn quốc có lời giải tốt.

### Bài T12/358

*Gọi $G$ là trọng tâm của tứ diện $ABCD$. Lấy các điểm $A_1, B_1, C_1, D_1$ theo thứ tự nằm trong các đoạn $GA, GB, GC, GD$. Gọi $A_2, B_2, C_2, D_2$ theo thứ tự là các giao điểm của $GA$ với $\text{mp}(B_1C_1D_1)$, của $GB$ với $\text{mp}(C_1D_1A_1)$, của $GC$ với $\text{mp}(D_1A_1B_1)$, của $GD$ với $\text{mp}(A_1B_1C_1)$. Chứng minh rằng*

$$3\left(\frac{GA}{GA_1} + \frac{GB}{GB_1} + \frac{GC}{GC_1} + \frac{GD}{GD_1}\right) = \frac{GA}{GA_2} + \frac{GB}{GB_2} + \frac{GC}{GC_2} + \frac{GD}{GD_2} \qquad (*)$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/362/figures/giai-t12-358-1.svg' | relative_url }}" alt="Hình vẽ Lời giải 1 bài T12/358">
  <figcaption>Hình vẽ Lời giải 1 (Phương pháp thể tích)</figcaption>
</figure>

**Lời giải 1** *(dựa theo Dương Tú, 11T, THPT chuyên Lê Quý Đôn, Bình Định).*

Ta thiết lập hệ thức $\dfrac{GA}{GA_2} = \dfrac{GB}{GB_1} + \dfrac{GC}{GC_1} + \dfrac{GD}{GD_1}$ (i). Gọi $\{A_3\} = GA \cap (BCD)$ thì $A_3$ là trọng tâm $\triangle BCD$, nên $V(GA_3 BC) = V(GA_3 CD) = V(GA_3 DB) = \dfrac{1}{3}V(GBCD)$ (1). Do $GA = 3GA_3$ nên

$$\frac{V(GB_1C_1A_2)}{V(GBCD)} = \frac{1}{3} \cdot \frac{GA_2}{GA_3} \cdot \frac{GB_1 \cdot GC_1}{GB \cdot GC} = \frac{GA_2}{GA} \cdot \frac{GB_1 \cdot GC_1}{GB \cdot GC}.$$

Cộng ba tỉ số thể tích tương tự và đối chiếu với $\dfrac{V(GB_1C_1D_1)}{V(GBCD)} = \dfrac{GB_1 \cdot GC_1 \cdot GD_1}{GB \cdot GC \cdot GD}$ ta rút gọn được (i). Cộng bốn hệ thức hoán vị vòng quanh (i)–(iv) ta được $(*)$ (đpcm). $\square$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/362/figures/giai-t12-358-2.svg' | relative_url }}" alt="Hình vẽ Lời giải 2 bài T12/358">
  <figcaption>Hình vẽ Lời giải 2 (Phương pháp vectơ)</figcaption>
</figure>

**Lời giải 2** *(theo Ngô Thị Mỹ Liên, THPT chuyên Lê Quý Đôn, Bình Định).*

Gọi $G_1$ là trọng tâm tứ diện $GBCD$, ta có $\overrightarrow{GG_1} = \dfrac{1}{4}(\overrightarrow{GB} + \overrightarrow{GC} + \overrightarrow{GD})$ và $\dfrac{GA}{GG_1} = 4$. Qua $G_1$ dựng mặt phẳng $(\alpha) \parallel (B_1C_1D_1)$ cắt $GB, GC, GD$ tại $B_3, C_3, D_3$. Khi đó $\dfrac{GB_1}{GB_3} = \dfrac{GC_1}{GC_3} = \dfrac{GD_1}{GD_3} = \dfrac{GA_2}{GG_1}$ và do $G_1, B_3, C_3, D_3$ đồng phẳng nên $\dfrac{1}{4}\left(\dfrac{GB}{GB_3} + \dfrac{GC}{GC_3} + \dfrac{GD}{GD_3}\right) = 1$, từ đó suy ra (i) và cộng bốn hệ thức thu được $(*)$. $\square$

*Nhận xét (Nguyễn Đăng Phất).* Các bạn ở Phú Thọ, Hưng Yên, Hải Phòng, Thanh Hóa, Đà Nẵng, Bình Định, Bà Rịa – Vũng Tàu có lời giải gọn.

### Bài L1/358

*Có một mạch điện như hình vẽ: nguồn điện $10\text{V}$; hai tụ $1,0\mu\text{F}$ và $4,0\mu\text{F}$; một điện trở $50\Omega$ và ba điện trở $25\Omega$; bốn ngắt điện $K_0, K_1, K_2, K_3$ lúc đầu mở.*
*a) Tính điện tích mỗi tụ sau một thời gian dài khi: (i) $K_0, K_1, K_2$ đóng, $K_3$ mở; (ii) cả 4 khóa đóng; (iii) $K_0, K_3$ mở, $K_1, K_2$ đóng.*
*b) Khi $K_2, K_3$ mở, $K_0, K_1$ đóng, sau thời gian dài đưa rất chậm tấm điện môi $\varepsilon = 3,0$ lấp đầy tụ $1,0\mu\text{F}$. Tính công toàn phần (của ta và của nguồn).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/362/figures/giai-l1-358.svg' | relative_url }}" alt="Sơ đồ mạch điện bài L1/358">
  <figcaption>Sơ đồ mạch điện bài L1/358</figcaption>
</figure>

**Lời giải** *(theo bạn Trần Văn Giai, A3 K34, THPT chuyên Phan Bội Châu, Nghệ An).*

a)
- *(i) $K_0, K_1, K_2$ đóng; $K_3$ mở:* Sau thời gian dài không có dòng điện, $U_{C_1} = U_{C_2} = E = 10\text{V}$. Điện tích trên các tụ: $q_1 = C_1 E = 10\mu\text{C}$; $q_2 = C_2 E = 40\mu\text{C}$.
- *(ii) Cả 4 khóa đóng:* Dòng ổn định qua mạch ngoài là $I = \dfrac{E}{50 + 25 + 25} = 0,1\text{A}$. Hiệu điện thế trên tụ $1,0\mu\text{F}$ là $U_1 = 50 \cdot 0,1 = 5\text{V} \implies q_1 = 5\mu\text{C}$; trên tụ $4,0\mu\text{F}$ là $U_2 = 25 \cdot 0,1 = 2,5\text{V} \implies q_2 = 10\mu\text{C}$.
- *(iii) $K_0, K_3$ mở; $K_1, K_2$ đóng:* Các tụ không tích điện: $q_1 = q_2 = 0$.

b) Khi $K_2, K_3$ mở; $K_0, K_1$ đóng, năng lượng tụ $1,0\mu\text{F}$ ban đầu là $W_1 = \dfrac{C_1 E^2}{2} = 5 \cdot 10^{-5}\text{J}$. Khi đưa điện môi $\varepsilon = 3$ vào, $C_1' = 3C_1 = 3 \cdot 10^{-6}\text{F}$, nên $W_1' = \dfrac{C_1' E^2}{2} = 15 \cdot 10^{-5}\text{J}$. Công toàn phần:

$$A = \Delta W = W_1' - W_1 = 15 \cdot 10^{-5} - 5 \cdot 10^{-5} = 10^{-4}\text{ J}. \quad \square$$

*Nhận xét (Nguyễn Xuân Quang).* Các bạn ở Vĩnh Phúc, Bắc Ninh, Hà Tây, Hưng Yên, Thanh Hóa, Quảng Nam có lời giải tốt.

### Bài L2/358

*Người ta quay một xilanh thành mỏng bán kính $R$ cho đến vận tốc góc $\omega_0$ rồi đặt vào giữa hai mặt phẳng nghiêng $\alpha = 45^\circ$ so với phương ngang (hình 1). Hệ số ma sát giữa mặt phẳng nghiêng và xilanh là $\mu$. Xác định số vòng quay của xilanh cho đến khi dừng lại. Coi trục của xilanh đứng yên khi bị hãm.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/362/figures/giai-l2-358-1.svg' | relative_url }}" alt="Hình 1 — Xilanh quay đặt vào khe nghiêng 45 độ">
  <figcaption>Hình 1</figcaption>
</figure>

**Lời giải.** Các lực tác dụng lên xilanh được biểu diễn như hình 2.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/362/figures/giai-l2-358-2.svg' | relative_url }}" alt="Hình 2 — Phân tích lực tác dụng lên xilanh">
  <figcaption>Hình 2</figcaption>
</figure>

Để trục xilanh đứng yên thì $\vec{P} + \vec{N}_1 + \vec{N}_2 + \vec{F}_{\text{ms1}} + \vec{F}_{\text{ms2}} = \vec{0}$ (1). Chiếu lên $Ox, Oy$:

$$\begin{cases} -P\sin\alpha + N_2 + F_{\text{ms1}} = 0 & (2) \\ -P\cos\alpha + N_1 - F_{\text{ms2}} = 0 & (3) \end{cases}$$

với $F_{\text{ms1}} = \mu N_1$ (4), $F_{\text{ms2}} = \mu N_2$ (5). Giải hệ (2)–(5) với $\alpha = 45^\circ$ ta được:

$$F_{\text{ms1}} = \frac{\mu mg(1 + \mu)}{\sqrt{2}(1 + \mu^2)} \quad (6), \qquad F_{\text{ms2}} = \frac{\mu mg(1 - \mu)}{\sqrt{2}(1 + \mu^2)} \quad (7).$$

Áp dụng định lí biến thiên động năng (với $n$ là số vòng quay đến khi dừng lại):

$$\frac{m\omega_0^2 R^2}{2} = (F_{\text{ms1}} + F_{\text{ms2}}) \cdot 2\pi R \cdot n \qquad (8)$$

Thay (6) và (7) vào (8) ta được:

$$n = \frac{\omega_0^2 R(1 + \mu^2)}{4\sqrt{2}\pi \mu g}. \quad \square$$

*Nhận xét (Nguyễn Văn Thuận).* Các bạn ở Hưng Yên, Vĩnh Phúc, Nghệ An, Hà Tĩnh có lời giải tốt.
