---
layout: thtt_article
title: "Giải bài kỳ trước (Các bài của Số 472)"
slug: 07-giai-bai-ky-truoc-472
section: "Giải bài kỳ trước"
author: "Ban Biên tập Toán học và Tuổi trẻ"
issue: 476
month: "02"
year: 2017
magazine_pages: "18–26"
pages: "18–26"
lang: vi
permalink: /thtt/476/07-giai-bai-ky-truoc-472/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/476/photos/header-giai-bai-ky-truoc.webp' | relative_url }}" alt="Giải bài kỳ trước">
</figure>

## Bài T1/472 *(Việt Hải)*

**Đề bài.** Tìm số chính phương có ba chữ số sao cho khi đổi chữ số hàng chục và hàng đơn vị cho nhau ta được số chính phương liền sau nó.

**Lời giải.** Gọi số cần tìm là $\overline{abc} = n^2$ thì $\overline{acb} = (n+1)^2$. Do $(n+1)^2 \le 999 \Rightarrow n \le 30$. Ta có:

$$\overline{acb} - \overline{abc} = 2n + 1 \quad \text{và} \quad \overline{acb} - \overline{abc} = 9(c - b) \Rightarrow 2n + 1 = 9(c - b).$$

Do đó $c - b$ lẻ và $9(c - b) \le 61 \Rightarrow c - b \in \{1, 3, 5\}$, tương ứng $n \in \{4, 13, 22\}$ và $n^2 \in \{16, 169, 484\}$. Chỉ có $n = 13$ ($n^2 = 169$, $(n+1)^2 = 196$) thỏa mãn. Vậy số cần tìm là **$169$**.

## Bài T2/472 *(Nguyễn Xuân Bình)*

**Đề bài.** Xét dãy biểu thức $1;\; 3+5;\; 7+9+11;\; 13+15+17+19;\; 21+23+25+27+29; \dots$. Chứng minh mỗi số hạng đều là lập phương của một số nguyên dương.

**Lời giải.** Kí hiệu các số hạng là $A_1, A_2, \dots$. Ta có $A_1 = 1^3$, $A_2 = 8 = 2^3$. Với $n \ge 3$, số hạng cuối cùng của tổng $A_n$ là số lẻ thứ $\frac{n(n+1)}{2}$, bằng $n(n+1) - 1$; số hạng đầu tiên của $A_n$ là $(n-1)n + 1$. Do đó $A_n$ là tổng $n$ số lẻ liên tiếp:

$$A_n = \frac{\left[(n-1)n + 1 + n(n+1) - 1\right]n}{2} = \frac{2n^2 \cdot n}{2} = n^3.$$

## Bài T3/472 *(Phạm Thị Bạch Ngọc)*

**Đề bài.** Tìm các số nguyên $x, y$ thỏa mãn $x^2 - 2x = 27y^3$.

**Lời giải.** Phương trình tương đương $(x - 1)^2 = 27y^3 + 1 = (3y + 1)(9y^2 - 3y + 1)$ (1). Vì $27y^3 + 1 \ge 0$ nên $y \in \mathbb{N}$. Gọi $d = \gcd(3y + 1,\; 9y^2 - 3y + 1)$. Ta có:

$$(9y^2 - 3y + 1) - 3y(3y + 1) + 2(3y + 1) = 3 \Rightarrow 3 \mid d.$$

Mà $3 \nmid (3y + 1)$ nên $d = 1$. Từ (1) suy ra $3y + 1$ và $9y^2 - 3y + 1$ đều là số chính phương.

- *Cách 1:* Đặt $9y^2 - 3y + 1 = k^2$ ($k \in \mathbb{N}$) $\Leftrightarrow 4k^2 - (6y - 1)^2 = 3 \Leftrightarrow (2k - 6y + 1)(2k + 6y - 1) = 3$. Giải các ước nguyên của $3$ chỉ thu được $y = 0 \Rightarrow x \in \{0, 2\}$.
- *Cách 2:* Do $y \in \mathbb{N}$ nên $(3y - 1)^2 \le 9y^2 - 3y + 1 \le (3y + 1)^2$. Vì $9y^2 - 3y + 1$ là số chính phương không chia hết cho $3$ nên bằng $(3y - 1)^2$ hoặc $(3y + 1)^2$, cả hai đều cho $y = 0$.

