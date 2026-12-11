---
layout: thtt_article
title: "Giải bài kỳ trước (Bài T1/550 – T12/550, L1/550 – L2/550)"
slug: "06-giai-bai-ky-truoc-550"
section: "Giải bài kỳ trước"
author: "Nhiều tác giả"
issue: 554
month: 8
year: 2023
magazine_pages: "22–30"
lang: vi
permalink: /thtt/554/06-giai-bai-ky-truoc-550/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/554/photos/sec-giai-bai-ky-truoc.webp' | relative_url }}" alt="Chuyên mục Giải bài kỳ trước">
</figure>

### Bài T1/550
*Tìm các số nguyên dương $a, b$ sao cho: $a^b + b^a = 2020$.*

**Lời giải.** Giả sử rằng $b \ge a \ge 1$ (nếu $a \ge b \ge 1$ thì đổi số $a$ cho số $b$ trong giả thiết). Từ giả thiết có
$$2020 = a^b + b^a \ge a^a + a^a = 2a^a$$
nên $a^a \le 1010 < 5^5 = 3125$, suy ra $a \le 4$.

- Nếu $a = 1$ thì $1^b + b^1 = 2020$, suy ra $b = 2019$ (thỏa mãn).
- Nếu $a = 2$ thì $2^b + b^2 = 2020$ mà $2^{10} + 10^2 = 1124 < 2020 < 2^{11} + 11^2 = 2169$, suy ra $10 < b < 11$ (không thỏa mãn).
- Nếu $a = 3$ thì $3^b + b^3 = 2020$ mà $3^6 + 6^3 = 945 < 2020 < 3^7 + 7^3 = 2530$, suy ra $6 < b < 7$ (không thỏa mãn).
- Nếu $a = 4$ thì $4^b + b^4 = 2020$ mà $4^5 + 5^4 = 1649 < 2020 < 4^6 + 6^4 = 5392$, suy ra $5 < b < 6$ (không thỏa mãn).

Vậy chỉ có các số $(a; b)$ bằng $(1; 2019)$ và $(2019; 1)$ thỏa mãn đề bài toán.

*Nhận xét.* Nhiều bạn học sinh (từ Nghệ An, Quảng Ngãi và một bạn chưa ghi tên) đã gửi lời giải đúng. — *Nguyễn Việt Hải*

### Bài T2/550
*Cho $a, b, c, d$ là bốn số dương thỏa mãn $a + b + c + d = 16$. Chứng minh rằng:*
$$6\sqrt[3]{2} < \sqrt[3]{a + b + c} + \sqrt[3]{b + c + d} + \sqrt[3]{c + d + a} + \sqrt[3]{d + a + b} < 8\sqrt[3]{2}.$$

**Lời giải.** Vì $a, b, c, d$ là các số dương, cho nên ta có:
$$a + b + c < a + b + c + d; \quad b + c + d < a + b + c + d;$$
$$c + b + a < a + b + c + d; \quad d + a + b < a + b + c + d.$$
Suy ra:
$$\frac{a + b + c}{a + b + c + d} < 1; \quad \frac{b + c + d}{a + b + c + d} < 1; \quad \frac{c + d + a}{a + b + c + d} < 1; \quad \frac{d + a + b}{a + b + c + d} < 1$$
và do đó ta có:
$$\begin{aligned}
\frac{a + b + c}{a + b + c + d} &< \sqrt[3]{\frac{a + b + c}{a + b + c + d}} < 1; \\
\frac{b + c + d}{a + b + c + d} &< \sqrt[3]{\frac{b + c + d}{a + b + c + d}} < 1; \\
\frac{c + d + a}{a + b + c + d} &< \sqrt[3]{\frac{c + d + a}{a + b + c + d}} < 1; \\
\frac{d + a + b}{a + b + c + d} &< \sqrt[3]{\frac{d + a + b}{a + b + c + d}} < 1.
\end{aligned}$$
Cộng theo vế các bất đẳng thức trên ta có:
$$3 < \frac{\sqrt[3]{a + b + c} + \sqrt[3]{b + c + d} + \sqrt[3]{c + d + a} + \sqrt[3]{d + a + b}}{\sqrt[3]{a + b + c + d}} < 4.$$
Thay $a + b + c + d = 16$, ta thu được bất đẳng thức cần chứng minh:
$$6\sqrt[3]{2} < \sqrt[3]{a + b + c} + \sqrt[3]{b + c + d} + \sqrt[3]{c + d + a} + \sqrt[3]{d + a + b} < 8\sqrt[3]{2}.$$

*Nhận xét.* Nhiều bạn học sinh (từ Hưng Yên, TP. Hồ Chí Minh, Nghệ An) đã có lời giải đúng. — *Vũ Đình Hòa*

### Bài T3/550
*Biết số tự nhiên $\overline{abcdefghi}$ (có chín chữ số) có ước nguyên tố lớn hơn $199998$. Hỏi phương trình bậc hai $ax^2 + \overline{bcde}\cdot x + \overline{fghi} = 0$ (ẩn $x$) có thể có nghiệm hữu tý không?*

**Lời giải.** Gọi $P$ là ước nguyên tố lớn hơn $199998$ của số $\overline{abcdefghi}$ thì $\overline{abcdefghi} = Pt$ (với $t \in \mathbb{N}^*$).

