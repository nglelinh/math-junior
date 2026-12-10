---
layout: thtt_article
title: "Hình phỏng lăng trụ và công thức thể tích của nó"
slug: "05-hinh-phong-lang-tru-va-cong-thuc-the-tich"
section: "Tìm hiểu sâu thêm toán học phổ thông"
category: "Tìm hiểu sâu thêm toán học phổ thông"
author: "Quốc Trinh"
issue: 108
month: "5–6"
year: 1979
magazine_pages: "10–13"
pages: "10–13"
lang: vi
permalink: /thtt/108/05-hinh-phong-lang-tru-va-cong-thuc-the-tich/
prev_url: /thtt/108/04-de-ra-ky-nay-108/
next_url: /thtt/108/06-phuong-trinh-dai-so-va-ung-dung-chung-minh-so-vo-ti/
---

Trong môn hình học không gian ở trường phổ thông hiện nay, các bạn được học về các hình lăng trụ, hình chóp, hình chóp cụt và cách tính thể tích từng hình đó. Nay ta hãy nghiên cứu một loại khối đa diện lồi nữa: *hình phỏng lăng trụ* mà tính chất của nó và do đó công thức thể tích của nó rất tổng quát, giúp ta suy lại được công thức thể tích các hình lăng trụ, hình chóp, hình chóp cụt và tìm tiếp thể tích một số loại hình, khối hay gặp trong thực tế: hình cái nêm, hình cái nêm cụt, hình đống cát...

## §1. Định nghĩa

Hình phỏng lăng trụ là hình đa diện lồi mà tất cả các đỉnh của nó nằm trong hai mặt phẳng song song.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/108/figures/fig-05-h1.svg' | relative_url }}" alt="Hình 1: Hình phỏng lăng trụ ABCD.EFGHK nằm giữa hai mặt phẳng song song (S) và (T) cùng thiết diện trung bình LMNPQR trong mặt phẳng (V)">
  <figcaption>Hình 1</figcaption>
</figure>

Trong hình 1 ta có hình phỏng lăng trụ $ABCD.EFGHK$.

Từ định nghĩa ta suy ra:

1. Các mặt bên của hình phỏng lăng trụ là hình tam giác hay hình tứ giác.
2. Mặt bên tứ giác của hình phỏng lăng trụ là hình thang hay đặc biệt là hình bình hành.
3. Hình lăng trụ, hình chóp, hình chóp cụt là những *dạng đặc biệt* của loại hình phỏng lăng trụ.

## §2. Vài yếu tố khác của hình phỏng lăng trụ

Hai mặt của hình phỏng lăng trụ nằm trong hai mặt phẳng song song $(S)$ và $(T)$ chứa các đỉnh của hình phỏng lăng trụ là hai đáy của hình phỏng lăng trụ (h. 1).

Khoảng cách giữa hai mặt phẳng song song đó bằng đường cao của nó.

Mặt phẳng $(V)$ song song và cách đều hai mặt phẳng song song chứa hai đáy của hình phỏng lăng trụ sẽ tạo ra *thiết diện trung bình* của hình phỏng lăng trụ.

Trong h. 1 thiết diện trung bình của hình phỏng lăng trụ $ABCD.EFGHK$ là hình đa giác $LMNPQR$.

## §3. Tính thể tích của hình phỏng lăng trụ

Lấy điểm $O$ bất kỳ nằm trong thiết diện trung bình $LMNPQR$ và nối $O$ với tất cả các đỉnh của hình phỏng lăng trụ ta sẽ tạo được các hình chóp có đỉnh chung là $O$ và các đáy là hai đáy và các mặt bên của hình phỏng lăng trụ:

$$O.ABCD, \quad O.EFGHK, \quad O.AEK, \quad O.ADK, \quad O.DKH, \dots$$

Tổng thể tích tất cả các hình chóp này bằng thể tích hình phỏng lăng trụ.

Nếu gọi diện tích đáy trên, diện tích đáy dưới và đường cao của hình phỏng lăng trụ lần lượt là $s_1$, $s_2$ và $h$ thì thể tích hình chóp $O.ABCD$ bằng $s_1 h / 6$ và thể tích hình chóp $O.EFGHK$ bằng $s_2 h / 6$.

