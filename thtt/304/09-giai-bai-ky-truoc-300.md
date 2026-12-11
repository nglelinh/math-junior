---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 300)"
slug: "09-giai-bai-ky-truoc-300"
section: "Giải bài kì trước"
author: "Nguyễn Huy Đoan, Vũ Đình Hòa, Việt Hải, Vũ Kim Thủy, Hồ Quang Vinh, Đặng Hùng Thắng, Nguyễn Văn Mậu, Nguyễn Minh Đức, Nguyễn Minh Hà, Nguyễn Đăng Phất, Mai Anh"
issue: 304
month: "10"
year: 2002
magazine_pages: "14–21"
pages: "14–21"
lang: vi
permalink: /thtt/304/09-giai-bai-ky-truoc-300/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/304/photos/banner-giai-bai-ky-truoc.webp' | relative_url }}" alt="Chuyên mục Giải bài kì trước">
</figure>

## Bài T1/300

*Giả sử phương trình $x^{2003} + ax^2 + bx + c = 0$ ($a, b, c \in \mathbb{Z}$) có $3$ nghiệm nguyên $x_1, x_2, x_3$. Chứng minh rằng $(a + b + c + 1)(x_1 - x_2)(x_2 - x_3)(x_3 - x_1) \vdots 2003$.*

**Lời giải.**

*Cách 1.* Viết lại phương trình dưới dạng $(x^{2003} - x) + f(x) = 0$ với $f(x) = ax^2 + (b + 1)x + c$. Vì $2003$ là số nguyên tố, theo định lí Fermat nhỏ $x_i^{2003} - x_i \vdots 2003$, suy ra $f(x_i) \vdots 2003$ ($i = 1, 2, 3$)\;(1).

Nếu $(x_1 - x_2)(x_2 - x_3)(x_3 - x_1) \vdots 2003$ thì xong. Ngược lại, không có hiệu $x_i - x_j$ nào chia hết cho $2003$. Khi đó:
$$f(x_1) - f(x_2) = (x_1 - x_2)\left[a(x_1 + x_2) + b + 1\right] \vdots 2003 \implies a(x_1 + x_2) + b + 1 \vdots 2003,$$
tương tự $a(x_2 + x_3) + b + 1 \vdots 2003$. Trừ hai đồng dư này được $a(x_3 - x_1) \vdots 2003 \implies a \vdots 2003$. Suy ra $b + 1 \vdots 2003$ và từ $(1)$ có $c \vdots 2003$. Vậy $a + b + c + 1 \vdots 2003$ (đpcm).

*Cách 2* *(Trần Tấn Phong, 7A, Lập Thạch, Vĩnh Phúc).* Khai triển $f(x) = A(x - x_1)(x - x_2) + B(x - x_1) + C$ với $a = A,\; b + 1 = -A(x_1 + x_2) + B,\; c = Ax_1x_2 - Bx_1 + C$. Khi các hiệu $x_i - x_j$ không chia hết cho $2003$, từ $f(x_1), f(x_2), f(x_3) \vdots 2003$ lần lượt rút ra $C, B, A \vdots 2003$, kéo theo $a + b + c + 1 \vdots 2003$. *(Tổng quát đúng với mọi số nguyên tố lẻ $p$: $kx^p + ax^2 + bx + c = 0 \implies (a + b + c + k)\prod(x_i - x_j) \vdots p$).* — **Nguyễn Huy Đoan**

---

## Bài T2/300

*Chứng minh bất đẳng thức với mọi $a_1, a_2, a_3, a_4, a_5 \ge 0$:*
$$\frac{a_1 + a_2 + a_3 + a_4 + a_5}{5} \ge \sqrt[5]{a_1a_2a_3a_4a_5} + \frac{(\sqrt{a_1} - \sqrt{a_2})^2 + (\sqrt{a_2} - \sqrt{a_3})^2 + (\sqrt{a_3} - \sqrt{a_4})^2 + (\sqrt{a_4} - \sqrt{a_5})^2}{20}.$$

