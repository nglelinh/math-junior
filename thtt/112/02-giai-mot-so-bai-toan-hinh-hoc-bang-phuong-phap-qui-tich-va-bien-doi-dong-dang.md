---
layout: thtt_article
title: "Giải một số bài toán hình học bằng phương pháp quĩ tích và biến đổi đồng dạng"
slug: "02-giai-mot-so-bai-toan-hinh-hoc-bang-phuong-phap-qui-tich-va-bien-doi-dong-dang"
section: "Tìm hiểu sâu thêm toán học phổ thông"
author: "Vũ Đình Hoàng"
issue: 112
month: "1–2"
year: 1980
magazine_pages: "4–8"
lang: vi
permalink: /thtt/112/02-giai-mot-so-bai-toan-hinh-hoc-bang-phuong-phap-qui-tich-va-bien-doi-dong-dang/
---

Sau đây sẽ trình bày một phương pháp giúp ta giải ngắn gọn các bài toán loại sau đây:

**Bài toán 1** *(đề thi tuyển học sinh thi Quốc tế 1974).* Cho tam giác $ABC$, dựng ra ngoài trên hai cạnh của tam giác đó hai tam giác vuông $ACE$ và $BCD$ sao cho $\widehat{ECA} = \widehat{DBC} = 30^\circ$, $\widehat{D} = \widehat{E} = 90^\circ$. $F$ là điểm trên $AB$ thỏa mãn: $AF = AB/4$. Tìm các góc của tam giác $DEF$.

**Bài toán 2** *(đề thi Quốc tế lần thứ 17 — 1975).* Cho tam giác $ABC$, dựng ra phía ngoài tam giác ấy các tam giác $BCP$, $CAQ$ và $ABR$ sao cho:

$$\widehat{PBC} = \widehat{CAQ} = 45^\circ, \qquad \widehat{BCP} = \widehat{QCA} = 30^\circ, \qquad \widehat{ABR} = \widehat{BAR} = 15^\circ.$$

Chứng minh rằng tam giác $QRP$ vuông cân.

Rõ ràng đây là hai bài toán mà thoạt đầu ta khó tìm ra hướng giải quyết. Thế nhưng chúng lại có cùng một đường lối giải khá đặc biệt là «dùng toán quĩ tích và biến đổi đồng dạng» để giải.

## Một số kiến thức cơ bản

**Định lí 1.** Tam giác $OAB$ giữ nguyên hình dạng và hướng sao cho $O$ cố định, thì: Nếu $A$ chạy trên một đường thẳng thì quĩ tích của $B$ cũng là một đường thẳng.

Lấy hai vị trí của tam giác $OA_1B_1 \sim OA_2B_2$ (hình 1) thỏa mãn điều kiện của định lí, dễ thấy rằng $OA_1A_2 \sim OB_1B_2$.

Vậy nếu lấy $OA_3B_3 \sim OA_1B_1$ thì sẽ có: $OA_iA_j \sim OB_iB_j$ ($\forall i \ne j$). Từ đó suy ra: nếu $A_j$ ($j = 1, 2, \dots$) thẳng hàng thì $B_j$ ($j = 1, 2, \dots$) cũng thẳng hàng.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/112/figures/fig-02-h1.svg' | relative_url }}" alt="Hình 1: Tam giác OA1B1 đồng dạng OA2B2 với O cố định">
  <figcaption>Hình 1</figcaption>
</figure>

*Chú ý:* Giả sử $A$ chạy trên đường thẳng $a$, $B$ chạy trên đường thẳng $b$. Kí hiệu $(x, y)$ là góc có hướng mà cạnh đầu là $x$, cạnh cuối là $y$, ta sẽ có:

$$(a, b) = (OA, OB).$$

Trong bài này kí hiệu $(x, y)$ là để phân biệt góc dương, âm, ví dụ $(x, y) = 45^\circ$ thì $(y, x) = -45^\circ$, mà không xét các giá trị suy rộng của một góc có hướng.

Theo phần chứng minh của định lí 1 ta dễ dàng suy ra:

**Định lí 2.** Tốc độ thẳng của $A$ và $B$ luôn tỉ lệ với nhau bằng tỉ số đồng dạng, tức là:

$$\frac{B_1 B_2}{A_1 A_2} = k \quad (\text{hằng số}).$$

**Định lý 3 (Bài toán tổng quát).** Cho tam giác $ABC$. Dựng các tam giác $ACB'$, $BCA'$ ra phía ngoài tam giác đó. $C'$ là điểm sao cho có điểm $M$ để tam giác $AC'M$ và $BC'M$ đồng dạng và cùng hướng theo thứ tự với các tam giác $AB'C$ và $BA'C$. Hãy tính các góc của tam giác $A'B'C'$ theo các góc của hai tam giác $ACB'$ và $BCA'$. Chứng tỏ các giá trị đó không phụ thuộc vào tam giác $ABC$.

