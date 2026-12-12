---
layout: thtt_article
title: "Khai thác bài toán hai đường tròn cắt nhau"
slug: 02-khai-thac-bai-toan-hai-duong-tron-cat-nhau
section: "Dành cho Trung học cơ sở"
author: "Đậu Công Nho (GV THCS Cao Xuân Huy, Diễn Châu, Nghệ An)"
issue: 514
month: "04"
year: 2020
magazine_pages: "8–15"
pages: [10, 11, 12, 13, 14, 15, 16, 17]
lang: vi
permalink: /thtt/514/02-khai-thac-bai-toan-hai-duong-tron-cat-nhau/
---

<figure class="thtt-fig thtt-header">
<img src="{{ '/public/thtt/514/photos/header-danh-cho-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho Trung học cơ sở">
</figure>

Từ một bài toán hình học lớp 9 cơ bản về hai đường tròn cắt nhau, ta có thể mở rộng theo nhiều hướng khác nhau để thu được một chuỗi bài toán phong phú từ dễ đến khó.

**Bài toán gốc** *(Bài 67 trang 138, SBT Toán 9 – Tập 1).* *Cho hai đường tròn $(O)$ và $(O')$ cắt nhau tại $A$ và $B$. Kẻ các đường kính $AOC$, $AO'D$ tương ứng của $(O)$ và $(O')$. Chứng minh ba điểm $C, B, D$ thẳng hàng và $AB \perp CD$.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/514/figures/hinh-01-hai-duong-tron.svg' | relative_url }}" alt="Hai đường tròn (O) và (O') cắt nhau tại A, B với đường kính AOC, AO'D">
<figcaption>Hình 1.</figcaption>
</figure>

**Lời giải.** Trong $\triangle ABC$ có $OA = OC = OB$ nên $\triangle ABC$ vuông tại $B$, suy ra $\widehat{ABC} = 90^\circ$. Tương tự $\widehat{ABD} = 90^\circ$. Do đó $\widehat{ABC} + \widehat{ABD} = 180^\circ$, nên $C, B, D$ thẳng hàng và $AB \perp CD$.

## Hướng khai thác thứ nhất: Xây dựng bài toán đảo

**Bài toán 1.** *Hai đường tròn $(O)$ và $(O')$ cắt nhau tại $A$ và $B$. Qua $B$ kẻ đường thẳng vuông góc với $AB$ cắt $(O)$ và $(O')$ lần lượt tại $C$ và $D$ (khác $B$). Chứng minh $A, O, C$ thẳng hàng và $A, O', D$ thẳng hàng.*

**Lời giải** *(Hình 1).* Vì $\triangle AOB$ và $\triangle COB$ cân tại $O$ nên $\widehat{AOB} = 180^\circ - 2\widehat{OBA}$ và $\widehat{COB} = 180^\circ - 2\widehat{OBC}$. Cộng lại ta được:

$$\widehat{AOB} + \widehat{COB} = 360^\circ - 2(\widehat{OBA} + \widehat{OBC}) = 180^\circ \quad (\text{vì } \widehat{OBA} + \widehat{OBC} = 90^\circ).$$

Suy ra $A, O, C$ thẳng hàng. Tương tự $A, O', D$ thẳng hàng.

## Hướng khai thác thứ hai: Kẻ thêm giao điểm phụ

**Hướng 2.1.** Kéo dài các tia $CA$ và $DA$ cắt $(O')$ và $(O)$.

**Bài toán 2.** *Cho $(O)$ và $(O')$ cắt nhau tại $A, B$. Kẻ các đường kính $AOC, AO'D$. Gọi $M = CA \cap (O')$ và $N = DA \cap (O)$. Chứng minh tứ giác $CDMN$ nội tiếp.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/514/figures/hinh-02-cdmn-noi-tiep.svg' | relative_url }}" alt="Tứ giác CDMN nội tiếp đường tròn đường kính CD">
<figcaption>Hình 2.</figcaption>
</figure>

**Lời giải.** Ta có $\widehat{CND} = \widehat{CMD} = 90^\circ$ (góc nội tiếp chắn nửa đường tròn), nên $CDMN$ nội tiếp đường tròn đường kính $CD$.

**Nhận xét.** Từ Bài toán 2, ta còn suy ra hai kết quả:
1. $A$ là tâm đường tròn nội tiếp $\triangle BMN$.
2. Ba đường thẳng $CN, AB, DM$ đồng quy.

<figure class="thtt-fig">
<img src="{{ '/public/thtt/514/figures/hinh-03-tam-noi-tiep.svg' | relative_url }}" alt="A là tâm đường tròn nội tiếp tam giác BMN và CN, AB, DM đồng quy">
<figcaption>Hình 3.</figcaption>
</figure>

**Chứng minh** *(Hình 3).*
- Do $CDMN$ nội tiếp nên $\widehat{NMC} = \widehat{NDC}$ (cùng chắn cung $CN$). Lại có $\widehat{CMB} = \widehat{NDC}$ (cùng chắn cung $AB$ của $(O')$), suy ra $\widehat{NMC} = \widehat{CMB}$, tức $MA$ là phân giác $\widehat{NMB}$. Tương tự $NA$ là phân giác $\widehat{MNB}$, nên $A$ là tâm nội tiếp $\triangle BMN$.
- Gọi $H = CN \cap DM$. Trong $\triangle HCD$ có hai đường cao $CM$ và $DN$ cắt nhau tại $A$ nên $A$ là trực tâm $\triangle HCD$, suy ra $HA \perp CD$. Mà $AB \perp CD$ nên $H, A, B$ thẳng hàng. Vậy $CN, AB, DM$ đồng quy.

## Hướng khai thác thứ ba: Kẻ cát tuyến qua $A$

**Hướng 3.1.** Giả sử $O, O'$ nằm về hai phía của $AB$ và kẻ đường thẳng $d$ qua $A$.

**Bài toán 3.** *Cho $(O)$ và $(O')$ cắt nhau tại $A, B$ ($O, O'$ ở hai nửa mặt phẳng đối nhau bờ $AB$). Đường thẳng $d$ qua $A$ cắt $(O)$ tại $M$ và $(O')$ tại $N$ ($A$ nằm giữa $M, N$). Tìm vị trí của $d$ để $MN$ lớn nhất.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/514/figures/hinh-04-cat-tuyen-c1.svg' | relative_url }}" alt="Bài toán 3 cách 1: hình thang vuông MNDC">
<figcaption>Hình 4.</figcaption>
</figure>

**Lời giải.**
*Cách 1 (Hình 4).* Ta có $\widehat{AMC} = \widehat{AND} = 90^\circ$ nên $CM \perp MN$ và $DN \perp MN$, do đó $CM \parallel DN$. Tứ giác $MNDC$ là hình thang vuông có đường cao $MN$ và cạnh bên $CD$, suy ra $MN \le CD$. Dấu "$=$" xảy ra khi $d \parallel CD$.

<figure class="thtt-fig">
<img src="{{ '/public/thtt/514/figures/hinh-05-cat-tuyen-c2.svg' | relative_url }}" alt="Bài toán 3 cách 2: hình chiếu H, K của O, O' trên d">
<figcaption>Hình 5.</figcaption>
</figure>

*Cách 2 (Hình 5).* Hạ $OH \perp AM, O'K \perp AN$ thì $AH = HM$, $AK = KN$, suy ra $MN = 2HK$. Trong hình thang vuông $OHKO'$ có $HK \le OO'$, nên $MN \le 2OO' = CD$. Giá trị lớn nhất đạt được khi $d \parallel OO'$.

**Nhận xét.** Tương tự, có thể tìm vị trí của $d$ để chu vi $\triangle BMN$ lớn nhất.

**Hướng 3.2.** Xét điều kiện $AM = AN$.

**Bài toán 4.** *Với giả thiết như Bài toán 3, xác định vị trí của đường thẳng $d$ để $AM = AN$.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/514/figures/hinh-06-am-bang-an.svg' | relative_url }}" alt="Bài toán 4: đường trung bình IA của hình thang HKO'O">
<figcaption>Hình 6.</figcaption>
</figure>

**Lời giải** *(Hình 6).* Hạ $OH \perp AM, O'K \perp AN$, khi đó $AM = AN \Leftrightarrow AH = AK$. Gọi $I$ là trung điểm $OO'$ (cố định). Trong hình thang $HKO'O$, $IA$ là đường trung bình nên $IA \parallel OH \parallel O'K$, suy ra $IA \perp d$. Vậy $d \perp AI$ thì $AM = AN$.

**Hướng 3.3.** Tổng quát hóa tỉ số $\dfrac{AM}{AN} = k > 0$.

**Bài toán 5.** *Với giả thiết như Bài toán 3, xác định vị trí của $d$ để $\dfrac{AM}{AN} = k$ ($k > 0$).*

**Hướng dẫn.** Lấy điểm $I$ trên đoạn $OO'$ sao cho $\dfrac{OI}{IO'} = k$, rồi lập luận tương tự Bài toán 4 (khi đó $d \perp AI$).

**Hướng 3.4.** Kết hợp Bài toán 2 và Bài toán 4.

**Bài toán 6.** *Với giả thiết Bài toán 2 và $I$ là trung điểm $OO'$, qua $A$ kẻ đường thẳng vuông góc với $AI$ cắt $CN, DM$ lần lượt tại $E, F$. Chứng minh $AE = AF$.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/514/figures/hinh-07-ae-bang-af.svg' | relative_url }}" alt="Bài toán 6: chứng minh AE = AF">
<figcaption>Hình 7.</figcaption>
</figure>

