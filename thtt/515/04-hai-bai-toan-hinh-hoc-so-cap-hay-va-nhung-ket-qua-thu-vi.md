---
layout: thtt_article
title: "Hai bài toán hình học sơ cấp hay và những kết quả thú vị thu được từ chúng"
slug: "04-hai-bai-toan-hinh-hoc-so-cap-hay-va-nhung-ket-qua-thu-vi"
section: "Diễn đàn dạy học Toán"
author: "Lê Quốc Hán (GV Viện Sư phạm Tự nhiên, Đại học Vinh)"
issue: 515
month: 5
year: 2020
magazine_pages: "13–19"
pages: "13–19"
lang: vi
permalink: /thtt/515/04-hai-bai-toan-hinh-hoc-so-cap-hay-va-nhung-ket-qua-thu-vi/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/515/photos/sec-dien-dan.webp' | relative_url }}" alt="Chuyên mục Diễn đàn dạy học Toán">
</figure>

## I. Bài toán Steiner – Lehmus

### 1.1. Xuất xứ

Năm 1840, S. I. Lehmus đề nghị nhà hình học Thụy Sĩ J. Steiner chứng minh thuần túy hình học rằng: **Một tam giác có hai đường phân giác trong bằng nhau thì cân.** Kết quả này mang tên *Định lý Steiner – Lehmus*.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/515/photos/jakob-steiner.webp' | relative_url }}" alt="Chân dung Jakob Steiner (1796–1863)">
  <figcaption>Jakob Steiner (1796–1863)</figcaption>
</figure>

Lời giải ban đầu của Steiner dùng công thức độ dài phân giác và đại số. Về sau nhiều tác giả (Lida Kopeikina năm 1939, Volodia Bolchialxki năm 1941, R. W. Hogg năm 1982 trên *The Mathematical Gazette*) đã đưa ra các chứng minh hình học sơ cấp rất gọn.

### 1.2. Các phương pháp chứng minh

**a) Công cụ đại số:** Gọi $d_a, d_b, d_c$ là độ dài ba phân giác trong ứng với các cạnh $a, b, c$:
$$d_a^2 = bc\left[1 - \frac{a^2}{(b + c)^2}\right], \quad d_b^2 = ac\left[1 - \frac{b^2}{(a + c)^2}\right], \quad d_c^2 = ab\left[1 - \frac{c^2}{(a + b)^2}\right] \quad (1).$$
Từ $d_a = d_b$ rút ra:
$$(a - b)\left[1 + ab \cdot \frac{a^2 + ab + b^2 + 2c(a + b) + c^2}{(b + c)^2(a + c)^2}\right] = 0 \implies a = b.$$

**b) Công cụ lượng giác:** Dùng $d_a = \frac{2bc\cos\frac{A}{2}}{b + c}$ và $d_b = \frac{2ac\cos\frac{B}{2}}{a + c}$, xét hiệu:
$$d_a - d_b = \frac{2c}{(a + c)(b + c)}\left[c\left(b\cos\frac{A}{2} - a\cos\frac{B}{2}\right) + ab\left(\cos\frac{A}{2} - \cos\frac{B}{2}\right)\right] \quad (2).$$
Do $\frac{A}{2}, \frac{B}{2} \in (0, 90^\circ)$ và $\cos x$ dương, nghịch biến trên $(0, 90^\circ)$, nếu $a > b$ thì $A > B$ nên $d_a < d_b$; nếu $a < b$ thì $d_a > d_b$.

**c) Công cụ hình học (R. W. Hogg):**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/515/figures/fig-04-h1.svg' | relative_url }}" alt="Hình 1: Chứng minh phản chứng của R. W. Hogg">
  <figcaption>Hình 1</figcaption>
</figure>

