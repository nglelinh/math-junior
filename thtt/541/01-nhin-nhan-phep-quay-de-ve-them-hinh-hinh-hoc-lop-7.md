---
layout: thtt_article
title: "Nhìn nhận phép quay để vẽ thêm hình trong giải toán hình học lớp 7"
slug: "01-nhin-nhan-phep-quay-de-ve-them-hinh-hinh-hoc-lop-7"
section: "Dành cho Trung học Cơ sở"
author: "Vũ Hữu Chín (GV THCS Hồng Bàng, Q. Hồng Bàng, Hải Phòng)"
issue: 541
month: 7
year: 2022
magazine_pages: "1–10"
pages: "1–10"
lang: vi
permalink: /thtt/541/01-nhin-nhan-phep-quay-de-ve-them-hinh-hinh-hoc-lop-7/
---

<figure class="thtt-fig thtt-sec-banner">
  <img src="{{ '/public/thtt/541/photos/sec-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho Trung học Cơ sở">
</figure>

Để giải bài toán hình học lớp 7 khi cần phải vẽ thêm hình để làm bài là một việc khó khăn với học sinh. Nhưng có một số bài toán khi vẽ thêm hình, nhìn nhận dưới một phép quay trong hình học thì sẽ giúp cho học sinh thuận tiện trong làm bài.

