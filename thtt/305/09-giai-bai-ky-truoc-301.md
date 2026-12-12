---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 301)"
slug: "09-giai-bai-ky-truoc-301"
section: "Giải bài kì trước"
author: "Tòa soạn THTT"
issue: 305
month: "11"
year: 2002
magazine_pages: "14–21"
pages: "14–21"
lang: vi
permalink: /thtt/305/09-giai-bai-ky-truoc-301/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/305/photos/banner-giai-bai-ky-truoc.webp' | relative_url }}" alt="Chuyên mục Giải bài kì trước">
</figure>

## Bài T1/301

*Tìm tất cả các cặp số nguyên $(x, y)$ sao cho $x^2 + xy + y^2 + 14x + 14y + 2018$ chia hết cho $101$.*

**Lời giải** *(Theo bạn Phan Thành Việt, 7D, THCS Lương Thế Vinh, Tuy Hòa, Phú Yên)*.
Vì $(4, 101) = 1$, ta nhân biểu thức với $4$:
$$4(x^2 + xy + y^2 + 14x + 14y + 2018) \vdots 101$$
$$\iff (2x + y + 14)^2 + 3y^2 + 28y + 7876 - 202y - 5353 \vdots 101$$
$$\iff (2x + y + 14)^2 + 3(y - 29)^2 \vdots 101 \qquad (1).$$

Đặt $X = 2x + y + 14$ và $Y = y - 29$, thì $X^2 \equiv -3Y^2 \pmod{101}$. Nếu $(X, 101) = 1$ thì $(Y, 101) = 1$; theo định lí nhỏ Fermat:
$$1 \equiv X^{100} \equiv (-3Y^2)^{50} \equiv (-3)^{50} Y^{100} \equiv (-3)^{50} \equiv -1 \pmod{101},$$
mâu thuẫn! Do đó $X \equiv Y \equiv 0 \pmod{101}$, tức là:
$$\begin{cases} 2x + y + 14 \equiv 0 \pmod{101} \\ y - 29 \equiv 0 \pmod{101} \end{cases} \iff x \equiv y \equiv 29 \pmod{101}.$$

Vậy tất cả các cặp số nguyên cần tìm là $x = 29 + 101m$, $y = 29 + 101n$ với $m, n \in \mathbb{Z}$.

*Nhận xét (Nguyễn Huy Đoan):* Có 6 bạn giải đúng bài này (từ Vĩnh Phúc, Bắc Ninh, Nghệ An, Phú Yên, Quảng Ngãi, Đồng Tháp).

---

## Bài T2/301

*Giải phương trình $(x - 18)(x - 7)(x + 35)(x + 90) = 2001x^2$.*

**Lời giải** *(Đỗ Văn Tuyến, 9A3, THCS Trần Phú, Phú Xuyên, Hà Tây, và nhiều bạn khác)*.
Rõ ràng $x = 0$ không phải nghiệm. Nhóm thừa số và chia hai vế cho $x^2$:
$$(x^2 + 17x - 630)(x^2 + 83x - 630) = 2001x^2 \iff \left(x + 17 - \frac{630}{x}\right)\left(x + 83 - \frac{630}{x}\right) = 2001.$$

Đặt $y = x + 50 - \dfrac{630}{x}$, phương trình thành $(y - 33)(y + 33) = 2001 \iff y^2 = 3090 \iff y_{1,2} = \pm\sqrt{3090}$.

Giải $x + 50 - \dfrac{630}{x} = \pm\sqrt{3090}$, ta thu được $4$ nghiệm:
$$x_{1,2} = -25 + \frac{\sqrt{3090} \pm \sqrt{8110 - 100\sqrt{3090}}}{2}, \qquad x_{3,4} = -25 + \frac{-\sqrt{3090} \pm \sqrt{8110 + 100\sqrt{3090}}}{2}.$$

