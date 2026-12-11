---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 393), Đọc lại cho đúng & Sách sắp phát hành"
slug: "12-giai-bai-ky-truoc-393"
section: "Giải bài kì trước"
author: "Ban Biên tập THTT"
issue: 397
month: "07"
year: 2010
magazine_pages: "18–26"
pages: "18–26"
lang: vi
permalink: /thtt/397/12-giai-bai-ky-truoc-393/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/397/photos/header-giai-bai.webp' | relative_url }}" alt="Giải bài kì trước">
</figure>

### Bài T1/393
*Cho $2010$ số tự nhiên $a_1, a_2, a_3, \dots, a_{2010}$ thỏa mãn điều kiện*

$$\frac{1}{a_1^{11}} + \frac{1}{a_2^{11}} + \frac{1}{a_3^{11}} + \dots + \frac{1}{a_{2010}^{11}} = \frac{1005}{1024}.$$

*Hãy tính* $A = \dfrac{a_{2010}^6}{a_1^5} + \dfrac{a_{2009}^6}{a_2^5} + \dfrac{a_{2008}^6}{a_3^5} + \dots + \dfrac{a_1^6}{a_{2010}^5}$.

**Lời giải.** Đặt $B = \dfrac{1}{a_1^{11}} + \dfrac{1}{a_2^{11}} + \dfrac{1}{a_3^{11}} + \dots + \dfrac{1}{a_{2010}^{11}}$.
- Nếu có ít nhất một số $a_i = 1$ thì $\dfrac{1}{a_i^{11}} = 1 \Rightarrow B > 1$, trái với $B = \dfrac{1005}{1024} < 1$. Vậy mọi $a_i > 1$.
- Nếu $a_1 = a_2 = \dots = a_{2010} = 2$ thì $B = \dfrac{1}{2^{11}} \times 2010 = \dfrac{1005}{1024}$, thỏa mãn giả thiết.
- Nếu có ít nhất một số $a_i > 2$ thì $\dfrac{1}{a_i^{11}} < \dfrac{1}{2^{11}} \Rightarrow B < \dfrac{1}{2^{11}} \times 2010 = \dfrac{1005}{1024}$, trái giả thiết.

Vậy $a_1 = a_2 = \dots = a_{2010} = 2$. Thay vào biểu thức $A$, ta được $A = 2 \times 2010 = 4020$. $\square$

*Nhận xét (Việt Hải):* Các bạn giải đúng đến từ Phú Thọ, Vĩnh Phúc, Hà Nam, Hải Phòng, Nghệ An, Hà Tĩnh và TP. Hồ Chí Minh (17 bạn).

---

### Bài T2/393
*Cho tam giác $ABC$ có góc $B$ và góc $C$ nhọn. Vẽ đường phân giác $BD$ và đường cao $AH$ của tam giác đó. Biết rằng $\widehat{ADB} = \widehat{AHD} = \alpha$. Tính số đo góc $\alpha$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/397/figures/12-t2-393.svg' | relative_url }}" alt="Hình vẽ Bài T2/393">
  <figcaption>Hình vẽ Bài T2/393</figcaption>
</figure>

**Lời giải.** Từ giả thiết ta có

$$\alpha = \widehat{ADB} = \widehat{DBC} + \widehat{BCA} = \frac{\widehat{ABC}}{2} + \widehat{BCA} \Rightarrow \widehat{ABC} + 2\widehat{BCA} = 2\alpha.$$

Trên tia đối của tia $AB$ lấy điểm $E$ sao cho $\widehat{ACE} = \widehat{ACB}$. Khi đó tam giác $EBC$ có $D$ là giao điểm ba đường phân giác và $\widehat{EBC} + \widehat{ECB} = 2\alpha$, hay

$$\widehat{BEC} = 180^\circ - 2\alpha \Rightarrow \widehat{DEC} = \frac{\widehat{BEC}}{2} = 90^\circ - \alpha = \widehat{DHC} \quad (\text{do } \widehat{AHD} = \alpha).$$

Suy ra $\triangle DEC = \triangle DHC$ (g.c.g) $\Rightarrow CE = CH$. Từ đó $\triangle CEA = \triangle CHA$ (c.g.c) nên $\widehat{CEA} = \widehat{CHA} = 90^\circ$, suy ra $\widehat{AHD} = \widehat{AED}$.

