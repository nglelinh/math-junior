---
layout: thtt_article
title: "Sử dụng tứ giác nội tiếp vào chứng minh hình học"
slug: "02-su-dung-tu-giac-noi-tiep-vao-chung-minh-hinh-hoc"
section: "Dành cho Trung học cơ sở"
author: "Hà Văn Nhân (GV THCS Hoằng Xuân, Hoằng Hóa, Thanh Hóa)"
issue: 419
month: "05"
year: 2012
magazine_pages: "1–3"
pages: "1–3"
lang: vi
permalink: /thtt/419/02-su-dung-tu-giac-noi-tiep-vao-chung-minh-hinh-hoc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/419/photos/header-thcs.webp' | relative_url }}" alt="Dành cho Trung học cơ sở">
</figure>

> *Tứ giác nội tiếp đường tròn có nhiều ứng dụng trong việc giải các bài toán hình học. Chúng ta không những có thể sử dụng tính chất của tứ giác nội tiếp mà còn sử dụng mối quan hệ giữa các góc với đường tròn ngoại tiếp tứ giác để giải nhiều bài tập hình học trong chương trình toán THCS. Bài viết này xin giới thiệu kĩ năng giải một số bài toán hình học dựa vào việc chứng minh tứ giác nội tiếp.*

---

**Bài toán 1.** *Cho hình thang $ABCD$ có hai đường chéo $AC$ và $BD$ bằng nhau và bằng đáy lớn $AB$. Gọi $M$ là trung điểm của $CD$. Cho biết góc $\widehat{MBC} = \widehat{CAB}$. Tính số đo các góc của hình thang đó.*

**Lời giải.** *(h.1)*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/419/figures/fig-02-h1.svg' | relative_url }}" alt="Hình 1 — Bài toán 1">
  <figcaption>Hình 1</figcaption>
</figure>

Gọi $N$ là trung điểm của $AD$ thì $MN \parallel CA \Rightarrow \widehat{DAC} = \widehat{DNM} \quad (1)$.

Vì $AC = BD$ (gt) nên $ABCD$ là hình thang cân, suy ra $\widehat{BAD} = \widehat{ABC}$, mà $\widehat{CAB} = \widehat{MBC}$ (gt) $\Rightarrow \widehat{DAC} = \widehat{ABM} \quad (2)$.

Từ (1) và (2) có $\widehat{ABM} = \widehat{DNM}$ nên tứ giác $ANMB$ nội tiếp, suy ra $\widehat{ANB} = \widehat{AMB}$.

Do $AB = BD$ (gt) nên tam giác $BAD$ cân tại $B$, có $DN = NA$, suy ra $\widehat{ANB} = 90^\circ = \widehat{AMB}$. Lại có $MA = MB$ (tính chất đối xứng trục), do đó tam giác $AMB$ vuông cân tại $M$ nên $\widehat{MAB} = \widehat{MBA} = 45^\circ$.

Tam giác $ABC$ cân tại $A$ ($AB = AC$) nên $\widehat{ACB} = \widehat{ABC} = \widehat{MBA} + \widehat{MBC} = 45^\circ + \widehat{MBC}$.

Thay vào đẳng thức $\widehat{BAC} + \widehat{ACB} + \widehat{ABC} = 180^\circ$, ta được $\widehat{MBC} = 30^\circ$. Do đó $\widehat{BAD} = \widehat{ABC} = 75^\circ$, $\widehat{ADC} = \widehat{BCD} = 180^\circ - \widehat{ABC} = 105^\circ$. $\blacksquare$

---

**Bài toán 2.** *Từ một điểm $P$ ở ngoài đường tròn $(O)$ kẻ cát tuyến $PMN$ với đường tròn ($M$ nằm giữa $P$ và $N$). Các tiếp tuyến của đường tròn tại $M$ và $N$ cắt nhau tại $Q$. Qua $Q$ kẻ đường thẳng vuông góc với $OP$, cắt $OP$ tại $E$ và cắt đường tròn $(O)$ tại $I$ và $K$ ($I$ nằm giữa $Q$ và $K$). Gọi $F$ là giao điểm của $OQ$ và $MN$. Chứng minh rằng năm điểm $P, I, F, O, K$ thuộc cùng một đường tròn.*

