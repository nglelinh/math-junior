---
layout: thtt_article
title: "Lời giải đề thi chọn học sinh giỏi toán lớp cuối cấp PTCS (Bảng A) năm học 1986–1987"
slug: "05-loi-giai-de-thi-hsg-ptcs-1986-1987"
section: "Thi học sinh giỏi"
author: "Nguyễn Hữu Thảo"
issue: 162
month: "7–8"
year: 1988
magazine_pages: "10–13"
lang: vi
permalink: /thtt/162/05-loi-giai-de-thi-hsg-ptcs-1986-1987/
---

### Bài 1

**Đề bài.** Một lớp gồm $40$ học sinh đứng thành vòng tròn và quay mặt vào trong vòng tròn để chơi bóng. Mỗi học sinh nhận được bóng phải ném bóng qua mặt $6$ bạn đứng ở phía tay trái của mình.

Chứng minh rằng tất cả học sinh trong lớp đều nhận được bóng ném tới mình sau $40$ lần ném bóng liên tiếp.

**Lời giải.** Ta đánh số thứ tự học sinh theo chiều ném bóng liên tiếp, bằng dãy số tự nhiên $1, 2, 3, \dots$ Khi đến hết vòng nghĩa là đến học sinh thứ $40$ thì đánh số tiếp học sinh $1$ bằng số $41$, học sinh $2$ bằng số $42$, v.v. Tiếp tục như thế mỗi học sinh mang nhiều số nhưng mỗi em chỉ ứng với một số dư trong phép chia các số được mang cho $40$. Riêng em số $40$ tương ứng với số dư $0$.

Giả sử em cầm bóng đầu tiên là số $1$. Bóng được ném qua mặt $6$ bạn nên em nhận bóng sau $n$ lần ném sẽ mang số $7n + 1$, với $n = 1, 2, 3, \dots$ (Do tổng quát hóa dãy số $1, 8, 15, 22, \dots$)

Để chứng tỏ rằng sau $40$ lần ném (không kể lần cầm bóng đầu tiên) thì tất cả $40$ học sinh đều nhận được bóng, chỉ cần chứng minh rằng không có em nào nhận bóng $2$ lần.

Thật vậy, giả sử có em nào nhận được bóng sau $n$ lần ném và sau $m$ lần ném với $1 \leqslant n < m \leqslant 40$. Lúc đó em đó mang hai số $7n + 1$ và $7m + 1$ và cùng có số dư khi chia hai số đó cho $40$, nghĩa là $(7m + 1) - (7n + 1) \vdots 40$ hay $7(m - n) \vdots 40$.

Vì $(7, 40) = 1$ nên $m - n \vdots 40$. Điều này là vô lý vì $m - n \neq 0$ và $m - n \leqslant 40 - 1 = 39$.

Vậy điều giả sử trên là không thể có, nghĩa là sau $40$ lần ném, mỗi em chỉ nhận bóng được $1$ lần. Từ đó suy ra sau $40$ lần ném tất cả $40$ em đều nhận được bóng (đpcm).

### Bài 2

**Đề bài.** Người ta viết $n$ số nguyên khác $0$ thành một hàng ngang (theo thứ tự từ trái qua phải) sao cho mỗi tổng ba số liên tiếp bất kỳ là số dương và tổng $n$ số nguyên đó là số âm.

a) Chứng minh rằng $n$ không thể là bội của $3$.  
b) Giả sử $n - 2$ chia hết cho $3$ và số đầu tiên là số dương. Chứng minh rằng số thứ $3k + 2$ (với $k = 0, 1, 2, 3, \dots$) là số âm, còn số thứ $3k$ (với $k = 1, 2, 3, \dots$) là số dương.

**Lời giải.**

*Câu a)* Giả sử $n$ là bội của $3$, nghĩa là $n = 3k$. Ta chia $3k$ số thành $k$ bộ $3$ số liên tiếp nhau:

$$(a_1, a_2, a_3),\; (a_4, a_5, a_6),\; \dots,\; (a_{3k-2}, a_{3k-1}, a_{3k}).$$

Theo giả thiết tổng của ba số liên tiếp bất kỳ là dương nghĩa là:

$$\begin{aligned}
a_1 + a_2 + a_3 &> 0, \\
a_4 + a_5 + a_6 &> 0, \\
&\dots \\
a_{3k-2} + a_{3k-1} + a_{3k} &> 0.
\end{aligned}$$

Do đó tổng $a_1 + a_2 + a_3 + a_4 + a_5 + a_6 + \dots + a_{3k} > 0$.

Điều này trái với giả thiết tổng $n$ số là số âm. Vậy điều giả sử trên là không thể có. Vậy $n$ không phải là bội của $3$.