Nay ta hãy tính thể tích của hình chóp $O.DHK$ có đỉnh $O$ và đáy là một mặt bên của hình phỏng lăng trụ (mặt bên $DHK$, h. 2).

Kéo dài $DO$ một đoạn bằng $DO$ thì có $D'$ nằm trong mặt phẳng $(T)$ chứa đáy dưới (vì $O$ nằm trong thiết diện trung bình). Nếu đặt diện tích tam giác $OLM$ nằm trong thiết diện trung bình là $s$ thì diện tích hình tam giác $D'HK$ bằng $4s$ (vì $D'HK$ là hình vị tự của $OLM$ trong phép vị tự tâm $D$ tỷ số là $2$).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/108/figures/fig-05-h2.svg' | relative_url }}" alt="Hình 2: Hình chóp D.D'HK với thiết diện trung bình OLM song song đáy">
  <figcaption>Hình 2</figcaption>
</figure>

Thể tích của hình chóp $D.D'HK$ là:

$$v_{D.D'HK} = \frac{4sh}{3}.$$

Thể tích của hình chóp $O.D'HK$ là:

$$v_{O.D'HK} = \frac{2sh}{3}.$$

Vậy thể tích của hình chóp $O.DHK$ cần tìm là:

$$v_{O.DHK} = \frac{4sh}{3} - \frac{2sh}{3} = \frac{2sh}{3}.$$

Từ đó suy ra rằng: tổng thể tích tất cả các hình chóp có chung đỉnh $O$ và có các đáy là các mặt bên của hình phỏng lăng trụ sẽ bằng: $\dfrac{2}{3}$ diện tích thiết diện trung bình $\times h$.

Nếu đặt diện tích thiết diện trung bình của hình phỏng lăng trụ là $s_0$ thì cuối cùng thể tích $v$ của hình phỏng lăng trụ bằng:

$$v = \frac{s_1 h}{6} + \frac{s_2 h}{6} + \frac{2s_0 h}{3}$$

hay

$$v = \frac{1}{6}h\,(s_1 + 4s_0 + s_2) \tag{1}$$

trong đó $h$ là đường cao, $s_1$, $s_0$, $s_2$ lần lượt là diện tích đáy trên, diện tích thiết diện trung bình và diện tích đáy dưới của hình phỏng lăng trụ.

## §4. Đặc biệt hóa hình phỏng lăng trụ

**1)** Khi đáy trên của nó suy biến thành một điểm, ta có *hình chóp*. Khi ấy $s_1 = 0$, $s_0 = \dfrac{1}{4}s_2$ nên thay vào $(1)$ ta có thể tích của hình chóp là:

$$v_{\text{chóp}} = \frac{1}{6}h\left(4 \cdot \frac{1}{4}s_2 + s_2\right) = \frac{1}{6}h \cdot 2s_2 \implies v_{\text{chóp}} = \frac{1}{3}hs_2$$

($h$: đường cao, $s_2$: diện tích đáy hình chóp).

**2)** Khi hai đáy của hình phỏng lăng trụ bằng nhau và các cạnh bên của nó song song với nhau ta sẽ có *hình lăng trụ*.

Khi ấy $s_1 = s_2 = s_0$ nên thay vào $(1)$ ta có thể tích của hình lăng trụ là:

$$v_{\text{lăng trụ}} = \frac{1}{6}h\,(s_1 + 4s_1 + s_1) = \frac{1}{6}h \cdot 6s_1 \implies v_{\text{lăng trụ}} = hs_1$$

($h$: đường cao, $s_1$: diện tích đáy lăng trụ).

**3)** Khi hai đáy của hình phỏng lăng trụ vị tự với nhau (các cạnh bên của nó đồng quy tại tâm vị tự) ta sẽ có *hình chóp cụt*.

Khi ấy $s_0 = \left(\dfrac{\sqrt{s_1} + \sqrt{s_2}}{2}\right)^2$ nên thay vào $(1)$, ta có:

$$v_{\text{chóp cụt}} = \frac{1}{3}h\left(s_1 + \sqrt{s_1 s_2} + s_2\right)$$

($s_1, s_2$ là diện tích hai đáy; $h$: đường cao của hình chóp cụt).

