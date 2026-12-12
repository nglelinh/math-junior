---
layout: thtt_article
title: "Điểm Brocard của n-giác nội tiếp"
slug: "09-diem-brocard-cua-n-giac-noi-tiep"
section: "Bạn đọc tìm tòi"
author: "Nguyễn Văn Linh (Hà Nội)"
issue: 536
month: 2
year: 2022
magazine_pages: "36–42"
pages: "36–42"
lang: vi
permalink: /thtt/536/09-diem-brocard-cua-n-giac-noi-tiep/
---

Bài viết mở rộng khái niệm điểm Brocard cho đa giác lớn hơn 3 cạnh và nêu điều kiện để một $n$-giác nội tiếp có điểm Brocard.

Trước tiên ta nhắc lại định nghĩa và tính chất của điểm Brocard trong tam giác.

**Định nghĩa 1.** *Điểm Brocard thứ nhất của tam giác $ABC$ là một điểm $P$ nằm trong tam giác $ABC$ sao cho $\widehat{PAB} = \widehat{PBC} = \widehat{PCA}$. Điểm Brocard thứ hai của tam giác $ABC$ là một điểm $Q$ nằm trong tam giác $ABC$ sao cho $\widehat{QAC} = \widehat{QCB} = \widehat{QBA}$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/536/figures/fig-09-1.svg' | relative_url }}" alt="Hai điểm Brocard P và Q của tam giác ABC">
  <figcaption>Hình 1 — Hai điểm Brocard $P, Q$ của tam giác $ABC$.</figcaption>
</figure>

Theo định nghĩa trên ta thấy rằng mọi tam giác đều tồn tại hai điểm Brocard, được dựng bằng cách lấy giao điểm của các đường tròn qua hai đỉnh và tiếp xúc với một cạnh của tam giác.

Sau đây là hai tính chất cơ bản của điểm Brocard của tam giác.

**Tính chất 1.** *Hai điểm Brocard của tam giác $ABC$ là một cặp điểm liên hợp đẳng giác.*

**Chứng minh.** Thật vậy, giả sử $P$ là điểm Brocard thứ nhất của tam giác $ABC$. Đặt $\widehat{PAB} = \widehat{PBC} = \widehat{PCA} = \Omega$. Gọi $Q'$ là điểm liên hợp đẳng giác của $P$ trong tam giác $ABC$. Khi đó $\widehat{Q'AC} = \widehat{Q'CB} = \widehat{Q'BA} = \Omega$. Do đó $Q' \equiv Q$.

*Nhận xét.* Ta gọi $\Omega = \angle PAB = \angle PBC = \angle PCA = \angle QAC = \angle QCB = \angle QBA$ là góc Brocard của tam giác $ABC$.

**Tính chất 2.** *Cho tam giác $ABC$ nội tiếp đường tròn $(O)$ với $L$ là điểm Lemoine. Khi đó hai điểm Brocard $P, Q$ của tam giác nằm trên đường tròn đường kính $OL$ và $\widehat{POL} = \widehat{QOL} = \Omega$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/536/figures/fig-09-2.svg' | relative_url }}" alt="Đường tròn đường kính OL chứa các điểm Brocard P, Q">
  <figcaption>Hình 2 — Tính chất 2: đường tròn đường kính $OL$ đi qua $P, Q$.</figcaption>
</figure>

**Chứng minh.** Gọi $(J)$ là đường tròn qua $B$ và tiếp xúc với $AC$ tại $A$, $(K)$ là đường tròn ngoại tiếp tam giác $APC$. $(J)$ cắt $(K)$ tại $X$ khác $A$. Tương tự xác định các điểm $Y, Z$.

Ta có $\widehat{XAB} = \widehat{XCA}$ và $\widehat{XAC} = \widehat{XBA}$ nên $\triangle AXB \sim \triangle CXA$, ta thu được $\dfrac{d(X;AC)}{d(X;AB)} = \dfrac{AB}{AC}$. Do đó $X$ nằm trên đường đối trung ứng với đỉnh $A$ của tam giác $ABC$.

Mặt khác,

$$\widehat{BXC} = 360^\circ - \widehat{AXB} - \widehat{AXC} = 360^\circ - 2\left(180^\circ - \widehat{XAB} - \widehat{XAC}\right) = 2\widehat{BAC} = \widehat{BOC}.$$

