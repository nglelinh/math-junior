---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 343)"
slug: "10-giai-bai-ky-truoc-343"
section: "Giải bài kì trước"
author: "Tòa soạn THTT"
issue: 347
month: "05"
year: 2006
magazine_pages: "18–26"
pages: "18–26"
lang: vi
permalink: /thtt/347/10-giai-bai-ky-truoc-343/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/347/photos/banner-giai-bai-ky-truoc.webp' | relative_url }}" alt="Chuyên mục Giải bài kì trước">
</figure>

## Bài T1/343 (Lớp 6)
*Tìm $x$ và $y$, biết rằng $|x - 2005| + |x - 2006| + |y - 2007| + |x - 2008| = 3$.*

**Lời giải.** Chú ý rằng $|A| = |-A| \ge A$ với mọi $A$. Do đó:

$$|x - 2005| + |x - 2008| = |x - 2005| + |2008 - x| \ge (x - 2005) + (2008 - x) = 3.$$

Kết hợp giả thiết suy ra $|x - 2006| + |y - 2007| \le 0$, điều này chỉ xảy ra khi $x = 2006$ và $y = 2007$. Thử lại thấy thỏa mãn.

*Nhận xét (Việt Hải):* Lời giải trên không cần chia khoảng hay dùng $|a| + |b| \ge |a + b|$. Nhiều học sinh lớp 6 ở Phú Thọ, Vĩnh Phúc, Nghệ An, Quảng Trị, Đăk Lăk có lời giải đúng và gọn.

## Bài T2/343 (Lớp 7)
*Cho tam giác $ABC$ với $\widehat{BAC} = 55^\circ, \widehat{ABC} = 115^\circ$. Trên tia phân giác góc $ACB$ lấy điểm $M$ sao cho $\widehat{MAC} = 25^\circ$. Tính số đo góc $BMC$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/347/figures/giai-t2-343.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T2/343">
  <figcaption>Hình vẽ Bài T2/343</figcaption>
</figure>

**Lời giải.** Ta có $\widehat{C} = 180^\circ - (55^\circ + 115^\circ) = 10^\circ$. Kẻ $DE \perp AM$ ($D \in AB, E \in AC$). Vì $\widehat{DAM} = \widehat{DMA} = 30^\circ$ nên $\triangle DAM$ cân tại $D$, suy ra $\widehat{ADM} = 120^\circ$ và $DE$ là phân giác góc $ADM$, nên $\widehat{EDM} = \widehat{BDM} = 60^\circ$. Do đó $\triangle EDC = \triangle BDC$ (g.c.g), suy ra $EC = BC$.

Xét $\triangle BMC$ và $\triangle EMC$ có $BC = EC$, $\widehat{MCB} = \widehat{MCE} = 5^\circ$, cạnh $MC$ chung nên $\triangle BMC = \triangle EMC$ (c.g.c). Vậy:

$$\widehat{BMC} = \widehat{EMC} = 180^\circ - \widehat{DME} = 180^\circ - \widehat{DAE} = 180^\circ - 55^\circ = 125^\circ.$$

*Nhận xét (Nguyễn Xuân Bình):* Nhiều bạn lấy điểm $K$ trên tia $CB$ sao cho $CK = CA$ rồi chứng minh $\triangle AMK$ đều cũng thu được kết quả tương tự.

## Bài T3/343
*Tìm các số tự nhiên $x, y, z$ thỏa mãn: (i) $x^3 + y^3 = 2z^3$; (ii) $x + y + z$ là số nguyên tố.*

**Lời giải.** Dùng hằng đẳng thức $(a + b)^3 = a^3 + b^3 + 3ab(a + b)$:

$$\begin{aligned}
(x + y + z)^3 &= (x + y)^3 + z^3 + 3z(x + y)(x + y + z) \\
&= x^3 + y^3 + z^3 + 3xy(x + y) + 3z(x + y)(x + y + z) \\
&= 3z^3 + 3(x + y)(y + z)(z + x) \;\vdots\; 3.
\end{aligned}$$

Suy ra $(x + y + z) \;\vdots\; 3$. Vì $x + y + z$ là số nguyên tố nên $x + y + z = 3$.