**Lời giải** *(Trần Quốc Hoàn, 9A1, THCS Chu Văn An, Thanh Hà, Hải Dương).*

Ta chứng minh bất đẳng thức mạnh hơn bằng cách cộng thêm số hạng $\dfrac{(\sqrt{a_5} - \sqrt{a_1})^2}{20} \ge 0$ vào vế phải. Khai triển các bình phương và chuyển phần chứa $a_i$ sang vế trái, bất đẳng thức tương đương với:
$$\frac{a_1 + a_2 + a_3 + a_4 + a_5 + \sqrt{a_1a_2} + \sqrt{a_2a_3} + \sqrt{a_3a_4} + \sqrt{a_4a_5} + \sqrt{a_5a_1}}{10} \ge \sqrt[5]{a_1a_2a_3a_4a_5}.$$
Điều này đúng ngay theo bất đẳng thức AM–GM cho $10$ số không âm. Đẳng thức xảy ra khi và chỉ khi $a_1 = a_2 = a_3 = a_4 = a_5$. — **Vũ Đình Hòa**

---

## Bài T3/300

*Tìm GTLN và GTNN của biểu thức $A = x\sqrt{1 + y} + y\sqrt{1 + x}$ với $x, y \ge 0$ và $x + y = 1$.*

**Lời giải.** Xét bài toán tổng quát: $A = x\sqrt{m + y} + y\sqrt{m + x}$ với $x, y \ge 0,\; x + y = k$ ($m, k > 0$).

a) *Tìm GTLN:* Áp dụng bất đẳng thức Bunyakovsky:
$$A^2 = \left(\sqrt{x}\cdot\sqrt{xm + xy} + \sqrt{y}\cdot\sqrt{ym + xy}\right)^2 \le (x + y)(xm + xy + ym + xy) = k(mk + 2xy)$$
$$\le mk^2 + 2k\left(\frac{x + y}{2}\right)^2 = \frac{k^2(2m + k)}{2} \implies A \le \frac{k\sqrt{4m + 2k}}{2}.$$
Đẳng thức đạt tại $x = y = \dfrac{k}{2}$. Với $m = k = 1$, $\max A = \dfrac{\sqrt{6}}{2}$ khi $x = y = \dfrac{1}{2}$.

b) *Tìm GTNN:* Vì $x, y \ge 0$ nên $\sqrt{m + y} \ge \sqrt{m}$ và $\sqrt{m + x} \ge \sqrt{m}$, do đó:
$$A = x(\sqrt{m + y} - \sqrt{m}) + y(\sqrt{m + x} - \sqrt{m}) + k\sqrt{m} \ge k\sqrt{m}.$$
Đẳng thức khi $(x, y) = (0, k)$ hoặc $(k, 0)$. Với $m = k = 1$, $\min A = 1$ tại $(0, 1)$ hoặc $(1, 0)$. — **Việt Hải**

---

## Bài T4/300

*Cho tam giác $ABC$ và điểm $P$ bên trong. Đường tròn nội tiếp $\triangle ABC$ tiếp xúc $BC, CA, AB$ tại $D, E, F$; đường tròn nội tiếp $\triangle PBC$ tiếp xúc $BC, CP, PB$ tại $K, M, N$. Gọi $Q = EM \cap FN$. Chứng minh $A, P, Q$ thẳng hàng khi và chỉ khi $K \equiv D$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/304/figures/fig-t4-300.svg' | relative_url }}" alt="Hình vẽ giải bài T4/300">
</figure>

- *Chiều thuận:* Nếu $A, P, Q$ thẳng hàng, áp dụng định lí Menelaus cho $\triangle ABP$ (cát tuyến $FNQ$) và $\triangle ACP$ (cát tuyến $EMQ$):
$$\frac{QP}{QA}\cdot\frac{FA}{FB}\cdot\frac{NB}{NP} = 1 = \frac{QP}{QA}\cdot\frac{EA}{EC}\cdot\frac{MC}{MP} \implies \frac{FA}{NP}\cdot\frac{BN}{BF} = \frac{MC}{EC}\cdot\frac{AE}{PM} \qquad (1)$$
Dùng các tính chất tiếp tuyến $FA = EA,\; NP = MP,\; BF = BD,\; CE = CD,\; BN = BK,\; CM = CK$, hệ thức $(1)$ rút gọn thành:
$$\frac{MC}{EC} = \frac{BN}{BF} \iff \frac{CK}{CD} = \frac{BK}{BD} \iff \frac{BK}{BK + KC} = \frac{BD}{BD + DC} \iff BK = BD.$$
Do $D, K$ cùng thuộc đoạn $BC$ nên $D \equiv K$.

