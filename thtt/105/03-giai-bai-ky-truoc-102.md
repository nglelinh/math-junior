---
layout: thtt_article
title: "Giải bài kỳ trước (Bài 1/102 – Bài 10/102)"
slug: "03-giai-bai-ky-truoc-102"
section: "Giải bài kỳ trước"
issue: 105
month: "11–12"
year: 1978
magazine_pages: "5–9"
lang: vi
permalink: /thtt/105/03-giai-bai-ky-truoc-102/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/105/photos/giai-bai-ky-truoc.webp' | relative_url }}" alt="Minh họa tiêu đề chuyên mục Giải bài kỳ trước">
  <figcaption>Tiêu đề chuyên mục Giải bài kỳ trước (THTT Số 105, tr. 5)</figcaption>
</figure>

## Bài 1/102

**Đề bài.** Tìm $a$ và $b$ để $\overline{1980ab}$ là một số chính phương. Chứng minh rằng không tồn tại số chính phương dạng $\overline{1978cd}$.

**Lời giải.** Rất nhiều bạn giải theo cách sau đây:

Ta nhận thấy $00 \le \overline{ab} \le 99$, hay

$$198000 \le \overline{1980ab} \le 198099.$$

Nhưng

$$(444)^2 = 197136 < 198000 \tag{1}$$

$$(446)^2 = 198916 > 198099 \tag{2}$$

nên $(444)^2 < \overline{1980ab} < (446)^2$. Từ đó có:

$$\overline{1980ab} = (445)^2 = 198025. \tag{3}$$

Nghĩa là để $\overline{1980ab}$ là số chính phương thì $a = 2$ và $b = 5$.

Ta cũng thấy $00 \le \overline{cd} \le 99$, hay

$$197800 \le \overline{1978cd} \le 197899. \tag{4}$$

Kết hợp (4) với (1) và (3) ta có:

$$(444)^2 < \overline{1978cd} < (445)^2.$$

Nghĩa là $\overline{1978cd}$ không thể là số chính phương.

*L. H.*

## Bài 2/102

**Đề bài.** Chứng minh rằng tồn tại vô số số tự nhiên $n$ sao cho trong dạng thập phân của $5^n$ có ít nhất $2000$ chữ số $0$ đứng kề nhau.

**Lời giải** *(của các bạn Vũ Đức Hiền và Nguyễn Thế Ninh, Hà Nội).* Ta xét tập hợp vô hạn số tự nhiên $n$ dạng: $n = p \cdot 2^{8000} + 8000$ ($p$ tự nhiên).

Ta sẽ chứng minh rằng nếu $n$ có dạng trên thì $5^{n - 8000} - 1 \;\vdots\; 2^{8000}$.

Thật vậy:

$$\begin{aligned}
5^{n - 8000} - 1 &= 5^{p \cdot 2^{8000}} - 1 \\
&= \left(5^{p \cdot 2^{7999}} + 1\right)\left(5^{p \cdot 2^{7999}} - 1\right) = \dots \\
&= \left(5^{p \cdot 2^{7999}} + 1\right)\left(5^{p \cdot 2^{7998}} + 1\right) \times \left(5^{p \cdot 2^{7997}} + 1\right)\dots(5^p + 1)(5^p - 1).
\end{aligned}$$

Tích trên có $8001$ thừa số đều là số chẵn do đó $(5^{n - 8000} - 1) \;\vdots\; 2^{8000}$.

Từ đó suy ra $5^n - 5^{8000} \;\vdots\; 10^{8000}$, nghĩa là hiệu $5^n - 5^{8000}$ tận cùng bằng $8000$ chữ số $0$.

Mặt khác $5^4 = 625 < 10^3$ nên $5^{8000} < 10^{6000}$. Do đó $5^{8000}$ có không quá $6000$ chữ số. Vậy trong dạng thập phân của $5^n$ có ít nhất $2000$ chữ số $0$ đứng kề nhau.

*L. H.*

## Bài 3/102