*Câu b)* Để chứng minh số thứ $3k + 2$ ($k = 0, 1, 2, \dots$) là số âm, số thứ $3k$ ($k = 1, 2, 3, \dots$) là số dương, trước hết ta chứng minh rằng tổng của $3k + 2$ số liên tiếp đầu tiên là số âm, tổng của $3k + 1$ số liên tiếp đầu tiên là số dương.

Thật vậy, ta cứ bỏ bớt đi từ phải sang trái $3$ số, $6$ số, $9$ số... Tổng quát là $3p$ số ta được các tổng gồm $n - 3$, $n - 6$, $n - 9$, tổng quát là $n - 3p = 3t + 2 - 3p = 3(t - p) + 2$ số liên tiếp đầu tiên. Vì tổng $n$ số là số âm, tổng $3p$ số liên tiếp (đã bỏ đi) là số dương nên tổng $n - 3p$ số phải là số âm, tức là tổng $3k + 2$ số đầu tiên là số âm. *(1)*

- Vì số thứ nhất dương, tổng của $3k$ số liên tiếp là số dương nên tổng $3k + 1$ số đầu tiên là số dương. *(2)*
- Tổng của $3k + 2$ số đầu tiên là số âm, tổng $3k + 1$ số đầu tiên là dương nên số thứ $3k + 2$ phải là số âm.
- Vì tổng $3k + 2$ số đầu tiên là số âm và tổng $3k + 3$ là số dương nên số thứ $3k + 3 = 3(k + 1)$ phải là số dương, tức là số thứ $3k$ ($k = 1, 2, 3, \dots$) là số dương.

### Bài 3

**Đề bài.** Tứ giác lồi $ABCD$ có hai đường chéo $AC$ và $BD$ cắt nhau ở điểm $E$. Chứng minh rằng nếu các bán kính của bốn đường tròn nội tiếp các $\triangle EAB, EBC, ECD, EDA$ mà bằng nhau thì tứ giác $ABCD$ là hình thoi.

**Lời giải.** Trước khi giải bài toán $3$ ta hãy chứng minh bổ đề sau đây:

> «Chứng minh rằng nếu điểm $D$ nằm trong tam giác $ABC$ (có thể nằm trên các cạnh của tam giác nhưng không trùng với các đỉnh của tam giác $ABC$) thì bán kính đường tròn nội tiếp tam giác $ABD$ luôn nhỏ hơn bán kính đường tròn nội tiếp tam giác $ABC$.»

- *Trường hợp $D$ nằm trên $BC$ (hình 1):*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/162/figures/fig-05-h1.svg' | relative_url }}" alt="Hình 1: Bổ đề trường hợp D nằm trên cạnh BC của tam giác ABC">
  <figcaption>Hình 1</figcaption>
</figure>

Ký hiệu bán kính đường tròn nội tiếp các tam giác $ABC, ABD$ là $r(ABC)$ và $r(ABD)$.

Vì $\widehat{CAB} > \widehat{DAB}$ nên $\widehat{PAB} > \widehat{QAB}$. Từ đó suy ra $Q$ phải nằm trong đoạn $PB$. Do $PB > QB$ nên $HB > KB$ và $PH > QK$, nghĩa là $r(ABC) > r(ABD)$.

- *Trường hợp $D$ nằm trong tam giác $ABC$ (hình 2):*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/162/figures/fig-05-h2.svg' | relative_url }}" alt="Hình 2: Bổ đề trường hợp D nằm trong tam giác ABC">
  <figcaption>Hình 2</figcaption>
</figure>

Kéo dài $AD$ cho cắt $BC$ ở $E$. Theo chứng minh trên ta có: $r(ABD) < r(ABE)$ và $r(ABE) < r(ABC)$. Vậy suy ra $r(ABD) < r(ABC)$. Bổ đề đã được chứng minh.

Bây giờ ta đi vào chứng minh bài toán (xem hình 3, 4). *Trước hết ta chứng minh rằng: nếu $r(ABE) = r(BCE) = r(CDE) = r(DAE)$ thì $E$ là điểm giữa của hai đường chéo (nghĩa là $ABCD$ là hình bình hành).*

Thật vậy: Nếu $E$ không phải là trung điểm của $BD$ và $EC \leqslant EA$ thì trên $ED$ và $EA$ có thể chọn được điểm $C', B'$ sao cho $EC' = EC$, $BE = B'E$ (có thể $C'$ trùng với $A$).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/162/figures/fig-05-h3.svg' | relative_url }}" alt="Hình 3: Tứ giác lồi ABCD và tam giác EB'C' bằng tam giác EBC">
  <figcaption>Hình 3</figcaption>
</figure>