*Nhận xét (Vũ Đình Hòa):* Rất nhiều bạn gửi lời giải và đáp số đúng.

---

## Bài T3/301

*Tìm giá trị nhỏ nhất của biểu thức $\dfrac{2}{ab} + \dfrac{1}{a^2 + b^2} + \dfrac{a^4 + b^4}{2}$, trong đó $a, b > 0$ thỏa mãn $a + b = 1$.*

**Lời giải** *(Nguyễn Trung Kiên, 8A, THCS Giấy Phong Châu, Phù Ninh, Phú Thọ)*.
Xét bài toán tổng quát: tìm giá trị nhỏ nhất của $T = \dfrac{m}{ab} + \dfrac{n}{a^2 + b^2} + p(a^4 + b^4)$ với $a, b > 0$, $a + b = c$ và $c, m, n, p > 0$, $2m \ge n$.

- Áp dụng $\dfrac{1}{x} + \dfrac{1}{y} \ge \dfrac{4}{x + y}$ cho $x = 2ab, y = a^2 + b^2$:
  $$\frac{1}{2ab} + \frac{1}{a^2 + b^2} \ge \frac{4}{(a + b)^2} = \frac{4}{c^2} \qquad (1).$$
- Từ $(a + b)^2 \ge 4ab$ có $\dfrac{1}{4ab} \ge \dfrac{1}{c^2} \qquad (2)$.
- Ta cũng có $a^4 + b^4 \ge \dfrac{(a^2 + b^2)^2}{2} \ge \dfrac{1}{2}\left(\dfrac{(a + b)^2}{2}\right)^2 = \dfrac{c^4}{8} \qquad (3)$.

Từ $(1), (2), (3)$ suy ra:
$$T = \frac{2m - n}{2ab} + n\left(\frac{1}{2ab} + \frac{1}{a^2 + b^2}\right) + p(a^4 + b^4) \ge \frac{2(2m - n)}{c^2} + \frac{4n}{c^2} + \frac{pc^4}{8} = \frac{4m + 2n}{c^2} + \frac{pc^4}{8}.$$
Dấu bằng xảy ra đồng thời khi $a = b = \dfrac{c}{2}$.

Với $c = 1, m = 2, n = 1, p = \dfrac{1}{2}$, giá trị nhỏ nhất cần tìm là $\dfrac{161}{16}$, đạt tại $a = b = \dfrac{1}{2}$.

*Nhận xét (Việt Hải):* Gần 300 bài giải gửi về Tòa soạn và đa số giải đúng; nhiều bạn lớp 7, lớp 8 đã chú ý tổng quát hóa bài toán.

---

## Bài T4/301

*Giả sử $a, b, c$ là độ dài ba cạnh một tam giác và $0 \le t \le 1$. Chứng minh rằng:*
$$\sqrt{\frac{a}{b + c - ta}} + \sqrt{\frac{b}{c + a - tb}} + \sqrt{\frac{c}{a + b - tc}} \ge 2\sqrt{1 + t}.$$
*Đẳng thức xảy ra khi nào?*

**Lời giải.** Do $0 \le t \le 1$ nên $b + c - ta \ge b + c - a > 0$, tương tự hai mẫu số còn lại dương. Áp dụng bất đẳng thức Cô-si:
$$\sqrt{\frac{b + c - ta}{a} \cdot (t + 1)} \le \frac{1}{2}\left(\frac{b + c - ta}{a} + t + 1\right) = \frac{a + b + c}{2a}.$$
Suy ra:
$$\sqrt{\frac{a}{b + c - ta}} \ge \frac{2a\sqrt{t + 1}}{a + b + c}.$$
Tương tự với hai số hạng còn lại rồi cộng vế theo vế, ta được:
$$\sqrt{\frac{a}{b + c - ta}} + \sqrt{\frac{b}{c + a - tb}} + \sqrt{\frac{c}{a + b - tc}} \ge 2\sqrt{1 + t}.$$