**Đề bài.** Cho tam giác $ABC$ có diện tích bằng $S$. $A_1, B_1, C_1$ tương ứng là trung điểm của các cạnh $BC, CA$ và $AB$. Gọi $K, L, M$ là các điểm chạy trên các đoạn $AB_1, BC_1$ và $CA_1$ tương ứng. Gọi $S^*$ là diện tích phần chung của hai tam giác $A_1B_1C_1$ và $KLM$. Tìm giá trị lớn nhất và nhỏ nhất của $S^*$.

**Lời giải.** Dễ thấy rằng giá trị lớn nhất của $S^*$ bằng $S/4$, khi $K, L, M$ trùng với ba đỉnh của tam giác $ABC$ hoặc tam giác $A_1B_1C_1$.

Bây giờ ta sẽ tìm giá trị nhỏ nhất của $S^*$.

Vì $PB_1 \parallel EC$ và do $MC \le EM$ nên ta có $QB_1 \le PQ$. Từ đó suy ra

$$S(\triangle RQB_1) \le S(\triangle RPQ) \tag{1}$$

(trong đó $S$ dùng để chỉ diện tích).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/105/figures/fig-03-b3.svg' | relative_url }}" alt="Hình minh họa Bài 3/102: Phần chung của tam giác A1B1C1 và tam giác KLM">
  <figcaption>Hình minh họa Bài 3/102</figcaption>
</figure>

Tương tự ta có:

$$S(\triangle TSA_1) \le S(\triangle TSR) \tag{2}$$

$$S(\triangle PIC_1) \le S(\triangle PIT) \tag{3}$$

Cộng vế với vế ba bất đẳng thức (1), (2), (3) ta được

$$S(\triangle A_1B_1C_1) - S^* \le S^* - S(\triangle PRT)$$

hay $S(\triangle A_1B_1C_1) \le 2S^*$, suy ra

$$S^* \ge \frac{S(\triangle A_1B_1C_1)}{2} = \frac{S}{8}.$$

Giá trị nhỏ nhất của $S^*$ bằng $S/8$ khi một đỉnh của tam giác $KLM$ trùng với một đỉnh của tam giác $ABC$ và một đỉnh khác trùng với trung điểm cạnh đối diện với đỉnh kể trên của tam giác $ABC$.

*L. H.*

## Bài 4/102

**Đề bài.** Cho ba điểm $A, B, C$ không thẳng hàng có $CA = CB$, đường thẳng $d$ biến thiên đi qua $C$. Trên $d$ tìm điểm $M$ sao cho $MA + MB$ nhỏ nhất. Tìm quỹ tích của $M$.

**Lời giải.**

1) *Phần thuận.* Xét hai trường hợp.

a) Khi $d$ cắt $AB$. Trong trường hợp này điểm $M$ thỏa mãn điều kiện đã cho chính là giao điểm của $d$ và $AB$. Vậy $M$ chạy trên đoạn $AB$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/105/figures/fig-03-b4.svg' | relative_url }}" alt="Hình minh họa Bài 4/102: Đường tròn tâm C bán kính CB và điểm M">
  <figcaption>Hình minh họa Bài 4/102</figcaption>
</figure>

b) Khi $d$ không cắt $AB$. Giả sử $d$ cố định. Lấy $B'$ đối xứng với $B$ qua $d$. Khi đó $MA + MB = MA + MB'$ và do $A$ và $B'$ nằm về hai phía của $d$ nên tổng này nhỏ nhất khi và chỉ khi ba điểm $A, M, B'$ thẳng hàng, hay $M$ là giao điểm của $d$ với $AB'$.