1. Phép quay tâm $O$ góc quay $\alpha$ là một phép biến hình biến mỗi điểm $M$ thành điểm $M'$ sao cho $OM = OM'$ và $(OM, OM') = \alpha$.
2. Phép quay ngược chiều với kim đồng hồ và phép quay cùng chiều với kim đồng hồ.
3. Phép quay với góc $\alpha = 180^\circ$ là phép đối xứng tâm $O$.
4. Phép quay biến đoạn thẳng thành đoạn thẳng có độ dài bằng nó; biến góc thành góc bằng nó; biến tam giác thành tam giác bằng nó.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/541/figures/fig-01-0.svg' | relative_url }}" alt="Minh họa phép quay tâm O góc quay alpha">
</figure>

## I. Bài toán có góc quay $90^\circ$

**Bài 1.1.** Cho $\triangle ABC$ vuông cân tại $A$ và điểm $M$ nằm trong tam giác thỏa mãn $\dfrac{MB}{1} = \dfrac{MA}{2} = \dfrac{MC}{3}$. Tính số đo $\widehat{AMB}$.

**Lời giải.** Vẽ $\triangle ADM$ vuông cân tại $A$, điểm $D$ và $M$ khác phía đối với $AC$.

Ta có $\triangle AMB = \triangle ADC$ (c.g.c). Suy ra $\widehat{ADC} = \widehat{AMB}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/541/figures/fig-01-1.svg' | relative_url }}" alt="Hình vẽ Bài 1.1">
</figure>

Từ $\dfrac{MB}{1} = \dfrac{MA}{2} = \dfrac{MC}{3}$, đặt $MB = a, MA = 2a, MC = 3a$.

Suy ra $CD = BM = a$.

Xét $\triangle ADM$ vuông tại $A$, có $AD = AM = 2a \Rightarrow DM^2 = AD^2 + AM^2$. Suy ra $DM^2 = (2a)^2 + (2a)^2 = 8a^2$.

Xét $\triangle CDM$, có $CD^2 + DM^2 = a^2 + 8a^2 = 9a^2$, $CM^2 = (3a)^2 = 9a^2$.

Do đó $CD^2 + DM^2 = CM^2$, suy ra $\triangle CDM$ vuông tại $D$, nên $\widehat{CDM} = 90^\circ$.

Do đó $\widehat{ADC} = 90^\circ + 45^\circ = 135^\circ$. Vậy $\widehat{AMB} = \widehat{ADC} = 135^\circ$.

*Nhận xét.* Ở đây ta đã xét phép quay tâm $A$ góc quay $90^\circ$, theo chiều ngược chiều kim đồng hồ để dựng hình phụ. Khi đó có $CD = BM$ và $\triangle CDM$ vuông tại $D$.

**Bài 1.2.** Cho $\triangle ABC$ vuông cân tại $A$, điểm $M$ nằm trong tam giác thỏa mãn $MA : MB : MC = \sqrt{3} : \sqrt{2} : 2\sqrt{2}$. Tính số đo các góc $\widehat{AMB}, \widehat{BMC}, \widehat{CMA}$.

**Lời giải.** Từ $MA : MB : MC = \sqrt{3} : \sqrt{2} : 2\sqrt{2}$, đặt $MA = \sqrt{3}a, MB = \sqrt{2}a, MC = 2\sqrt{2}a$.

Dựng $\triangle AMN$ vuông cân tại $A$ sao cho $N$ và $M$ nằm trên hai nửa mặt phẳng bờ $AB$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/541/figures/fig-01-2.svg' | relative_url }}" alt="Hình vẽ Bài 1.2">
</figure>

Có $\triangle ABN = \triangle ACM$ (c.g.c). Suy ra $BN = CM = 2\sqrt{2}a$.

Từ $\triangle AMN$ vuông cân tại $A$, suy ra:
$$MN^2 = AN^2 + AM^2 = (\sqrt{3}a)^2 + (\sqrt{3}a)^2 = 6a^2.$$

Có $MN^2 + BM^2 = 6a^2 + (\sqrt{2}a)^2 = 8a^2$, $BN^2 = CM^2 = (2\sqrt{2}a)^2 = 8a^2$.

Xét $\triangle BMN$ có $MN^2 + BM^2 = BN^2$. Suy ra $\triangle BMN$ vuông tại $M$.

Do đó $\widehat{BMN} = 90^\circ$, suy ra $\widehat{AMB} = 90^\circ + 45^\circ = 135^\circ$.

Xét $\triangle BMN$ vuông tại $M$, có $BM = \sqrt{2}a, BN = 2\sqrt{2}a$. Do đó $BN = 2BM \Rightarrow \widehat{BNM} = 30^\circ$.

Suy ra $\widehat{ANB} = 45^\circ + 30^\circ = 75^\circ$. Do đó $\widehat{AMC} = \widehat{ANB} = 75^\circ$, $\widehat{BMC} = 150^\circ$.

*Nhận xét.* Ở đây ta đã xét phép quay tâm $A$ góc quay $90^\circ$ theo chiều ngược chiều kim đồng hồ để dựng hình phụ. Khi đó $BN = CM$ và $\triangle BMN$ vuông tại $M$.

**Bài 1.3.** Cho hình vuông $ABCD$ có độ dài các cạnh là $1$. Trên các cạnh $BC, CD$ lấy lần lượt các điểm $E$ và $F$. Chứng minh rằng chu vi $\triangle CEF$ bằng $2$ khi và chỉ khi $\widehat{EAF} = 45^\circ$.

**Lời giải.** Trên tia đối của tia $DC$ lấy điểm $I$ sao cho $DI = BE$. Khi đó $\triangle ABE = \triangle ADI$ (c.g.c) $\Rightarrow AE = AI, \widehat{BAE} = \widehat{DAI}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/541/figures/fig-01-3.svg' | relative_url }}" alt="Hình vẽ Bài 1.3">
</figure>

Mà $\widehat{BAE} + \widehat{DAE} = 90^\circ$, suy ra $\widehat{DAI} + \widehat{DAE} = 90^\circ \Rightarrow \widehat{EAI} = 90^\circ$.

- Nếu chu vi $\triangle CEF$ bằng $2$ thì $CE + CF + EF = 2$.

Từ $CE + BE + CF + DF = 2$, suy ra:
$$CE + CF + EF = CE + BE + CF + DF = 2 \Rightarrow EF = BE + DF \Rightarrow EF = DI + DF = IF.$$

Do đó $\triangle AFE = \triangle AFI$ (c.c.c). Suy ra $\widehat{EAF} = \widehat{IAF} = \dfrac{1}{2}\widehat{EAI} = \dfrac{1}{2} \cdot 90^\circ = 45^\circ$.

- Ngược lại, nếu $\widehat{EAF} = 45^\circ \Rightarrow \widehat{IAF} = 90^\circ - 45^\circ = 45^\circ \Rightarrow \widehat{EAF} = \widehat{IAF}$.

Do đó $\triangle AFE = \triangle AFI$ (c.g.c), suy ra $EF = IF = DI + DF = BE + DF$.

Do đó $CE + CF + EF = CE + CF + BE + DF = BC + CD = 2$. Vậy chu vi $\triangle CEF$ bằng $2$.

*Nhận xét.* Xét phép quay tâm $A$ góc quay $90^\circ$, theo chiều kim đồng hồ. Khi đó $BE = DI$ và $\triangle ADI$ vuông tại $D$. Thay đổi giả thiết của bài toán, ta có bài toán mới.

**Bài 1.4.** Cho hình vuông $ABCD$. Lấy điểm $M$ bất kì trên cạnh $CD$. Tia phân giác $\widehat{BAM}$ cắt $BC$ tại $E$, tia phân giác $\widehat{DAM}$ cắt $CD$ tại $F$. Chứng minh $AM \perp EF$.

**Lời giải.** Gọi $AM$ cắt $EF$ tại $H$.

Trên tia đối của tia $DC$ lấy điểm $I$ sao cho $DI = BE \Rightarrow \triangle ABE = \triangle ADI$ (c.g.c) $\Rightarrow \widehat{DAI} = \widehat{EAM}$, $AI = AE$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/541/figures/fig-01-4.svg' | relative_url }}" alt="Hình vẽ Bài 1.4">
</figure>

Suy ra $\widehat{IAF} = \widehat{EAF} = 45^\circ$.

Do đó $\triangle AFI = \triangle AFE$ (c.g.c) $\Rightarrow \widehat{AFD} = \widehat{AFH} \Rightarrow \triangle AFD = \triangle AFH$ (g.c.g).

Do đó $\widehat{ADF} = \widehat{AHF} = 90^\circ$. Vậy $AM \perp EF$.

*Nhận xét.* Từ bài toán trên, ta còn chứng minh được chu vi $\triangle CEF$ bằng $2AB$.

**Bài 1.5.** Cho hình vuông $ABCD$, có cạnh hình vuông bằng $1$ đơn vị. Lấy các điểm $M, N$ lần lượt trên cạnh $BC, CD$ sao cho chu vi $\triangle CMN$ bằng $2$. Đường chéo $BD$ cắt các đoạn $AM, AN$ lần lượt tại $P, Q$. Chứng minh rằng các đoạn thẳng $BP, PQ, QD$ lập thành $3$ cạnh của một tam giác vuông.

**Lời giải.** Trên tia đối của tia $DC$ lấy điểm $E$ sao cho $DE = BM$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/541/figures/fig-01-5.svg' | relative_url }}" alt="Hình vẽ Bài 1.5">
</figure>

Ta có $\triangle ADE = \triangle ABM$ (c.g.c). Suy ra $AE = AM$, $\widehat{AED} = \widehat{AMB}$ (1).

Từ $MC + CN + NM = 2 = MC + BM + CN + DN \Rightarrow MN = BM + DN = DE + DN = EN$ (2).

Từ (1) và (2) suy ra $\triangle ANE = \triangle ANM$ (c.c.c). Suy ra $\widehat{AEN} = \widehat{AMN} = \widehat{AMB}$.

Hạ $AH \perp MN, H \in MN$.

Ta có $\triangle AMH = \triangle AMB$ (cạnh huyền, góc nhọn). Suy ra $AH = AB, \widehat{MAH} = \widehat{MAB}$.

Do đó $\triangle APH = \triangle APB$ (c.g.c). Suy ra $HP = BP, \widehat{AHP} = \widehat{ABP} = 45^\circ$.

Chứng minh tương tự $\triangle AHQ = \triangle ADQ$, suy ra $QH = QD, \widehat{AHQ} = 45^\circ$.

Vậy $\widehat{PHQ} = 45^\circ + 45^\circ = 90^\circ$, suy ra $PQ^2 = HP^2 + HQ^2 = BP^2 + QD^2$.

Do đó các đoạn thẳng $BP, PQ, QD$ lập thành $3$ cạnh của một tam giác vuông.

*Nhận xét.* Xét phép quay tâm $A$ góc quay $90^\circ$, theo chiều kim đồng hồ để dựng thêm hình phụ. Khi đó $BM = DE$ và $\triangle ADE$ vuông tại $D$.

**Bài 1.6.** Trong hình vuông $ABCD$ lấy hai điểm $P, Q$ sao cho $BP \parallel DQ$ và $BP^2 + DQ^2 = PQ^2$. Hãy tính số đo $\widehat{PAQ}$.

**Lời giải.** *Cách 1.* Trên nửa mặt phẳng bờ $BC$ chứa điểm $A$ vẽ điểm $E$ sao cho $AE = AQ, AE \perp AQ$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/541/figures/fig-01-6a.svg' | relative_url }}" alt="Hình vẽ Bài 1.6 Cách 1">
</figure>

Khi đó $\triangle ADQ = \triangle ABE$ (c.g.c) $\Rightarrow DQ = BE, \widehat{AQD} = \widehat{AEB}$. Gọi $DQ$ cắt $EB$ tại $I$. Có $\widehat{AQD} + \widehat{AQI} = 180^\circ \Rightarrow \widehat{AEB} + \widehat{AQI} = 180^\circ$.

Mà $\widehat{AQI} + \widehat{AEB} + \widehat{QIB} = 360^\circ - \widehat{QAE} = 360^\circ - 90^\circ = 270^\circ$, suy ra $\widehat{QIB} = 90^\circ \Rightarrow DI \perp EI$. Mà $BP \parallel DQ$ suy ra $BP \perp BE$. Ta có:
$$PQ^2 = BP^2 + DQ^2 = BP^2 + BE^2 = PE^2 \Rightarrow PQ = PE.$$

Suy ra $\triangle APQ = \triangle APE$ (c.c.c) $\Rightarrow \widehat{PAQ} = 45^\circ$.

*Cách 2.* Trên nửa mặt phẳng bờ $BC$ chứa $A$ vẽ điểm $E$ sao cho $BE \perp BP, BE = DQ$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/541/figures/fig-01-6b.svg' | relative_url }}" alt="Hình vẽ Bài 1.6 Cách 2">
</figure>

Ta có $PQ^2 = BP^2 + DQ^2 = BP^2 + BE^2 = PE^2$. Suy ra $PQ = PE$ (1).

Gọi $F$ là giao điểm của $BP$ và $AD$, do $BP \parallel DQ$. Suy ra $\widehat{ADQ} = \widehat{AFB}$, mà $\widehat{AFB} + \widehat{ABF} = 90^\circ = \widehat{ABE} + \widehat{ABF} \Rightarrow \widehat{AFB} = \widehat{ABE} \Rightarrow \widehat{ADQ} = \widehat{ABE}$.

Xét $\triangle ABE$ và $\triangle ADQ$ có $AB = AD, \widehat{ABE} = \widehat{ADQ}, BE = DQ$.

Suy ra $\triangle ABE = \triangle ADQ$ (c.g.c). Suy ra $AE = AQ, \widehat{BAE} = \widehat{DAQ} \Rightarrow \widehat{QAE} = 90^\circ$ (2).

Từ (1) và (2) suy ra $\triangle APQ = \triangle APE$ (c.c.c). Suy ra $\widehat{PAQ} = \widehat{PAE} = 90^\circ : 2 = 45^\circ$.

*Nhận xét.* Trong cách 1, xét phép quay tâm $A$ góc quay $90^\circ$, theo chiều kim đồng hồ để dựng thêm hình phụ. Khi đó $BE = DQ, BE \perp DQ$. Trong cách 2, vẽ $\triangle BEP$ vuông tại $B$ với $BE = DQ$. Từ đó có $PQ = PE$.

**Bài 1.7.** Cho hình vuông $ABCD$ cạnh $a$. Trên cạnh $BC$ và $CD$ lần lượt lấy các điểm $M$ và $N$ di động sao cho $\widehat{MAN} = 45^\circ$.

a) Xác định vị trí của điểm $M$ và $N$ sao cho $MN$ lớn nhất.