Do vai trò $x, y$ như nhau, giả sử $x \le y$; từ (i) suy ra $x \le z \le y$, nên $3 = x + y + z \ge 3x \Rightarrow x \in \{0, 1\}$.
1. Nếu $x = 0$: $y + z = 3$ và $z \le y$ cho $(z, y) \in \{(0, 3), (1, 2)\}$, đều không thỏa mãn (i).
2. Nếu $x = 1$: $y + z = 2$ và $1 \le z \le y$ cho $y = z = 1$, thỏa mãn bài toán.

Vậy nghiệm duy nhất là $x = y = z = 1$.

*Nhận xét (Nguyễn Anh Dũng):* Gần 600 bạn tham gia giải bài này; cũng có thể dùng $n^3 - n \;\vdots\; 3$ để suy ra $x + y + z \;\vdots\; 3$.

## Bài T4/343
*Giải phương trình $\sqrt[3]{x + 86} - \sqrt[3]{x - 5} = 1$. $(1)$*

**Lời giải.** Lập phương hai vế của $(1)$:

$$\begin{aligned}
(1) &\iff x + 86 - (x - 5) - 3\sqrt[3]{(x + 86)(x - 5)}\bigl(\sqrt[3]{x + 86} - \sqrt[3]{x - 5}\bigr) = 1 \\
&\iff 91 - 3\sqrt[3]{(x + 86)(x - 5)} = 1 \iff (x + 86)(x - 5) = 27000 \\
&\iff x^2 + 81x - 27430 = 0 \iff (x - 130)(x + 211) = 0 \iff x = 130 \text{ hoặc } x = -211.
\end{aligned}$$

Thử lại thấy cả hai giá trị đều thỏa mãn. Vậy nghiệm là $x = 130$ và $x = -211$.

*Nhận xét (Trần Hữu Nam):* Hầu hết các bạn giải đúng và một số bạn tổng quát hóa với phương trình $\sqrt[3]{x + a} - \sqrt[3]{x + b} = c$.

## Bài T5/343
*Tìm giá trị nhỏ nhất của $A = \dfrac{a^4}{(b - 1)^3} + \dfrac{b^4}{(a - 1)^3}$ với $a, b > 1$ và $a + b \le 4$.*

**Lời giải.** Áp dụng bất đẳng thức Cauchy cho hai số dương:

$$A \ge \frac{2a^2 b^2}{(a - 1)(b - 1)\sqrt{(a - 1)(b - 1)}}. \qquad (1)$$

Ta lại có $0 < 1\cdot(b - 1) \le \dfrac{b^2}{4}$ $(2)$, $0 < 1\cdot(a - 1) \le \dfrac{a^2}{4}$ $(3)$, và $4 \ge a + b \ge 2\sqrt{ab} \Rightarrow ab \le 4$ $(4)$.

Từ $(1), (2), (3), (4)$ suy ra:

$$A \ge \frac{2a^2 b^2 \cdot 4^3}{a^3 b^3} = \frac{128}{ab} \ge \frac{128}{4} = 32.$$

Đẳng thức xảy ra khi và chỉ khi $a = b = 2$. Vậy $\min A = 32$.

*Nhận xét (Phạm Thị Bạch Ngọc):* Bạn Nguyễn Quốc Trường (8A, THCS Nam Hưng, Thái Bình) còn nêu bài toán tổng quát cho $n$ biến $x_1, \dots, x_n > 1$ với $\sum x_i \le 2n$ và $m \le 2k$: giá trị nhỏ nhất của $\sum \dfrac{x_i^m}{(x_{i+1} - 1)^k}$ là $n\cdot 2^m$ đạt tại $x_1 = \dots = x_n = 2$.

## Bài T6/343
*Cho tam giác $ABC$ có $BC = a$, $AB = AC = b$ ($a > b$). Đường phân giác $BD$ có độ dài bằng cạnh bên. Chứng minh rằng $\left(1 + \dfrac{a}{b}\right)\left(\dfrac{a}{b} - \dfrac{b}{a}\right) = 1$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/347/figures/giai-t6-343.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T6/343">
  <figcaption>Hình vẽ Bài T6/343</figcaption>
</figure>

