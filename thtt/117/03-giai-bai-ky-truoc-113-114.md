---
layout: thtt_article
title: "Giải bài kỳ trước (Bài 7/113, 9/113, 10/113 & Bài 1/114 – 3/114)"
slug: "03-giai-bai-ky-truoc-113-114"
section: "Giải bài kỳ trước"
issue: 117
month: "1–2"
year: 1981
magazine_pages: "7–13"
lang: vi
permalink: /thtt/117/03-giai-bai-ky-truoc-113-114/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/117/photos/giai-bai-ky-truoc.webp' | relative_url }}" alt="Minh họa tiêu đề chuyên mục Giải bài kỳ trước">
</figure>

## Bài 7/113

*Cho một đường tròn và một điểm $A$ cố định nằm trong đường tròn đó; hai điểm $B$ và $C$ nằm trên đường tròn đã cho sao cho $AB$ vuông góc $AC$. Gọi $B_1, C_1$ theo thứ tự nằm trên $AC$ và $AB$ sao cho*

$$\widehat{ABB_1} = \frac{\widehat{ABC}}{3}, \qquad \widehat{ACC_1} = \frac{\widehat{ACB}}{3}.$$

*Hai đoạn thẳng $BB_1$ và $CC_1$ giao nhau tại $A_1$. Hãy nghiên cứu những tính chất của các tam giác $A_1B_1C_1$ khi $B$ và $C$ chạy trên đường tròn đã cho.*

### Lời giải *(của Đinh Hương Thịnh — 11C1 Phú Nhuận, T.P. Hồ Chí Minh; Tôn Thất Dũng — 10CT Quốc học Huế; Nguyễn Ngọc Khánh — 9C Đoàn Kết, Hà Nội…)*

Gọi $I$ là tâm đường tròn nội tiếp tam giác $A_1BC$. Từ đó xét hai cặp tam giác bằng nhau $IA_1C, B_1A_1C$ và $IA_1B, C_1A_1B$ để rút ra hệ thức $A_1C_1 = A_1B_1$. Như vậy **tam giác $A_1B_1C_1$ luôn luôn cân**. Dễ thấy rằng góc $A_1$ của tam giác $A_1B_1C_1$ luôn bằng $120^\circ$, vậy **tam giác $A_1B_1C_1$ luôn đồng dạng với chính nó**.

**Nhận xét.** Thực ra điều kiện hai điểm $B$ và $C$ di chuyển trên đường tròn không có gì quan trọng; chỉ cần cho góc $xAy$ vuông, $B$ chạy trên $Ax$, $C$ chạy trên $Ay$,… thì kết quả vẫn như trên.

*T.T.T.*

---

## Bài 9/113

*Chứng minh rằng có thể dựng bằng thước và compa một tứ giác lồi cho biết bốn cạnh và góc xen giữa hai đường chéo.*

### Lời giải

Gọi độ dài bốn cạnh đã cho của tứ giác theo thứ tự là $AB = a, BC = b, CD = c, DA = d$. Bao giờ ta cũng có thể giả thiết $AB$ là cạnh lớn nhất; $\varphi$ là góc tạo bởi hai đường chéo $AC, BD$ và nhìn đoạn $AB$. Ta đặt $AC = x, BD = y$. Theo đề bài thì $a, b, c, d$ và $\varphi$ là đã cho. Nếu dựng được $x$ (hoặc $y$) thì dựng được hai tam giác $ACB$ và $ACD$ (hoặc $ABD$ và $CBD$) và do đó dựng được tứ giác $ABCD$.

Ta có hệ thức sau đây:

$$b^2 + d^2 - a^2 - c^2 = 2xy\cos\varphi. \tag{1}$$

Thật vậy, sau khi chọn hướng dương từ $B$ đến $D$ trên đường thẳng $(BD)$, ta có (gọi $I, K$ theo thứ tự là trung điểm của các đoạn $AC$ và $BD$, $A'$ và $C'$ là hình chiếu vuông góc của hai điểm $A$ và $C$ trên đường thẳng $(BD)$):

$$b^2 - c^2 = 2y\cdot KC', \tag{2}$$

$$d^2 - a^2 = 2y\cdot A'K. \tag{3}$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/117/figures/fig-03-b9.svg' | relative_url }}" alt="Tứ giác lồi ABCD với hai đường chéo AC, BD, trung điểm I, K và các hình chiếu vuông góc">
  <figcaption>Hình vẽ bài 9/113</figcaption>
</figure>

Cộng vế đối vế, ta được:

$$b^2 + d^2 - a^2 - c^2 = 2y\cdot A'C'. \tag{4}$$

Mặt khác, $A'C' = AC\cos\varphi = x\cos\varphi$; thay $A'C'$ bằng $x\cos\varphi$ vào (4), ta được (1). Vì $a, b, c, d, \varphi$ đã cho nên, với hệ thức (1), ta dựng được tích $xy$ (tức là dựng được hình vuông có diện tích bằng $xy$).

Ngoài hệ thức (1) ở trên, ta còn có hệ thức:

$$a^2 + b^2 + c^2 + d^2 = x^2 + y^2 + 4IK^2. \tag{5}$$

Thật vậy, ta có:

$$a^2 + b^2 = \frac{x^2}{2} + 2BI^2, \tag{6}$$

$$c^2 + d^2 = \frac{x^2}{2} + 2DI^2. \tag{7}$$

