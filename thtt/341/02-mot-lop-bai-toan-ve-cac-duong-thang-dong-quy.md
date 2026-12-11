---
layout: thtt_article
title: "Một lớp bài toán về các đường thẳng đồng quy"
slug: "02-mot-lop-bai-toan-ve-cac-duong-thang-dong-quy"
section: "Dành cho Trung học cơ sở"
author: "Quách Văn Giang"
issue: 341
month: "11"
year: 2005
magazine_pages: "1–3"
pages: "1–3"
lang: vi
permalink: /thtt/341/02-mot-lop-bai-toan-ve-cac-duong-thang-dong-quy/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/341/photos/banner-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho Trung học cơ sở">
</figure>

*Quách Văn Giang (GV THPT Chu Văn An, Hà Nội)*

Trong kì thi tuyển sinh lớp 10 chuyên Toán – Tin của các trường THPT Chu Văn An, Hà Nội và THPT Hà Nội – Amsterdam tháng 7 năm 2005 có bài toán sau:

**Bài toán 1.** *Cho hình vuông $ABCD$ và $2005$ đường thẳng thỏa mãn đồng thời các tính chất sau:*
- *i) Mỗi đường thẳng đều cắt hai cạnh đối của hình vuông;*
- *ii) Mỗi đường thẳng đều chia hình vuông thành hai phần có tỉ số diện tích bằng $0{,}5$.*

*Chứng minh rằng trong $2005$ đường thẳng có ít nhất $502$ đường đồng quy.*

Đây là một bài toán hay, song đáng tiếc số thí sinh giải được bài toán này không nhiều, nguyên nhân chủ yếu là do các em học sinh không có thói quen phân tích tìm tòi lời giải bài toán. Trong bài viết này chúng tôi muốn trao đổi một hướng khai thác bài toán 1 để từ đó đề xuất một lớp các bài toán mới.

Trước hết ta trình bày cách giải bài toán 1.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/341/figures/thcs-hinh-1-hinh-vuong.svg' | relative_url }}" alt="Hình 1 — Bốn điểm cố định M, N, P, Q trên hai trục đối xứng của hình vuông ABCD">
  <figcaption>Hình 1</figcaption>
</figure>

**Bước 1.** Đặt $AB = AD = a$. Gọi $EF, HK$ là hai trục đối xứng của hình vuông $ABCD$ mà $EF \parallel AD$ và $HK \parallel AB$ (h.1). Giả sử một đường thẳng cắt các đoạn thẳng $AD, BC, EF$ lần lượt tại $G, J, M$ sao cho $S_{CDGJ} = 2S_{ABJG}$. Từ đó có
$$DG + CJ = 2(AG + BJ) \quad \text{hay} \quad (a - AG) + (a - BJ) = 2AG + 2BJ.$$
Từ đó $AG + BJ = \dfrac{2a}{3}$ hay $EM = \dfrac{a}{3}$. Suy ra $M$ là điểm cố định. Lấy điểm $N$ trên $EF$, các điểm $P, Q$ trên $HK$ sao cho
$$EM = MN = NF = HP = PQ = QK = \frac{a}{3}.$$
Lập luận tương tự như trên thì các đường thẳng thỏa mãn điều kiện của đề bài phải đi qua một trong bốn điểm cố định $M, N, P, Q$.

**Bước 2.** Theo nguyên tắc Dirichlet từ $2005$ đường thẳng thỏa mãn điều kiện của đề bài phải có ít nhất
$$502 = \left[\frac{2005}{4}\right] + 1$$
đường thẳng đi qua một trong bốn điểm trên, nghĩa là $502$ đường thẳng đó đồng quy.

Với ý tưởng như ở hai bước trên ta có thể xây dựng một lớp các bài toán mới như dưới đây.

### Bài toán 2

*Trên mặt phẳng cho hình vuông $ABCD$ với $AB = a$ và $2005$ đường thẳng thỏa mãn đồng thời các tính chất sau:*
- *i) Mỗi đường thẳng đều cắt hai cạnh liên tiếp của hình vuông;*
- *ii) $4xy = a(x + y)$, trong đó $x, y$ là khoảng cách từ đỉnh chung của hai cạnh bị cắt đến hai giao điểm.*

*Chứng minh rằng trong $2005$ đường thẳng có ít nhất $502$ đường thẳng đồng quy.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/341/figures/thcs-hinh-2-duong-thang-d.svg' | relative_url }}" alt="Hình 2 — Đường thẳng d đi qua một trong bốn điểm cố định P, Q, R, S">
  <figcaption>Hình 2</figcaption>
</figure>

