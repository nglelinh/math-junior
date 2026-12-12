---
layout: thtt_article
title: "Đường tròn nội tiếp tứ giác"
slug: 04-duong-tron-noi-tiep-tu-giac
section: "Bạn đọc tìm tòi"
author: "Nguyễn Bá Đang (Hà Nội)"
issue: 512
month: "02"
year: 2020
magazine_pages: "8–11"
pages: [10, 11, 12, 13]
lang: vi
permalink: /thtt/512/04-duong-tron-noi-tiep-tu-giac/
---

<figure class="thtt-fig thtt-header">
<img src="{{ '/public/thtt/512/photos/header-ban-doc-tim-toi.webp' | relative_url }}" alt="Chuyên mục Bạn đọc tìm tòi">
</figure>

Trong mọi tam giác bao giờ cũng tồn tại một đường tròn ngoại tiếp và một đường tròn nội tiếp. Điều đó còn đúng không với tứ giác? Trong bài viết này chúng tôi giới thiệu những tứ giác như vậy. Sách giáo khoa phổ thông đề cập rất ít về "Đường tròn tiếp xúc với bốn cạnh của tứ giác" mà ta thường gọi là đường tròn nội tiếp tứ giác hay tứ giác ngoại tiếp đường tròn. *Henri Pitot* là kỹ sư người Pháp, nhiều định lý hình học mang tên ông, năm 1725 ông công bố tính chất *"Tứ giác lồi $ABCD$ ngoại tiếp đường tròn khi và chỉ khi $AB + CD = BC + DA$"* có sách gọi là *Định lý Pitot*. Năm 1846 nhà toán học Thụy Sỹ *Jakob Steiner* cũng đã đưa ra nội dung trên và cách chứng minh tương tự. Chúng ta chứng minh tính chất này.

**Chứng minh.** Giả sử tứ giác $ABCD$ ngoại tiếp đường tròn $(I)$, các tiếp điểm thứ tự với các cạnh $AB, BC, CD, DA$ là $M, N, P, Q$ thì $AM = AQ$, $BM = BN$, $CN = CP$, $DP = DQ$. Cộng các vế lại ta có $AB + CD = BC + DA$.

Ngược lại, xét $AB + CD = BC + DA$. Giả sử $AB \le AD$, do $AB + CD = BC + DA \Rightarrow BC \le DC$.

<figure class="thtt-fig">
<img src="{{ '/public/thtt/512/figures/hinh-04-pitot.svg' | relative_url }}" alt="Chứng minh định lý Pitot cho tứ giác ABCD">
<figcaption>Hình 1. Chứng minh định lý Pitot.</figcaption>
</figure>

Khi đó tồn tại $Q, P$ tương ứng trên $AD$ và $DC$ sao cho: $AB = AQ$ và $CB = CP \Rightarrow DP = DQ$. Từ đó, các tam giác $ABQ, CBP$ và $DPQ$ là những tam giác cân. Suy ra phân giác của các góc ở đỉnh $A, C, D$ là ba đường trung trực của $\triangle BPQ$, nên các đường ấy đồng quy tại $I$. Do đó $I$ cách đều các cạnh của tứ giác $ABCD$, suy ra tồn tại đường tròn tâm $I$ tiếp xúc với các cạnh tứ giác. Sau đây xin giới thiệu một số bài toán xung quanh tứ giác đó.

**Bài toán 1.** *Cho tứ giác $ABCD$ ngoại tiếp đường tròn $(I)$. Gọi $M, N, P, Q$ lần lượt là các tiếp điểm của $(I)$ với các cạnh $AB, BC, CD, DA$. Chứng minh $AC, BD, MP, NQ$ đồng quy.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/512/figures/hinh-05-baitoan1.svg' | relative_url }}" alt="Tứ giác ABCD ngoại tiếp (I) với AC, BD, MP, NQ đồng quy">
<figcaption>Hình 2. Bài toán 1.</figcaption>
</figure>

**Lời giải.** Theo giả thiết $M, N, P, Q$ lần lượt là các tiếp điểm của $(I)$ với các cạnh $AB, BC, CD, DA$ nên $IM \perp AB$, $IP \perp CD$, từ $IM = IP \Rightarrow \triangle IMP$ là tam giác cân $\Rightarrow \widehat{IMP} = \widehat{IPM} \Rightarrow \widehat{BMP} = 90^\circ - \widehat{IMP} = 90^\circ - \widehat{IPM} = \widehat{MPC}$.