**Lời giải** *(theo bạn Bùi Văn Hoàng, 7B, THCS Bạch Liêu, Yên Thành, Nghệ An).*  
Theo tính chất đường phân giác ta có $CD = \dfrac{ab}{a + b}$ $(1)$.

Lấy $E \in BC$ sao cho $BE = b$. Hai tam giác $BAD, BED$ cùng cân tại $B$ và bằng nhau, nên $\widehat{D_1} = 180^\circ - \widehat{D_2} - \widehat{D_3} = 180^\circ - \widehat{D_2} - \widehat{E_1} = \widehat{B_1}$. Suy ra $\triangle CED \sim \triangle CDB$, kéo theo:

$$\frac{CE}{CD} = \frac{CD}{CB} \implies CE \cdot CB = CD^2. \qquad (2)$$

Từ $(1)$ và $(2)$ với $CE = a - b$ ta được:

$$(a - b)a = \left(\frac{ab}{a + b}\right)^2 \implies \frac{a + b}{b}\cdot\frac{a^2 - b^2}{ab} = 1 \implies \left(1 + \frac{a}{b}\right)\left(\frac{a}{b} - \frac{b}{a}\right) = 1.$$

*Nhận xét (Nguyễn Minh Hà):* Rất nhiều bạn giải đúng, tuy nhiên một số bạn dùng lượng giác khá dài.

## Bài T7/343
*Cho tam giác $ABC$ có các đường phân giác trong $AA_1, BB_1, CC_1$ thỏa mãn $\widehat{A_1 B_1 C_1} = 90^\circ$. Tính số đo góc $ABC$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/347/figures/giai-t7-343.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T7/343">
  <figcaption>Hình vẽ Bài T7/343</figcaption>
</figure>

**Lời giải.** Qua $B$ kẻ đường thẳng song song với $AC$, cắt các tia $B_1C_1$ và $B_1A_1$ lần lượt tại $C_2$ và $A_2$. Theo định lí Thales và tính chất đường phân giác:

$$\frac{BC_2}{AB_1} = \frac{BC_1}{AC_1} = \frac{CB}{CA} \quad (1), \qquad \frac{BA_2}{CB_1} = \frac{BA_1}{CA_1} = \frac{AB}{AC} \quad (2).$$

Chia vế theo vế $(1)$ cho $(2)$ và dùng $\dfrac{CB_1}{AB_1} = \dfrac{CB}{BA}$ ta được $\dfrac{BC_2}{BA_2} = 1$, hay $BA_2 = BC_2$ $(3)$.

Vì $\triangle C_2 B_1 A_2$ vuông tại $B_1$ nên từ $(3)$ suy ra $BB_1 = BC_2 = BA_2$, kéo theo $\widehat{BB_1 C_2} = \widehat{BC_2 B_1} = \widehat{C_2 B_1 A}$, tức $B_1 C_2$ là phân giác góc $AB_1 B$, còn $C_1$ là tâm đường tròn bàng tiếp $\triangle BB_1 C$. Do đó $BA$ là phân giác ngoài tại $B$ của $\triangle BB_1 C$, suy ra:

$$\widehat{xBA} = \widehat{ABB_1} = \widehat{B_1 BC} = \frac{180^\circ}{3} = 60^\circ \implies \widehat{ABC} = 120^\circ.$$

*Nhận xét (Vũ Kim Thủy):* Nhiều bạn ở Hưng Yên, Phú Thọ, Hà Nội, Thanh Hóa, Nghệ An, Hà Tĩnh, Đăk Lăk có lời giải tốt.

## Bài T8/343
*Với mỗi số dương $x$, kí hiệu $a(x)$ là số các số nguyên tố không lớn hơn $x$; với mỗi số nguyên dương $m$, kí hiệu $b(m)$ là số các ước nguyên tố của $m$. Chứng minh với mọi số nguyên dương $n$:*

$$a(n) + a\!\left(\frac{n}{2}\right) + \dots + a\!\left(\frac{n}{n}\right) = b(1) + b(2) + \dots + b(n).$$

**Lời giải** *(theo bạn Trịnh Văn Vương, 11T, THPT Lam Sơn, Thanh Hóa).*  
Chứng minh bằng quy nạp theo $n$. Với $n = 1$, $a(1) = b(1) = 0$ (đúng). Giả sử đẳng thức đúng tới $n$: $\displaystyle\sum_{i=1}^n a\!\left(\frac{n}{i}\right) = \sum_{i=1}^n b(i)$ $(1)$.