Cộng vế đối vế và chú ý rằng $BI^2 + DI^2 = y^2/2 + 2IK^2$, ta được (5).

Nhưng ta chưa biết $IK$. Gọi $L$ là giao của $AC$ và $BD$, ta có:

$$IK^2 = IL^2 + KL^2 - 2IL\cdot KL\cos\varphi. \tag{8}$$

Gọi $I'$ và $K'$ là hình chiếu vuông góc của $I, K$ theo thứ tự lên $BD$ và $AC$, ta có (sau khi chọn hướng dương từ $A$ đến $C$ trên đường thẳng $(AC)$):

$$IK' = IL + LK' = IL + LK\cos\varphi, \tag{9}$$

$$KI' = KL + LI' = KL + LI\cos\varphi. \tag{10}$$

Giải hệ (9) và (10), ta rút ra:

$$KL = \frac{KI' + IK'\cos\varphi}{\sin^2\varphi}, \tag{11}$$

$$IL = \frac{IK' + KI'\cos\varphi}{\sin^2\varphi}. \tag{12}$$

Vì $I'$ là trung điểm của $A'C'$ nên $KI' = \frac{1}{2}(KA' + KC')$. Nhưng theo (2) và (3), ta có:

$$KC' = \frac{b^2 - c^2}{2y}, \qquad KA' = \frac{a^2 - d^2}{2y}.$$

Vậy $KI' = \dfrac{a^2 + b^2 - c^2 - d^2}{4y}$. Tương tự như vậy, ta sẽ tính ra:

$$IK' = \frac{a^2 - b^2 - c^2 + d^2}{4x}.$$

Để tiện viết, ta sẽ đặt:

$$\alpha = a^2 + b^2 + c^2 + d^2, \qquad \beta = a^2 + b^2 - c^2 - d^2,$$

$$\gamma = a^2 - b^2 + c^2 - d^2, \qquad \delta = a^2 - b^2 - c^2 + d^2.$$

Đến đây, ta có thể dễ dàng tính ra $KI^2$ bằng cách viết lại (8) như sau:

$$\begin{aligned}
IK^2 &= (IL^2 - IL\cdot KL\cos\varphi) + (KL^2 - IL\cdot KL\cos\varphi) \\
&= IL(IL - KL\cos\varphi) + KL(KL - IL\cos\varphi) \\
&= IL\cdot IK' + KL\cdot KI' \\
&= \frac{1}{\sin^2\varphi}\,IK'(IK' + KI'\cos\varphi) + \frac{1}{\sin^2\varphi}\,KI'(KI' + IK'\cos\varphi) \\
&= \frac{1}{\sin^2\varphi}\left(IK'^2 + KI'^2 + 2IK'\cdot KI'\cos\varphi\right) \\
&= \frac{1}{16\sin^2\varphi}\left(\frac{\delta^2}{x^2} + \frac{\beta^2}{y^2} + \frac{2\beta\delta\cos\varphi}{xy}\right).
\end{aligned}$$

Thay vào trong (5), ta được:

$$\alpha = x^2 + y^2 + \frac{1}{4\sin^2\varphi}\left(\frac{\delta^2}{x^2} + \frac{\beta^2}{y^2} + \frac{2\beta\delta\cos\varphi}{xy}\right). \tag{13}$$

Mặt khác, theo (1) thì:

$$\gamma = -2xy\cos\varphi. \tag{14}$$

Hệ hai phương trình (13) và (14) xác định $x, y$ theo $a, b, c, d$ (thông qua $\alpha, \beta, \gamma, \delta$ và $\varphi$). Khử $y$ đi, ta được phương trình sau đây xác định $x$ theo $a, b, c, d$ và $\varphi$:

$$\left(1 + \frac{\beta^2\cos^2\varphi}{\gamma^2\sin^2\varphi}\right)x^4 - \left(\alpha + \frac{\beta\delta\cos^2\varphi}{\gamma\sin^2\varphi}\right)x^2 + \frac{\gamma^2}{4\cos^2\varphi} + \frac{\delta^2}{4\sin^2\varphi} = 0. \tag{15}$$

Đặt $x^2 = X$, ta có một phương trình bậc hai. Vậy ta có thể dựng được đoạn thẳng có độ dài $x$ bằng thước và compa vì $\alpha, \beta, \gamma, \delta$ đều có thể dựng được theo $a, b, c, d$ và khi $\varphi$ đã cho thì có thể xác định được $\sin\varphi$ và $\cos\varphi$ theo định nghĩa của các hàm số $\sin$ và $\cos$. Đó là điều phải chứng minh.

**Nhận xét.** Chỉ có 5 bạn giải đúng. Tuy nhiên những lời giải đó thường phức tạp, không đẹp. Đặc biệt, bạn *Nguyễn Ngọc Khánh*, học sinh lớp 9C trường cấp 3 Đoàn Kết Hà Nội, có lời giải gọn hơn cả vì đã biết quy về cách dựng góc của tứ giác cần tìm bằng thước và compa. Sau đây là lời giải của bạn Khánh.

### Lời giải của bạn Nguyễn Ngọc Khánh

Trước hết, nếu gọi $S$ là diện tích của tứ giác $ABCD$, $\varphi$ là góc giữa hai đường chéo $AC, BD$ và nhìn các đoạn $AB, CD$, ta có hệ thức sau đây:

$$S = \frac{\left|(b^2 + d^2 - a^2 - c^2)\operatorname{tg}\varphi\right|}{4}. \tag{16}$$