Giả sử $BD = CE$ và phản chứng $\widehat{ABC} > \widehat{ACB}$. Dựng hình bình hành $BEFD$ (Hình 1) để có $EF = BD = CE$ và $\widehat{F_1} = \widehat{B_2}$. Tam giác $CEF$ cân tại $E$ cho $\widehat{ECF} = \widehat{EFC}$. Vì $\widehat{C_2} < \widehat{B_2} = \widehat{F_1}$ nên $\widehat{C_3} > \widehat{F_2}$, suy ra $CD < DF = BE$. Hai tam giác $BDC, CBE$ có $BC$ chung, $BD = CE$, $CD < BE$ nên $\widehat{B_1} < \widehat{C_1}$, dẫn tới $\widehat{ABC} < \widehat{ACB}$ (vô lý). Vậy $\triangle ABC$ cân tại $A$.

### 1.3. Một số kết quả mở rộng

Từ (2) suy ra góc lớn hơn ứng với phân giác trong nhỏ hơn. Chứng minh hình học của G. Jylbert và D. Mac Donnell (1963): giả sử $\widehat{ABC} > \widehat{ACB}$, lấy $P \in CE$ sao cho $\widehat{DBP} = \frac{1}{2}\widehat{ACB}$ (Hình 2). Tứ giác $BPDC$ nội tiếp và $\widehat{DCB} < \widehat{PBC}$ nên cung $\widehat{BD}$ nhỏ hơn cung $\widehat{CP}$, suy ra $BD < CP < CE$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/515/figures/fig-04-h2.svg' | relative_url }}" alt="Hình 2: Chứng minh BD nhỏ hơn CE">
  <figcaption>Hình 2</figcaption>
</figure>

**Bài toán 1.** *Phân giác trong $BD, CE$ của $\triangle ABC$ cắt đường tròn ngoại tiếp tại $M, N$. Biết $BM = CN$, xác định hình dạng $\triangle ABC$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/515/figures/fig-04-h3.svg' | relative_url }}" alt="Hình 3: Bài toán BM = CN">
  <figcaption>Hình 3</figcaption>
</figure>

**Lời giải.** Đặt $\widehat{ABC} = \alpha,\; \widehat{ACB} = \beta$ và bán kính ngoại tiếp là $R$ (Hình 3). Theo định lý sin:
$$BM = 2R\sin\left(\beta + \frac{\alpha}{2}\right), \quad CN = 2R\sin\left(\alpha + \frac{\beta}{2}\right).$$
Do đó $BM = CN \iff \beta + \frac{\alpha}{2} = \alpha + \frac{\beta}{2}$ hoặc $\beta + \frac{\alpha}{2} = 180^\circ - \left(\alpha + \frac{\beta}{2}\right)$, tương đương $AB = AC$ hoặc $\widehat{BAC} = 60^\circ$.

**Bài toán 2.** *Với $M, N$ như trên, biết $DM = EN$. Xác định hình dạng $\triangle ABC$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/515/figures/fig-04-h4.svg' | relative_url }}" alt="Hình 4: Bài toán DM = EN">
  <figcaption>Hình 4</figcaption>
</figure>

**Lời giải.** Giả sử phản chứng $AB < AC$, suy ra $\widehat{ABC} > \widehat{ACB}$ (3) nên $\widehat{MBC} > \widehat{NCB} \Rightarrow MC > NB$. Lấy $F \in MC$ sao cho $MF = NB$ (Hình 4), có $\triangle ENB = \triangle DMF$ (c.g.c) nên $\widehat{NEB} = \widehat{MDF} < \widehat{MDC}$, tức $\widehat{ABC} + \frac{1}{2}\widehat{ACB} < \widehat{ACB} + \frac{1}{2}\widehat{ABC} \Rightarrow \widehat{ABC} < \widehat{ACB}$, mâu thuẫn (3). Vậy $\triangle ABC$ cân tại $A$.

**Bài toán 2a.** *Phân giác trong $BE, CF$ của $\triangle ABC$ cắt đường tròn ngoại tiếp tại $M, N$. Chứng minh $EM > FN \iff AB < AC$.*

**Bài toán 3.** *Phân giác trong $BD, CE$ cắt nhau tại $I$ và $ID = IE$. Xác định hình dạng $\triangle ABC$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/515/figures/fig-04-h5.svg' | relative_url }}" alt="Hình 5: Bài toán ID = IE">
  <figcaption>Hình 5</figcaption>