Phương trình bậc hai $ax^2 + \overline{bcde}\cdot x + \overline{fghi} = 0 \ (1)$ có $\Delta = \overline{bcde}^2 - 4a \cdot \overline{fghi}$. Dễ thấy $\Delta$ là số nguyên.

Giả sử phương trình $(1)$ có nghiệm hữu tỉ thì $\Delta$ phải là số chính phương, kí hiệu $\Delta = m^2 \ (m \in \mathbb{N})$. Khi đó:
$$\overline{bcde}^2 - 4a \cdot \overline{fghi} = m^2 \Leftrightarrow \overline{bcde}^2 - m^2 = 4a \cdot \overline{fghi}.$$
Do $4a \cdot \overline{fghi} \ge 0$ nên $\overline{bcde}^2 \ge m^2 \Leftrightarrow \overline{bcde} \ge m$. Ta có:
$$\begin{aligned}
4a \cdot Pt &= 4a \cdot \overline{abcdefghi} = 4a(a \cdot 10^8 + \overline{bcde} \cdot 10^4 + \overline{fghi}) \\
&= (2a \cdot 10^4)^2 + 2(2a \cdot 10^4)\overline{bcde} + \overline{bcde}^2 - m^2 \\
&= (2a \cdot 10^4 + \overline{bcde})^2 - m^2.
\end{aligned}$$
Suy ra:
$$4a \cdot Pt = (2a \cdot 10^4 + \overline{bcde} - m)(2a \cdot 10^4 + \overline{bcde} + m). \quad (2)$$
Do đó: $(2a \cdot 10^4 + \overline{bcde} - m) \vdots P$ hoặc $(2a \cdot 10^4 + \overline{bcde} + m) \vdots P \ (3)$.

Mặt khác, dễ thấy $4a \cdot Pt$ và $2a \cdot 10^4 + \overline{bcde} + m$ là các số nguyên dương, từ $(2)$ suy ra $2a \cdot 10^4 + \overline{bcde} - m$ cũng là số nguyên dương. Do đó:
$$\begin{aligned}
1 \le 2a \cdot 10^4 + \overline{bcde} - m &\le 2a \cdot 10^4 + \overline{bcde} + m \\
&\le 2a \cdot 10^4 + \overline{bcde} + \overline{bcde} \\
&= 2(a \cdot 10^4 + \overline{bcde}) = 2 \cdot \overline{abcde} \\
&\le 2 \cdot 99999 = 199998 < P
\end{aligned}$$
nên $(2a \cdot 10^4 + \overline{bcde} - m)$ và $(2a \cdot 10^4 + \overline{bcde} + m)$ đều không chia hết cho $P \ (4)$.

Nhận thấy $(3)$ và $(4)$ mâu thuẫn với nhau. Vậy phương trình $(1)$ không có nghiệm hữu tỉ.

*Nhận xét.* Đa số các bạn gửi bài đều giải cho lời giải đúng; nhiều bạn từ Hà Nội, Thanh Hóa, Nghệ An có lập luận chặt chẽ và ngắn gọn. — *Phạm Thị Bạch Ngọc*

### Bài T4/550
*Cho hình chữ nhật $ABCD$ ($AB < BC$). Qua $B$ kẻ đường thẳng vuông góc với $AC$ và lấy trên đó điểm $E$ sao cho $BE = AC$. Tính số đo góc $\widehat{EDC}$.*

**Lời giải.**

- *Trường hợp $E, B$ khác phía so với $AC$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/554/figures/fig-06-t4-1.svg' | relative_url }}" alt="Bài T4/550 — Trường hợp E, B khác phía so với AC">
  <figcaption>Trường hợp $E, B$ khác phía so với $AC$</figcaption>
</figure>

Gọi $G$ là trung điểm của $DE$, $O$ là tâm hình chữ nhật $ABCD$. Ta có $BE = AC = BD$ nên tam giác $EBD$ cân. Suy ra $BG \perp DE$. Từ đó suy ra $G$ thuộc đường tròn tâm $O$ đường kính $AC$.

Mặt khác, $GO \parallel BE$ (tính chất đường trung bình) suy ra $GO \perp AC$, nên tam giác $AGC$ vuông cân.

Xét đường tròn $(ABCDG)$ có
$$\widehat{GDC} = 180^\circ - \widehat{GAC} = 135^\circ.$$
Do đó $\widehat{EDC} = 135^\circ$.

- *Trường hợp $B, E$ cùng phía so với $AC$*, làm hoàn toàn tương tự, ta tính được $\widehat{EDC} = 45^\circ$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/554/figures/fig-06-t4-2.svg' | relative_url }}" alt="Bài T4/550 — Trường hợp B, E cùng phía so với AC">
  <figcaption>Trường hợp $B, E$ cùng phía so với $AC$</figcaption>
</figure>

*Nhận xét.* Một số bạn không chia hai trường hợp của bài toán; nhiều bạn từ Phú Thọ, Nghệ An, TP. Hồ Chí Minh, Hà Tĩnh, Sơn La có lời giải tốt. — *Nguyễn Thanh Hồng*

### Bài T5/550
*Cho $a, b$ là hai số thực dương thỏa mãn $\dfrac{4}{a^2} + \dfrac{1}{b^2} = \dfrac{5}{4}$. Tìm giá trị nhỏ nhất của biểu thức $P = 4a + b$.*

