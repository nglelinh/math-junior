---
layout: thtt_article
title: "Khai thác một bài toán hình học"
issue: 532
order: 1
section: "Dành cho Trung học cơ sở"
authors: "Hoàng Việt Dũng (GV THCS Đặng Thai Mai, TP. Vinh, Nghệ An) – Nguyễn Anh Tuấn (GV THCS Hòa Hiểu 2, TX. Thái Hòa, Nghệ An)"
pages: "1–4, 19"
permalink: /thtt/532/khai-thac-mot-bai-toan-hinh-hoc/
---

<figure class="thtt-fig thtt-banner">
  <img src="{{ '/public/thtt/532/photos/sec-thcs.webp' | relative_url }}" alt="Dành cho Trung học cơ sở" loading="lazy">
</figure>

Việc tìm tòi mở rộng hay khai thác một bài toán thành các bài toán mới sẽ giúp cho học sinh khắc sâu kiến thức đồng thời tạo cho các em sự hứng thú và niềm đam mê yêu thích môn học. Bài viết này chúng ta sẽ khai thác một bài toán hình học lớp 8 như sau:

**Bài toán 1.** *Cho tam giác $ABC$. Dựng ra ngoài tam giác đó các tam giác $ABE, BCF$ lần lượt vuông tại $E, F$ sao cho $\widehat{BAE} = \widehat{BCF} = \alpha$. Gọi $K$ là trung điểm của $AC$, chứng minh tam giác $KEF$ cân tại $K$ và $\widehat{EKF} = 2\alpha$.*

**Lời giải** (h.1).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/532/figures/fig-01-h1.svg' | relative_url }}" alt="Hình 1: Bài toán 1" loading="lazy">
  <figcaption>Hình 1</figcaption>
</figure>

Gọi $M, N$ lần lượt là trung điểm của $AB, BC$ thì $KM$ và $KN$ là đường trung bình của $\triangle ABC \Rightarrow KM = \frac{1}{2}BC$ và $KN = \frac{1}{2}AB$ (1).

Mặt khác: $EM, FN$ lần lượt là các đường trung tuyến ứng với cạnh huyền của $\triangle ABE$ và $\triangle CBF \Rightarrow EM = \frac{1}{2}AB$ và $FN = \frac{1}{2}BC$ (2). Từ (1) và (2) $\Rightarrow KM = NF$ và $EM = NK$ (3).

Lại có:
$$
\begin{cases}
\widehat{EMK} = \widehat{EMA} + \widehat{AMK} = (180^\circ - 2\alpha) + \widehat{ABC} \\
\widehat{KNF} = \widehat{CNF} + \widehat{KNC} = (180^\circ - 2\alpha) + \widehat{ABC}
\end{cases}
$$
$\Rightarrow \widehat{EMK} = \widehat{KNF}$ (4). Từ (3) và (4) suy ra:
$$\triangle EMK = \triangle KNF \text{ (c.g.c)} \Rightarrow KE = KF,\ \widehat{NKF} = \widehat{MEK}$$
$$
\begin{aligned}
\Rightarrow \widehat{EKF} &= \widehat{EKM} + \widehat{MKN} + \widehat{NKF} \\
&= \widehat{EKM} + \widehat{ABC} + \widehat{MEK} = \widehat{EKM} + \widehat{MEK} + \widehat{ABC} \\
&= 180^\circ - \widehat{EMK} + \widehat{ABC} \\
&= 180^\circ - \bigl[(180^\circ - 2\alpha) + \widehat{ABC}\bigr] + \widehat{ABC} = 2\alpha.
\end{aligned}
$$

- Nếu $\alpha = 30^\circ$ thì $\widehat{EKF} = 60^\circ$, từ đó ta có bài toán sau:

**Bài toán 2.** *Cho tam giác $ABC$. Dựng ra ngoài tam giác đó các tam giác $ABE, BCF$ vuông lần lượt tại $E, F$ sao cho $\widehat{BAE} = \widehat{BCF} = 30^\circ$. Gọi $K$ là trung điểm của $AC$. Chứng minh tam giác $KEF$ đều.*