Vậy $\alpha = \widehat{AHD} = \widehat{AED} = \dfrac{\widehat{AEC}}{2} = 45^\circ$. $\square$

*Nhận xét (Nguyễn Xuân Bình):* Mấu chốt là dự đoán được $\alpha = 45^\circ$; ngoài cách trên có thể phản chứng loại $\alpha > 45^\circ$ và $\alpha < 45^\circ$. Tuyên dương 5 bạn đến từ Hải Phòng, Hà Tĩnh, Quảng Ngãi.

---

### Bài T3/393
*Tìm nghiệm nguyên của phương trình $y^3 = x^6 + 2x^4 - 1000$.*

**Lời giải.** *(Theo đa số các bạn)* Với $|x| \ge 5$ ta có $2x^4 > 1000 \Rightarrow y^3 = x^6 + 2x^4 - 1000 > x^6 \Rightarrow y > x^2$.

Mặt khác $(x^2 + 1)^3 - y^3 = (x^6 + 3x^4 + 3x^2 + 1) - (x^6 + 2x^4 - 1000) = x^4 + 3x^2 + 1001 > 0 \; (\forall x)$, nên $x^2 + 1 > y$.

Vậy $x^2 < y < x^2 + 1$, vô lí vì $x, y$ nguyên. Suy ra $|x| \le 4$ hay $x \in \{0; \pm 1; \pm 2; \pm 3; \pm 4\}$. Kiểm tra trực tiếp ta thấy $x = 0, y = -10$ là nghiệm duy nhất. $\square$

*Nhận xét (Trần Hữu Nam):* Các bạn tham gia đều giải đúng; tuyên dương 6 bạn có lời giải gọn đến từ Vĩnh Phúc, Phú Thọ, Hải Phòng, Thanh Hóa, Quảng Bình, Quảng Ngãi.

---

### Bài T4/393
*Tìm giá trị nhỏ nhất của biểu thức*

$$P = \frac{a}{b+c+d-a} + \frac{b}{c+d+a-b} + \frac{c}{d+a+b-c} + \frac{d}{a+b+c-d}$$

*trong đó $a, b, c, d$ là độ dài các cạnh của một tứ giác lồi.*

**Lời giải.** Đặt $x = b+c+d-a,\; y = c+d+a-b,\; z = d+a+b-c,\; t = a+b+c-d$, suy ra

$$a = \frac{y+z+t-x}{4};\; b = \frac{z+t+x-y}{4};\; c = \frac{t+x+y-z}{4};\; d = \frac{x+y+z-t}{4}.$$

Vì $a, b, c, d$ là độ dài bốn cạnh tứ giác lồi nên $x, y, z, t > 0$. Do đó

$$P = \frac{1}{4}\left[\left(\frac{y}{x}+\frac{x}{y}\right) + \left(\frac{z}{x}+\frac{x}{z}\right) + \left(\frac{t}{x}+\frac{x}{t}\right) + \left(\frac{z}{y}+\frac{y}{z}\right) + \left(\frac{t}{y}+\frac{y}{t}\right) + \left(\frac{t}{z}+\frac{z}{t}\right) - 4\right].$$

Áp dụng $\dfrac{m}{n} + \dfrac{n}{m} \ge 2$ ($m, n > 0$, đẳng thức khi $m = n$), ta có $P \ge \dfrac{1}{4}(2\cdot 6 - 4) = 2$.

Vậy $P_{\min} = 2$, đạt được khi và chỉ khi tứ giác đã cho là hình thoi. $\square$

*Nhận xét (Phạm Thị Bạch Ngọc):* Có thể giải bằng BĐT $\dfrac{a^2}{x} + \dfrac{b^2}{y} \ge \dfrac{(a+b)^2}{x+y}$ hoặc Bunyakovsky. Mở rộng cho đa giác $n$ cạnh ($n \ge 3$) với $S = a_1 + \dots + a_n$:

$$\frac{a_1}{S - 2a_1} + \frac{a_2}{S - 2a_2} + \dots + \frac{a_n}{S - 2a_n} \ge \frac{n}{n-2},$$

đẳng thức khi $a_1 = a_2 = \dots = a_n$. Tuyên dương 23 bạn đến từ Hà Nội, Thái Bình, Nam Định, Hà Nam, Vĩnh Phúc, Thanh Hóa, Nghệ An, Phú Thọ, Quảng Ngãi, Bến Tre, Ninh Thuận.

