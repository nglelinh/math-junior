---
layout: thtt_article
title: "Phát triển tư duy và kỹ năng giải toán cho học sinh thông qua một bài toán hình học không gian"
slug: "04-phat-trien-tu-duy-ky-nang-giai-toan-hinh-hoc-khong-gian"
section: "Diễn đàn dạy học toán"
author: "Nguyễn Thanh Hải (GV THPT Bắc Sơn, Thanh Hóa)"
issue: 560
month: 2
year: 2024
magazine_pages: "12–18"
pages: "12–18"
lang: vi
permalink: /thtt/560/04-phat-trien-tu-duy-ky-nang-giai-toan-hinh-hoc-khong-gian/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/560/photos/sec-dien-dan.webp' | relative_url }}" alt="Chuyên mục Diễn đàn dạy học toán">
</figure>

Trong chương trình môn Toán THPT trước đây và chương trình 2018 hiện nay, hình học không gian (HHKG) đóng một vai trò quan trọng, luôn xuất hiện trong những câu khó của các đề thi chọn học sinh giỏi cấp Tỉnh, hoặc là các câu vận dụng, vận dụng cao trong đề thi tốt nghiệp THPT. Tư duy lập luận quy lạ về quen luôn được đặt lên hàng đầu khi xử lý các bài toán này vì tính hiệu quả, thiết thực của phương pháp. Bài viết đưa ra một bài toán mà qua việc tìm hiểu và phát triển bài toán đó, hy vọng sẽ hình thành nên những hướng tư duy, phân tích lôgic, kỹ năng cần thiết cho học sinh khi giải toán HHKG. Từ đó gây dựng niềm đam mê Toán học nói chung và môn HHKG nói riêng.

## I. Bài toán mở đầu

**Bài toán.** *Cho hình chóp $S.ABCD$ có đáy $ABCD$ là hình chữ nhật, cạnh bên $SA$ vuông góc với đáy. Gọi $H, K$ lần lượt là hình chiếu vuông góc của $A$ trên các cạnh $SB, SD$.*
- a) *Chứng minh rằng $SC \perp (AHK)$.*
- b) *Gọi $I$ là tâm mặt cầu ngoại tiếp hình chóp $S.ABD$, $G$ là trọng tâm tam giác $SBD$. Chứng minh $\overrightarrow{AG} = \dfrac{2}{3}\overrightarrow{AI}$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/560/figures/fig-04-1.svg' | relative_url }}" alt="Hình vẽ Bài toán mở đầu: Hình chóp S.ABCD có SA vuông góc với đáy">
</figure>

a) Ta có:
$$\begin{cases} AH \perp (SBC) \Rightarrow AH \perp SC \\ AK \perp (SCD) \Rightarrow AK \perp SC \end{cases} \Rightarrow SC \perp (AHK).$$

b) Dễ thấy ba điểm $A, B, D$ cùng nhìn $SC$ dưới một góc vuông, do đó tâm $I$ của mặt cầu ngoại tiếp hình chóp $S.ABCD$ là trung điểm của cạnh $SC$. Ta có:
$$\begin{cases} \overrightarrow{AS} + \overrightarrow{AB} + \overrightarrow{AD} = 3\overrightarrow{AG} \\ \overrightarrow{AS} + \overrightarrow{AB} + \overrightarrow{AD} = \overrightarrow{AS} + \overrightarrow{AC} = 2\overrightarrow{AI} \end{cases} \Rightarrow \overrightarrow{AG} = \frac{2}{3}\overrightarrow{AI}.$$
Trong ý này ta còn tìm được bán kính mặt cầu $R = \dfrac{1}{2}\sqrt{AS^2 + AB^2 + AD^2}$.

## II. Phát triển bài toán mở đầu

