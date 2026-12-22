---
layout: post
title: "Các khái niệm mở đầu về vector"
chapter: '37'
order: 1
lang: vi
categories:
- chapter37
lesson_type: required
excerpt: "Định nghĩa vector (đoạn thẳng có hướng), độ dài vector, hai vector cùng phương, cùng hướng, bằng nhau và vector-không."
---

Nói một chiếc máy bay đang bay với tốc độ $800\text{ km/h}$ là chưa đủ — đài kiểm soát không lưu cần biết cả **hướng bay** (từ Nam ra Bắc hay ngược lại, lệch bao nhiêu độ). Những đại lượng vừa có **độ lớn** vừa có **hướng** như vận tốc, lực đẩy hay độ dịch chuyển được toán học mô hình hóa bằng một mũi tên gọi là **vector**.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- nhận biết khái niệm **vector**, điểm đầu, điểm cuối, **giá** và **độ dài** của vector;
- phân biệt chính xác hai vector **cùng phương**, **cùng hướng**, **ngược hướng** và **bằng nhau**;
- nắm được quy ước đặc biệt của **vector-không** ($\vec{0}$);
- vận dụng điều kiện hai vector bằng nhau để chứng minh hai đoạn thẳng song song và bằng nhau (tính chất hình bình hành).

</div>

## Bài toán mở đầu

Trên một sân bay, hai máy bay cùng cất cánh với vận tốc $800\text{ km/h}$: chiếc thứ nhất bay thẳng từ Thành phố Hồ Chí Minh ra Hà Nội (hướng Bắc), chiếc thứ hai bay thẳng từ Thành phố Hồ Chí Minh về Phú Quốc (hướng Tây Nam). Nếu chỉ ghi lại con số $800\text{ km/h}$, ta thấy hai vận tốc có độ lớn y hệt nhau, nhưng rõ ràng trạng thái chuyển động của hai máy bay hoàn toàn khác nhau.

Ngược lại, nếu hai chiếc xe lửa cùng chạy trên hai đường ray song song về hướng Bắc với tốc độ $80\text{ km/h}$, dù chúng xuất phát ở hai nhà ga khác nhau, trạng thái dịch chuyển của chúng lại giống hệt nhau cả về hướng lẫn độ lớn.

**Câu hỏi:** Toán học cần một đối tượng như thế nào để mô tả đồng thời "độ lớn" và "hướng đi", và khi nào thì hai mũi tên đặt ở hai vị trí khác nhau vẫn được xem là **bằng nhau**?

## Trực giác và Khám phá

Để mô tả một mũi tên chuyển động từ điểm $A$ đến điểm $B$, ta dùng **đoạn thẳng có hướng** $\overrightarrow{AB}$: $A$ là **điểm đầu** (gốc), $B$ là **điểm cuối** (ngọn mũi tên). Từ hình ảnh mũi tên đó, ta tách ra ba thuộc tính trực quan:

1. **Phương (Giá của vector):** Hãy tưởng tượng đặt mũi tên $\overrightarrow{AB}$ lên một đường ray thẳng vô tận đi qua $A$ và $B$. Đường thẳng đó gọi là **giá** của vector. Hai vector **cùng phương** khi hai đường ray của chúng song song hoặc trùng nhau (cùng "nghiêng một góc như nhau" trong không gian).
2. **Hướng (Chiều của mũi tên):** Trên cùng một phương (hai đường ray song song hoặc trùng nhau), chỉ có đúng hai lựa chọn: đi về cùng một phía (**cùng hướng**) hoặc đi về hai phía trái ngược nhau (**ngược hướng**). Lưu ý: nếu hai vector **không cùng phương** (hai đường ray cắt nhau), ta **không so sánh** chúng cùng hướng hay ngược hướng!
3. **Độ dài (Độ lớn):** Chính là khoảng cách giữa điểm đầu và điểm cuối, kí hiệu $\lvert \overrightarrow{AB} \rvert = AB$.