Đẳng thức xảy ra khi và chỉ khi:
$$\frac{b + c - ta}{a} = \frac{c + a - tb}{b} = \frac{a + b - tc}{c} = 1 + t \iff a = b = c \text{ và } t = \frac{1}{2}$$
(lúc đó tam giác $ABC$ đều).

*Nhận xét (Vũ Kim Thủy):* Nhiều bạn quên kiểm tra điều kiện dương của các mẫu số trước khi dùng Cô-si.

---

## Bài T5/301

*Trên một đường thẳng lấy ba điểm $A, B, C$ theo thứ tự sao cho $AB \ne BC$. Trên một nửa mặt phẳng bờ $AC$, dựng các tam giác vuông cân $ABE$ ($AE = EB$) và $BCD$ ($BD = DC$). Gọi $S = AD \cap CE$, $H = DE \cap BS$, $F$ là trung điểm $DE$. Đường thẳng vuông góc với $AC$ tại $B$ cắt $DE$ tại $K$. Chứng minh $\dfrac{KE}{KD} = \dfrac{BE}{BD}$ và $\dfrac{KH}{KF} = \dfrac{BH}{BF}$. Tìm hệ thức liên hệ giữa hai tỉ số này.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/305/figures/fig-06-bai-t5-301.svg' | relative_url }}" alt="Hình vẽ giải Bài T5/301">
  <figcaption>Hình vẽ minh họa Bài T5/301.</figcaption>
</figure>

**Lời giải.**
- Từ giả thiết ta có $\widehat{EBK} = \widehat{DBK} = 45^\circ$, suy ra $BK$ là phân giác của góc vuông $\widehat{EBD} = 90^\circ \;(1)$. Do đó $\dfrac{KE}{KD} = \dfrac{BE}{BD}$.
- Qua $D$ dựng đường thẳng vuông góc với $EC$, cắt đường cao $BH'$ ($H' \in ED$) của $\triangle EBD$ tại $I$. Vì $\widehat{BDI} = \widehat{ECD}$, $\widehat{DBI} = \widehat{CDE}$ và $DB = DC$ nên $\triangle DBI = \triangle CDE$ (g.c.g) $\Rightarrow ED = BI \;(2)$.
- Tương tự, qua $E$ kẻ $EI' \perp AD$ cắt $BH'$ tại $I'$ thì $ED = BI' \;(3)$. Từ $(2), (3)$ suy ra $I \equiv I'$. Trong $\triangle SED$, ba đường cao $AD, CE, BH'$ đồng quy, nên $B, H', S$ thẳng hàng, tức $H \equiv H'$ hay $BH \perp ED$.
- Vì $F$ là trung điểm cạnh huyền $ED$ của tam giác vuông $EBD$ nên $\widehat{FBD} = \widehat{FDB}$; mặt khác $\widehat{FDB} = \widehat{HBE} \Rightarrow \widehat{HBE} = \widehat{FBD} \;(4)$. Từ $(1)$ và $(4)$ suy ra $BK$ cũng là phân giác của $\widehat{HBF}$, nên $\dfrac{KH}{KF} = \dfrac{BH}{BF}$.
- Đặt $AE = BE = a$, $BD = CD = b$. Khi đó:
  $$k_1 = \frac{KE}{KD} = \frac{BE}{BD} = \frac{a}{b}, \qquad k_2 = \frac{KH}{KF} = \frac{BH}{BF} = \frac{(EB \cdot BD)/DE}{DE/2} = \frac{2ab}{a^2 + b^2}.$$
  Từ đây thu được hệ thức liên hệ:
  $$k_2 = \frac{2k_1}{1 + k_1^2}.$$

*Nhận xét (Hồ Quang Vinh):* Nhiều bạn trình bày lời giải rất ngắn gọn, chỉ dùng kiến thức cơ bản THCS.

---

## Bài T6/301