b) Xác định vị trí của điểm $M$ và $N$ sao cho $MN$ nhỏ nhất.

**Lời giải.** a) Trên tia đối của tia $DC$ lấy điểm $E$ sao cho $DE = BM$. Hạ $AI \perp MN$, ta chứng minh được $\triangle ABM = \triangle ADE$ (c.g.c).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/541/figures/fig-01-7a.svg' | relative_url }}" alt="Hình vẽ Bài 1.7a">
</figure>

Suy ra $\triangle ANE = \triangle ANM$ (c.g.c) $\Rightarrow AD = AI = a$.

Suy ra $\triangle AND = \triangle ANI$ (cạnh huyền, cạnh góc vuông). Do đó $S_{ABCD} = S_{AMN} + S_{ABM} + S_{ADN} + S_{CMN}$.

Suy ra:
$$a^2 = S_{AMN} + S_{ADE} + S_{ADN} + S_{CMN} = S_{AMN} + S_{AEN} + S_{CMN}$$
$$\Rightarrow a^2 = 2S_{AMN} + \dfrac{1}{2}CM \cdot CN \Rightarrow AI \cdot MN = a^2 - \dfrac{1}{2}CM \cdot CN \le a^2.$$

Mà $AI = a$ nên $MN \le a$. Do đó $MN$ lớn nhất bằng $a$ khi $\left[\begin{array}{l} CM = 0 \\ CN = 0 \end{array}\right. \Leftrightarrow \left[\begin{array}{l} N \equiv D \\ M \equiv B \end{array}\right.$.

b) Từ $\widehat{MAN} = 45^\circ$ suy ra $MN = EN$. Do đó $MN$ nhỏ nhất $\Leftrightarrow EN$ nhỏ nhất.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/541/figures/fig-01-7b.svg' | relative_url }}" alt="Hình vẽ Bài 1.7b">
</figure>

Ta chứng minh nếu $AD$ là phân giác $\widehat{EAN} = 45^\circ$ thì $EN$ đạt giá trị nhỏ nhất.

Xét $\widehat{E_1 A N_1} = 45^\circ$ sao cho $E_1, N_1 \in EN$ và tia $AD$ nằm giữa tia $AN_1$ và $AE_1$.

Ta có $\widehat{AEN} < 90^\circ \Rightarrow \widehat{AEE_1} > 90^\circ$. Xét $\triangle AEE_1$ có $\widehat{AEE_1} > \widehat{AE_1 E}$. Suy ra $AE_1 > AE = AN > AN_1$.

Lấy điểm $F$ trên cạnh $AE_1$ với $AF = AN_1$. Suy ra $F$ nằm giữa $A$ và $E_1$.

Do đó $\triangle AEF = \triangle ANN_1$ (c.g.c) $\Rightarrow S_{AEF} = S_{ANN_1} \Rightarrow S_{AEE_1} > S_{ANN_1} \Rightarrow S_{AE_1 N_1} > S_{AEN}$.

Mà hai tam giác này cùng chiều cao $AD \Rightarrow E_1 N_1 > EN$.

Do đó $MN$ nhỏ nhất $\Leftrightarrow AD$ là phân giác $\widehat{EAN} \Leftrightarrow AM = AN \Leftrightarrow AM, AN$ lần lượt là phân giác $\widehat{BAC}$ và $\widehat{DAC}$.

*Nhận xét.* Xét phép quay tâm $A$ góc quay $90^\circ$, theo chiều kim đồng hồ để dựng thêm hình phụ. Khi đó $BM = DE$ và $\triangle ADE$ vuông tại $D$. Bài toán tìm vị trí của điểm $M$ và $N$ để $MN$ lớn nhất, nhỏ nhất. Dựa vào bất đẳng thức cơ bản tìm được vị trí của điểm $M$ và $N$ để diện tích tam giác $CMN$ đạt giá trị lớn nhất. Ta có bài toán:

**Bài 1.8.** Cho hình vuông $ABCD$, các điểm $M, N$ lần lượt trên cạnh $BC, CD$ sao cho $\widehat{MAN} = 45^\circ$. Hãy tìm vị trí điểm $M, N$ để cho diện tích tam giác $CMN$ đạt giá trị lớn nhất.

**Lời giải.** Đặt $a$ là cạnh của hình vuông $ABCD$. Trên tia đối của tia $DC$, lấy điểm $E$ sao cho $DE = BM$. Ta có $\triangle ADE = \triangle ABM$ (c.g.c), do đó $AE = AM, \widehat{EAD} = \widehat{MAB}$. Suy ra:
$$\widehat{EAN} = \widehat{EAD} + \widehat{DAN} = \widehat{MAB} + \widehat{DAN} = 90^\circ - 45^\circ = 45^\circ.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/541/figures/fig-01-8.svg' | relative_url }}" alt="Hình vẽ Bài 1.8">
</figure>

Do đó $\triangle EAN = \triangle MAN$ (c.g.c). Suy ra:
$$MN = EN = ED + DN = BM + DN = 2a - CM - CN \quad (1).$$

Lại có $\triangle CMN$ vuông tại $C$, nên $MN = \sqrt{CM^2 + CN^2}$. Thay vào (1) ta có:
$$\sqrt{CM^2 + CN^2} = 2a - (CM + CN) \Leftrightarrow 2a = (CM + CN) + \sqrt{CM^2 + CN^2} \quad (2).$$

Mà $CM + CN \ge 2\sqrt{CM \cdot CN}$, $\sqrt{CM^2 + CN^2} \ge \sqrt{2CM \cdot CN}$, do đó:
$$2a \ge 2\sqrt{CM \cdot CN} + \sqrt{2CM \cdot CN} \Leftrightarrow \sqrt{CM \cdot CN} \le \dfrac{2a}{2 + \sqrt{2}} \Leftrightarrow CM \cdot CN \le \left(\dfrac{2a}{2 + \sqrt{2}}\right)^2.$$

Suy ra $S_{CMN} = \dfrac{1}{2}CM \cdot CN \le \dfrac{1}{2}\left(\dfrac{2a}{2 + \sqrt{2}}\right)^2$.

Vậy $\max S_{CMN} = \dfrac{a^2}{3 + 2\sqrt{2}} \Leftrightarrow CM = CN \Leftrightarrow DN = a - CN = a - CM = BM$ và ta có $\triangle ADN = \triangle ABM$ (c.g.c) hay $\widehat{BAM} = \widehat{DAN} = 22^\circ 30'$. Vậy vị trí của điểm $M, N$ để diện tích $\triangle CMN$ đạt giá trị lớn nhất là $\widehat{BAM} = 22^\circ 30'$.

## II. Bài toán có góc quay $60^\circ$

**Bài 2.1.** Cho $\widehat{xOy} = 60^\circ$, trên tia $Ox, Oy$ thứ tự lấy điểm $A, B$ sao cho $OA = OB$. Lấy điểm $M$ nằm trong $\widehat{xOy}$ và nằm ngoài $\triangle OAB$ sao cho $\widehat{AMO} = 15^\circ$. Cho biết $MA = \sqrt{2}\text{ cm}, MB = 2\text{ cm}$. Tính độ dài $AB, OM$ và $\widehat{BMO}$.

**Lời giải.** Dựng $\triangle OMN$ đều sao cho $M$ và $N$ nằm trên hai nửa mặt phẳng bờ $Oy$.

Ta có $\widehat{AOM} = \widehat{BON}$. Suy ra $\triangle AOM = \triangle BON$ (c.g.c). Do đó:
$$\widehat{AMO} = \widehat{BNO} = 15^\circ \Rightarrow \widehat{BNM} = 60^\circ - 15^\circ = 45^\circ.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/541/figures/fig-01-9.svg' | relative_url }}" alt="Hình vẽ Bài 2.1">
</figure>

Hạ $BP \perp MN, P \in MN$, ta có $\triangle BPN$ vuông cân tại $P$ và $BN = AM = \sqrt{2}$. Suy ra $BP = PN = 1$.

Xét $\triangle BMP$ vuông tại $P$, $BM = 2, BP = 1$. Suy ra:
$$\widehat{BMP} = 30^\circ \Rightarrow \widehat{BMO} = 30^\circ \Rightarrow \widehat{AMB} = 30^\circ + 15^\circ = 45^\circ.$$

Xét $\triangle ABM$, có $AM = \sqrt{2}, BM = 2, \widehat{AMB} = 45^\circ$. Suy ra $\triangle AMB$ vuông cân tại $A$. Suy ra $AM = AB = \sqrt{2}$.

Ta có $\triangle BPM$ vuông tại $P$, nên $MP^2 = MB^2 - BP^2 = 2^2 - 1^2 = 3 \Rightarrow MP = \sqrt{3}$.

Do đó $OM = MN = MP + PN = \sqrt{3} + 1$.

Vậy $OM = \sqrt{3} + 1\text{ (cm)}, AB = \sqrt{2}\text{ (cm)}, \widehat{BMO} = 30^\circ$.

*Nhận xét.* Xét phép quay tâm $O$ góc quay $60^\circ$, theo chiều ngược chiều kim đồng hồ để dựng thêm hình phụ. Khi đó $AM = BN$ và $\widehat{AMO} = \widehat{BNO} = 15^\circ$.

**Bài 2.2.** Cho $\triangle ABC$ cân tại $A$, có $\widehat{A} = 80^\circ$. Gọi $M$ là điểm nằm trong tam giác sao cho $\widehat{MBA} = 40^\circ, \widehat{MAB} = 60^\circ$. Tính $\widehat{AMC}$.

**Lời giải.** Gọi $BM$ cắt $AC$ tại $D$, dựng $\triangle ABH$ đều với $H$ và $C$ cùng nằm trên nửa mặt phẳng bờ $AB$. Kẻ tia phân giác của $\widehat{CAH}$ cắt $BD$ tại $G$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/541/figures/fig-01-10.svg' | relative_url }}" alt="Hình vẽ Bài 2.2">
</figure>

Ta có $\widehat{CAH} = 80^\circ - 60^\circ = 20^\circ \Rightarrow \widehat{CAG} = \widehat{HAG} = \widehat{CBG} = \widehat{CBH} = 10^\circ$.

Xét $\triangle ABM$ có $\widehat{MBA} = 40^\circ, \widehat{MAB} = 60^\circ$. Suy ra $\widehat{AMB} = \widehat{GMH} = 80^\circ$.

Xét $\triangle ABG$ có $\widehat{ABG} = 40^\circ, \widehat{BAG} = 60^\circ + 10^\circ = 70^\circ$, nên $\triangle ABG$ cân tại $B$. Suy ra $BG = BA = BH = AC = AH$.

Suy ra $\triangle AGC = \triangle AGH, \triangle BCG = \triangle BCH$.

Do đó $CG = GH = CH$, nên $\triangle CHG$ đều. Suy ra $\widehat{CHG} = 60^\circ \Rightarrow \widehat{GHM} = 80^\circ - 60^\circ = 20^\circ$.

Xét $\triangle MHG$ có $\widehat{GHM} = 20^\circ, \widehat{GMH} = 80^\circ$. Suy ra $\triangle MHG$ cân tại $H$.

Do đó $HM = HG = HC$, nên $\triangle HMC$ cân tại $H$.

Lại có $\widehat{MHC} = 80^\circ \Rightarrow \widehat{HMC} = 50^\circ \Rightarrow \widehat{AMC} = 130^\circ$.

*Nhận xét.* Xét phép quay tâm $A$ góc quay $60^\circ$, theo chiều ngược chiều kim đồng hồ để dựng thêm hình phụ. Khi đó $AB = AH = AC$ và $\widehat{CAG} = \widehat{HAG} = \widehat{CBG} = \widehat{CBH} = 10^\circ$.

**Bài 2.3.** Cho tam giác $\triangle ABC$ cân tại $A$ có $\widehat{A} = 80^\circ$. Trên cạnh $BC$ lấy điểm $D$ sao cho $\widehat{CAD} = 30^\circ$; trên cạnh $AC$ lấy điểm $E$ sao cho $\widehat{ABE} = 30^\circ$. Gọi $I$ là giao điểm của $AD$ và $BE$. Chứng minh $\triangle IDE$ cân.

**Lời giải.** Dựng $\triangle ABF$ đều với $F$ và $D$ cùng nằm trên nửa mặt phẳng bờ $AB$. Lấy điểm $K$ trên $BI$ sao cho $\widehat{BAK} = 10^\circ$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/541/figures/fig-01-11.svg' | relative_url }}" alt="Hình vẽ Bài 2.3">
</figure>

Từ $\triangle ABC$ cân tại $A$ nên $\widehat{ABC} = (180^\circ - 80^\circ) : 2 = 50^\circ$.

Lại có $\widehat{BAD} = 80^\circ - 30^\circ = 50^\circ$. Suy ra $\widehat{ABC} = \widehat{BAD} = 50^\circ$. Suy ra $\triangle ABD$ cân tại $D$, nên $AD = BD \Rightarrow \triangle FDA = \triangle FDB$ (c.c.c). Do đó $\widehat{AFD} = 60^\circ : 2 = 30^\circ \Rightarrow \widehat{AFD} = \widehat{ABK} = 30^\circ$, ta có $\widehat{DAF} = \widehat{KAB} = 10^\circ$. Suy ra $\triangle ADF = \triangle AKB$ (g.c.g), nên $AD = AK$ (1).

Ta có $\widehat{AEB} = 180^\circ - 80^\circ - 30^\circ = 70^\circ$; $\widehat{EAK} = 80^\circ - 10^\circ = 70^\circ$.

Từ đó $\widehat{AEB} = \widehat{EAK} \Rightarrow \triangle KAE$ cân tại $K \Rightarrow AK = KE$ (2).

Từ (1) và (2) suy ra $AD = KE$ (3).

Có $\widehat{IAK} = 40^\circ, \widehat{IKA} = 40^\circ \Rightarrow \triangle IAK$ cân tại $I$. Suy ra $IA = IK$ (4).

Từ (3) và (4) suy ra $AD - IA = KE - IK \Rightarrow ID = IE \Rightarrow \triangle IDE$ cân tại $I$.

*Nhận xét.* Xét phép quay tâm $A$ góc quay $60^\circ$, theo chiều ngược chiều kim đồng hồ để dựng thêm hình phụ. Khi đó $AD = AK$.

**Bài 2.4.** Cho $\triangle ABC$ có $\widehat{BAC} = 45^\circ$, $AM$ là đường trung tuyến, $AD$ là đường phân giác trong của $\triangle MAC$. Kẻ $DK \perp AB\ (K \in AB)$; gọi $I$ giao điểm của $AM$ với $DK$. Chứng minh rằng nếu $AM$ là tia phân giác của $\widehat{BAD}$ thì $BI$ là tia phân giác của $\widehat{ABC}$.

**Lời giải.** Nếu $AM$ là tia phân giác của $\widehat{BAD}$ thì ta có $\widehat{BAM} = \widehat{MAD} = \widehat{DAC} = 15^\circ$.

Trên nửa mặt phẳng bờ $AC$ chứa $B$ ta dựng $\triangle ACE$ đều, khi đó $AM$ là tia phân giác của $\widehat{EAC}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/541/figures/fig-01-12.svg' | relative_url }}" alt="Hình vẽ Bài 2.4">
</figure>

Do đó $\triangle ACM = \triangle AEM$ (c.g.c). Suy ra $MC = ME$, mà $MC = MB$. Suy ra $MC = MB = ME$.

Do đó $\triangle BEC$ vuông tại $E$ (1). Vì $\triangle ACE$ đều, nên $AM \perp EC \Rightarrow AM \parallel EB$.

Suy ra $\widehat{EBA} = \widehat{MAB} = 15^\circ$. Lại có $\widehat{EAB} = 60^\circ - 45^\circ = 15^\circ$. Từ đó $\widehat{EAB} = \widehat{EBA} \Rightarrow EB = EA = EC$ (2).

Từ (1) và (2) suy ra $\triangle BCE$ vuông cân tại $E$.

Vậy $\widehat{ABC} = \widehat{EBC} - \widehat{EBA} = 45^\circ - 15^\circ = 30^\circ = \widehat{BAD}$.

Do đó $\triangle ABD$ cân tại $D$. Từ đó $DK$ là phân giác của $\widehat{ADB}$ (vì $DK \perp AB$). Nên $I$ là giao điểm hai đường phân giác $AM, DK$ của $\triangle ABD$.

Suy ra $BI$ là tia phân giác của $\widehat{ABD}$.

*Nhận xét.* Xét phép quay tâm $A$ góc quay $60^\circ$, theo chiều ngược chiều kim đồng hồ để dựng thêm hình phụ. Khi đó $AC = AE, MB = MC = ME$.

**Bài 2.5.** Cho hình chữ nhật $ABCD$ với $AB = 2AD$, $M$ là trung điểm đoạn $AB$. Trên cạnh $AB$ lấy điểm $H$ sao cho $\widehat{ADH} = 15^\circ$. Hai đường thẳng $CH$ và $DM$ cắt nhau tại $K$. So sánh độ dài các đoạn thẳng $DH$ và $DK$.

**Lời giải.** Trên nửa mặt phẳng chứa điểm $C$ có bờ là đường thẳng $DH$, dựng $\triangle DHN$ đều. Gọi $Q$ là trung điểm của $CD$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/541/figures/fig-01-13.svg' | relative_url }}" alt="Hình vẽ Bài 2.5">
</figure>

Ta có $AD = DQ, \widehat{ADH} = \widehat{QDN} = 15^\circ, DH = DN \Rightarrow \triangle ADH = \triangle QDN$ (c.g.c) $\Rightarrow \widehat{NQD} = \widehat{HAD} = 90^\circ$.

Do đó $\triangle NQD = \triangle NQC$ (c.g.c). Suy ra $\widehat{NCQ} = \widehat{NDQ} = 15^\circ \Rightarrow \widehat{DNC} = 150^\circ$.

Từ đó $\widehat{CNH} = 360^\circ - 60^\circ - 150^\circ = 150^\circ$.

Suy ra $\triangle CND = \triangle CNH$ (c.g.c) $\Rightarrow CD = CH$. Do đó $\triangle CDH$ cân tại $C$, suy ra $\widehat{CHD} = \widehat{CDH} = 90^\circ - 15^\circ = 75^\circ$ (1).

Có $\triangle ADM$ vuông cân tại $A$, nên $\widehat{HDK} = 45^\circ - 15^\circ = 30^\circ$ (2).

Xét $\triangle DHK$, từ (1) và (2) suy ra $\widehat{DKH} = 75^\circ$. Do đó $\widehat{DKH} = \widehat{DHK} = 75^\circ$, suy ra $\triangle DHK$ cân tại $D$. Vậy $DH = DK$.

*Nhận xét.* Xét phép quay tâm $D$ góc quay $60^\circ$, theo chiều kim đồng hồ để dựng thêm hình phụ. Khi đó $DH = DN, AH = NQ$.

**Bài 2.6.** Cho $AP, BQ$ là đường phân giác trong của $\triangle ABC$. Biết rằng $\widehat{BAC} = 60^\circ$, $AB + BP = AQ + QB$. Tính $\widehat{B}, \widehat{C}$ của $\triangle ABC$.

**Lời giải.** Trên tia đối của tia $BA$ lấy điểm $D$ sao cho $BP = BD$.

Vẽ $\triangle ADE$ đều với $E, C$ cùng nằm trên nửa mặt phẳng bờ $AB$, ta có $E$ thuộc tia $AC$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/541/figures/fig-01-14a.svg' | relative_url }}" alt="Hình vẽ Bài 2.6 trường hợp 1">
</figure>

Suy ra $\triangle BDP$ cân tại $B$, nên $\widehat{BDP} = \widehat{BPD}$.

Mà $\widehat{ABC} = \widehat{BDP} + \widehat{BPD} \Rightarrow 2\widehat{ABQ} = 2\widehat{BDP}$. Do đó $\widehat{BDP} = \widehat{BPD} = \widehat{ABQ} = \widehat{CBQ}$.

Từ $AQ + QE = AB + BD = AB + BP = AQ + QB$ suy ra $QE = QB$, nên $\triangle QBE$ cân tại $Q \Rightarrow \widehat{QBE} = \widehat{QEB}$ (1).

Từ $\triangle ADE$ đều, mà $AP$ là phân giác của $\widehat{DAE}$ do đó $AP$ là trung trực của $DE$, suy ra $PD = PE, \widehat{ADP} = \widehat{AEP}$.

Suy ra $\widehat{CBQ} = \widehat{AEP}$ (2). Ta chứng minh $E \equiv C$.

- Xét điểm $E$ thuộc tia đối của tia $CA$. Từ (1) và (2) suy ra $\widehat{QBE} - \widehat{CBQ} = \widehat{QEB} - \widehat{AEP} \Rightarrow \widehat{PBE} = \widehat{PEB}$.

Từ đó $PE = PB = PD \Rightarrow PB = PD = BD$, vô lí.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/541/figures/fig-01-14b.svg' | relative_url }}" alt="Hình vẽ Bài 2.6 trường hợp 2">
</figure>

- Xét điểm $E$ thuộc tia $CA$. Từ (1) và (2) suy ra $\widehat{CBQ} - \widehat{QBE} = \widehat{AEP} - \widehat{QEB} \Rightarrow \widehat{PBE} = \widehat{PEB}$.

Suy ra $PE = PB = PD \Rightarrow PB = PD = BD$, vô lí.

Vậy $E \equiv C$. Suy ra $\triangle BQC$ cân tại $Q$, nên $\widehat{ACB} = \widehat{QBE} = \dfrac{1}{2}\widehat{ABC}$.

Do đó $\widehat{ACB} + \widehat{ABC} = 180^\circ - 60^\circ \Rightarrow 3\widehat{ACB} = 120^\circ$.

Vậy $\widehat{ACB} = 40^\circ, \widehat{ABC} = 80^\circ$.

*Nhận xét.* Xét phép quay tâm $A$ góc quay $60^\circ$, theo chiều ngược chiều kim đồng hồ. Khi đó $AD = AE, PD = PE$.

**Bài 2.7.** Cho $\triangle ABC$ đều và điểm $M$ bất kì. Chứng minh trong ba đoạn thẳng $MA, MB, MC$ mỗi đoạn thẳng không lớn hơn tổng của hai đoạn thẳng kia.

**Lời giải.** Ta chứng minh $MA + MB \ge MC$. (Tương tự chứng minh $MA + MC \ge MB$, $MB + MC \ge MA$).

Xét các trường hợp:

a) Điểm $M$ thuộc nửa mặt phẳng bờ $AB$ không chứa điểm $C$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/541/figures/fig-01-15a.svg' | relative_url }}" alt="Hình vẽ Bài 2.7a">
</figure>

