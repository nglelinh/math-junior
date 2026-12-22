---
layout: post
title: "Giải tam giác và ứng dụng đo đạc"
chapter: '36'
order: 3
lang: vi
categories:
- chapter36
lesson_type: required
excerpt: "Vận dụng định lí cosin và định lí sin giải tam giác thường và đo khoảng cách, chiều cao khi có vật cản."
---

Một ngọn núi nằm chắn giữa hai điểm $A$ và $B$, hoặc một toà tháp cao không tới chân được: không thể dựng tam giác vuông trực tiếp trên mặt đất, nhưng ta có thể lập một tam giác thường bất kì rồi dùng **định lí cosin** và **định lí sin** để tính chính xác khoảng cách mong muốn.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- thực hiện **giải tam giác** tổng quát trong $3$ trường hợp cơ bản (c.c.c, c.g.c, g.c.g);
- áp dụng lượng giác tam giác thường để giải quyết các bài toán **đo khoảng cách vượt vật cản** (hồ, đồi, sông) và **đo chiều cao công trình không tới chân**.

</div>

## Bài toán mở đầu

Giả sử bạn là kỹ sư trắc địa cần đo chính xác chiều cao $CD$ của một tháp cổ nằm trên một cù lao giữa sông, hoặc đo khoảng cách $AB$ xuyên qua một quả đồi đá. Bạn không thể lội sông căng thước dây tới chân tháp $C$, cũng không thể đi xuyên qua lòng núi từ $A$ sang $B$.

Trên thực tế, các kỹ sư chỉ cần chọn một đoạn thẳng cơ sở $AB$ dễ đo ngay trên mặt đất bằng phẳng, rồi đặt máy kinh vĩ tại $A$ và $B$ để đo các góc ngắm tới đỉnh tháp $D$ (hoặc hai đầu quả đồi). Từ những số đo góc và độ dài một cạnh đáy ấy, toàn bộ chiều cao hay khoảng cách tưởng chừng "bất khả thi" đều được tính ra nhờ kỹ thuật **giải tam giác**.

**Câu hỏi:** Tùy vào việc ta đo được $3$ cạnh, $2$ cạnh và $1$ góc, hay $1$ cạnh và $2$ góc, chiến lược phối hợp định lí Cosin và định lí Sin như thế nào để tìm toàn bộ các yếu tố còn lại của tam giác một cách nhanh và ít sai số nhất?

## Trực giác và Khám phá

**Giải tam giác** nghĩa là từ một số yếu tố cho trước (thường là $3$ yếu tố, trong đó có ít nhất $1$ cạnh), ta tính nốt tất cả các cạnh và các góc còn lại của tam giác đó. Tư duy chọn công cụ rất tự nhiên theo $3$ tình huống:
1. **Biết $3$ cạnh (c.c.c):** Không có góc nào, nên định lí Sin chưa dùng được ngay. Ta dùng **hệ quả định lí Cosin** tính hai góc, góc thứ ba lấy $180^\circ$ trừ đi.
2. **Biết $2$ cạnh và góc xen giữa (c.g.c):** Dùng **định lí Cosin** tìm ngay cạnh thứ ba đối diện với góc đã biết; sau đó chuyển về biết $3$ cạnh (hoặc dùng định lí Sin tính góc nhọn còn lại).
3. **Biết $1$ cạnh và $2$ góc (g.c.g):** Góc thứ ba tìm ngay bằng $180^\circ$ trừ tổng hai góc đã biết. Lúc này ta có đủ $1$ cạnh và góc đối diện, chỉ việc dùng **định lí Sin** để tìm hai cạnh còn lại!