Vậy có hai nghiệm nguyên $(x; y) \in \{(0; 0),\; (2; 0)\}$.

## Bài T4/472 *(Nguyễn Thanh Hồng)*

**Đề bài.** Cho $\triangle ABC$ có góc $\widehat{BAC}$ tù, thỏa mãn $AB^2 - AC^2 = \dfrac{BC^2}{2}$. Lấy $D \in AB$ sao cho $BC = 2CD$. Đường thẳng qua $D$ vuông góc với $AB$ cắt $AC$ tại $E$; gọi $K = CD \cap BE$. Chứng minh $K$ là trung điểm $BE$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/476/figures/fig-07-t4.svg' | relative_url }}" alt="Hình vẽ Bài T4/472">
  <figcaption>Hình vẽ Bài T4/472</figcaption>
</figure>

**Lời giải.** Hạ $AH \perp BC$ tại $H$ và $BP \perp AE$ tại $P$. Ta có $AB^2 - AC^2 = HB^2 - HC^2 = BC(HB - HC) = \frac{BC^2}{2} \Rightarrow HB - HC = \frac{BC}{2} \Rightarrow CH = \frac{BC}{4}$.

Vì $\triangle AHC \sim \triangle BPC$ (g.g) nên $\dfrac{AC}{BC} = \dfrac{CH}{CP} \Rightarrow CA \cdot CP = CH \cdot CB = \dfrac{BC^2}{4} = CD^2 \Rightarrow \dfrac{CA}{CD} = \dfrac{CD}{CP}$.

Suy ra $\triangle CAD \sim \triangle CDP$ (c.g.c) $\Rightarrow \widehat{CDA} = \widehat{CPD}$ (1). Tứ giác $BDPE$ nội tiếp nên $\widehat{CPD} = \widehat{DBE}$ (2). Từ (1) và (2) có $\widehat{DBK} = \widehat{CDA} = \widehat{BDK}$ (3), và $\widehat{KDE} = 90^\circ - \widehat{BDK} = \widehat{DEK}$ (4). Suy ra $DK = BK = EK$, tức $K$ là trung điểm $BE$.

## Bài T5/472 *(Nguyễn Anh Dũng)*

**Đề bài.** Với mọi số thực dương $a, b$, chứng minh:

$$P = \frac{a+b}{1+ab} + \left(\frac{1}{1+a} + \frac{1}{1+b}\right)ab + \frac{a+b+2ab}{(1+a)(1+b)ab} \ge 3.$$

**Lời giải.** Tổng hai số hạng cuối (dùng $a^2b^2 + 1 \ge 2ab$):

$$\frac{(2+a+b)a^2b^2 + a+b+2ab}{(1+a)(1+b)ab} = \frac{(a+b)(a^2b^2+1) + 2ab(ab+1)}{(1+a)(1+b)ab} \ge \frac{2ab(a+b) + 2ab(ab+1)}{(1+a)(1+b)ab} = 2.$$

- Nếu $\dfrac{a+b}{1+ab} \ge 1$ thì $P \ge 3$ (dấu bằng khi $a = b = 1$).
- Nếu $\dfrac{a+b}{1+ab} < 1 \Leftrightarrow (1+a)(1+b) < 2(1+ab)$, khi đó:

$$P > \frac{a+b}{1+ab} + \frac{(2+a+b)ab}{2(1+ab)} + \frac{a+b+2ab}{2(1+ab)ab} = \frac{(a+b)(ab+1)}{2ab} + 1 > \frac{(a+b)^2}{2ab} + 1 \ge 3.$$

Vậy $P \ge 3$ với mọi $a, b > 0$; dấu bằng xảy ra khi và chỉ khi $a = b = 1$.