Suy ra $B, X, O, C$ đồng viên. Mà $OB = OC$ và $XA$ là phân giác của $\angle BXC$ nên $\angle AXO = 90^\circ$. Vậy $X$ là hình chiếu của $O$ trên $AL$. Tương tự ta thu được $\widehat{LXO} = \widehat{LYO} = \widehat{LZO} = 90^\circ$. Suy ra $L, X, Y, Z, O$ đồng viên.

Sử dụng góc định hướng, ta có:

$$(ZP, ZL) \equiv (BP, BC) \equiv (CP, CA) \equiv (XP, XA) \equiv (XP, XL) \pmod{\pi}.$$

Suy ra $P \in (LXZ)$. Vậy $P$ nằm trên đường tròn đường kính $OL$. Đồng thời $\widehat{POL} = \widehat{PZL} = \widehat{PBC} = \Omega$.

---

Bây giờ chúng ta thử mở rộng khái niệm điểm Brocard cho tứ giác. Một câu hỏi được đặt ra là tìm điều kiện của tứ giác $ABCD$ để tồn tại một điểm $P$ thỏa mãn:

$$\widehat{PAB} = \widehat{PBC} = \widehat{PCD} = \widehat{PDA} \qquad \text{hoặc} \qquad \widehat{PAD} = \widehat{PDC} = \widehat{PCB} = \widehat{PBA}?$$

Nếu tồn tại, ta sẽ gọi $P$ là điểm Brocard của tứ giác. Một loại tứ giác rất quen thuộc có điểm Brocard, đó là tứ giác điều hòa.

**Tính chất 3.** *Một tứ giác nội tiếp có điểm Brocard khi và chỉ khi tứ giác đó điều hòa.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/536/figures/fig-09-3.svg' | relative_url }}" alt="Điểm Brocard của tứ giác điều hòa ABCD">
  <figcaption>Hình 3 — Tính chất 3: tứ giác nội tiếp $ABCD$ có điểm Brocard khi và chỉ khi nó điều hòa.</figcaption>
</figure>

**Chứng minh.** Giả sử tứ giác $ABCD$ nội tiếp đường tròn $(O)$.

*Chiều thuận.* Giả sử tồn tại điểm $P$ nằm trong tứ giác $ABCD$ thỏa mãn $\widehat{PAB} = \widehat{PBC} = \widehat{PCD} = \widehat{PDA}$. Gọi $N$ là giao điểm của $(APB)$ với $BD$. Suy ra $\widehat{PNB} = \widehat{PAB} = \widehat{PCD}$, suy ra tứ giác $DNPC$ nội tiếp. Ta có:

$$\widehat{NAB} = \widehat{NAP} + \widehat{PAB} = \widehat{NBP} + \widehat{PBC} = \widehat{DBC} = \widehat{DAC},$$

suy ra $AN$ và $AC$ đẳng giác trong $\widehat{DAB}$. Tương tự $CN$ và $CA$ đẳng giác trong $\widehat{BCD}$. Gọi $K$ là giao điểm của $AC$ với $BD$. Ta có:

$$\frac{AD^2}{AB^2} = \frac{ND}{NB}\cdot\frac{KD}{KB} = \frac{CD^2}{CB^2}.$$

Suy ra $AD\cdot BC = AB\cdot CD$ hay tứ giác $ABCD$ điều hòa.

*Chiều đảo.* Giả sử tứ giác $ABCD$ điều hòa. Gọi $M, N$ lần lượt là trung điểm của $AC, BD$. Gọi $P$ là giao điểm của $(ANB)$ và $(BMC)$. Do $AC$ là đường đối trung của $\triangle DAB$ nên $\widehat{NAB} = \widehat{DAC} = \widehat{DBC}$, suy ra $(ANB)$ tiếp xúc với $BC$. Tương tự $(BMC)$ tiếp xúc với $CD$, $(CND)$ tiếp xúc với $AD$. Từ đó $\widehat{PNB} = \widehat{PAB} = \widehat{PBC} = \widehat{PCD}$, suy ra $DNPC$ nội tiếp, suy ra $\widehat{PCD} = \widehat{PDA}$.