- *Chiều đảo:* Nếu $D \equiv K$, gọi $W = AP \cap EM$. Theo Menelaus trong $\triangle ACP$ ta có $\dfrac{AE}{EC}\cdot\dfrac{MC}{MP}\cdot\dfrac{WP}{WA} = 1$. Vì $EC = CD = CK = MC$, $AE = AF$, $MP = NP$ và $FB = BD = BK = BN$, suy ra $\dfrac{AF}{FB}\cdot\dfrac{BN}{NP}\cdot\dfrac{PW}{WA} = 1$. Theo Menelaus đảo trong $\triangle ABP$, $F, N, W$ thẳng hàng, tức $W \equiv Q$ hay $A, P, Q$ thẳng hàng. — **Vũ Kim Thủy**

---

## Bài T5/300

*Cho đường tròn $(O)$ đường kính $AB$ và $M$ đối xứng với $O$ qua $A$. Một cát tuyến qua $M$ (không qua $O$) cắt $(O)$ tại $C, D$. Tìm quỹ tích giao điểm $P$ của $AC$ và $BD$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/304/figures/fig-t5-300.svg' | relative_url }}" alt="Hình vẽ giải bài T5/300">
</figure>

*Phần thuận.* Gọi $I$ là trung điểm $OA$. Ta có $\triangle ODM \backsim \triangle OID$ (do góc chung $O$ và $\dfrac{OD}{OM} = \dfrac{OI}{OD} = \dfrac{1}{2}$), suy ra $\widehat{ODM} = \widehat{OID} = \widehat{OCD}\;(1)$.
- *Trường hợp 1* ($P = BC \cap AD$): $\widehat{BPD} = \dfrac{1}{2}(\text{sđ}\overset{\frown}{BD} + \text{sđ}\overset{\frown}{AC}) = \widehat{OCD} = \widehat{BID}$, nên tứ giác $BDPI$ nội tiếp $\implies \widehat{BIP} = 90^\circ$. Vậy $P$ nằm trên đoạn $I_1I_2$ (thuộc trung trực $xy$ của $OA$) trừ điểm $I$.
- *Trường hợp 2* ($P = AC \cap BD$): Tương tự $P$ nằm trên hai tia $I_1x,\; I_2y$ thuộc đường trung trực $xy$ của $OA$.

*Phần đảo.* Lấy $P \in xy \setminus \{I\}$. Gọi $C, D$ là giao điểm thứ hai của $PA, PB$ với $(O)$. Do $\triangle PBM$ cân tại $P$ (trung trực $PI$ cũng là đường cao $PB = PM$? Thực chất $P$ trên trung trực $OA$, $\triangle POA$ cân $\implies \widehat{POM} = \widehat{PAO} = \widehat{BCD}$ và từ các góc nội tiếp suy ra $\widehat{PCM} + \widehat{BCD} = 180^\circ$), nên $M, C, D$ thẳng hàng.

*Kết luận:* Quỹ tích điểm $P$ là đường trung trực $xy$ của đoạn $OA$ bỏ đi điểm $I$. — **Hồ Quang Vinh**

---

## Bài T6/300

*Tìm tất cả các cặp số nguyên dương $m, n$ sao cho $\dfrac{n}{m} = \dfrac{(m^2 - n^2)^{n/m} - 1}{(m^2 - n^2)^{n/m} + 1}$.*

**Lời giải.** Dễ thấy $m > n > 0$. Biến đổi phương trình thành $(m + n)^{m-n} = (m - n)^{m+n} \iff \dfrac{\ln(m - n)}{m - n} = \dfrac{\ln(m + n)}{m + n}\;(1)$.