Thật vậy, ta hãy tìm hiểu ý nghĩa hình học của vế phải của hệ thức (1) đã tìm ra ở trên. Ta có thể viết lại vế đó như sau:

$$2xy\cos\varphi = 2AC\cdot BD\sin\varphi\operatorname{ctg}\varphi. \tag{17}$$

Mặt khác ta lại có:

$$2AC\cdot BD\sin\varphi = 4S, \tag{18}$$

vì

$$S = \frac{1}{2}(LA\cdot LB\sin\varphi + LB\cdot LC\sin\varphi + LC\cdot LD\sin\varphi + LD\cdot LA\sin\varphi) = \frac{1}{2}(AC\cdot BD\sin\varphi).$$

Từ (1), (17) và (18) ta suy ra ngay hệ thức (16) ở trên. Vì $a, b, c, d, \varphi$ là đã cho, nên với hệ thức (16) ta dựng được $S$ bằng thước và compa (tức là dựng được hình vuông có diện tích $S$).

Mặt khác, ta có:

$$S = \frac{1}{2}(ab\sin B + cd\sin D) \tag{19}$$

$$\implies 16S^2 = 4a^2b^2\sin^2 B + 4c^2d^2\sin^2 D + 8abcd\sin B\sin D. \tag{20}$$

Ta lại có $AC^2 = a^2 + b^2 - 2ab\cos B = c^2 + d^2 - 2cd\cos D$, từ đó suy ra:

$$a^2 + b^2 - c^2 - d^2 = 2(ab\cos B - cd\cos D)$$

$$\implies (a^2 + b^2 - c^2 - d^2)^2 = 4a^2b^2\cos^2 B + 4c^2d^2\cos^2 D - 8abcd\cos B\cos D. \tag{21}$$

Cộng vế đối vế (20) và (21), ta được:

$$16S^2 + (a^2 + b^2 - c^2 - d^2)^2 = 4(a^2b^2 + c^2d^2) - 8abcd\cos(B + D).$$

Nghĩa là, đặt $\theta = B + D$, ta có hệ thức sau đây:

$$\cos\theta = \frac{4(a^2b^2 + c^2d^2) - (a^2 + b^2 - c^2 - d^2)^2 - 16S^2}{8abcd}. \tag{22}$$

Các hệ thức (16) và (22) chứng tỏ rằng góc $\theta = B + D$ (với $0 < \theta < 180^\circ$) có thể dựng được bằng thước và compa.

Thay kết quả tìm được vào (19), ta có:

$$\begin{aligned}
2S &= ab\sin B + cd\sin(\theta - B) \\
&= (ab - cd\cos\theta)\sin B + cd\sin\theta\cos B \\
&= p\sin B + q\cos B = \sqrt{p^2 + q^2}\sin(B + u),
\end{aligned} \tag{23}$$

trong đó ta đã đặt $p = ab - cd\cos\theta$, $q = cd\sin\theta$, và góc $u$ được xác định từ:

$$\operatorname{tg} u = \frac{q}{p} = \frac{cd\sin\theta}{ab - cd\cos\theta}. \tag{24}$$

Các hệ thức (23) và (24) chứng tỏ rằng các góc $u$ và $B + u$ dựng được bằng thước và compa, từ đó suy ra $B$ dựng được. Vậy tứ giác $ABCD$ có thể dựng được bằng thước và compa, đó là đpcm.

*(Ngoài ra có một số bạn khác cũng có lời giải gần với lời giải của bạn Khánh nhưng trình bày còn phức tạp, chưa làm nổi bật ý chủ đạo của chứng minh).*

*N.Đ.P.*

---

## Bài 10/113

*Trong không gian cho ba đường thẳng đồng quy tại $P$ và đôi một vuông góc với nhau. Trên ba đường thẳng đó ta lấy ba cặp điểm $A, A'$; $B, B'$; $C, C'$ sao cho*

$$\overline{PA}\cdot\overline{PA'} = \overline{PB}\cdot\overline{PB'} = \overline{PC}\cdot\overline{PC'}.$$

*Chứng minh rằng:*
a) *$A, A', B, B', C, C'$ là các đỉnh của một khối tám mặt $K$ nội tiếp một mặt cầu.*
b) *Trung điểm các cạnh của $K$ và hình chiếu vuông góc của các điểm đó trên cạnh đối diện cùng nằm trên một mặt cầu.*
c) *Trọng tâm và trực tâm các mặt của $K$ cùng nằm trên một mặt cầu.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/117/figures/fig-03-b10-1.svg' | relative_url }}" alt="Mặt cầu tâm O với ba dây cung AA', BB', CC' đồng quy tại P và đôi một vuông góc">
  <figcaption>Hình 1</figcaption>
</figure>

### Lời giải

