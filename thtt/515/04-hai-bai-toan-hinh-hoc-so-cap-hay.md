---
layout: thtt_article
title: "Hai bài toán hình học sơ cấp hay và những kết quả thú vị thu được từ chúng"
slug: "04-hai-bai-toan-hinh-hoc-so-cap-hay"
section: "Diễn đàn dạy học toán"
author: "Lê Quốc Hán (GV Viện Sư phạm Tự nhiên, Đại học Vinh)"
issue: 515
month: 5
year: 2020
magazine_pages: "13–19"
lang: vi
permalink: /thtt/515/04-hai-bai-toan-hinh-hoc-so-cap-hay/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/515/photos/sec-dien-dan-day-hoc.webp' | relative_url }}" alt="Chuyên mục Diễn đàn dạy học toán">
</figure>

## I. Bài toán Steiner – Lehmus

### 1.1. Xuất xứ

Năm 1840, S. I. Lehmus đề xuất bài toán: *Chứng minh thuần túy hình học rằng tam giác có hai đường phân giác trong bằng nhau là tam giác cân* (Định lý Steiner – Lehmus).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/515/photos/photo-jakob-steiner.webp' | relative_url }}" alt="Jakob Steiner (1796–1863)">
  <figcaption>Jakob Steiner (1796–1863)</figcaption>
</figure>

### 1.2. Các phương pháp chứng minh

**a) Công cụ đại số:** Với độ dài các đường phân giác trong $d_a, d_b, d_c$:
$$d_a^2 = bc\left[1 - \frac{a^2}{(b+c)^2}\right], \quad d_b^2 = ac\left[1 - \frac{b^2}{(a+c)^2}\right], \quad d_c^2 = ab\left[1 - \frac{c^2}{(a+b)^2}\right]. \tag{1}$$
Từ $d_a = d_b$ suy ra $(a - b)\left[1 + ab \cdot \frac{a^2 + ab + b^2 + 2c(a+b) + c^2}{(b+c)^2(a+c)^2}\right] = 0$, do đó $a = b$.

**b) Công cụ lượng giác:** Từ $d_a = \frac{2bc \cos \frac{A}{2}}{b+c}$ và $d_b = \frac{2ac \cos \frac{B}{2}}{a+c}$, xét hiệu:
$$d_a - d_b = \frac{2c}{(a+c)(b+c)}\left[c\left(b\cos\frac{A}{2} - a\cos\frac{B}{2}\right) + ab\left(\cos\frac{A}{2} - \cos\frac{B}{2}\right)\right]. \tag{2}$$
Vì $\frac{\widehat{A}}{2}, \frac{\widehat{B}}{2} \in (0, 90^\circ)$ nên $a > b \implies d_a < d_b$ và $a < b \implies d_a > d_b$.

**c) Công cụ hình học (R. W. Hogg, 1982):** Giả sử $\triangle ABC$ có $BD = CE$ và phản chứng $\widehat{ABC} > \widehat{ACB}$. Dựng hình bình hành $BEFD$ (Hình 1).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/515/figures/fig-04-h1.svg' | relative_url }}" alt="Hình 1: Chứng minh Định lý Steiner–Lehmus của R.W. Hogg">
  <figcaption>Hình 1</figcaption>
</figure>

Khi đó $EF = BD = CE$ nên $\widehat{ECF} = \widehat{EFC}$. Vì $\widehat{C_2} < \widehat{B_2} = \widehat{F_1}$ nên $\widehat{C_1} > \widehat{F_2} \implies CD < DF = BE$. Hai tam giác $BDC$ và $CBE$ có $BC$ chung, $BD = CE, CD < BE$ nên $\widehat{B_1} < \widehat{C_1} \implies \widehat{ABC} < \widehat{ACB}$ (mâu thuẫn). Vậy $\triangle ABC$ cân tại $A$.

### 1.3. Một số kết quả tương tự

Từ $(2)$ suy ra: *Trong một tam giác, ứng với góc lớn hơn là đường phân giác trong bé hơn.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/515/figures/fig-04-h2.svg' | relative_url }}" alt="Hình 2: Chứng minh Jylbert và Mac Donnell">
  <figcaption>Hình 2</figcaption>