- Nếu $\alpha = 45^\circ$ thì $\widehat{EKF} = 90^\circ$, từ đó ta có bài toán sau:

**Bài toán 3.** *Cho tam giác $ABC$. Dựng ra ngoài tam giác đó các tam giác $ABE, BCF$ vuông cân lần lượt tại $E, F$. Gọi $K$ là trung điểm của $AC$. Chứng minh tam giác $KEF$ vuông cân.*

- Nếu $\alpha = 60^\circ$ thì $\widehat{EKF} = 120^\circ$, từ đó ta có bài toán sau:

**Bài toán 4.** *Cho tam giác $ABC$. Dựng ra ngoài tam giác đó các tam giác $ABE, BCF$ vuông lần lượt tại $E, F$ sao cho $\widehat{BAE} = \widehat{BCF} = 60^\circ$ (bản in ghi $30^\circ$). Gọi $K$ là trung điểm của $AC$. Tính các góc của tam giác $KEF$.*

- Gọi $D$ là điểm đối xứng với $A$ qua $E$ và $G$ là điểm đối xứng của $C$ qua $F$ (h.2). Khi đó ta có $EK, FK$ lần lượt là đường trung bình của $\triangle ACD$ và $\triangle CAG \Rightarrow CD = 2EK$ và $AG = 2KF$.

Mà theo bài toán 1 ta có $KE = KF$ và $\widehat{EKF} = 2\alpha$ nên ta có $CD = AG$ và góc nhọn tạo bởi $CD$ và $AG$ bằng $2\alpha$ (nếu $\alpha < 45^\circ$) hoặc bằng $180^\circ - 2\alpha$ (nếu $\alpha > 45^\circ$). Bằng cách cho $\alpha$ nhận các giá trị đặc biệt bằng $45^\circ$ hay $60^\circ$ ta có các bài toán quen thuộc sau:

**Bài toán 5.** *Cho tam giác $ABC$. Dựng ra ngoài tam giác đó các tam giác $ABD, BCG$ vuông cân tại $B$. Chứng minh rằng $CD = AG$ và $AG \perp CD$.*

**Bài toán 6.** *Cho tam giác $ABC$. Dựng ra ngoài tam giác đó các tam giác đều $ABD, BCG$. Chứng minh rằng $CD = AG$ và tính góc nhọn tạo bởi $CD$ và $AG$ (h.2).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/532/figures/fig-01-h2.svg' | relative_url }}" alt="Hình 2: Bài toán 6" loading="lazy">
  <figcaption>Hình 2</figcaption>
</figure>

- Khi $\alpha = 45^\circ$ thì các tam giác $ABE$ và $BCF$ lần lượt vuông cân tại $E$ và $F$. Ta vẽ thêm $\triangle ADC$ nằm ngoài tam giác $ABC$ và vuông cân tại $D$ (h.3). Khi đó theo bài toán 1 ta có $KE = KF$. Mặt khác $KD = KC$ và $\widehat{DKF} = \widehat{CKE}\ (= 90^\circ + \widehat{KCF}) \Rightarrow \triangle DKF = \triangle CKE$ (c.g.c) $\Rightarrow \widehat{KDF} = \widehat{KCE}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/532/figures/fig-01-h3.svg' | relative_url }}" alt="Hình 3: Bài toán 7" loading="lazy">
  <figcaption>Hình 3</figcaption>
</figure>

Gọi $H, I$ lần lượt là giao điểm của $DF$ với $EC$ và $AC$ ta có $90^\circ = \widehat{KDF} + \widehat{KID} = \widehat{KCE} + \widehat{KID} = \widehat{KCE} + \widehat{HIC} \Rightarrow \triangle HIC$ vuông tại $H \Rightarrow DF \perp CE$. Chứng minh tương tự ta có $EF \perp BD$ và $AF \perp DE$. Từ đó ta có bài toán sau:

**Bài toán 7.** *Cho tam giác $ABC$. Dựng ra ngoài tam giác đó các tam giác vuông cân $ABE, BCF, ADC$ lần lượt tại $E, F, D$. Chứng minh rằng các đường thẳng $EC, BD, AF$ đồng quy.*