**a)** Bốn điểm $A, B, C, A'$ không đồng phẳng xác định một mặt cầu duy nhất $(S)$. Gọi $B'', C''$ theo thứ tự là giao điểm thứ hai của các đường thẳng $PB, PC$ với mặt cầu $(S)$. Vì bốn điểm $A, B, A', B''$ cùng nằm trên đường tròn giao tuyến của $(S)$ và mặt phẳng $(PAB)$, nên ta có: $\overline{PA}\cdot\overline{PA'} = \overline{PB}\cdot\overline{PB''}$. Đối chiếu với giả thiết, ta có: $\overline{PB}\cdot\overline{PB''} = \overline{PB}\cdot\overline{PB'}$, từ đó suy ra $B'' \equiv B'$. Chứng minh tương tự: $C'' \equiv C'$. Nói khác đi, 6 điểm $A, B, C, A', B', C'$ cùng nằm trên một mặt cầu. Đó là các đỉnh của một khối tám mặt $(K)$ nào đó nội tiếp mặt cầu $(S)$. Khối tám mặt $(K)$ sẽ là lồi nếu các cặp điểm $A, A'$; $B, B'$; $C, C'$ nằm khác phía nhau đối với điểm $P$; trong trường hợp ngược lại, $(K)$ là lõm.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/117/figures/fig-03-b10-2.svg' | relative_url }}" alt="Hình 2: Đường tròn thiết diện (PAB) với tứ giác nội tiếp ABA'B', trung điểm M của AB và hình chiếu M' trên A'B'">
  <figcaption>Hình 2</figcaption>
</figure>

**b)** Trước hết ta chứng minh rằng trung điểm mỗi cạnh của $(K)$, hình chiếu vuông góc của nó trên cạnh đối diện và $P$ là ba điểm thẳng hàng. Thật vậy, gọi $M$ là trung điểm của cạnh $AB$; $MP$ kéo dài cắt $A'B'$ ở $M'$. Từ tính chất nội tiếp của tứ giác $ABA'B'$ (nội tiếp đường tròn giao tuyến của $(S)$ và mặt phẳng $(PAB)$), ta suy ra ngay rằng $PM' \perp A'B'$ (hình 2). Nói khác đi, nếu $MM' \perp A'B'$ thì $MM'$ đi qua $P$ và hình chiếu của $M$ trên cạnh đối diện $A'B'$ trùng với hình chiếu của $P$ trên $A'B'$. Bài toán đưa về việc chứng minh rằng trung điểm mỗi cạnh của $(K)$ và hình chiếu của điểm $P$ trên cạnh đó cùng nằm trên một mặt cầu. Gọi $N$ là hình chiếu của $P$ trên $AB$: $PN \perp AB$. Mặt khác, $OM \perp AB$ (vì $AM = MB = MP$); ta có:

$$NP^2 + NO^2 = (MP^2 - MN^2) + (MN^2 + MO^2) = MP^2 + MO^2 = MA^2 + MO^2 = OA^2 = R^2,$$

trong đó $R$ là bán kính mặt cầu $(S)$. Từ đó suy ra:

$$2NI^2 + \frac{1}{2}OP^2 = 2MI^2 + \frac{1}{2}OP^2 = R^2,$$

trong đó $I$ là trung điểm của đoạn $OP$. Vậy ta có:

$$IN = IM = r = \frac{1}{2}\sqrt{2R^2 - d^2} = \text{không đổi} \quad (OP = d).$$

Điều đó chứng tỏ rằng trung điểm các cạnh của $(K)$ và hình chiếu của các điểm đó trên cạnh đối diện cùng nằm trên một mặt cầu $(S_1)$, tâm $I$ là trung điểm của $OP$, bán kính $r = \frac{1}{2}\sqrt{2R^2 - d^2}$. Mặt cầu này gọi là **mặt cầu 24 điểm**.