Điểm chính làm nên sức mạnh của vector là tính **tự do vị trí**: hai vector $\vec{a}$ và $\vec{b}$ được coi là **bằng nhau** ($\vec{a} = \vec{b}$) miễn là chúng có **cùng hướng và cùng độ dài**, bất kể điểm đầu của chúng đặt ở đâu trên mặt phẳng! Nhờ đó, ta có thể "tịnh tiến" một vector đến bất kì điểm gốc thuận tiện nào mà không làm thay đổi bản chất của nó.

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Vector, giá và độ dài).**
**Vector** là một đoạn thẳng có hướng, nghĩa là đã chỉ ra điểm đầu và điểm cuối.
- Vector có điểm đầu $A$, điểm cuối $B$ được kí hiệu là $\overrightarrow{AB}$ (hoặc kí hiệu bằng một chữ thường có mũi tên trên đầu như $\vec{a}, \vec{b}, \vec{u}, \vec{v}$).
- Đường thẳng đi qua điểm đầu và điểm cuối của một vector gọi là **giá** của vector đó.
- Độ dài của đoạn thẳng $AB$ gọi là **độ dài của vector** $\overrightarrow{AB}$, kí hiệu $\lvert \overrightarrow{AB} \rvert = AB$.
- **Vector-không**, kí hiệu $\vec{0}$, là vector có điểm đầu và điểm cuối trùng nhau (như $\overrightarrow{AA}, \overrightarrow{BB}$). Quy ước: $\lvert \vec{0} \rvert = 0$, và $\vec{0}$ **cùng phương, cùng hướng với mọi vector**.
</div>

<div class="textbook-definition" markdown="1">
**Định nghĩa 2 (Cùng phương, cùng hướng, bằng nhau).**
- Hai vector được gọi là **cùng phương** nếu giá của chúng song song hoặc trùng nhau.
- Nếu hai vector cùng phương thì chúng hoặc **cùng hướng**, hoặc **ngược hướng**.
- Hai vector $\vec{a}$ và $\vec{b}$ được gọi là **bằng nhau**, kí hiệu $\vec{a} = \vec{b}$, nếu chúng **cùng hướng và có cùng độ dài** (tức là $\vec{a}, \vec{b}$ cùng hướng và $\lvert \vec{a} \rvert = \lvert \vec{b} \rvert$).
</div>

Từ định nghĩa hai vector bằng nhau, ta rút ra hệ quả hình học cực kì hữu ích:

<div class="textbook-theorem" markdown="1">
**Tính chất (Điều kiện hình bình hành và dựng vector).**
1. Với mỗi điểm $O$ và mỗi vector $\vec{a}$ cho trước, luôn tồn tại **duy nhất** điểm $A$ sao cho $\overrightarrow{OA} = \vec{a}$.
2. Với $4$ điểm $A, B, C, D$ không thẳng hàng:
   $$\overrightarrow{AB} = \overrightarrow{DC} \iff ABCD \text{ là hình bình hành}.$$
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Lỗi sai thường gặp.**

- **Nhầm thứ tự đỉnh của hình bình hành:** Trong hình bình hành $ABCD$ (đọc tên các đỉnh theo vòng liên tiếp $A \to B \to C \to D$), ta có $\overrightarrow{AB} = \overrightarrow{DC}$ và $\overrightarrow{AD} = \overrightarrow{BC}$, **không phải** $\overrightarrow{AB} = \overrightarrow{CD}$ (vì $\overrightarrow{AB}$ và $\overrightarrow{CD}$ ngược hướng!).
- **Đánh đồng "cùng độ dài" với "bằng nhau":** Hai cạnh của hình vuông có độ dài bằng nhau ($\lvert \overrightarrow{AB} \rvert = \lvert \overrightarrow{BC} \rvert = a$) nhưng $\overrightarrow{AB} \neq \overrightarrow{BC}$ vì chúng không cùng hướng.
- **Kí hiệu sai độ dài vector:** Phải viết $\lvert \overrightarrow{AB} \rvert = AB$, không viết $\overrightarrow{AB} = 5\text{ cm}$ (vector không thể bằng một con số).
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Nhận diện vector cùng phương, cùng hướng, bằng nhau).** Cho hình bình hành $ABCD$ có tâm $O$ (giao điểm hai đường chéo). Hãy chỉ ra:
a) Các vector khác $\vec{0}$ cùng hướng với $\overrightarrow{AB}$;
b) Các vector khác $\vec{0}$ ngược hướng với $\overrightarrow{AB}$;
c) Các vector bằng với $\overrightarrow{OA}$.