Từ $C$ kẻ đường thẳng song song với $AB$ cắt $MP$ tại $E$ thì $\widehat{CEP} = \widehat{BMP} = \widehat{CPM}$. Do đó $\triangle CPE$ là tam giác cân $\Rightarrow CP = CE$. Giả sử $AC$ cắt $MP$ tại $K$, $AB$ song song với $CE$ nên theo định lý Thales:

$$\frac{AK}{KC} = \frac{AM}{CE} = \frac{AM}{CP} \quad (1).$$

Gọi $H$ là giao điểm của $AC$ với $NQ$, $AF$ song song $BC$, chứng minh tương tự ta có:

$$\frac{AH}{HC} = \frac{AQ}{CN} \quad (2).$$

Mặt khác $AB, BC, CD, DA$ là các tiếp tuyến của đường tròn $(I)$ nên $AM = AQ$, $CP = CN$. Từ (1) và (2) $\Rightarrow \dfrac{AK}{KC} = \dfrac{AH}{HC}$, $K$ và $H$ nằm trên $AC$ suy ra $K \equiv H$.

Tương tự ta chứng minh được $BD, MP, NQ$ đồng quy, nên $AC, BD, MP, NQ$ đồng quy.

**Bài toán 2.** *Cho tam giác $ABC$ không cân, đường tròn nội tiếp tâm $I$ tiếp xúc với $BC, CA, AB$ lần lượt tại $D, E, F$, gọi $P$ là hình chiếu của $D$ trên $EF$. Chứng minh $PD$ là phân giác của góc $\widehat{BPC}$.*

**Lời giải.** *Cách 1.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/512/figures/hinh-06-baitoan2-c1.svg' | relative_url }}" alt="Tam giác ABC với hình chiếu P của D trên EF, cách 1">
<figcaption>Hình 3. Bài toán 2 – Cách 1.</figcaption>
</figure>

Gọi $H, K$ lần lượt là hình chiếu của $B$ và $C$ trên $EF$, $AC$ và $AB$ là tiếp tuyến đường tròn $(I)$ nên $\widehat{BFH} = \widehat{AFE} = \widehat{AEF} = \widehat{CEK}$. Suy ra $\triangle BHF \sim \triangle CKE \Rightarrow \dfrac{BH}{CK} = \dfrac{BF}{CE} = \dfrac{BD}{CD} = \dfrac{HP}{PK}$

$$\Rightarrow \triangle BHP \sim \triangle CKP \Rightarrow \widehat{BPH} = \widehat{CPK} \Rightarrow \widehat{BPD} = 90^\circ - \widehat{BPH} = 90^\circ - \widehat{CPK} = \widehat{CPD}.$$

Suy ra $PD$ là phân giác của góc $\widehat{BPC}$.

*Cách 2.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/512/figures/hinh-07-baitoan2-c2.svg' | relative_url }}" alt="Tam giác ABC với tiếp tuyến MN tại J, cách 2">
<figcaption>Hình 4. Bài toán 2 – Cách 2.</figcaption>
</figure>

Kéo dài $DP$ cắt đường tròn $(I)$ tại $J$, qua $J$ dựng tiếp tuyến với $(I)$ cắt $AB, AC$ lần lượt tại $M, N$. Từ cách dựng tam giác $IJD$ là tam giác cân tại $I$. Suy ra $\widehat{IDJ} = \widehat{IJD}$ và $\widehat{BDJ} = \widehat{MJD}$. Từ $B$ kẻ đường thẳng song song với $MN$ cắt $DJ$ tại $H$. Khi đó $\widehat{BHD} = \widehat{MJD} \Rightarrow \widehat{BHD} = \widehat{BDH} \Rightarrow BH = BD$.

Giả sử $BN$ cắt $JD$ tại $Q$, theo định lí Thales: $\dfrac{NQ}{QB} = \dfrac{NJ}{BH} = \dfrac{NJ}{BD}$. Gọi $R$ là giao điểm $EF$ và $BN$, chứng minh tương tự ta có: $\dfrac{NE}{BF} = \dfrac{NR}{RB}$, do $NJ = NE, BD = BF \Rightarrow \dfrac{NQ}{QB} = \dfrac{NR}{RB} \Rightarrow Q \equiv R$. Tương tự chứng minh được $MC, DJ, EF$ đồng quy, suy ra $PD$ là phân giác góc $\widehat{BPC}$.

**Bài toán 3.** *Đường tròn $(O)$ tiếp xúc với các cạnh $AB, BC, CD, DA$ của tứ giác $ABCD$ lần lượt tại $P, N, Q, M$. Chứng minh $MN$ vuông góc với $PQ$ khi và chỉ khi tứ giác $ABCD$ nội tiếp.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/512/figures/hinh-08-baitoan3.svg' | relative_url }}" alt="Tứ giác lưỡng tâm ABCD ngoại tiếp (O) và nội tiếp">
<figcaption>Hình 5. Bài toán 3.</figcaption>
</figure>