Từ bài toán mở đầu (BTMĐ) là chóp tứ giác $S.ABCD$ ta bỏ đi điểm $A$ để trở thành tứ diện $SBCD$, đồng thời thêm các giả thiết như:
- Thay giả thiết tứ giác $ABCD$ là hình chữ nhật bằng giả thiết tam giác $BCD$ vuông tại $C$.
- Thay giả thiết $SA \perp (ABCD)$ bằng giả thiết hai tam giác $\triangle SBC$ vuông ở $B$ và $\triangle SDC$ vuông ở $D$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/560/figures/fig-04-2.svg' | relative_url }}" alt="Bỏ điểm A từ hình chóp S.ABCD thành tứ diện S.BCD">
</figure>

Với việc chân đường cao đã ẩn, thì bài toán trở nên rất khó, khó ngay từ bước vẽ hình để bắt đầu làm, vì chân đường cao là yếu tố quan trọng nhất của một bài toán hình học không gian, hầu hết tính toán đều phải thông qua nó. Khi phát hiện ra những yếu tố bổ sung như vậy, ta xác định chân đường cao kẻ từ $S$ đến mặt phẳng $(BCD)$ như sau:

Trong $\text{mp}(BCD)$ kẻ các đường thẳng $Dt \parallel BC,\ Bt' \parallel CD$. Đặt $A = Dt \cap Bt'$. Dễ thấy tứ giác $ABCD$ là hình chữ nhật. Suy ra:
$$\begin{cases} CD \perp Dt \\ CD \perp SD \end{cases} \Rightarrow CD \perp (SDt) \Rightarrow (BCD) \perp (SDt) \quad (*); \qquad \begin{cases} CB \perp Bt' \\ CB \perp SB \end{cases} \Rightarrow CB \perp (SBt') \Rightarrow (BCD) \perp (SBt') \quad (**).$$
Từ $(*), (**)$ suy ra $(SDt)$ và $(SBt')$ cùng vuông góc với mặt đáy $(BCD)$, nên giao tuyến $(SDt) \cap (SBt') = SA$ vuông góc với đáy $(BCD) \Leftrightarrow SA \perp (BCD)$.

**Tổng quát lên ta có kết quả:**
- *Nếu hình chóp $S.BCD$ có $\widehat{SDC} = \widehat{SBC} = 90^\circ$ thì chân đường cao hạ từ $S$ xuống đáy $(BCD)$ là điểm đối xứng của $C$ qua điểm $K$ (với $K$ là tâm đường tròn ngoại tiếp tam giác $BCD$).*

*Lý giải:* Gọi $I$ là trung điểm của $SC$ suy ra $BI = DI = CI = \dfrac{1}{2}SC$. Xét hình chóp $I.BCD$ có ba cạnh bên bằng nhau, nên chân đường cao hạ từ $I$ xuống đáy chính là $K$ — tâm đường tròn ngoại tiếp tam giác $BCD$. Từ đó suy ra nếu gọi $H$ là điểm đối xứng của $C$ qua $K$ thì dẫn đến $SH \parallel IK \Rightarrow SH \perp (BCD)$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/560/figures/fig-04-3.svg' | relative_url }}" alt="Chân đường cao H của chóp S.BCD đối xứng với C qua tâm ngoại tiếp K">
</figure>

- *Giả thiết như bài toán mở đầu, nếu gọi $Q$ là hình chiếu vuông góc của $A$ trên $SC$ thì bốn điểm $A, H, K, Q$ đồng phẳng, chúng cùng nằm trên mặt phẳng qua $A$ và vuông góc với $SC$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/560/figures/fig-04-4.svg' | relative_url }}" alt="Bốn điểm A, H, K, Q đồng phẳng và vuông góc với SC">
</figure>

- *Cho hình chóp $S.ABD$ có ba cạnh $AS, AB, AD$ đôi một vuông góc ta luôn có $A, G, I$ thẳng hàng và thỏa mãn $\overrightarrow{AG} = \dfrac{2}{3}\overrightarrow{AI}$, ngoài ra bán kính mặt cầu ngoại tiếp chóp là $R = \dfrac{1}{2}\sqrt{AS^2 + AB^2 + AD^2}$ (với $I$ là tâm cầu, $G$ là trọng tâm tam giác $SBD$).*

## III. Dựa trên những ý tưởng này, ta cùng đến với một số bài toán sau

**Bài 1.** *Cho hình chóp $S.ABC$ có đáy $ABC$ là tam giác vuông ở $A$, $AB = 1,\ AC = \sqrt{3}$, tam giác $SAB$ vuông ở $B$, tam giác $SAC$ vuông ở $C$. Biết rằng khoảng cách từ điểm $C$ đến $\text{mp}(SAB)$ bằng $\dfrac{\sqrt{3} }{2}$. Tìm bán kính mặt cầu ngoại tiếp chóp $S.ABC$.*

*Phân tích.* Đáy $ABC$ vuông ở $A$, $\triangle SAB$ vuông ở $B$, $\triangle SAC$ vuông ở $C$ gợi liên tưởng tới đỉnh còn lại của hình chữ nhật $ABHC$.

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/560/figures/fig-04-5.svg' | relative_url }}" alt="Hình vẽ giải Bài 1: Dựng hình chữ nhật ABHC">
</figure>

Gọi $H$ là đỉnh thứ tư của hình chữ nhật $ABHC$, ta có $AB \perp BH,\ AB \perp SB \Rightarrow AB \perp (SBH) \Rightarrow (SBH) \perp (ABC)$ $(*)$. Tương tự $(SCH) \perp (ABC)$ $(**)$. Từ $(*), (**)$ suy ra $SH \perp (ABC)$. Mặt cầu ngoại tiếp chóp $S.ABC$ cũng chính là mặt cầu ngoại tiếp chóp $S.ABHC$.

Gọi $K$ là hình chiếu của $H$ trên $SB$. Ta có $d(C, (SAB)) = d(H, (SAB)) = HK = \dfrac{\sqrt{3} }{2}$;
$$KH \cdot SB = SH \cdot BH \Rightarrow SB = \frac{\sqrt{3}SH}{\dfrac{\sqrt{3} }{2} } = 2SH.$$
Ta có $SA^2 = SH^2 + AH^2 = SB^2 + AB^2 \Rightarrow SH^2 = 1 \Rightarrow R = \dfrac{1}{2}SA = \dfrac{1}{2}\sqrt{SH^2 + HA^2} = \dfrac{\sqrt{5} }{2}$.

**Bài 2.** *Cho hình chóp $S.ABC$ có đáy $ABC$ là một tam giác vuông cân tại $B$, $AB = 2a$, $\widehat{SAB} = \widehat{SCB} = 90^\circ$ và góc giữa đường thẳng $BC$ và mặt phẳng $(SAB)$ bằng $30^\circ$. Tính khoảng cách từ $S$ đến đường thẳng $AB$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/560/figures/fig-04-6.svg' | relative_url }}" alt="Hình vẽ giải Bài 2: Dựng hình vuông ABCD với SD vuông góc đáy">
</figure>

Kẻ đường thẳng $CD \parallel AB,\ CD = AB \Rightarrow BC \perp CD$. Mặt khác $BC \perp SC \Rightarrow BC \perp (SCD) \Rightarrow (SCD) \perp (ABC)$ $(1)$. Tương tự ta cũng suy ra được $(SAD) \perp (ABC)$ $(2)$.
Từ $(1), (2)$ suy ra $SD \perp (ABC)$ và $ABCD$ là hình vuông. Gọi $\alpha = (BC, (SAB))$. Suy ra:
$$\sin\alpha = \frac{d(C, (SAB))}{CB} = \frac{d(D, (SAB))}{CB} = \frac{d(D, (SAB))}{AD} = \frac{DH}{AD}$$
$$\Leftrightarrow \sin 30^\circ = \frac{DH}{AD} \Leftrightarrow \frac{1}{2} = \frac{DH}{AD} \Rightarrow DH = \frac{1}{2}AD = a.$$
$$\frac{1}{DH^2} = \frac{1}{DA^2} + \frac{1}{DS^2} \Rightarrow SD = \frac{2a\sqrt{3} }{3} \Rightarrow SA = \sqrt{SD^2 + AD^2} = \frac{4a\sqrt{3} }{3}.$$

**Bài 3.** *Cho tứ diện $ABCD$ có $AB = AD = 2,\ CD = 2\sqrt{2},\ \widehat{ABC} = \widehat{DAB} = 90^\circ$. Góc giữa $AD$ và $BC$ bằng $45^\circ$. Tính khoảng cách giữa hai đường thẳng $AC, DB$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/560/figures/fig-04-7.svg' | relative_url }}" alt="Hình vẽ giải Bài 3: Dựng hình vuông ADHB">
</figure>

Dựng hình vuông $ADHB$, suy ra $(AD, BC) = \widehat{CBH} = 45^\circ$ và $DH \perp (HCB)$. Do đó $DH \perp HC \Rightarrow \triangle HDC$ vuông cân $\Rightarrow CH = 2$.
Xét $\triangle HBC$ có $\widehat{CBH} = 45^\circ,\ CH = HB = 2$ nên $\triangle HBC$ vuông cân tại $H$. Điều này dẫn đến $CH \perp (ADHB) \Rightarrow CH \perp BD$, mà $BD \perp AH$ suy ra $BD \perp (CHA)$. Kẻ $OK \perp AC\ (O = AH \cap BD)$ thì $d(AC, BD) = OK = \dfrac{\sqrt{6} }{3}$.

**Bài 4.** *Cho hình chóp $S.ABC$ có $SA$ vuông góc với đáy $(ABC)$, $SA = 2BC$ và $\widehat{BAC} = 120^\circ$. Gọi $H, K$ lần lượt là hình chiếu của $A$ lên $SB, SC$. Tính góc giữa hai mặt phẳng $(ABC)$ và $(AHK)$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/560/figures/fig-04-8.svg' | relative_url }}" alt="Hình vẽ giải Bài 4: Đường kính AD của đường tròn ngoại tiếp tam giác ABC">
</figure>

Dựng đường kính $AD$ của đường tròn ngoại tiếp tam giác $ABC$. Theo định lí sin trong tam giác $ABC$ thì $AD = 2R = \dfrac{BC}{\sin 120^\circ} = \dfrac{2BC}{\sqrt{3} }$.
Theo BTMĐ ta có $SD \perp (AHK),\ SA \perp (ABC)$. Do đó $((AHK), (ABC)) = (SD, SA) = \widehat{ASD}$.
$$\tan\widehat{ASD} = \frac{AD}{SA} = \frac{\dfrac{2BC}{\sqrt{3} } }{2BC} = \frac{\sqrt{3} }{3} \Rightarrow \widehat{ASD} = 30^\circ \Rightarrow ((ABC), (AHK)) = 30^\circ.$$

**Bài 5.** *Cho hình chóp $S.ABC$ có $\widehat{BAC} = 90^\circ$, $SA = BC$ và $SA$ vuông góc với mặt phẳng $(ABC)$. Gọi $H, K$ lần lượt là hình chiếu của $A$ trên $SB, SC$. Gọi $M$ là trung điểm của $SA$, $G$ là trọng tâm tam giác $ABC$. Tính tỉ số $\dfrac{V_{M.AHK} }{V_{G.AHK} }$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/560/figures/fig-04-9.svg' | relative_url }}" alt="Hình vẽ giải Bài 5: Dựng hình chữ nhật ABDC và AQ vuông góc SD">
</figure>

Dựng hình chữ nhật $ABDC$ và kẻ $AQ \perp SD$ tại $Q$, chứng minh được bốn điểm $A, H, Q, K$ cùng nằm trên một mặt phẳng vuông góc với $SD$. Khi đó:
$$\frac{V_{M.AHK} }{V_{G.AHK} } = \frac{d(M; (AHK))}{d(G; (AHK))} = \frac{\dfrac{1}{2}d(S; (AHK))}{\dfrac{1}{3}d(D; (AHK))} = \frac{3}{2} \cdot \frac{SQ}{DQ} \quad (*).$$
Mặt khác $SA = BC = AD$ nên tam giác $SAD$ cân tại $A$, dẫn đến $Q$ là trung điểm của $SD$. Nên từ $(*)$ suy ra $\dfrac{V_{M.AHK} }{V_{G.AHK} } = \dfrac{3}{2}$.

**Bài 6.** *Cho lăng trụ đứng $ABC.A'B'C'$ có đáy $ABC$ là tam giác vuông tại $A$, $AB = a,\ AC = a\sqrt{3}$, cạnh bên $AA' = 2a$. Tính bán kính mặt cầu ngoại tiếp lăng trụ $ABC.A'B'C'$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/560/figures/fig-04-10.svg' | relative_url }}" alt="Hình vẽ giải Bài 6: Lăng trụ đứng ABC.A'B'C'">
</figure>