**Lời giải.** *(h.2)*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/419/figures/fig-02-h2.svg' | relative_url }}" alt="Hình 2 — Bài toán 2">
  <figcaption>Hình 2</figcaption>
</figure>

Vì $\widehat{INQ} = \widehat{NKQ} = \dfrac{1}{2}\text{sđ}\;\widehat{IN}$ nên $\triangle QIN \sim \triangle QNK$ (g.g) $\Rightarrow QN^2 = QI \cdot QK \quad (1)$.

Dễ thấy $QO \perp NF$, mà tam giác $NOQ$ vuông tại $N$ nên $QN^2 = QF \cdot QO \quad (2)$.

Từ (1) và (2) suy ra $QI \cdot QK = QF \cdot QO \Rightarrow \dfrac{QI}{QO} = \dfrac{QF}{QK} \Rightarrow \triangle QIF \sim \triangle QOK$ (c.g.c) $\Rightarrow \widehat{QFI} = \widehat{QKO}$, suy ra tứ giác $IFOK$ nội tiếp $(3)$.

Do tam giác $OIK$ cân tại $O$ có $OE \perp IK$ nên $\widehat{IOE} = \widehat{KOE}$, mà $\widehat{KOE} + \widehat{EKO} = 90^\circ$, nên $\widehat{IOE} + \widehat{EKO} = 90^\circ$.

Lại có $\widehat{EKO} = \widehat{QFI}$; $\widehat{QFI} + \widehat{IFP} = 90^\circ$, suy ra $\widehat{IOE} = \widehat{IFP} \Rightarrow$ tứ giác $IFOP$ nội tiếp $(4)$.

Từ (3), (4) suy ra năm điểm $P, I, F, O, K$ cùng thuộc một đường tròn. $\blacksquare$

---

**Bài toán 3.** *Đường phân giác vẽ từ $A$ của tam giác $ABC$ cắt đường tròn ngoại tiếp tam giác đó ở $D$. Chứng minh rằng $AD > \dfrac{AB + AC}{2}$.*

**Lời giải.** *(Bạn đọc tự vẽ hình).* Trên tia đối của tia $CA$ lấy điểm $E$ sao cho $CE = AB$. Vì $AD$ là tia phân giác góc $\widehat{BAC}$ (gt) suy ra $DB = DC$. Lại do tứ giác $ACDB$ nội tiếp nên $\widehat{ABD} = \widehat{ECD}$. Từ đó $\triangle ABD = \triangle ECD$ (c.g.c) $\Rightarrow AD = DE$.

Trong tam giác $ADE$ có $AD + DE > AE = AC + CE = AC + AB$, suy ra $AD > \dfrac{AB + AC}{2}$ (đpcm). $\blacksquare$

---

**Bài toán 4.** *Cho tứ giác $ABCD$ có $BC = BD$, nội tiếp đường tròn $(O)$. Từ $C$ kẻ tiếp tuyến với đường tròn cắt đường thẳng $AB$ tại $E$. Gọi $F$ là giao điểm của hai đường thẳng $AD$ và $BC$. Chứng minh rằng $EF \parallel CD$.*

**Lời giải.** *(h.3)*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/419/figures/fig-02-h3.svg' | relative_url }}" alt="Hình 3 — Bài toán 4">
  <figcaption>Hình 3</figcaption>
</figure>

Tứ giác $ABCD$ nội tiếp nên $\widehat{BCD} = \widehat{FAE} \quad (1)$.

Lại có $BC = BD$ suy ra $\widehat{BCD} = \widehat{BDC} \quad (2)$.

Mặt khác $\widehat{BDC} = \widehat{BCE} = \dfrac{1}{2}\text{sđ}\;\widehat{BC} \quad (3)$.