Thế thì $\triangle EBC = \triangle EB'C'$ (c.g.c). Suy ra: $r(EBC) = r(EB'C')$.

Áp dụng kết quả bổ đề trên ta có: $r(EB'C') \leqslant r(AEB') < r(AED)$, và do đó suy ra $r(EBC) < r(AED)$. Điều này mâu thuẫn với giả thiết.

Vậy $E$ phải là trung điểm của $BD$. Tương tự $E$ phải là trung điểm của $AC$. Từ đó suy ra $ABCD$ là hình bình hành.

- *Ta chứng minh tiếp cho $ABCD$ là hình thoi (hình 4):*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/162/figures/fig-05-h4.svg' | relative_url }}" alt="Hình 4: Hình bình hành ABCD và hai đường tròn nội tiếp bán kính r">
  <figcaption>Hình 4</figcaption>
</figure>

Ký hiệu diện tích các tam giác $ABE$ và $BCE$ là $S(ABE)$ và $S(BCE)$. Theo công thức $S = \dfrac{a \cdot h}{2}$ và do $AE = CE$ nên:

$$S(ABE) = S(BCE). \qquad (1)$$

Mặt khác:

$$\begin{aligned}
S(ABE) &= r(ABE) \cdot \frac{AB + BE + EA}{2}, \qquad (2) \\
S(BCE) &= r(BCE) \cdot \frac{BC + BE + EC}{2}. \qquad (3)
\end{aligned}$$

Theo giả thiết của bài toán $r(ABE) = r(BCE)$, kết quả chứng minh trên $EA = EC$ và từ các điều $(1), (2), (3)$ ta suy ra $AB = BC$. Vậy $ABCD$ là hình thoi.

*Ghi chú.* Bài này có thể chứng minh trực tiếp $ABCD$ là hình thoi bằng phương pháp phản chứng. Các bạn đọc có thể tự làm.

### Bài 4

**Đề bài.** Cho góc $\widehat{xOy}$ (đỉnh là $O$) và đường thẳng $t$ bất kỳ đi qua điểm $A$ trên cạnh $Ox$. Trên cạnh $Oy$ lấy một điểm $B$.

Hãy tìm điểm $M$ trên $Ox$, điểm $N$ trên $Oy$ sao cho $AM = BN$ và đường thẳng $t$ đi qua trung điểm của $MN$.

**Lời giải.**

#### a) Trường hợp thứ nhất (hình 5)

- *Phân tích:* Giả sử tìm được $M, N$ thỏa mãn điều kiện bài toán (xem hình 5), nghĩa là có $IM = IN$, $AM = BN$.

Từ $N$ kẻ $NK \parallel Ox$, cắt $t$ ở $K$. Dễ nhận thấy: $\triangle AIM = \triangle KIN$ (c.g.c) (vì có $\widehat{AMI} = \widehat{KNI}$, $\widehat{I_1} = \widehat{I_2}$, $MI = NI$). Từ đó suy ra $AI = IK$, $AM = NK$ và do đó $NK = BN$ hay $\triangle NBK$ cân ở $N$. Suy ra $\widehat{NBK} = \widehat{BKN} = \widehat{KNC}/2 = \alpha/2$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/162/figures/fig-05-h5.svg' | relative_url }}" alt="Hình 5: Bài 4 trường hợp thứ nhất (BK song song phân giác góc xOy)">
  <figcaption>Hình 5</figcaption>
</figure>

Vậy $BK$ song song với phân giác của $\widehat{xOy}$.

- *Cách dựng:* Dựng $BK$ song song với phân giác của góc $\widehat{xOy}$, cắt $t$ ở $K$. Từ $K$ kẻ đường song song với cạnh $Ox$. Đường này cắt $Oy$ ở $N$. Từ $N$ kẻ đường thẳng qua trung điểm $I$ của đoạn $AK$. Đường này cắt $Ox$ ở $M$.
- *Chứng minh:* $\triangle NIK = \triangle MIA$ (c.g.c). Dễ dàng suy ra $MI = NI$ và $AM = BN$.

#### b) Trường hợp thứ hai (hình 6)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/162/figures/fig-05-h6.svg' | relative_url }}" alt="Hình 6: Bài 4 trường hợp thứ hai (BK vuông góc phân giác góc xOy)">
  <figcaption>Hình 6</figcaption>
</figure>

- *Phân tích:* Giả sử đã dựng được $MN$ thỏa mãn bài toán: $AM = BN$, $MI = NI$. Trên $At$ lấy $AI = IK$. Lúc đó $\triangle AIM = \triangle KIN$ (c.g.c). Suy ra $AM = NK$ và $AM \parallel NK$. Từ đó suy ra $NK = NB$, hay $\triangle NKB$ cân ở $N$. $BK$ vuông góc với phân giác của góc $\widehat{KNB}$ nên cũng vuông góc với phân giác của góc $\widehat{xOy}$.
- *Cách dựng:* Dựng $BK \perp Oz$ ($Oz$ là phân giác góc $\widehat{xOy}$). Đường này cắt $At$ ở $K$. Từ $K$ kẻ đường thẳng song song với $Ox$ cắt $Oy$ ở $N$. Nối $N$ với trung điểm $I$ của đoạn $AK$. Đường này cắt $Ox$ ở $M$.
- *Chứng minh:* Theo cách dựng, dễ chứng minh được rằng $\widehat{KNB} = \widehat{xOy} = \alpha$, $\widehat{KBN}$ phụ với góc $\alpha/2$ nên $\widehat{NKB}$ cũng phụ với $\alpha/2$ và do đó chúng bằng nhau. Suy ra $\triangle NKB$ cân. Từ đó có $NB = NK$ và vì $NK = AM$ (do $\triangle INK = \triangle IAM$) nên $NB = AM$.

#### Biện luận

Đối với bài toán này ta có thể biện luận riêng biệt theo từng cách dựng ở trên, sau đó tổng hợp lại ta sẽ có phần biện luận chung cho cả bài toán. Đây là bài toán dựng hình có hai thông số (đường thẳng $t$ và điểm $B$), do đó trước hết ta hãy phân chia các trường hợp đối với vị trí của đường thẳng $t$; sau đó, ứng với mỗi trường hợp của $t$ ta hãy xét các vị trí của điểm $B$.

Thí dụ đối với $t$, ta hãy chia ra các trường hợp sau:

1. $t$ cắt cạnh $Oy$ của góc $\widehat{xOy}$.
2. $t$ song song với cạnh $Oy$.
3. $t$ song song với phân giác của góc $\widehat{xOy}$.
4. $t$ không cắt cạnh $Oy$ nhưng cắt $Oy$ ở về phần kéo dài.

Ở đây, do hạn chế về mặt số lượng hình vẽ nên chúng tôi chỉ xin nêu trường hợp $t$ cắt cạnh $Oy$. Còn các trường hợp khác mong các bạn đọc tự vẽ và xét các kết quả có thể có được của bài toán.

Chúng ta chú ý rằng:

- Với cách dựng thứ nhất, bài toán dựng được khi đường $BK$ (hay đường song song phân giác của góc $\widehat{xOy}$) phải cắt đường thẳng $t$ tại $K$ và trung điểm $I$ của đoạn $AK$ phải ở trong góc $\widehat{xOy}$, tức là $I$ phải nằm trên đoạn $AC$.
- Với cách dựng thứ hai, bài toán dựng được khi đường $BK$ vuông góc với phân giác $Oz$ phải cắt đường thẳng $t$ tại $K$ và đồng thời trung điểm $I$ của đoạn $AK$ phải nằm trong góc $\widehat{xOy}$, tức là nằm trên đoạn $AC$.

Do đó khi $At$ cắt $Oy$ nhưng không vuông góc với $Oz$ ta có kết quả sau (xem hình 7):

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/162/figures/fig-05-h7.svg' | relative_url }}" alt="Hình 7: Biện luận số nghiệm của bài toán dựng hình Bài 4">
  <figcaption>Hình 7</figcaption>
</figure>

Lấy $K_0$ trên $At$ sao cho $AC = CK_0$. Từ $K_0$ và $A$ kẻ đường vuông góc với $Oz$, các đường này cắt $Oy$ ở $B_1$ và $B_2$.

- Nếu $B$ nằm trong đoạn $B_1 B_2$, bài toán có $2$ nghiệm (một nghiệm loại $1$, một nghiệm loại $2$ ứng với $2$ cách dựng).
- Nếu $B$ nằm trong đoạn $B_1 B_0$, bài toán có $1$ nghiệm loại $1$.
- Nếu $B$ nằm trong đoạn $OB_2$, bài toán có $1$ nghiệm loại $1$.
- Nếu $B$ nằm trên nửa đường thẳng $B_0 y$ thì bài toán vô nghiệm.

Chú ý rằng tại các điểm mút $B_1, B_2, B_0$ là các điểm giới hạn ứng với từng cách dựng:

- $B$ trùng với $B_1, B_2$: bài toán có $2$ nghiệm.
- $B$ trùng với $B_0$: bài toán có $1$ nghiệm.
- $B$ trùng với $C$: bài toán vô nghiệm (hay cũng có thể nói có nghiệm đặc biệt, vì lúc đó $A \equiv M$, $N \equiv B$, tức là $AM = BN = 0$).