Mặt cầu ngoại tiếp hình lăng trụ đứng $ABC.A'B'C'$ cũng chính là mặt cầu ngoại tiếp hình chóp $A'.ABC$. Gọi $I$ là tâm mặt cầu đó, $G$ là trọng tâm $\triangle A'BC$, theo BTMĐ thì:
$$2\overrightarrow{AI} = 3\overrightarrow{AG} = \overrightarrow{AA'} + \overrightarrow{AB} + \overrightarrow{AC} \Rightarrow 4\overrightarrow{AI}^2 = (\overrightarrow{AA'} + \overrightarrow{AB} + \overrightarrow{AC})^2$$
hay $4R^2 = AA'^2 + AB^2 + AC^2 = 4a^2 + a^2 + 3a^2 = 8a^2$. Suy ra $R = a\sqrt{2}$.

**Bài 7.** *Trong không gian $Oxyz$, cho mặt cầu $(S)$ có tâm $I(-1; 0; 2)$ đi qua điểm $A(0; 1; 1)$. Xét các điểm $B, C, D$ thuộc $(S)$ sao cho $AB, AC, AD$ đôi một vuông góc với nhau. Tìm thể tích lớn nhất của tứ diện $ABCD$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/560/figures/fig-04-11.svg' | relative_url }}" alt="Hình vẽ giải Bài 7: Hình hộp chữ nhật nội tiếp mặt cầu (S)">
</figure>

