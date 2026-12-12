---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 436) & Kế hoạch phát hành Đặc san 2014"
slug: "10-giai-bai-ky-truoc-436"
section: "Giải bài kì trước"
author: "Ban Biên tập Tạp chí Toán học và Tuổi trẻ"
issue: 440
month: "02"
year: 2014
magazine_pages: "18–26"
pages: "18–26"
lang: vi
permalink: /thtt/440/10-giai-bai-ky-truoc-436/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/440/photos/header-giai-bai-ky-truoc.webp' | relative_url }}" alt="Giải bài kì trước">
</figure>

## Bài T1/436 (Lớp 6)

*Cho số $n = 1234567891011\dots 99100$ (các dấu chấm chỉ tất cả những số từ $12$ đến $98$ viết tiếp sau số $11$ và trước số $99$ theo thứ tự từ nhỏ đến lớn). Phải xoá bỏ $100$ chữ số nào để các chữ số còn lại (vẫn giữ nguyên thứ tự như trước) tạo thành một số lớn nhất?*

**Lời giải.** Số $n = 1234567891011\dots 99100$ chứa $9$ số gồm một chữ số, $90$ số gồm hai chữ số và một số gồm ba chữ số nên có tất cả $9 + 180 + 3 = 192$ chữ số. Ta cần xoá $100$ chữ số để còn lại số gồm $92$ chữ số.

Để số còn lại là lớn nhất, sau mỗi lần xoá chữ số ở hàng đầu trái giữ lại phải lớn hơn chữ số bị xoá.

Trong các số có một chữ số từ $1$ đến $9$ ta xoá $8$ chữ số từ $1$ đến $8$ để giữ lại một chữ số $9$. Trong các số có hai chữ số từ $10$ đến $49$, để giữ lại bốn chữ số $9$ ($19, 29, 39, 49$), ta xoá $19 \times 4 = 76$ chữ số. Như thế ta đã xoá $8 + 76 = 84$ chữ số. Số còn lại có dạng $999995051525354555657585960\dots 100$.

Ta sẽ xoá tiếp $100 - 84 = 16$ chữ số để chữ số đầu trái (không kể năm chữ số $9$) là lớn nhất. Muốn thế cần giữ lại chữ số $7$ và xoá đi $15$ chữ số là $505152535455565$. Ta xoá tiếp một chữ số trong số $585960\dots 100$ để chữ số đầu trái lớn nhất, tức xoá chữ số $5$ ở đầu trái của phần đó.

Vậy sau khi xoá $100$ chữ số của số ban đầu thì số còn lại lớn nhất gồm $92$ chữ số có dạng

$$9999978596061\dots 99100. \quad \blacksquare$$

**Nhận xét.** Tuyên dương các bạn giải đúng đến từ Nghệ An, Hà Tĩnh. *(Việt Hải)*

## Bài T2/436 (Lớp 7)

*Tìm các số nguyên $x, y, z$ sao cho $(x - y)^3 + 3(y - z)^2 + 5|z - x| = 35$.*

**Lời giải.** Xét tổng $(x - y) + (y - z) + (z - x) = 0$. Tổng trên là số chẵn nên trong ba số $x - y, y - z, z - x$ hoặc cùng là số chẵn hoặc có hai số lẻ và một số chẵn.

- *Trường hợp 1.* Cả ba số cùng chẵn. Khi đó $\text{VT} = (x - y)^3 + 3(y - z)^2 + 5|z - x|$ là số chẵn.
- *Trường hợp 2.* Có hai số lẻ và một số chẵn. Khi đó $\text{VT}$ là tổng của hai số lẻ và một số chẵn, nên $\text{VT}$ là số chẵn.

Trong mọi trường hợp, $\text{VT}$ luôn chẵn còn $\text{VP} = 35$ lẻ, nên không tồn tại các số nguyên $x, y, z$ thoả mãn yêu cầu bài toán. $\blacksquare$