Kí hiệu các góc của hai tam giác $ACB'$ và $BCA'$ như hình vẽ (h. 2).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/112/figures/fig-02-h2.svg' | relative_url }}" alt="Hình 2: Tam giác ABC với các tam giác ngoài ACB', BCA' và các điểm C', M">
  <figcaption>Hình 2</figcaption>
</figure>

Theo giả thiết về các cặp tam giác $ACB'$ và $AMC'$, $BCA'$ và $BMC'$ là đồng dạng và cùng hướng nên theo định lí 1 nếu cho $C$ chạy trên đường thẳng nối $M$ và $C$, khi $C \equiv M$ thì $A' \equiv B' \equiv C'$. Vậy theo chú ý ở định lí 1 sẽ được:

$$\left.\begin{aligned}
(C'A', CM) &= \gamma \\
(CM, C'B') &= \gamma'
\end{aligned}\right\} \Rightarrow (C'A', C'B') = \gamma + \gamma'. \tag{*}$$

Mặt khác theo định lí 2 và định lí hàm số sin:

$$\left.\begin{aligned}
\frac{C'A'}{CM} &= \frac{BA'}{BC} = \frac{\sin\beta}{\sin\alpha} \\
\frac{CM}{C'B'} &= \frac{AC}{AB'} = \frac{\sin\alpha'}{\sin\beta'}
\end{aligned}\right\} \Rightarrow \frac{C'A'}{C'B'} = \frac{\sin\beta \sin\alpha'}{\sin\alpha \sin\beta'}. \tag{**}$$

Kết hợp $(*)$ và $(**)$ sẽ cho phép ta tính được các góc của tam giác $A'B'C'$.

## Áp dụng

### Bài toán 1 (đã nói ở trên)

Dựng về phía ngoài tam giác $ABC$, tam giác $MAB$ sao cho: $\widehat{MAB} = 60^\circ$, $\widehat{MBA} = 30^\circ$ (h. 3).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/112/figures/fig-02-h3.svg' | relative_url }}" alt="Hình 3: Bài toán 1 với các tam giác vuông ACE, BCD và tam giác MAB">
  <figcaption>Hình 3</figcaption>
</figure>

Theo cách dựng thì:

$$AM = \frac{AB}{2} \Rightarrow AF = \frac{AM}{2} \Rightarrow MF \perp AB.$$

Như vậy ta có điểm $M$ thỏa mãn điều kiện định lí 3. Tức là có $M$ để các cặp tam giác vuông $CAE$ và $MAF$, $BCD$ và $BMF$ đồng dạng và cùng hướng. Hay nếu $C \equiv M$ thì $D \equiv E \equiv F$.

Vậy: $(FD, FE) = 60^\circ + 30^\circ = 90^\circ$ và

$$\frac{FD}{FE} = \frac{\sin 60^\circ \sin 90^\circ}{\sin 90^\circ \sin 30^\circ} = \sqrt{3} = \operatorname{tg} 60^\circ.$$

Như vậy tam giác $DEF$ là vuông và $\widehat{DEF} = 60^\circ$, $\widehat{EDF} = 30^\circ$.

### Bài toán $1'$

Cho tam giác $ABC$. Dựng ra ngoài trên hai cạnh của tam giác đó các tam giác vuông $ACE$ và $BCD$ sao cho $\widehat{ECA} = \beta$, $\widehat{DBC} = \alpha$, $\widehat{D} = \widehat{E} = 90^\circ$.

$F$ là điểm trên $AB$ thỏa mãn:

$$AF = AB\,\frac{\sin\alpha \sin\beta}{\cos(\beta - \alpha)}.$$

Hãy xác định hình dạng tam giác $DEF$.

Để giải bài toán ta cần tìm điểm $M$ thỏa mãn điều kiện định lí 3:

Dựng về phía ngoài tam giác $ABC$, tam giác $AMB$ sao cho: $\widehat{ABM} = \alpha$, $\widehat{BAM} = 90^\circ - \beta$. Kẻ $MN \perp AB \Rightarrow \widehat{AMN} = \beta$ (h. 4).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/112/figures/fig-02-h4.svg' | relative_url }}" alt="Hình 4: Bài toán 1' tổng quát với các góc α, β và F trùng N">
  <figcaption>Hình 4</figcaption>
</figure>

Một mặt có:

$$AN = MA \sin\beta. \tag{*}$$

Mặt khác: $\dfrac{AB}{\sin(\beta + 90^\circ - \alpha)} = \dfrac{MA}{\sin\alpha} \Rightarrow MA = AB\,\dfrac{\sin\alpha}{\cos(\beta - \alpha)}$.

Thay giá trị vừa tính được của $MA$ vào $(*)$ ta sẽ được:

$$AN = AF \Rightarrow F \equiv N.$$

Như vậy rõ ràng là nếu $C \equiv M$ thì $D \equiv E \equiv F$. Theo định lí 3 ta thu được:

$$(FD, FE) = 90^\circ + \alpha - \beta$$

và

$$\frac{FD}{FE} = \frac{\sin(90^\circ - \alpha)\sin 90^\circ}{\sin 90^\circ \sin\beta} = \frac{\cos\alpha}{\sin\beta}.$$

Nếu $\alpha = \beta = 30^\circ$ thì ta lại trở về bài toán 1.

Mặc dù kết quả đạt được đã «rộng» hơn, nhưng vẫn còn một yêu cầu khá «nặng» là $\widehat{D} = \widehat{E} = 90^\circ$. Có thể giảm nhẹ yêu cầu đó được không. Từ suy nghĩ đó ta đi đến bài toán sau:

### Bài toán $1''$

Cho tam giác $ABC$. Dựng ra ngoài trên hai cạnh của tam giác đó, hai tam giác $ACE$ và $BCD$ sao cho $\widehat{ECA} = \beta$, $\widehat{DBC} = \alpha$, $\widehat{CEA} + \widehat{CDB} = 180^\circ$. Xác định $F$ trên $AB$ để tính được các góc của tam giác $EFD$.

Ta cũng được kết quả tương tự tổng quát hơn: Kí hiệu $\widehat{CEA} = \gamma$, $\widehat{CDB} = \gamma'$. Tìm điểm $M$ thỏa mãn định lí 3 như sau:

Dựng ra phía ngoài tam giác $ABC$, tam giác $ABM$ sao cho $\widehat{ABM} = \alpha$, $\widehat{BAM} = 180^\circ - (\gamma + \beta)$ (h. 5).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/112/figures/fig-02-h5.svg' | relative_url }}" alt="Hình 5: Bài toán 1'' dựng tam giác ABM và điểm F trên AB">
  <figcaption>Hình 5</figcaption>
</figure>

Kẻ $MF$ sao cho $\widehat{AMF} = \beta$ cắt $AB$ ở $F$. Ta dễ dàng thấy $\widehat{MFA} = \gamma$ và $\widehat{MFB} = \gamma'$.

Xét các tam giác $AFM$, $ABM$, theo định lí hàm số sin ta được:

$$\frac{AF}{\sin\beta} = \frac{AM}{\sin\gamma} = \frac{AM}{\sin\alpha}\cdot\frac{\sin\alpha}{\sin\gamma} = \frac{AB}{\sin(\gamma - \alpha + \beta)}\cdot\frac{\sin\alpha}{\sin\gamma}$$

$$\Rightarrow AF = \frac{AB \sin\alpha \sin\beta}{\sin\gamma \sin(\gamma - \alpha + \beta)}.$$

### Bài toán 2 (đề thi quốc tế 1975)

Dựng tam giác $ABM$ đều ra phía ngoài tam giác $ABC$ (h. 6).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/112/figures/fig-02-h6.svg' | relative_url }}" alt="Hình 6: Bài toán 2 (IMO 1975) với các tam giác ngoài BCP, CAQ, ABR và tam giác đều ABM">
  <figcaption>Hình 6</figcaption>
</figure>

Rõ ràng là nếu $C \equiv M$ thì $P \equiv Q \equiv R$.

Vậy theo định lí 3:

$$(RP, RQ) = 45^\circ + 45^\circ = 90^\circ$$

$$\frac{RP}{RQ} = \frac{\sin 30^\circ \sin 105^\circ}{\sin 105^\circ \sin 30^\circ} = 1 \quad (\text{đ.p.c.m.}).$$

### Bài toán 3

Cho tam giác $ABC$. Dựng trên các cạnh $BC, CA, AB$ phía ngoài tam giác đó ba tam giác đều. Chứng minh ba tâm của ba tam giác đều tạo thành ba đỉnh của một tam giác đều.

Gọi $A', B', C'$ là các tâm của ba tam giác đều. Dễ thấy nếu $C \equiv M$ thì $A' \equiv B' \equiv C'$ (h. 7). Vậy điểm $M$ thỏa mãn điều kiện định lí 3. Ta có $(C'A', C'B') = 30^\circ + 30^\circ = 60^\circ$ và $\dfrac{C'A'}{C'B'} = \dfrac{\sin 30^\circ \sin 120^\circ}{\sin 120^\circ \sin 30^\circ} = 1$ (đ.p.c.m.).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/112/figures/fig-02-h7.svg' | relative_url }}" alt="Hình 7: Bài toán 3 (Định lý Napoleon) về tâm ba tam giác đều dựng ngoài">
  <figcaption>Hình 7</figcaption>
</figure>

*Nhận xét:* Vì vai trò của $A', B', C'$ như nhau nên nếu $(C'A', C'B') = 60^\circ$ thì hai góc còn lại của tam giác $A'B'C'$ cũng bằng $60^\circ$ mà không cần xét tỉ số $C'A'/C'B'$ nữa.

### Bài toán 4

Cho tam giác $ABC$. Dựng các tam giác đều $ACB'$ và $BCA'$ ra phía ngoài, tam giác cân $ABC'$ về phía trong, sao cho: $\widehat{C'AB} = \widehat{C'BA} = 30^\circ$. Chứng minh rằng tam giác $A'B'C'$ cân, đỉnh $C'$ và $\widehat{C'} = 120^\circ$.

