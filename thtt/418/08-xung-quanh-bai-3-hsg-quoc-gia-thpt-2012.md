---
layout: thtt_article
title: "Xung quanh bài 3 trong Kì thi chọn học sinh giỏi Quốc gia THPT năm 2012"
slug: "08-xung-quanh-bai-3-hsg-quoc-gia-thpt-2012"
section: "Bạn đọc tìm tòi"
author: "Nguyễn Văn Linh (SV K50 - TCNH ĐH Ngoại thương, Hà Nội)"
issue: 418
month: "04"
year: 2012
magazine_pages: "14–15, 28–29"
pages: "14–15, tiếp tr. 28–29"
lang: vi
permalink: /thtt/418/08-xung-quanh-bai-3-hsg-quoc-gia-thpt-2012/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/418/photos/header-ban-doc-tim-toi.webp' | relative_url }}" alt="Bạn đọc tìm tòi">
</figure>

Trong bài viết này chúng tôi đưa ra một cách chứng minh Bài 3 trong Kì thi chọn học sinh giỏi Quốc gia THPT năm 2012. Đồng thời khai thác bài toán này trong trường hợp tổng quát.

**BÀI TOÁN.** *Trong mặt phẳng, cho tứ giác lồi $ABCD$ nội tiếp đường tròn tâm $O$ và có các cặp cạnh đối không song song. Gọi $M, N$ tương ứng là giao điểm của các đường thẳng $AB$ và $CD$, $AD$ và $BC$. Gọi $P, Q, S, T$ tương ứng là giao điểm các đường phân giác trong của các cặp góc $\widehat{MAN}$ và $\widehat{MBN}$, $\widehat{MBN}$ và $\widehat{MCN}$, $\widehat{MCN}$ và $\widehat{MDN}$, $\widehat{MDN}$ và $\widehat{MAN}$. Giả sử bốn điểm $P, Q, S, T$ đôi một phân biệt.*

1) *Chứng minh rằng bốn điểm $P, Q, S, T$ cùng nằm trên một đường tròn. Gọi $I$ là tâm đường tròn đó.*
2) *Gọi $E$ là giao điểm của các đường chéo $AC$ và $BD$. Chứng minh rằng ba điểm $E, O, I$ thẳng hàng.*

## 1. Chứng minh bài toán (h. 1)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/418/figures/08-hinh-1.svg' | relative_url }}" alt="Hình 1 — Chứng minh bài toán VMO 2012">
  <figcaption>Hình 1</figcaption>
</figure>

1) Không mất tổng quát, ta có thể giả sử $D$ nằm giữa $M$ và $C$, $B$ nằm giữa $N$ và $C$. Các trường hợp còn lại chứng minh tương tự.

Ta có

$$\widehat{PQS} = \widehat{QBN} - \widehat{QCB} = \dfrac{1}{2}(\widehat{NBM} - \widehat{BCD}) = \dfrac{1}{2}\widehat{BMC}.$$

Tương tự $\widehat{PTS} = \dfrac{1}{2}\widehat{BMC}$. Do đó $\widehat{PTS} = \widehat{PQS}$. Suy ra bốn điểm $P, Q, S, T$ cùng thuộc một đường tròn.

2) Do $Q$ là giao điểm của phân giác góc $\widehat{MCB}$ và $\widehat{MBN}$ nên $Q$ là tâm đường tròn bàng tiếp góc $C$ của tam giác $MBC$. Suy ra $MQ$ là phân giác ngoài của góc $\widehat{BMC}$.

Tương tự, $MT$ là phân giác ngoài của góc $\widehat{AMD}$. Do đó ba điểm $M, T, Q$ thẳng hàng.

Do $T$ là tâm đường tròn bàng tiếp góc $D$ của tam giác $MDA$ nên $\widehat{MTA} = 90^\circ - \dfrac{1}{2}\widehat{MDA} = \widehat{QBA}$ (lưu ý rằng $\widehat{MDA} + \widehat{MBN} = 180^\circ$).