Vẽ $\triangle BMN$ đều với điểm $M$ và $N$ nằm trên hai nửa mặt phẳng bờ $AB$.

Ta có $\triangle BMA = \triangle BNC$ (c.g.c) $\Rightarrow MA = NC$ (1).

Ta có $BM = MN = NB$. Xét $\triangle CMN$ (có thể suy biến), ta có $MN + NC \ge MC \Rightarrow MB + MA \ge MC$.

b) Điểm $M$ thuộc nửa mặt phẳng bờ $AB$ chứa điểm $C$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/541/figures/fig-01-15b.svg' | relative_url }}" alt="Hình vẽ Bài 2.7b">
</figure>

Vẽ $\triangle BMN$ đều với điểm $M$ và $N$ nằm trên hai nửa mặt phẳng bờ $BC$.

Ta có $\triangle BMA = \triangle BNC$ (c.g.c) $\Rightarrow MA = NC$. Tương tự phần a) ta chứng minh được $MB + MA \ge MC$.

c) Điểm $M$ thuộc đường thẳng $AB$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/541/figures/fig-01-15c.svg' | relative_url }}" alt="Hình vẽ Bài 2.7c">
</figure>

- Với điểm $M$ thuộc cạnh $AB$. Ta có $\widehat{AMC} + \widehat{BMC} = 180^\circ$. Suy ra $\widehat{AMC} \ge 90^\circ$ hoặc $\widehat{BMC} \ge 90^\circ$. Nếu $\widehat{BMC} \ge 90^\circ$ (trường hợp $\widehat{AMC} \ge 90^\circ$ chứng minh tương tự), xét $\triangle BMC$, vì $BC > MC$ nên $AB > MC$. Do đó $MA + MB > MC$.
- Với điểm $M$ thuộc tia đối của tia $BA$ (hoặc tia đối của tia $AB$). Suy ra $MA + MB > AB + MB = BC + MB > MC$.
- Với điểm $M \equiv A$ hoặc $M \equiv B$ thì $MA + MB = MC$.