*Xét dãy số $(a_n)$ xác định bởi $a_1 = 5$, $a_2 = 11$ và $a_{n+1} = 2a_n - 3a_{n-1}$ với mọi $n \ge 2$. Chứng minh rằng:*
*a) Dãy số có vô số số dương và vô số số âm.*
*b) $a_{2002}$ chia hết cho $11$.*

**Lời giải** *(Dựa theo ý của bạn Trần Nhật Thu, 11A1, THPT Phan Bội Châu, Vinh, Nghệ An)*.

a) Ta biến đổi:
$$a_{n+1} = 2(2a_{n-1} - 3a_{n-2}) - 3a_{n-1} = a_{n-1} - 6a_{n-2} = (2a_{n-2} - 3a_{n-3}) - 6a_{n-2} = -4a_{n-2} - 3a_{n-3}.$$
Do đó $a_{n+1} + 4a_{n-2} + 3a_{n-3} = 0\;\forall n \ge 4$.

Giả sử $(a_n)$ chỉ có hữu hạn số âm, tức tồn tại $n_0 \in \mathbb{N}^*$ sao cho $a_n \ge 0\;\forall n \ge n_0$. Khi $n - 3 \ge n_0$ thì $a_{n-3}, a_{n-2}, a_{n+1} \ge 0$, buộc $a_{n+1} = a_{n-2} = a_{n-3} = 0$, lùi dần dẫn đến $a_2 = 0$, vô lí! Vậy dãy có vô số số âm. Chứng minh tương tự, dãy có vô số số dương.

b) Gọi $r_n$ là số dư của $a_n$ khi chia cho $11$. Tính trực tiếp: $r_1 = 5, r_2 = 0, r_3 = 7, r_4 = 3, r_5 = 7, r_6 = 5, r_7 = 0$. Dãy $(r_n)$ tuần hoàn chu kì $5$: $(5, 0, 7, 3, 7)$, nên $r_n = 0 \iff n \equiv 2 \pmod{5}$. Vì $2002 \equiv 2 \pmod{5}$ nên $r_{2002} = 0 \iff a_{2002} \vdots 11$.

*Nhận xét (Đặng Hùng Thắng):* Tất cả các bài gửi về đều đúng, riêng câu a) nhiều bạn còn lập luận dài dòng.

---

## Bài T7/301

*Biết phương trình $x^3 + ax^2 + bx + c = 0$ có $3$ nghiệm thực phân biệt. Chứng minh rằng:*
$$|27c + 2a^3 - 9ab| < 2\sqrt{(a^2 - 3b)^3}.$$

**Lời giải.**

**Cách 1.** Đặt $f(x) = x^3 + ax^2 + bx + c$. Vì $f(x) = 0 \;(1)$ có $3$ nghiệm phân biệt và hệ số $x^3$ dương nên $f'(x) = 3x^2 + 2ax + b = 0$ có hai nghiệm phân biệt:
$$x_1 = \frac{-a - \sqrt{a^2 - 3b}}{3}, \qquad x_2 = \frac{-a + \sqrt{a^2 - 3b}}{3},$$
đồng thời $f(x_1) > 0$ và $f(x_2) < 0$.
- Từ $f(x_1) > 0 \Rightarrow -2\sqrt{(a^2 - 3b)^3} < 2a^3 + 27c - 9ab \qquad (2)$.
- Từ $f(x_2) < 0 \Rightarrow 2a^3 + 27c - 9ab < 2\sqrt{(a^2 - 3b)^3} \qquad (3)$.

Từ $(2)$ và $(3)$ suy ra $|2a^3 + 27c - 9ab| < 2\sqrt{(a^2 - 3b)^3}$.