</figure>

**Lời giải.** Nếu $AD = AE$ thì $\triangle AID = \triangle AIE \Rightarrow \triangle ADB = \triangle AEC \Rightarrow AB = AC$. Nếu $AD < AE$, lấy $F \in AE$ sao cho $AD = AF$ (Hình 5): $\triangle ADI = \triangle AFI \Rightarrow IF = ID = IE \Rightarrow \widehat{ADI} = \widehat{AFI} = \widehat{BEI}$, nên $ADIE$ nội tiếp, suy ra $\widehat{BAC} + 90^\circ + \frac{1}{2}\widehat{BAC} = 180^\circ \Rightarrow \widehat{BAC} = 60^\circ$. Vậy $\triangle ABC$ cân tại $A$ hoặc $\widehat{BAC} = 60^\circ$.

**Bài toán 4.** *Chứng minh nếu $BD + BE = CD + CE$ thì $\triangle ABC$ cân tại $A$.*

**Lời giải.** Từ $BD - CE = CD - BE$ viết theo độ dài cạnh và góc:
$$\frac{2a}{(a + b)(a + c)}\left[bc\left(\cos\frac{B}{2} - \cos\frac{C}{2}\right) + a\left(c\cos\frac{B}{2} - b\cos\frac{C}{2}\right)\right] = \frac{a(b - c)(a + b + c)}{(a + b)(a + c)} \quad (4).$$
Nếu $c > b$ thì $\cos\frac{B}{2} > \cos\frac{C}{2}$, vế trái (4) dương còn vế phải âm (vô lý). Tương tự $c < b$ vô lý. Vậy $b = c$.

**Bài toán 5 (IMO 2001).** *Tính các góc $B, C$ của $\triangle ABC$ biết $\widehat{ABC} = 60^\circ$ và $BC + CD = BE + EC$.*

**Lời giải.** Đặt $BC = a, AC = b, AB = c, p = \frac{a + b + c}{2}$. Từ giả thiết:
$$a + \frac{ab}{a + c} = \frac{ac}{a + b} + \frac{2ab\cos\frac{C}{2}}{a + b} \iff bc + (a + b)^2 - c^2 = 2b(a + c)\cos\frac{C}{2}.$$
Thay $(a + b)^2 - c^2 = 4ab\cos^2\frac{C}{2}$ thu được $c\left(1 - 2\cos\frac{C}{2}\right) = 2a\cos\frac{C}{2}\left(1 - 2\cos\frac{C}{2}\right)$. Vì $\widehat{B} = 60^\circ$ nên $1 - 2\cos\frac{C}{2} \ne 0$, suy ra $c = 2a\cos\frac{C}{2} \iff \sin\frac{C}{2} = \sin A \Rightarrow \widehat{C} = 2\widehat{A}$, kết hợp $\widehat{B} = 60^\circ$ cho $\widehat{A} = 40^\circ,\; \widehat{C} = 80^\circ$.

## II. Bài toán Napoléon

### 2.1. Vài nét lịch sử

**Bài toán 6 (Định lý Napoléon).** *Dựng ra phía ngoài $\triangle ABC$ các tam giác đều $BCD, CAE, ABF$. Khi đó các tâm $O_1, O_2, O_3$ của ba tam giác đều vừa dựng tạo thành một tam giác đều.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/515/photos/napoleon-bonaparte.webp' | relative_url }}" alt="Napoléon Bonaparte (1769–1821)">
  <figcaption>Napoléon Bonaparte (1769–1821)</figcaption>
</figure>

Hoàng đế Pháp Napoléon Bonaparte vốn rất yêu thích toán học và quen biết nhiều nhà toán học danh tiếng như Fourier, Monge, Laplace. Tên gọi *Định lý Napoléon* xuất hiện lần đầu năm 1825 trong bài báo của W. Rutherford trên *The Ladies Diary* và được tạp chí *Mathesis* (1938) nhắc lại, dù chưa có bằng chứng lịch sử xác thực ông là người tìm ra đầu tiên.