## §5. Tìm thêm công thức thể tích một vài hình, khối hay gặp

**1)** Nếu một trong hai đáy của hình phỏng lăng trụ suy biến thành một đoạn thẳng, đáy còn lại là hình thang thì ta có *hình cái nêm* (h. 3).

Trong hình 3, đoạn thẳng $KL$ song song với hình thang đáy $ABCD$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/108/figures/fig-05-h3.svg' | relative_url }}" alt="Hình 3: Hình cái nêm đáy hình thang ABCD, cạnh trên KL, thiết diện trung bình MNPQ và thiết diện thẳng EFG">
  <figcaption>Hình 3</figcaption>
</figure>

Ta hãy vận dụng công thức thể tích hình phỏng lăng trụ để tính thể tích hình cái nêm.

Dựng mặt phẳng vuông góc với các cạnh $AD$, $BC$, $KL$ của hình cái nêm ta có thiết diện thẳng $EFG$ và gọi diện tích của thiết diện thẳng này là $s$, đường cao hình cái nêm $FH = h$. Đặt $AD = a$, $BC = b$, $KL = c$.

Vận dụng công thức thể tích hình phỏng lăng trụ $(1)$ thì thể tích hình cái nêm bằng:

$$v = \frac{1}{6}h\,(0 + 4s_0 + s_2)$$

($MNPQ$ là thiết diện trung bình):

$$v = \frac{1}{6}h\left(4 \cdot \frac{\dfrac{a+c}{2} + \dfrac{b+c}{2}}{2}\,G'E' + \frac{a+b}{2}\,GE\right),$$

trong đó $GE$ vuông góc với $AD$, $BC$ nên là đường cao của hình thang đáy $ABCD$; $G'E'$ là đường cao của thiết diện trung bình (cũng là hình thang) nên $2G'E' = GE$.

Vậy:

$$v = \frac{1}{3}(a + b + c)\frac{h \cdot GE}{2}$$

tức

$$v = \frac{1}{3}(a + b + c) \cdot s.$$

**2)** Nay ta tìm thể tích của hình phỏng lăng trụ mà hai đáy là hai hình chữ nhật có các cạnh tương ứng song song mà ta gọi là *hình nêm cụt đặc biệt* hoặc *hình đống cát* (h. 4). Hình $ABCD.A'B'C'D'$ có các đáy $ABCD$, $A'B'C'D'$ là hai hình chữ nhật và $AD \parallel A'D'$, $AB \parallel A'B'$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/108/figures/fig-05-h4.svg' | relative_url }}" alt="Hình 4: Hình nêm cụt đặc biệt hay hình đống cát ABCD.A'B'C'D' có hai đáy là hai hình chữ nhật song song">
  <figcaption>Hình 4</figcaption>
</figure>

Đặt $AD = a$, $AB = b$, $A'D' = a'$, $A'B' = b'$ và chiều cao của $ABCD.A'B'C'D'$ là $h$.

Vận dụng công thức thể tích hình phỏng lăng trụ $(1)$ thì thể tích của hình nêm cụt hoặc của hình đống cát là:

$$\begin{aligned}
v &= \frac{1}{6}h\left(a'b' + 4\frac{a + a'}{2} \cdot \frac{b + b'}{2} + ab\right) \\
&= \frac{1}{6}h\,(a'b' + ab + a'b + ab' + a'b' + ab),
\end{aligned}$$

tức

$$v = \frac{1}{6}h\,(2a'b' + 2ab + ab' + a'b).$$

Như vậy là sau khi đã nghiên cứu thể tích của hình phỏng lăng trụ (mà các hình lăng trụ, hình chóp, hình chóp cụt là những dạng đặc biệt của nó) ta suy lại được công thức thể tích các hình lăng trụ, hình chóp, hình chóp cụt và tìm thêm được thể tích của hình cái nêm, hình đống cát (cũng là những dạng đặc biệt của hình phỏng lăng trụ).

Công thức thể tích của hình phỏng lăng trụ:

$$v = \frac{1}{6}h\,(s_1 + 4s_0 + s_2)$$

được gọi là công thức *Tômát Simsơn*, tên nhà toán học người Anh (1710 – 1761).

Công thức đó quả có tính chất tổng quát và thực tế.