Do đó tứ giác $TQBA$ nội tiếp. Ta suy ra $MT \cdot MQ = MA \cdot MB$ hay $M$ nằm trên trục đẳng phương của hai đường tròn $(O)$ và $(I)$. Tương tự $N$ cũng nằm trên trục đẳng phương của hai đường tròn $(O)$ và $(I)$. Suy ra $MN \perp OI$.

Để chứng minh $O, I, E$ thẳng hàng, ta sẽ chứng minh $OE \perp MN$. Đây là nội dung của *định lí Brocard*. Có nhiều cách để chứng minh kết quả này. Ở đây chúng tôi giới thiệu một cách giải bằng cực và đối cực.

Do $AC$ cắt $BD$ tại $E$ nên $E$ lần lượt nằm trên đường đối cực của $M, N$ đối với đường tròn $(O)$. Suy ra $MN$ là đường đối cực của $E$ đối với $(O)$, từ đó $OE \perp MN$. Vậy ta có đpcm.

## 2. Khai thác bài toán

Chúng ta nhận thấy câu 1) của bài toán không dùng đến điều kiện "tứ giác $ABCD$ nội tiếp". Điều đó có nghĩa là nó vẫn đúng trong trường hợp tứ giác lồi $ABCD$ bất kì. Một cách tương tự, bạn đọc có thể dễ dàng chứng minh các kết quả sau đây:

Cho tứ giác lồi $ABCD$ thì:

- 4 phân giác trong góc $A, B, C, D$ cắt nhau tại 4 điểm thuộc đường tròn $(I_1)$.
- 4 phân giác ngoài góc $A, B, C, D$ cắt nhau tại 4 điểm thuộc đường tròn $(I_2)$.
- 2 phân giác trong góc $A, C$ cắt 2 phân giác ngoài góc $B, D$ tại 4 điểm thuộc đường tròn $(I_3)$.
- 2 phân giác trong góc $B, D$ cắt 2 phân giác ngoài góc $A, C$ tại 4 điểm thuộc đường tròn $(I_4)$.
- 2 phân giác trong góc $A, B$ cắt 2 phân giác ngoài góc $C, D$ tại 4 điểm thuộc đường tròn $(I_5)$.
- 2 phân giác trong góc $B, C$ cắt 2 phân giác ngoài góc $D, A$ tại 4 điểm thuộc đường tròn $(I_6)$.
- 2 phân giác trong góc $C, D$ cắt 2 phân giác ngoài góc $A, B$ tại 4 điểm thuộc đường tròn $(I_7)$.
- 2 phân giác trong góc $D, A$ cắt 2 phân giác ngoài góc $B, C$ tại 4 điểm thuộc đường tròn $(I_8)$.

Chúng ta sẽ không chứng minh lại các kết quả trên mà sẽ bàn đến những tính chất xoay quanh 8 đường tròn nói trên.

**Tính chất 1.** *Bốn điểm $I_1, I_2, I_3, I_4$ thẳng hàng trên đường thẳng $d$, ta gọi bốn đường tròn $(I_1), (I_2), (I_3), (I_4)$ là bộ đường tròn $(\omega_1)$. Bốn điểm $I_5, I_6, I_7, I_8$ thẳng hàng trên đường thẳng $l$, ta gọi bốn đường tròn $(I_5), (I_6), (I_7), (I_8)$ là bộ đường tròn $(\omega_2)$. Đồng thời $d$ vuông góc với $l$.*

*Chứng minh.* Theo cách định nghĩa trên, ta thấy rằng hai đường tròn bất kì $(I_x)$ ($x \in \{1, 2, 3, 4\}$) và $(I_y)$ ($y \in \{5, 6, 7, 8\}$) thuộc hai bộ $(\omega_1)$ và $(\omega_2)$ đều có một điểm chung.

Ta sẽ chứng minh hai đường tròn $(I_x)$ và $(I_y)$ trực giao (nghĩa là nếu gọi $J$ là giao điểm của hai đường tròn thì $\widehat{I_x J I_y} = 90^\circ$).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/418/figures/08-hinh-2.svg' | relative_url }}" alt="Hình 2 — Tính chất 1">
  <figcaption>Hình 2</figcaption>