### 2.2. Các phương pháp chứng minh

**a) Hình học thuần túy:**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/515/figures/fig-04-h6.svg' | relative_url }}" alt="Hình 6: Chứng minh hình học Định lý Napoléon">
  <figcaption>Hình 6</figcaption>
</figure>

- *Trường hợp mọi góc của $\triangle ABC$ đều nhỏ hơn $120^\circ$:* Gọi $M$ là giao điểm thứ hai của $(BCD)$ và $(CAE)$ (Hình 6). Ta có $\widehat{BMC} = \widehat{CMA} = 120^\circ \Rightarrow \widehat{AMB} = 120^\circ$, nên $(ABF)$ cũng qua $M$. Gọi $H = O_2O_3 \cap AM,\; I = O_3O_1 \cap BM,\; K = O_1O_2 \cap CM$. Do $O_2O_3 \perp AM,\; O_3O_1 \perp BM$ nên tứ giác $MHO_3I$ nội tiếp, suy ra $\widehat{O_1O_3O_2} = 180^\circ - 120^\circ = 60^\circ$. Tương tự $\widehat{O_3O_2O_1} = 60^\circ$, nên $\triangle O_1O_2O_3$ đều.
- *Trường hợp $\widehat{BAC} = 120^\circ$:* Tương tự vẫn có $\widehat{O_1O_3O_2} = 60^\circ$. Hai đường tròn $(CAE), (ABF)$ tiếp xúc nhau tại $A$ nên $O_3, A, O_2$ thẳng hàng, $\widehat{O_2AC} = 30^\circ$ và $AC \perp O_1O_2 \Rightarrow \widehat{O_3O_2O_1} = 60^\circ$.
- *Trường hợp $\widehat{BAC} > 120^\circ$:* Điểm $M$ nằm ngoài $\triangle ABC$, $\widehat{BMA} = \widehat{AMC} = 60^\circ \Rightarrow \widehat{BMC} = 120^\circ$, nên $(BCD)$ đi qua $M$, suy ra $\widehat{O_1O_3O_2} = \widehat{BMA} = 60^\circ$ và $\widehat{O_1O_2O_3} = \widehat{AMC} = 60^\circ$.

**b) Phép biến hình:** Tích hai phép quay $Q_1(O_1; \varphi_1)$ và $Q_2(O_2; \varphi_2)$ ($\varphi_1 + \varphi_2 \ne k \cdot 360^\circ$) là phép quay tâm $O_3 = O_1x \cap O_2y$ với $(O_1x, O_1O_2) = \frac{\varphi_1}{2},\; (O_2O_1, O_2y) = \frac{\varphi_2}{2}$. Với $Q_3(O_3; -120^\circ): B \mapsto A$ và $Q_2(O_2; -120^\circ): A \mapsto C$, tích $Q_2 \circ Q_3$ là phép quay góc $120^\circ$ biến $B \mapsto C$, chính là phép quay tâm $O_1$. Do đó $(O_3O_1, O_3O_2) = (O_2O_1, O_2O_3) = 60^\circ$, suy ra $\triangle O_1O_2O_3$ đều.

**c) Lượng giác:** Đặt $S = \frac{1}{2}bc\sin A$. Ta có $O_2A = \frac{b}{\sqrt{3}},\; O_3A = \frac{c}{\sqrt{3}},\; \widehat{O_2AO_3} = 60^\circ + A$. Theo định lý côsin cho $\triangle O_2AO_3$:
$$O_2O_3^2 = \frac{b^2}{3} + \frac{c^2}{3} - \frac{2bc}{3}\left(\frac{b^2 + c^2 - a^2}{4bc} - \frac{\sqrt{3}}{2}\sin A\right) = \frac{1}{6}\left(a^2 + b^2 + c^2 + 4\sqrt{3}S\right).$$
Do biểu thức đối xứng theo $a, b, c$ nên $O_1O_2 = O_2O_3 = O_3O_1$.