**c)** Trước hết ta chứng minh rằng trọng tâm mỗi mặt của $(K)$ và hình chiếu của nó trên mặt đối diện và $P$ là ba điểm thẳng hàng. Thật vậy, gọi $D$ và $E$ lần lượt là trung điểm của $BC$ và $AB$. Theo chứng minh trên thì $PD \perp B'C'$ và $PE \perp A'B'$. Vì $PA \perp (BPC)$ nên $PA \perp B'C'$, do đó $(PAD) \perp B'C'$ và $(PAD) \perp (A'B'C')$. Chứng minh tương tự, ta có $(PCE) \perp (A'B'C')$. Gọi $G$ là trọng tâm của mặt $ABC$, thế thì $(PG) = (PAD) \cap (PCE)$. Từ đó suy ra $(PAD) \cap (PCE) = (PG) \perp (A'B'C')$. Gọi $H'$ là giao điểm của $(PG)$ và $(A'B'C')$, dễ dàng chứng minh được rằng $H'$ là trực tâm của mặt $A'B'C'$.

Sau nữa ta chứng minh rằng trọng tâm các mặt của $(K)$ là các đỉnh của một hình hộp chữ nhật. Thật vậy, xét các mặt bên của hình chóp tứ giác $C.ABA'B'$, một trong hai hình chóp chung đáy $ABA'B'$ tạo thành khối tám mặt $K(ABCA'B'C')$. Theo tính chất của trọng tâm tam giác, dễ thấy rằng trọng tâm các mặt bên của hình chóp đỉnh $C$ này cùng nằm trên một mặt phẳng, song song với mặt phẳng đáy $(ABA'B')$ và cách nó một khoảng bằng $CP/3$, đồng thời có hình chiếu trên $(ABA'B')$ là các đỉnh của một hình chữ nhật, đồng dạng phối cảnh tâm $P$ tỉ số $k = 2/3$ với hình chữ nhật có đỉnh là trung điểm các cạnh của đáy $ABA'B'$ (xem hình 3). Vì khối tám mặt $(K)$ có thể xem là được tạo thành từ hai hình chóp tứ giác chung đáy úp vào nhau bằng hai phía khác nhau, từ đó suy ra điều phải chứng minh.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/117/figures/fig-03-b10-3.svg' | relative_url }}" alt="Hình 3: Hai hình chữ nhật đồng dạng phối cảnh tâm P tỉ số 2/3 trong mặt phẳng đáy ABA'B'">
  <figcaption>Hình 3</figcaption>
</figure>

Gọi $G$ và $G'$ lần lượt là trọng tâm của hai mặt đối diện — hai tam giác $ABC$ và $A'B'C'$ — của $(K)$ thì $GG'$ là một đường chéo của hình hộp chữ nhật nói đến ở trên. Dễ dàng tính ra rằng $GG'^2 = \frac{1}{9}(AA'^2 + BB'^2 + CC'^2)$ và tâm của hình hộp chữ nhật là điểm $Q$ nằm trên đoạn thẳng $PO$, xác định bởi $\overrightarrow{PQ} = \frac{1}{3}\overrightarrow{PO}$. Thật vậy, gọi $A'', B'', C''$ theo thứ tự là trung điểm các dây cung $AA', BB', CC'$; $O_a, O_b, O_c$ theo thứ tự là hình chiếu của tâm $O$ trên các mặt phẳng $(BCB'C'), (CAC'A')$ và $(ABA'B')$. Thế thì $PO$ là một đường chéo của hình hộp chữ nhật dựng trên ba cạnh $PA'', PB'', PC''$ (hình 4). Ta có:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/117/figures/fig-03-b10-4.svg' | relative_url }}" alt="Hình 4: Hình hộp chữ nhật dựng trên ba cạnh PA'', PB'', PC'' có đường chéo PO">
  <figcaption>Hình 4</figcaption>
</figure>

$$\overrightarrow{PG} = \frac{1}{3}(\overrightarrow{PA} + \overrightarrow{PB} + \overrightarrow{PC}), \qquad \overrightarrow{PG'} = \frac{1}{3}(\overrightarrow{PA'} + \overrightarrow{PB'} + \overrightarrow{PC'}).$$

Do đó:

$$\overrightarrow{GG'} = \overrightarrow{PG'} - \overrightarrow{PG} = \frac{1}{3}(\overrightarrow{AA'} + \overrightarrow{BB'} + \overrightarrow{CC'}).$$

Lại vì $AA', BB', CC'$ vuông góc đôi một tại $P$ nên ta có:

$$GG'^2 = \frac{1}{9}(AA'^2 + BB'^2 + CC'^2).$$

Gọi $Q$ là trung điểm của $GG'$ (tức $Q$ là tâm của hình hộp chữ nhật có các đỉnh tại trọng tâm các mặt của khối tám mặt $(K)$), ta có:

$$\overrightarrow{PQ} = \frac{1}{2}(\overrightarrow{PG} + \overrightarrow{PG'}) = \frac{1}{6}(\overrightarrow{PA} + \overrightarrow{PA'} + \overrightarrow{PB} + \overrightarrow{PB'} + \overrightarrow{PC} + \overrightarrow{PC'}) = \frac{1}{3}(\overrightarrow{PA''} + \overrightarrow{PB''} + \overrightarrow{PC''}) = \frac{1}{3}\overrightarrow{PO}.$$

Bây giờ ta tính giá trị của $AA'^2 + BB'^2 + CC'^2$ theo $R$ và $d = OP$. Ta có:

$$AA'^2 + BB'^2 + CC'^2 = 4(A''A^2 + B''B^2 + C''C^2).$$

Nhưng:

$$A''A^2 = OA^2 - OA''^2, \quad B''B^2 = OB^2 - OB''^2, \quad C''C^2 = OC^2 - OC''^2,$$

$$OA''^2 = OP^2 - PA''^2, \quad OB''^2 = OP^2 - PB''^2, \quad OC''^2 = OP^2 - PC''^2,$$

$$PA''^2 + PB''^2 + PC''^2 = OP^2 = d^2.$$

Do đó, ta được:

$$AA'^2 + BB'^2 + CC'^2 = 4\left[3R^2 - (3d^2 - d^2)\right] = 4(3R^2 - 2d^2).$$

Từ đó suy ra:

$$GG' = \frac{1}{3}\sqrt{AA'^2 + BB'^2 + CC'^2} = \frac{2}{3}\sqrt{3R^2 - 2d^2}.$$

Cuối cùng suy ra rằng trọng tâm và trực tâm các mặt của $(K)$ cùng nằm trên một mặt cầu $(S_2)$, tâm $Q$, bán kính $\rho = \frac{1}{2}GG'$:

$$\rho = \frac{1}{3}\sqrt{3R^2 - 2d^2}.$$

Mặt cầu này gọi là **mặt cầu 16 điểm**.

**Nhận xét.** Hầu hết các bạn đều giải đúng, tuy nhiên nhìn chung lời giải của nhiều bạn khá dài và trình bày không sáng sủa. Phần lớn chưa xác định cụ thể tâm và bán kính của hai mặt cầu $(S_1)$ và $(S_2)$, nhất là tâm và bán kính của mặt cầu 16 điểm $(S_2)$. Bài toán đòi hỏi vận dụng tổng hợp các kiến thức cơ bản về hình học phẳng và không gian (kể cả phương pháp vectơ). Có thể giải bài toán này thuần túy bằng cách sử dụng các phép toán về vectơ (các phép toán tuyến tính và tích vô hướng của các vectơ). Các bạn có thể thấy rằng bài toán này được suy ra từ bài toán nào trong hình học phẳng bằng suy luận tương tự, xin để các bạn tự tìm lấy. Tuy nhiên, kết quả đạt được trong không gian phong phú hơn vì tìm ra hai loại mặt cầu (mặt cầu 24 điểm và mặt cầu 16 điểm), trong lúc ở hình học phẳng chỉ có đường tròn tám điểm. Ngoài ra, các bạn có thể nhận thấy rằng hai loại mặt cầu này gắn với một khối bát diện (có ba đường chéo đồng quy và vuông góc đôi một) nội tiếp một mặt cầu tương tự với hai mặt cầu Ơle gắn với một khối tứ diện trực tâm (tứ diện có các cạnh đối diện vuông góc). Điều đó thể hiện sự phong phú của suy luận bằng tương tự mà các kết quả nêu trong đề toán các bạn có thể tự mình phát hiện ra được. Mong rằng trong học tập môn toán, các bạn nên đào sâu suy nghĩ theo hướng đó.

*NGUYỄN ĐĂNG PHẤT*

---

## Bài 1/114

*Cho dãy số tự nhiên $(a_1, a_2, \dots, a_k)$ với $a_1 \le a_2 \le \dots \le a_k$ và tổng các $a_i$ bằng tích các $a_i$ ($i = 1, 2, \dots, k$). Giả sử $k \ge 2$, chứng minh rằng tổng và tích các $a_i$ này luôn luôn bé hơn hoặc bằng $2k$. Tìm các $a_i$ ($i = 1, 2, \dots, k$) trong trường hợp tổng và tích các $a_i$ bằng $2k$.*

### Lời giải 1 *(của Nguyễn Thanh Nhã — lớp 12C7, Lê Hồng Phong, Thành phố Hồ Chí Minh)*

Đặt $a_i = 1 + b_i$. Ta cần chứng minh $S = \sum_{i=1}^k b_i \le k$.

Theo đầu bài ta có

$$\sum_{i=1}^k a_i = \sum_{i=1}^k (1 + b_i) = \prod_{i=1}^k a_i = \prod_{i=1}^k (1 + b_i)$$

hay

$$k + \sum_{i=1}^k b_i = 1 + \sum_{i=1}^k b_i + (b_1b_2 + \dots + b_{k-1}b_k) + \dots + b_1b_2\cdots b_k$$

hay

$$k - 1 = (b_1b_2 + \dots + b_{k-1}b_k) + \dots + b_1b_2\cdots b_k. \tag{1}$$

Vì $a_1 \le a_2 \le \dots \le a_k$ nên cũng có $b_1 \le b_2 \le \dots \le b_k$. Vậy ta thấy muốn cho vế phải của (1) khác không thì ít nhất ta phải có

$$b_{k-1},\, b_k \ge 1. \tag{2}$$

Từ (1) ta có $k - 1 \ge b_{k-1}b_k \Rightarrow b_k \le k - 1$. (3)

Từ (1) ta cũng có:

$$k - 1 \ge (b_1b_k + \dots + b_{k-1}b_k) = b_k(b_1 + \dots + b_{k-1}) = b_k(S - b_k)$$

hay

$$k - 1 \ge b_k(S - b_k). \tag{4}$$

Giả sử $S > k$, từ (4) ta có

$$k - 1 > b_k(k - b_k). \tag{5}$$

$$(5) \iff b_k^2 - kb_k + k - 1 > 0 \iff (b_k - 1)(b_k - (k - 1)) > 0,$$

điều này dẫn đến $b_k < 1$ hay $b_k > k - 1$. Mâu thuẫn với (2) và (3). Vậy $S \le k$.

Trong trường hợp tổng và tích các $a_i$ bằng $2k$, tức là $S = k$ thì từ (4) ta có:

$$k - 1 \ge b_k(k - b_k).$$

Nhưng vì (5) dẫn đến mâu thuẫn cho nên ta chỉ có

$$k - 1 = b_k(k - b_k). \tag{6}$$

Từ đó suy ra $b_k = 1$ hoặc $b_k = k - 1$ tức $a_k = 2$ hoặc $a_k = k$.

Từ (6) ta có:

$$k - 1 = b_k(S - b_k) = b_k(b_1 + \dots + b_{k-1}). \tag{7}$$

Do (7) và (1) ta suy ra $b_i = 0$ với $i = 1, 2, \dots, k - 2$ tức là $a_i = 1$ với $i = 1, 2, \dots, k - 2$.

Với $a_k = 2$ để có tổng các $a_i$ bằng tích các $a_i$ ta phải có $a_{k-1} = 2$ và $k = 2$.

Với $a_k = k$ ta phải có $a_{k-1} = 2$ còn $k$ là số tự nhiên tùy ý $\ge 2$.

Vậy tóm lại ta tìm được:

$$\begin{cases} a_i = 1 & \text{với } i = 1, 2, \dots, k - 2 \\ a_{k-1} = 2 \\ a_k = k. \end{cases}$$

*Ghi chú:* Bạn *Nguyễn Quang Trung* (lớp 10T Ngô Sĩ Liên, Hà Bắc) cũng đặt $a_i = 1 + b_i$, trong chứng minh bạn Trung đã chứng minh và sử dụng bất đẳng thức $\prod_{i=1}^k (1 + b_i) \ge 1 + 2\sum b_i$ với $k \ge 3$.

### Lời giải 2 *(của Phạm Văn Thạch — lớp 11CT, trường Quốc học Huế)*

Vì $a_i$ ($i = 1, 2, \dots, k$) là những số tự nhiên thỏa mãn $a_1 \le a_2 \le \dots \le a_k$ và tổng các $a_i$ bằng tích các $a_i$ nên nếu $a_{k-1} = 1$ sẽ dẫn đến $a_k = k - 1 + a_k \Rightarrow k = 1$, trái với giả thiết của đầu bài $k \ge 2$. Vậy ta phải có:

$$2 \le a_{k-1} \le a_k. \tag{1}$$

Từ đó suy ra $(a_{k-1} - 2)(a_k - 2) \ge 0$ hay

$$2a_{k-1} + 2a_k \le a_{k-1}a_k + 4. \tag{2}$$

Với $k = 2$ thì (2) cho ta điều cần chứng minh.

Với $k \ge 3$, từ (1) ta cũng có $\prod_{i=n}^k a_i - 2 > 0$ với $n$ là số tự nhiên bất kỳ $2 \le n \le k - 1$. Như vậy

$$\left(\prod_{i=n}^k a_i - 2\right)(a_{n-1} - 1) \ge 0$$

hay

$$\prod_{i=n-1}^k a_i + 2 \ge \prod_{i=n}^k a_i + 2a_{n-1}. \tag{3}$$

Viết các bất đẳng thức (3) với $n$ từ $2$ đến $k - 1$ ta được:

$$\begin{aligned}
a_1 a_2 \cdots a_k + 2 &\ge a_2 \cdots a_k + 2a_1 \\
a_2 \cdots a_k + 2 &\ge a_3 \cdots a_k + 2a_2 \\
&\;\;\vdots \\
a_{k-2} a_{k-1} a_k + 2 &\ge a_{k-1} a_k + 2a_{k-2}
\end{aligned}$$

kết hợp với (2): $a_{k-1} a_k + 4 \ge 2a_{k-1} + 2a_k$.

Cộng $k - 1$ bất đẳng thức trên vế với vế ta được

$$2k + a_1 a_2 \cdots a_k \ge 2(a_1 + a_2 + \dots + a_k)$$

hay

$$2k \ge \prod_{i=1}^k a_i = \sum_{i=1}^k a_i. \tag{4}$$

Bây giờ nếu ta có dấu bằng trong (4) thì ta phải có dấu bằng trong (3) với mọi $2 \le n \le k - 1$ và dấu bằng trong (2).

Do đó dấu bằng trong (3) suy ra $a_{n-1} = 1$ với mọi $2 \le n \le k - 1$.

Do đó dấu bằng trong (2) suy ra $a_{k-1} = 2$ và từ $\sum_{i=1}^k a_i = 2k$ suy ra $a_k = k$.

*Ghi chú:* Bạn *Lý Anh Tú* (lớp 11CT, trường Quốc học Huế) cũng giải theo cách này nhưng trong chứng minh có nhiều chỗ diễn giải quá vắn tắt.

---

## Bài 2/114

*Cho các số nguyên $(0, 1, \dots, n)$. Hãy tìm một hoán vị của các số nguyên này không chứa cấp số cộng gồm ba số hạng.*

### Lời giải *(của Cam Minh Trí — lớp 11C8, Lê Hồng Phong, Thành phố Hồ Chí Minh)*

Trước hết ta có nhận xét rằng nếu ba số $a, b, c$ thỏa điều kiện ($a > b$ và $b < c$) hoặc ($a < b$ và $b > c$) thì 3 số $a, b, c$ theo thứ tự đó không lập thành một cấp số cộng.

Trở lại bài toán đã cho, ta xét 2 trường hợp có thể xảy ra: $n = 2k - 1$ và $n = 2k$ (với $k$ là số tự nhiên).

**1) $n = 2k - 1$.** Để tiện lợi ta ký hiệu