Khi $d$ thay đổi thì $B'$ cũng thay đổi. Nhưng do $CB = CB'$ nên $B'$ luôn nằm trên đường tròn tâm $C$ bán kính $CB$. Vì ta chỉ xét trường hợp $d$ không cắt $AB$, nên $B'$ chỉ chạy trên cung lớn $\overparen{AB}$ của đường tròn. Do đó $\widehat{AB'B}$ không đổi và bằng nửa góc ở tâm $\widehat{ACB}$. Mặt khác, tam giác $MBB'$ là tam giác cân, nên $\widehat{AMB} = 2\widehat{MB'B} = \widehat{ACB}$. Vậy $M$ nhìn đoạn $AB$ dưới một góc bằng góc $\widehat{ACB}$ không đổi. Do đó $M$ nằm trên cung $\overparen{ACB}$ của đường tròn ngoại tiếp tam giác $ABC$.

Như vậy điểm $M$ chạy trên đoạn $AB$ và cung $\overparen{ACB}$.

2) *Phần đảo.* Lấy điểm $M$ bất kỳ trên $AB$ hoặc cung $\overparen{ACB}$. Gọi $d$ là đường thẳng qua $C$ và $M$. Ta sẽ chứng minh $MA + MB$ là nhỏ nhất so với mọi điểm $M'$ khác thuộc $d$.

Thật vậy, nếu $M$ nằm trên $AB$, thì $MA + MB = AB$ là nhỏ nhất, vì đối với mọi điểm $M'$ khác thì $M'A + M'B > AB$ (tổng độ dài hai cạnh của tam giác $M'AB$ lớn hơn độ dài của cạnh còn lại). Nếu $M$ thuộc cung $\overparen{ACB}$, lấy $B'$ đối xứng với $B$ qua $d$. Ta có $A, M, B'$ thẳng hàng (vì $\widehat{AMB} = 2\widehat{AB'B}$). Ta có $MA + MB$ ($= MA + MB' = AB'$) nhỏ nhất, bởi vì đối với các điểm $M'$ khác thuộc $d$, $M'A + M'B = M'A + M'B' > AB'$ (theo tính chất của tam giác $M'AB'$).

Vậy quỹ tích của điểm $M$ là đoạn $AB$ và cung $\overparen{ACB}$.

*Nhận xét.* Đa số bạn đọc gửi bài đều giải theo cách trên, trong đó nhiều bạn ở Thanh Hóa, ĐHSP Việt Bắc và Hải Phòng có lời giải tốt.

*C. T.*

## Bài 5/102

**Đề bài.** Chứng minh rằng với mọi số tự nhiên $n$, ta đều có

$$\sqrt[n]{n} < 1 + \frac{1}{\sqrt{n}}.$$

**Lời giải.** Bằng cách kiểm tra trực tiếp, ta thấy rằng bất đẳng thức đúng khi $n = 1, 2, 3$. Chẳng hạn:

$$\left(1 + \frac{1}{\sqrt{3}}\right)^3 = 1 + \frac{3}{\sqrt{3}} + \frac{3}{3} + \frac{1}{3\sqrt{3}} > 3.$$

Vậy $\sqrt[3]{3} < 1 + 1/\sqrt{3}$.

Với $n \ge 4$, áp dụng bất đẳng thức Côsi cho $n$ số (không bằng nhau) sau đây:

$$\frac{\sqrt{n}}{2},\quad \frac{\sqrt{n}}{2},\quad 2,\quad 2,\quad \underbrace{1, 1, \dots, 1}_{n - 4 \text{ số}}$$

ta được

$$\sqrt[n]{n} < \frac{\sqrt{n} + 4 + (n - 4)}{n} = 1 + \frac{1}{\sqrt{n}} \quad (\text{đ.p.c.m.}).$$

*Nhận xét.* Trên đây là cách giải của đa số các bạn gửi bài cũng như của tác giả. Ngoài ra có một số bạn chứng minh bất đẳng thức trên bằng cách này hay cách khác, nhưng do thiếu chú ý nên đã đi đến những kết luận không chính xác, có khi sai.

*C. T.*

## Bài 6/102

**Đề bài.** Tìm tất cả các cặp số $(x, y)$ thỏa mãn các điều kiện sau:

$$\begin{aligned}
y^6 + y^3 + 2x^2 &= \sqrt{xy - x^2y^2}, \tag{*} \\
4xy^3 + y^3 + \frac{1}{2} &\ge 2x^2 + \sqrt{1 + (2x - y)^2}. \tag{**}
\end{aligned}$$

**Lời giải.** Điều kiện: $xy - x^2y^2 \ge 0$ hay $0 \le xy \le 1$.

Ta có:

$$xy - x^2y^2 = -\left(x^2y^2 - xy + \frac{1}{4}\right) + \frac{1}{4} = -\left(xy - \frac{1}{2}\right)^2 + \frac{1}{4} \le \frac{1}{4},$$

hay $\sqrt{xy - x^2y^2} \le 1/2$.

Từ đây và từ (*) ta suy ra:

$$\frac{1}{2} \ge y^6 + y^3 + 2x^2. \tag{***}$$

Cộng từng vế của (**) và (***) ta được:

$$4xy^3 + 1 \ge y^6 + 4x^2 + \sqrt{1 + (2x - y)^2}$$

hay

$$1 - \sqrt{1 + (2x - y)^2} \ge (y^3 - 2x)^2.$$

Nhưng do $1 - \sqrt{1 + (2x - y)^2} \le 0$ và $(y^3 - 2x)^2 \ge 0$, nên ta có

$$1 - \sqrt{1 + (2x - y)^2} = (y^3 - 2x)^2 = 0,$$

hay

$$\begin{cases}
2x - y = 0, \\
y^3 - 2x = 0.
\end{cases}$$

Giải hệ phương trình này ta được: $y_1 = 0,\; y_2 = 1,\; y_3 = -1$ và tương ứng $x_1 = 0,\; x_2 = 1/2,\; x_3 = -1/2$. Thử lại ta thấy chỉ có cặp $(x, y) = (-1/2, -1)$ thỏa mãn điều kiện của bài toán.

*C. T.*

## Bài 7/102

**Đề bài.** Cho tứ diện $ABCD$ và một điểm $M$ ở trong nó. Gọi $A', B', C', D'$ lần lượt là giao điểm của các đường thẳng $AM, BM, CM, DM$ với các mặt tương ứng của tứ diện. Chứng minh rằng tổng $MA' + MB' + MC' + MD'$ không lớn hơn cạnh lớn nhất của tứ diện.

**Lời giải** *(của các bạn ở Hà Bắc, Thái Bình và nhiều bạn khác).*

Gọi thể tích của các tứ diện $ABCD, MBCD, MCDA, MDAB, MABC$ lần lượt là $V, V_1, V_2, V_3, V_4$, ta có $V_1/V = h_1/h = MA'/AA'$ trong đó $h_1, h$ là đường cao của các hình chóp $MBCD, ABCD$ tương ứng.

Vậy $MA' = AA' \cdot V_1/V$.

Nếu gọi $a$ là độ dài cạnh lớn nhất của tứ diện $ABCD$ thì $a$ chính là khoảng cách lớn nhất trong các khoảng cách giữa hai điểm bất kỳ của tứ diện.

Vậy $AA' \le a$, do đó

$$MA' \le a \cdot \frac{V_1}{V}.$$

Tương tự ta cũng có:

$$MB' \le a \cdot \frac{V_2}{V}, \qquad MC' \le a \cdot \frac{V_3}{V}, \qquad MD' \le a \cdot \frac{V_4}{V}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/105/figures/fig-03-b7.svg' | relative_url }}" alt="Hình minh họa Bài 7/102: Tứ diện ABCD và điểm M ở trong tứ diện">
  <figcaption>Hình minh họa Bài 7/102</figcaption>