**Lời giải.** Giả sử đường thẳng $d$ cắt $AB, AD, AC$ lần lượt tại $M, N, P$ và thỏa mãn giả thiết với $AM = x, AN = y$ (h.2).

Ta có: $S_{AMN} = \dfrac{xy}{2}$ và
$$S_{AMN} = S_{APM} + S_{APN} = (x + y)\cdot AP \cdot \frac{\sqrt{2}}{4}.$$
Từ đó suy ra $4xy = 2\sqrt{2}(x + y)AP$. Theo giả thiết $4xy = a(x + y)$ suy ra
$$AP = \frac{a\sqrt{2}}{4}.$$
Do đó $P$ là trung điểm của $AO$, trong đó $O$ là trung điểm của $AC$.

Như vậy nếu $d$ là một trong $2005$ đường thẳng thỏa mãn yêu cầu bài toán thì $d$ phải đi qua một trong $4$ điểm $P, Q, R, S$ (lần lượt là trung điểm các đoạn thẳng $OA, OB, OC, OD$). Do đó theo nguyên tắc Dirichlet suy ra trong $2005$ đường thẳng có ít nhất $502$ đường thẳng cùng đi qua một điểm.

### Bài toán 3

*Trong mặt phẳng cho hình vuông $ABCD$. Một tam giác được gọi là nội tiếp hình vuông nếu ba đỉnh của tam giác nằm trên ba cạnh hình vuông. Chứng minh rằng trong $6015$ đường thẳng chứa các cạnh của $2005$ tam giác đều cùng nội tiếp hình vuông trên có ít nhất $502$ đường thẳng đồng quy.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/341/figures/thcs-hinh-3-tam-giac-deu.svg' | relative_url }}" alt="Hình 3 — Tam giác đều MNP nội tiếp hình vuông ABCD và điểm cố định Q">
  <figcaption>Hình 3</figcaption>
</figure>

**Lời giải.** *Nhận xét:* Một tam giác đều nội tiếp hình vuông thì có hai đỉnh nằm trên hai cạnh đối diện của hình vuông còn đỉnh thứ ba nằm trên cạnh còn lại. Do đó với mỗi tam giác đều nội tiếp hình vuông thì có một cạnh nối hai đỉnh nằm trên hai cạnh đối diện (còn hai cạnh còn lại nối hai đỉnh nằm trên hai cạnh kề) của hình vuông. Vậy trong $6015$ đường thẳng chứa các cạnh của $2005$ tam giác có $2005$ đường thẳng cắt hai cạnh đối của hình vuông.

Xét tam giác đều $MNP$ nội tiếp hình vuông; giả sử $M \in AB, N \in BC, P \in AD$ (h.3). Gọi $Q$ là trung điểm của $NP$ ta có $MQ \perp NP$, $PA \perp AM$ nên tứ giác $AMQP$ nội tiếp, do đó $\widehat{MAQ} = \widehat{MPQ} = 60^\circ$.

Chứng minh tương tự ta có $\widehat{MBQ} = 60^\circ$, suy ra $\triangle AQB$ là tam giác đều nên $Q$ là điểm cố định.

Tương tự dựng các tam giác đều $CDR, ADS, BCT$ nằm trong hình vuông thì các điểm $R, S, T$ cố định. Do vậy trong $2005$ đường thẳng chứa các cạnh của $2005$ tam giác đều cắt hai cạnh đối của hình vuông có ít nhất $502$ đường thẳng đi qua một trong bốn điểm $Q, R, S, T$.

### Bài tập tự luyện

Để thử sức mình, các bạn hãy giải các bài tập sau:

**Bài tập 1.** Cho tam giác đều $ABC$ với $AB = a$ và $2005$ đường thẳng thỏa mãn các tính chất sau:
- i) Mỗi đường thẳng cắt hai cạnh của tam giác;
- ii) $a(x + y) = 4xy$ trong đó $x, y$ là khoảng cách từ đỉnh chung của hai cạnh bị cắt đến hai giao điểm.

Chứng minh rằng trong $2005$ đường thẳng đó có ít nhất $665$ đường thẳng đồng quy.

**Bài tập 2.** Trong mặt phẳng cho lục giác đều $ABCDEF$ với $AB = a$ và $2005$ đường thẳng thỏa mãn các tính chất sau:
- i) Mỗi đường thẳng đều cắt hai cạnh kề của lục giác đều;
- ii) $a(x + y) = 8xy$ trong đó $x, y$ là khoảng cách từ đỉnh chung của hai cạnh bị cắt đến hai giao điểm.

Chứng minh rằng trong $2005$ đường thẳng đó có ít nhất $339$ đường đồng quy.