Gọi $p_1 < p_2 < \dots < p_m$ là tất cả các ước nguyên tố của $n + 1$, khi đó $b(n + 1) = m$. Đặt $X = \{1, 2, \dots, n + 1\}$ và $A = \left\{q_1, \dots, q_m \mid q_k = \dfrac{n+1}{p_k}\right\}$. Vì $\dfrac{n}{i} \le \dfrac{n + 1}{i} \le \dfrac{n}{i} + 1$ với mọi $i \in X$, nên $a\!\left(\dfrac{n + 1}{i}\right) = a\!\left(\dfrac{n}{i}\right) + 1$ nếu $\dfrac{n + 1}{i}$ là số nguyên tố (tức $i \in A$), và bằng $a\!\left(\dfrac{n}{i}\right)$ nếu $i \notin A$.

Do đó (lưu ý $a(1) = 0$):

$$\sum_{i=1}^{n+1} a\!\left(\frac{n+1}{i}\right) = \sum_{i=1}^n a\!\left(\frac{n}{i}\right) + m = \sum_{i=1}^n b(i) + b(n + 1) = \sum_{i=1}^{n+1} b(i).$$

Theo nguyên lí quy nạp, đẳng thức đúng với mọi $n \ge 1$.

*Nhận xét (Đặng Hùng Thắng):* Đa số các bạn chứng minh bằng quy nạp; một số bạn đếm trực tiếp theo từng số nguyên tố $p \le n$.

## Bài T9/343
*Giải phương trình $\sqrt[3]{x^2} - 2\sqrt[3]{x} - (x - 4)\sqrt{x - 7} - 3x + 28 = 0$. $(1)$*

**Lời giải.** Điều kiện $x \ge 7$. Biến đổi vế trái:

$$\begin{aligned}
\text{VT} &= \sqrt[3]{x}(\sqrt[3]{x} - 2) - (x - 4)(\sqrt{x - 7} - 1) - (4x - 32) \\
&= (x - 8)\left(\frac{\sqrt[3]{x}}{\sqrt[3]{x^2} + 2\sqrt[3]{x} + 4} - \frac{x - 4}{\sqrt{x - 7} + 1} - 4\right) = (x - 8)\cdot A.
\end{aligned}$$

Vì $x \ge 7$ nên $A < 1 - 0 - 4 = -3 < 0$. Do đó $(x - 8)A = 0 \iff x = 8$. Vậy $x = 8$ là nghiệm duy nhất.

*Nhận xét (Nguyễn Minh Đức):* Gần 150 bạn gửi lời giải; một số bạn dùng đạo hàm chứng minh hàm đơn điệu cũng cho kết quả $x = 8$.

## Bài T10/343
*Không dùng máy tính, tìm giá trị đúng của góc nhọn $x$ thỏa mãn $\cos x = \dfrac{1}{\sqrt{1 + (\sqrt{6} + \sqrt{2} - \sqrt{3} - 2)^2}}$.*

**Lời giải** *(theo đa số các bạn).*  
Ta có:

$$\cos^2 x = \frac{1}{1 + [(\sqrt{3} - \sqrt{2})(\sqrt{2} - 1)]^2} = \frac{2\sqrt{6} + 2\sqrt{2} + 8}{16} = \frac{\sqrt{6} + \sqrt{2} + 4}{8}.$$

Suy ra:

$$\cos 2x = 2\cos^2 x - 1 = \frac{\sqrt{6} + \sqrt{2}}{4} = \cos\frac{\pi}{6}\cos\frac{\pi}{4} + \sin\frac{\pi}{6}\sin\frac{\pi}{4} = \cos\frac{\pi}{12}.$$

Do $x$ là góc nhọn nên $x = \dfrac{\pi}{24}$.

**Cách khác.** Từ giả thiết có $\tan x = \sqrt{\dfrac{1}{\cos^2 x} - 1} = (\sqrt{3} - \sqrt{2})(\sqrt{2} - 1)$, nên $\dfrac{1}{\tan x} = (\sqrt{3} + \sqrt{2})(\sqrt{2} + 1) = \sqrt{6} + \sqrt{2} + \sqrt{3} + 2$. Suy ra:

$$\tan 2x = \frac{2}{\frac{1}{\tan x} - \tan x} = \frac{2}{2(\sqrt{3} + 2)} = \frac{\sqrt{3} - 1}{\sqrt{3} + 1} = \tan\left(\frac{\pi}{3} - \frac{\pi}{4}\right) = \tan\frac{\pi}{12} \implies x = \frac{\pi}{24}.$$

*(Nguyễn Văn Mậu)*

## Bài T11/343
*Cho tam giác $ABC$ thỏa mãn $a^2 = 4S\cot A$ (với $BC = a$, $S$ là diện tích $\triangle ABC$). Gọi $O, G$ lần lượt là tâm ngoại tiếp và trọng tâm $\triangle ABC$. Tính góc giữa $AG$ và $OG$.*

**Lời giải.** Xét $\triangle ABC$ không đều, đặt $AC = b, AB = c$. Vì $2S = bc\sin A$, từ $a^2 = 4S\cot A$ suy ra $a^2 = 2bc\cos A$. Kết hợp định lí cosin $a^2 = b^2 + c^2 - 2bc\cos A$ ta được $b^2 + c^2 = 2a^2$ $(1)$.

Từ $3\overrightarrow{OG} = \overrightarrow{OA} + \overrightarrow{OB} + \overrightarrow{OC}$ suy ra $OG^2 = R^2 - \dfrac{a^2 + b^2 + c^2}{9}$. Gọi $M$ là trung điểm $BC$, ta có $AG^2 = \dfrac{4}{9}AM^2 = \dfrac{2b^2 + 2c^2 - a^2}{9}$. Do đó:

$$AG^2 + OG^2 = R^2 + \frac{b^2 + c^2 - 2a^2}{9} = R^2 = OA^2.$$

Suy ra $AG \perp OG$, tức góc giữa hai đường thẳng $AG$ và $OG$ bằng $90^\circ$.

*Nhận xét (Hồ Quang Vinh):* Nhiều bạn dùng hệ thức Leibniz để tính $OG^2$ và mở rộng cho tâm nội tiếp $I$: $\widehat{AIO} \le 90^\circ \iff 2a < b + c$.

## Bài T12/343
*Cho tứ diện trực tâm $ABCD$ có mặt cầu ngoại tiếp $(O, R)$ và bán kính mặt cầu nội tiếp $r$. Gọi $R_A, R_B, R_C, R_D$ là bán kính mặt cầu ngoại tiếp các tứ diện $OBCD, OACD, OABD, OABC$. Chứng minh:*  
a) $\dfrac{1}{R_A^2} + \dfrac{1}{R_B^2} + \dfrac{1}{R_C^2} + \dfrac{1}{R_D^2} \ge \dfrac{16}{9R^2}$ (i);  
b) $\dfrac{R_A}{\sqrt{3R^2 + 4R_A^2}} + \dfrac{R_B}{\sqrt{3R^2 + 4R_B^2}} + \dfrac{R_C}{\sqrt{3R^2 + 4R_C^2}} + \dfrac{R_D}{\sqrt{3R^2 + 4R_D^2}} \le \dfrac{\sqrt{3}}{3}\cdot\dfrac{R}{r}$ (ii).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/347/figures/giai-t12-343.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T12/343 — Tứ diện trực tâm ABCD">
  <figcaption>Hình vẽ Bài T12/343</figcaption>
</figure>

**Lời giải.** Đặt các cặp cạnh đối $BC = a, DA = a'$; $CA = b, DB = b'$; $AB = c, DC = c'$; các đường cao $h_1, h_2, h_3, h_4$; trực tâm $H$, trọng tâm $G$, thể tích $V$; tâm, bán kính ngoại tiếp và diện tích mặt $BCD$ là $O'_1, R_1, S_1$.

a) Do $ABCD$ là tứ diện trực tâm nên chân đường cao $H_1$ là trực tâm $\triangle BCD$ và:

$$a^2 + a'^2 = b^2 + b'^2 = c^2 + c'^2. \qquad (1)$$