Trong bài toán **đo chiều cao không tới chân** (hai điểm ngắm $A, B$ thẳng hàng với chân tháp $C$): bí quyết luôn là **giải tam giác xiên $\triangle ABD$ trước** bằng định lí Sin để tìm cạnh chung $BD$ (hoặc $AD$), sau đó mới hạ xuống tam giác vuông $\triangle BCD$ để tính $CD = BD \cdot \sin\widehat{CBD}$.

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Giải tam giác và góc nâng / góc hạ).**
- **Giải tam giác** là tìm các cạnh và các góc chưa biết của một tam giác khi biết một số yếu tố (cạnh, góc) ban đầu của tam giác đó.
- **Góc nâng** là góc hợp bởi tia ngắm từ mắt người quan sát hướng lên mục tiêu và phương nằm ngang. **Góc hạ** là góc hợp bởi tia ngắm hướng xuống mục tiêu và phương nằm ngang.
</div>

<div class="textbook-statement" markdown="1">
**Quy trình 1 (Chiến lược giải tam giác theo dữ kiện).**

| Dữ kiện đã biết | Bước 1 | Bước 2 |
| :--- | :--- | :--- |
| Ba cạnh ($a, b, c$) | Dùng Cosin tính $\cos A, \cos B \implies \widehat{A}, \widehat{B}$ | $\widehat{C} = 180^\circ - (\widehat{A} + \widehat{B})$ |
| Hai cạnh, góc xen giữa ($b, c, \widehat{A}$) | Dùng Cosin tính $a$ | Dùng Cosin (hoặc Sin) tính $\widehat{B}$, rồi $\widehat{C}$ |
| Một cạnh, hai góc ($a, \widehat{B}, \widehat{C}$) | $\widehat{A} = 180^\circ - (\widehat{B} + \widehat{C})$ | Dùng Sin tính $b = \dfrac{a\sin B}{\sin A},\; c = \dfrac{a\sin C}{\sin A}$ |
</div>

<div class="textbook-statement" markdown="1">
**Mô hình đo chiều cao không tới chân.** Cho $A, B, C$ thẳng hàng trên mặt đất ($B$ nằm giữa $A$ và $C$), biết $AB = d$, góc nâng tại $A$ là $\alpha$ và tại $B$ là $\beta$ ($\alpha < \beta$). Khi đó trong $\triangle ABD$ có $\widehat{ADB} = \beta - \alpha$, suy ra:

$$BD = \dfrac{d\sin\alpha}{\sin(\beta - \alpha)} \implies CD = BD\sin\beta = \dfrac{d\sin\alpha\sin\beta}{\sin(\beta - \alpha)}.$$
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Lỗi sai thường gặp cần tránh.**
1. **Làm tròn số quá sớm ở bước trung gian:** Ví dụ ở mô hình tháp cao, nếu làm tròn $\sin 15^\circ \approx 0{,}26$ ngay từ bước tính $BD$ thì sai số ở bước tính $CD$ có thể lên tới hàng mét. Hãy giữ nguyên biểu thức chính xác (hoặc lưu kết quả vào bộ nhớ máy tính) cho đến bước cuối cùng!
2. **Nhầm chế độ góc trên máy tính:** Luôn kiểm tra màn hình máy tính cầm tay đang ở chế độ **Độ (`D` / `Deg`)** chứ không phải Radian (`R`) hay Grad (`G`) trước khi bấm $\sin, \cos$.
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Đo khoảng cách có vật cản).** Hai người đứng tại $A$ và $B$ ở hai bên một quả đồi. Từ vị trí quan sát $C$, người ta đo được $CA = 120\text{ m}$, $CB = 150\text{ m}$ và góc $\widehat{ACB} = 60^\circ$. Tính khoảng cách $AB$ xuyên qua đồi.

*Lời giải.*
Áp dụng định lí Cosin cho $\triangle ABC$:

$$AB^2 = CA^2 + CB^2 - 2 \cdot CA \cdot CB \cdot \cos 60^\circ = 120^2 + 150^2 - 2 \cdot 120 \cdot 150 \cdot \dfrac{1}{2} = 14\,400 + 22\,500 - 18\,000 = 18\,900.$$