**Lời giải.** Áp dụng bất đẳng thức Cauchy cho ba số dương, ta có:
$$\frac{4}{a^2} + \frac{a}{2} + \frac{a}{2} \ge 3\sqrt[3]{\frac{4}{a^2} \cdot \frac{a}{2} \cdot \frac{a}{2}} = 3 \Rightarrow \frac{4}{a^2} + a \ge 3 \quad (1)$$
$$\frac{1}{b^2} + \frac{b}{8} + \frac{b}{8} \ge 3\sqrt[3]{\frac{1}{b^2} \cdot \frac{b}{8} \cdot \frac{b}{8}} = \frac{3}{4} \Rightarrow \frac{1}{b^2} + \frac{b}{4} \ge \frac{3}{4}. \quad (2)$$
Cộng theo vế của $(1)$ và $(2)$ ta được:
$$\frac{4}{a^2} + \frac{1}{b^2} + a + \frac{b}{4} \ge \frac{15}{4} \Rightarrow \frac{5}{4} + \frac{4a + b}{4} \ge \frac{15}{4} \Rightarrow \frac{P}{4} = \frac{4a + b}{4} \ge \frac{10}{4} \Rightarrow P \ge 10.$$
Đẳng thức xảy ra $\Leftrightarrow \begin{cases} \dfrac{4}{a^2} = \dfrac{a}{2} \\ \dfrac{1}{b^2} = \dfrac{b}{8} \end{cases} \Leftrightarrow a = b = 2$.

Vậy $\min P = 10$, giá trị đó đạt được khi và chỉ khi $a = b = 2$.

*Nhận xét.* Có thể giải bài toán bằng cách:
1) Áp dụng bất đẳng thức Cauchy có: $\dfrac{4}{a^2} + 1 \ge \dfrac{4}{a}$; $\dfrac{1}{b^2} + \dfrac{1}{4} \ge \dfrac{1}{b}$; cộng theo vế hai BĐT này và sử dụng giả thiết, ta được:
$$\frac{5}{2} \ge \frac{4}{a} + \frac{1}{b} = \frac{4^2}{4a} + \frac{1^2}{b} \ge \frac{(4 + 1)^2}{4a + b} = \frac{25}{P} \Rightarrow P \ge 10.$$
2) Áp dụng bất đẳng thức Cauchy cho $5$ số dương, ta có:
$$\frac{5}{4} = \frac{1}{a^2} + \frac{1}{a^2} + \frac{1}{a^2} + \frac{1}{a^2} + \frac{1}{b^2} \ge 5\sqrt[5]{\frac{1}{a^8 b^2}} \Rightarrow a^8 b^2 \ge 1024;$$
$$P = a + a + a + a + b \ge 5\sqrt[5]{a^4 b} \Rightarrow P \ge 10.$$

Nhiều bạn học sinh từ Sơn La, Hà Tĩnh, Nghệ An, Thanh Hóa, Hà Nội, Phú Thọ, TP. Hồ Chí Minh có bài giải tốt. — *Nguyễn Anh Dũng*

### Bài T6/550
*Giải phương trình*
$$x^4 - x^3 - 4x^2 + 3x + 2 = 0 \quad (1).$$