</figure>

*Chứng minh hình học (G. Jylbert & D. Mac Donnell, 1963):* Với $\widehat{ABC} > \widehat{ACB}$, lấy $P \in CE$ sao cho $\widehat{DBP} = \frac{1}{2}\widehat{ACB}$ (Hình 2). Tứ giác $BPDC$ nội tiếp và $\widehat{DCB} < \widehat{PBC} \implies BD < CP < CE$.

**Bài toán 1.** *Hai đường phân giác trong $BD, CE$ của $\triangle ABC$ cắt $(ABC)$ tại $M, N$. Xác định $\triangle ABC$ biết $BM = CN$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/515/figures/fig-04-h3.svg' | relative_url }}" alt="Hình 3: Bài toán 1 với BM = CN">
  <figcaption>Hình 3</figcaption>
</figure>

*Lời giải.* Đặt $\widehat{ABC} = \alpha, \; \widehat{ACB} = \beta$ (Hình 3). Theo định lý sin: $BM = 2R\sin\left(\beta + \frac{\alpha}{2}\right)$ và $CN = 2R\sin\left(\alpha + \frac{\beta}{2}\right)$. Từ $BM = CN$ suy ra $AB = AC$ hoặc $\widehat{BAC} = 60^\circ$.

**Bài toán 2.** *Hai đường phân giác trong $BD, CE$ của $\triangle ABC$ cắt $(ABC)$ tại $M, N$. Xác định $\triangle ABC$ biết $DM = EN$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/515/figures/fig-04-h4.svg' | relative_url }}" alt="Hình 4: Bài toán 2 với DM = EN">
  <figcaption>Hình 4</figcaption>
</figure>

*Lời giải.* Giả sử phản chứng $AB < AC \implies \widehat{ABC} > \widehat{ACB} \; (3) \implies MC > NB$. Lấy $F \in MC$ sao cho $MF = NB$ (Hình 4). Khi đó $\triangle ENB = \triangle DMF$ (c.g.c) $\implies \widehat{NEB} = \widehat{MDF} < \widehat{MDC} \implies \widehat{ABC} < \widehat{ACB}$, mâu thuẫn với $(3)$. Vậy $AB = AC$.

**Bài toán 2a.** *Hai đường phân giác trong $BE, CF$ của $\triangle ABC$ cắt $(ABC)$ tại $M, N$. Chứng minh $EM > FN \iff AB < AC$.*

**Bài toán 3.** *Hai đường phân giác trong $BD, CE$ của $\triangle ABC$ cắt nhau tại $I$. Xác định $\triangle ABC$ biết $ID = IE$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/515/figures/fig-04-h5.svg' | relative_url }}" alt="Hình 5: Bài toán 3 với ID = IE">
  <figcaption>Hình 5</figcaption>
</figure>

*Lời giải.* Nếu $AD = AE$ thì $\triangle AID = \triangle AIE \implies AB = AC$. Nếu $AD < AE$, lấy $F \in AE$ sao cho $AD = AF$ (Hình 5), suy ra $IF = ID = IE$ và $ADIE$ nội tiếp $\implies \widehat{BAC} = 60^\circ$.

**Bài toán 4.** *Chứng minh nếu $BD + BE = CD + CE$ thì $\triangle ABC$ cân tại $A$.*

*Lời giải.* Viết lại $BD - CE = CD - BE$:
$$\frac{2a}{(a+b)(a+c)}\left[bc\left(\cos\frac{B}{2} - \cos\frac{C}{2}\right) + a\left(c\cos\frac{B}{2} - b\cos\frac{C}{2}\right)\right] = \frac{a}{(a+b)(a+c)}(b-c)(a+b+c). \tag{4}$$
So sánh dấu hai vế khi $c > b$ và $c < b$ đều dẫn đến mâu thuẫn, suy ra $b = c$.