**Lời giải.** Theo giả thiết đường tròn $(O)$ tiếp xúc với các cạnh $AB, BC, CD, DA$ lần lượt tại $P, N, Q, M$ nên $OP, ON, OQ, OM$ lần lượt vuông góc với $AB, BC, CD, DA$. $AB, BC, CA, DA$ là các tiếp tuyến với đường tròn $(O)$, theo tính chất của tiếp tuyến với đường tròn thì $AM = AP$ và $CN = CQ$, tứ giác $MPNQ$ nội tiếp, suy ra:

$$\widehat{MQP} = \widehat{AMP} = \frac{1}{2}(180^\circ - \widehat{MAP}) = 90^\circ - \frac{1}{2}\widehat{DAB}.$$

Tương tự: $\widehat{QMN} = \widehat{QNC} = 90^\circ - \dfrac{1}{2}\widehat{BCD}$.

$$MN \perp PQ \Rightarrow \widehat{MQP} + \widehat{QMN} = 90^\circ \Rightarrow \widehat{MQP} + \widehat{QMN} = 90^\circ - \frac{1}{2}\widehat{DAB} + 90^\circ - \frac{1}{2}\widehat{BCD} = 180^\circ - \frac{1}{2}(\widehat{DAB} + \widehat{BCD}).$$

Do đó $\widehat{DAB} + \widehat{BCD} = 180^\circ \Rightarrow$ tứ giác $ABCD$ nội tiếp. Ngược lại nếu tứ giác $ABCD$ nội tiếp thì $\widehat{DAB} + \widehat{BCD} = 180^\circ \Rightarrow \widehat{MQP} + \widehat{QMN} = 90^\circ - \dfrac{1}{2}\widehat{DAB} + 90^\circ - \dfrac{1}{2}\widehat{BCD} = 180^\circ - \dfrac{1}{2}(\widehat{DAB} + \widehat{BCD}) = 90^\circ$. Vậy $MN \perp PQ$.

**Bài toán 4.** *Cho tứ giác $ABCD$ ngoại tiếp đường tròn $(I)$. Gọi $M, N, P, Q$ lần lượt là các tiếp điểm đường tròn $(I)$ với các cạnh $AB, BC, CD, DA$. Chứng minh rằng $BD, MQ, NP$ đồng quy.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/512/figures/hinh-09-baitoan4.svg' | relative_url }}" alt="BD, MQ, NP đồng quy tại T theo Menelaus">
<figcaption>Hình 6. Bài toán 4.</figcaption>
</figure>

**Lời giải.** Gọi $T$ là giao điểm của $MQ$ và $BD$, áp dụng định lý Menelaus cho $\triangle ABD$ và cát tuyến $QMT$, ta có:

$$\frac{MA}{MB} \cdot \frac{TB}{TD} \cdot \frac{QD}{QA} = 1 \quad (1).$$

Theo tính chất tiếp tuyến với đường tròn thì $AM = AQ, BM = BN, CN = CP, DP = DQ$. Thay vào (1) ta được:

$$\frac{MA \cdot TB \cdot QD}{MB \cdot TD \cdot QA} = \frac{TB \cdot DP}{BN \cdot TD} = 1 \Rightarrow \frac{TB \cdot DP \cdot NC}{BN \cdot TD \cdot PC} = \frac{TB \cdot PD \cdot NC}{TD \cdot PC \cdot NB} \Rightarrow \frac{BT \cdot PD \cdot NC}{TD \cdot PC \cdot NB} = 1.$$

Theo định lý đảo Menelaus thì $P, N, T$ thẳng hàng. Từ đó $BD, MQ, NP$ đồng quy.

**Bài toán 5.** *Cho $\triangle ABC$ và $I$ là tâm đường tròn nội tiếp tam giác. Đường tròn qua $B$ và tiếp xúc $AI$ tại $I$ cắt $AB$ tại $P$, đường tròn qua $C$ và tiếp xúc $AI$ tại $I$ cắt $AC$ tại $Q$. Chứng minh $PQ$ tiếp xúc với đường tròn $(I)$.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/512/figures/hinh-10-baitoan5.svg' | relative_url }}" alt="Hai đường tròn qua B, C tiếp xúc AI tại I và dây PQ tiếp xúc (I)">
<figcaption>Hình 7. Bài toán 5.</figcaption>
</figure>