**Lời giải.**
- a) Các cạnh song song với $AB$ là $DC$. Tia $DC$ cùng chiều với tia $AB$ (từ trái sang phải), nên vector bằng và cùng hướng với $\overrightarrow{AB}$ là $\overrightarrow{DC}$.
- b) Các vector ngược hướng với $\overrightarrow{AB}$ có giá song song hoặc trùng với $AB$ nhưng đi chiều ngược lại: $\overrightarrow{BA}$ và $\overrightarrow{CD}$.
- c) Vì $O$ là trung điểm $AC$ nên $AO = OC$ và hai tia $OA, CO$ ngược nhau, trong khi tia $OA$ và tia $CO$... *cẩn thận chiều*: trên đường chéo $AC$ theo thứ tự $A \to O \to C$, hướng từ $O$ đến $A$ đi từ giữa ra $A$, còn hướng từ $C$ đến $O$ cũng đi theo chiều từ $C$ về $A$. Vậy $\overrightarrow{OA} = \overrightarrow{CO}$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Tính độ dài vector trong tam giác đều).** Cho tam giác đều $ABC$ cạnh $a$, gọi $M$ là trung điểm của $BC$. Tính $\lvert \overrightarrow{AB} \rvert$ và $\lvert \overrightarrow{AM} \rvert$.

**Lời giải.**
- $\lvert \overrightarrow{AB} \rvert = AB = a$.
- Trong tam giác đều $ABC$, đường trung tuyến $AM$ đồng thời là đường cao nên $\triangle ABM$ vuông tại $M$, với $BM = \dfrac{a}{2}$.
- Theo định lí Pythagore:
  $$\lvert \overrightarrow{AM} \rvert = AM = \sqrt{AB^2 - BM^2} = \sqrt{a^2 - \left(\dfrac{a}{2}\right)^2} = \dfrac{a\sqrt{3}}{2}.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Chứng minh ba điểm thẳng hàng qua tính chất cùng phương).** Cho lục giác đều $ABCDEF$ tâm $O$. Chứng minh rằng $\overrightarrow{AB} = \overrightarrow{OC} = \overrightarrow{FO} = \overrightarrow{ED}$.

**Lời giải.**
Lục giác đều $ABCDEF$ được ghép từ $6$ tam giác đều cạnh $R = OA = OB = \dots = OF$.
- Xét tứ giác $OABC$: $OA = AB = BC = CO = R$ nên $OABC$ là hình thoi, suy ra $AB \parallel OC$ và $AB = OC$, cùng hướng từ $A$ đến $B$ và $O$ đến $C$. Do đó $\overrightarrow{AB} = \overrightarrow{OC}$.
- Tương tự, $OFED$ cũng là hình thoi nên $\overrightarrow{ED} = \overrightarrow{FO}$.
- Vì $F, O, C$ thẳng hàng với $O$ là trung điểm $FC$ nên $FO = OC$ và hai vector $\overrightarrow{FO}, \overrightarrow{OC}$ cùng hướng trên đường thẳng $FC$. Vậy $\overrightarrow{AB} = \overrightarrow{OC} = \overrightarrow{FO} = \overrightarrow{ED}$.
</div>

## Ứng dụng

Khái niệm vector cho phép mô tả chính xác các đại lượng có hướng trong vật lí và kĩ thuật:

1. **Vận tốc máy bay và gió tạt ngang:** Một máy bay bay về hướng Bắc với tốc độ $800\text{ km/h}$ (vector $\vec{v}_{\text{máy bay}}$) gặp gió thổi vuông góc từ Tây sang Đông với tốc độ $60\text{ km/h}$ (vector $\vec{v}_{\text{gió}}$). Vector vận tốc thực tế $\vec{v}$ là cạnh huyền của tam giác vuông tạo bởi hai vector trên, có độ lớn:
   $$\lvert \vec{v} \rvert = \sqrt{800^2 + 60^2} = \sqrt{643\,600} \approx 802{,}25\text{ km/h},$$
   và hướng bay bị lệch nhẹ về phía Đông Bắc một góc $\alpha$ với $\tan\alpha = \dfrac{60}{800} = 0{,}075 \implies \alpha \approx 4{,}29^\circ$.