## Bài T6/472 *(Trần Hữu Nam — theo lời giải của Trương Nhật Nguyên Bảo, Quảng Nam)*

**Đề bài.** Giải phương trình $\sqrt[3]{2x^3 + 6} = x + \sqrt{x^2 - 3x + 3}$ (1).

**Lời giải.** Viết lại $(1) \Leftrightarrow \sqrt[3]{2x^3 + 6} - 2x = \sqrt{x^2 - 3x + 3} - x$, nhân liên hợp hai vế:

$$\frac{6 - 6x^3}{(\sqrt[3]{2x^3+6})^2 + 2x\sqrt[3]{2x^3+6} + 4x^2} = \frac{3 - 3x}{\sqrt{x^2-3x+3} + x}.$$

Suy ra $x = 1$ hoặc:

$$2(1 + x + x^2)(\sqrt{x^2-3x+3} + x) = (\sqrt[3]{2x^3+6})^2 + 2x\sqrt[3]{2x^3+6} + 4x^2.$$

Thay $\sqrt{x^2-3x+3} + x = \sqrt[3]{2x^3+6}$ vào phương trình trên và thu gọn thành:

$$\left(\sqrt[3]{2x^3+6} - 2\right)\left(\sqrt[3]{2x^3+6} - 2x^2\right) = 0.$$

- $\sqrt[3]{2x^3+6} = 2 \Leftrightarrow x = 1$.
- $\sqrt[3]{2x^3+6} = 2x^2 \Leftrightarrow 8x^6 - 2x^3 - 6 = 0 \Leftrightarrow x^3 = 1$ hoặc $x^3 = -\dfrac{3}{4} \Rightarrow x = 1$ hoặc $x = -\sqrt[3]{\dfrac{3}{4}}$.

Thử lại cả hai đều thỏa mãn. Vậy nghiệm là $x = 1$ và $x = -\sqrt[3]{\dfrac{3}{4}}$.

## Bài T7/472 *(Nguyễn Văn Mậu)*

**Đề bài.** Tìm nghiệm nguyên của bất phương trình $x^6 - 2x^3 - 6x^2 - 6x - 17 < 0$ (1).

**Lời giải.** Viết lại $(1) \Leftrightarrow x^6 < 2(x + 1)^3 + 15$.
- Nếu $x \le -3$ thì $2(x+1)^3 + 15 \le -1 < 0 \le x^6$ (vô lí), suy ra $x \ge -2$.
- Nếu $x \ge 3$ thì $x^6 \ge 27x^3 = 2x^3 + 6x^3 + 6x^3 + 13x^3 > 2x^3 + 6x^2 + 6x + 17$, suy ra $x \le 2$.

Kiểm tra $x \in \{-2, -1, 0, 1, 2\}$, thu được tập nghiệm nguyên $x \in \{-1, 0, 1, 2\}$.

## Bài T8/472 *(Hồ Quang Vinh)*

**Đề bài.** Cho $\triangle ABC$ không cân có tâm nội tiếp $I$, trực tâm $H$; đường tròn $(I)$ tiếp xúc $BC, CA, AB$ tại $A_1, B_1, C_1$. Đường thẳng $d_1$ qua $I$ song song $BC$ cắt $B_1C_1$ tại $A_2$; tương tự có $B_2, C_2$. Chứng minh $A_2, B_2, C_2$ thẳng hàng trên đường thẳng vuông góc với $IH$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/476/figures/fig-07-t8.svg' | relative_url }}" alt="Hình vẽ Bài T8/472">
  <figcaption>Hình vẽ Bài T8/472</figcaption>
</figure>

**Lời giải.** Kẻ các đường cao $AD, BE, CF$; gọi $A_2^* = d_1 \cap AD$, $B_2^* = d_2 \cap BE$, $C_2^* = d_3 \cap CF$. Ta có $\widehat{IC_1A_2^*} = \widehat{IAA_2^*} = \widehat{IA_2C_1} \Rightarrow \triangle IC_1A_2^* \sim \triangle IA_2C_1$ (g.g) $\Rightarrow IC_1^2 = IA_2^* \cdot IA_2$.