</figure>

Thật vậy ta chứng minh với trường hợp $(I_1)$ và $(I_6)$ (Các trường hợp còn lại chứng minh tương tự) (h. 2). Kí hiệu $d_X, l_X$ thứ tự là phân giác trong và phân giác ngoài góc $X$ ($X$ là các đỉnh của tứ giác $ABCD$).

Gọi $M, N, P, Q, H, K, L$ lần lượt là giao điểm của các cặp $(d_A, d_B),\, (d_B, d_C),\, (d_C, d_D),\, (d_D, d_A),\, (d_C, l_D),\, (l_A, d_B),\, (l_A, l_D)$; $E, F$ lần lượt là giao điểm của $AD$ và $BC$, $AB$ và $CD$. Ta cần chứng minh $\widehat{I_1 N I_6} = 90^\circ$.

Chú ý rằng $M$ là tâm đường tròn bàng tiếp góc $E$ của tam giác $AEB$ nên $\widehat{AMB} = 90^\circ - \dfrac{1}{2}\widehat{AEB}$. Từ đó

$$\widehat{I_1 N Q} = 90^\circ - \widehat{NMQ} = 90^\circ - \widehat{AMB} = \dfrac{1}{2}\widehat{AEB}. \tag{1}$$

Mặt khác, $K$ là tâm đường tròn bàng tiếp góc $A$ của tam giác $AEB$ nên $\widehat{AKB} = \dfrac{1}{2}\widehat{AEB}$. Từ đó

$$\widehat{I_6 N L} = 90^\circ - \widehat{LKN} = 90^\circ - \dfrac{1}{2}\widehat{AEB}. \tag{2}$$

Từ (1) và (2) suy ra $\widehat{I_1 N Q} + \widehat{I_6 N L} = 90^\circ$. Vậy $\widehat{I_1 N I_6} = 90^\circ$.

Trở lại bài toán. Theo chứng minh trên thì $I_1 N$ là tiếp tuyến kẻ từ $I_1$ tới đường tròn $(I_6)$. Tương tự $I_1 M, I_1 P, I_1 Q$ lần lượt là tiếp tuyến kẻ từ $I_1$ tới các đường tròn $(I_5), (I_7), (I_8)$. Vậy $I_1$ có cùng phương tích tới bộ đường tròn $(\omega_2)$. Tương tự, $I_2$ có cùng phương tích tới bộ đường tròn $(\omega_2)$. Nghĩa là $I_1 I_2$ là trục đẳng phương của bộ bốn đường tròn $(\omega_2)$, suy ra bốn điểm $I_5, I_6, I_7, I_8$ cùng nằm trên đường thẳng $l$ vuông góc với $I_1 I_2$. Tương tự ta thu được $I_1, I_2, I_3, I_4$ thẳng hàng trên đường thẳng $d$. Vậy $d \perp l$. Ta có điều phải chứng minh. $\square$

*Nhận xét.* Điều thú vị là bộ đường tròn $(\omega_1)$ có chung trục đẳng phương $l$ còn bộ đường tròn $(\omega_2)$ có chung trục đẳng phương $d$.

Trước khi đến với tính chất 2, ta phát biểu lại *điểm Miquel của tứ giác toàn phần $ABCDEF$* như sau: *Cho tứ giác lồi $ABCD$. Gọi $E$ là giao điểm của $AD$ và $BC$. $F$ là giao điểm của $AB$ và $CD$. Khi đó bốn đường tròn ngoại tiếp của tam giác $ABE, CBF, CDE, ADF$ đồng quy tại một điểm $J$ gọi là điểm Miquel của tứ giác toàn phần $ABCDEF$.*

**Tính chất 2.** *Sử dụng kí hiệu như lời giải tính chất 1. Ta có giao điểm của $d$ và $l$ là điểm Miquel của tứ giác toàn phần $ABCDEF$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/418/figures/08-hinh-3.svg' | relative_url }}" alt="Hình 3 — Tính chất 2 và điểm Miquel">
  <figcaption>Hình 3</figcaption>