---

### Bài T5/393
*Cho tam giác $ABC$ cân tại $C$. Gọi $O, I$ theo thứ tự là tâm đường tròn ngoại tiếp, nội tiếp tam giác $ABC$, $D$ là điểm thuộc cạnh $BC$ sao cho $DO$ vuông góc với $BI$. Chứng minh rằng $DI$ song song với $AC$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/397/figures/12-t5-393.svg' | relative_url }}" alt="Hình vẽ Bài T5/393">
  <figcaption>Hình vẽ Bài T5/393</figcaption>
</figure>

**Lời giải.** Do tam giác $ACB$ cân tại $C$ nên $C, I, O, M$ thẳng hàng và $CM \perp AB$ ($M$ là trung điểm $AB$).

Ta chứng minh cho trường hợp $\widehat{ACB} < 60^\circ$, tức $O$ nằm giữa $I$ và $C$ (trường hợp $\widehat{ACB} > 60^\circ$ tương tự; khi $\widehat{ACB} = 60^\circ$ thì $O \equiv I$ và $DI, AC$ cùng vuông góc với $BI$ nên $ID \parallel CA$).

Gọi $H$ là giao điểm của $DO$ và $BI$, ta có

$$\widehat{HOI} = \widehat{IBM} \quad (\text{cùng phụ với } \widehat{BIM} = \widehat{HIO}) = \widehat{IBD} \quad (\text{do } IB \text{ là phân giác } \widehat{ABC}),$$

suy ra $\widehat{IOD} + \widehat{IBD} = 180^\circ \Rightarrow OIBD$ là tứ giác nội tiếp $\Rightarrow \widehat{OID} = \widehat{OBD}$.

Mà $\widehat{OBD} = \widehat{OCD}$ (do $OB = OC$) nên $\widehat{OID} = \widehat{OCB} \Rightarrow \widehat{OID} = \widehat{OCA}$. Do đó $ID \parallel CA$. $\square$

*Nhận xét (Phan Thị Minh Nguyệt):* Cần chia đúng ba trường hợp theo góc $\widehat{ACB}$ so với $60^\circ$. Tuyên dương 3 bạn đến từ Hải Dương, Nam Định, Khánh Hòa.

---

### Bài T6/393
*Cho $a, b, c$ là các số thực dương thỏa mãn điều kiện*

$$\frac{1}{a+b+1} + \frac{1}{b+c+1} + \frac{1}{c+a+1} \ge 1. \tag{1}$$

*Chứng minh rằng $a + b + c \ge ab + bc + ca$.*

**Lời giải.** *(Theo đa số các bạn)* Áp dụng BĐT Bunyakovsky cho hai bộ ba số dương ta có

$$(a+b+1)(a+b+c^2) \ge (a+b+c)^2;\quad (b+c+1)(b+c+a^2) \ge (a+b+c)^2;\quad (c+a+1)(c+a+b^2) \ge (a+b+c)^2.$$

Kết hợp với (1) suy ra

$$\frac{2(a+b+c) + a^2 + b^2 + c^2}{(a+b+c)^2} \ge \frac{1}{a+b+1} + \frac{1}{b+c+1} + \frac{1}{c+a+1} \ge 1.$$

Vậy $2(a+b+c) + a^2 + b^2 + c^2 \ge (a+b+c)^2 \Leftrightarrow a + b + c \ge ab + bc + ca$ (đpcm). Đẳng thức xảy ra khi và chỉ khi $a = b = c = 1$. $\square$

*Nhận xét (Nguyễn Thanh Hồng):* Hai hướng tổng quát từ bạn đọc:
- *Hướng 1 (Trần Đức Khôi, Hà Tĩnh):* Với $a, b, c, x, y, z > 0$, $xz < 3$ và $\sum \dfrac{1}{y(a+b)+z} \ge x$, ta có $z(a+b+c) \ge (xz-1)(a^2+b^2+c^2)y + (xz+1)(ab+bc+ca)y$.
- *Hướng 2 (Khổng Hữu Hiệp, Bến Tre):* Với $a_1, \dots, a_n > 0$, $0 < k \le n$, $s = \sum_{i=1}^n a_i$ và $\sum_{i=1}^n \dfrac{1}{s - a_i + 1} \ge k$, ta có $(n-k)s \ge 2k \sum_{1 \le i < j \le n} a_i a_j$.

---