Xét phép nghịch đảo $f(I;\, r^2)$ (với $r$ là bán kính đường tròn nội tiếp): $A_2^* \mapsto A_2$, $B_2^* \mapsto B_2$, $C_2^* \mapsto C_2$. Vì $IA_2^* \perp HA_2^*$, tương tự cho $B_2^*, C_2^*$, nên $A_2^*, B_2^*, C_2^*$ cùng thuộc đường tròn $(\omega)$ đường kính $IH$ (đi qua $I$). Qua phép nghịch đảo $f(I;\, r^2)$, ảnh của $(\omega)$ là đường thẳng $\Delta \perp IH$ đi qua $A_2, B_2, C_2$.

## Bài T9/472 *(Nguyễn Minh Đức)*

**Đề bài.** Cho $f(x) = x^n + a_1 x^{n-1} + \dots + a_n = 0$ có $n$ nghiệm $x_1, \dots, x_n$ thỏa mãn $\sum_{i=1}^n a_i = 0$, $\sum_{i=1}^{n-1}(n-i)a_i = 2 - n$, $\sum_{i=1}^{n-2}(n-i)(n-i-1)a_i = 3 - n(n-1)$. Tính:

a) $E = \displaystyle\sum_{1 \le i < j \le n} \frac{1}{(1 - x_i)(1 - x_j)}$; \qquad b) $F = \displaystyle\sum_{i=1}^n \frac{1}{(1 - x_i)^2}$.

**Lời giải.** Ta có $f(x) = \prod_{i=1}^n (x - x_i)$, suy ra với $x \notin \{x_1, \dots, x_n\}$:

$$\frac{f'(x)}{f(x)} = \sum_{i=1}^n \frac{1}{x - x_i}, \qquad \frac{f''(x)}{f(x)} = 2\sum_{1 \le i < j \le n} \frac{1}{(x - x_i)(x - x_j)}.$$

Từ giả thiết rút ra $f(1) = 1$, $f'(1) = 2$, $f''(1) = 3$. Do $f(1) \neq 0$ nên:
- $\displaystyle\sum_{i=1}^n \frac{1}{1 - x_i} = \frac{f'(1)}{f(1)} = 2$.
- $E = \dfrac{f''(1)}{2f(1)} = \dfrac{3}{2}$.
- $F = \left(\displaystyle\sum_{i=1}^n \frac{1}{1 - x_i}\right)^2 - 2E = 2^2 - 3 = 1$.

## Bài T10/472 *(Vũ Đình Hòa)*

**Đề bài.** Có $20$ viên sỏi chia thành $3$ đống. Mỗi bước được lấy một nửa số sỏi từ một đống chẵn chuyển sang đống khác. Chứng minh sau hữu hạn bước luôn tạo được một đống có đúng $10$ viên sỏi.

**Lời giải.** Gọi số sỏi ba đống là $(m, n, p)$. Vì tổng bằng $20$ chẵn nên luôn có ít nhất một đống chẵn; ta xét hai đống $(2m, n)$. Khi $m \neq n$:
1) Nếu $m$ hoặc $n$ chẵn: chuyển $m$ viên từ đống $2m$ sang đống thứ ba, còn lại hai đống $(m, n)$ có tổng giảm đi và vẫn có ít nhất một đống chẵn.
2) Nếu cả $m, n$ lẻ: chuyển $m$ viên từ đống $2m$ sang đống $n$, thu được hai đống $(m, m+n)$ có cùng tổng nhưng $\left|\frac{m+n}{2} - m\right| = \frac{|m-n|}{2} < |m - n|$.