**Bài toán 5 (IMO 2001).** *Tính các góc $B, C$ của $\triangle ABC$ biết $\widehat{ABC} = 60^\circ$ và $BC + CD = BE + EC$.*

*Lời giải.* Biến đổi $a + \frac{ab}{a+c} = \frac{ac}{a+b} + \frac{2ab\cos\frac{C}{2}}{a+b}$ kết hợp $(a+b)^2 - c^2 = 4ab\cos^2\frac{C}{2}$ thu được $\left(1 - 2\cos\frac{C}{2}\right)\left(c - 2a\cos\frac{C}{2}\right) = 0$. Do $\widehat{ABC} = 60^\circ$ nên $c = 2a\cos\frac{C}{2} \implies \widehat{C} = 2\widehat{A}$, suy ra $\widehat{A} = 40^\circ, \; \widehat{C} = 80^\circ$.

## II. Bài toán Napoléon

**Bài toán 6 (Định lý Napoléon).** *Dựng về phía ngoài $\triangle ABC$ các tam giác đều $BCD, CAE, ABF$ có tâm $O_1, O_2, O_3$. Khi đó $\triangle O_1O_2O_3$ là tam giác đều.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/515/photos/photo-napoleon.webp' | relative_url }}" alt="Napoléon Bonaparte (1769–1821)">
  <figcaption>Napoléon Bonaparte (1769–1821)</figcaption>
</figure>

**a) Hình học thuần túy:**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/515/figures/fig-04-h6.svg' | relative_url }}" alt="Hình 6: Định lý Napoléon">
  <figcaption>Hình 6</figcaption>
</figure>

Khi các góc $\triangle ABC$ nhỏ hơn $120^\circ$, các đường tròn ngoại tiếp $BCD, CAE, ABF$ đồng quy tại $M$ với $\widehat{BMC} = \widehat{CMA} = \widehat{AMB} = 120^\circ$ (Hình 6). Gọi $H, I, K$ là giao điểm của $O_2O_3, O_3O_1, O_1O_2$ với $AM, BM, CM$. Tứ giác $MHO_3I$ nội tiếp nên $\widehat{O_1O_3O_2} = 180^\circ - \widehat{AMB} = 60^\circ$. Tương tự $\widehat{O_3O_2O_1} = 60^\circ$, suy ra $\triangle O_1O_2O_3$ đều. Các trường hợp góc $\ge 120^\circ$ xét tương tự.

**b) Phép biến hình:** Xét các phép quay $Q_3(O_3; -120^\circ), \; Q_2(O_2; -120^\circ), \; Q_1(O_1; 60^\circ)$. Ta có $Q_2 \circ Q_3 = Q_1$, suy ra $(O_3O_1, O_3O_2) = (O_3O_1, O_2O_3) = 60^\circ$.

**c) Lượng giác:** Áp dụng định lý côsin cho $\triangle O_2AO_3$ với $O_2A = \frac{b}{\sqrt{3}}, \; O_3A = \frac{c}{\sqrt{3}}, \; \widehat{O_2AO_3} = 60^\circ + A$:
$$O_2O_3^2 = O_1O_2^2 = O_1O_3^2 = \frac{1}{6}\left(a^2 + b^2 + c^2 + 4\sqrt{3}S_{\triangle ABC}\right).$$

**d) Tọa độ:**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/515/figures/fig-04-h7.svg' | relative_url }}" alt="Hình 7: Chứng minh Định lý Napoléon bằng tọa độ">
  <figcaption>Hình 7</figcaption>
</figure>

Chọn $O \equiv B, \; A(c; 0), \; C(x_0; y_0)$ (Hình 7), tính trực tiếp tọa độ $O_1, O_2$ và thu được cùng biểu thức $O_1O_2^2 = \frac{1}{6}(a^2 + b^2 + c^2 + 4\sqrt{3}S_{\triangle ABC})$.

### 2.3. Một số kết quả tương tự

**Bài toán 7.** *Dựng về phía ngoài tứ giác $ABCD$ các hình vuông tâm $O_1, O_2, O_3, O_4$. Chứng minh $O_1O_3 = O_2O_4$ và $O_1O_3 \perp O_2O_4$.*