**Cách 2.** Đặt $y = x + \dfrac{a}{3}$, PT $(1)$ thành $y^3 + py + q = 0 \;(4)$ với $p = b - \dfrac{a^2}{3}$ và $q = \dfrac{2a^3}{27} - \dfrac{ab}{3} + c$. Để $(4)$ có $3$ nghiệm phân biệt thì $g'(y) = 3y^2 + p = 0$ phải có $2$ nghiệm, tức $p < 0$. Đặt tiếp $y = 2\sqrt{\dfrac{-p}{3}}\,t$, PT $(4)$ trở thành:
$$4t^3 - 3t + m = 0, \qquad m = \frac{q}{2\sqrt{(-p/3)^3}} = \frac{2a^3 + 27c - 9ab}{2\sqrt{(a^2 - 3b)^3}}.$$
Khảo sát $h(t) = 4t^3 - 3t$ có $h_{\max} = 1$ tại $t = -\dfrac{1}{2}$ và $h_{\min} = -1$ tại $t = \dfrac{1}{2}$, nên $h(t) = -m$ có $3$ nghiệm phân biệt khi và chỉ khi $|m| < 1$, suy ra đpcm.

*Nhận xét (Nguyễn Văn Mậu):* Rất nhiều bạn giải được bài này.

---

## Bài T8/301

*Tìm giá trị lớn nhất của biểu thức $F = 3(a + b + c) - 22abc$, biết $a, b, c \in \mathbb{R}$ thỏa mãn $a^2 + b^2 + c^2 = 1$.*

**Lời giải** *(của nhiều bạn)*.
Do vai trò đối xứng, giả sử $a = \min\{a, b, c\}$.
- Nếu $a = -1$ thì $b = c = 0$ và $F = -3$.
- Nếu $-1 < a < 0$: sử dụng $b + c \le \sqrt{2(b^2 + c^2)}$ và $bc \le \dfrac{b^2 + c^2}{2}$ (lưu ý $-22a > 0$), ta có:
  $$F \le 3\left(a + \sqrt{2(b^2 + c^2)}\right) - 11a(b^2 + c^2) = 11a^3 - 8a + 3\sqrt{2(1 - a^2)} = f(a).$$
  Đạo hàm $f'(a) = 33a^2 - 8 - \dfrac{3\sqrt{2}\,a}{\sqrt{1 - a^2}}$ nghịch biến trên $(-1, 0)$ (kiểm tra $f'(a) = 0$ cho nghiệm duy nhất $a = -\sqrt{\dfrac{2}{11}}$). Do đó:
  $$f(a) \le f\left(-\sqrt{\frac{2}{11}}\right) = 15\sqrt{\frac{2}{11}}.$$
- Nếu $a \ge 0$: $F \le 3(a + b + c) \le 3\sqrt{3(a^2 + b^2 + c^2)} = 3\sqrt{3} < 15\sqrt{\dfrac{2}{11}}$.

Vậy $F_{\max} = 15\sqrt{\dfrac{2}{11}}$, đạt được khi và chỉ khi một số bằng $-\sqrt{\dfrac{2}{11}}$ và hai số còn lại bằng $\dfrac{3}{\sqrt{22}}$.

*Nhận xét (Nguyễn Minh Đức):* Tòa soạn nhận được lời giải của gần 100 bạn.

---

## Bài T9/301

*Cho tam giác đều $ABC$ cạnh $AB = a$. Một đường thẳng đi qua trọng tâm $G$ cắt các đường thẳng $BC, CA, AB$ lần lượt tại $M, N, P$. Chứng minh $\dfrac{1}{GM^4} + \dfrac{1}{GN^4} + \dfrac{1}{GP^4}$ là không đổi.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/305/figures/fig-07-bai-t9-301.svg' | relative_url }}" alt="Hình vẽ giải Bài T9/301">
  <figcaption>Hình vẽ minh họa Bài T9/301.</figcaption>
</figure>

**Lời giải** *(Dựa theo lời giải của bạn Nguyễn Chí Hiệp, 11A1, khối PTCT – ĐHSP Hà Nội)*.
Không mất tổng quát, giả sử $\triangle ABC$ định hướng dương. Gọi $A', B', C'$ lần lượt là trung điểm $BC, CA, AB$; ta có $GA' = GB' = GC' = \dfrac{a\sqrt{3}}{6}$.

