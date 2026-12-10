---
layout: thtt_article
title: "Về định lý Steiner — Lehmus"
slug: "07-ve-dinh-ly-steiner-lehmus"
section: "Bạn có biết?"
author: "Lê Trường Tùng"
issue: 153
month: "1–2"
year: 1987
magazine_pages: "14–16"
lang: vi
permalink: /thtt/153/07-ve-dinh-ly-steiner-lehmus/
---

Năm 1840, S.L. Lehmus gửi cho nhà hình học Thụy Điển J. Steiner định lý sau đây với yêu cầu đưa ra một cách chứng minh hình học thuần túy: *tam giác có hai đường phân giác trong bằng nhau là tam giác cân*. Định lý này về sau được mang tên Steiner — Lehmus.

Trong chứng minh của mình, Steiner sử dụng công thức sau: nếu $d_a, d_b, d_c$ là các đường phân giác của $3$ góc ứng với $3$ cạnh đối diện $a, b, c$ tương ứng thì:

$$\begin{aligned}
d_a^2 &= bc\left(1 - \frac{a^2}{(b + c)^2}\right), \\
d_b^2 &= ca\left(1 - \frac{b^2}{(c + a)^2}\right), \\
d_c^2 &= ab\left(1 - \frac{c^2}{(a + b)^2}\right).
\end{aligned} \tag{1}$$

Khi ấy, đẳng thức $d_a^2 = d_b^2$ sau khi biến đổi tương đương thì được:

$$c(a + b + c)\left[(a + b + c)(c^2 + ab) + 2abc\right](a - b) = 0.$$

Từ đây suy ra $a = b$. Cách chứng minh này gọn, tuy nhiên phải dùng đến công thức (1) và không được «hình học» cho lắm. Bởi thế, sau khi chứng minh trên được công bố, nhiều người lao vào tìm cách chứng minh khác. Trong những năm tiếp theo, hàng loạt các phương pháp chứng minh khác được đưa ra, tuy vậy trong các phương pháp phải kẻ thêm nhiều đường và kèm theo tính toán khá phức tạp.

## Chứng minh của Lida Kopeikina (1939)

Đến năm 1939, một nữ sinh lớp 10 ở Matxcơva (Liên Xô) tên là Lida Kopeikina tìm được một cách chứng minh khá đơn giản sau đây: giả sử $2$ đường phân giác $AN$ và $BP$ bằng nhau. Kẻ $NM$ và $PQ$ song song với $AB$, cắt $AC$ và $BC$ tại $M, Q$ (hình 1). Ta sẽ chứng minh $PQ$ và $MN$ trùng nhau bằng phản chứng.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/153/figures/fig-07-h1.svg' | relative_url }}" alt="Hình 1: Chứng minh định lý Steiner-Lehmus của Lida Kopeikina">
  <figcaption>Hình 1</figcaption>
</figure>

Giả sử $MN$ gần $AB$ hơn $PQ$, khi đó $MN > PQ$. Do $\widehat{PBQ} = \widehat{PBA} = \widehat{BPQ}$ nên tam giác $BPQ$ cân, $PQ = QB$. Tương tự $AM = MN$. Hai tam giác cân $BPQ$ và $AMN$ có cạnh đáy bằng nhau ($AN = BP$), cạnh bên $PQ < MN$ nên $\widehat{PQB} > \widehat{AMN}$, tức $\widehat{CBA} < \widehat{CAB}$, từ đấy suy ra trong hình thang $AMNB$ có $AM < BN$, mâu thuẫn với $AM = MN > PQ = QB > BN$. Điều mâu thuẫn này chứng tỏ $MN$ và $PQ$ trùng nhau. Khi đó $AMNB$ là hình thang cân nên $\widehat{A} = \widehat{B}$.

## Chứng minh của Vôlôđia Bolchianxki (1940)

Một năm sau, năm 1940 một học sinh lớp 8 cũng ở Matxcơva tên là Vôlôđia Bolchianxki tìm ra một cách chứng minh khác cũng khá đẹp. Giả sử $O$ là giao điểm $2$ đường phân giác bằng nhau $AN$ và $BM$ (hình 2), khi đó $CO$ là phân giác của góc $C$. Hai tam giác $ANC$ và $BMC$ có góc $\widehat{C}$ chung, $AN = BM$, đường phân giác của góc $C$ chung, ta chứng minh chúng bằng nhau (khi đó suy ra $CA = CB$ — đpcm).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/153/figures/fig-07-h2.svg' | relative_url }}" alt="Hình 2: Chứng minh của V. Boltianski với giao điểm O của các đường phân giác">
  <figcaption>Hình 2</figcaption>
</figure>

Thật vậy, ta tách riêng chúng ra thành $2$ tam giác $ANC$ và $BMC'$ có $AN = BM,\; \widehat{C} = \widehat{C'}$, đường phân giác $CO, C'O'$ bằng nhau, và xếp chúng lại sao cho $AN$ và $BM$ trùng nhau, $2$ đỉnh $C, C'$ nằm cùng phía so với $AN, BM$ và so với đường $DF$ vuông góc và đi qua điểm giữa $E$ của $AN$ (hình 3).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/153/figures/fig-07-h3.svg' | relative_url }}" alt="Hình 3: Hai tam giác ANC và BMC' xếp chồng lên nhau trong đường tròn ngoại tiếp">
  <figcaption>Hình 3</figcaption>