Từ $\overrightarrow{O'_1 H_1} = \overrightarrow{O'_1 B} + \overrightarrow{O'_1 C} + \overrightarrow{O'_1 D}$ suy ra $H_1B^2 + H_1C^2 + H_1D^2 = 12R_1^2 - (a^2 + b'^2 + c'^2)$. Kết hợp $h_1^2 = c^2 - H_1B^2 = b^2 - H_1C^2 = a'^2 - H_1D^2$ thu được:

$$h_1^2 = \frac{1}{3}(a^2 + b^2 + c^2 + a'^2 + b'^2 + c'^2 - 12R_1^2) \quad (2) \implies h_1^2 = a^2 + a'^2 - 4R_1^2 \quad (3).$$

Từ $3V = S_1 h_1$ và $(3)$ suy ra $\dfrac{a^2 b'^2 c'^2}{S_1^2} = 4(a^2 + a'^2) - 4h_1^2$ $(4)$.

Gọi $V_1$ là thể tích $OBCD$: $3V_1 = S_1 \cdot OO'_1 \implies 12^2 V_1^2 = 16S_1^2 R^2 - a^2 b'^2 c'^2$ $(5)$. Theo công thức Crelle, $R^4 S_1^2 = 36V_1^2 R_A^2$, kết hợp $(5)$ và $(4)$ được:

$$\frac{R^4}{R_A^2} = 4R^2 - (a^2 + a'^2) + h_1^2. \qquad (6)$$

Từ $\overrightarrow{GA} + \overrightarrow{GB} + \overrightarrow{GC} + \overrightarrow{GD} = \overrightarrow{0}$ có $a^2 + a'^2 = \dfrac{16}{3}(R^2 - OG^2)$ $(7)$. Với trọng tâm $G_1$ của $\triangle BCD$, $12R_1^2 = \dfrac{4}{3}(a^2 + b'^2 + c'^2 + 9O'_1G_1^2)$, suy ra:

$$h_1^2 \ge \frac{1}{3}(a'^2 + b^2 + c^2) - \frac{1}{9}(a^2 + b'^2 + c'^2). \qquad (8)$$

Từ $(6), (7), (8)$ thu được:

$$\frac{R^4}{R_A^2} \ge \frac{1}{3}(a'^2 + b^2 + c^2) - \frac{1}{9}(a^2 + b'^2 + c'^2) - \frac{4}{3}R^2 + \frac{16}{3}OG^2. \qquad (9)$$

Cộng $(9)$ với ba BĐT tương tự cho $R_B, R_C, R_D$ và dùng $(1), (7)$ ta thu được (i).

b) Từ $(6)$ và $(7)$ suy ra $\dfrac{R^4}{R_A^2} = h_1^2 - \dfrac{4}{3}R^2 + \dfrac{16}{3}OG^2$, nên:

$$h_1^2 = \frac{R^2(3R^2 + 4R_A^2)}{3R_A^2} - \frac{16}{3}OG^2 \le \frac{R^2(3R^2 + 4R_A^2)}{3R_A^2} \implies \frac{R_A}{\sqrt{3R^2 + 4R_A^2}} \le \frac{\sqrt{3}}{3}\cdot\frac{R}{h_1}. \qquad (10)$$

Cộng bốn BĐT dạng $(10)$ và sử dụng $\dfrac{1}{h_1} + \dfrac{1}{h_2} + \dfrac{1}{h_3} + \dfrac{1}{h_4} = \dfrac{1}{r}$ thu được (ii). Đẳng thức xảy ra khi và chỉ khi $ABCD$ là tứ diện đều.

*Nhận xét (Nguyễn Đăng Phất):* Duy nhất bạn Nguyễn Tuấn Dũng (11A, THPT Phan Chu Trinh, Sông Cầu, Phú Yên) tham gia giải bài này và chứng minh đẹp phần (i), rất đáng biểu dương.

## Bài L1/343
*Một chất điểm chuyển động nhanh dần trên đường tròn bán kính $R$ (mặt phẳng ngang) sao cho gia tốc tiếp tuyến luôn bằng gia tốc pháp tuyến về độ lớn. Vận tốc ban đầu là $v_0$, sau thời gian $t$ đi được quãng đường $S$. Tìm: a) $v, a$ theo $S$; b) $v, a$ theo $t$; c) $S$ theo $t$.*