Quá trình giảm nghiêm ngặt không thể kéo dài vô hạn nên phải dừng ở dạng $(2x, x, y)$ với $3x + y = 20$. Chuyển $x$ viên từ đống $2x$ sang đống $y$ được $(x, x, x+y)$ ($x + y$ chẵn), rồi chuyển một nửa đống $x+y$ sang đống thứ hai được $\left(x,\; x + \frac{x+y}{2},\; \frac{x+y}{2}\right)$. Vì $x + \frac{x+y}{2} = \frac{3x+y}{2} = 10$, ta có đống gồm đúng $10$ viên sỏi.

## Bài T11/472 *(Đặng Hùng Thắng)*

**Đề bài.** Cho $n, k \in \mathbb{N}^*$ và $p$ là số nguyên tố lẻ. Chứng minh tồn tại $a \in \mathbb{N}^*$ sao cho $p^k \mid \varphi(a + i)$ với mọi $i = 0, 1, \dots, n$.

**Lời giải.**
- *Bổ đề 1:* Với $x_0, k \in \mathbb{Z}$, $k \ge 1$, $p$ nguyên tố, $x_0 \not\equiv 1 \pmod p$, xét $F(x) = 1 + x^{p^{k-1}} + x^{2p^{k-1}} + \dots + x^{(p-1)p^{k-1}}$. Nếu số nguyên tố $q \mid F(x_0)$ thì $q \equiv 1 \pmod{p^k}$.  
  *Chứng minh:* $F(x_0) \mid (x_0^{p^k} - 1) \Rightarrow h = \operatorname{ord}_q(x_0) \mid p^k \Rightarrow h = p^\gamma$ ($\gamma \le k$). Nếu $\gamma < k$ thì $x_0^{p^{k-1}} \equiv 1 \pmod q \Rightarrow F(x_0) \equiv p \pmod q \Rightarrow q = p$, dẫn đến $x_0 \equiv x_0^{p^{k-1}} \equiv 1 \pmod p$ (mâu thuẫn). Vậy $h = p^k \mid (q - 1) \Rightarrow q \equiv 1 \pmod{p^k}$.
- *Bổ đề 2:* Có vô số số nguyên tố dạng $p^k t + 1$.  
  *Chứng minh:* Giả sử chỉ có hữu hạn $q_1, \dots, q_m$. Đặt $x_0 = q_1\cdots q_m + 1$; vì $q_i \equiv 1 \pmod p$ nên $x_0 \equiv 2 \not\equiv 1 \pmod p$. Mọi ước nguyên tố $q \mid F(x_0)$ đều có $q \equiv 1 \pmod{p^k}$ nên $q = q_i$, suy ra $x_0 \equiv 1 \pmod q \Rightarrow p \equiv F(x_0) \equiv 0 \pmod q \Rightarrow q = p$ (mâu thuẫn).

Áp dụng Bổ đề 2, chọn $n+1$ số nguyên tố phân biệt $q_0, q_1, \dots, q_n \equiv 1 \pmod{p^k}$. Theo định lí Thặng dư Trung Hoa, tồn tại $a \in \mathbb{N}^*$ thỏa $a + i \equiv 0 \pmod{q_i}$ với mọi $i = 0, \dots, n$. Khi đó $p^k \mid (q_i - 1) \mid \varphi(a + i)$ với mọi $i = 0, \dots, n$.

## Bài T12/472 *(Nguyễn Minh Hà)*

**Đề bài.** Cho tam giác nhọn $ABC$ có các đường cao $AD, BE, CF$. Các đường tròn đường kính $AB, AC$ lần lượt cắt các tia $DF, DE$ tại $Q, P$. Gọi $N$ là tâm đường tròn ngoại tiếp $\triangle DEF$. Chứng minh: 1) $AN \perp PQ$; 2) $AN, BP, CQ$ đồng quy.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/476/figures/fig-07-t12.svg' | relative_url }}" alt="Hình vẽ Bài T12/472">
  <figcaption>Hình vẽ Bài T12/472</figcaption>
</figure>

**Lời giải.** Dùng bổ đề quen thuộc: nếu $O$ là tâm ngoại tiếp $\triangle ABC$ và $M$ đối xứng với $O$ qua $BC$ thì tâm đường tròn Euler $N$ là trung điểm $AM$.