### Bài T7/393
*Cho ngũ giác nội tiếp $ABCDE$ với $AC \parallel DE$ và $\widehat{AMB} = \widehat{BMC}$, trong đó $M$ là trung điểm của đoạn $BD$. Chứng minh rằng đường thẳng $BE$ đi qua trung điểm của đoạn thẳng $AC$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/397/figures/12-t7-393.svg' | relative_url }}" alt="Hình vẽ Bài T7/393">
  <figcaption>Hình vẽ Bài T7/393</figcaption>
</figure>

**Lời giải.** Chọn điểm $F$ trên đường tròn ngoại tiếp ngũ giác $ABCDE$ sao cho $CF \parallel BD$. Khi đó $\triangle BCM = \triangle DFM$ (c.g.c) $\Rightarrow \widehat{BMC} = \widehat{DMF}$.

Kết hợp với giả thiết $\widehat{BMC} = \widehat{AMB}$, ta được $\widehat{AMB} = \widehat{DMF}$, suy ra ba điểm $A, M, F$ thẳng hàng.

Vì $AC \parallel DE$ nên $AE = CD$ và $CE = AD$. Từ đó

$$CB\cdot CE = CB\cdot AD = DA\cdot DF, \tag{1}$$

$$AB\cdot AE = AB\cdot CD = BA\cdot BF. \tag{2}$$

Mặt khác, do $AF$ đi qua trung điểm $M$ của $BD$ nên $S_{ABF} = S_{ADF}$, dẫn đến $BA\cdot BF = DA\cdot DF$ (vì $\sin\widehat{ABF} = \sin\widehat{ADF}$) (3).

Từ (1), (2), (3) suy ra $CB\cdot CE = AB\cdot AE$, kết hợp với $\sin\widehat{BCE} = \sin\widehat{BAE}$ ta được $S_{BCE} = S_{ABE}$. Do đó $BE$ đi qua trung điểm của $AC$. $\square$

*Nhận xét (Hồ Quang Vinh):* Một số bạn giải bằng tứ giác điều hòa, hàng điểm điều hòa. Tuyên dương 20 bạn đến từ Hà Nội, Hải Phòng, Vĩnh Phúc, Phú Thọ, Hải Dương, Nam Định, Nghệ An, Hà Tĩnh, Đà Nẵng, Quảng Nam, Phú Yên, Bến Tre, TP. Hồ Chí Minh.

---

### Bài T8/393
*Cho tứ diện $OABC$ có góc tam diện đỉnh $O$ vuông. Chứng minh rằng*

$$\cot AB\cdot\cot BC + \cot BC\cdot\cot CA + \cot CA\cdot\cot AB \le \frac{3}{2},$$

*trong đó $\cot AB$ là kí hiệu cotang của góc nhị diện cạnh $AB$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/397/figures/12-t8-393.svg' | relative_url }}" alt="Hình vẽ Bài T8/393">
  <figcaption>Hình vẽ Bài T8/393</figcaption>
</figure>

**Lời giải.** Đặt $OA = a, OB = b, OC = c$. Ta có $OA \perp (OBC)$. Kẻ $OM \perp BC$, theo định lí ba đường vuông góc thì $AM \perp BC$ và $OA \perp OM$ nên $\cot BC = \cot\widehat{OMA} = \dfrac{OM}{OA}$.

Trong tam giác vuông $OBC$ có $\dfrac{1}{OM^2} = \dfrac{1}{b^2} + \dfrac{1}{c^2} \Rightarrow OM = \dfrac{bc}{\sqrt{b^2+c^2}}$. Ta được $\cot BC = \dfrac{bc}{a\sqrt{b^2+c^2}}$. Tương tự $\cot CA = \dfrac{ca}{b\sqrt{c^2+a^2}}$; $\cot AB = \dfrac{ab}{c\sqrt{a^2+b^2}}$. Do đó

$$\cot AB\cdot\cot BC + \cot BC\cdot\cot CA + \cot CA\cdot\cot AB = \frac{b^2}{\sqrt{(a^2+b^2)(b^2+c^2)}} + \frac{c^2}{\sqrt{(b^2+c^2)(c^2+a^2)}} + \frac{a^2}{\sqrt{(c^2+a^2)(a^2+b^2)}}. \tag{1}$$

Áp dụng BĐT Cauchy cho từng số hạng:

$$\frac{b^2}{\sqrt{(a^2+b^2)(b^2+c^2)}} \le \frac{1}{2}\left(\frac{b^2}{a^2+b^2} + \frac{b^2}{b^2+c^2}\right),$$

và hai BĐT tương tự. Cộng theo vế rồi kết hợp với (1) ta được vế trái $\le \dfrac{3}{2}$. Đẳng thức xảy ra khi và chỉ khi $OA = OB = OC$. $\square$

*Nhận xét (Nguyễn Anh Dũng):* Cũng có thể chứng minh biểu thức bằng $\cos A + \cos B + \cos C \le \dfrac{3}{2}$ (với $A, B, C$ là ba góc tam giác $ABC$). Tuyên dương 11 bạn đến từ Hải Dương, Phú Thọ, Nghệ An, Quảng Trị, Quảng Ngãi, Bình Định, Bến Tre, Tiền Giang, Vĩnh Long.

---

### Bài T9/393
*Cho tam giác $ABC$ nhọn, các đường cao $BK$ và $CL$ cắt nhau tại $H$. Một đường thẳng đi qua $H$ cắt $AB, AC$ lần lượt tại $P, Q$. Chứng minh rằng $HP = HQ$ khi và chỉ khi $MP = MQ$, với $M$ là trung điểm của cạnh $BC$.*

**Lời giải — Cách 1.** *(Theo bạn Nguyễn Hồng Sơn, 12/1, THPT chuyên Nguyễn Bỉnh Khiêm, Quảng Nam — Hình 1)*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/397/figures/12-t9-393-hinh-1.svg' | relative_url }}" alt="Bài T9/393 — Hình 1">
  <figcaption>Hình 1</figcaption>
</figure>

Gọi $I$ là trực tâm tam giác $BHP$, $I$ thuộc $CH$ và $PI \perp BH$; $BI \perp PH$ (1).
- *Điều kiện cần:* Từ (1), chú ý rằng $QC \perp PH$ nên $PI \parallel CQ$, suy ra $\triangle HIP = \triangle HCQ$ (g.c.g) $\Rightarrow HI = HC$. Lại có $MB = MC \Rightarrow HM \parallel IB$ (2). Từ (1) và (2) suy ra $HM \perp PQ$, kết hợp $HP = HQ$ suy ra $MP = MQ$.
- *Điều kiện đủ:* Gọi $R$ là điểm đối xứng của $Q$ qua $M$. Khi đó $BRCQ$ là hình bình hành (3), suy ra $BR \parallel CQ \parallel PI$ (4). Mặt khác do $MP = MQ = MR$ nên $RP \perp PQ$, kết hợp với (1) suy ra $RP \parallel BI$ (5). Từ (4) và (5) suy ra $BRPI$ là hình bình hành (6). Từ (3) và (6) suy ra $CQIP$ là hình bình hành, do đó $HP = HQ$.

**Lời giải — Cách 2.** *(Theo bạn Nguyễn Mạnh Quân, 11A1, THPT chuyên Vĩnh Phúc — Hình 2)*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/397/figures/12-t9-393-hinh-2.svg' | relative_url }}" alt="Bài T9/393 — Hình 2">
  <figcaption>Hình 2</figcaption>
</figure>

Gọi $(M)$ là đường tròn đường kính $BC$. Áp dụng định lí Menelaus cho tam giác $APQ$ với các cát tuyến $BHK, CHL$, ta có

$$\frac{\overline{BA}}{\overline{BP}}\cdot\frac{\overline{HP}}{\overline{HQ}}\cdot\frac{\overline{KQ}}{\overline{KA}} = 1 = \frac{\overline{CA}}{\overline{CQ}}\cdot\frac{\overline{HQ}}{\overline{HP}}\cdot\frac{\overline{LP}}{\overline{LA}}.$$

Chú ý $\overline{BA}\cdot\overline{LA} = \mathcal{P}_{A/(M)} = \overline{CA}\cdot\overline{KA}$, $\overline{BP}\cdot\overline{LP} = \mathcal{P}_{P/(M)}$, $\overline{CQ}\cdot\overline{KQ} = \mathcal{P}_{Q/(M)}$, ta có

$$\left(\frac{HP}{HQ}\right)^2 = \frac{\overline{CA}\cdot\overline{KA}}{\overline{BA}\cdot\overline{LA}}\cdot\frac{\overline{BP}\cdot\overline{LP}}{\overline{CQ}\cdot\overline{KQ}} = \frac{\mathcal{P}_{P/(M)}}{\mathcal{P}_{Q/(M)}}.$$