Lấy điểm $X \ne G$ trên đường thẳng đã cho và đặt $(\overrightarrow{GA'}, \overrightarrow{GX}) = \alpha$. Khi đó:
$$(\overrightarrow{GB'}, \overrightarrow{GX}) \equiv -120^\circ + \alpha \pmod{360^\circ}, \qquad (\overrightarrow{GC'}, \overrightarrow{GX}) \equiv 120^\circ + \alpha \pmod{360^\circ}.$$

Do đó:
$$\begin{aligned}
\frac{1}{GM^4} + \frac{1}{GN^4} + \frac{1}{GP^4}
&= \left(\frac{1}{a\sqrt{3}/6}\right)^4 \left[\left(\frac{GA'}{GM}\right)^4 + \left(\frac{GB'}{GN}\right)^4 + \left(\frac{GC'}{GP}\right)^4\right] \\
&= \frac{144}{a^4}\left(\cos^4\alpha + \cos^4(-120^\circ + \alpha) + \cos^4(120^\circ + \alpha)\right) \\
&= \frac{36}{a^4}\left[\left(1 + \cos 2\alpha\right)^2 + \left(1 + \cos(-240^\circ + 2\alpha)\right)^2 + \left(1 + \cos(240^\circ + 2\alpha)\right)^2\right] \\
&= \frac{36}{a^4}\left(\frac{9}{2} + 2\sum \cos(2\alpha + k\cdot 120^\circ) + \frac{1}{2}\sum \cos(4\alpha + k\cdot 120^\circ)\right).
\end{aligned}$$
Sử dụng hằng đẳng thức $\cos x + \cos(120^\circ + x) + \cos(-120^\circ + x) = 0\;\forall x$, ta thu được:
$$\frac{1}{GM^4} + \frac{1}{GN^4} + \frac{1}{GP^4} = \frac{36}{a^4} \cdot \frac{9}{2} = \frac{162}{a^4} \quad \text{(không đổi)}.$$

*Nhận xét (Nguyễn Minh Hà):* Dùng góc định hướng giúp phép chứng minh hoàn toàn không phụ thuộc hình vẽ.

---

## Bài T10/301

*Cho tứ diện $ABCD$ thể tích $V$. Một mặt phẳng đi qua trọng tâm $G$ cắt các cạnh $DA, DB, DC$ lần lượt tại $A', B', C'$. Tìm giá trị nhỏ nhất của $T = V_{AA'B'C'} + V_{BA'B'C'} + V_{CA'B'C'}$.*

**Lời giải 1.**
a) Trước hết chứng minh $v_1(AA'B'C') + v_2(BA'B'C') + v_3(CA'B'C') = v_4(DA'B'C') \;(1)$, tương đương với $a + b + c = d \;(2)$, trong đó $a, b, c, d$ là khoảng cách từ $A, B, C, D$ tới $\mathrm{mp}(A'B'C')$. Dựng đường thẳng $\Delta \perp \mathrm{mp}(A'B'C')$ qua $G$ và chiếu vuông góc $A, B, C, D$ lên $\Delta$ được $A_1, B_1, C_1, D_1$. Vì $\overrightarrow{GA} + \overrightarrow{GB} + \overrightarrow{GC} + \overrightarrow{GD} = \vec{0}$, chiếu lên trục $\Delta$ cho $\overline{GA_1} + \overline{GB_1} + \overline{GC_1} + \overline{GD_1} = 0$. Do $D$ khác phía $A, B, C$ đối với $\mathrm{mp}(A'B'C')$, suy ra $a + b + c = d$, nên $T = v_4(DA'B'C')$.

b) $v_4(DA'B'C')$ nhỏ nhất khi và chỉ khi $G$ là trọng tâm $\triangle A'B'C' \iff \mathrm{mp}(A'B'C') \parallel \mathrm{mp}(ABC)$.

**Lời giải 2.** Do $G$ là trọng tâm tứ diện $ABCD$:
$$\overrightarrow{DA} + \overrightarrow{DB} + \overrightarrow{DC} = 4\overrightarrow{DG} \implies \frac{DA}{DA'}\overrightarrow{DA'} + \frac{DB}{DB'}\overrightarrow{DB'} + \frac{DC}{DC'}\overrightarrow{DC'} = 4\overrightarrow{DG}.$$
Vì $A', B', C', G$ đồng phẳng nên:
$$\frac{DA}{DA'} + \frac{DB}{DB'} + \frac{DC}{DC'} = 4.$$
Áp dụng bất đẳng thức Cô-si:
$$4 \ge 3\sqrt[3]{\frac{DA \cdot DB \cdot DC}{DA' \cdot DB' \cdot DC'}} \implies \frac{v(DA'B'C')}{v(DABC)} = \frac{DA' \cdot DB' \cdot DC'}{DA \cdot DB \cdot DC} \ge \frac{27}{64}.$$
Lại có:
$$T = v(DA'B'C')\left(\frac{AA'}{DA'} + \frac{BB'}{DB'} + \frac{CC'}{DC'}\right) = v(DA'B'C')\left(\frac{DA}{DA'} + \frac{DB}{DB'} + \frac{DC}{DC'} - 3\right) = v(DA'B'C').$$
Vậy $\min T = \dfrac{27}{64}V$, đạt khi $\dfrac{DA'}{DA} = \dfrac{DB'}{DB} = \dfrac{DC'}{DC} = \dfrac{3}{4} \iff \mathrm{mp}(A'B'C') \parallel \mathrm{mp}(ABC)$.

*Nhận xét (Nguyễn Đăng Phất):* Đa số bạn dùng bất đẳng thức Cô-si tương tự Lời giải 2.

---

## Bài L1/301

*Một khẩu súng đặt trên xe lăn có nòng nghiêng góc $\alpha$ so với phương ngang; khối lượng tổng cộng xe và súng là $M$. Xe chuyển động trên mặt ngang với hệ số ma sát $k = 0{,}2$. Xe đang đứng yên thì bắn ra $1$ viên đạn $m = 10\,\text{g}$. Ngay khi đạn rời nòng, xe giật lùi với vận tốc $V = 21\,\text{cm/s}$. Lên đến điểm cao nhất, đạn xuyên qua tấm gỗ nhỏ $m_1 = 1{,}12\,\text{kg}$ treo ở đầu dây nhẹ dài $l = 2\,\text{m}$; $10\%$ năng lượng đạn chuyển thành động năng gỗ. Sau đó gỗ lên đến vị trí dây nghiêng góc $\beta = 30^\circ$ thì dây bắt đầu chùng. Thời gian đạn rơi tới đất bằng $14\sqrt{10}$ thời gian dây bị chùng. Tìm $M, \alpha$. Lấy $g = 10\,\text{m/s}^2$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/305/figures/fig-08-bai-l1-301.svg' | relative_url }}" alt="Hình vẽ giải Bài L1/301">
  <figcaption>Hình vẽ minh họa Bài L1/301.</figcaption>
</figure>

**Hướng dẫn giải.** Gọi $A, B$ là vị trí ban đầu của tấm gỗ và vị trí dây bắt đầu chùng; $v_1, v_2$ là vận tốc gỗ tại $A, B$. Tại $B$, lực căng $T = 0 \Rightarrow v_2^2 = gl\sin\beta \;(1)$ *(bản in gốc thiếu bình phương ở $v_2$)*. Bảo toàn cơ năng từ $A$ đến $B$:
$$\frac{m_1 v_1^2}{2} = \frac{m_1 v_2^2}{2} + m_1 gl(1 + \sin\beta)$$
*(bản in gốc ghi $\cos\beta$ trong công thức nhưng tính với $\sin 30^\circ = 1/2$ hoặc $1 + \cos\beta$; theo đáp số trên báo: $v_1 = \sqrt{70}\,\text{m/s}$, $v_2 = \sqrt{10}\,\text{m/s}$)*.

Thời gian dây chùng đến khi căng lại tại $A$ ứng với tầm xa $x = l\sin\beta$:
$$t_1 = \frac{x}{v_2 \cos\beta} = 2\sqrt{\frac{3}{10}}\,\text{s} \implies t_2 = 14\sqrt{10}\,t_1 = 28\sqrt{3}\,\text{s}.$$
Thành phần vận tốc thẳng đứng của đạn khi chạm đất (bằng lúc bắn): $v_y = gt_2 = 280\sqrt{3}\,\text{m/s}$.
Từ giả thiết năng lượng tại điểm cao nhất $A$:
$$\frac{m_1 v_1^2}{2} = \frac{1}{10} \cdot \frac{m v_x^2}{2} \implies v_x = 280\,\text{m/s}.$$
Do đó $\tan\alpha = \dfrac{v_y}{v_x} = \sqrt{3} \Rightarrow \alpha = 60^\circ$, và $v = \sqrt{v_x^2 + v_y^2} = 560\,\text{m/s}$.

Áp dụng định luật II Niutơn dạng xung lượng (chú ý gia tốc đạn rất lớn so với $g$):
$$M = \frac{mv(\cos\alpha - k\sin\alpha)}{V} \approx 8{,}71\,\text{kg}.$$

*(Mai Anh)*

---

## Bài L2/301

*Một tụ điện phẳng không khí có các bản nằm ngang cố định, nối với nguồn không đổi hiệu điện thế $U$. Bên trong đặt tấm kim loại bề dày $a$, khối lượng $m$. Ban đầu tấm kim loại tiếp xúc bản trên rồi thả ra. Tìm vận tốc tấm kim loại khi chạm bản dưới, biết diện tích mỗi bản bằng diện tích tấm kim loại là $S$, khoảng cách hai bản tụ là $d$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/305/figures/fig-09-bai-l2-301.svg' | relative_url }}" alt="Hình vẽ giải Bài L2/301">
  <figcaption>Hình vẽ minh họa Bài L2/301.</figcaption>
</figure>

**Lời giải.** Điện tích ban đầu của tấm kim loại là $q = \dfrac{\varepsilon_0 S}{d - a} U$, và được bảo toàn suốt quá trình rơi. Ban đầu bản trên không tích điện, bản dưới tích điện $-q$. Gọi $Q_1, Q_2$ là điện tích hai bản tụ khi tấm kim loại chạm bản dưới; bảo toàn điện tích cho $Q_1 + Q_2 = -q \;(1)$.

Tại thời điểm tấm kim loại dịch chuyển đoạn $x$, hiệu điện thế giữa hai bản là:
$$\left(\frac{Q_{1x}}{2\varepsilon_0 S} - \frac{Q_{2x}}{2\varepsilon_0 S} - \frac{q}{2\varepsilon_0 S}\right)x + \left(\frac{q}{2\varepsilon_0 S} + \frac{Q_{1x}}{2\varepsilon_0 S} - \frac{Q_{2x}}{2\varepsilon_0 S}\right)(d - x - a) = U.$$
Thay $x = d - a$ và kết hợp $(1)$ thu được $Q_2 = -2q$, $Q_1 = +q$. Công của nguồn điện là $A = qU$. Bảo toàn năng lượng:
$$qU + mg(d - a) = \frac{mv^2}{2} \implies v = \sqrt{\frac{2qU}{m} + 2g(d - a)} = \sqrt{\frac{2\varepsilon_0 S U^2}{m(d - a)} + 2g(d - a)}.$$

*(Mai Anh)*