</figure>

Cộng các bất đẳng thức trên ta được:

$$MA' + MB' + MC' + MD' \le a\,\frac{V_1 + V_2 + V_3 + V_4}{V} = a\,\frac{V}{V} = a \quad (\text{đ.p.c.m.}).$$

*T. T.*

## Bài 8/102

**Đề bài.** Trong không gian cho hai tứ diện $ABCD$ và $A'B'C'D'$. Gọi $G$ và $G'$ lần lượt là trọng tâm hai tứ diện này. Chứng minh rằng:

$$GG' \le \frac{AA' + BB' + CC' + DD'}{4}.$$

**Lời giải.**

*Cách 1* *(của các bạn lớp 8 chuyên toán Hải Hưng và Vĩnh Phú).* Theo đầu bài ta có các đẳng thức vectơ sau:

$$\begin{aligned}
\overrightarrow{GG'} &= \overrightarrow{GA} + \overrightarrow{AA'} + \overrightarrow{A'G'} \\
\overrightarrow{GG'} &= \overrightarrow{GB} + \overrightarrow{BB'} + \overrightarrow{B'G'} \\
\overrightarrow{GG'} &= \overrightarrow{GC} + \overrightarrow{CC'} + \overrightarrow{C'G'} \\
\overrightarrow{GG'} &= \overrightarrow{GD} + \overrightarrow{DD'} + \overrightarrow{D'G'}
\end{aligned}$$