Ta có $\overrightarrow{IA} = (1; 1; -1) \Rightarrow R = IA = \sqrt{3}$. Cũng từ $\overrightarrow{AB} + \overrightarrow{AC} + \overrightarrow{AD} = 2\overrightarrow{AI}$ suy ra:
$$AB^2 + AC^2 + AD^2 = 4R^2 = 12 \quad (*).$$
Do tứ diện $ABCD$ có ba cạnh $AB, AC, AD$ đôi một vuông góc với nhau nên có thể tích $V = \dfrac{1}{6}AB \cdot AC \cdot AD$ $(**)$.
Từ $(*)$ theo BĐT Cauchy: $12 \ge 3\sqrt[3]{AB^2 \cdot AC^2 \cdot AD^2} \Rightarrow 12^3 \ge 27(AB \cdot AC \cdot AD)^2 \Rightarrow AB \cdot AC \cdot AD \le 8$.
Dấu "$=$" xảy ra khi $AB = AC = AD = 2$. Vậy từ $(**)$ suy ra $\max V_{ABCD} = \dfrac{4}{3}$.

**Bài 8.** *Trong không gian $Oxyz$, cho mặt cầu $(S): (x + 1)^2 + (y - 2)^2 + (z + 3)^2 = 25$ và điểm $A(2; 2; 1)$. Xét các điểm $B, C, D$ thuộc $(S)$ sao cho $AB, AC, AD$ đôi một vuông góc với nhau. Tính khoảng cách lớn nhất từ tâm của $(S)$ đến mặt phẳng $(BCD)$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/560/figures/fig-04-12.svg' | relative_url }}" alt="Hình vẽ giải Bài 8: Trọng tâm G của tam giác BCD cố định">
</figure>