$$a_i = i \quad (i = 0, 1, \dots, k - 1), \qquad b_i = a_i + k.$$

Với ký hiệu này thì rõ ràng $b_i > a_j$ với mọi $i, j = 0, 1, \dots, k - 1$.

Vậy nếu ta chọn một hoán vị của dãy $(0, 1, \dots, n)$ là:

$$(a_0, b_0, a_1, b_1, \dots, a_{k-1}, b_{k-1})$$

tức là

$$(0, k, 1, k + 1, \dots, k - 1, 2k - 1)$$

thì theo nhận xét trên ta thấy rằng dãy trên không chứa cấp số cộng gồm 3 số hạng *(chú ý: nếu xét các số hạng không nhất thiết liên tiếp thì đây là bài toán tổng quát hơn; ở đây đề xét ba số hạng liên tiếp)*. Vậy đó chính là lời giải cần tìm.

**2) $n = 2k$.** Ta đặt số hạng $2k$ vào đầu dãy trên thì rõ ràng đó cũng là lời giải cần tìm.

*Ghi chú:* Bạn *Tôn Thất Dũng* (lớp 10CT, trường Quốc học Huế) sử dụng tính chất chẵn lẻ đưa ra các hoán vị tổng quát cho 4 trường hợp $n = 4k - 1$, $4k$, $4k + 1$, $4k + 2$.