**d) Tọa độ:**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/515/figures/fig-04-h7.svg' | relative_url }}" alt="Hình 7: Chứng minh tọa độ Định lý Napoléon">
  <figcaption>Hình 7</figcaption>
</figure>

Lập hệ trục $xOy$ gốc $O \equiv B$, $A(c; 0),\; C(x_0; y_0)$ (Hình 7). Với trung điểm $T$ của $BC$ và $J$ của $CA$, ta có $TO_1 = \frac{a}{\sqrt{12}},\; JO_2 = \frac{b}{\sqrt{12}}$. Đặt $m = |x_T - x_{O_1}| = \frac{y_0}{\sqrt{12}},\; n = |y_T - y_{O_1}| = \frac{x_0}{\sqrt{12}}$ và $u = \frac{y_0}{\sqrt{12}},\; v = \frac{c - x_0}{\sqrt{12}}$, ta được $O_1\left(\frac{x_0}{2} - m; \frac{y_0}{2} + n\right),\; O_2\left(\frac{c + x_0}{2} + u; \frac{y_0}{2} + v\right)$. Tính khoảng cách:
$$O_1O_2^2 = \left(\frac{c}{2} + \frac{2y_0}{\sqrt{12}}\right)^2 + \left(\frac{-c + 2x_0}{\sqrt{12}}\right)^2 = \frac{1}{6}\left(a^2 + b^2 + c^2 + 4\sqrt{3}S_{\triangle ABC}\right),$$
vì $x_0^2 + y_0^2 = a^2$ và $2cx_0 = a^2 - b^2 + c^2$. Tương tự $O_2O_3^2 = O_3O_1^2$ cùng giá trị, suy ra $\triangle O_1O_2O_3$ đều.

### 2.3. Một số kết quả tương tự

**Bài toán 7.** *Dựng ra phía ngoài tứ giác $ABCD$ bốn hình vuông $ABEN, BCPQ, CDRS, DATV$ có tâm lần lượt là $O_1, O_2, O_3, O_4$. Chứng minh $O_1O_3 = O_2O_4$ và $O_1O_3 \perp O_2O_4$.*

**Lời giải.** Xét $\triangle ABQ = \triangle EBC$ (c.g.c) ta có $AQ = EC$ và $AQ \perp EC$. Gọi $M$ là trung điểm $AC$. Theo tính chất đường trung bình, $O_1M \parallel EC,\; O_1M = \frac{1}{2}EC$ và $O_2M \parallel QA,\; O_2M = \frac{1}{2}QA$, nên $O_1M \perp O_2M$ và $O_1M = O_2M$. Tương tự $O_3M \perp O_4M,\; O_3M = O_4M$. Từ $\triangle O_1MO_3 = \triangle O_2MO_4$ (c.g.c) suy ra $O_1O_3 = O_2O_4$ và $O_1O_3 \perp O_2O_4$.

**Bài toán 8.** *Nếu tứ giác $ABCD$ là hình bình hành thì bốn tâm hình vuông $O_1, O_2, O_3, O_4$ tạo thành một hình vuông.*

**Bài toán 9.** *Trên bốn cạnh của tứ giác $ABCD$, dựng ra ngoài bốn tam giác cân $AO_1B, BO_2C, CO_3D, DO_4A$ với góc ở đáy lần lượt là $\alpha, \beta, \alpha, \beta$ thỏa $\alpha + \beta = 90^\circ$. Chứng minh $O_1O_3 \perp O_2O_4$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/515/figures/fig-04-h8.svg' | relative_url }}" alt="Hình 8: Tứ giác ABCD dựng ngoài các tam giác cân">
  <figcaption>Hình 8</figcaption>
</figure>