**Lời giải.** Trước hết ta giải phương trình trên đoạn $[-2; 2]$. Đặt $x = 2\cos t, t \in [0; \pi]$. Khi đó $(1)$ trở thành:
$$16\cos^4 t - 8\cos^3 t - 16\cos^2 t + 6\cos t + 2 = 0 \Leftrightarrow \cos 4t = \cos 3t \Leftrightarrow \left[\begin{aligned} t &= k2\pi \\ t &= \frac{k2\pi}{7}. \end{aligned}\right.$$
Do $t \in [0; \pi]$ nên $t \in \left\{0; \dfrac{2\pi}{7}; \dfrac{4\pi}{7}; \dfrac{6\pi}{7}\right\}$. Vậy trên đoạn $[-2; 2]$ phương trình $(1)$ có $4$ nghiệm, mặt khác $(1)$ là phương trình bậc $4$ nên có tối đa là $4$ nghiệm. Vậy $(1)$ có tập nghiệm $S$ là:
$$S = \left\{2; \cos\frac{2\pi}{7}; \cos\frac{4\pi}{7}; \cos\frac{6\pi}{7}\right\}$$
*(Lưu ý in ấn gốc: do $x = 2\cos t$, các nghiệm tương ứng là $2, 2\cos\dfrac{2\pi}{7}, 2\cos\dfrac{4\pi}{7}, 2\cos\dfrac{6\pi}{7}$.)*

*Nhận xét.* Đây là một cách giải ngắn gọn và hay (của tác giả đề toán). Nhiều bạn phân tích $(1) \Leftrightarrow (x - 2)(x^3 + x^2 - 2x - 1) = 0$ rồi giải phương trình bậc ba $x^3 + x^2 - 2x - 1 = 0$ bằng nhiều cách, trong đó có hướng dùng số phức ngắn gọn. Các bạn từ Vĩnh Long, Quảng Bình, Thừa Thiên Huế, Vĩnh Phúc có lời giải đúng. — *Trần Hữu Nam*

### Bài T7/550
*Cho hàm số $f(x) = x^2 + m$. Tìm $m$ để phương trình $f(f(x)) = x$ có bốn nghiệm $x_1, x_2, x_3, x_4$ sao cho biểu thức*
$$Q(x) = x_1^2 + x_2^2 + x_3^2 + x_4^2 - x_1 x_2 x_3 x_4$$
*đạt giá trị lớn nhất.*

**Lời giải.** *(Của bạn Nguyễn Tuấn Kiệt và nhiều bạn khác)* Vì $f(x) = x^2 + m$ nên
$$f(f(x)) = (f(x))^2 + m = (x^2 + m)^2 + m.$$
Phương trình $f(f(x)) = x$ trở thành:
$$\begin{aligned}
(x^2 + m)^2 + m = x &\Leftrightarrow (x^2 + m)^2 - x^2 + x^2 + m - x = 0 \\
&\Leftrightarrow (x^2 + m + x)(x^2 + m - x) + x^2 + m - x = 0 \\
&\Leftrightarrow (x^2 + m - x)(x^2 + m + x + 1) = 0 \\
&\Leftrightarrow \left[\begin{aligned} x^2 - x + m &= 0 \quad (1) \\ x^2 + x + 1 + m &= 0 \quad (2). \end{aligned}\right.
\end{aligned}$$
Để phương trình $f(f(x)) = x$ có bốn nghiệm thực thì cả hai phương trình $(1)$ và $(2)$ đều phải có hai nghiệm thực, tức là
$$\begin{cases} \Delta_1 = 1 - 4m \ge 0 \\ \Delta_2 = 1 - 4(1 + m) \ge 0 \end{cases} \Leftrightarrow \begin{cases} m \le \dfrac{1}{4} \\ m \le -\dfrac{3}{4} \end{cases} \Leftrightarrow m \le -\frac{3}{4}. \quad (*)$$
Giả sử $x_1, x_2$ là nghiệm của $(1)$, $x_3, x_4$ là nghiệm của $(2)$, với điều kiện $(*)$ ta có:
$$\begin{aligned}
Q(x) &= x_1^2 + x_2^2 + x_3^2 + x_4^2 - x_1 x_2 x_3 x_4 \\
&= (x_1 + x_2)^2 - 2x_1 x_2 + (x_3 + x_4)^2 - 2x_3 x_4 - x_1 x_2 x_3 x_4 \\
&= 1^2 - 2m + 1^2 - 2(1 + m) - m(1 + m) \\
&= -m^2 - 5m = -\left(m + \frac{5}{2}\right)^2 + \frac{25}{4} \le \frac{25}{4}.
\end{aligned}$$
Vậy $\max Q(x) = \dfrac{25}{4}$ khi $m = -\dfrac{5}{2}$ (thỏa mãn điều kiện $(*)$).

*Nhận xét.* Một số bạn quên đặt điều kiện để phương trình có bốn nghiệm thực (dù đề chỉ nói "có bốn nghiệm"). Đông đảo các bạn học sinh từ Bình Định, Hà Nội, Hà Tĩnh, Hưng Yên, Nghệ An, Phú Thọ, Quảng Bình, Sóc Trăng, Sơn La, Thanh Hóa, Thừa Thiên Huế, Vĩnh Long đã gửi lời giải tốt. — *Tạ Duy Phượng*

### Bài T8/550
*Cho hình chóp tam giác $S.ABC$. $M$ là điểm bất kỳ trên mặt đáy $(ABC)$ và thuộc miền trong tam giác $ABC$. Qua $M$ kẻ các đường thẳng song song với các mặt $(SBC), (SCA), (SAB)$ theo thứ tự cắt $SA, SB, SC$ lần lượt tại $X, Y, Z$. Chứng minh rằng $V_{M.XYZ} \le \dfrac{2}{27} V_{S.ABC}$, trong đó ký hiệu $V_{M.XYZ}, V_{S.ABC}$ tương ứng là thể tích khối chóp $M.XYZ$ và $S.ABC$. Tìm vị trí của $M$ để đẳng thức xảy ra.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/554/figures/fig-06-t8.svg' | relative_url }}" alt="Hình chóp S.ABC với điểm M thuộc đáy (ABC) và các giao điểm X, Y, Z">
  <figcaption>Hình vẽ Bài T8/550</figcaption>
</figure>

Gọi $D, E, F$ theo thứ tự là giao điểm của các cặp đường thẳng: $(AM, BC); (BM, CA); (CM, AB)$. Khi đó từ giả thiết bài toán có $MX \parallel SD, MY \parallel SE, MZ \parallel SF$. Đặt $x = \dfrac{MD}{AD}; y = \dfrac{ME}{BE}; z = \dfrac{MF}{CF}$. Sử dụng phương pháp diện tích trong tam giác $ABC$ dễ chứng minh được: $x + y + z = 1$. Ta có:
$$\begin{aligned}
\frac{V_{M.BCZY}}{V_{S.ABC}} &= \frac{d(M, (SBC))}{d(A, (SBC))} \cdot \frac{S_{BCZY}}{S_{SBC}} \\
&= \frac{d(M, (SBC))}{d(A, (SBC))} \cdot \left(1 - \frac{S_{SYZ}}{S_{SBC}}\right) \\
&= \frac{MD}{AD} \cdot \left(1 - \frac{SY}{SB} \cdot \frac{SZ}{SC}\right) = \frac{MD}{AD}\left(1 - \frac{ME}{BE} \cdot \frac{MF}{CF}\right)
\end{aligned}$$
$$\Rightarrow V_{M.BCZY} = x(1 - yz) \cdot V_{S.ABC}.$$
Tương tự: $V_{M.ACZX} = y(1 - xz) \cdot V_{S.ABC}$; $V_{M.ABYX} = z(1 - xy) \cdot V_{S.ABC}$.

Mặt khác:
$$\frac{V_{S.XYZ}}{V_{S.ABC}} = \frac{SX}{SA} \cdot \frac{SY}{SB} \cdot \frac{SZ}{SC} = \frac{MD}{AD} \cdot \frac{ME}{BE} \cdot \frac{MF}{CF} \Rightarrow V_{S.XYZ} = xyz \cdot V_{S.ABC}.$$
Từ đó:
$$\begin{aligned}
V_{M.XYZ} &= V_{S.ABC} - V_{S.XYZ} - V_{M.BCZY} - V_{M.ACZX} - V_{M.ABYX} \\
&= V_{S.ABC} - xyz \cdot V_{S.ABC} - x(1 - yz) \cdot V_{S.ABC} - y(1 - xz) \cdot V_{S.ABC} - z(1 - xy) \cdot V_{S.ABC} \\
&= (1 - x - y - z + 2xyz) \cdot V_{S.ABC} = 2xyz \cdot V_{S.ABC} \\
&\le \frac{2}{27}(x + y + z)^3 \cdot V_{S.ABC} = \frac{2}{27} \cdot V_{S.ABC}.
\end{aligned}$$
Đẳng thức xảy ra khi và chỉ khi $x = y = z = \dfrac{1}{3} \Leftrightarrow S_{BMC} = S_{CMA} = S_{AMB} = \dfrac{1}{3}S_{ABC}$, lúc đó $M$ là trọng tâm tam giác $ABC$.

*Nhận xét.*
1) Từ lời giải bài T8/550 chúng ta sẽ giải quyết được bài toán sau: *Cho trước góc tam diện $S.xyz$ và một điểm $M$ cố định nằm trong góc tam diện đó. Một mặt phẳng $(\alpha)$ thay đổi qua $M$ cắt $Sx, Sy, Sz$ theo thứ tự tại $A, B, C$. Xác định vị trí của mặt phẳng $(\alpha)$ để cho thể tích tứ diện $SABC$ đạt giá trị nhỏ nhất $(*)$.*
2) Mời bạn đọc phát biểu hai bài toán tương tự đối với bài T8/550 và bài toán $(*)$ trong hình học phẳng và giải hai bài toán đó.
3) Rất ít bạn tham gia giải bài toán này; ba bạn từ Hà Nội, Phú Yên và Vĩnh Long có lời giải đúng. — *Hồ Quang Vinh*