Suy ra $AB = \sqrt{18\,900} = 30\sqrt{21} \approx 137{,}48\text{ m}$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Đo chiều cao không tới được chân).** Để đo chiều cao $CD$ của một tháp cổ nằm trên đảo, người ta chọn hai điểm $A, B$ thẳng hàng với chân tháp $C$ trên bờ, cách nhau $AB = 50\text{ m}$. Từ $A$ nhìn đỉnh $D$ dưới góc nâng $30^\circ$, từ $B$ (gần tháp hơn) nhìn đỉnh $D$ dưới góc nâng $45^\circ$. Tính chiều cao $CD$.

*Lời giải.*
- Xét $\triangle ABD$: $\widehat{DAB} = 30^\circ$, $\widehat{ABD} = 180^\circ - 45^\circ = 135^\circ \implies \widehat{ADB} = 180^\circ - 30^\circ - 135^\circ = 15^\circ$.
- Định lí Sin trong $\triangle ABD$:

  $$\dfrac{BD}{\sin 30^\circ} = \dfrac{AB}{\sin 15^\circ} \implies BD = \dfrac{50 \cdot \sin 30^\circ}{\sin 15^\circ} \approx 96{,}59\text{ m}.$$

- Trong $\triangle BCD$ vuông tại $C$:

  $$CD = BD \cdot \sin 45^\circ = \dfrac{50 \cdot \sin 30^\circ \cdot \sin 45^\circ}{\sin 15^\circ} \approx 68{,}30\text{ m}.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Giải tam giác theo trường hợp c.c.c).** Giải tam giác $\triangle ABC$ biết $a = 7, b = 8, c = 5$ (làm tròn góc đến hàng phần trăm của độ).

*Lời giải.*
- Áp dụng hệ quả định lí Cosin:

  $$\cos A = \dfrac{b^2 + c^2 - a^2}{2bc} = \dfrac{64 + 25 - 49}{2 \cdot 8 \cdot 5} = \dfrac{40}{80} = \dfrac{1}{2} \implies \widehat{A} = 60^\circ.$$

  $$\cos B = \dfrac{a^2 + c^2 - b^2}{2ac} = \dfrac{49 + 25 - 64}{2 \cdot 7 \cdot 5} = \dfrac{10}{70} = \dfrac{1}{7} \implies \widehat{B} \approx 81{,}79^\circ.$$

- Suy ra $\widehat{C} = 180^\circ - 60^\circ - 81{,}79^\circ = 38{,}21^\circ$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4 (Giải tam giác theo trường hợp c.g.c).** Giải tam giác $\triangle ABC$ biết $b = 10, c = 6$ và $\widehat{A} = 120^\circ$.

*Lời giải.*
- Áp dụng định lí Cosin tìm $a$:

  $$a^2 = 10^2 + 6^2 - 2 \cdot 10 \cdot 6 \cdot \cos 120^\circ = 100 + 36 - 120\left(-\dfrac{1}{2}\right) = 196 \implies a = 14.$$

- Vì $\widehat{A} = 120^\circ$ đã là góc tù nên $\widehat{B}$ chắc chắn là góc nhọn. Áp dụng định lí Sin:

  $$\sin B = \dfrac{b\sin A}{a} = \dfrac{10 \cdot \dfrac{\sqrt{3}}{2}}{14} = \dfrac{5\sqrt{3}}{14} \approx 0{,}6186 \implies \widehat{B} \approx 38{,}21^\circ.$$

- Suy ra $\widehat{C} = 180^\circ - 120^\circ - 38{,}21^\circ = 21{,}79^\circ$.
</div>

## Ứng dụng

1. **Đo chiều rộng một khúc sông.** Để đo bề rộng $h$ của một con sông, kỹ sư chọn hai điểm $A, B$ cùng nằm trên một bờ sông cách nhau $AB = 80\text{ m}$ và chọn một cột mốc $C$ ở bờ bên kia. Đo được $\widehat{CAB} = 75^\circ$ và $\widehat{CBA} = 45^\circ$.
   - Tính góc đối diện $\widehat{C} = 180^\circ - 75^\circ - 45^\circ = 60^\circ$.
   - Dùng định lí Sin: $AC = \dfrac{AB \cdot \sin 45^\circ}{\sin 60^\circ} = \dfrac{80 \cdot \frac{\sqrt{2}}{2}}{\frac{\sqrt{3}}{2}} = \dfrac{80\sqrt{6}}{3} \approx 65{,}32\text{ m}$.
   - Chiều rộng khúc sông (đường cao hạ từ $C$ xuống $AB$) là: $h = AC \cdot \sin 75^\circ \approx 63{,}09\text{ m}$.

