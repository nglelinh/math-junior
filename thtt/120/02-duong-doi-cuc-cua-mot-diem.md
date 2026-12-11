---
layout: thtt_article
title: "Đường đối cực của một điểm đối với hai đường thẳng đồng qui, đối với đường tròn"
slug: "02-duong-doi-cuc-cua-mot-diem"
section: "Tìm hiểu sâu thêm toán học phổ thông"
author: "Phạm Văn Hoàn"
issue: 120
month: "7–8"
year: 1981
magazine_pages: "3–7"
lang: vi
permalink: /thtt/120/02-duong-doi-cuc-cua-mot-diem/
---

Trong tài liệu hình học lớp 8 phổ thông chuyên toán cũng như trong báo *«Toán học và tuổi trẻ»* số 30 ra tháng 3 năm 1967 có hai bài toán dẫn đến khái niệm đường đối cực của một điểm đối với hai đường thẳng đồng qui, đối với đường tròn. Ta hãy trở lại các bài toán đó, đi sâu thêm vào một số vấn đề và một số bài toán có liên quan.

## 1. Bài toán 1

*(Trong tài liệu hình học lớp 8 phổ thông chuyên toán).*

*Cho một điểm $P$ và hai đường thẳng $a, b$ cắt nhau ở $O$. Qua $P$ vẽ một cát tuyến cắt $a$ và $b$ ở $A$ và $B$. Trên cát tuyến đó lấy điểm $Q$ sao cho $(ABPQ)$ là hàng điểm điều hòa. Tìm quĩ tích điểm $Q$ khi cát tuyến quay chung quanh $P$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/120/figures/fig-02-h1.svg' | relative_url }}" alt="Hình 1 — Đường đối cực của điểm P đối với hai đường thẳng a, b cắt nhau tại O">
  <figcaption>Hình 1</figcaption>
</figure>

**Lời giải.**

*Thuận:* Vẽ một cát tuyến bất kỳ $PAB$. Trên cát tuyến đó lấy điểm $Q$ sao cho $(ABPQ)$ là hàng điểm điều hòa. Như vậy $(O.ABPQ)$ là chùm điều hòa. Chùm đó có 3 tia $Oa, Ob, OP$ cố định, vậy tia điều hòa thứ tư của chùm đó cũng cố định. Ta thấy $Q$ nằm trên một đường thẳng cố định liên hợp với $OP$ đối với $Oa$ và $Ob$.

*Đảo:* Lấy một điểm $Q'$ bất kỳ trên đường đó. $PQ'$ cắt $a$ và $b$ ở $A'$ và $B'$. Ta thấy $(A'B'PQ')$ là một hàng điểm điều hòa vì $A', B', P, Q'$ là giao điểm của một cát tuyến với các tia của một chùm điều hòa.

Vậy quĩ tích của $Q$ là đường thẳng liên hợp với $OP$ đối với $a$ và $b$. Đường thẳng đó được gọi là **đường đối cực của điểm $P$ đối với hai đường thẳng $Oa, Ob$**.

## 2. Bài toán 2

*(Bài 166/66 trong THvTT số 30 tháng 3-1967 sửa lại đôi chút).*

*Cho một điểm $P$ cố định và một đường tròn $(O)$ cố định tâm $O$. Tìm quĩ tích những điểm $Q$ sao cho đường tròn đường kính $PQ$ trực giao với đường tròn $(O)$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/120/figures/fig-02-h2.svg' | relative_url }}" alt="Hình 2 — Đường đối cực p của điểm P đối với đường tròn (O)">
  <figcaption>Hình 2</figcaption>
</figure>

**Lời giải.**

*Thuận:* Giả sử $Q$ là một điểm sao cho đường tròn đường kính $PQ$ trực giao với đường tròn $(O)$. Đường thẳng $PO$ cắt đường tròn $(PQ)$ ở $H$ và đường tròn $(O)$ ở $A$ và $B$. Vì hai đường tròn $(PQ)$ và $(O)$ trực giao nên $(ABPH)$ là một hàng điểm điều hòa, từ đó suy ra:

$$\overline{OA}^2 = \overline{OB}^2 = \overline{OH} \cdot \overline{OP}.$$

Vì $H$ nằm trên đường tròn đường kính $PQ$ nên $\widehat{PHQ} = 90^\circ$.

Ta thấy điểm $Q$ nằm trên một đường thẳng cố định là đường thẳng $p$ vuông góc với đường thẳng $PO$ tại điểm $H$ sao cho $\overline{OH} = \overline{OA}^2 / \overline{OP}$.

*Đảo:* Lấy một điểm $Q'$ bất kỳ trên đường $p$. Ta thấy đường tròn đường kính $PQ'$ đi qua $H$, vì $\widehat{PHQ'} = 90^\circ$. Ta có $\overline{OA}^2 = \overline{OB}^2 = \overline{OH} \cdot \overline{OP}$. Vì vậy $(ABPH)$ là một hàng điểm điều hòa, từ đó suy ra đường tròn $(O)$ đường kính $AB$ trực giao với đường tròn đường kính $PQ'$.

Vậy quĩ tích của $Q$ là đường thẳng $p$ vuông góc với $PO$ tại điểm $H$ sao cho $\overline{OP} \cdot \overline{OH} = R^2$, $R$ là bán kính của đường tròn $(O)$. Đường thẳng đó gọi là **đường đối cực của điểm $P$ đối với đường tròn $(O)$**.

*Chú ý.* Nếu đường thẳng nối $P$ với một điểm $Q$ nào đó của $p$ mà cắt đường tròn $(O)$ tại hai điểm $C, D$ thì $(CDPQ)$ là một hàng điểm điều hòa.

## 3. Tính chất đối ngẫu của đường đối cực

Một tính chất lý thú của đường đối cực là: *«Nếu đường đối cực của điểm $P$ mà đi qua điểm $Q$ thì đường đối cực của điểm $Q$ đi qua điểm $P$».*

**a)** Tính chất đó là hiển nhiên trong trường hợp đường đối cực của một điểm đối với hai đường thẳng đồng qui (xem hình 1).

**b)** Giả sử $p, q$ là đường đối cực của $P, Q$ đối với đường tròn $(O)$ và $Q$ nằm trên $p$. Ta có:

$$\overline{OQ} \cdot \overline{OI} = R^2, \qquad \overline{OP} \cdot \overline{OH} = R^2.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/120/figures/fig-02-h3.svg' | relative_url }}" alt="Hình 3 — Tính chất tương hỗ giữa hai đường đối cực p và q">
  <figcaption>Hình 3</figcaption>
</figure>

Ta thấy $q$ phải đi qua $P$, vì giả sử $q$ cắt đường thẳng $OH$ ở $P'$ thì do $I, Q, H, P'$ cùng nằm trên một đường tròn ($\widehat{P'IQ} + \widehat{P'HQ} = 180^\circ$) ta suy ra:

$$\overline{OQ} \cdot \overline{OI} = \overline{OH} \cdot \overline{OP'} = R^2,$$

từ đó $P'$ phải trùng với $P$.

## 4. Cách vẽ đường đối cực chỉ bằng thước kẻ

Bài toán sau đây sẽ cho phép suy ra cách vẽ đường đối cực của một điểm chỉ bằng thước kẻ.

### a) Đường đối cực đối với hai đường thẳng đồng qui

Ta hãy giải bài toán liên quan đến đường đối cực của một điểm đối với hai đường thẳng đồng qui.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/120/figures/fig-02-h4.svg' | relative_url }}" alt="Hình 4 — Dựng đường đối cực OE của điểm P đối với hai đường thẳng a, b">
  <figcaption>Hình 4</figcaption>
</figure>

*Vẽ hai cát tuyến bất kỳ $PAB, PCD$. $AD$ và $BC$ cắt nhau ở $E$. Chứng minh rằng $OE$ là đường đối cực của điểm $P$ đối với $a, b$.*

**Lời giải.** Giả sử $OE$ cắt $PAB$ ở $Q$. Ta hãy chứng minh rằng $(ABPQ)$ là hàng điểm điều hòa.

Áp dụng định lý Mê-nê-la-út và định lý Xê-va vào tam giác $ABO$, ta có lần lượt:

$$\frac{\overline{PA}}{\overline{PB}} \cdot \frac{\overline{DB}}{\overline{DO}} \cdot \frac{\overline{CO}}{\overline{CA}} = 1 \quad \text{và} \quad \frac{\overline{QA}}{\overline{QB}} \cdot \frac{\overline{DB}}{\overline{DO}} \cdot \frac{\overline{CO}}{\overline{CA}} = -1,$$

từ đó suy ra

$$\frac{\overline{PA}}{\overline{PB}} = -\frac{\overline{QA}}{\overline{QB}}.$$

*Chú ý:* Giả sử phải vẽ đường đối cực của điểm $E$ đối với $a, b$ (hình 4). Trong trường hợp này ta vẽ hai cát tuyến $AED, CEB$ bất kỳ rồi lấy giao điểm $P$ của hai đường thẳng $CD$ và $AB$. $OP$ sẽ là đường phải tìm.

### b) Cách vẽ đường đối cực của một điểm đối với đường tròn

Cách vẽ đường đối cực của một điểm (ở trong hay ở ngoài một đường tròn đã cho) đối với đường tròn đó cũng tương tự (xem hình 5).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/120/figures/fig-02-h5.svg' | relative_url }}" alt="Hình 5 — Dựng đường đối cực của điểm P và điểm Q đối với đường tròn (O) bằng thước kẻ">
  <figcaption>Hình 5</figcaption>
</figure>

Vẽ hai cát tuyến $PAB, PCD$ bất kỳ. Các đường thẳng $AD, BC$ cắt nhau ở $Q$; $AC, BD$ cắt nhau ở $E$.

Dễ dàng thấy rằng đường đối cực của $P$ đối với đường tròn $(O)$ là đường thẳng $p$ đi qua $E$ và $Q$, và đường đối cực của $Q$ đối với đường tròn $(O)$ là đường thẳng $q$ đi qua $P$ và $E$.

*Chú ý:*

- Nếu $P$ ở ngoài đường tròn $(O)$ và nếu vẽ hai tiếp tuyến $PA, PB$ với đường tròn thì dễ dàng thấy rằng đường thẳng $AB$ là đường đối cực của điểm $P$ đối với đường tròn $(O)$.
- Nếu $Q$ ở trong đường tròn $(O)$ và nếu vẽ cát tuyến $AQB$, rồi vẽ các tiếp tuyến ở $A, B$ với đường tròn cắt nhau tại $P$ thì dễ dàng thấy rằng đường thẳng $PI$ vuông góc với đường thẳng $OQ$ là đường đối cực của điểm $Q$ đối với đường tròn $(O)$ (hình 6).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/120/figures/fig-02-h6.svg' | relative_url }}" alt="Hình 6 — Tiếp tuyến PA, PB và đường đối cực PI của điểm Q nằm trong đường tròn">
  <figcaption>Hình 6</figcaption>
</figure>

---

## Các bài toán vận dụng

Các bạn có thể vận dụng các điều hiểu biết nêu trên về đường đối cực để giải các bài toán sau đây (các bài toán này các bạn cũng có thể chỉ dùng các kiến thức được học ở lớp 8 chuyên toán để giải).

**Bài 1.** Trên các cạnh $AC$ và $AB$ của tam giác $ABC$ lấy hai điểm bất kỳ $D$ và $E$, gọi $O$ là giao điểm của các đường thẳng $BD$ và $CE$. Trên đường thẳng $AO$ lấy một điểm bất kỳ $L$. Các đường thẳng $LD$ và $LE$ cắt các đường thẳng $CE$ và $BD$ theo thứ tự ở các điểm $H$ và $G$. Chứng minh rằng ba đường thẳng $DE, HG$ và $BC$ đồng qui tại một điểm.

**Bài 2.** Cho một tam giác nội tiếp trong một đường tròn. Chứng minh rằng các giao điểm của tiếp tuyến ở các đỉnh tam giác với cạnh đối là ba điểm cùng nằm trên một đường thẳng.

**Bài 3.** Cho đường tròn $(O)$ và điểm $P$ ở ngoài đường tròn, tiếp tuyến $PA, PB$ với đường tròn. Từ $B$ ta vẽ $BD$ vuông góc với đường kính $AOC$. Chứng minh rằng đường thẳng $PC$ đi qua trung điểm $K$ của đoạn thẳng $BD$.

**Bài 4.** Cho đường tròn tâm $O$, đường thẳng $d$ và điểm $I$ trên $d$. Từ điểm $M$ lấy bất kỳ trên $d$ vẽ hai tiếp tuyến $MA, MB$ với đường tròn, và từ điểm $I$ vẽ các đường thẳng song song với các tiếp tuyến đó, cắt các tiếp tuyến này ở $P$ và $Q$. Chứng minh rằng khi $M$ chạy trên $d$, $PQ$ đi qua một điểm cố định.

**Bài 5.** Cho góc $xOy$ và điểm $P$ trên cạnh $Ox$, và đường tròn biến thiên tiếp xúc với các cạnh $Ox, Oy$ của góc đã cho ở $A$ và $B$. Ta vẽ tiếp tuyến $PC$ với đường tròn biến thiên đó. Chứng minh rằng $BC$ đi qua một điểm cố định.

## Sơ lược cách giải các bài toán đã nêu

### Bài 1

Gọi $P$ là giao điểm của $ED$ và $BC$ rồi chứng minh $GH$ cũng đi qua $P$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/120/figures/fig-02-h7.svg' | relative_url }}" alt="Hình 7 — Minh họa lời giải Bài 1">
  <figcaption>Hình 7</figcaption>
</figure>

**a)** Căn cứ vào cách vẽ đường đối cực của điểm $P$ đối với $AB$ và $AC$, ta có $(EDMP)$ là hàng điểm điều hòa.