*NGÔ ĐẠT TỨ*

---

## Bài 3/114

*Giả sử $(a_1, a_2, \dots, a_n)$ và $(b_1, b_2, \dots, b_n)$ là hai hoán vị của dãy $1, 1/2, \dots, 1/n$, thỏa mãn điều kiện:*

$$a_1 + b_1 \ge a_2 + b_2 \ge \dots \ge a_n + b_n. \tag{*}$$

*Chứng minh rằng với mỗi $k = 1, 2, \dots, n$, ta có bất đẳng thức thực sự $a_k + b_k < 4/k$.*

*Hơn nữa, hãy chứng tỏ rằng không thể cải tiến được kết quả này, theo nghĩa: với $c > 0$ cho trước tùy ý, tồn tại một số tự nhiên $n$ và hai hoán vị $(a_1, a_2, \dots, a_n)$, $(b_1, b_2, \dots, b_n)$ của dãy $(1, 1/2, \dots, 1/n)$, thỏa mãn điều kiện (*), nhưng đồng thời có một số tự nhiên $k$ sao cho*

$$a_k + b_k > \frac{4 - c}{k}.$$

*(Do sự sơ suất của tác giả bài toán, mệnh đề cuối của bài toán đã được đăng dưới dạng yếu hơn, vì vậy ở đây xin sửa lại cho đúng tinh thần bài toán — T.S.).*