*Nhận xét.* Vì $\widehat{APB} + \widehat{DPC} = \widehat{ANB} + \widehat{DNC} = \widehat{BNC} + \widehat{DNC} = 180^\circ$ nên $P$ có điểm liên hợp đẳng giác $Q$ trong tứ giác điều hòa $ABCD$. Do đó $P, Q$ là hai điểm Brocard của tứ giác điều hòa $ABCD$, với góc Brocard $\Omega = \widehat{PAB} = \widehat{PBC} = \widehat{PCD} = \widehat{PDA} = \widehat{QAD} = \widehat{QDC} = \widehat{QCB} = \widehat{QBA}$. Bạn đọc cũng có thể chứng minh $P, Q$ nằm trên đường tròn đường kính $OK$ và $\widehat{POK} = \widehat{QOK} = \Omega$.

---

**Định nghĩa 2.** *Cho $n$-giác $A_1A_2\dots A_n$. Nếu tồn tại điểm $K$ nằm trong $n$-giác thỏa mãn $\widehat{KA_2A_1} = \widehat{KA_3A_2} = \dots = \widehat{KA_nA_{n-1}} = \widehat{KA_1A_n}$ hoặc điểm $L$ nằm trong $n$-giác thỏa mãn $\widehat{LA_1A_2} = \widehat{LA_2A_3} = \dots = \widehat{LA_{n-1}A_n} = \widehat{LA_nA_1}$ thì $K$ và $L$ được gọi là điểm Brocard của $n$-giác $A_1A_2\dots A_n$.*

Muốn đi tìm một lớp các đa giác nhiều cạnh hơn 4 có điểm Brocard, ta nhắc lại tính chất quen thuộc của điểm isodynamic (giao điểm của ba đường tròn Apollonius của một tam giác).

**Tính chất 4.** *Cho tam giác $ABC$ có $P$ là điểm isodynamic. Khi đó tồn tại một phép nghịch đảo tâm $P$, phương tích $k > 0$ biến các đỉnh của tam giác $ABC$ thành các đỉnh của một tam giác đều.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/536/figures/fig-09-4.svg' | relative_url }}" alt="Phép nghịch đảo tâm P biến tam giác ABC thành tam giác đều A'B'C'">
  <figcaption>Hình 4 — Phép nghịch đảo tâm isodynamic $P$ biến $\triangle ABC$ thành tam giác đều $A'B'C'$.</figcaption>
</figure>

**Chứng minh.** Gọi $f$ là phép nghịch đảo tâm $P$, phương tích $k > 0$ bất kì: $f(A) = A', f(B) = B', f(C) = C'$. Ta có $B'C' = \dfrac{kBC}{PB\cdot PC}$, $C'A' = \dfrac{kCA}{PC\cdot PA}$. Do $P$ là điểm isodynamic nên $\dfrac{PB}{PA} = \dfrac{CB}{CA}$, suy ra $B'C' = C'A'$. Tương tự $\triangle A'B'C'$ đều.

**Tính chất 5.** *Cho tứ giác $ABCD$ nội tiếp $(O)$. Khi đó tồn tại phép nghịch đảo biến bốn đỉnh của tứ giác $ABCD$ thành bốn đỉnh của một hình vuông khi và chỉ khi tứ giác $ABCD$ điều hòa.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/536/figures/fig-09-5.svg' | relative_url }}" alt="Phép nghịch đảo biến tứ giác điều hòa thành hình vuông">
  <figcaption>Hình 5 — Giao điểm $P$ của hai đường tròn Apollonius $(T;TA)$ và $(S;SB)$ trên $OK$.</figcaption>
</figure>

**Chứng minh.** *Chiều thuận:* Giả sử tồn tại phép nghịch đảo tâm $P$ biến $A, B, C, D$ thành hình vuông $A'B'C'D'$. Tương tự tính chất 4, $A'B' = B'C' \implies \dfrac{PA}{PC} = \dfrac{BA}{BC}$; tương tự $\dfrac{PA}{PC} = \dfrac{DA}{DC}$, suy ra $\dfrac{BA}{BC} = \dfrac{DA}{DC}$, tức $ABCD$ điều hòa.