*Kết luận:* Trong mọi trường hợp ta có $MA + MB \ge MC$.

*Nhận xét.* Xét phép quay tâm $B$ góc quay $60^\circ$, theo chiều ngược chiều hay cùng chiều kim đồng hồ tùy theo từng trường hợp của bài toán. Khi đó có $MA = NC$.

## III. Bài toán có góc quay khác góc quay $90^\circ, 60^\circ$

**Bài 3.1.** Cho $\triangle ABC$ cân có $\widehat{ACB} = 100^\circ$. Kẻ phân giác trong của $\widehat{BAC}$ cắt $BC$ tại $D$. Chứng minh $AD + DC = AB$.

**Lời giải.** Hạ $DM \perp AB, DN \perp AC\ (M \in AB, N \in AC)$. Suy ra $DM = DN$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/541/figures/fig-01-16.svg' | relative_url }}" alt="Hình vẽ Bài 3.1">
</figure>

Do $\widehat{ACB} > 90^\circ$ nên $N$ thuộc tia đối tia $CA$. Trên tia $MB$ lấy điểm $E$ sao cho $NC = ME$. Suy ra $\triangle DNC = \triangle DME$ (c.g.c), nên $DC = DE$ (1).

Suy ra $\widehat{DEM} = \widehat{DNC} = 180^\circ - 100^\circ = 80^\circ$.