### Lời giải

Ta hãy cố định một số $k$, và chia các cặp

$$(a_1, b_1),\, (a_2, b_2),\, \dots,\, (a_k, b_k)$$

ra 3 loại:

- Loại 1 gồm các cặp với $a_i > b_i$, giả sử có $r$ cặp,
- Loại 2 gồm các cặp với $a_i = b_i$, giả sử có $s$ cặp,
- Loại 3 gồm các cặp với $a_i < b_i$, giả sử có $t$ cặp.

Như vậy $r + s + t = k$. Do $k$ cố định, nên kết quả cần chứng minh không thay đổi nếu ta trao đổi vai trò các hoán vị $(a_1, a_2, \dots, a_n)$ và $(b_1, b_2, \dots, b_n)$, do đó có thể coi rằng $r \ge t$.

Ta hãy xét hai trường hợp tùy theo $s > 0$ hay $s = 0$.

**Trường hợp 1: $s > 0$.** Khi đó ta có $r + s$ cặp loại 1 và 2:

$$(a_{i_1}, b_{i_1}),\, (a_{i_2}, b_{i_2}),\, \dots,\, (a_{i_{r+s}}, b_{i_{r+s}}). \tag{1}$$

Các số $a_{i_j}$ ($1 \le j \le r + s$) lấy $r + s$ giá trị khác nhau trong tập hợp $\{1, 1/2, \dots, 1/n\}$, vì vậy

$$a^* = \min\left(a_{i_j} : 1 \le j \le r + s\right) \le \frac{1}{r + s}.$$

Gọi $(a^*, b^*)$ là cặp ứng với $a^*$. Vì $(a^*, b^*)$ là một trong các cặp (1), nên theo giả thiết ta có:

$$a_k + b_k \le a^* + b^* \le 2a^* \le \frac{2}{r + s} = \frac{4}{2r + 2s} < \frac{4}{r + s + t} = \frac{4}{k},$$

do $r \ge t$ và $s > 0$.

**Trường hợp 2: $s = 0$.** Khi đó ta xét $r$ cặp loại 1:

$$(a_{i_1}, b_{i_1}),\, (a_{i_2}, b_{i_2}),\, \dots,\, (a_{i_r}, b_{i_r}).$$

Cũng như trên, gọi $a^* = \min(a_{i_j} : 1 \le j \le r)$, trong trường hợp này ta có $a^* \le 1/r$ và $b^* < a^*$, do $(a^*, b^*)$ là một cặp loại 1. Vì vậy

$$a_k + b_k \le a^* + b^* < 2a^* \le \frac{2}{r} = \frac{4}{2r} \le \frac{4}{r + t} = \frac{4}{k},$$

do giả thiết $r \ge t$.

Thành thử trong cả hai trường hợp, ta đều có $a_k + b_k < 4/k$.

Mặt khác với $n = 2m$, ta hãy xem hai hoán vị sau đây của dãy $(1, 1/2, \dots, 1/2m)$:

$$\begin{aligned}
a_1 &= 1,\; a_2 = \frac{1}{2m},\; a_3 = \frac{1}{2},\; a_4 = \frac{1}{2m - 1},\; \dots,\; a_{2m-1} = \frac{1}{m},\; a_{2m} = \frac{1}{m + 1}, \\
b_1 &= a_2,\; b_2 = a_1,\; b_3 = a_4,\; b_4 = a_3,\; \dots,\; b_{2m-1} = a_{2m},\; b_{2m} = a_{2m-1}.
\end{aligned}$$

Có thể thử lại rằng hai hoán vị này thỏa mãn điều kiện của bài toán, và để ý rằng

$$a_{2m} + b_{2m} = \frac{1}{m + 1} + \frac{1}{m} = \frac{2m + 1}{m(m + 1)}.$$

Vì vậy với $c > 0$, ta có

$$\frac{4 - c}{2m} - (a_{2m} + b_{2m}) = \frac{2 - (m + 1)c}{2m(m + 1)} < 0$$

nếu chọn $m$ đủ lớn.

**Nhận xét.** Nhiều bạn đã giải bài toán bằng phép phản chứng. Sai lầm của nhiều bạn là không phân biệt chặt chẽ dấu $\le$ với dấu $<$.

*PHAN ĐỨC CHÍNH*