**Lời giải.** Giả thiết đường tròn qua $B$ và tiếp xúc $AI$ tại $I$ cắt $AB$ tại $P$, đường tròn qua $C$ và tiếp xúc $AI$ tại $I$ cắt $AC$ tại $Q$, theo hệ thức lượng trong đường tròn thì $AP \cdot AB = AI^2 = AQ \cdot AC \Rightarrow B, P, Q, C$ cùng nằm trên một đường tròn. Suy ra $\widehat{BPQ} = 180^\circ - \widehat{ACB}$; giả thiết đường tròn $(BIP)$ tiếp xúc với $AI$ tại $I$ nên $\widehat{AIP} = \widehat{PBI} = \dfrac{1}{2}\widehat{ABC}$

$$\Rightarrow \widehat{BPI} = \widehat{PAI} + \widehat{BIA} = \frac{1}{2}(\widehat{BAC} + \widehat{ABC}) = 90^\circ - \frac{1}{2}\widehat{ACB} \Rightarrow \widehat{BPI} = \widehat{IPQ} = 90^\circ - \frac{1}{2}\widehat{ACB}.$$

Tương tự có: $\widehat{CQI} = \widehat{IQP} = 90^\circ - \dfrac{1}{2}\widehat{ABC}$, từ đó dễ dàng suy ra $I$ là tâm đường tròn bàng tiếp $\triangle APQ$. Do đó $PQ$ tiếp xúc đường tròn $(I)$.

**Bài toán 6.** *Cho tứ giác $ABCD$ ngoại tiếp đường tròn tâm $I$, đường chéo $AC, BD$ cắt nhau tại $E$. Gọi $J$ là tâm đường tròn nội tiếp $\triangle ABC$, $K$ là tâm đường tròn bàng tiếp $\triangle ACD$ ứng với góc $D$. Chứng minh ba điểm $K, J, E$ thẳng hàng.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/512/figures/hinh-11-baitoan6.svg' | relative_url }}" alt="Tứ giác ngoại tiếp ABCD với K, J, E thẳng hàng">
<figcaption>Hình 8. Bài toán 6.</figcaption>
</figure>

**Lời giải.** Gọi $P$ là tiếp điểm đường tròn $(I)$ và $BC$ thì $IP$ vuông góc $BC$ và $IP$ là bán kính đường tròn tâm $I$, kẻ $JQ$ vuông góc $BC$, suy ra $JQ$ là bán kính đường tròn nội tiếp $\triangle ABC$, suy ra $IP \parallel JQ$ và $B, I, J$ thẳng hàng, theo định lí Thales:

$$\frac{IP}{JQ} = \frac{BI}{BJ} \Rightarrow \frac{IP - JQ}{JQ} = \frac{BI - BJ}{BJ} = \frac{JI}{BJ} \Rightarrow \frac{IP}{JQ} - 1 = \frac{JI}{BJ} \Rightarrow \frac{IP}{JQ} = \frac{JI}{BJ} + 1.$$

Diện tích $\triangle ABC$ và tứ giác $ABCD$ ngoại tiếp đường tròn bán kính $JQ$ và $IP$ tương ứng là:

$$S_{ABC} = \frac{1}{2}(AB + BC + CA)JQ, \qquad S_{ABCD} = \frac{1}{2}(AB + BC + CD + DA)IP$$

$$\Rightarrow \frac{S_{ABC}}{S_{ABCD}} = \frac{(AB + BC + CA) \cdot JQ}{(AB + BC + CD + DA) \cdot IP}.$$

Mặt khác $\dfrac{S_{ABC}}{S_{ACD}} = \dfrac{BE}{DE} \Rightarrow \dfrac{S_{ABC}}{S_{ABCD}} = \dfrac{BE}{BD}$

$$\Rightarrow \frac{(AB + BC + CA) \cdot JQ}{(AB + BC + CD + DA) \cdot IP} = \frac{BE}{BD} \Rightarrow \frac{(AB + BC + CA) \cdot BD}{(AB + BC + CD + DA) \cdot BE} = \frac{IP}{JQ} = \frac{JI}{JB} + 1$$

$$\Rightarrow \frac{(AB + BC + CA) \cdot BD}{(AB + BC + CD + DA) \cdot BE} - 1 = \frac{JI}{JB} \Rightarrow \frac{(AB + BC + CA) \cdot BD - (AB + BC + CD + DA)BE}{(AB + BC + CD + DA)BE} = \frac{JI}{JB}$$

$$\Rightarrow \frac{(AB + BC + CA)DE - (CD + DA - CA)BE}{(AB + BC + CD + DA)BE} = \frac{JI}{JB} \quad (1).$$