Có $\widehat{CAB} = \widehat{CBA} = 40^\circ$, $\widehat{BAD} = \widehat{CAD} = 20^\circ$.

Xét $\triangle ADE$, có $\widehat{DEA} = 80^\circ, \widehat{DAE} = 20^\circ \Rightarrow \widehat{ADE} = 80^\circ$. Nên $\triangle ADE$ cân tại $A$, suy ra $AD = AE$.

Xét $\triangle BDE$ có $\widehat{DEA} = 80^\circ, \widehat{DBE} = 40^\circ \Rightarrow \widehat{BDE} = 40^\circ$. Do đó $\triangle EBD$ cân tại $E \Rightarrow BE = DE$ (2).

Từ (1) và (2) suy ra $DC = BE$, mà $AD = AE$. Do đó $AB = AE + EB = AD + CD$.

*Nhận xét.* Xét phép quay tâm $D$ góc quay $\widehat{NDM}$ theo chiều ngược chiều kim đồng hồ. Khi đó có $DC = DE$.

**Bài 3.2.** Cho $\triangle ABC$, các điểm $E, F$ theo thứ tự nằm trên các cạnh $AC, AB$ sao cho $\widehat{ABE} = \dfrac{1}{3}\widehat{ABC}$; $\widehat{ACF} = \dfrac{1}{3}\widehat{ACB}$. Gọi $O$ là giao điểm của $BE$ và $CF$. Chứng minh rằng nếu $OE = OF$ thì $AB = AC$ hoặc $\widehat{BAC} = 90^\circ$.

**Lời giải.** Không mất tính tổng quát, giả sử $OB \ge OC$.

**TH1:** Nếu $OB = OC$ thì $\widehat{OBC} = \widehat{OCB} \Rightarrow \dfrac{2}{3}\widehat{ABC} = \dfrac{2}{3}\widehat{ACB} \Rightarrow \widehat{ABC} = \widehat{ACB}$. Do đó $\triangle ABC$ cân tại $A$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/541/figures/fig-01-17a.svg' | relative_url }}" alt="Hình vẽ Bài 3.2 TH1">
</figure>

**TH2:** Nếu $OB > OC$. Trên cạnh $OB$ lấy điểm $D$ sao cho $OD = OC$. Gọi $I$ là giao điểm $3$ đường phân giác trong của $\triangle OBC$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/541/figures/fig-01-17b.svg' | relative_url }}" alt="Hình vẽ Bài 3.2 TH2">
</figure>

Ta có $\triangle ODF = \triangle OCE$ (c.g.c) $\Rightarrow \widehat{ODF} = \widehat{OCE}$ (1).

Có $\triangle OID = \triangle OIC$ (c.g.c) $\Rightarrow \widehat{ODI} = \widehat{OCI}$ (2).