- Ở bài toán 5 ta có $AG \perp CD$, gọi $I$ là giao điểm của $AG$ và $CD$. Vì $\widehat{ABD} = \widehat{AID} = 90^\circ$ nên tứ giác $AIBD$ nội tiếp đường tròn, suy ra $\widehat{ADI} = \widehat{ABI}$ (h.4) (1).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/532/figures/fig-01-h4.svg' | relative_url }}" alt="Hình 4: Bài toán 8" loading="lazy">
  <figcaption>Hình 4</figcaption>
</figure>

Dựng ra ngoài $\triangle ABC$ tam giác $APC$ vuông cân tại $P$, ta có $AD = AB\sqrt{2}$ và $AC = AP\sqrt{2} \Rightarrow \frac{AD}{AC} = \frac{AB\sqrt{2}}{AP\sqrt{2}} = \frac{AB}{AP}$ (2). Mặt khác: $\widehat{DAC} = \widehat{BAP}\ (= 90^\circ + \widehat{BAC})$ (3). Từ (2) và (3) $\Rightarrow \triangle DAC \sim \triangle BAP$ (c.g.c) $\Rightarrow \widehat{ADC} = \widehat{ABP}$ (4).

Từ (1) và (4) $\Rightarrow \widehat{ABP} = \widehat{ABI} \Rightarrow$ ba điểm $B, I, P$ thẳng hàng. Từ đó ta có bài toán mới sau:

**Bài toán 8.** *Cho tam giác $ABC$. Dựng ra ngoài tam giác đó các tam giác vuông cân $ABD, BCG$ tại $B$ và $\triangle APC$ vuông cân tại $P$. Chứng minh rằng các đường thẳng $DC, AG$ và $BP$ đồng quy.*

*Chú ý.* Để phù hợp với đối tượng học sinh lớp 8 ta có thể chứng minh $\widehat{ADI} = \widehat{ABI}$ như sau: Gọi $M$ là trung điểm của $AD$, ta có các tam giác $MDI, MBI, MAB$ cân tại $M \Rightarrow$
$$\widehat{ABI} = \widehat{MBI} - \widehat{MBA} = \frac{180^\circ - \widehat{BMI}}{2} - \frac{1}{2}\widehat{DMB} = \frac{180^\circ - (\widehat{BMI} + \widehat{DMB})}{2} = \frac{1}{2}\widehat{AMI} = \widehat{ADI}.$$

- Ở bài toán 3 nếu gọi $M, N, P$ lần lượt là trung điểm của các đoạn thẳng $AD, DG, GC$ (h.5) ta có $MK, MN, NP, KP$ lần lượt là đường trung bình của các tam giác $ADC, ADG, DGC, GCA$, mà ta lại có $MK = KP$ và $MK \perp KP \Rightarrow$ tứ giác $MKPN$ là hình vuông. Từ đó ta có bài toán sau:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/532/figures/fig-01-h5.svg' | relative_url }}" alt="Hình 5: Bài toán 9 và 10" loading="lazy">
  <figcaption>Hình 5</figcaption>
</figure>

**Bài toán 9.** *Cho tam giác $ABC$. Dựng ra ngoài tam giác đó các tam giác vuông cân $ABD, BCG$ tại $B$. Gọi $K, M, N, P$ lần lượt là trung điểm của các đoạn thẳng $AC, AD, DG, GC$. Chứng minh rằng tứ giác $MKPN$ là hình vuông.*

- Do tứ giác $MKPN$ là hình vuông nên $MN = MK$ và $\widehat{NMK} = 90^\circ$, mà $\widehat{BMA} = 90^\circ$ suy ra $\widehat{NMB} = \widehat{KMA}$ (h.5). Xét $\triangle MBN$ và $\triangle MAK$ có: $MN = MK$; $\widehat{NMB} = \widehat{KMA}$; $MB = MA$
$$\Rightarrow \triangle MBN = \triangle MAK \text{ (c.g.c)} \Rightarrow \widehat{MBN} = \widehat{MAK}$$
$$\Rightarrow 45^\circ + \widehat{DBN} = 45^\circ + \widehat{BAC} \Rightarrow \widehat{DBN} = \widehat{BAC} \quad (1).$$
Kéo dài $BN$ cắt $AC$ tại $H$ thì ta có $\widehat{DBN} + \widehat{ABH} = 90^\circ$ (2). Từ (1) và (2) $\Rightarrow \widehat{BAC} + \widehat{ABH} = 90^\circ \Rightarrow BH \perp AC$. Từ đó ta có bài toán quen thuộc sau:

**Bài toán 10.** *Cho tam giác $ABC$ có đường cao $BH$. Dựng ra ngoài tam giác đó các tam giác vuông cân $ABD, BCG$ tại $B$. Chứng minh rằng $BH$ đi qua trung điểm của $DG$.*

- Nếu lấy các điểm $I, J$ lần lượt đối xứng với điểm $B$ qua $M$ và $N$ thì ta có $BJ = AC$ và $AI = AB$ (h.6). Mà $\widehat{DBN} = \widehat{BAC} \Rightarrow \widehat{ABJ} = \widehat{IAC}$. Từ đó suy ra: $\triangle ABJ = \triangle IAC$ (c.g.c) $\Rightarrow \widehat{AJB} = \widehat{ICA}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/532/figures/fig-01-h6.svg' | relative_url }}" alt="Hình 6: Bài toán 11" loading="lazy">
  <figcaption>Hình 6</figcaption>
</figure>

Gọi $K$ là giao điểm của $JA$ và $IC$ thì ta có $90^\circ = \widehat{AJB} + \widehat{JAH} = \widehat{ICA} + \widehat{JAH} \Rightarrow AJ \perp IC$.

Tương tự nếu lấy $E$ đối xứng với $B$ qua $P$ thì ta có $AE \perp CJ$. Như vậy $BH, CI, AE$ là ba đường cao của $\triangle JAC$ nên ba đường thẳng $BH, CI, AE$ đồng quy. Từ đó ta có bài toán quen thuộc sau:

**Bài toán 11.** *Cho tam giác $ABC$ có đường cao $BH$. Dựng ra ngoài tam giác đó các hình vuông $ABDI, BCEG$. Chứng minh rằng các đường thẳng $BH, AE, CI$ đồng quy.*

- Xét bài toán 1 với $\alpha = 45^\circ$ và tam giác $ABC$ được thay bằng tứ giác $ABCD$, vẽ ra ngoài tứ giác đó các tam giác $ABE, BCF, CDM, ADN$ lần lượt vuông cân tại $E, F, M, N$ (h.7).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/532/figures/fig-01-h7.svg' | relative_url }}" alt="Hình 7: Bài toán 12" loading="lazy">
  <figcaption>Hình 7</figcaption>
</figure>

Gọi $I$ là trung điểm của $AC$, theo bài toán 1 ta có $IE = IF$ và $IM = IN$. Mà $90^\circ + \widehat{FIM} = \widehat{FIN} = \widehat{EIM}$ nên ta có:
$$\triangle FIN = \triangle EIM \text{ (c.g.c)} \Rightarrow FN = EM$$
và $\widehat{IEM} = \widehat{IFN}$. Gọi $P, H$ lần lượt là giao điểm của $EM$ với $FI$ và $FN$, ta có
$$90^\circ = \widehat{IEN} + \widehat{IPE} = \widehat{IFN} + \widehat{IPE} = \widehat{IFN} + \widehat{FPH} \Rightarrow \triangle FPH \text{ vuông tại } H \Rightarrow FN \perp EM.$$

Gọi $J, K, L$ lần lượt là trung điểm của các đoạn thẳng $EM, BD, FN$. Vì $\triangle FIN = \triangle EIM$ nên $\triangle MIJ = \triangle NIL$ (c.g.c) $\Rightarrow IJ = IL$ và $\widehat{MIJ} = \widehat{NIL} \Rightarrow \widehat{MIJ} + \widehat{MIL} = \widehat{NIL} + \widehat{MIL} = 90^\circ \Rightarrow \triangle IJL$ vuông cân tại $I$. Tương tự $\triangle JKL$ vuông cân tại $K$, do đó tứ giác $IJKL$ là hình vuông. Từ đó ta có bài toán hay và khó sau:

**Bài toán 12.** *Cho tứ giác $ABCD$. Dựng ra ngoài tứ giác đó các tam giác $ABE, BCF, CDM, ADN$ lần lượt vuông cân tại $E, F, M, N$.*
*a) Chứng minh rằng $EM = FN$ và $EM \perp FN$.*
*b) Gọi $I, J, K, L$ lần lượt là trung điểm của các đoạn thẳng $AC, EM, BD, FN$. Chứng minh rằng tứ giác $IJKL$ là hình vuông.*

- Bây giờ ta thay tứ giác $ABCD$ ở bài toán 12 thành hình bình hành $ABCD$ (h.8). Gọi $I$ là trung điểm của $AC$, vì $ABCD$ là hình bình hành $\Rightarrow AB = CD$ và $AB \parallel CD$. Mà các tam giác $ABE, CDM$ lần lượt vuông cân tại $E, M \Rightarrow EA = \frac{AB}{\sqrt{2}} = \frac{CD}{\sqrt{2}} = CM$ (1).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/532/figures/fig-01-h8.svg' | relative_url }}" alt="Hình 8: Bài toán 13" loading="lazy">
  <figcaption>Hình 8</figcaption>
</figure>

Vì $AB \parallel CD \Rightarrow \widehat{BAC} = \widehat{DCA} \Rightarrow 45^\circ + \widehat{BAC} = 45^\circ + \widehat{DCA} \Rightarrow \widehat{EAB} + \widehat{BAC} = \widehat{MCD} + \widehat{DCA}$ hay $\widehat{EAC} = \widehat{MCA} \Rightarrow AE \parallel CM$ (2). Từ (1) và (2) suy ra tứ giác $EAMC$ là hình bình hành $\Rightarrow IE = IM$. Theo bài toán 1 ta có $IE = IF$ và $IN = IM$. Suy ra $IE = IM = IF = IN$ (3). Mặt khác theo bài toán 12 ta lại có $EM \perp FN$ (4). Từ (3) và (4) suy ra tứ giác $EFMN$ là hình vuông. Từ đó ta có bài toán sau:

**Bài toán 13.** *Cho hình bình hành $ABCD$. Dựng ra ngoài hình bình hành đó các tam giác $ABE, BCF, CDM, ADN$ lần lượt vuông cân tại $E, F, M, N$. Chứng minh rằng tứ giác $EFMN$ là hình vuông.*

- Bên ngoài tứ giác $ABCD$ vẽ các hình vuông $ABEF, BCGH, CDKI, ADMN$ (h.9). Gọi $X, Y, Z, T$ lần lượt là trung điểm của các đoạn thẳng $EH, GI, KM, NF$; $O_1, O_2, O_3, O_4$ lần lượt là tâm của các hình vuông trên. Khi đó theo bài toán 9 ta có các tam giác $O_2XO_1, O_2YO_3, O_3ZO_4, O_4TO_1$ lần lượt vuông cân tại $X, Y, Z, T$. Xét tứ giác $O_1O_2O_3O_4$ có các tam giác vuông cân $O_2XO_1, O_2YO_3, O_3ZO_4, O_4TO_1$ nằm ngoài tứ giác nên theo bài toán 12 ta có $XZ = YT$ và $XZ \perp YT$. Kết hợp bài toán 12 ta có bài toán hay và khó sau:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/532/figures/fig-01-h9.svg' | relative_url }}" alt="Hình 9: Bài toán 14" loading="lazy">
  <figcaption>Hình 9</figcaption>
</figure>