Kẻ $KH \perp AD$ thì $KH$ là bán kính đường tròn bàng tiếp $\triangle ACD \Rightarrow S_{ACD} = \dfrac{1}{2}(CD + DA - CA)KH$, từ đó suy ra:

$$\frac{S_{ADC}}{S_{ABCD}} = \frac{(CD + DA - AC)KH}{(AB + BC + CD + DA)IL} = \frac{DE}{DB}.$$

Tương tự như trên suy ra:

$$\frac{KI}{KD} = \frac{(AB + BC + AC)DE - (CD + DA - AC)BE}{(AB + BC + CD + DA)DE} \quad (2).$$

Chia (1) cho (2) được:

$$\frac{JI}{JB} \cdot \frac{KD}{KI} = \frac{DE}{BE} \Rightarrow \frac{JI}{JB} \cdot \frac{KD}{KI} \cdot \frac{BE}{DE} = 1.$$

Theo định lý Menelaus đảo cho $\triangle BID$ ta thấy ba điểm $K, J, E$ thẳng hàng.

**Bài toán 7.** *Cho tam giác nhọn $ABC$, $AA_1, BB_1, CC_1$ là các đường cao, đường tròn bàng tiếp ứng với các góc $A, B, C$ tiếp xúc với cạnh $BC, CA, AB$ theo thứ tự $A_2, B_2, C_2$. Chứng minh $B_1C_1$ tiếp xúc với đường tròn nội tiếp $(I)$ thì $A_1$ thuộc đường tròn $(A_2B_2C_2)$.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/512/figures/hinh-12-baitoan7.svg' | relative_url }}" alt="Tam giác nhọn ABC với B1C1 tiếp xúc (I) và A1 thuộc (A2B2C2)">
<figcaption>Hình 9. Bài toán 7.</figcaption>
</figure>

**Lời giải.** Gọi $O$ là tâm đường tròn ngoại tiếp $\triangle ABC$ và $H$ là trực tâm tam giác đó, $M$ là trung điểm $BC$. Gọi $A', B', C'$ là các tiếp điểm của đường tròn $(I)$ với các cạnh $BC, CA, AB$ suy ra $MA' = MA_2$, $B_2$ và $B'$ đối xứng qua trung điểm của $AC$, $C_2$ và $C'$ đối xứng qua trung điểm của $AB$.

Theo giả thiết $B_1C_1$ tiếp xúc với đường tròn $(I)$ nên $\triangle ABC \sim \triangle AC_1B_1$, từ đó suy ra đường tròn bàng tiếp ứng với góc $A$ tiếp xúc cạnh $BC, AB$ tại $A_2$ và $E$ tương ứng đường tròn $(I)$ tiếp xúc với $BC$ và cạnh $AB$, dẫn đến ba điểm $B', I, E$ thẳng hàng, $IC' \perp AB, IB' \perp AC$ nên tứ giác $AB'IC'$ nội tiếp, suy ra:

$$\widehat{C'IE} = \widehat{BAC} = \widehat{COM} \Rightarrow \triangle EIC' \sim \triangle COM \Rightarrow \frac{EC'}{CM} = \frac{IC'}{OM} \quad (*).$$

Theo tính chất đường tròn nội tiếp và bàng tiếp $MA_2 = MA' \Rightarrow CA' = BA_2$. Cũng theo tính chất tiếp tuyến đường tròn, ta có:

$$EC' = EB + BC' = BA_2 + BA' = CA' + BA' = BC = 2CM.$$

Từ đẳng thức $(*)$ có: $\dfrac{EC'}{CM} = \dfrac{IC'}{OM} = 2 \Rightarrow OM = \dfrac{IA'}{2} \Rightarrow I, O, A_2$ thẳng hàng $\Rightarrow OI = OA_2$, $C_2$ là tiếp điểm đường tròn bàng tiếp với cạnh $AB \Rightarrow A_2C_2 \perp AB, A_2B_2 \perp AC$. Vậy tứ giác $AC_2A_2B_2$ nội tiếp đường tròn đường kính $AA_2$, suy ra $A_1$ thuộc đường tròn $(A_2B_2C_2)$.

*Lưu ý.* Bài toán này vẽ hình không hề dễ, chìa khóa để vẽ hình $OM = \dfrac{IA'}{2}$ dẫn đến ba điểm $I, O, A_2$ thẳng hàng.

### Tài liệu tham khảo

1. Nguyễn Bá Đang – *Những Định lí chọn lọc trong hình học phẳng*, NXBGD Việt Nam, 2016.
2. Kì thi Olympic dành cho nữ sinh châu Âu (EGMO).
3. Kì thi Olympic của CHLB Nga mang tên I.F. Sharygin.