*Chiều đảo:* Giả sử $ABCD$ điều hòa. Gọi $T$ là giao tiếp tuyến tại $A, C$ của $(O)$, $S$ là giao tiếp tuyến tại $B, D$ của $(O)$. Khi đó $(T;TA)$ và $(S;SB)$ là đường tròn Apollonius của các cặp tam giác $ABD, CBD$ và $BAC, DAC$. Gọi $K = AC \cap BD$; dễ thấy $OK$ là trục đẳng phương của $(T;TA)$ và $(S;SB)$. Vì $\mathcal{P}_{O/(T;TA)} = OA^2 > 0$ và $\mathcal{P}_{K/(T;TA)} = \overline{KA}\cdot\overline{KC} < 0$ nên tồn tại giao điểm $P$ của $(T;TA)$ và $(S;SB)$ trên $OK$. Phép nghịch đảo tâm $P$, phương tích $k > 0$ biến $A, B, C, D$ thành tứ giác nội tiếp có $A'B' = B'C' = C'D' = D'A'$, tức là hình vuông.

*Nhận xét.* Kết hợp tính chất 3 và 5: một tứ giác nội tiếp có điểm Brocard khi và chỉ khi tồn tại phép nghịch đảo biến bốn đỉnh của nó thành bốn đỉnh của một hình vuông.

---

**Tính chất 6.** *Cho $n$-giác $A_1A_2\dots A_n$ nội tiếp $(O)$. Khi đó tồn tại một điểm $K$ nằm trong $n$-giác sao cho $\widehat{KA_2A_1} = \widehat{KA_3A_2} = \dots = \widehat{KA_nA_{n-1}} = \widehat{KA_1A_n}$ khi và chỉ khi tồn tại phép nghịch đảo biến các đỉnh của $n$-giác $A_1A_2\dots A_n$ thành các đỉnh của một $n$-giác đều.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/536/figures/fig-09-6.svg' | relative_url }}" alt="Chứng minh Tính chất 6 cho n-giác nội tiếp">
  <figcaption>Hình 6 — Các đường đối trung $A_jX_j$ đồng quy tại $P$ và các đường tròn Apollonius $\omega_j$.</figcaption>
</figure>

**Chứng minh.**

*Chiều thuận.* Giả sử tồn tại $K$ trong $n$-giác sao cho $\widehat{KA_2A_1} = \widehat{KA_3A_2} = \dots = \widehat{KA_1A_n}$. Gọi $X_j$ là giao điểm của đường đối trung ứng với đỉnh $A_j$ của $\triangle A_{j-1}A_jA_{j+1}$ với $(O)$; $M_j$ là trung điểm $A_jX_j$. Gọi $P = A_2X_2 \cap A_3X_3$. Khi đó $M_2, M_3$ thuộc đường tròn đường kính $OP$.

Vì $\widehat{A_1A_2K} = \widehat{A_2A_3K}$ nên $(KA_2A_3)$ tiếp xúc với $A_2A_1$, do đó $K, M_2, A_2, A_3$ đồng viên. Tương tự $M_j \in (KA_jA_{j+1})$. Ta có:

$$(M_3P, M_3K) \equiv (M_3A_3, M_3K) \equiv (A_4A_3, A_4K) \equiv (A_3A_2, A_3K) \equiv (M_2A_2, M_2K) \equiv (M_2P, M_2K) \pmod{\pi}.$$

Suy ra $P, M_2, M_3, K$ đồng viên, do đó $\widehat{OKP} = 90^\circ$. Tương tự với $P' = A_3X_3 \cap A_4X_4$ thì $\widehat{OKP'} = 90^\circ \implies P' \equiv P$. Vậy $A_1X_1, A_2X_2, \dots, A_nX_n$ đồng quy tại $P$.

Lập luận phản chứng cho thấy $P$ nằm trong $(O)$. Gọi $\omega_j$ là đường tròn Apollonius ứng với đỉnh $A_j$ của $\triangle A_{j-1}A_jA_{j+1}$ ($j = \overline{1;n}$). Ta có $\mathcal{P}_{P/\omega_j} = \overline{PA_j}\cdot\overline{PX_j} < 0$ và $\mathcal{P}_{O/\omega_j} = OA_j^2 > 0$, nên các đường tròn $\omega_j$ nhận $OP$ làm trục đẳng phương và cắt nhau tại hai điểm trên $OP$. Gọi $J$ là một trong hai điểm đó và $f$ là phép nghịch đảo tâm $J$, phương tích $k > 0$, biến $A_j \mapsto B_j$. Khi đó $B_1B_2\dots B_n$ nội tiếp và