Để tìm điểm $M$ thỏa mãn điều kiện định lí 3 ta dựng tam giác cân $ABM$ ra phía ngoài tam giác $ABC$, sao cho $\widehat{ABM} = \widehat{BAM} = 30^\circ$ (h. 8).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/112/figures/fig-02-h8.svg' | relative_url }}" alt="Hình 8: Bài toán 4 với hai tam giác đều ACB', BCA' và các tam giác cân ABC', ABM">
  <figcaption>Hình 8</figcaption>
</figure>

### Bài toán 5

$A', B'$ là tâm hai hình vuông dựng trên các cạnh $BC, CA$ phía ngoài tam giác $ABC$. $C'$ là điểm giữa $AB$. Chứng minh rằng tam giác $A'B'C'$ vuông cân đỉnh $C'$.

Ta dựng ra phía ngoài tam giác $ABC$, tam giác vuông cân $ABM$ sao cho: $\widehat{AMB} = 90^\circ$ *(nguyên bản in nhầm $\widehat{ABM} = 90^\circ$)* (h. 9). Rõ ràng nếu $C \equiv M$ thì $A' \equiv B' \equiv C'$, tức là $M$ thỏa mãn điều kiện định lý 3.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/112/figures/fig-02-h9.svg' | relative_url }}" alt="Hình 9: Bài toán 5 với hai hình vuông dựng ngoài trên BC, CA và trung điểm C' của AB">
  <figcaption>Hình 9</figcaption>