2. **Đồ họa máy tính và Game:** Trong lập trình game 2D/3D, vị trí nhân vật được lưu bằng vector tọa độ, hướng nhìn và tốc độ di chuyển được lưu bằng vector vận tốc; chỉ cần kiểm tra hai vector hướng nhìn có cùng hướng không để biết hai nhân vật có đang đi song song hay đối đầu nhau.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

1. Cho hình chữ nhật $ABCD$ có $AB = 6\text{ cm}, AD = 8\text{ cm}$, giao điểm hai đường chéo là $O$. Tính độ dài các vector $\overrightarrow{AC}$ và $\overrightarrow{OB}$.

<details markdown="1">
<summary>Đáp án</summary>

Theo định lí Pythagore: $AC = \sqrt{AB^2 + AD^2} = \sqrt{6^2 + 8^2} = 10\text{ cm}$, nên $\lvert \overrightarrow{AC} \rvert = 10\text{ cm}$.
Trong hình chữ nhật hai đường chéo bằng nhau và cắt nhau tại trung điểm mỗi đường: $BD = AC = 10\text{ cm} \implies \lvert \overrightarrow{OB} \rvert = OB = \dfrac{BD}{2} = 5\text{ cm}$.

</details>

2. Cho $4$ điểm phân biệt $M, N, P, Q$. Có bao nhiêu vector khác $\vec{0}$ có điểm đầu và điểm cuối lấy từ $4$ điểm đã cho?

<details markdown="1">
<summary>Đáp án</summary>

Mỗi cặp $2$ điểm phân biệt tạo được $2$ vector ngược hướng nhau. Chọn điểm đầu có $4$ cách, chọn điểm cuối khác điểm đầu có $3$ cách, nên có $4 \cdot 3 = 12$ vector khác $\vec{0}$.

</details>

### Bậc 2: Hiểu khái niệm

3. Các khẳng định sau đúng hay sai? Giải thích ngắn gọn:
   a) Hai vector bằng nhau thì luôn cùng phương.
   b) Hai vector cùng phương thì luôn cùng hướng.
   c) Nếu $\lvert \vec{a} \rvert = \lvert \vec{b} \rvert$ thì $\vec{a} = \vec{b}$.

<details markdown="1">
<summary>Đáp án</summary>

- a) **Đúng.** Vì hai vector bằng nhau phải cùng hướng, mà đã cùng hướng thì chắc chắn phải cùng phương.
- b) **Sai.** Hai vector cùng phương có thể **ngược hướng** nhau.
- c) **Sai.** Hai vector có cùng độ dài nhưng khác hướng (hoặc không cùng phương) thì không bằng nhau.

</details>

4. Cho ba điểm thẳng hàng $A, B, C$ với $B$ nằm giữa $A$ và $C$. Hãy chỉ ra cặp vector cùng hướng và cặp vector ngược hướng trong các vector $\overrightarrow{AB}, \overrightarrow{BA}, \overrightarrow{AC}, \overrightarrow{BC}$.

<details markdown="1">
<summary>Đáp án</summary>

Vì $B$ nằm giữa $A$ và $C$ nên theo thứ tự trên đường thẳng là $A \to B \to C$:
- Các vector $\overrightarrow{AB}, \overrightarrow{AC}, \overrightarrow{BC}$ đều hướng từ $A$ về phía $C$ nên **cùng hướng** với nhau.
- Vector $\overrightarrow{BA}$ hướng ngược lại (từ $C$ về $A$), nên $\overrightarrow{BA}$ **ngược hướng** với cả ba vector $\overrightarrow{AB}, \overrightarrow{AC}, \overrightarrow{BC}$.

</details>

![Minh họa Bậc 1 & Bậc 2: Độ dài vector trong hình chữ nhật 6×8 và ba điểm thẳng hàng A, B, C]({{ site.baseurl }}/public/images/chapter37/ex_37_01_b1_rect_vectors.svg)

### Bậc 3: Phân tích và Chứng minh

5. Cho $\triangle ABC$ có $M, N, P$ lần lượt là trung điểm của các cạnh $BC, CA, AB$. Chứng minh rằng $\overrightarrow{AP} = \overrightarrow{PB} = \overrightarrow{NM}$.

<details markdown="1">
<summary>Đáp án</summary>