**Lời giải.** Đặt $AB = a, BC = b, CD = c, DA = d$ (Hình 8). Ta có $O_1B = \frac{a}{2\cos\alpha}$ và $O_2B = \frac{b}{2\cos\beta}$. Áp dụng định lý côsin cho $\triangle O_1BO_2$:
$$O_1O_2^2 = \frac{a^2}{4\cos^2\alpha} + \frac{b^2}{4\cos^2\beta} + \frac{1}{\cos\alpha\cos\beta}S_{\triangle ABC}.$$
Tương tự tính $O_3O_4^2, O_1O_4^2, O_2O_3^2$ rồi cộng lại:
$$O_1O_2^2 + O_3O_4^2 = O_1O_4^2 + O_2O_3^2 = \frac{a^2 + c^2}{4\cos^2\alpha} + \frac{b^2 + d^2}{4\cos^2\beta} + \frac{1}{\cos\alpha\cos\beta}S_{ABCD}.$$
Theo định lý bốn điểm suy ra $O_1O_3 \perp O_2O_4$.

Khi $\alpha = \beta = 45^\circ$ ta thu lại Bài toán 7. Khi $\alpha = \beta = 30^\circ$ ta được:

**Bài toán 10.** *Dựng ra ngoài tứ giác $ABCD$ các tam giác đều $ABM, BCE, CDN, DAF$ có tâm $O_1, O_2, O_3, O_4$. Chứng minh $O_1O_3 \perp EF$ và $O_2O_4 \perp MN$.*

## Bài tập dành cho bạn đọc

- **Bài 1:** Lấy $K$ trên phân giác trong $AD$ của $\triangle ABC$; $E = BK \cap AC$, $F = CK \cap AB$. Chứng minh $AB = AC \iff BE = CF$.
- **Bài 2:** Với các phân giác trong $AD, BE, CF$ của $\triangle ABC$, chứng minh $\triangle ABC$ đều $\iff 4S_{\triangle DEF} = S_{\triangle ABC}$.
- **Bài 3:** Các phân giác trong $AD, BE, CF$ cắt $(ABC)$ tại $M, N, P$. Chứng minh $\triangle ABC$ đều $\iff \frac{AD}{AM} + \frac{BE}{BN} + \frac{CF}{CP} = \frac{9}{4}$.
- **Bài 4:** Tam giác không cân $ABC$ có phân giác trong $AD, BE, CF$. Chứng minh nếu $DE = DF$ thì $\widehat{A} > 90^\circ$.
- **Bài 5:** Tam giác $ABC$ cân tại $A$ có phân giác trong $AD, BE$ và tâm ngoại tiếp $K$ của $\triangle ADC$. Tính $\widehat{A}$ biết $\widehat{BEK} = 45^\circ$.
- **Bài 6:** Chia ba mỗi cạnh $AB, BC, CA$ bởi $M, N;\; P, Q;\; R, S$ và dựng ra ngoài các tam giác đều $MND, PQE, RSF$. Chứng minh $\triangle DEF$ đều.
- **Bài 7:** Dựng ra ngoài $\triangle ABC$ (cạnh $a, b, c$, diện tích $S$) hai tam giác đều $CAE, ABF$ tâm $M, N$; lấy $I, J$ đối xứng $M, N$ qua $AC, AB$. Tính $IJ^2$ theo $a, b, c, S$, suy ra $a^2 + b^2 + c^2 \ge 4\sqrt{3}S$, rồi chứng minh $a^2 + b^2 + c^2 \ge 4\sqrt{3}S + (a - b)^2 + (b - c)^2 + (c - a)^2$.
- **Bài 8:** Giải chi tiết Bài toán 7 và Bài toán 10.
- **Bài 9:** Dựng ra ngoài $\triangle ABC$ các tam giác đều $BCD, CAE, ABF$. Chứng minh $AD, BE, CF$ đồng quy tại $M$, ba đường tròn $(BCD), (CAE), (ABF)$ đồng quy tại $N$, và $M \equiv N$.
- **Bài 10:** Dựng ra ngoài $\triangle ABC$ các tam giác cân đồng dạng $ABD, BCE, CAF$ (cân tại $D, E, F$). Chứng minh $AE, BF, CD$ đồng quy và nêu bài toán tương tự.