Nếu $P'$ là giao điểm của hai đường thẳng $ED$ và $GH$ thì căn cứ vào cách vẽ đường đối cực của điểm $P'$ đối với $LE$ và $LD$, ta có $(EDMP')$ là hàng điểm điều hòa.

Vì $(EDMP)$ và $(EDMP')$ đều là hàng điểm điều hòa nên $P$ và $P'$ trùng nhau.

**b)** Cũng có thể chứng minh $(EDMP)$ và $(EDMP')$ là hàng điểm điều hòa bằng cách áp dụng định lý Mê-nê-la-út và định lý Xê-va theo thứ tự vào các tam giác $ABC, LDE$.

### Bài 2

Gọi $M, N, P$ theo thứ tự là giao điểm của tiếp tuyến ở các đỉnh $A, B, C$ với các cạnh đối $BC, CA, AB$ và $D, E, F$ theo thứ tự là giao điểm của các tiếp tuyến ở $A$ và $B$, $A$ và $C$, $B$ và $C$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/120/figures/fig-02-h8.svg' | relative_url }}" alt="Hình 8 — Minh họa lời giải Bài 2">
  <figcaption>Hình 8</figcaption>
</figure>

**a)** Ta hãy chứng minh rằng $AF, BE, CD$ đồng qui tại điểm $I$. Muốn vậy, ta hãy áp dụng định lý Xê-va vào tam giác $DEF$. Ta có:

$$\frac{\overline{AE}}{\overline{AD}} \cdot \frac{\overline{BD}}{\overline{BF}} \cdot \frac{\overline{CF}}{\overline{CE}} = -1 \qquad (1)$$

(vì $AE = CE,\ AD = BD,\ BF = CF$ do các đoạn thẳng đó là tiếp tuyến phát xuất từ cùng một điểm $E, D, F$ tới đường tròn tâm $O$).

Ta hãy chứng minh rằng $AF, BE, CD$ theo thứ tự là đường đối cực của $M, N, P$ đối với đường tròn $(O)$. Thật vậy:

- $BC$ là đường đối cực của $F$, $BC$ đi qua $M$.
- $AM$ là đường đối cực của $A$, $AM$ đi qua $M$.

Vậy đường đối cực của $M$ đi qua $A$ và $F$, tức là đường $AF$.

Cũng chứng minh tương tự với $BE$ và $CD$. Ta thấy rằng $AF, BE, CD$ là các đường đối cực của $M, N, P$ đi qua điểm $I$, vậy đường đối cực của $I$ đối với đường tròn $(O)$ phải đi qua $M, N, P$, tức là $M, N, P$ cùng ở trên một đường thẳng.

**b)** Cũng có thể chứng minh điều này bằng cách áp dụng định lý Mê-nê-la-út vào tam giác $DEF$. Muốn vậy, trước hết hãy chứng minh:

$$\frac{\overline{ME}}{\overline{MD}} = -\frac{\overline{AE}}{\overline{AD}}, \qquad \frac{\overline{ND}}{\overline{NF}} = -\frac{\overline{BD}}{\overline{BF}}, \qquad \frac{\overline{PF}}{\overline{PE}} = -\frac{\overline{CF}}{\overline{CE}}$$

rồi áp dụng hệ thức $(1)$.

Thật vậy, áp dụng định lý Mê-nê-la-út vào tam giác $DEF$ và đường thẳng $BCM$ ta có:

$$\frac{\overline{ME}}{\overline{MD}} \cdot \frac{\overline{BD}}{\overline{BF}} \cdot \frac{\overline{CF}}{\overline{CE}} = 1 \qquad (2)$$

từ đó suy ra $\dfrac{\overline{ME}}{\overline{MD}} = -\dfrac{\overline{AE}}{\overline{AD}}$ (so sánh $(2)$ với $(1)$).

### Bài 3

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/120/figures/fig-02-h9.svg' | relative_url }}" alt="Hình 9 — Minh họa lời giải Bài 3">
  <figcaption>Hình 9</figcaption>
</figure>

**a)** Ta thấy $BD$ là đường đối cực của $E$ đối với đường tròn $(O)$. Do đó, $(EDCA)$ là hàng điểm điều hòa và $(P.EDCA)$ là chùm điều hòa. Ta có $BD \parallel PA$, vậy các tia $PC, PD, PE$ cắt $BD$ thành $BK, KD$ sao cho $KD = KB$.