**Lời giải** *(Hình 7).* Gọi $H = CN \cap DM$ thì $H, A, B$ thẳng hàng. Gọi $K$ là trung điểm $CD$. Vì $OO'$ là đường trung bình $\triangle ACD$ và $I$ là trung điểm $OO'$ nên $A, I, K$ thẳng hàng, suy ra $AK \perp EF$. Ta có $\triangle AKC \sim \triangle FAH$ (g.g) và $\triangle AKD \sim \triangle EAH$ (g.g), nên:

$$\frac{AK}{FA} = \frac{KC}{AH} \quad \text{và} \quad \frac{AK}{EA} = \frac{KD}{AH}.$$

Do $KC = KD$, suy ra $AE = AF$.

## Hướng khai thác thứ tư: Kẻ thêm tiếp tuyến

**Hướng 4.1.** Kẻ tiếp tuyến tại $M, N$ của đường tròn ngoại tiếp tứ giác $CDMN$.

**Bài toán 7.** *Với giả thiết Bài toán 2, chứng minh các tiếp tuyến tại $M$ và $N$ của đường tròn ngoại tiếp tứ giác $CDMN$ cắt nhau tại một điểm thuộc đường thẳng $AB$.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/514/figures/hinh-08-tiep-tuyen-cdmn.svg' | relative_url }}" alt="Bài toán 7: tiếp tuyến tại M, N cắt nhau tại trung điểm I của AH">
<figcaption>Hình 8.</figcaption>
</figure>