Do $\widehat{OBF} = \dfrac{1}{3}\widehat{ABC} = \widehat{OBI} = \widehat{IBC}$ nên $\widehat{OCE} = \dfrac{1}{3}\widehat{ACB} = \widehat{OCI} = \widehat{ICB}$ (3).

Từ (1), (2) và (3) suy ra $\widehat{ODF} = \widehat{ODI}$. Do đó $\widehat{FDB} = \widehat{IDB}$. Suy ra $\triangle BDF = \triangle BDI$ (g.c.g) $\Rightarrow DF = DI \Rightarrow \triangle ODF = \triangle ODI$ (c.g.c). Suy ra:
$$\widehat{DOF} = \widehat{DOI} = \widehat{COE} = \widehat{COI} \Rightarrow \widehat{COI} = \widehat{DOI} = 60^\circ \Rightarrow \widehat{BOC} = 120^\circ,\ \widehat{OBC} + \widehat{OCB} = 60^\circ.$$

Do đó $\dfrac{2}{3}\widehat{ABC} + \dfrac{2}{3}\widehat{ACB} = 60^\circ \Rightarrow 2(\widehat{ABC} + \widehat{ACB}) = 180^\circ \Rightarrow \widehat{BAC} = 90^\circ$.

*Nhận xét.* Xét phép quay tâm $O$ góc quay $\widehat{EOF}$, theo chiều kim đồng hồ. Khi đó có $OF = OE, OC = OD, \widehat{ODI} = \widehat{OCI}$.

**Bài 3.3.** Cho $\triangle ABC$ có $\widehat{A} = 90^\circ, AB = AC$. Tia phân giác của $\widehat{B}$ và $\widehat{C}$ tương ứng cắt các cạnh $AC$ và $AB$ tại $D$ và $E$. Từ $A$ và $E$ kẻ các đường thẳng vuông góc với $BD$ cắt đường thẳng $BC$ tương ứng tại $I$ và $F$. Chứng minh rằng $IC = IF$.

**Lời giải.** Trên tia $BA$ lấy điểm $K$ sao cho $BK = BC$, $K$ thuộc tia đối tia $AB$. Suy ra $\triangle BCK$ cân tại $B$, mà $BD$ là phân giác $\widehat{CBK}$, nên $BD \perp CK$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/541/figures/fig-01-18.svg' | relative_url }}" alt="Hình vẽ Bài 3.3">
</figure>

Ta có $BE = BF, BA = BI, BD \perp EF, BD \perp AI$. Suy ra $AE = IF, AK = IC$ (1).

Ta có $\widehat{ACK} = \widehat{ABD}$ (cùng phụ với $\widehat{AKC}$) mà $\widehat{ABD} = \dfrac{1}{2}\widehat{ABC} = \dfrac{1}{2}\widehat{ACB} = \widehat{ACE}$, suy ra $\widehat{ACK} = \widehat{ACE}$, nên $\triangle CEK$ cân tại $C \Rightarrow AK = AE$ (2). Từ (1) và (2) suy ra $IC = IF$.

*Nhận xét.* Xét phép quay tâm $B$ góc quay $\widehat{EBF}$, theo chiều ngược chiều kim đồng hồ. Khi đó có $BE = BF, BA = BI, BC = BK$.

**Bài 3.4.** Cho $\triangle ABC$ với $\widehat{ABC} = \widehat{ACB} = 36^\circ$. Trên tia phân giác của $\widehat{ABC}$ lấy điểm $N$ sao cho $\widehat{BCN} = 12^\circ$. So sánh độ dài của $CN$ và $CA$.

**Lời giải.** Trên tia $BA$ lấy điểm $D$ sao cho $BD = BC$. Ta có $\triangle BCD$ cân tại $B$, nên $\widehat{BCD} = \widehat{BDC} = (180^\circ - 36^\circ) : 2 = 72^\circ$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/541/figures/fig-01-19.svg' | relative_url }}" alt="Hình vẽ Bài 3.4">
</figure>

Lại có $\widehat{DAC} = \widehat{ABC} + \widehat{ACB} = 36^\circ + 36^\circ = 72^\circ$, suy ra $\widehat{BDC} = \widehat{DAC} = 72^\circ \Rightarrow \triangle ACD$ cân tại $C$, do đó $CA = CD$ (1).

Xét $\triangle BDN$ và $\triangle BCN$, có cạnh $BN$ chung, $BD = BC, \widehat{NBD} = \widehat{NBC}$. Suy ra $\triangle BDN = \triangle BCN$ (c.g.c) $\Rightarrow CN = DN \Rightarrow \triangle NCD$ cân tại $N$.

Lại có $\widehat{NCD} = \widehat{BCD} - \widehat{BCN} = 72^\circ - 12^\circ = 60^\circ$. Do đó $\triangle NCD$ đều $\Rightarrow CN = CD$ (2).

Từ (1) và (2) suy ra $CA = CN$.

*Nhận xét.* Xét phép quay tâm $B$ góc quay $36^\circ$, theo chiều ngược chiều kim đồng hồ. Khi đó có $BC = BD, NC = ND$.

**Bài 3.5.** Cho tam giác $ABC$ có $AB > AC$. Trên cạnh $AB, AC$ lần lượt lấy điểm $M, N$ sao cho $AM = AN$. Gọi $K$ là giao của $BN$ và $CM$. Hãy so sánh độ dài của $KB$ và $KC$.

**Lời giải.** Trên đoạn $AB$ lấy điểm $I$ sao cho $AI = AC$. Khi đó $\triangle AMC = \triangle ANI$ (c.g.c) $\Rightarrow MC = NI$ (1). Ta có $\triangle AIC$ cân tại $A$, suy ra $\widehat{AIC} < 90^\circ$. Suy ra $\widehat{AIN} < 90^\circ$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/541/figures/fig-01-20.svg' | relative_url }}" alt="Hình vẽ Bài 3.5">
</figure>

Mà $\widehat{AIN} + \widehat{BIN} = 180^\circ$ suy ra $\widehat{BIN} > 90^\circ$. Xét $\triangle BIN$ có $\widehat{BIN} > 90^\circ$, suy ra $BN > NI$ (2).

Từ (1) và (2) suy ra $BN > MC$ (3).

Từ $\triangle AMC = \triangle ANI$ nên $\widehat{AMC} = \widehat{ANI}$, mà $\widehat{AMN} = \widehat{ANM}$ (do $\triangle AMN$ cân), suy ra $\widehat{KMN} = \widehat{INM}$. Lại có $\widehat{INM} < \widehat{KNM}$ (do $I$ nằm giữa $B$ và $M$), do đó $\widehat{KMN} < \widehat{KNM}$. Xét $\triangle KMN$ có $\widehat{KMN} < \widehat{KNM}$, suy ra $KM > KN$ (4).

Từ (3) và (4) suy ra $BN - KN > MC - KM \Rightarrow BK > KC$.

*Nhận xét.* Xét phép quay tâm $A$ góc quay $\widehat{MAN}$, theo chiều kim đồng hồ. Khi đó có $AM = AN, AC = AI, CM = IN$.

**Bài 3.6.** Cho $\triangle ABC$ cân tại $A$. Gọi $E$ là điểm tùy ý nằm giữa $B$ và $C$. Đường thẳng đi qua $E$ vuông góc với $AB$, đường thẳng đi qua $C$ vuông góc với $AC$ cắt nhau ở $D$. Gọi $K$ là trung điểm của $BE$. Tính số đo $\widehat{AKD}$.

**Lời giải.** Gọi $F$ là giao điểm của $DE$ và $AB$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/541/figures/fig-01-21.svg' | relative_url }}" alt="Hình vẽ Bài 3.6">
</figure>