2. **Định vị tàu biển bằng phép đo tam giác (Triangulation).** Hai trạm hải đăng $A$ và $B$ trên bờ biển cách nhau một khoảng cố định cùng đo góc phương vị hướng về tín hiệu cầu cứu của một con tàu $C$ ngoài khơi. Nhờ giải $\triangle ABC$ (trường hợp g.c.g), lực lượng cứu hộ xác định được chính xác khoảng cách $AC, BC$ và toạ độ con tàu mà không cần ra khơi đo trực tiếp.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

1. Giải tam giác $\triangle ABC$ biết $b = 8, c = 3, \widehat{A} = 60^\circ$ (tính chính xác $a$ và làm tròn $\widehat{B}, \widehat{C}$ đến hàng phần trăm của độ).
2. Cho $\triangle ABC$ có $a = 12, \widehat{B} = 50^\circ, \widehat{C} = 70^\circ$. Tính độ dài cạnh $b$ (làm tròn đến hàng phần trăm).

![Minh họa Bậc 1: Giải tam giác trường hợp c.g.c và g.c.g]({{ site.baseurl }}/public/images/chapter36/ex_36_03_b1_solve_triangles.svg)

<details markdown="1">
<summary>Đáp án</summary>

1. $a^2 = 8^2 + 3^2 - 2\cdot 8\cdot 3 \cdot \cos 60^\circ = 64 + 9 - 24 = 49 \implies a = 7$.
   $\cos C = \dfrac{7^2 + 8^2 - 3^2}{2 \cdot 7 \cdot 8} = \dfrac{104}{112} = \dfrac{13}{14} \implies \widehat{C} \approx 21{,}79^\circ$, suy ra $\widehat{B} = 180^\circ - 60^\circ - 21{,}79^\circ = 98{,}21^\circ$.
2. $\widehat{A} = 180^\circ - 50^\circ - 70^\circ = 60^\circ$.
   Theo định lí Sin: $b = \dfrac{a\sin B}{\sin A} = \dfrac{12\sin 50^\circ}{\sin 60^\circ} \approx 10{,}61$.

</details>

### Bậc 2: Hiểu khái niệm

1. Một học sinh dùng máy đo góc tại hai điểm $A, B$ thẳng hàng với chân tháp $C$ ($AB = 40\text{ m}$), ghi được góc nâng tại $A$ là $35^\circ$ và góc nâng tại $B$ (gần tháp hơn) là $25^\circ$. Không cần tính toán, hãy chỉ ra lỗi sai trong số liệu ghi chép này.
2. Cho $\triangle ABC$ biết $a = 5, b = 10$ và $\widehat{A} = 30^\circ$. Có bao nhiêu tam giác thỏa mãn dữ kiện trên? (Gợi ý: tính $\sin B$ bằng định lí Sin).

![Minh họa Bậc 2: Góc nâng tăng khi tiến lại gần chân tháp]({{ site.baseurl }}/public/images/chapter36/ex_36_03_b2_elevation_error.svg)

<details markdown="1">
<summary>Đáp án</summary>

1. Càng đi lại gần chân tháp thì góc nâng phải **lớn hơn** ($\beta > \alpha$), không thể có chuyện ở xa ngắm góc $35^\circ$ mà lại gần chỉ còn $25^\circ$!
2. $\sin B = \dfrac{b\sin A}{a} = \dfrac{10 \cdot \sin 30^\circ}{5} = 1 \implies \widehat{B} = 90^\circ$ duy nhất (khi đó $\widehat{C} = 60^\circ$, $\triangle ABC$ vuông tại $B$). Có đúng $1$ tam giác thỏa mãn.

</details>

### Bậc 3: Phân tích và Chứng minh