$$\frac{B_1B_2}{B_2B_3} = \frac{kA_1A_2}{JA_1\cdot JA_2} : \frac{kA_2A_3}{JA_2\cdot JA_3} = \frac{A_1A_2}{A_2A_3}\cdot\frac{JA_3}{JA_1} = 1.$$

Tương tự $B_1B_2 = B_2B_3 = \dots = B_nB_1$, nên $B_1B_2\dots B_n$ là $n$-giác đều.

*Chiều đảo.* Giả sử tồn tại phép nghịch đảo tâm $J$ biến $A_1A_2\dots A_n$ thành $n$-giác đều. Khi đó $J$ là giao của các đường tròn $\omega_j$ ($j = \overline{1;n}$). Do $\mathcal{P}_{O/\omega_j} = R_{(O)}^2$ nên $OJ$ là trục đẳng phương của các $\omega_j$. Gọi $X_j$ là giao điểm khác $A_j$ của $\omega_j$ với $(O)$ thì các đường $A_jX_j$ đồng quy tại $P \in OJ$. Trung điểm $M_j$ của $A_jX_j$ nằm trên đường tròn đường kính $OP$. Gọi $K$ là giao điểm khác $M_2$ của $(A_2A_3M_2)$ với đường tròn đường kính $OP$. Ta có:

$$(M_3A_3, M_3K) \equiv (M_3P, M_3K) \equiv (M_2P, M_2K) \equiv (A_3A_2, A_3K) \pmod{\pi},$$

suy ra $(KM_3A_3)$ tiếp xúc $A_2A_3$, nên $K \in (M_3A_3A_4)$. Vì $(A_2A_3M_2)$ tiếp xúc $A_2A_1$ và $(M_3A_3A_4)$ tiếp xúc $A_4A_5$ nên $\widehat{KA_2A_1} = \widehat{KA_3A_2} = \widehat{KA_4A_3}$. Tương tự ta có $\widehat{KA_2A_1} = \widehat{KA_3A_2} = \dots = \widehat{KA_1A_n}$.

*Nhận xét.* Ta có $\widehat{KOP} = \widehat{KM_3P} = \widehat{KA_4A_3}$. Hoàn toàn tương tự, tồn tại điểm $L$ trong $n$-giác thỏa $\widehat{LA_1A_2} = \widehat{LA_2A_3} = \dots = \widehat{LA_nA_1}$.

---

**Tính chất 7.** *Tâm đường tròn ngoại tiếp của các tam giác $KA_1A_2, KA_2A_3, \dots, KA_{n-1}A_n, KA_nA_1$ đồng viên.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/536/figures/fig-09-7.svg' | relative_url }}" alt="Chứng minh Tính chất 7: tâm các đường tròn (KA_i A_{i+1}) đồng viên">
  <figcaption>Hình 7 — Tính chất 7: các tâm $O_1, O_2, \dots, O_n$ đồng viên.</figcaption>
</figure>

**Chứng minh.** Gọi $(O_i)$ là đường tròn ngoại tiếp $\triangle KA_iA_{i+1}$ ($i = \overline{1;n}$, $A_{n+1} \equiv A_1$). Gọi $R = A_1A_2 \cap A_3A_4$, $S = A_2A_3 \cap A_4A_5$. Khi đó $RK, SK$ lần lượt là trục đẳng phương của $(O_1), (O_3)$ và $(O_2), (O_4)$, nên $O_1O_3 \perp RK$, $O_2O_4 \perp SK$. Mà $O_1O_2 \perp A_2K$, $O_3O_4 \perp A_4K$ nên $\widehat{O_2O_1O_3} = \widehat{A_2KR}$ và $\widehat{O_2O_4O_3} = \widehat{A_4KS}$.

Vì $\widehat{KA_2A_1} = \widehat{KA_4A_3}$ nên $RA_2KA_4$ nội tiếp, suy ra $\widehat{RKA_2} = \widehat{A_2A_4A_3}$. Tương tự $A_3SA_5K$ nội tiếp nên $\widehat{KSA_4} = \widehat{KA_3A_5}$. Suy ra:

$$\widehat{A_4KS} = 180^\circ - \widehat{KA_4S} - \widehat{KSA_4} = \widehat{A_3A_4A_5} - \widehat{KA_3A_2} - \widehat{KA_3A_5} = \widehat{A_3A_4A_5} - \widehat{A_2A_3A_5} = \widehat{A_3A_4A_2}.$$

Do đó $\widehat{O_2O_1O_3} = \widehat{O_2O_4O_3}$, suy ra $O_1, O_2, O_3, O_4$ đồng viên. Tương tự $O_1, O_2, \dots, O_n$ đồng viên.

---

**Tính chất 8.** *Hai điểm $K, L$ là một cặp liên hợp đẳng giác trong $n$-giác $A_1A_2\dots A_n$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/536/figures/fig-09-8.svg' | relative_url }}" alt="Chứng minh Tính chất 8 bằng phép nghịch đảo tâm K">
  <figcaption>Hình 8 — Tính chất 8: chứng minh hình chiếu của $K$ trên các cạnh đồng viên.</figcaption>
</figure>

**Chứng minh.** Gọi $g$ là phép nghịch đảo tâm $K$, phương tích $k > 0$ bất kì, và $B_i = g(A_i)$ ($i = \overline{1;n}$). Ta có $\widehat{KB_2B_3} = \widehat{KA_3A_2}$, $\widehat{KB_3B_4} = \widehat{KA_4A_3}$ nên $\widehat{KB_3B_4} = \widehat{KB_2B_3}$. Tương tự $K$ là điểm Brocard của $n$-giác nội tiếp $B_1B_2\dots B_n$.

Theo tính chất 7, tâm $J_i$ của các đường tròn $(KB_iB_{i+1})$ đồng viên. Gọi $T_i$ là hình chiếu của $K$ trên $A_iA_{i+1}$, $S_i$ là điểm đối xứng với $K$ qua $A_iA_{i+1}$. Phép vị tự tâm $K$ tỉ số $2$ biến $T_i \mapsto S_i$, nên $T_1, \dots, T_n$ đồng viên khi và chỉ khi $S_1, \dots, S_n$ đồng viên. Mà $g(S_i) = J_i$ và $J_1, \dots, J_n$ đồng viên nên điều này hiển nhiên đúng.

Vậy hình chiếu của $K$ trên các cạnh của $n$-giác cùng thuộc một đường tròn tâm $I$. Điểm đối xứng $L$ của $K$ qua $I$ chính là điểm liên hợp đẳng giác của $K$ trong $n$-giác $A_1A_2\dots A_n$.

*Nhận xét.* Ta đặt $\Omega = \widehat{KA_2A_1} = \dots = \widehat{KA_1A_n} = \widehat{LA_1A_2} = \dots = \widehat{LA_nA_1}$ là góc Brocard của $n$-giác $A_1A_2\dots A_n$. Hai điểm $K, L$ đều nằm trên đường tròn đường kính $OP$ và $\widehat{KOP} = \widehat{LOP} = \Omega$.

Để kết thúc, mời bạn đọc thử chứng minh:

**Tính chất 9.** *Cho $n$-giác $A_1A_2\dots A_n$ nội tiếp $(O)$ có $P$ là tâm của phép nghịch đảo biến các đỉnh của $A_1A_2\dots A_n$ thành các đỉnh của một $n$-giác đều. Gọi $T_i$ là điểm isodynamic thứ nhất của tam giác $A_iPA_{i+1}$ ($i = \overline{1;n}$, $A_{n+1} \equiv A_1$). Khi đó $T_1, T_2, \dots, T_n$ cùng nằm trên một đường tròn có tâm nằm trên $OP$.*

*(Gợi ý: sử dụng phép nghịch đảo tâm $P$, phương tích $k > 0$ bất kì; khi đó $T_i, A_i, A_{i+1}$ biến thành các đỉnh của một tam giác đều).*

### Tài liệu tham khảo
1. Honsberger, R. *The Brocard Points*, Episodes in Nineteenth and Twentieth Century Euclidean Geometry. Washington, DC: Math. Assoc. Amer., pp. 98–124, 1995.
2. *Brocard points*, Wolfram MathWorld.
3. *Isodynamic points*, Wolfram MathWorld.