Ta có $\widehat{DCE} + \widehat{ACB} = 90^\circ$, $\widehat{ACB} = \widehat{ABC}$ (vì $\triangle ABC$ cân tại $A$), $\widehat{FEB} = \widehat{DEC}$ (đối đỉnh).

Suy ra $\widehat{DCE} = \widehat{DEC} \Rightarrow \triangle DEC$ cân tại $D \Rightarrow DC = DE$ (1).

Trên tia đối của tia $KD$ lấy điểm $L$ sao cho $KL = KD$. Theo giả thiết $KB = KE$. Suy ra $\triangle KBL = \triangle KED$ (c.g.c) $\Rightarrow BL = ED$ (2) và $\widehat{BLK} = \widehat{EDK}$ (3).

Từ (1) và (2) suy ra $CD = LB$. Từ (3) suy ra $BL \parallel ED \Rightarrow BL \perp AB$. Suy ra $\widehat{LBA} = 90^\circ = \widehat{DCA}$.

Lại có $AB = AC$ (vì $\triangle ABC$ cân tại $A$). Do đó $\triangle ABL = \triangle ACD$, suy ra $AL = AD$.

Mà $KL = KD$, ta có $AK \perp LD$. Vậy $\widehat{AKD} = 90^\circ$.

*Nhận xét.* Xét phép quay tâm $A$ góc quay $\widehat{BAC}$, theo chiều kim đồng hồ. Khi đó có $AB = AC, AD = AL, CD = BL$.

**Bài 3.7.** Cho $\triangle ABC$ cân tại $A$ với $\widehat{BAC} = 80^\circ$. Lấy điểm $M$ nằm trong tam giác sao cho $\widehat{MAC} = 20^\circ$ và $\widehat{MCA} = 30^\circ$. Tính số đo $\widehat{MBC}$.

**Lời giải.** Trên đường cao $AH$ của $\triangle ABC$ lấy điểm $P$ sao cho $AP = AB = AC$. Vẽ $\triangle AMN$ sao cho $MN \perp AH$ tại $K$ và $\widehat{PAN} = \widehat{PAM} = 20^\circ$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/541/figures/fig-01-22.svg' | relative_url }}" alt="Hình vẽ Bài 3.7">
</figure>

Từ đó có $\widehat{BAN} = 20^\circ$ và $\triangle AKN = \triangle AKM$ (g.c.g). Suy ra $AN = AM$. Từ đó suy ra $\triangle ABN = \triangle APN = \triangle APM = \triangle ACM$ (g.c.g). Do đó:
$$\begin{cases} BN = PN = PM = CM \\ \widehat{NBA} = \widehat{NPA} = \widehat{MPA} = \widehat{MCA} = 30^\circ. \end{cases}$$

Suy ra $\widehat{NBC} = 20^\circ$ và $\triangle PMN$ đều $\Rightarrow MN = PN$. Vậy $BN = MN$, nên $\triangle BNM$ cân tại $N \Rightarrow \widehat{NBM} = \widehat{NMB}$ (1). Mà $MN \parallel BC$ (cùng vuông góc với $AH$). Suy ra $\widehat{NMB} = \widehat{MBC}$ (2).

Từ (1) và (2) suy ra $\widehat{NBM} = \widehat{MBC}$. Do đó $\widehat{MBC} = 20^\circ : 2 = 10^\circ$.

*Nhận xét.* Xét phép quay tâm $A$ góc quay $40^\circ$, theo chiều kim đồng hồ. Khi đó có $AB = AC = AP, AM = AN$.

**Bài 3.8.** Cho tam giác $ABC$ có $\widehat{A} = 60^\circ$. Tìm điểm $M$ sao cho $P = \sqrt{3} \cdot MA + MB + MC$ đạt giá trị nhỏ nhất.

**Lời giải.** Trên tia đối của tia $AB$ lấy điểm $C'$ sao cho $AC = AC'$, lấy điểm $M'$ sao cho $AM = AM'$, $\widehat{MAM'} = 120^\circ$, điểm $M$ và $M'$ cùng nằm trên nửa mặt phẳng bờ $AB$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/541/figures/fig-01-23.svg' | relative_url }}" alt="Hình vẽ Bài 3.8">
</figure>

Ta có $\triangle MAM'$ cân tại $A$ và $\widehat{MAM'} = 120^\circ$. Suy ra $\sqrt{3} \cdot MA = MM'$. Ta có $\widehat{MAC} = \widehat{M'AC'}$. Suy ra $\triangle MAC = \triangle M'AC'$, nên $MC = M'C'$. Do đó:
$$P = (\sqrt{3} \cdot MA + MB + MC) \text{ nhỏ nhất} \Leftrightarrow (MM' + MB + M'C') \text{ nhỏ nhất}$$
$$\Leftrightarrow (BM + MM' + M'C') \text{ nhỏ nhất} \Leftrightarrow B, M, M', C' \text{ thẳng hàng và được sắp xếp theo thứ tự đó} \Leftrightarrow M \equiv A.$$

Vậy $\min P = BC' = AB + AC$ khi và chỉ khi $M \equiv A$.

*Nhận xét.* Xét phép quay tâm $A$ góc quay $120^\circ$, theo chiều ngược chiều kim đồng hồ. Khi đó $AC = AC', AM = AM', MC = M'C'$.

## Một số bài toán tương tự

1. Trên cạnh $BC, CD$ của hình vuông $ABCD$ lấy lần lượt các điểm $E, F$ sao cho $EC = 2EB, FC = FD$. Chứng minh rằng $\widehat{AEB} = \widehat{AEF}$.
2. Cho hình vuông $ABCD$ cạnh $a$. Trên cạnh $BC, CD$ lấy lần lượt các điểm $M, N$. Chứng minh các mệnh đề sau là tương đương:
   - (A) $\widehat{MAN} = 45^\circ$;
   - (B) $MN = BM + DN$;
   - (C) $CM + MN + CN = 2a$;
   - (D) Khoảng cách từ $A$ đến $MN$ bằng $a$;
   - (E) $\widehat{ANM} = \widehat{AND}$.
3. Cho $\triangle ABC$, đường cao $AH$ thỏa mãn $BC = AH\sqrt{2}$. Cho biết $\widehat{ABC} = 67,5^\circ$. Tính số đo $\widehat{ACB}$.
4. Cho tam giác $ABC$ vuông cân tại $A$. Gọi $M, N$ lần lượt là trung điểm của $AB, AC$. Kẻ $NH \perp CM, HE \perp AB\ (H \in CM, E \in AB)$. Chứng minh $HM$ là tia phân giác của $\widehat{BHE}$.
5. Cho tam giác $ABC$ có $\widehat{BAC} = 75^\circ$. Kẻ đường cao $AH$, biết $AH = \dfrac{1}{2}BC$. Chứng minh rằng $\triangle ABC$ cân.
6. Cho $\triangle ABC$, có $\widehat{BAC} = 120^\circ, AB < AC$. Tia phân giác của $\widehat{BAC}$ cắt trung trực của $BC$ tại $D$. Chứng minh $AD = AB + AC$.
7. Cho $\triangle ABC$ đều và một điểm $I$ nằm trong tam giác $\triangle ABC$. Chứng minh $\widehat{AIB} > \widehat{AIC}$ khi và chỉ khi $IB < IC$.
8. Cho $\triangle ABC$ đều và một điểm $M$ nằm trong tam giác $\triangle ABC$ sao cho $MA < MB < MC$. So sánh các góc $\widehat{AMB}, \widehat{BMC}, \widehat{CMA}$.