**Nhận xét.** Tuyên dương các bạn có lời giải ngắn gọn đến từ Phú Thọ, Vĩnh Phúc, Nghệ An, Hà Tĩnh, Quảng Ngãi. *(Nguyễn Xuân Bình)*

## Bài T3/436

*Với những giá trị nào của $a$ thì các số $a + \sqrt{15}$ và $\dfrac{1}{a} - \sqrt{15}$ đều là các số nguyên?*

**Lời giải.** Đặt $a + \sqrt{15} = x$; $\dfrac{1}{a} - \sqrt{15} = y$ ($x, y \in \mathbb{Z}$). Suy ra $a = x - \sqrt{15}$, $\dfrac{1}{a} = y + \sqrt{15}$ ($a \ne 0$). Do đó

$$(x - \sqrt{15})(y + \sqrt{15}) = 1 \Leftrightarrow \sqrt{15}(x - y) = 16 - xy. \tag{1}$$

Nếu $x \ne y$ thì từ (1) ta có $\sqrt{15} = \dfrac{16 - xy}{x - y}$, vô lí vì $\sqrt{15}$ vô tỉ còn $\dfrac{16 - xy}{x - y}$ hữu tỉ.

Vậy $x = y$. Thay vào (1) ta được $x = y = 4$ hoặc $x = y = -4$. Từ đó $a = 4 - \sqrt{15}$ hoặc $a = -4 - \sqrt{15}$. Hai giá trị này đều thoả mãn. Vậy $a \in \{-4 - \sqrt{15};\; 4 - \sqrt{15}\}$. $\blacksquare$

**Nhận xét.** Tuyên dương các bạn có lời giải ngắn gọn đến từ Phú Thọ, Bắc Ninh, Hà Nam, Thanh Hoá, Nghệ An, Quảng Nam, Bình Định. *(Trần Hữu Nam)*

## Bài T4/436

*Giải phương trình*

$$\sqrt{6 - x} + \sqrt{2x + 6} + \sqrt{6x - 5} = x^2 - 2x - 5. \tag{*}$$

**Lời giải.** Tập xác định $\dfrac{5}{6} \le x \le 6$. Phương trình đã cho tương đương với

$$(\sqrt{6 - x} - 1) + (\sqrt{2x + 6} - 4) + (\sqrt{6x - 5} - 5) = x^2 - 2x - 15$$

$$\Leftrightarrow \frac{5 - x}{\sqrt{6 - x} + 1} + \frac{2x - 10}{\sqrt{2x + 6} + 4} + \frac{6x - 30}{\sqrt{6x - 5} + 5} = (x + 3)(x - 5)$$

$$\Leftrightarrow (x - 5)\left(\frac{-1}{\sqrt{6 - x} + 1} + \frac{2}{\sqrt{2x + 6} + 4} + \frac{6}{\sqrt{6x - 5} + 5} - x - 3\right) = 0.$$

Với $\dfrac{5}{6} \le x \le 6$ ta có $\dfrac{2}{\sqrt{2x + 6} + 4} + \dfrac{6}{\sqrt{6x - 5} + 5} - 3 < \dfrac{2}{4} + \dfrac{6}{5} - 3 < 0$, suy ra biểu thức trong ngoặc âm. Do đó $x - 5 = 0 \Rightarrow x = 5 \in \left[\dfrac{5}{6}; 6\right]$.

Vậy PT $(*)$ có nghiệm duy nhất là $x = 5$. $\blacksquare$

**Nhận xét.** Cũng có thể liên hợp theo cách $\sqrt{6 - x} - 1 + \sqrt{2x + 6} - (x - 1) + \sqrt{6x - 5} - x = (x - 5)(x + 1)$. Tuyên dương các bạn có lời giải tốt đến từ Vĩnh Phúc, Phú Thọ, Hà Nội, Hà Nam, Nghệ An, Hà Tĩnh, Quảng Nam, Bình Định, TP. Hồ Chí Minh, Vĩnh Long. *(Nguyễn Anh Quân)*

## Bài T5/436