1) Gọi $R_N$ là bán kính đường tròn ngoại tiếp $\triangle DEF$. Xét phương tích đối với đường tròn $(N; R_N)$:
   $$NP^2 - NQ^2 = \overline{PE}\cdot\overline{PD} - \overline{QF}\cdot\overline{QD} = -\overline{EP}\cdot\overline{ED} + \overline{FD}\cdot\overline{FQ}$$
   (vì $PE = EF = QF$). Lại có $-\overline{EA}\cdot\overline{EC} + \overline{FA}\cdot\overline{FB} = -\overline{EA}^2 + \overline{FA}^2 = PA^2 - QA^2$ (do tứ giác $BCEF$ nội tiếp và $EA = QA$, $FA = PA$). Vậy $NP^2 - NQ^2 = AP^2 - AQ^2 \Rightarrow AN \perp PQ$.

2) Gọi $X, Y, Z$ là giao điểm của $AN, BP, CQ$ với $BC, CA, AB$. Do $M$ đối xứng với $O$ qua $BC$ nên $\widehat{BMC} = \widehat{BOC} = 2\widehat{A}$; lại có $Q, P$ đối xứng với $E, F$ qua $AB, CA$ nên $\widehat{ABM} = \widehat{B} + 90^\circ - \widehat{A} = \widehat{CBQ}$, $\widehat{ACM} = \widehat{C} + 90^\circ - \widehat{A} = \widehat{BCP}$, $\widehat{BAP} = 2\widehat{A} = \widehat{CAQ}$, $BM = CM$, $AP = AF$, $AQ = AE$, $CP = CF$, $BQ = BE$.

   Vì $X \in AM$ và $\triangle ABE \sim \triangle ACF$:
   $$\frac{XB}{XC}\cdot\frac{YC}{YA}\cdot\frac{ZA}{ZB} = \frac{S_{ABM}}{S_{ACM}}\cdot\frac{S_{BCP}}{S_{BAP}}\cdot\frac{S_{CAQ}}{S_{CBQ}} = \frac{CF}{AF}\cdot\frac{AE}{BE}\cdot\frac{\sin\widehat{ABM}}{\sin\widehat{CBQ}}\cdot\frac{\sin\widehat{BCP}}{\sin\widehat{ACM}}\cdot\frac{\sin\widehat{CAQ}}{\sin\widehat{BAP}} = 1.$$
   Theo định lí Ceva, $AN, BP, CQ$ đồng quy.

## Bài L1/472 *(Đinh Thị Thái Quỳnh)*

**Đề bài.** Mạch $RLC$ nối tiếp ($R = 150\,\Omega$, $L$ thuần cảm, $C$ thay đổi) đặt dưới điện áp $u = U_0\cos(\omega t)$. Điều chỉnh $C$ để $U_C$ cực đại; khi đó $U_{0R} = 120\text{ V}$, và tại một thời điểm $t$, điện áp tức thời hai đầu mạch là $160\text{ V}$, hai đầu tụ là $70\text{ V}$. Tính dung kháng $Z_C$ (và $U_{C\max}$).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/476/figures/fig-07-l1.svg' | relative_url }}" alt="Mạch RLC và giản đồ vectơ Bài L1/472">
  <figcaption>Mạch điện và giản đồ vectơ Fresnel — Bài L1/472</figcaption>
</figure>

**Lời giải.** Trên giản đồ vectơ, theo định lí sin trong $\triangle ANB$: $U_C = \dfrac{U}{\sin\alpha}\sin\beta$. Do đó $U_C$ cực đại khi $\beta = 90^\circ$, tức $u \perp u_{RL}$ và $\triangle ANB$ vuông tại $A$:

$$\frac{1}{U_R^2} = \frac{1}{U_{RL}^2} + \frac{1}{U^2} \quad (1), \qquad \frac{u_{RL}^2}{U_{RL}^2} + \frac{u^2}{U^2} = 2 \quad (2).$$