**Lời giải.**  
a) Từ $a_t = a_n \implies \dfrac{\mathrm{d}v}{\mathrm{d}t} = \dfrac{v^2}{R} = \dfrac{v\,\mathrm{d}v}{\mathrm{d}S}$ $(1)$, tích phân với điều kiện $S = 0, v = v_0$ ta được:

$$v = v_0 e^{\frac{S}{R}}, \qquad a = a_n\sqrt{2} = \frac{\sqrt{2}\,v_0^2}{R}e^{\frac{2S}{R}}.$$

b) Từ $(1)$ có $\dfrac{\mathrm{d}v}{v^2} = \dfrac{\mathrm{d}t}{R} \implies v = \dfrac{v_0 R}{R - v_0 t}$ $(3)$, suy ra $a = a_n\sqrt{2} = \dfrac{\sqrt{2}\,v_0^2 R}{(R - v_0 t)^2}$.

c) Từ $(2)$ và $(3)$ suy ra $S = R\ln\dfrac{v}{v_0} = R\ln\dfrac{R}{R - v_0 t}$ (với $t < \dfrac{R}{v_0}$). *(Mai Anh)*

## Bài L2/343
*Hai lò xo $L_1, L_2$ khi kéo bằng lực $F = 0{,}6\text{ N}$ giãn lần lượt $2\text{ cm}$ và $4\text{ cm}$, mắc qua ròng rọc động treo vật $m = 40\text{ g}$ (bỏ qua khối lượng lò xo, dây, ròng rọc và ma sát). Ban đầu hai lò xo không biến dạng, thả không vận tốc đầu. Cho $g = 10\text{ m/s}^2$. 1) Chứng tỏ vật dao động điều hòa; 2) Viết phương trình dao động.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/347/figures/giai-l2-343.svg' | relative_url }}" alt="Hình vẽ lời giải Bài L2/343 — Hệ hai lò xo và ròng rọc">
  <figcaption>Hình vẽ Bài L2/343</figcaption>
</figure>

**Lời giải.**  
1) Độ cứng các lò xo: $k_1 = \dfrac{0{,}6}{0{,}02} = 30\text{ (N/m)}$, $k_2 = \dfrac{0{,}6}{0{,}04} = 15\text{ (N/m)}$.

Chọn gốc tọa độ tại vị trí cân bằng, chiều dương hướng xuống. Khi cân bằng: $mg - T = 0$ $(1)$ với $T = 2T_1 = 2T_2 = 2k_1\Delta l_1 = 2k_2\Delta l_2$, suy ra $mg - k_1\Delta l_1 - k_2\Delta l_2 = 0$ $(2)$.

Khi vật có li độ $x$, hai lò xo giãn thêm $x_1, x_2$ thỏa mãn $x = \dfrac{x_1 + x_2}{2}$ và $k_1 x_1 = k_2 x_2$. Phương trình động lực học $mg - k_1(\Delta l_1 + x_1) - k_2(\Delta l_2 + x_2) = mx''$ kết hợp $(2)$ cho:

$$mx'' + k_1 x_1 + k_2 x_2 = 0 \iff x'' + \frac{4k_1 k_2}{m(k_1 + k_2)}x = 0 \iff x'' + \omega^2 x = 0,$$

với $\omega^2 = \dfrac{4k_1 k_2}{m(k_1 + k_2)}$. Vậy vật dao động điều hòa.

2) Ta tính được $\omega = \sqrt{\dfrac{4k_1 k_2}{m(k_1 + k_2)}} = 10\sqrt{10}\text{ (rad/s)}$. Tại $t = 0$, $x_0 = -\dfrac{\Delta l_1 + \Delta l_2}{2} = -1\text{ cm}$ và $v_0 = 0$. Với $x = A\sin(\omega t + \varphi)$ suy ra $A = 1\text{ cm}$, $\varphi = -\dfrac{\pi}{2}\text{ rad}$.

Vậy phương trình dao động của vật là:

$$x = \sin\!\left(10\sqrt{10}\,t - \frac{\pi}{2}\right)\text{ (cm)}.$$

*(Nguyễn Văn Thuận)*