- Vì $P$ là trung điểm $AB$ nên $AP = PB$ và hai tia $AP, PB$ cùng hướng (từ $A$ đến $B$), suy ra $\overrightarrow{AP} = \overrightarrow{PB}$.
- Vì $N, M$ lần lượt là trung điểm $AC, BC$ nên $NM$ là đường trung bình của $\triangle ABC$: $NM \parallel AB$ và $NM = \dfrac{1}{2}AB = AP$.
- Hơn nữa, trên hai đường thẳng song song $NM$ và $AB$, hướng từ $N$ đến $M$ cùng phía với hướng từ $A$ đến $B$ (cùng phía so với $AN$), nên $\overrightarrow{NM} = \overrightarrow{AP}$. Vậy $\overrightarrow{AP} = \overrightarrow{PB} = \overrightarrow{NM}$.

</details>

6. Cho tứ giác $ABCD$. Gọi $M, N, P, Q$ lần lượt là trung điểm của $AB, BC, CD, DA$. Chứng minh rằng $\overrightarrow{MN} = \overrightarrow{QP}$ và $\overrightarrow{MQ} = \overrightarrow{NP}$.

<details markdown="1">
<summary>Đáp án</summary>

Trong $\triangle ABC$, $MN$ là đường trung bình nên $MN \parallel AC$ và $MN = \dfrac{1}{2}AC$ (cùng hướng với $\overrightarrow{AC}$).
Trong $\triangle ADC$, $QP$ là đường trung bình nên $QP \parallel AC$ và $QP = \dfrac{1}{2}AC$ (cùng hướng từ $Q \to P$ như từ $A \to C$).
Do đó $\overrightarrow{MN} = \overrightarrow{QP}$ (suy ra $MNPQ$ là hình bình hành, nên tiếp tục có $\overrightarrow{MQ} = \overrightarrow{NP}$).

</details>

![Minh họa Bậc 3: Vector bằng nhau qua đường trung bình tam giác và hình bình hành trung điểm MNPQ]({{ site.baseurl }}/public/images/chapter37/ex_37_01_b3_midpoints.svg)

### Bậc 4: So sánh và Tư duy phản biện

7. Trong Định nghĩa 1, người ta quy ước vector-không $\vec{0}$ **cùng hướng với mọi vector**. Nếu bỏ quy ước này và coi $\vec{0}$ không cùng hướng với vector nào cả, thì tính chất bắc cầu *"Nếu $\vec{a}$ cùng hướng với $\vec{b}$ và $\vec{b}$ cùng hướng với $\vec{c}$ thì..."* có gặp vấn đề gì không?

<details markdown="1">
<summary>Đáp án</summary>

Nếu $\vec{0}$ không cùng hướng với vector khác $\vec{0}$, ta không thể viết các mệnh đề tổng quát dạng *"$\vec{b} = k\vec{a}$ ($k \ge 0$) thì $\vec{b}$ cùng hướng với $\vec{a}$"* khi $k = 0$. Quy ước $\vec{0}$ cùng hướng với mọi vector giúp thống nhất định nghĩa (một điểm trùng nhau không có phương xác định nên có thể xem như hướng về mọi phía), nhưng cần cẩn thận khi áp dụng tính chất bắc cầu: tính chất bắc cầu của quan hệ cùng hướng chỉ đúng cho các vector **khác $\vec{0}$** (nếu $\vec{b} = \vec{0}$ thì $\vec{a}$ và $\vec{c}$ có thể ngược hướng hoặc không cùng phương dù cả hai đều "cùng hướng với $\vec{0}$").

</details>

8. So sánh hai mệnh đề:
   - Mệnh đề (1): *"$\overrightarrow{AB} = \overrightarrow{DC}$"*
   - Mệnh đề (2): *"$AB = DC$ và $AB \parallel DC$"*
   Hai mệnh đề này có tương đương với nhau khi $A, B, C, D$ là $4$ đỉnh của một tứ giác lồi hay không?

<details markdown="1">
<summary>Đáp án</summary>