Vậy $HP = HQ \Leftrightarrow \mathcal{P}_{P/(M)} = \mathcal{P}_{Q/(M)} \Leftrightarrow MP = MQ$. $\square$

*Nhận xét (Nguyễn Minh Hà):* Nếu dùng định lí Con Bướm cần phát biểu dạng tổng quát: *Tứ giác $ABCD$ nội tiếp $(O)$, $P = AC \cap BD$. Đường thẳng qua $P$ cắt $(O)$ tại $E, F$; cắt $AB, CD$ tại $G, H$; cắt $CB, AD$ tại $I, J$. Khi đó*

$$\frac{1}{PE} - \frac{1}{PF} = \frac{1}{PG} - \frac{1}{PH} = \frac{1}{PI} - \frac{1}{PJ}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/397/figures/12-t9-393-hinh-3.svg' | relative_url }}" alt="Bài T9/393 — Hình 3 (Định lí Con Bướm tổng quát)">
  <figcaption>Hình 3 — Định lí Con Bướm tổng quát</figcaption>
</figure>

Bài toán vẫn đúng khi tam giác $ABC$ tù. Tuyên dương 7 bạn đến từ Hà Nội, Hải Dương, Bến Tre, Phú Yên, Quảng Nam, Bình Định, TP. Hồ Chí Minh.

---

### Bài T10/393
*Tìm tất cả các số thực $k$ và $m$ sao cho $k(x^3 + y^3 + z^3) + mxyz \ge (x+y+z)^3$ với mọi $x, y, z$ không âm.*

**Lời giải.** *(Theo bạn Đặng Hữu Trọng, 11A1, THPT Quỳ Hợp 2, Nghệ An)*
- *Điều kiện cần:* Cho $x = y = z > 0 \Rightarrow 3k + m \ge 27$. Cho $x = y > 0, z = 0 \Rightarrow k \ge 4$.
- *Điều kiện đủ:* Giả sử $k \ge 4$ và $3k + m \ge 27$. Khi đó

$$k(x^3 + y^3 + z^3) + mxyz \ge k(x^3 + y^3 + z^3) + (27 - 3k)xyz$$

$$= 4(x^3 + y^3 + z^3) + 15xyz + (k - 4)(x^3 + y^3 + z^3 - 3xyz) \ge 4(x^3 + y^3 + z^3) + 15xyz$$

(vì $k \ge 4$ và $x^3 + y^3 + z^3 \ge 3xyz$). Ta cần chứng minh $4(x^3 + y^3 + z^3) + 15xyz \ge (x+y+z)^3$ (1), tương đương với

$$x(x-y)(x-z) + y(y-z)(y-x) + z(z-x)(z-y) \ge 0. \tag{2}$$

Không giảm tổng quát giả sử $x \ge y \ge z$. Khi đó (2) tương đương với

$$x(x-y)^2 + z(y-z)^2 + (x-y)(y-z)(x-y+z) \ge 0 \quad \text{(luôn đúng)}. \quad \square$$

*Nhận xét (Đặng Hùng Thắng):* BĐT (2) chính là BĐT Schur bậc 1; tổng quát $x^n(x-y)(x-z) + y^n(y-z)(y-x) + z^n(z-x)(z-y) \ge 0$ với $n \in \mathbb{N}$. Tuyên dương 11 bạn đến từ Vĩnh Phúc, Phú Thọ, Nam Định, Hải Dương, Thái Bình, Nghệ An, Đà Nẵng, Quảng Ngãi, Cà Mau, Bến Tre.

---

### Bài T11/393
*Cho dãy số thực $(x_n)$ ($n = 1, 2, \dots$) thỏa mãn $\ln(1 + x_n^2) + nx_n = 1$ với mọi $n \in \mathbb{N}^*$. Tìm $\displaystyle\lim_{n \to +\infty}\frac{n(1 - nx_n)}{x_n}$.*

**Lời giải.** Với mỗi $n \in \mathbb{N}^*$ đặt $f_n(x) = \ln(1 + x^2) + nx - 1$. Ta có

$$f_n'(x) = \frac{2x}{1 + x^2} + n = \frac{(x+1)^2}{1+x^2} + n - 1 \ge 0,$$