1. Một chiếc tàu đánh cá xuất phát từ cảng $A$, đi theo hướng $N30^\circ E$ (lệch về phía Đông $30^\circ$ so với hướng Bắc) với vận tốc $12\text{ hải lí/giờ}$ trong $2$ giờ đến $B$, rồi chuyển hướng $S60^\circ E$ (lệch về phía Đông $60^\circ$ so với hướng Nam) với vận tốc $10\text{ hải lí/giờ}$ trong $1{,}5$ giờ đến $C$. Tính khoảng cách $AC$.
2. Chứng minh rằng trong mô hình đo chiều cao tháp $CD$ với hai điểm ngắm $A, B$ thẳng hàng ($AB = d$, góc nâng $\alpha < \beta$), khoảng cách từ điểm $B$ tới chân tháp $C$ là $BC = \dfrac{d\sin\alpha\cos\beta}{\sin(\beta - \alpha)}$.

![Minh họa Bậc 3: Hành trình tàu đánh cá và mô hình đo chiều cao tháp]({{ site.baseurl }}/public/images/chapter36/ex_36_03_b3_ship_and_tower.svg)

<details markdown="1">
<summary>Đáp án</summary>

1. $AB = 12 \cdot 2 = 24$ hải lí; $BC = 10 \cdot 1{,}5 = 15$ hải lí.
   Tại $B$, tia $BA$ đi theo hướng $S30^\circ W$ (lệch Tây $30^\circ$ so với hướng Nam), còn tia $BC$ đi theo hướng $S60^\circ E$ (lệch Đông $60^\circ$ so với hướng Nam). Vậy $\widehat{ABC} = 30^\circ + 60^\circ = 90^\circ$!
   Theo định lí Pythagore: $AC = \sqrt{24^2 + 15^2} = \sqrt{576 + 225} = \sqrt{801} \approx 28{,}30$ hải lí.
2. Từ $\triangle ABD$, $BD = \dfrac{d\sin\alpha}{\sin(\beta - \alpha)}$. Trong $\triangle BCD$ vuông tại $C$: $BC = BD\cos\beta = \dfrac{d\sin\alpha\cos\beta}{\sin(\beta - \alpha)}$.

</details>

### Bậc 4: So sánh và Tư duy phản biện

1. Trong Ví dụ 4 ($b = 10, c = 6, \widehat{A} = 120^\circ$), sau khi tìm được $a = 14$, tại sao ở bước tiếp theo ta có thể yên tâm dùng định lí Sin để tính $\widehat{B}$ mà không sợ nhầm sang góc tù $180^\circ - \widehat{B}$? Nếu đề bài cho $\widehat{A} = 30^\circ$ (nhọn) thì có dám làm vậy không?
2. Khi đo chiều cao một tòa nhà bằng giác kế đặt trên chân đế cao $1{,}5\text{ m}$, một bạn tính được $CD = 42\text{ m}$ từ các góc nâng đo được nhưng quên cộng thêm $1{,}5\text{ m}$. Kết quả thiếu hay thừa, và tại sao?

<details markdown="1">
<summary>Đáp án</summary>

1. Vì $\widehat{A} = 120^\circ$ đã là góc tù, một tam giác chỉ có tối đa $1$ góc tù nên $\widehat{B}$ và $\widehat{C}$ **bắt buộc phải nhọn** — do đó $\sin B$ cho duy nhất một nghiệm góc nhọn. Nếu $\widehat{A} = 30^\circ$ (nhọn), góc $\widehat{B}$ đối diện cạnh $b$ lớn hơn vẫn có khả năng là góc tù, nên ta phải dùng định lí Cosin hoặc kiểm tra điều kiện cạnh đối diện.
2. Kết quả bị **thiếu** $1{,}5\text{ m}$, vì tam giác giải được chỉ tính chiều cao tính từ tầm ngắm ngang của giác kế lên tới đỉnh tòa nhà, chưa tính phần chiều cao từ mặt đất lên tới ống ngắm của giác kế. Chiều cao thật là $42 + 1{,}5 = 43{,}5\text{ m}$.

</details>