Từ (1), (2) và (3) suy ra $\widehat{FAE} = \widehat{BCE}$, do đó tứ giác $ACEF$ nội tiếp $\Rightarrow \widehat{CFE} = \widehat{CAE}$.

Mà $\widehat{CAE} = \widehat{BDC} = \widehat{BCD} \Rightarrow \widehat{CFE} = \widehat{BCD}$, suy ra $EF \parallel CD$. $\blacksquare$

---

**Bài toán 5.** *Cho tam giác $ABC$ nội tiếp đường tròn $(O)$. Các đường cao $AH, BI$. Chứng minh rằng $OC$ vuông góc $HI$.*

**Lời giải.** *(Bạn đọc tự vẽ hình).*

Từ giả thiết, ta có $\widehat{AIB} = \widehat{AHB} = 90^\circ$ nên tứ giác $ABHI$ nội tiếp, suy ra $\widehat{ABC} = \widehat{HIC} \quad (1)$.

Kẻ tia tiếp tuyến $Cx$ với $(O)$ tại $C$ ta có $\widehat{ABC} = \widehat{ACx} = \dfrac{1}{2}\text{sđ}\;\widehat{AC} \quad (2)$.

Từ (1) và (2) suy ra $\widehat{HIC} = \widehat{ACx} \Rightarrow HI \parallel Cx$, mà $OC \perp Cx$ nên $OC \perp HI$ (đpcm). $\blacksquare$

---

**Bài toán 6.** *Cho tứ giác $ABCD$ nội tiếp đường tròn $(O)$. Đường vuông góc với $AD$ tại $A$ cắt $BC$ ở $E$. Đường vuông góc với $AB$ tại $A$ cắt $CD$ ở $F$. Chứng minh rằng ba điểm $E, O, F$ thẳng hàng.*

**Lời giải.** *(h.4)*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/419/figures/fig-02-h4.svg' | relative_url }}" alt="Hình 4 — Bài toán 6">
  <figcaption>Hình 4</figcaption>
</figure>

Từ giả thiết có $180^\circ = \widehat{BAF} + \widehat{DAE} = (\widehat{EAF} + \widehat{EAB}) + (\widehat{EAF} + \widehat{FAD}) = \widehat{EAF} + \widehat{BAD}$.

Mặt khác, lại có $\widehat{BCD} + \widehat{BAD} = 180^\circ$. Suy ra $\widehat{EAF} = \widehat{BCD}$.

Gọi $K$ là điểm đối xứng với $A$ qua $EF$ thì ta có $\widehat{EKF} = \widehat{EAF} = \widehat{BCD} = \widehat{ECF}$. Dẫn đến tứ giác $ECKF$ nội tiếp, nên $\widehat{C}_1 = \widehat{E}_1$. Ta lại có $\widehat{E}_1 = \widehat{E}_2$ (tính chất đối xứng), $\widehat{E}_2 = \widehat{DAK}$ (góc có cạnh tương ứng vuông góc). Suy ra $\widehat{C}_1 = \widehat{DAK}$, nên tứ giác $ADKC$ nội tiếp. Do đó $K \in (O)$.

Vậy $EF$ là đường trung trực của dây cung $AK$, suy ra $E, O, F$ thẳng hàng. $\blacksquare$

---

**Bài toán 7.** *Từ một điểm $A$ ở ngoài đường tròn $(O)$ kẻ hai tiếp tuyến $AB, AC$ với đường tròn ($B, C$ là các tiếp điểm). $E$ là một điểm trên cung nhỏ $BC$ ($E$ khác $B$ và $C$). Tiếp tuyến với đường tròn $(O)$ tại $E$ cắt $AB, AC$ theo thứ tự ở $M, N$. Gọi giao điểm của $OM, ON$ với $BC$ lần lượt là $P, Q$. Chứng minh rằng ba đường thẳng $OE, MQ, NP$ đồng quy.*