</figure>

Bây giờ chúng ta hãy giải thêm bài toán sau đây:

### Bài toán 6

Từ mỗi vị trí của $C$ của tam giác $ABC$, ta dựng trên hai cạnh $BC, CA$ các tam giác cân $BCA'$, $CAB'$ sao cho một về phía trong và một về phía ngoài tam giác $ABC$, và $\widehat{A'BC} = \widehat{A'CB} = 30^\circ$, $\widehat{ACB'} = \widehat{CAB'} = 30^\circ$. Chứng minh rằng đoạn thẳng $A'B'$ có độ dài không đổi và luôn song song với một đường thẳng cố định, khi $C$ chạy trên nửa mặt phẳng đối với đường thẳng $AB$.

Giả sử tam giác cân $BCA'$ phía ngoài, $CAB'$ phía trong tam giác $ABC$. Lấy điểm $M$ trên $AB$, dựng các tam giác cân $MBD'$ phía trong, $MAC'$ phía ngoài tam giác $ABC$ sao cho $\widehat{D'MB} = \widehat{D'BM} = 30^\circ$, $\widehat{MAC'} = \widehat{AMC'} = 30^\circ$ (h. 10).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/112/figures/fig-02-h10.svg' | relative_url }}" alt="Hình 10: Bài toán 6 chứng minh đoạn A'B' có độ dài không đổi và phương cố định">
  <figcaption>Hình 10</figcaption>
</figure>

Dễ dàng thấy khi $C \equiv M$ thì $A' \equiv D'$ và $B' \equiv C'$. Vậy theo chú ý ở định lí 1 ta được:

$$\left.\begin{aligned}
(A'D', CM) &= (BA', BC) = 30^\circ \\
(CM, B'C') &= (AC, AB') = -30^\circ
\end{aligned}\right\} \Rightarrow (A'D', CM) + (CM, B'C') = 0^\circ.$$

Hay là $(A'D', B'C') = 0^\circ$, nghĩa là $A'D' \parallel B'C'$ $(*)$.

Mặt khác theo định lí 2 ta lại được:

$$\left.\begin{aligned}
\frac{B'C'}{CM} &= \frac{AB'}{AC} \\
\frac{CM}{A'D'} &= \frac{BC}{BA'}
\end{aligned}\right\} \Rightarrow \frac{B'C'}{A'D'} = \frac{AB'}{AC}\cdot\frac{BC}{BA'} = 1$$

hay

$$B'C' = A'D'. \tag{**}$$

Từ $(*)$ và $(**)$ suy ra điều phải chứng minh.

Bằng phương pháp trên đây, chúng ta còn có thể giải nhiều bài toán khác.