### Bài T9/550
*Có $9$ lô hàng dễ vỡ được đánh số lần lượt là $1, 2, \dots, 9$ cần phải đóng gói vào thùng chứa hàng hình vuông $3 \times 3$ gồm $9$ ô chứa. Một robot được giao cho việc đóng gói này. Robot được lập trình lần lượt đóng gói lô hàng thứ nhất tới lô hàng thứ hai ... theo cách sau: Mỗi lần đóng gói một lô hàng vào ô chứa, nó ưu tiên đóng gói mỗi lô hàng vào ô trống (tùy ý) không có cạnh chung với các ô chứa đã có hàng bên trong. Trong trường hợp không còn ô trống nào như vậy, nó mới đưa hàng vào một trong các ô trống tùy ý còn lại. Hãy xác định xem, bằng cách đó, có thể có bao nhiêu cách đóng gói lô hàng (hai cách đóng gói lô hàng được coi là khác nhau nếu có một lô hàng trong lần đóng gói này được đóng vào ô chứa khác với ô chứa nó trong lần đóng gói kia)?*

**Lời giải.** Ta đánh dấu $5$ ô vuông của bảng $3 \times 3$ như hình vẽ.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/554/figures/fig-06-t9.svg' | relative_url }}" alt="Các lưới 3x3 minh họa cách đánh dấu 5 ô và hai khả năng đặt 3 lô hàng đầu tiên">
  <figcaption>Lưới $3 \times 3$ đánh dấu 5 ô (trái) và hai khả năng trong TH3 (giữa, phải)</figcaption>
</figure>

Ta xét các trường hợp:

- **TH1:** *Ba lô hàng đầu tiên được đóng gói vào $3$ trong $5$ ô được đánh dấu nói trên.*
Do $3$ ô bất kỳ được đánh dấu đều có chung cạnh với tất cả các ô không được đánh dấu nên năm lô hàng đầu tiên sẽ được đóng gói vào $5$ ô được đánh dấu. Số cách đóng gói năm lô hàng vào $5$ ô được đánh dấu là $5!$. Lúc này, các ô không được đánh dấu đều chung cạnh với ít nhất một trong các ô được đánh dấu nên Robot sẽ đóng gói nốt bốn lô hàng còn lại vào $4$ ô không được đánh dấu và do đó có $4!$ cách.
Trong trường hợp này, số cách đóng gói là $5! \cdot 4!$.

- **TH2:** *Ba lô hàng đầu tiên không được đóng gói vào $3$ ô nào trong $5$ ô được đánh dấu (tức là cả 3 ô đều thuộc 4 ô không đánh dấu).*
Do ba ô bất kỳ không được đánh dấu đều có chung cạnh với ít nhất một trong các ô được đánh dấu nên bốn lô hàng đầu tiên sẽ được đóng gói vào cả $4$ ô không được đánh dấu và có $4!$ cách đóng gói như thế. Lúc này, năm lô hàng còn lại sẽ được đóng gói vào $5$ ô được đánh dấu và do đó có $5!$ cách.
Trong trường hợp này, số cách đóng gói cũng là $4! \cdot 5!$.