Nếu chỉ xét $AB = DC$ và $AB \parallel DC$, điều đó mới cho thấy $ABCD$ là hình bình hành *hoặc* là tứ giác tự cắt (hình thang chéo nếu đổi thứ tự $C, D$). Ngay cả khi $A, B, C, D$ là tứ giác lồi, $AB \parallel CD$ và $AB = CD$ có thể ứng với $ABCD$ là hình bình hành (lúc đó $\overrightarrow{AB} = \overrightarrow{DC}$) hoặc $ABDC$ là hình bình hành (lúc đó $\overrightarrow{AB} = \overrightarrow{CD}$). Do đó, đẳng thức vector $\overrightarrow{AB} = \overrightarrow{DC}$ **chặt chẽ hơn**, vừa khẳng định song song, bằng nhau, vừa khóa chặt đúng thứ tự hướng đỉnh của hình bình hành $ABCD$.

</details>

![Minh họa Bậc 4: Phân biệt thứ tự đỉnh giữa AB = DC và AB = CD]({{ site.baseurl }}/public/images/chapter37/ex_37_01_b4_order_matters.svg)

### Bậc 5: Khám phá mở rộng

9. Trên mặt phẳng, một vector $\vec{a}$ được xác định bởi độ dài và hướng của nó. Nếu ta đặt hệ trục tọa độ $Oxy$ vào mặt phẳng và chọn một điểm gốc $O$ cố định, mỗi vector $\vec{a}$ tương ứng duy nhất với một điểm $A$ sao cho $\overrightarrow{OA} = \vec{a}$. Vậy theo bạn, cần bao nhiêu con số để mô tả hoàn toàn một vector trên mặt phẳng $Oxy$ và trong không gian $Oxyz$?

10. Trong Vật lí lớp 10, đại lượng nào là **đại lượng vô hướng** (chỉ có độ lớn, như khối lượng, nhiệt độ, thời gian) và đại lượng nào là **đại lượng vector** (có cả hướng, như lực, vận tốc, gia tốc)? Thử kiểm tra xem **công cơ học** và **áp suất** thuộc loại nào!

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Cho $3$ điểm phân biệt $A, B, C$. Có thể lập được bao nhiêu vector khác $\vec{0}$ có điểm đầu và điểm cuối là $2$ trong $3$ điểm đó?

<details markdown="1">
<summary>Đáp án</summary>

Có $6$ vector: $\overrightarrow{AB}, \overrightarrow{BA}, \overrightarrow{AC}, \overrightarrow{CA}, \overrightarrow{BC}, \overrightarrow{CB}$.

</details>

**Bài tập 2 (Thông hiểu).** Cho hình vuông $ABCD$ cạnh $a$. Tính độ dài các vector $\overrightarrow{AB}$ và $\overrightarrow{AC}$.

<details markdown="1">
<summary>Đáp án</summary>

$\lvert \overrightarrow{AB} \rvert = a$; $\;\lvert \overrightarrow{AC} \rvert = AC = a\sqrt{2}$.

</details>

**Bài tập 3 (Vận dụng).** Cho tứ giác $ABCD$. Chứng minh rằng $\overrightarrow{AB} = \overrightarrow{DC}$ khi và chỉ khi $ABCD$ là hình bình hành (giả sử $A, B, C, D$ không thẳng hàng).

<details markdown="1">
<summary>Đáp án</summary>

$\overrightarrow{AB} = \overrightarrow{DC} \iff AB = DC$ và hai tia $AB, DC$ cùng hướng (tức $AB \parallel DC$ với $A, D$ cùng phía so với đường nối, không bị cắt chéo) $\iff$ tứ giác $ABCD$ có một cặp cạnh đối song song và bằng nhau $\iff ABCD$ là hình bình hành.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- **Vector** $\overrightarrow{AB}$ là đoạn thẳng có hướng từ $A$ đến $B$, có độ dài $\lvert \overrightarrow{AB} \rvert = AB$ và giá là đường thẳng $AB$.
- **Cùng phương:** giá song song hoặc trùng nhau (gồm *cùng hướng* hoặc *ngược hướng*).
- **Bằng nhau:** $\vec{a} = \vec{b} \iff$ cùng hướng **và** cùng độ dài ($\lvert \vec{a} \rvert = \lvert \vec{b} \rvert$).
- $\overrightarrow{AB} = \overrightarrow{DC}$ (với $A, B, C, D$ không thẳng hàng) $\iff ABCD$ là hình bình hành.

</div>