Đặt $x = m + n,\; y = m - n$ ($x > y$), phương trình trở thành $\dfrac{\ln x}{x} = \dfrac{\ln y}{y}\;(2)$. Xét hàm $f(t) = \dfrac{\ln t}{t}$ trên $(0, +\infty)$: hàm đồng biến trên $(0, e)$ và nghịch biến trên $(e, +\infty)$. Do đó $y < e < x$, kéo theo $y \in \{1, 2\}$. Loại $y = 1$ (vì $f(1) = 0$). Với $y = 2$, ta có $x^2 = 2^x$. Vì $2^k > k^2$ với mọi $k > 4$ nên $2 < x \le 4$; thử $x = 3$ không thỏa, còn $x = 4$ thỏa mãn. Từ $m + n = 4,\; m - n = 2$ suy ra nghiệm duy nhất $(m, n) = (3, 1)$. — **Đặng Hùng Thắng**

---

## Bài T7/300

*Giải phương trình $2^x + 6^x = 3^x + 5^x\;(1)$.*

**Lời giải.** Viết lại $(1)$ thành $6^x - 5^x = 3^x - 2^x\;(2)$. Giả sử $\alpha$ là nghiệm của $(2)$. Xét hàm số $f(t) = (t + 1)^\alpha - t^\alpha$ ($t > 0$). Do $f(5) = f(2)$, theo định lí Lagrange tồn tại $c \in (2, 5)$ sao cho:
$$f'(c) = \alpha\left[(c + 1)^{\alpha - 1} - c^{\alpha - 1}\right] = 0 \implies \alpha = 0 \text{ hoặc } \alpha = 1.$$
Thử lại thấy $x = 0$ và $x = 1$ đều là nghiệm. — **Nguyễn Văn Mậu**

---

## Bài T8/300

*Tìm giá trị lớn nhất của $P = \dfrac{a}{a + bc} + \dfrac{b}{b + ca} + \dfrac{\sqrt{abc}}{c + ab}$ với $a, b, c > 0$ và $a + b + c = 1$.*

**Lời giải.** Viết lại:
$$P = \frac{1}{1 + \dfrac{bc}{a}} + \frac{1}{1 + \dfrac{ca}{b}} + \frac{\sqrt{\dfrac{ab}{c}}}{1 + \dfrac{ab}{c}}.$$
Đặt $\dfrac{bc}{a} = \tan^2\dfrac{A}{2},\; \dfrac{ca}{b} = \tan^2\dfrac{B}{2}$ ($0 < A, B < \pi$). Từ $a + b + c = 1$ biến đổi được $\sqrt{\dfrac{ab}{c}} = \cot\dfrac{A + B}{2} = \tan\dfrac{C}{2}$ với $C = \pi - (A + B) \in (0, \pi)$. Khi đó:
$$P = \cos^2\frac{A}{2} + \cos^2\frac{B}{2} + \frac{\sin C}{2} = 1 + \frac{1}{2}(\cos A + \cos B + \sin C).$$
Mặt khác:
$$\cos A + \cos B + \sin C + \sin\frac{\pi}{3} = 2\cos\frac{A + B}{2}\cos\frac{A - B}{2} + 2\sin\frac{C + \frac{\pi}{3}}{2}\cos\frac{C - \frac{\pi}{3}}{2}$$
$$\le 2\cos\frac{A + B}{2} + 2\cos\frac{C - \frac{\pi}{3}}{2} \le 4\cos\frac{A + B + C - \frac{\pi}{3}}{4} = 4\cos\frac{\pi}{6} = 2\sqrt{3}.$$
Suy ra $P \le 1 + \dfrac{1}{2}\left(2\sqrt{3} - \dfrac{\sqrt{3}}{2}\right) = 1 + \dfrac{3\sqrt{3}}{4}$. Đẳng thức xảy ra khi $A = B = \dfrac{\pi}{6},\; C = \dfrac{2\pi}{3}$, tức $a = b = 2\sqrt{3} - 3,\; c = 7 - 4\sqrt{3}$. — **Nguyễn Minh Đức**