### Bậc 5: Khám phá mở rộng

1. Nếu hai điểm quan sát $A$ và $B$ nằm **ở hai phía đối diện** của chân tháp $C$ (tức $C$ nằm giữa $A$ và $B$, $AB = d$) thay vì cùng một phía, công thức tính chiều cao $CD$ theo $d, \alpha, \beta$ sẽ thay đổi như thế nào?
2. Tìm hiểu cách ứng dụng GPS trên điện thoại định vị vị trí của bạn: thực chất GPS cần đo khoảng cách tới ít nhất mấy vệ tinh trong không gian 3D (tương tự bài toán giao điểm đường tròn/mặt cầu trong trắc địa)?

![Minh họa Bậc 4 & Bậc 5: Chân đế giác kế 1,5 m và hai điểm ngắm ở hai phía chân tháp]({{ site.baseurl }}/public/images/chapter36/ex_36_03_b4_theodolite_height.svg)

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Giải tam giác $\triangle ABC$ biết $\widehat{A} = 60^\circ, \widehat{B} = 45^\circ$ và $b = 10$. Tính cạnh $a$ (làm tròn đến hàng phần trăm).

<details>
<summary>Đáp án</summary>

$\widehat{C} = 180^\circ - 60^\circ - 45^\circ = 75^\circ$.
Theo định lí sin: $\dfrac{a}{\sin 60^\circ} = \dfrac{10}{\sin 45^\circ} \implies a = \dfrac{10 \cdot \frac{\sqrt{3}}{2}}{\frac{\sqrt{2}}{2}} = 5\sqrt{6} \approx 12{,}25$.

</details>

![Minh họa Luyện tập thêm: Hai tàu rời cảng lệch 60° và khu đất tam giác 100-120-140 m]({{ site.baseurl }}/public/images/chapter36/ex_36_03_lt_ships_and_land.svg)

**Bài tập 2 (Thông hiểu).** Hai chiếc tàu thuỷ cùng xuất phát từ cảng $O$ lúc $8$ giờ sáng. Tàu thứ nhất đi theo hướng thẳng với vận tốc $20\text{ hải lí/giờ}$, tàu thứ hai đi theo hướng lệch góc $60^\circ$ so với tàu thứ nhất với vận tốc $15\text{ hải lí/giờ}$. Hỏi lúc $10$ giờ sáng cùng ngày, hai tàu cách nhau bao xa?

<details>
<summary>Đáp án</summary>

Sau $2$ giờ: $OA = 40$ hải lí, $OB = 30$ hải lí, $\widehat{AOB} = 60^\circ$.
Định lí cosin: $AB = \sqrt{40^2 + 30^2 - 2 \cdot 40 \cdot 30 \cdot \cos 60^\circ} = \sqrt{1600 + 900 - 1200} = \sqrt{1300} \approx 36{,}06$ hải lí.

</details>

**Bài tập 3 (Vận dụng).** Một khu đất hình tam giác có các cạnh $100\text{ m}, 120\text{ m}, 140\text{ m}$. Tính diện tích khu đất đó (làm tròn đến $\text{m}^2$).

<details>
<summary>Đáp án</summary>

$p = \dfrac{100 + 120 + 140}{2} = 180\text{ m}$.
$S = \sqrt{180(180 - 100)(180 - 120)(180 - 140)} = \sqrt{180 \cdot 80 \cdot 60 \cdot 40} = \sqrt{34\,560\,000} \approx 5\,879\text{ m}^2$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Giải tam giác:** Chọn Cosin cho trường hợp (c.c.c) và (c.g.c); chọn Sin cho trường hợp (g.c.g).
- Với bài toán **đo chiều cao không tới chân** có $2$ điểm quan sát $A, B$ thẳng hàng: giải $\triangle ABD$ bằng định lí Sin để tìm cạnh chung $BD$, rồi đưa về tam giác vuông $\triangle BCD$ tính chiều cao $CD$.
- Luôn giữ số chính xác ở các bước trung gian và kiểm tra máy tính ở chế độ Độ (`Deg`).
</div>