**Lời giải** *(Hình 8).* Gọi $H = CN \cap DM$, $K$ là trung điểm $CD$ (tâm đường tròn ngoại tiếp $CDMN$), $I$ là trung điểm $HA$. Vì $\triangle CDN$ vuông tại $N$ có $K$ là trung điểm $CD$ nên $KN = KC$, suy ra $\widehat{KCN} = \widehat{KNC}$. Tương tự $\triangle HNA$ vuông tại $N$ có $I$ là trung điểm $HA$ nên $\widehat{INH} = \widehat{IHN}$. Mà $\widehat{KCN} + \widehat{IHN} = 90^\circ$ (do $HA \perp CD$), suy ra $\widehat{INK} = 90^\circ$, tức $IN$ là tiếp tuyến của $(CDMN)$ tại $N$. Tương tự $IM$ là tiếp tuyến tại $M$. Vậy hai tiếp tuyến cắt nhau tại $I \in AB$.

**Hướng 4.2.** Thay đường kính bằng tiếp tuyến kẻ từ điểm $C$ trên tia đối của tia $AB$.

**Bài toán 8** *(Đề thi HSG Toán 9 tỉnh Nghệ An năm 2010).* *Cho hai đường tròn $(O; R)$ và $(O'; R')$ cắt nhau tại $A, B$. Từ điểm $C$ thay đổi trên tia đối của tia $AB$, vẽ các tiếp tuyến $CD, CE$ tới $(O)$ ($D, E$ là tiếp điểm và $E$ nằm trong $(O')$). Hai đường thẳng $AD, AE$ cắt $(O')$ lần lượt tại $M, N$ (khác $A$). Đường thẳng $DE$ cắt $MN$ tại $I$. Chứng minh:*
a) $MI \cdot BE = BI \cdot AE$.
b) Khi $C$ thay đổi, đường thẳng $DE$ luôn đi qua một điểm cố định.