Mặt cầu $(S)$ có tâm $I(-1; 2; -3)$, bán kính $R = 5$, đi qua điểm $A(2; 2; 1)$. Theo BTMĐ, gọi $G$ là trọng tâm tam giác $BCD$ thì $\overrightarrow{AG} = \dfrac{2}{3}\overrightarrow{AI}$, từ đây ta tìm được tọa độ điểm $G\left(0; 2; -\dfrac{5}{3}\right)$. Dẫn đến mặt phẳng $(BCD)$ luôn đi qua điểm cố định là $G\left(0; 2; -\dfrac{5}{3}\right)$.
Gọi $K$ là hình chiếu vuông góc của $I$ lên mặt phẳng $(BCD)$. Khi đó $d(I; (BCD)) = IK \le IG = \dfrac{5}{3}$. Vậy $\max d(I; (BCD)) = \dfrac{5}{3}$, đạt được khi $K \equiv G$.

**Bài 9.** *Trong không gian $Oxyz$, cho mặt cầu $(S)$ có tâm $I(1; 2; 3)$ bán kính $R = 5$ và điểm $P(2; 4; 5)$ nằm bên trong mặt cầu. Qua $P$ dựng ba dây cung $AA', BB', CC'$ của mặt cầu $(S)$ đôi một vuông góc với nhau. Dựng hình hộp chữ nhật có ba kích thước là $PA, PB, PC$. Gọi $PQ$ là đường chéo của hình hộp chữ nhật đó, biết rằng $Q$ luôn chạy trên một mặt cầu cố định. Tìm bán kính của mặt cầu đó.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/560/figures/fig-04-13.svg' | relative_url }}" alt="Hình vẽ giải Bài 9: Hình hộp chữ nhật kích thước PA, PB, PC với đường chéo PQ">
</figure>