</figure>

*Chứng minh.* Trước tiên ta chứng minh rằng $\widehat{I_x J I_y} = 90^\circ$ (h. 3). Ta sẽ chứng minh bổ đề với $I_x \equiv I_1,\, I_y \equiv I_6$. Các trường hợp còn lại được chứng minh tương tự.

Gọi $T$ là giao điểm thứ hai của $(I_1)$ và $(I_6)$. $d_C$ cắt $(EDC)$ lần thứ hai tại $U$, $FL$ cắt $(ADF)$ lần thứ hai tại $V$. Do $P$ là tâm đường tròn nội tiếp của tam giác $EDC$ nên $U$ là tâm đường tròn ngoại tiếp của tam giác $EPD$. Mà $\widehat{HEP} = \widehat{HDP} = 90^\circ$ nên $U$ là trung điểm $HP$. Tương tự, $V$ là trung điểm của $LQ$.

Ta có $\widehat{HTN} = 90^\circ - \widehat{I_6 NH};\, \widehat{NTP} = 90^\circ - \widehat{I_1 NP}$. Suy ra

$$\widehat{HTP} = \widehat{HTN} + \widehat{NTP} = 180^\circ - \widehat{I_6 NH} - \widehat{I_1 NP} = \widehat{I_1 N I_6} = 90^\circ.$$

Từ đó $\widehat{NUT} = 2\widehat{NHT} = \widehat{N I_6 T}$. Suy ra $U$ nằm trên đường tròn $(N I_6 T)$, hay đường tròn đường kính $I_6 I_1$. Tương tự, $V$ nằm trên đường tròn đường kính $I_6 I_1$.

Ta có $\widehat{UJV} = \widehat{UJD} - \widehat{VJD} = \widehat{DCU} - \widehat{DFV} = \widehat{PNQ} = \widehat{VNU}$. Vậy $J$ nằm trên đường tròn đường kính $I_6 I_1$. Suy ra $\widehat{I_1 J I_6} = 90^\circ$.

Tương tự ta cũng có $\widehat{I_1 J I_5} = 90^\circ$. Vậy ba điểm $I_5, I_6, J$ thẳng hàng hay $J \in l$. Tương tự, $J \in d$. Vậy $J$ là giao điểm của $d$ và $l$.

**Tính chất 3.** *Kí hiệu $\Gamma_1$ là phương tích từ $J$ tới bộ đường tròn $(\omega_1)$, $\Gamma_2$ là phương tích từ $J$ tới bộ đường tròn $(\omega_2)$. Khi đó $\Gamma_1 + \Gamma_2 = 0$.*

*Chứng minh.* Theo chứng minh ở tính chất 1 và 2 ta có $\widehat{I_1 N I_6} = \widehat{I_1 J I_6} = 90^\circ$. Suy ra

$$I_1 N^2 + I_6 N^2 = I_1 I_6^2 = I_1 J^2 + I_6 J^2 \quad \text{hay} \quad I_1 J^2 - I_1 N^2 + I_6 J^2 - I_6 N^2 = 0.$$

Vậy $\Gamma_1 + \Gamma_2 = 0$. $\square$

*Nhận xét.* Ta quay lại bài số 3 VMO 2012. Trong trường hợp này, tâm của bộ đường tròn $(\omega_1)$ nằm trên đường thẳng $OE$. Gọi $J$ là giao của $(NAB)$ và $MN$. Dễ dàng chứng minh được tứ giác $MJAD$ nội tiếp hay $J$ là điểm Miquel của tứ giác toàn phần $ABCDMN$. Theo tính chất 2, $J$ là giao điểm của $OE$ và $l$. Theo định lí Brocard, $OE \perp MN$ vậy $MN \equiv l$. Ta thu được tâm của bộ đường tròn $(\omega_2)$ nằm trên đường thẳng $MN$.

Như vậy, từ một bài toán tưởng chừng đơn giản, nếu biết đào sâu suy nghĩ, chúng ta có thể tìm ra được nhiều điều thú vị ẩn chứa bên trong nó.