<figure class="thtt-fig">
<img src="{{ '/public/thtt/514/figures/hinh-09-nghe-an-2010.svg' | relative_url }}" alt="Bài toán 8: hai đường tròn cắt nhau và tiếp tuyến CD, CE">
<figcaption>Hình 9.</figcaption>
</figure>

**Lời giải.**
a) *(Hình 9)* Ta có $\widehat{BAN} = \widehat{BMN} \Rightarrow \widehat{BDI} = \widehat{BMI}$, suy ra tứ giác $BDMI$ nội tiếp. Do đó $\widehat{IBM} = \widehat{IDM} = \widehat{EBA}$, suy ra $\triangle ABE \sim \triangle MBI$ (g.g), nên $\dfrac{IM}{IB} = \dfrac{EA}{EB} \Rightarrow MI \cdot BE = BI \cdot AE$.

b) *Cách 1 (Hình 9).* Ta có $\triangle CAD \sim \triangle CDB$ (g.g) và $\triangle CAE \sim \triangle CEB$ (g.g), kết hợp $CD = CE$ suy ra $\dfrac{AE}{AD} = \dfrac{BE}{BD}$. Gọi $K, K'$ là giao điểm của tiếp tuyến tại $A, B$ của $(O)$ với tia $DE$. Từ $\triangle KAE \sim \triangle KDA$ (g.g) và $\triangle K'BE \sim \triangle K'DB$ (g.g) ta có:

$$\left(\frac{AE}{AD}\right)^2 = \frac{KE}{KD}, \qquad \left(\frac{BE}{BD}\right)^2 = \frac{K'E}{K'D}.$$

Suy ra $\dfrac{KE}{KD} = \dfrac{K'E}{K'D} \Rightarrow \dfrac{KE}{DE} = \dfrac{K'E}{DE} \Rightarrow K' \equiv K$. Vậy $DE$ luôn đi qua giao điểm $K$ cố định của hai tiếp tuyến tại $A$ và $B$ của $(O)$.

<figure class="thtt-fig">
<img src="{{ '/public/thtt/514/figures/hinh-10-diem-co-dinh-c2.svg' | relative_url }}" alt="Bài toán 8 cách 2: giao điểm K của OO' và DE">
<figcaption>Hình 10.</figcaption>
</figure>

*Cách 2 (Hình 10).* Gọi $Q = CO \cap DE$ thì $OC \perp DE$ tại $Q$, suy ra $OQ \cdot OC = OD^2 = R^2$ (1). Gọi $K = OO' \cap DE$ và $H = AB \cap OO'$ thì $OO' \perp AB$ tại $H$. Khi đó $\triangle KQO \sim \triangle CHO$ (g.g), suy ra $OC \cdot OQ = KO \cdot OH$ (2). Từ (1) và (2) ta có $OK = \dfrac{R^2}{OH}$ không đổi, nên $K$ cố định.

**Hướng 4.3.** Mở rộng Bài toán 8 về trung điểm $MN$ và điểm cố định của $MN$.

**Bài toán 9.** *Với giả thiết như Bài toán 8, chứng minh rằng:*
a) $I$ là trung điểm của $MN$.
b) Khi $C$ thay đổi, đường thẳng $MN$ luôn đi qua một điểm cố định.

<figure class="thtt-fig">
<img src="{{ '/public/thtt/514/figures/hinh-11-trung-diem-mn.svg' | relative_url }}" alt="Bài toán 9: I là trung điểm MN và MN đi qua Y cố định">
<figcaption>Hình 11.</figcaption>
</figure>