**b)** Ta có thể chứng minh $(EDCA)$ là hàng điểm điều hòa bằng cách chứng minh rằng $\overline{OA}^2 = \overline{OC}^2 = \overline{OB}^2 = \overline{OD} \cdot \overline{OE}$.

### Bài 4

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/120/figures/fig-02-h10.svg' | relative_url }}" alt="Hình 10 — Minh họa lời giải Bài 4">
  <figcaption>Hình 10</figcaption>
</figure>

**a)** Gọi $D$ là điểm thừa nhận $d$ là đường đối cực đối với đường tròn $(O)$. Như vậy, $D$ là một điểm cố định.

$AB$ là đường đối cực của điểm $M$. Vì $d$ là đường đối cực của $D$ đi qua $M$ nên đường đối cực $AB$ của $M$ đi qua $D$. Ta có $(ABCD)$ là hàng điểm điều hòa, vậy $(M.ABCD)$ là chùm điều hòa. Đường chéo $PQ$ của hình bình hành $PMQI$ bị 3 tia $MA, MC, MB$ cắt thành hai đoạn bằng nhau, vậy $PQ$ song song với tia thứ tư $MD$ của chùm điều hòa. $PQ$ đi qua trung điểm của $MI$ và song song với $MD$, vậy $PQ$ đi qua trung điểm $R$ của $ID$ là một điểm cố định.

**b)** Ta có thể chứng minh rằng $D$ là một điểm cố định và $(ABCD)$ là hàng điểm điều hòa như sau.

Ta kẻ $OH \perp d$, đường $OH$ cắt đường $AB$ ở $D$. Vì bốn điểm $H, D, M, J$ nằm trên một đường tròn đường kính $MD$ nên ta có:

$$\overline{OH} \cdot \overline{OD} = \overline{OJ} \cdot \overline{OM}.$$

Trong tam giác vuông $MAO$, ta có

$$\overline{OJ} \cdot \overline{OM} = \overline{OA}^2 = R^2.$$

Vậy $\overline{OH} \cdot \overline{OD} = R^2$ và $D$ là một điểm cố định.

$OJCH$ là tứ giác nội tiếp, vậy $\overline{DC} \cdot \overline{DJ} = \overline{DH} \cdot \overline{DO}$.

Vì $A, M, B, H, O$ nằm trên đường tròn đường kính $MO$ nên $\overline{DB} \cdot \overline{DA} = \overline{DH} \cdot \overline{DO}$. Ta suy ra:

$$\overline{DB} \cdot \overline{DA} = \overline{DC} \cdot \overline{DJ}.$$

Vì $\overline{DJ} = \dfrac{\overline{DA} + \overline{DB}}{2}$ nên:

$$\overline{DB} \cdot \overline{DA} = \overline{DC} \cdot \frac{\overline{DA} + \overline{DB}}{2}.$$

Vậy:

$$\frac{2}{\overline{DC}} = \frac{\overline{DA} + \overline{DB}}{\overline{DB} \cdot \overline{DA}} = \frac{1}{\overline{DB}} + \frac{1}{\overline{DA}},$$

do đó $(ABCD)$ là hàng điểm điều hòa.

### Bài 5

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/120/figures/fig-02-h11.svg' | relative_url }}" alt="Hình 11 — Minh họa lời giải Bài 5">
  <figcaption>Hình 11</figcaption>
</figure>

**a)** Gọi $I$ là giao điểm của $BC$ với đường phân giác của góc $O$. Ta hãy chứng minh $I$ là một điểm cố định.

Giả sử $BC$ cắt $Ox$ ở $J$. Tương tự như trong bài 2, ta chứng minh rằng $MA$ là đường đối cực của $J$ đối với đường tròn $(Q)$. Ta suy ra $(JDBC)$ là hàng điểm điều hòa, vậy $(M.JDBC)$ là chùm điều hòa. Do đó ta có $(JAOP)$ là hàng điểm điều hòa và $(I.JAOP)$ là chùm điều hòa. Vì $OI$ là phân giác của góc $O$, ta suy ra $IO$ là phân giác của góc $\widehat{AIB}$, vậy trong chùm điều hòa $(I.JAOP)$ hai tia $IO$ và $IP$ vuông góc với nhau, do đó $I$ là điểm cố định.

**b)** Cũng như trong bài 2, ta có thể áp dụng định lý Mê-nê-la-út vào tam giác $MOP$ và đường thẳng $JBC$ để chứng minh rằng $(JAOP)$ là hàng điểm điều hòa.