Ta có $U_R = \dfrac{120}{\sqrt{2}} = 60\sqrt{2}\text{ V}$, $u = 160\text{ V}$, $u_C = 70\text{ V} \Rightarrow u_{RL} = u - u_C = 90\text{ V}$. Kết hợp (1) và (2):

$$\frac{1}{U_{RL}^2}(90^2 - 160^2) = 2 - \frac{160^2}{(60\sqrt{2})^2} = -\frac{14}{9} \Rightarrow U_{RL} = 75\sqrt{2}\text{ V}.$$

Suy ra $U = \dfrac{U_{RL}\cdot U_R}{\sqrt{U_{RL}^2 - U_R^2}} = 100\sqrt{2}\text{ V}$, $U_L = \sqrt{U_{RL}^2 - U_R^2} = 45\sqrt{2}\text{ V}$, và

$$U_{C\max} = U\frac{\sqrt{U_R^2 + U_L^2}}{U_R} = 125\sqrt{2}\text{ V} \quad \left(\Rightarrow Z_C = R\cdot\frac{U_{C\max}}{U_R} = 150\cdot\frac{125}{60} = 312{,}5\,\Omega\right).$$

## Bài L2/472 *(Nguyễn Xuân Quang)*

**Đề bài.** Chiếu tia sáng đơn sắc từ không khí tới mặt cầu thủy tinh chiết suất $n > 1$ với góc tới $i \in \left[0;\, \frac{\pi}{2}\right)$.  
a) Xác định góc lệch $\delta^k(i)$ giữa tia tới và tia ló thứ $k$ ($k \ge 1$).  
b) Với $n = \sqrt{3}$, tìm $i$ để $\delta^{10}(i)$ đạt cực tiểu.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/476/figures/fig-07-l2.svg' | relative_url }}" alt="Đường truyền tia sáng trong quả cầu thủy tinh">
  <figcaption>Sơ đồ truyền sáng trong quả cầu thủy tinh — Bài L2/472</figcaption>
</figure>

**Lời giải.** Do $\sin r = \dfrac{\sin i}{n} \le \dfrac{1}{n} = \sin i_{\text{gh}}$, không xảy ra phản xạ toàn phần.

**a)** Tia ló thứ $k$ trải qua $2$ lần khúc xạ (mỗi lần lệch $i - r$) và $k - 1$ lần phản xạ trong (mỗi lần lệch $\pi - 2r$):

$$\delta^k(i) = 2(i - r) + (k - 1)(\pi - 2r) = (k - 1)\pi + 2i - 2k\arcsin\left(\frac{\sin i}{n}\right).$$

Thu gọn theo tính chẵn lẻ của $k$ (mod $2\pi$):
- Nếu $k = 2a + 1$ ($a \ge 0$): $\delta^k(i) = 2i - 2k\arcsin\left(\dfrac{\sin i}{n}\right)$.
- Nếu $k = 2b$ ($b \ge 1$): $\delta^k(i) = \pi + 2i - 2k\arcsin\left(\dfrac{\sin i}{n}\right)$.

**b)** Với $k = 10$ và $n = \sqrt{3}$: $\delta^{10}(i) = \pi + 2i - 20r \Rightarrow (\delta^{10})'(i) = 2 - 20r'(i) = 0 \Leftrightarrow r'(i) = \dfrac{1}{10}$.

Lấy đạo hàm $\sin r = \dfrac{\sin i}{n}$ theo $i$:

$$r'(i) = \frac{\cos i}{n\cos r} = \frac{\cos i}{\sqrt{n^2 - \sin^2 i}} = \frac{\cos i}{\sqrt{3 - \sin^2 i}} = \frac{1}{10}.$$

Giải phương trình thu được $\sin i = \sqrt{\dfrac{97}{99}} \Rightarrow i = \arcsin\left(\sqrt{\dfrac{97}{99}}\right) \approx 81^\circ 49' 43{,}18''$.

*(Các danh sách dài tên học sinh giải tốt đã được rút gọn theo quy ước số hóa.)*