**Lời giải** *(Hình 11).*
a) *Cách 1.* Theo Bài toán 8 có $\dfrac{AE}{AD} = \dfrac{BE}{BD}$. Lại có $\triangle DBM \sim \triangle EBN$ (g.g) nên $\dfrac{BE}{BD} = \dfrac{EN}{DM}$, suy ra $\dfrac{AE}{AD} = \dfrac{EN}{DM}$. Áp dụng định lý Menelaus cho $\triangle AMN$ và cát tuyến $DEI$:

$$\frac{IN}{IM} \cdot \frac{DM}{DA} \cdot \frac{EA}{EN} = 1 \Rightarrow IN = IM.$$

*Cách 2.* Theo câu a Bài toán 8 có $\dfrac{IM}{IB} = \dfrac{EA}{EB}$. Mặt khác $\triangle INB \sim \triangle DAB$ (g.g) nên $\dfrac{IN}{IB} = \dfrac{DA}{DB} = \dfrac{EA}{EB}$, suy ra $IM = IN$.

b) Gọi $K$ là giao điểm hai tiếp tuyến tại $A, B$ của $(O)$ (cố định), $X = AK \cap (O')$ (cố định), $Y$ là giao điểm hai tiếp tuyến tại $B, X$ của $(O')$ (cố định). Từ $\triangle BNM \sim \triangle BED$ (g.g) và $\triangle NXM \sim \triangle EAD$ (g.g) ta có $\dfrac{BN}{BM} = \dfrac{BE}{BD}$ và $\dfrac{XN}{XM} = \dfrac{AE}{AD}$. Kết hợp $\dfrac{BE}{BD} = \dfrac{AE}{AD}$ suy ra $\dfrac{BM}{BN} = \dfrac{XM}{XN}$. Do $BMXN$ nội tiếp $(O')$, theo kết quả Bài toán 8 thì $M, N, Y$ thẳng hàng, tức $MN$ đi qua $Y$ cố định.

**Hướng 4.4.** Qua $D$ kẻ đường thẳng song song với $AB$.

**Bài toán 10.** *Với giả thiết Bài toán 8, qua $D$ vẽ đường thẳng song song với $AB$ cắt lại $(O)$ tại $F$. Chứng minh $EF$ đi qua trung điểm của $AB$.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/514/figures/hinh-12-ef-trung-diem-ab.svg' | relative_url }}" alt="Bài toán 10: EF đi qua trung điểm H của AB">
<figcaption>Hình 12.</figcaption>
</figure>

**Lời giải** *(Hình 12).* Gọi $H = EF \cap AB$. Vì $DF \parallel AB$ nên $\operatorname{sđ}\overset{\frown}{FB} = \operatorname{sđ}\overset{\frown}{AD}$, suy ra:

$$\widehat{CHE} = \frac{1}{2}\left(\operatorname{sđ}\overset{\frown}{AE} + \operatorname{sđ}\overset{\frown}{FB}\right) = \frac{1}{2}\left(\operatorname{sđ}\overset{\frown}{AE} + \operatorname{sđ}\overset{\frown}{AD}\right) = \frac{1}{2}\operatorname{sđ}\overset{\frown}{DAE} = \widehat{DFE} = \widehat{CDE}.$$

Do đó tứ giác $CDHE$ nội tiếp. Mà $CDOE$ nội tiếp đường tròn đường kính $OC$, nên $H$ thuộc đường tròn đường kính $OC$, suy ra $\widehat{OHC} = 90^\circ \Rightarrow OH \perp AB$, tức $H$ là trung điểm $AB$.

**Hướng 4.5.** Qua $B$ kẻ đường thẳng song song với $DE$.

**Bài toán 11.** *Với giả thiết Bài toán 8, qua $B$ vẽ đường thẳng song song với $DE$ cắt $(O)$ tại $G$. Chứng minh $AG$ đi qua trung điểm của $DE$.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/514/figures/hinh-13-ag-trung-diem-de.svg' | relative_url }}" alt="Bài toán 11: AG đi qua trung điểm K của DE">
<figcaption>Hình 13.</figcaption>
</figure>

**Lời giải** *(Hình 13).* Gọi $K = AG \cap DE$. Theo Bài toán 8 ta có $\dfrac{EA}{EB} = \dfrac{DA}{DB}$. Do $BG \parallel DE$ nên hình thang $BGED$ cân, suy ra $EB = DG$ và $DB = EG$, do đó $\dfrac{EA}{DG} = \dfrac{DA}{EG}$. Mặt khác $\triangle EAK \sim \triangle GDK$ và $\triangle EGK \sim \triangle ADK$ nên $\dfrac{EA}{DG} = \dfrac{AK}{DK}$ và $\dfrac{DA}{EG} = \dfrac{AK}{EK}$. Suy ra $DK = EK$, tức $AG$ đi qua trung điểm $DE$.

**Hướng 4.6.** Đổi vai trò yếu tố cố định và chuyển động.

**Bài toán 12.** *Cho đường tròn $(I)$, từ điểm $C$ ngoài $(I)$ kẻ cát tuyến $CAB$ với $(I)$. Đường tròn $(O)$ thay đổi luôn đi qua $A, B$. Từ $C$ vẽ các tiếp tuyến $CD, CE$ với $(O)$. Chứng minh đường thẳng $DE$ luôn đi qua một điểm cố định khi $(O)$ thay đổi.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/514/figures/hinh-14-diem-co-dinh-k.svg' | relative_url }}" alt="Bài toán 12: DE đi qua điểm cố định K trên AB">
<figcaption>Hình 14.</figcaption>
</figure>

**Lời giải** *(Hình 14).* Gọi $K = DE \cap AB$, $J = DE \cap CO$, và $H$ là trung điểm $AB$ ($OH \perp AB$). Do $\triangle CJK \sim \triangle CHO$ nên $CK \cdot CH = CJ \cdot CO$. Mặt khác $CJ \cdot CO = CD^2 = CA \cdot CB$, suy ra $CK = \dfrac{CA \cdot CB}{CH}$ không đổi. Vì $C, A, B, H$ cố định nên $K$ cố định.

**Hướng 4.7.** Kẻ thêm tiếp tuyến tới $(O')$.

**Bài toán 13.** *Cho $(O; R)$ và $(O'; R')$ cắt nhau tại $A, B$. Từ $C$ trên tia đối của tia $AB$ vẽ các tiếp tuyến $CD, CE$ tới $(O)$ và $CM, CN$ tới $(O')$. Chứng minh ba đường thẳng $AB, DE, MN$ đồng quy.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/514/figures/hinh-15-dong-quy.svg' | relative_url }}" alt="Bài toán 13: ba đường thẳng AB, DE, MN đồng quy">
<figcaption>Hình 15.</figcaption>
</figure>

**Lời giải** *(Hình 15).* Gọi $I = DE \cap AB$ và $I' = MN \cap AB$, $H$ là trung điểm $AB$. Chứng minh tương tự Bài toán 12 ta có $CI \cdot CH = CA \cdot CB = CI' \cdot CH$, suy ra $I \equiv I'$. Vậy $AB, DE, MN$ đồng quy.

## Hướng khai thác thứ năm: Kẻ tiếp tuyến chung

**Bài toán 14.** *Cho $(O; R)$ và $(O'; R')$ cắt nhau tại $A, B$. Kẻ tiếp tuyến chung $CD$ của hai đường tròn ($C \in (O)$, $D \in (O')$). Gọi $I = AB \cap CD$. Chứng minh $I$ là trung điểm $CD$.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/514/figures/hinh-16-tiep-tuyen-chung.svg' | relative_url }}" alt="Bài toán 14: I là trung điểm tiếp tuyến chung CD">
<figcaption>Hình 16.</figcaption>
</figure>

**Lời giải** *(Hình 16).* Ta có $\widehat{CAI} = \widehat{BCI} = \dfrac{1}{2}\operatorname{sđ}\overset{\frown}{BC}$, nên $\triangle ACI \sim \triangle CBI$ (g.g), suy ra $CI^2 = AI \cdot BI$. Tương tự $DI^2 = AI \cdot BI$. Do đó $IC = ID$, hay $I$ là trung điểm $CD$.