- **TH3:** *Ba lô hàng đầu tiên được đặt vào cả những ô được đánh dấu và những ô không được đánh dấu.*
Thế thì có hai khả năng để đặt ba lô hàng này vào $3$ ô (chứa chữ `o`) trong các hình trên và ảnh của chúng qua các phép quay góc $90^\circ, 180^\circ, 270^\circ$.
Ở cả hai khả năng thì các ô chưa đóng gói đều chung cạnh với ít nhất một ô đã được đóng gói nên ba lô hàng đầu tiên sẽ có $3!$ cách đóng gói và sáu lô hàng còn lại được xếp vào $6$ ô còn lại nên có $6!$ cách đóng gói. Mỗi khả năng lại có $4$ hoán vị là các ảnh của các hình vuông nói trên qua các phép quay góc $90^\circ, 180^\circ, 270^\circ$ nên số cách đóng gói trong trường hợp này là $2 \cdot 4 \cdot 3! \cdot 6!$.

Vậy, số cách đóng gói thoả mãn bài toán là:
$$5! \cdot 4! + 4! \cdot 5! + 8 \cdot 3! \cdot 6! = 40320.$$

*Nhận xét.* Đây là bài toán đếm cơ bản, không quá khó nhưng chỉ có hai bạn (từ Hà Tĩnh và Quảng Bình) tham gia giải và cả hai đều cho lời giải đúng. — *Nguyễn Tiến Lâm*

### Bài T10/550
*Cho dãy số $(u_n)$ xác định bởi*
$$\begin{cases} u_1 = 13 \\ u_{n+1} = u_n + 6(n + 1), \quad \forall n = 1, 2, \dots \end{cases}$$
*Chứng minh rằng không có số hạng nào của dãy số là lập phương của một số nguyên.*

**Lời giải.** *(Dựa theo lời giải của bạn Phan Như Minh Châu, Hà Tĩnh)* Ta có:
$$\begin{aligned}
u_n &= u_{n-1} + 6n \\
u_{n-1} &= u_{n-2} + 6(n - 1) \\
&\ \ \vdots \\
u_3 &= u_2 + 6 \cdot 3 \\
u_2 &= u_1 + 6 \cdot 2.
\end{aligned}$$
Cộng vế theo vế ta thu được:
$$u_n = u_1 + 6 \cdot \frac{(n + 2)(n - 1)}{2} = 13 + 3(n^2 + n - 2) = 3n^2 + 3n + 7.$$

*Nhận xét.* Với mọi số nguyên $a$, $a^3$ đồng dư với hoặc $0$ hoặc $\pm 1$ theo modulo $9$. Thật vậy:
- Với $a \equiv 0 \pmod 3 \Rightarrow a^3 \equiv 0 \pmod 9$.
- Với $a \equiv \pm 1 \pmod 3$ thì $a = 3k \pm 1$, suy ra: $a^3 = (3k \pm 1)^3 = 27k^3 \pm 27k^2 + 9k \pm 1 \equiv \pm 1 \pmod 9$. Nhận xét được chứng minh.

Nếu $n \equiv 0 \pmod 3$ hoặc $n \equiv -1 \pmod 3$ thì $u_n = 3n^2 + 3n + 7 = 3n(n + 1) + 7 \equiv 7 \pmod 9$.

Nếu $n \equiv 1 \pmod 3$ thì $n = 3k + 1$, suy ra: $u_n = 3(3k + 1)(3k + 2) + 7 = 27k^2 + 27k + 13 \equiv 4 \pmod 9$.

Từ nhận xét trên suy ra không có số hạng nào của dãy số là lập phương của một số nguyên.

*Nhận xét.* Bài này được các bạn tham gia giải với nhiều cách khác nhau; các bạn từ Bình Định, Quảng Bình, Sóc Trăng, Phú Thọ, Thừa Thiên Huế có lời giải tốt. — *Đặng Hùng Thắng*

### Bài T11/550
*Tìm các hàm $f : [0; 1] \to \mathbb{R}$ liên tục trên $[0; 1]$ và thỏa mãn: $f(x) \ge 2xf(x^2) \ (1)$.*

**Lời giải.** *(Theo ý của đa số các bạn)* Giả sử $f(x)$ thỏa mãn điều kiện $(1)$. Từ $(1)$ ta có: $f(0) \ge 0$ và $xf(x) \ge 2x^2 f(x^2), \forall x \in [0, 1]$ hay
$$g(x) \ge 2g(x^2), \ \forall x \in [0, 1] \Leftrightarrow g(x) \le \frac{1}{2}g\left(x^{\frac{1}{2}}\right), \ \forall x \in [0, 1] \quad (2)$$
trong đó $g(x) = xf(x)$ là hàm liên tục trên $[0, 1]$ và $g(1) \le 0$.

Từ $(2)$ suy ra (bằng phương pháp quy nạp):
$$g(x) \le \frac{1}{2}g\left(x^{\frac{1}{2}}\right) \le \frac{1}{2^2}g\left(x^{\frac{1}{2^2}}\right) \le \dots \le \frac{1}{2^n}g\left(x^{\frac{1}{2^n}}\right), \quad \forall n \in \mathbb{N}.$$
Sử dụng tính liên tục của hàm số $g(x)$, chuyển qua giới hạn, ta thu được:
$$g(x) \le \lim_{n \to \infty}\left[\frac{1}{2^n}g\left(x^{\frac{1}{2^n}}\right)\right] = 0 \Leftrightarrow g(x) \le 0 \Leftrightarrow f(x) \le 0, \quad \forall x \in [0, 1]. \quad (3)$$