Từ đó:

$$\overrightarrow{GG'} = \frac{1}{4}\left[\left(\overrightarrow{AA'} + \overrightarrow{BB'} + \overrightarrow{CC'} + \overrightarrow{DD'}\right) + \left(\overrightarrow{GA} + \overrightarrow{GB} + \overrightarrow{GC} + \overrightarrow{GD}\right) - \left(\overrightarrow{G'A'} + \overrightarrow{G'B'} + \overrightarrow{G'C'} + \overrightarrow{G'D'}\right)\right].$$

Do $G$ và $G'$ lần lượt là trọng tâm tứ diện $ABCD$ và $A'B'C'D'$ nên ta có:

$$\overrightarrow{GA} + \overrightarrow{GB} + \overrightarrow{GC} + \overrightarrow{GD} = \overrightarrow{G'A'} + \overrightarrow{G'B'} + \overrightarrow{G'C'} + \overrightarrow{G'D'} = \vec{0}.$$

Vì vậy

$$\overrightarrow{GG'} = \frac{\overrightarrow{AA'} + \overrightarrow{BB'} + \overrightarrow{CC'} + \overrightarrow{DD'}}{4},$$

hay

$$\left|\overrightarrow{GG'}\right| = \frac{\left|\overrightarrow{AA'} + \overrightarrow{BB'} + \overrightarrow{CC'} + \overrightarrow{DD'}\right|}{4} \le \frac{\left|\overrightarrow{AA'}\right| + \left|\overrightarrow{BB'}\right| + \left|\overrightarrow{CC'}\right| + \left|\overrightarrow{DD'}\right|}{4}$$

(dấu bằng xảy ra khi và chỉ khi các vectơ $\overrightarrow{AA'}, \overrightarrow{BB'}, \overrightarrow{CC'}, \overrightarrow{DD'}$ song song và cùng chiều), nghĩa là

$$GG' \le \frac{AA' + BB' + CC' + DD'}{4} \quad (\text{đ.p.c.m.})$$

(có dấu bằng khi và chỉ khi $AA' \parallel BB' \parallel CC' \parallel DD'$ và cùng chiều).

*Cách 2* *(của các bạn lớp 9N Hồng Quang, Hải Hưng).* Trước hết ta chứng minh bổ đề: Hai điểm $M$ và $M'$ lần lượt chia hai đoạn thẳng $AB$ và $A'B'$ theo cùng tỉ số $k$ thì

$$MM' \le \frac{AA' + k\,BB'}{k + 1}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/105/figures/fig-03-b8-1.svg' | relative_url }}" alt="Hình minh họa Bài 8/102 (Bổ đề): Đoạn thẳng MM' nối hai điểm chia cùng tỉ số k">
  <figcaption>Hình minh họa Bổ đề (Bài 8/102, Cách 2)</figcaption>
</figure>

Thật vậy, trên đoạn $AB'$ lấy điểm $N$ sao cho $AN/NB' = AM/MB = A'M'/M'B' = k$. Khi ấy ta có

$$\frac{MN}{BB'} = \frac{AM}{AB} = \frac{k}{k + 1} \quad \text{hay} \quad MN = \frac{k\,BB'}{k + 1}$$

và

$$\frac{NM'}{AA'} = \frac{B'M'}{B'A'} = \frac{1}{k + 1} \quad \text{hay} \quad NM' = \frac{AA'}{k + 1}.$$

Do đó

$$MM' \le MN + NM' = \frac{AA' + k\,BB'}{k + 1}.$$

Trở lại bài toán ban đầu: Gọi $G$ là trọng tâm tứ diện $ABCD$. $BG$ kéo dài cắt mặt phẳng $(ACD)$ tại $I$ ($I$ sẽ là trọng tâm tam giác này). $AI$ kéo dài cắt $CD$ tại $E$ ($E$ là điểm giữa của cạnh $CD$). Ta có các tỉ số:

$$\frac{BG}{GI} = 3, \qquad \frac{AI}{IE} = 2 \qquad \text{và} \qquad \frac{CE}{ED} = 1.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/105/figures/fig-03-b8-2.svg' | relative_url }}" alt="Hình minh họa Bài 8/102: Trọng tâm G của tứ diện ABCD">
  <figcaption>Hình minh họa trọng tâm tứ diện (Bài 8/102, Cách 2)</figcaption>
</figure>

Tương tự đối với tứ diện $A'B'C'D'$ ta có các điểm $G', I', E'$ và $B'G'/G'I' = 3$, $A'I'/I'E' = 2$ và $C'E'/E'D' = 1$.

Lần lượt áp dụng bổ đề trên:

- Với $E, E'$ trên đoạn $CD, C'D'$ và $k = 1$ ta có:

$$EE' \le \frac{CC' + DD'}{2}.$$

- Với $I, I'$ trên đoạn $AE, A'E'$ và $k = 2$ ta có:

$$II' \le \frac{AA' + 2EE'}{3} \le \frac{AA' + CC' + DD'}{3}.$$

- Với $G, G'$ trên đoạn $BI, B'I'$ và $k = 3$ ta có:

$$GG' \le \frac{BB' + 3II'}{4} \le \frac{BB' + AA' + CC' + DD'}{4} \quad (\text{đ.p.c.m.}).$$

*T. T.*

## Bài 9/102

**Đề bài.** Cho tam giác $ABC$ có các cạnh $a, b, c$ và các trung tuyến $m_a, m_b, m_c$. Chứng minh rằng

$$a + b + c < \frac{4}{3}(m_a + m_b + m_c).$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/105/figures/fig-03-b9.svg' | relative_url }}" alt="Hình minh họa Bài 9/102: Tam giác ABC với ba trung tuyến ma, mb, mc">
  <figcaption>Hình minh họa Bài 9/102</figcaption>
</figure>

**Lời giải.** Gọi $G$ là trọng tâm tam giác thì $GB + GC > BC$, tức là

$$\frac{2}{3}(m_b + m_c) > a. \tag{1}$$

Tương tự ta cũng có

$$\frac{2}{3}(m_c + m_a) > b, \tag{2}$$

$$\frac{2}{3}(m_a + m_b) > c. \tag{3}$$

Cộng (1), (2), (3) vế với vế ta được

$$\frac{4}{3}(m_a + m_b + m_c) > a + b + c \quad (\text{đ.p.c.m.}).$$

## Bài 10/102

**Đề bài.** Cho tứ giác ngoại tiếp $ABCD$ có diện tích không vượt quá $4$. Từ một điểm $M$ tùy ý trong tứ giác, hạ các đường vuông góc $MA_1, MB_1, MC_1, MD_1$ lần lượt xuống các cạnh $AB, BC, CD, DA$. Chứng minh rằng:

$$\min(MA_1, MB_1, MC_1, MD_1) \le 1.$$

**Lời giải** *(của các bạn ở Hải Hưng, Hà Nam Ninh và nhiều bạn khác).*

Gọi bán kính đường tròn nội tiếp tứ giác $ABCD$ là $r$, diện tích tứ giác là $S$, các cạnh là $a, b, c, d$ (với $a + c = b + d$). Khi đó ta có:

$$2S = bc\sin C + ad\sin A \le bc + ad$$

và

$$2S = ab\sin B + cd\sin D \le ab + cd.$$

Do đó

$$4S \le ab + cd + bc + ad = (a + c)(b + d) = (a + c)^2.$$

Mặt khác $S = \dfrac{1}{2}r(a + b + c + d) = r(a + c)$. Nên $4r \le a + c$, hay $4r^2 \le r(a + c) = S \le 4$. Từ đó suy ra $r \le 1$.

Ta lại có:

$$S = \frac{1}{2}(MA_1 \cdot a + MB_1 \cdot b + MC_1 \cdot c + MD_1 \cdot d) \ge \frac{1}{2}m(a + b + c + d) = m(a + c)$$

với $m = \min(MA_1, MB_1, MC_1, MD_1)$.

Do đó $S = r(a + c) \ge m(a + c)$, từ đây ta có $m \le r \le 1$, đó là điều cần chứng minh.

*T. T.*