---

## Bài T9/300

*Chứng minh rằng tam giác $ABC$ đều khi và chỉ khi $108Rr = 7p^2 + 27r^2$.*

**Lời giải** *(Nguyễn Văn Trình, 12 Hóa, THPT Hàn Thuyên, Bắc Ninh).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/304/figures/fig-t9-300.svg' | relative_url }}" alt="Hình vẽ giải bài T9/300">
</figure>

Gọi $I, G$ là tâm đường tròn nội tiếp và trọng tâm $\triangle ABC$. Ta dùng các hệ thức quen thuộc:
1. $IA^2 + IB^2 + IC^2 = 3IG^2 + GA^2 + GB^2 + GC^2 = 3IG^2 + \dfrac{1}{3}(a^2 + b^2 + c^2)$;
2. $IA^2 = r^2 + (p - a)^2,\; IB^2 = r^2 + (p - b)^2,\; IC^2 = r^2 + (p - c)^2$;
3. $ab + bc + ca = p^2 + r^2 + 4Rr$;
4. $R \ge 2r$.

Từ (1) và (2) suy ra $3r^2 + (p - a)^2 + (p - b)^2 + (p - c)^2 \ge \dfrac{1}{3}(a^2 + b^2 + c^2)$, biến đổi dần bằng (3):
$$3r^2 - p^2 + \frac{2}{3}\left(4p^2 - 2(p^2 + r^2 + 4Rr)\right) \ge 0 \iff p^2 + 5r^2 \ge 16Rr.$$
Nhân hai vế với $7$ rồi dùng $R \ge 2r$ ($4Rr \ge 8r^2$):
$$7p^2 + 35r^2 \ge 112Rr \implies 7p^2 + 27r^2 + 4Rr \ge 112Rr \implies 7p^2 + 27r^2 \ge 108Rr.$$
Đẳng thức xảy ra khi và chỉ khi $IG = 0$ và $R = 2r$, tức $\triangle ABC$ đều. — **Nguyễn Minh Hà**

---

## Bài T10/300

*Cho tứ diện $SABC$ có $SA, SB, SC$ đôi một vuông góc. Gọi $(P), (Q), (T)$ là các mặt phẳng phân giác của góc nhị diện cạnh $BC, CA, AB$ cắt $SA, SB, SC$ tại $A_1, B_1, C_1$. Gọi $A_2, B_2, C_2$ là hình chiếu vuông góc của $A_1, B_1, C_1$ lên $(ABC)$. Gọi $M = (P) \cap SA_2,\; N = (Q) \cap SB_2,\; R = (T) \cap SC_2$. Chứng minh $(MNR) \parallel (ABC)$.*

**Lời giải** *(theo Nguyễn Lâm Tuyền, 12 Toán, THPT Hoàng Văn Thụ, Hòa Bình).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/304/figures/fig-t10-300.svg' | relative_url }}" alt="Hình vẽ giải bài T10/300">
</figure>

Vì $SA, SB, SC$ đôi một vuông góc nên $SC \perp (SAB) \implies SC \perp AB$. Qua $SC$ dựng mặt phẳng $(SCE) \perp AB$ tại $E$. Khi đó $\widehat{SEC}$ là góc phẳng nhị diện cạnh $AB$, đồng thời $EC_1$ là tia phân giác của $\widehat{CES}$ và $SC_1 \perp SE$. Hai tam giác vuông $EC_1S$ và $EC_1C_2$ có chung cạnh huyền $EC_1$ và hai góc nhọn bằng nhau nên đối xứng nhau qua $EC_1$; suy ra $EC_1$ là trung trực của $SC_2$ và $R$ là trung điểm $SC_2$.

Chứng minh tương tự, $M, N$ lần lượt là trung điểm của $SA_2, SB_2$. Do đó $MN \parallel A_2B_2,\; MR \parallel A_2C_2$, kéo theo $(MNR) \parallel (A_2B_2C_2) \equiv (ABC)$ (thực chất là ảnh qua phép vị tự tâm $S$, tỉ số $1/2$). — **Nguyễn Đăng Phất**