**Bài toán 8.** *Dựng về phía ngoài hình bình hành $ABCD$ các hình vuông tâm $O_1, O_2, O_3, O_4$. Chứng minh $O_1O_2O_3O_4$ là hình vuông.*

**Bài toán 9.** *Dựng về phía ngoài tứ giác $ABCD$ các tam giác cân $AO_1B, BO_2C, CO_3D, DO_4A$ với góc ở đáy lần lượt là $\alpha, \beta, \alpha, \beta$ ($\alpha + \beta = 90^\circ$). Chứng minh $O_1O_3 \perp O_2O_4$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/515/figures/fig-04-h8.svg' | relative_url }}" alt="Hình 8: Bài toán 9 về tứ giác ABCD và các tam giác cân">
  <figcaption>Hình 8</figcaption>
</figure>

*Lời giải.* Đặt $AB = a, BC = b, CD = c, DA = d$ (Hình 8). Áp dụng định lý côsin:
$$O_1O_2^2 + O_3O_4^2 = \frac{a^2 + c^2}{4\cos^2\alpha} + \frac{b^2 + d^2}{4\cos^2\beta} + \frac{1}{\cos\alpha\cos\beta}S_{ABCD} = O_1O_4^2 + O_2O_3^2 \implies O_1O_3 \perp O_2O_4.$$

**Bài toán 10.** *Dựng về phía ngoài tứ giác $ABCD$ các tam giác đều $ABM, BCE, CDN, DAF$ có tâm $O_1, O_2, O_3, O_4$. Chứng minh $O_1O_3 \perp EF$ và $O_2O_4 \perp MN$.*

## Bài tập đề nghị

1. $K$ nằm trên phân giác trong $AD$ của $\triangle ABC$; $BK, CK$ cắt $AC, AB$ tại $E, F$. Chứng minh $\triangle ABC$ cân tại $A \iff BE = CF$.
2. $AD, BE, CF$ là các phân giác trong $\triangle ABC$. Chứng minh $\triangle ABC$ đều $\iff 4S_{\triangle DEF} = S_{\triangle ABC}$.
3. $AD, BE, CF$ cắt $(ABC)$ tại $M, N, P$. Chứng minh $\triangle ABC$ đều $\iff \frac{AD}{AM} + \frac{BE}{BN} + \frac{CF}{CP} = \frac{9}{4}$.
4. $AD, BE, CF$ là các phân giác trong của $\triangle ABC$ không cân. Chứng minh nếu $\triangle DEF$ cân tại $D$ thì $\widehat{A} > 90^\circ$.
5. $\triangle ABC$ cân tại $A$, phân giác trong $AD, BE$, $K$ là tâm $(ADC)$. Tính $\widehat{A}$ biết $\widehat{BEK} = 45^\circ$.
6. Chia ba các cạnh $\triangle ABC$ bởi $M, N; P, Q; R, S$ và dựng phía ngoài các tam giác đều $MND, PQE, RSF$. Chứng minh $\triangle DEF$ đều.
7. Dựng phía ngoài $\triangle ABC$ các tam giác đều $CAE, ABF$ tâm $M, N$; $I, J$ đối xứng $M, N$ qua $AC, AB$. Tính $IJ^2$ theo $a, b, c, S$ và chứng minh $a^2 + b^2 + c^2 \ge 4\sqrt{3}S + (a-b)^2 + (b-c)^2 + (c-a)^2$.
8. Giải chi tiết Bài toán 7 và Bài toán 10.
9. Dựng phía ngoài $\triangle ABC$ các tam giác đều $BCD, CAE, ABF$. Chứng minh $AD, BE, CF$ đồng quy tại $M$, ba đường tròn ngoại tiếp đồng quy tại $N$, và $M \equiv N$.
10. Dựng phía ngoài $\triangle ABC$ các tam giác $ABD, BCE, CAF$ cân tại $D, E, F$ và đồng dạng. Chứng minh $AE, BF, CD$ đồng quy.