*Cho đường tròn $(O)$ đường kính $AB$. Từ điểm $I$ nằm ngoài đường tròn kẻ $IH$ vuông góc với $AB$ ($H$ nằm giữa $O$ và $A$). $IA, IB$ cắt $(O)$ lần lượt tại $E$ và $F$; $EF$ cắt $AB$ tại $P$, $EH$ cắt $(O)$ tại điểm thứ hai $M$, $PM$ cắt $(O)$ tại điểm thứ hai $N$. Gọi $K$ là trung điểm $EF$, $O'$ là tâm đường tròn ngoại tiếp tam giác $HMN$. Chứng minh rằng $O'H \parallel OK$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/440/figures/fig-10-t5-436.svg' | relative_url }}" alt="Hình vẽ Bài T5/436">
  <figcaption>Hình vẽ Bài T5/436</figcaption>
</figure>

Ta có $\widehat{IHB} = \widehat{BEI} = 90^\circ$ nên tứ giác $BHEI$ nội tiếp, suy ra

$$\widehat{OEP} = 180^\circ - \widehat{OEF} = 180^\circ - \left(\frac{180^\circ - \widehat{EOF}}{2}\right) = 90^\circ + \widehat{EBF} = 90^\circ + \widehat{EHI} = \widehat{EHO}.$$

Vậy $\triangle OPE \backsim \triangle OEH$, nên $\widehat{EPO} = \widehat{HEO}$. Mà $\widehat{HEO} = \widehat{HMO}$, suy ra $\widehat{EPO} = \widehat{EMO}$. Do đó tứ giác $PEOM$ nội tiếp $\Rightarrow \widehat{OPE} = \widehat{OPM}$.

Suy ra $PF$ và $PM$ đối xứng nhau qua $PO$. Mặt khác, $PO$ là trục đối xứng của đường tròn $(O)$, suy ra $N, F$ tương ứng đối xứng với $E, M$ qua $PO$, nên $N, H, F$ thẳng hàng.

Gọi $Q$ là giao điểm của $O'H$ với $PE$, ta có $90^\circ = \widehat{HNM} + \widehat{O'HM} = \widehat{HEQ} + \widehat{EHQ}$, suy ra $O'H \perp EF$. Mà $OK \perp EF$ (do $K$ là trung điểm $EF$), dẫn tới $O'H \parallel OK$. $\blacksquare$

**Nhận xét.** Tuyên dương các bạn có lời giải tốt đến từ Phú Thọ, Vĩnh Phúc, Nghệ An, Quảng Nam, Bình Định. *(Nguyễn Thanh Hồng)*

## Bài T6/436

*Chứng minh rằng với tam giác $ABC$ bất kì ta luôn có*

$$\left(\frac{h_a}{l_a} - \sin\frac{A}{2}\right)\left(\frac{h_b}{l_b} - \sin\frac{B}{2}\right)\left(\frac{h_c}{l_c} - \sin\frac{C}{2}\right) \le \frac{r}{4R},$$

*trong đó $h_a, h_b, h_c$ và $l_a, l_b, l_c$ tương ứng là độ dài đường cao và độ dài đường phân giác trong kẻ từ $A, B, C$; $R, r$ lần lượt là bán kính đường tròn ngoại tiếp, nội tiếp tam giác $ABC$.*