Xét $x \in \left[\dfrac{1}{2}, 1\right)$, ta có $f(x) \ge 2xf(x^2) \ge f(x^2)$ nên suy ra: $f(x) \ge f(x^2) \ge f(x^{2^2}) \ge \dots \ge f(x^{2^n}), \forall n \in \mathbb{N}$. Chuyển qua giới hạn, ta thu được:
$$f(x) \ge \lim_{n \to \infty} f(x^{2^n}) = f(0) \ge 0, \quad \forall x \in \left[\frac{1}{2}, 1\right).$$
Kết hợp với $(3)$ ta thu được: $f(x) = 0$ với mọi $x \in \left[\dfrac{1}{2}, 1\right)$.

Xét $x \in \left(0, \dfrac{1}{2}\right)$, ta có:
$$f(x) \ge 2xf(x^2) \ge 2x \times 2x^2 f(x^{2^2}) = 2^2 x^{2^2 - 1} f(x^{2^2}) \ge 2^2 x^{2^2 - 1} \times 2x^{2^2} f(x^{2^3}) = 2^3 x^{2^3 - 1} f(x^{2^3}) \ge \dots$$
Bằng phương pháp quy nạp, ta thu được: $f(x) \ge 2^n x^{2^n - 1} f(x^{2^n}), \forall n \in \mathbb{N}$. Chuyển qua giới hạn, ta thu được:
$$f(x) \ge \lim_{n \to \infty}\left[(2x)^n x^{2^n - n - 1} f(x^{2^n})\right] = 0, \quad \forall x \in \left(0, \frac{1}{2}\right).$$
Kết hợp với $(3)$ ta thu được $f(x) = 0$ với mọi $x \in \left(0, \dfrac{1}{2}\right)$. Vậy nên $f(x) = 0$ với mọi $x \in (0, 1)$.

Do $f(x)$ liên tục trên $[0, 1]$ nên suy ra $f(x) = 0$ với mọi $x \in [0, 1]$.

*Kết luận:* Bất phương trình hàm đã cho có nghiệm duy nhất là hàm $f(x) \equiv 0$.

*Nhận xét.* Đây là dạng toán về bất phương trình hàm trong lớp hàm một biến liên tục cần đến sự vận dụng định lý kẹp trong giới hạn dãy số nên có ít bạn tham gia giải; các bạn từ Bình Định, Vĩnh Long, Quảng Bình, Vĩnh Phúc đã nhận được kết quả đúng. — *Nguyễn Văn Mậu*

### Bài T12/550
*Cho tam giác nhọn $ABC$ không cân, nội tiếp đường tròn $(O)$, các tiếp tuyến với $(O)$ tại $B, C$ cắt nhau ở $X$, các đường cao $BE, CF$ của tam giác $ABC$ cắt nhau tại $H$, $EF$ cắt $XB, XC$ lần lượt tại $Z, Y$. Gọi $M$ là trung điểm của $BC$. Chứng minh $HM$ chia đôi cung $\widehat{YXZ}$.*

**Lời giải.** *(Theo bạn Nguyễn Tấn Nguyên Chương, Phú Yên)* Ta cần có ba bổ đề.

- **Bổ đề 1.** *Nếu $AD, BE, CF$ là các đường cao của tam giác $ABC$ thì trung điểm của $BC$ cũng là trung điểm của cung $\widehat{EDF}$ của đường tròn $(DEF)$.*
- **Bổ đề 2.** *Nếu các đường cao $AD, BE, CF$ của tam giác nhọn $ABC$ đồng quy tại $H$ thì $H$ là tâm đường tròn nội tiếp tam giác $DEF$.*
- **Bổ đề 3.** *Nếu các tam giác $ABC, A'B'C'$ có các cạnh tương ứng hoặc song song hoặc bằng nhau thì chúng hoặc là ảnh của nhau qua một phép vị tự hoặc là ảnh của nhau qua một phép tịnh tiến.*

Phép chứng minh các bổ đề trên rất đơn giản, không trình bày ở đây.

*Trở lại giải bài toán trên.* Gọi $D$ là giao điểm của $BC$ và $AH$; $T$ là trung điểm cung $\widehat{YXZ}$; $S$ là giao điểm của $XD$ và $YZ$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/554/figures/fig-06-t12.svg' | relative_url }}" alt="Hình vẽ Bài T12/550 — Tam giác ABC nội tiếp (O) và đường tròn ngoại tiếp tam giác XYZ">
  <figcaption>Hình vẽ Bài T12/550</figcaption>
</figure>

Theo bổ đề 1, $M$ là trung điểm của cung $\widehat{EDF} \ (1)$. Theo bổ đề 2, $H$ là tâm đường tròn nội tiếp tam giác $DEF \ (2)$. Dễ thấy:
$$CY = EY; \quad CM = EM; \quad BZ = FZ; \quad BM = FM.$$
Do đó $M$ là tâm đường tròn nội tiếp tam giác $XYZ \ (3)$. Dễ thấy $DE \parallel XY; DF \parallel XZ; FE \equiv ZY$.