**Lời giải.** *(h.5)*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/419/figures/fig-02-h5.svg' | relative_url }}" alt="Hình 5 — Bài toán 7">
  <figcaption>Hình 5</figcaption>
</figure>

Ta có $\widehat{MOE} = \widehat{MOB} = \dfrac{1}{2}\widehat{BOE}$, $\widehat{NOE} = \widehat{NOC} = \dfrac{1}{2}\widehat{COE}$. Nên $\widehat{MON} = \widehat{MOE} + \widehat{NOE} = \dfrac{1}{2}\widehat{BOC} = \dfrac{1}{2}\text{sđ}\;\widehat{BC} = \widehat{MBC}$. Suy ra tứ giác $OBMQ$ nội tiếp. Lại có $\widehat{OBM} = 90^\circ$ nên $OM$ là đường kính của đường tròn ngoại tiếp tứ giác $OBMQ \Rightarrow \widehat{OQM} = 90^\circ \Rightarrow MQ \perp OQ$.

Tương tự $NP \perp OM$, mà $OE \perp MN$ (gt) nên $OE, MQ, NP$ là ba đường cao của tam giác $OMN$, do đó $OE, MQ, NP$ đồng quy. $\blacksquare$

---

**Bài toán 8.** *Gọi $I$ là một điểm nằm trong và $K$ là một điểm bên ngoài tứ giác lồi $ABCD$ sao cho $ABID, BICK$ là các hình bình hành và $\widehat{CBI} = \widehat{CDI}$. Chứng minh rằng $\widehat{ACD} = \widehat{BCI}$.*

**Lời giải.** *(Bạn đọc tự vẽ hình).*

Do $ABID, BICK$ là hình bình hành nên $AD \parallel BI \parallel CK$; $AD = BI = CK$ nên tứ giác $ADCK$ là hình bình hành $\Rightarrow \widehat{ACD} = \widehat{KAC} \quad (1)$.

Lại có $\triangle ABK = \triangle DIC$ (c.c.c) $\Rightarrow \widehat{KAB} = \widehat{CDI}$, mà $\widehat{CDI} = \widehat{CBI} = \widehat{KCB} \Rightarrow \widehat{KAB} = \widehat{KCB} \Rightarrow$ tứ giác $ABKC$ nội tiếp, nên $\widehat{KAC} = \widehat{KBC} = \widehat{BCI} \quad (2)$.

Từ (1) và (2) suy ra $\widehat{ACD} = \widehat{BCI}$ (đpcm). $\blacksquare$

---

**Bài toán 9.** *Từ điểm $P$ ở ngoài đường tròn $(O)$ vẽ các tiếp tuyến $PM, PN$ với đường tròn ($M, N$ là các tiếp điểm). Qua $P$ kẻ cát tuyến $PAB$ ($A$ nằm giữa $P$ và $B$) không đi qua $O$. Đường thẳng đi qua $A$ và vuông góc với $OM$ cắt $MN, MB$ theo thứ tự tại $C, D$. Chứng minh rằng $CA = CD$.*

**Lời giải.** *(h.6)*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/419/figures/fig-02-h6.svg' | relative_url }}" alt="Hình 6 — Bài toán 9">
  <figcaption>Hình 6</figcaption>
</figure>

Kẻ $OH \perp AB$ ($H \in AB$), kết hợp với $OM \perp PM, ON \perp PN, OH \perp PB$, ta có năm điểm $O, H, M, P, N$ cùng thuộc một đường tròn nên $\widehat{MNH} = \widehat{MPH}$.

Lại có $PM \perp OM$; $AD \perp OM$ nên $AD \parallel PM \Rightarrow \widehat{MPH} = \widehat{DAB} \Rightarrow \widehat{MNH} = \widehat{DAB}$, suy ra tứ giác $ACHN$ nội tiếp $\Rightarrow \widehat{AHC} = \widehat{ANC} = \widehat{ABM}$ nên $CH \parallel BM$, mà $HB = HA$ (do $OH \perp AB$) suy ra $CA = CD$. $\blacksquare$