Gọi $G$ là trọng tâm tam giác $ABC$, khi đó $\overrightarrow{IA} + \overrightarrow{IB} + \overrightarrow{IC} = 3\overrightarrow{IG}$:
$$\Rightarrow 9IG^2 = 3R^2 + 2(\overrightarrow{IA}\cdot\overrightarrow{IB} + \overrightarrow{IB}\cdot\overrightarrow{IC} + \overrightarrow{IC}\cdot\overrightarrow{IA}) \Leftrightarrow 9IG^2 = 9R^2 + 4\overrightarrow{IP}\cdot(\overrightarrow{PA} + \overrightarrow{PB} + \overrightarrow{PC}) \Leftrightarrow 3IG^2 = 3R^2 + 4\overrightarrow{IP}\cdot\overrightarrow{PG} \quad (*).$$
Đặt $G(x; y; z),\ R = 5,\ I(1; 2; 3),\ P(2; 4; 5)$ và biến đổi $(*)$ ta được:
$$x^2 + y^2 + z^2 - \frac{10}{3}x - \frac{20}{3}y - \frac{26}{3}z + \frac{47}{3} = 0.$$
Suy ra $G$ thuộc mặt cầu tâm $J\left(\dfrac{5}{3}; \dfrac{10}{3}; \dfrac{13}{3}\right)$, bán kính $R' = \dfrac{\sqrt{153} }{3}$.
Mặt khác theo BTMĐ suy ra $\overrightarrow{PQ} = 3\overrightarrow{PG}$, dẫn đến phép vị tự $V_{(P, k=3)}: G \mapsto Q$. Vậy điểm $Q$ chạy trên mặt cầu cố định có bán kính $R'' = k \cdot R' = 3 \cdot \dfrac{\sqrt{153} }{3} = \sqrt{153}$.

## IV. Bài tập củng cố