**Lời giải.** Giả sử $AA'$ là đường phân giác trong góc $A$ và $p$ là nửa chu vi tam giác $ABC$. Ta có $S_{ABC} = S_{ABA'} + S_{AA'C}$, suy ra

$$\frac{1}{2}a h_a = \frac{1}{2}(b + c)l_a \sin\frac{A}{2} \Rightarrow \frac{h_a}{l_a} = \frac{b + c}{a}\sin\frac{A}{2} \Rightarrow \frac{h_a}{l_a} - \sin\frac{A}{2} = \frac{2(p - a)}{a}\sin\frac{A}{2}.$$

Tương tự cho hai nhân tử còn lại, ta được

$$\left(\frac{h_a}{l_a} - \sin\frac{A}{2}\right)\left(\frac{h_b}{l_b} - \sin\frac{B}{2}\right)\left(\frac{h_c}{l_c} - \sin\frac{C}{2}\right) = \frac{8(p - a)(p - b)(p - c)}{abc}\sin\frac{A}{2}\sin\frac{B}{2}\sin\frac{C}{2}.$$

Sử dụng $S^2 = p(p - a)(p - b)(p - c)$, $S = pr = \dfrac{abc}{4R}$ và BĐT quen thuộc $\sin\dfrac{A}{2}\sin\dfrac{B}{2}\sin\dfrac{C}{2} \le \dfrac{1}{8}$ (1), ta được

$$\text{VT} \le \frac{(p - a)(p - b)(p - c)}{abc} = \frac{S}{4Rp} = \frac{r}{4R}.$$

Đẳng thức xảy ra khi và chỉ khi tam giác $ABC$ đều. $\blacksquare$

**Nhận xét.** Tuyên dương các bạn có bài giải tốt đến từ Thái Nguyên, Bắc Ninh, Nghệ An, Quảng Trị, Gia Lai, Đắk Lắk, Tiền Giang, Bến Tre, Vĩnh Long, Long An, Kiên Giang, Cà Mau. *(Nguyễn Anh Dũng)*

## Bài T7/436

*Cho hình chóp $S.ABC$ có $\widehat{BAC} = 90^\circ$, $BC = 2a$, $\widehat{ACB} = \alpha$. Mặt phẳng $(SAB)$ vuông góc với mặt phẳng $(ABC)$. Tính thể tích của hình chóp, biết rằng tam giác $SAB$ cân tại $S$ và tam giác $SBC$ vuông.*

**Lời giải.** Gọi $H$ là trung điểm cạnh $AB$. Từ giả thiết ta có $SH \perp (ABC)$, suy ra $V_{S.ABC} = \dfrac{1}{3}S_{ABC} \cdot SH$ (1).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/440/figures/fig-10-t7-436.svg' | relative_url }}" alt="Hình vẽ Bài T7/436">
  <figcaption>Hình vẽ Bài T7/436</figcaption>
</figure>

Tam giác $ABC$ vuông tại $A$ có $AB = 2a\sin\alpha$; $AC = 2a\cos\alpha$, nên $S_{ABC} = \dfrac{1}{2}AB \cdot AC = a^2\sin 2\alpha$ (2).

- Nếu $\widehat{SBC} = 90^\circ$ thì theo định lí ba đường vuông góc $\widehat{ABC} = 90^\circ$ (vô lí vì $\widehat{ABC} < 90^\circ$).
- Nếu $\widehat{SCB} = 90^\circ$ thì tương tự $\widehat{HCB} = 90^\circ$ (vô lí vì $\widehat{HCB} < 90^\circ$).

Do đó tam giác $SBC$ vuông tại $S$. Gọi $K$ là trung điểm $BC$ thì $SK = \dfrac{1}{2}BC = a$, $HK = \dfrac{1}{2}AC = a\cos\alpha$. Trong tam giác vuông $SHK$:

$$SH^2 = SK^2 - HK^2 = a^2(1 - \cos^2\alpha) = a^2\sin^2\alpha \Rightarrow SH = a\sin\alpha. \tag{3}$$

Từ (1), (2), (3) thu được $V_{S.ABC} = \dfrac{2}{3}a^3 \sin^2\alpha \cos\alpha$ (đvtt). $\blacksquare$

**Nhận xét.** Tuyên dương các bạn có lời giải gọn đến từ Bắc Ninh, Hưng Yên, Thanh Hoá, Nghệ An, Hà Tĩnh, Bình Định, Phú Yên, Bến Tre. *(Hồ Quang Vinh)*

## Bài T8/436

*Giải hệ phương trình*

$$\begin{cases} x^8 y^8 + y^4 = 2x & (1) \\ 1 + x = x(1 + y)\sqrt{xy}. & (2) \end{cases}$$

**Lời giải.** ĐKXĐ: $xy \ge 0$. Từ PT (1) suy ra $x \ge 0$. Nếu $x = 0$ thì PT (2) thành $1 = 0$ (vô lí). Vậy $x > 0$, do đó $y \ge 0$.

Biến đổi PT (2) thành

$$x(\sqrt{xy} - 1) + xy\sqrt{xy} - 1 = 0 \Leftrightarrow (\sqrt{xy} - 1)(xy + \sqrt{xy} + x + 1) = 0.$$

Do $x > 0, y \ge 0$ nên $xy + \sqrt{xy} + x + 1 > 0$, suy ra $\sqrt{xy} - 1 = 0 \Leftrightarrow xy = 1 \Leftrightarrow x = \dfrac{1}{y}$ (3).

Thay (3) vào PT (1) được

$$1 + y^4 = \frac{2}{y} \Leftrightarrow y^5 + y - 2 = 0 \Leftrightarrow (y - 1)(y^4 + y^3 + y^2 + y + 2) = 0. \tag{4}$$

Do $y \ge 0$ nên $y^4 + y^3 + y^2 + y + 2 > 0$, vậy $y = 1 \Rightarrow x = 1$. Hệ có nghiệm duy nhất $(x; y) = (1; 1)$. $\blacksquare$

**Nhận xét.** Có thể dùng hàm đồng biến $f(t) = (1 + t)\sqrt{t}$ cho $f(1/x) = f(y) \Rightarrow xy = 1$. Tuyên dương các bạn có lời giải tốt đến từ nhiều tỉnh thành trên cả nước. *(Phạm Thị Bạch Ngọc)*

## Bài T9/436

*Cho số $A = 2013^{30n^2 + 4n + 2013}$ với $n \in \mathbb{N}$. Gọi $X$ là tập hợp mà các phần tử là số dư khi chia $A$ cho $21$ với mọi số tự nhiên $n$. Hãy xác định tập hợp $X$.*

**Lời giải.** *(Theo bạn Trần Nguyên Try, 12C3A, THPT chuyên Hùng Vương, Pleiku, Gia Lai).*

Ta có $2013 \equiv 18 \pmod{21} \Rightarrow 2013^3 \equiv 18^3 \equiv 15 \pmod{21}$. Với mọi $k \in \mathbb{N}^*$ ta có $15^k - 15 = 15(15^{k-1} - 1) \;\vdots\; 15 \cdot 14 = 210 \;\vdots\; 21$, do đó $15^k \equiv 15 \pmod{21}$, suy ra $2013^{3k} \equiv 15 \pmod{21}$.

Do đó $A = 2013^{3(10n^2 + n + 671) + n} \equiv 15 \cdot 2013^n \pmod{21}$.
- Nếu $n = 3m$ thì $A \equiv 15^2 \equiv 15 \pmod{21}$ (hoặc $m = 0 \Rightarrow A \equiv 15 \pmod{21}$).
- Nếu $n = 3m + 1$ thì $A \equiv 15 \cdot 18 \equiv 18 \pmod{21}$.
- Nếu $n = 3m + 2$ thì $A \equiv 15 \cdot 18^2 \equiv 9 \pmod{21}$.

Vậy $X = \{9; 15; 18\}$. $\blacksquare$

**Nhận xét.** Tuyên dương các bạn có lời giải tốt đến từ Phú Thọ, Thanh Hoá, Bắc Giang, Hà Nam, Nghệ An, Hà Tĩnh, Quảng Nam, Long An, Cần Thơ, Vĩnh Long. *(Đặng Hùng Thắng)*

## Bài T10/436

*Cho dãy số tự nhiên $(x_n)$ với $x_1 = 2$, $x_{n+1} = \left[\dfrac{3}{2}x_n\right]$, $\forall n = 1, 2, 3, \dots$, ở đó $[x]$ là số nguyên lớn nhất không vượt quá $x$. Chứng minh rằng trong dãy $(x_n)$ có vô hạn số chẵn và vô hạn số lẻ.*

**Lời giải.** Nếu $a \ge 2$ nguyên dương thì $\dfrac{3a}{2} \ge \dfrac{2a + 2}{2} = a + 1 \Rightarrow \left[\dfrac{3a}{2}\right] \ge a + 1 > a$, nên $2 = x_1 < x_2 < x_3 < \dots$

Xét $m$ nguyên dương tuỳ ý:
- *Trường hợp 1.* $x_m$ chẵn, viết $x_m = 2^u \cdot v$ ($u, v \in \mathbb{N}^*$, $v$ lẻ). Khi đó $x_{m+1} = 3 \cdot 2^{u-1} \cdot v, \dots, x_{m+u} = 3^u \cdot v$ là số lẻ.
- *Trường hợp 2.* $x_m$ lẻ, viết $x_m = 2^u \cdot v + 1$ ($u, v \in \mathbb{N}^*$, $v$ lẻ). Khi đó $x_{m+1} = \left[\dfrac{3(2^u v + 1)}{2}\right] = 3 \cdot 2^{u-1} \cdot v + 1, \dots, x_{m+u} = 3^u \cdot v + 1$ là số chẵn.

Từ đó suy ra trong dãy $(x_n)$ có vô hạn số chẵn và vô hạn số lẻ. $\blacksquare$

**Nhận xét.** Hoan nghênh các bạn giải tốt đến từ Vĩnh Phúc, Phú Thọ, Nghệ An. *(Nguyễn Minh Đức)*

## Bài T11/436

*Cho số thực $x \ge 1$. Tìm giới hạn $\displaystyle\lim_{n \to +\infty} (2\sqrt[n]{x} - 1)^n$.*

**Lời giải.** *(Theo đa số các bạn)* Với $x = 1$ thì $\lim_{n \to +\infty} (2\sqrt[n]{1} - 1)^n = 1$.

Xét $x > 1$. Từ bất đẳng thức $(\sqrt[n]{x} - 1)^2 > 0$, ta có

$$(2\sqrt[n]{x} - 1)^n < (\sqrt[n]{x^2})^n = x^2. \tag{1}$$

Mặt khác

$$(2\sqrt[n]{x} - 1)^n = x^2\left(1 + \frac{2}{\sqrt[n]{x}} - \frac{1}{\sqrt[n]{x^2}} - 1\right)^n = x^2(1 + y)^n, \tag{2}$$

trong đó $y = \dfrac{2\sqrt[n]{x} - 1}{\sqrt[n]{x^2}} - 1 > -1$. Theo BĐT Bernoulli:

$$(1 + y)^n \ge 1 + ny = 1 - n \cdot \frac{(\sqrt[n]{x} - 1)^2}{\sqrt[n]{x^2}}. \tag{3}$$

Cũng theo BĐT Bernoulli, $x = \big(1 + (\sqrt[n]{x} - 1)\big)^n \ge 1 + n(\sqrt[n]{x} - 1) > n(\sqrt[n]{x} - 1) \Rightarrow (\sqrt[n]{x} - 1)^2 < \dfrac{x^2}{n^2}$ (4).

Kết hợp (1), (3), (4) ta thu được

$$x^2\left(1 - \frac{x^2}{n\sqrt[n]{x^2}}\right) < (2\sqrt[n]{x} - 1)^n < x^2. \tag{6}$$

Vì $\lim_{n \to +\infty} x^2\left(1 - \dfrac{x^2}{n\sqrt[n]{x^2}}\right) = x^2$, theo nguyên lí kẹp ta được $\lim_{n \to +\infty} (2\sqrt[n]{x} - 1)^n = x^2$.

*Kết luận:* Với mọi $x \ge 1$, $\displaystyle\lim_{n \to +\infty} (2\sqrt[n]{x} - 1)^n = x^2$. $\blacksquare$

**Nhận xét.** Tổng quát: $\lim_{n \to +\infty} \big((k + 1)\sqrt[n]{x} - k\big)^n = x^{k+1}$ ($k \in \mathbb{N}^*$). Tuyên dương các bạn có lời giải đúng đến từ Yên Bái, Bắc Ninh, Hưng Yên, Hà Nam, Thanh Hoá, Hà Tĩnh, Long An, Đắk Lắk, Gia Lai, Cà Mau. *(Nguyễn Văn Mậu)*

## Bài T12/436

*Cho tam giác $ABC$ có diện tích $S$ và $P$ là điểm bất kì. Gọi $A', B', C'$ là trung điểm các cạnh $BC, CA, AB$; $h_a, h_b, h_c$ là độ dài các đường cao tương ứng. Chứng minh rằng*

$$PA^2 + PB^2 + PC^2 \ge \frac{4}{\sqrt{3}} S \cdot \max\left\{\frac{PA + PA'}{h_a},\; \frac{PB + PB'}{h_b},\; \frac{PC + PC'}{h_c}\right\}.$$

**Lời giải.** Gọi $a, b, c$ là độ dài các cạnh $BC, CA, AB$. Theo công thức đường trung tuyến và BĐT Cauchy:

$$PA^2 + PB^2 + PC^2 = PA^2 + 2\cdot\frac{2(PB^2 + PC^2) - a^2}{4} + \frac{a^2}{2} = PA^2 + 2PA'^2 + \frac{a^2}{2}$$

$$= \left(\frac{a^2}{3} + PA^2\right) + \left(\frac{a^2}{6} + 2PA'^2\right) \ge \frac{2a}{\sqrt{3}}PA + \frac{2a}{\sqrt{3}}PA' = \frac{2ah_a}{\sqrt{3}}\cdot\frac{PA + PA'}{h_a} = \frac{4S}{\sqrt{3}}\cdot\frac{PA + PA'}{h_a}.$$

Tương tự cho $h_b, h_c$. Vậy

$$PA^2 + PB^2 + PC^2 \ge \frac{4S}{\sqrt{3}}\max\left\{\frac{PA + PA'}{h_a},\; \frac{PB + PB'}{h_b},\; \frac{PC + PC'}{h_c}\right\}. \quad \blacksquare$$

**Nhận xét.** Khi $P \equiv G$, BĐT này kéo theo BĐT quen biết $a^2 + b^2 + c^2 \ge 4\sqrt{3}S$. Tuyên dương các bạn có lời giải tốt đến từ Vĩnh Phúc, Hưng Yên, Quảng Bình, Bình Định, Phú Yên, TP. Hồ Chí Minh. *(Nguyễn Minh Hà)*

## Bài L1/436

*Một khối hình nón có đường kính đáy là $D$ và độ cao $H$ được nhúng chìm trong nước. Trục của hình nón lập với mặt chất lỏng một góc $\alpha$, khoảng cách từ mặt chất lỏng tới tâm của đáy hình nón là $h$. Tìm lực tác dụng lên mặt bên của khối hình nón, biết khối lượng riêng của nó là $\rho$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/440/figures/fig-10-l1-436-de.svg' | relative_url }}" alt="Hình vẽ đề Bài L1/436">
  <figcaption>Hình vẽ đề Bài L1/436</figcaption>
</figure>

**Lời giải.** Vì khối nón nằm lơ lửng trong nước nên khối lượng riêng của nó bằng khối lượng riêng của nước (kí hiệu là $\rho$). Áp lực của nước lên đáy là

$$F_d = \rho g h s = \pi \rho g h \frac{D^2}{4}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/440/figures/fig-10-l1-436-giai.svg' | relative_url }}" alt="Hình vẽ lời giải Bài L1/436">
  <figcaption>Giản đồ lực Bài L1/436</figcaption>
</figure>

Gọi lực tác dụng lên mặt bên của khối nón là $\vec{F}_b$. Ta có $\vec{F}_A = \vec{F}_d + \vec{F}_b = -m\vec{g} = -\rho\pi\dfrac{D^2}{4}\cdot\dfrac{H}{3}\vec{g}$. Từ hình vẽ ta có

$$F_b = \sqrt{F_A^2 + F_d^2 + 2F_A F_d \sin\alpha} = \frac{\pi D^2 \rho g}{12}\sqrt{H^2 + 6Hh\sin\alpha + 9h^2}. \quad \blacksquare$$

**Nhận xét.** Tuyên dương các bạn có lời giải đúng đến từ Vĩnh Phúc, Nghệ An. *(Nguyễn Xuân Quang)*

## Bài L2/436

*Các chi tiết máy sau khi sản xuất được chuyển ra ngoài nhờ hai băng tải chuyển động vuông góc với cùng tốc độ $v_0$. Sau khi các chi tiết máy tới băng tải I, chúng trượt vào chính giữa băng tải II. Nếu tốc độ của băng tải II tăng lên $n$ lần thì tốc độ của băng tải I phải tăng lên bằng bao nhiêu để các chi tiết máy vẫn trượt đến chính giữa băng tải II (kích thước các chi tiết đó có thể bỏ qua)?*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/440/figures/fig-10-l2-436-de.svg' | relative_url }}" alt="Hình vẽ đề Bài L2/436">
  <figcaption>Hình vẽ đề Bài L2/436</figcaption>
</figure>

**Lời giải.** Chọn hệ quy chiếu gắn với băng tải II. Gọi $d$ là độ rộng của băng tải II; vận tốc các băng tải trước khi tăng tốc độ là $\vec{v}_1$ và $\vec{v}_2$ ($|\vec{v}_1| = |\vec{v}_2| = v_0$; $\vec{v}_1 \perp \vec{v}_2$). Vận tốc chi tiết máy đối với băng tải II là $\vec{v}_{1,2} = \vec{v}_1 - \vec{v}_2$. Góc giữa $\vec{v}_{1,2}$ và $\vec{v}_2$ là $\alpha = 45^\circ$, $v_{1,2} = \sqrt{2}v_0$. Theo định lí động năng:

$$\mu mg \cdot \frac{d}{2\sin\alpha} = mv_0^2 \tag{1}$$

(trong đó $\mu$ là hệ số ma sát).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/440/figures/fig-10-l2-436-giai.svg' | relative_url }}" alt="Hình vẽ lời giải Bài L2/436">
  <figcaption>Giản đồ vận tốc Bài L2/436</figcaption>
</figure>

Khi tăng tốc độ băng tải II lên $n$ lần, vận tốc chi tiết máy khi vào băng tải II là $v'_{1,2} = \sqrt{v_x^2 + n^2 v_0^2}$ (2), góc giữa $\vec{v}'_{1,2}$ và $\vec{v}_2$ có $\sin\alpha_1 = \dfrac{v_x}{\sqrt{v_x^2 + n^2 v_0^2}}$ (3). Điều kiện dừng lại giữa băng tải II:

$$\mu mg \cdot \frac{d}{2\sin\alpha_1} = \frac{1}{2}m(v_x^2 + n^2 v_0^2). \tag{4}$$

Từ các phương trình trên tìm được

$$v_x = v_0\sqrt{\frac{\sqrt{n^4 + 8} - n^2}{2}}.$$

Vậy tốc độ của băng tải I phải tăng lên $\sqrt{\dfrac{\sqrt{n^4 + 8} - n^2}{2}}$ lần. *(Đặng Thanh Hải)*

## Thông báo: Kế hoạch phát hành Đặc san 2014

- Năm 2014 Tạp chí TH&amp;TT xuất bản $6$ số Đặc san vào các tháng $1, 3, 4$ và $10$:
  1. Đặc san số $10$ phát hành vào tháng $1$, Đặc san số $11$ phát hành vào tháng $3$.
  2. Từ Quý II, mỗi số đặc san dành trọn nội dung cho một bậc học: Đặc san số $12$ (THCS) và số $13$ (THPT) phát hành vào tháng $4$; Đặc san số $14$ (THCS) và số $15$ (THPT) phát hành vào tháng $10$.
- Bạn đọc có thể đặt mua các số Đặc san này tại các cơ sở Bưu điện trong cả nước theo **Mã số C.168.1**, hoặc liên hệ theo địa chỉ ghi trên bìa 1 của Tạp chí, Đặc san.