</figure>

Do $\widehat{C} = \widehat{C'}$ nên $C$ và $C'$ nằm trên đường tròn ngoại tiếp tam giác $ANC$. Nếu $C$ khác $C'$, ví dụ cung $DC$ bé hơn cung $DC'$ thì chân $2$ đường phân giác $2$ góc $\widehat{C}, \widehat{C'}$ (đi qua $D$) là $O$ và $O'$ thỏa mãn $DO > DO'$. Do $DC < DC'$ nên $CO < C'O'$, điều này mâu thuẫn với giả thiết $CO = C'O'$.

Hiện nay L. Kopeikina và V. Bolchianxki là $2$ giáo sư toán học có tên tuổi ở Liên Xô.

## Chứng minh của Jylbert và Mac-Donnell (1963)

Năm 1961, cuốn «Nhập môn hình học» của giáo sư Canađa tên là H.S.M. Coxeter được in ra và giới thiệu trên tạp chí *Scientific American*. Phần nói khá hay về định lý Steiner — Lehmus trong bài giới thiệu này lại lôi kéo hàng trăm bạn đọc lao vào tìm cách chứng minh mới. Cách chứng minh của hai kỹ sư người Anh là G. Jylbert và D. Mac-Donnell được đánh giá là đơn giản nhất và được công bố trên tạp chí *American Mathematical Monthly* năm 1963. Cách chứng minh này dựa vào bổ đề sau:

*Trong tam giác $ABC$, nếu $\widehat{A} < \widehat{B}$ thì đường phân giác $AN$ lớn hơn đường phân giác $BM$.*

Chứng minh bổ đề này như sau:

Lấy $N'$ trên $AN$ sao cho $\widehat{MBN'} = \frac{1}{2}\widehat{A}$ (hình 4). Do góc này bằng góc $\widehat{MAN'}$ nên $4$ điểm $A, M, N', B$ nằm trên một đường tròn. Góc $\widehat{MAB}$ bé hơn góc $\widehat{N'BA}$ nên cung $MB$ bé hơn cung $N'A$, tức $MB < N'A$, suy ra:

$$MB < N'A < AN.$$

Định lý Steiner — Lehmus suy ra trực tiếp từ bổ đề vừa chứng minh.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/153/figures/fig-07-h4.svg' | relative_url }}" alt="Hình 4: Chứng minh của Jylbert và Mac-Donnell với tứ giác nội tiếp AMN'B">
  <figcaption>Hình 4</figcaption>
</figure>

## Chứng minh của R.W. Hogg (1982)

Trong một thời gian dài, cách chứng minh trên được xem là đơn giản nhất. Gần đây, cuối năm 1982 trên tạp chí *The Mathematical Gazette* của Anh lại công bố một cách chứng minh mới rất đơn giản của R.W. Hogg: Giả sử $2$ đường phân giác $AN$ và $BM$ bằng nhau. Dựng hình bình hành $AMDN$ và ký hiệu các góc $\alpha, \beta, \gamma, \delta$ như trên hình 5.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/153/figures/fig-07-h5.svg' | relative_url }}" alt="Hình 5: Chứng minh của R. W. Hogg với hình bình hành AMDN">
  <figcaption>Hình 5</figcaption>
</figure>

Do tam giác $BMD$ cân ($BM = AN = MD$) nên:

$$\alpha + \gamma = \beta + \delta.$$

Nếu như $\alpha > \beta$ thì $BN > AM = ND$, do đó $\gamma > \delta$, từ đây $\alpha + \gamma > \beta + \delta$ — vô lý. Tương tự trường hợp $\alpha < \beta$ không thể xảy ra, tức $\alpha = \beta$ (đpcm).

Các bạn thân mến! Với khát vọng vươn tới cái đơn giản nhất, gần 150 năm trôi qua để đưa từ cách chứng minh của Steiner tới cách chứng minh của Hogg, và chắc rằng quá trình này không dừng lại ở đây.

## Bài tập

Bây giờ, mời các bạn giải một vài bài tập sau đây:

1. Sử dụng công thức Côsin, chứng minh công thức (1).
2. Chứng minh công thức tổng quát hơn công thức (1): cho tam giác $ABC$, $BC = a,\; CA = b,\; AB = c$, $D$ là $1$ điểm trên cạnh $BC$, $AD = p,\; BD = m,\; CD = n$. Chứng minh rằng:
   $$a(p^2 + mn) = b^2m + c^2n \qquad (\text{định lý Steward}).$$
3. Giải thích vì sao cách chứng minh của Jylbert và Mac-Donnell không áp dụng được cho trường hợp $AN$ và $BM$ là $2$ đường phân giác ngoài?
4. Trong tam giác $ABC$, $\widehat{A} = 12^\circ,\; \widehat{B} = 120^\circ$, $AN$ và $BM$ là $2$ đường phân giác ngoài. Không sử dụng các hàm số lượng giác, chứng minh $AN = BM$.