1. Cho hình chóp $S.ABC$ có $AB = a,\ AC = a\sqrt{3},\ SB > 2a$ và $\widehat{ABC} = \widehat{BAS} = \widehat{BCS} = 90^\circ$. Gọi $\alpha$ là góc tạo bởi đường thẳng $SB$ và mặt phẳng $(SAC)$, biết $\sin\alpha = \dfrac{\sqrt{11} }{11}$. Tính thể tích khối chóp $S.ABC$.
2. Tính bán kính mặt cầu ngoại tiếp tứ diện $ABCD$ biết $AB = 2,\ CD = 2\sqrt{3},\ \widehat{ABC} = \widehat{BAD} = 90^\circ$ và góc giữa $AD$ và $BC$ bằng $30^\circ$.
3. Cho hình chóp $S.ABC$ có đáy $ABC$ là tam giác vuông tại $A$, $AB = a,\ AC = 2a$. Biết $\widehat{SBA} = \widehat{SCA} = 90^\circ$ và khoảng cách giữa hai đường thẳng $SA, BC$ bằng $\dfrac{2a}{3}$. Tính diện tích của mặt cầu ngoại tiếp hình chóp $S.ABC$.
4. Tính bán kính mặt cầu ngoại tiếp tứ diện $ABCD$ biết $AB = 2,\ CD = 2\sqrt{2},\ \widehat{ABC} = \widehat{BAD} = 90^\circ$ và góc giữa $AD$ và $BC$ bằng $45^\circ$.
5. Cho tứ diện $ABCD$ biết $AB = AC = \sqrt{2},\ BC = 2,\ DB = DC = \sqrt{3}$. Góc giữa hai mặt phẳng $(ABC); (DBC)$ bằng $45^\circ$. Tính bán kính mặt cầu ngoại tiếp tứ diện $ABCD$.
6. Cho hình chóp $S.ABC$ có $SA \perp (ABC)$, $SA = AC = a,\ \widehat{ABC} = 30^\circ$. Gọi $H, K$ lần lượt là hình chiếu của $A$ trên $SB, SC$. Gọi $\alpha$ là góc giữa $SA$ và mặt phẳng $(AHK)$. Tính $\sin\alpha$.
7. Cho tứ diện $ABCD$ có $AD \perp (ABC)$, đáy $ABC$ thỏa mãn điều kiện $\dfrac{\cot A + \cot B + \cot C}{2} = \dfrac{BC}{AB \cdot AC} + \dfrac{CA}{BC \cdot BA} + \dfrac{AB}{CA \cdot CB}$. Gọi $H, K$ lần lượt là hình chiếu vuông góc của $A$ lên $DB$ và $DC$. Tính thể tích $V$ của khối cầu ngoại tiếp khối chóp $A.BCHK$.
8. Cho hình chóp $S.ABC$ có đáy $ABC$ là tam giác cân tại $A$, $AB = a,\ \widehat{BAC} = 120^\circ,\ \widehat{SBA} = \widehat{SCA} = 90^\circ$. Biết góc giữa $SB$ và đáy $(ABC)$ bằng $60^\circ$. Tính thể tích khối chóp $S.ABC$.
9. Cho tứ diện $ABCD$ có $AB = BC = CD = 2,\ AC = BD = 1,\ AD = \sqrt{3}$. Tính bán kính mặt cầu ngoại tiếp tứ diện $ABCD$.
10. Trong không gian $Oxyz$, cho mặt cầu $(S): (x - 1)^2 + (y - 2)^2 + (z - 3)^2 = 25$ và điểm $M(4; 6; 3)$. Qua điểm $M$ kẻ các tia $Mx, My, Mz$ đôi một vuông góc với nhau và cắt mặt cầu $(S)$ tại các điểm tương ứng là $A, B, C$. Biết mặt phẳng $(ABC)$ luôn đi qua một điểm cố định, tìm tọa độ điểm cố định đó.
11. Trong không gian $Oxyz$, cho mặt cầu $(S)$ có tâm $I(-1; 2; -1)$ đi qua điểm $A(0; 1; -1)$. Xét các điểm $B, C, D$ thuộc $(S)$ sao cho $AB, AC, AD$ đôi một vuông góc với nhau. Tìm thể tích lớn nhất của tứ diện $ABCD$.
12. Trong không gian $Oxyz$, cho mặt cầu $(S)$ có tâm $I(-2; 0; 3)$ bán kính $R = 4$ và điểm $M(-1; 0; 1)$ nằm bên trong mặt cầu. Qua $M$ dựng ba dây cung $AA', BB', CC'$ của mặt cầu $(S)$ đôi một vuông góc với nhau. Dựng hình hộp chữ nhật có cạnh là $MA, MB, MC$. Gọi $MN$ là đường chéo của hình hộp chữ nhật đó, biết rằng $N$ luôn chạy trên một mặt cầu cố định. Tìm bán kính của mặt cầu đó.