---

**Bài toán 10.** *Cho góc vuông $xAy$, điểm $B$ cố định trên $Ax$, điểm $C$ di động trên $Ay$. Đường tròn tâm $O$ nội tiếp tam giác $ABC$ tiếp xúc với $AC, BC$ theo thứ tự ở $E$ và $F$. Chứng minh rằng đường thẳng $EF$ luôn đi qua một điểm cố định.*

**Lời giải.** *(h.7)*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/419/figures/fig-02-h7.svg' | relative_url }}" alt="Hình 7 — Bài toán 10">
  <figcaption>Hình 7</figcaption>
</figure>

Gọi $H$ là giao điểm của hai đường thẳng $EF$ và $AO$. Dễ thấy $CE = CF$ nên

$$\widehat{CFE} = 90^\circ - \frac{1}{2}\widehat{ACB}. \tag{1}$$

Mặt khác

$$\widehat{HOB} = \widehat{OAB} + \widehat{OBA} = \frac{1}{2}(\widehat{CAB} + \widehat{CBA}) = 90^\circ - \frac{1}{2}\widehat{ACB}. \tag{2}$$

Từ (1) và (2) suy ra $\widehat{CFE} = \widehat{HOB}$. Từ đó tứ giác $OHFB$ nội tiếp, $\widehat{OHB} = \widehat{OFB} = 90^\circ \Rightarrow BH \perp AO$. Vì $AO$ là phân giác của $\widehat{xAy}$ nên cố định, mà $B$ cố định suy ra $H$ cố định. Vậy $EF$ luôn đi qua điểm cố định $H$ là chân đường vuông góc hạ từ $B$ xuống đường phân giác của góc $\widehat{xAy}$. $\blacksquare$

---

**Bài toán 11.** *Cho tam giác $ABC$ có ba góc nhọn nội tiếp đường tròn $(O)$. Gọi $I$ là một điểm trên cung nhỏ $AB$. Vẽ $IM \perp BC, IN \perp AC$. Xác định vị trí của điểm $I$ để $MN$ có độ dài lớn nhất.*

**Lời giải.** *(Bạn đọc tự vẽ hình).*

Vẽ $IP \perp AB$ ($P \in AB$), kết hợp với $IN \perp AC, IM \perp BC$, ta có các tứ giác $BIPM, ANIP$ và $INCM$ nội tiếp.

Từ đó ta có:

$$\widehat{BPM} = \widehat{BIM} \tag{1}$$

$$\widehat{APN} = \widehat{AIN} \tag{2}$$

Mặt khác, tứ giác $ACBI$ nội tiếp nên $\widehat{IAN} = \widehat{IBM}$. Suy ra $\widehat{APN} = \widehat{BPM}$ *(đối chiếu từ (1), (2) và góc phụ)*. Thực chất, từ (1), (2) và $\widehat{IAN} = \widehat{IBM} \Rightarrow \widehat{AIN} = \widehat{BIM}$ nên $\widehat{APN} = \widehat{BPM}$ $(3)$. Do đó

$$\widehat{MPN} = \widehat{NPA} + \widehat{APM} = \widehat{BPM} + \widehat{APM} = \widehat{APB} = 180^\circ,$$

nên ba điểm $M, P, N$ thẳng hàng.

Ta lại có $\widehat{IAB} = \widehat{INM}, \widehat{IBA} = \widehat{IMN}$ suy ra $\triangle IAB \sim \triangle INM$ (g.g) $\Rightarrow \dfrac{MN}{BA} = \dfrac{IN}{IA} \le 1 \Rightarrow MN \le BA$.

Vậy $MN$ lớn nhất khi và chỉ khi $N \equiv A, M \equiv B \Leftrightarrow \widehat{IAC} = \widehat{IBC} = 90^\circ \Leftrightarrow CI$ là đường kính của đường tròn $(O) \Leftrightarrow I$ đối xứng với $C$ qua $O$. $\blacksquare$