**Bài toán 14** *(Tạp chí Toán Tuổi thơ 2, số 72).* *Cho tứ giác $ABCD$. Gọi $O_1, O_2, O_3, O_4$ theo thứ tự là tâm các hình vuông $ABEF, BCGH, CDKI, ADMN$ có cạnh lần lượt là $AB, BC, CD, DA$ dựng ra phía ngoài tứ giác.*
*a) Chứng minh rằng tứ giác $O_1O_2O_3O_4$ có hai đường chéo bằng nhau và vuông góc với nhau.*
*b) Trung điểm các đường chéo của các tứ giác $ABCD, O_1O_2O_3O_4$ là đỉnh của một hình vuông.*
*c) Gọi $X, Y, Z, T$ lần lượt là trung điểm của các đoạn thẳng $EH, GI, KM, NF$. Chứng minh $XZ = YT$ và $XZ \perp YT$.*

- Bằng cách vẽ ra phía ngoài tứ giác $ABCD$ các tam giác vuông $ABE, BCF, CDM, ADN$ sao cho $\widehat{ABE} = \widehat{CBF} = 30^\circ$ và $\widehat{ADN} = \widehat{CDM} = 30^\circ$ (h.10) ta cũng tạo ra được bài toán sau:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/532/figures/fig-01-h10.svg' | relative_url }}" alt="Hình 10: Bài toán 15" loading="lazy">
  <figcaption>Hình 10</figcaption>
</figure>

**Bài toán 15.** *Cho tứ giác $ABCD$. Dựng ra ngoài tứ giác đó các tam giác vuông $ABE, BCF, CDM, ADN$ sao cho $\widehat{ABE} = \widehat{CBF} = 30^\circ$ và $\widehat{ADN} = \widehat{CDM} = 30^\circ$. Chứng minh rằng $EM = FN$ và hai đường thẳng $EM, FN$ cắt nhau tạo thành một góc bằng $60^\circ$.*

## Các bài tập tự luyện

1. Trên các cạnh của tam giác $ABC$ dựng các tam giác đều $BCA', BAC'$ và $CAB'$ nằm ngoài tam giác $ABC$. Chứng minh rằng:
   a) $AA' = BB' = CC'$.
   b) Ba đường $AA', BB', CC'$ đồng quy tại $O$.

2. Cho tam giác $ABC$. Dựng về phía ngoài tam giác các hình vuông $BCIJ, ABEF, ACMN$ và gọi $O, P, Q$ lần lượt là tâm của chúng. Gọi $D$ là trung điểm $AB$.
   a) Chứng minh rằng $DOP$ là tam giác vuông cân đỉnh $D$.
   b) Chứng minh rằng $AO \perp PQ$ và $AO = PQ$.

3. Cho tam giác $ABC$. Vẽ bên ngoài tam giác các hình vuông $ABDK, BCEF, CAGH$ lần lượt có tâm $O_1, O_2, O_3$.
   a) Chứng minh rằng $BG = KC$ và $BG \perp KC$.
   b) Chứng minh rằng $IO_1 = IO_3$ ($I$ trung điểm $BC$).
   c) Chứng minh rằng $AE = BH$ và $AE \perp BH$.

4. Cho tam giác $ABC$. Phía ngoài tam giác $ABC$ dựng các hình vuông $BCDE, ACFG, ABKH$ rồi vẽ tiếp các hình bình hành $BEQK, CDPF$. Chứng minh rằng tam giác $APQ$ vuông cân.

5. Cho hình bình hành $ABCD$. Ở phía ngoài hình bình hành, vẽ các hình vuông $ABEF$ và $ADGH$.
   a) Chứng minh $AC = FH$ và $AC \perp FH$.
   b) Gọi $O$ là tâm đối xứng của hình vuông $ADGH$. Chứng minh $OF \perp OC$ và $BH \perp CE$.
   c) Chứng minh $\triangle ECG$ vuông cân.

6. Dựng ra phía ngoài tứ giác $ABCD$ các tam giác $BAX, BCY, DCZ, DAT$ cân tại các đỉnh $A$ và $C$ sao cho $\widehat{BAX} = \widehat{DAT} = \widehat{BCY} = \widehat{DCZ} = \alpha$. Gọi $E, F, G, H$ lần lượt là trung điểm của các đoạn thẳng $BX, BY, DZ, DT$. Chứng minh $EG = HF$ và $EG, HF$ cắt nhau tạo thành một góc $\alpha$.