$f_n'(x) = 0 \Leftrightarrow n = 1, x = -1$, nên $f_n$ tăng thực sự. Vì $f_n(0) = -1 < 0$ và $f_n\left(\dfrac{1}{n}\right) = \ln\left(1 + \dfrac{1}{n^2}\right) > 0$, nên tồn tại duy nhất $x_n \in \left(0; \dfrac{1}{n}\right)$ sao cho $f_n(x_n) = 0$. Bởi vậy

$$\lim_{n \to +\infty}\frac{n(1 - nx_n)}{x_n} = \lim_{n \to +\infty}\frac{n\ln(1 + x_n^2)}{x_n} = \lim_{n \to +\infty}\left(nx_n \cdot \ln(1 + x_n^2)^{\frac{1}{x_n^2}}\right) = 1$$

(vì $x_n \to 0 \Rightarrow nx_n = 1 - \ln(1+x_n^2) \to 1$ và $\lim_{x \to 0}\ln(1+x^2)^{1/x^2} = 1$). Chú ý $\dfrac{n(1 + nx_n)}{x_n} = \dfrac{n}{x_n} + n^2 \to +\infty$. $\square$

*Nhận xét (Nguyễn Minh Đức):* Do sơ suất đề toán đã in nhầm dấu cộng trong $\dfrac{n(1+nx_n)}{x_n}$, tòa soạn xin lỗi tác giả và bạn đọc. Bạn Nguyễn Mạnh Quân (11A1, THPT chuyên Vĩnh Phúc) đã tính đúng cả hai giới hạn.

---

### Bài T12/393
*Tìm tất cả các hàm số liên tục $f: \mathbb{R} \to \mathbb{R}$ thỏa mãn điều kiện*

$$f(x + f(y)) = 2y + f(x), \quad \forall x, y \in \mathbb{R}. \tag{1}$$

**Lời giải.** *(Theo đa số các bạn)*
- $f$ là đơn ánh: nếu $f(y_1) = f(y_2)$ thì $f(x + f(y_1)) = f(x + f(y_2)) \Rightarrow 2y_1 + f(x) = 2y_2 + f(x) \Rightarrow y_1 = y_2$.
- Từ (1), tập giá trị của $f$ là $\mathbb{R}$, nên tồn tại $a \in \mathbb{R}$ để $f(a) = 0$. Thay $y = a$ vào (1): $f(x) = 2a + f(x) \Rightarrow a = 0$ và $f(0) = 0$.
- Thay $x = 0$ vào (1): $f(f(y)) = 2y, \; \forall y \in \mathbb{R}$ (2).
- Thay $x = f(t)$ vào (1) và dùng (2): $f(f(t) + f(y)) = 2y + f(f(t)) = 2(y+t) = f(f(y+t))$. Do $f$ đơn ánh nên $f(t + y) = f(t) + f(y), \; \forall t, y \in \mathbb{R}$ (3).

Vì $f$ cộng tính và liên tục (phương trình hàm Cauchy) nên $f(x) = bx$. Thế vào (1) được $b^2 x = 2x \Rightarrow b = \pm\sqrt{2}$. Thử lại, hai hàm $f(x) = \pm\sqrt{2}x$ đều thỏa mãn. $\square$

*Nhận xét (Nguyễn Văn Mậu):* Tuyên dương 36 bạn có lời giải đúng trên cả nước.

---

### Bài L1/393
*Học sinh $A$ chạy theo đường tròn bán kính $R = 30\text{m}$ với tốc độ không đổi $u = 3{,}14\text{ m/s}$. Học sinh $B$ chạy đuổi theo học sinh $A$ xuất phát từ tâm đường tròn đó. Trong khi đuổi, học sinh $B$ luôn chạy trên bán kính nối tâm với học sinh $A$ với tốc độ không đổi $v = 2u$. Hỏi sau bao lâu thì học sinh $B$ đuổi kịp học sinh $A$?*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/397/figures/12-l1-393.svg' | relative_url }}" alt="Hình vẽ Bài L1/393">
  <figcaption>Hình vẽ Bài L1/393</figcaption>
</figure>

**Lời giải.** Vận tốc góc của học sinh $A$ là $\omega = \dfrac{u}{R}$. Khi học sinh $B$ đến điểm $M$ ($OM = r$), vectơ vận tốc $\vec{v}$ của $B$ hợp với $\overrightarrow{OM}$ một góc $\varphi$. Vì hai học sinh luôn trên cùng một bán kính nên