---

## Bài L1/300

*Một trái đạn pháo đang bay với vận tốc $v = 500\text{ m/s}$ thì nổ thành ba mảnh cùng khối lượng sao cho động năng của hệ tăng gấp $n = 1{,}5$ lần. Tìm vận tốc cực đại $v_{\max}$ mà một mảnh có thể có được.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/304/figures/fig-l1-300.svg' | relative_url }}" alt="Giản đồ vectơ động lượng bài L1/300">
</figure>

Bảo toàn động lượng: $\vec{p} = \vec{p}_1 + \vec{p}_2 + \vec{p}_3$. Để $v_1$ cực đại, $\vec{p}_1$ cùng hướng $\vec{p}$, còn $\vec{p}_2, \vec{p}_3$ đối xứng nhau qua trục $\vec{p}$: $3v = v_1 - 2v_2\cos\alpha$. Cực đại đạt khi $\cos\alpha = 1 \implies v_2 = 0{,}5v_{\max} - 1{,}5v$. Kết hợp phương trình động năng:
$$\frac{1}{2}\frac{m}{3}v_{\max}^2 + 2\cdot\frac{1}{2}\frac{m}{3}v_2^2 = n\cdot\frac{1}{2}mv^2 \implies v_{\max}^2 + 2v_2^2 = 3nv^2.$$
Thay $v_2$ vào ta được $v_{\max}^2 - 2vv_{\max} + (3 - 2n)v^2 = 0 \implies v_{\max} = v\left(1 + \sqrt{2(n - 1)}\right)$. Với $v = 500\text{ m/s},\; n = 1{,}5$ ta tìm được $v_{\max} = 1000\text{ m/s}$. — **Mai Anh**

---

## Bài L2/300

*Một quả bóng bàn rơi xuống một máng nghiêng $45^\circ$, khoảng cách từ điểm chạm đến chân máng là $15\text{ m}$, vận tốc lúc chạm là $0{,}5\text{ m/s}$. Tính số lần va chạm tiếp theo khả dĩ lớn nhất (va chạm tuyệt đối đàn hồi, $g = 10\text{ m/s}^2$).*

**Lời giải.** Chọn gốc $O$ tại điểm chạm đầu tiên, $Ox$ hướng xuống dọc máng, $Oy$ vuông góc máng hướng lên (hoặc xuống tương ứng với $g_x = g\sin\alpha,\; g_y = g\cos\alpha,\; \alpha = 45^\circ$). Sau va chạm đàn hồi đầu tiên, vận tốc chiếu lên các trục là $v_x = v\sin\alpha,\; v_y = v\cos\alpha$:
$$x = v\sin\alpha \cdot t + \frac{1}{2}g\sin\alpha \cdot t^2, \qquad y = v\cos\alpha \cdot t - \frac{1}{2}g\cos\alpha \cdot t^2.$$
Bóng chạm máng lần tiếp theo khi $y = 0 \implies t = \dfrac{2v}{g}$, quãng đường dọc máng là $x_1 = 4\dfrac{v^2}{g}\sin\alpha$ và lúc đó $v_{x1} = 3v\sin\alpha,\; v_{y1} = v\cos\alpha$. Lặp lại tương tự, các khoảng cách giữa hai lần chạm liên tiếp là $x_k = 4k\dfrac{v^2}{g}\sin\alpha = k x_1$.

Tổng quãng đường sau $n$ lần chạm tiếp theo là:
$$x_1 + x_2 + \dots + x_n = \frac{n(n + 1)}{2}x_1 \le 15\text{ m}.$$
Với $x_1 = \dfrac{\sqrt{2}}{20}\text{ m}$, ta được $\sqrt{2}n(n + 1) \le 600 \implies n \le \dfrac{-1 + \sqrt{1 + \frac{2400}{\sqrt{2}}}}{2} \approx 20{,}1$. Vậy số lần va chạm tiếp theo khả dĩ lớn nhất là **$20$ lần**. — **Mai Anh**