Từ đó, chú ý rằng các tam giác $DEF, XYZ$ không bằng nhau, theo bổ đề 3, suy ra các tam giác $DEF, XYZ$ là ảnh của nhau qua một phép vị tự và đương nhiên $S$ là tâm của phép vị tự đó $(4)$.

Từ $(1)$ và $(4)$ suy ra $S, M, T$ thẳng hàng. Từ $(2), (3)$ và $(4)$ suy ra $S, H, M$ thẳng hàng. Vậy $H, M, T$ thẳng hàng (đpcm).

*Nhận xét.* 1) Bài toán này không khó, nhiều bạn tham gia giải, tuy nhiên chỉ có bạn Nguyễn Tấn Nguyên Chương là có lời giải ngắn gọn như trên. 2) Dễ thấy đường tròn $(O)$ chính là đường tròn Mixtilinear đối diện đỉnh $X$ của tam giác $XYZ$. 3) Nhiều bạn từ Phú Thọ, Hà Nội, Thanh Hóa, Nghệ An, Hà Tĩnh, Quảng Bình, Thừa Thiên Huế, Đà Nẵng đã giải đúng. — *Nguyễn Minh Hà*

### Bài L1/550
*Một con lắc lò xo đặt trên mặt bàn nằm ngang. Kéo quả cầu dọc theo trục lò xo đến vị trí $B$ rồi thả nhẹ cho con lắc dao động. Nếu không có ma sát thì tốc độ của quả cầu khi về tới vị trí $O$ (vị trí lò xo không biến dạng) là $2{,}5\text{ m/s}$. Trong thực tế, do có ma sát nên tốc độ của quả cầu khi về tới $O$ lần đầu tiên là $2{,}4\text{ m/s}$. Lấy $g = 10\text{ m/s}^2$; $BO = 10\text{ cm}$. Hệ số ma sát giữa quả cầu và mặt bàn là bao nhiêu?*

**Lời giải.** Áp dụng định lí động năng cho chuyển động từ $B$ về $O$:
$$\frac{1}{2}mv_0^2 - \frac{1}{2}mv_B^2 = A_{\text{đh}} = \frac{1}{2}k \cdot BO^2. \quad (1)$$
Khi có ma sát:
$$\frac{1}{2}mv_0'^2 - \frac{1}{2}mv_B^2 = A_{\text{đh}} + A_{\text{ms}} = \frac{1}{2}k \cdot BO^2 - \mu mg \cdot BO. \quad (2)$$
Từ $(1)$ và $(2)$ có: $(v_0^2 - v_0'^2) = 2\mu g \cdot BO$. Suy ra:
$$\mu = \frac{v_0^2 - v_0'^2}{2g \cdot BO} = 0{,}245.$$

*Nhận xét.* Chúc mừng bạn học sinh từ Đồng Tháp đã có lời giải đúng. — *Nguyễn Xuân Quang*

### Bài L2/550
*Đoạn mạch điện $AB$ gồm hai đoạn mạch $AM$ và $MB$ nối tiếp nhau. Trên đoạn $AM$ chứa biến trở và cuộn cảm thuần, trên đoạn $MB$ chỉ chứa tụ điện. Đặt vào hai đầu $A, B$ một điện áp xoay chiều $u_{AB} = U\sqrt{2}\cos\left(100\pi t - \dfrac{\pi}{3}\right)\text{ (V)}$ và điều chỉnh biến trở sao cho công suất tiêu thụ trên đoạn mạch $AB$ đạt cực đại $P_{\max} = 45\text{ W}$. Biết rằng khi đó điện áp trên đoạn mạch $AM$ có biểu thức là $u_{AM} = 120\sqrt{2}\cos\left(100\pi t + \dfrac{\pi}{4}\right)\text{ (V)}$. Điện dung của tụ có giá trị là bao nhiêu?*

**Lời giải.** Sơ đồ mạch điện được mô tả như hình a. Ta có giản đồ vector như hình b.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/554/figures/fig-06-l2.svg' | relative_url }}" alt="Sơ đồ mạch điện (hình a) và giản đồ vector (hình b) của Bài L2/550">
  <figcaption>Sơ đồ mạch điện (a) và giản đồ vector (b) — Bài L2/550</figcaption>
</figure>

Khi công suất tiêu thụ trên $AB$ cực đại thì:
$$R = |Z_L - Z_C|, \quad \widehat{NAB} = 45^\circ.$$
Theo đề bài $\widehat{MAB} = 105^\circ$. Suy ra $\widehat{MAN} = 60^\circ$.
$$U_R = U_{AM}\cos\widehat{MAN} = 120\cos 60^\circ = 60\text{ V}; \quad R = \frac{U_R^2}{P_{\max}} = 80\ \Omega.$$
$$U_L = U_{AM}\sin\widehat{MAN} = 120\sin 60^\circ = 60\sqrt{3}\text{ V}.$$
$$U_C = U_L + U_R = 60(\sqrt{3} + 1)\text{ V}.$$
$$\frac{Z_C}{R} = \frac{U_C}{U_R} = \sqrt{3} + 1.$$
Suy ra: $Z_C = 218{,}6\ \Omega$ và $C = 15\ \mu\text{F}$.

*Nhận xét.* Chúc mừng hai bạn học sinh từ Đồng Tháp và Cần Thơ đã có lời giải đúng. — *Đinh Thị Thái Quỳnh*