$$\omega = \frac{v\sin\varphi}{r} \implies \sin\varphi = \frac{r}{2R}.$$

Vì $0 \le r \le R$ nên góc $\varphi$ biến thiên từ $0$ đến $\dfrac{\pi}{6}$. Xét khoảng thời gian rất nhỏ $\Delta t$:

$$\Delta r = 2R\Delta(\sin\varphi) = 2R\cdot 2\cos\left(\varphi + \frac{\Delta\varphi}{2}\right)\sin\frac{\Delta\varphi}{2} \approx 2R\Delta\varphi\cos\varphi.$$

Do vận tốc theo phương bán kính là $v\cos\varphi = 2\omega R\cos\varphi$, nên $\Delta t = \dfrac{\Delta r}{2\omega R\cos\varphi} = \dfrac{\Delta\varphi}{\omega}$.

Vậy thời gian học sinh $B$ đuổi kịp học sinh $A$ là

$$t = \sum \Delta t = \frac{\sum \Delta\varphi}{\omega} = \frac{\pi R}{6u} = 5\text{ (s)}. \qquad \square$$

*Nhận xét (Nguyễn Xuân Quang):* Tuyên dương 11 bạn có lời giải đúng.

---

### Bài L2/393
*Một hạt có khối lượng $m$ chuyển động dưới tác động của một lực $\vec{F} = -\alpha m\vec{r}$ ($\alpha > 0$ là hằng số, $\vec{r}$ là bán kính vectơ đối với gốc tọa độ). Tìm quỹ đạo chuyển động của hạt, biết tại thời điểm ban đầu hạt có tọa độ $\vec{r} = r_0\vec{i}$ và vận tốc $\vec{v} = v_0\vec{j}$.*

**Lời giải.**
- Theo phương $Ox$: $F_x = ma_x = mx'' \Rightarrow x'' + \alpha x = 0$ (1), có nghiệm $x = A_x\sin(\sqrt{\alpha}t + \varphi_1)$ (2). Với $t = 0$: $x = r_0 \Rightarrow r_0 = A_x\sin\varphi_1$ (3) và $v_x = 0 \Rightarrow 0 = A_x\sqrt{\alpha}\cos\varphi_1$ (4). Suy ra $\varphi_1 = \dfrac{\pi}{2}, A_x = r_0$, nên $x = r_0\cos(\sqrt{\alpha}t)$ (5).
- Theo phương $Oy$: $y'' + \alpha y = 0$ (6), có nghiệm $y = A_y\sin(\sqrt{\alpha}t + \varphi_2)$ (7). Với $t = 0$: $y = 0 \Rightarrow 0 = A_y\sin\varphi_2$ (8) và $v_y = v_0 \Rightarrow v_0 = A_y\sqrt{\alpha}\cos\varphi_2$ (9). Suy ra $\varphi_2 = 0, A_y = \dfrac{v_0}{\sqrt{\alpha}}$, nên $y = \dfrac{v_0}{\sqrt{\alpha}}\sin(\sqrt{\alpha}t)$ (10).

Từ (5) và (10) suy ra

$$\left(\frac{x}{r_0}\right)^2 + \left(\frac{\sqrt{\alpha}y}{v_0}\right)^2 = 1.$$

Vậy quỹ đạo của hạt là một đường elip. $\square$

*Nhận xét (Nguyễn Văn Thuận):* Tuyên dương 4 bạn đến từ Thái Nguyên, Nam Định, Hà Nam, Cần Thơ.

---

### Đọc lại cho đúng
Do sơ suất, đề bài **T12/396** (trang 17 số báo 396) đã in nhầm $HB'$ và $HC'$. Đề nghị sửa lại là $HB$ và $HC$. Thành thật xin lỗi tác giả và bạn đọc. — *THTT*

### Sách sắp phát hành
Tạp chí *Toán học và Tuổi trẻ* giới thiệu bộ sách **Tuyển chọn theo chuyên đề: Chuẩn bị cho kì thi tốt nghiệp THPT và thi vào Đại học, Cao đẳng môn Toán** gồm 2 tập (phát hành đầu năm học mới):
- **Tập 1:** Đại số, Lượng giác, Giải tích.
- **Tập 2:** Hình học, Tổ hợp – Xác suất, Số phức.
