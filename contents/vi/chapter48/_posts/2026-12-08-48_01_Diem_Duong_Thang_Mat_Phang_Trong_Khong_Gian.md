---
layout: post
title: "Điểm, đường thẳng và mặt phẳng trong không gian"
chapter: '48'
order: 1
lang: vi
categories:
- chapter48
lesson_type: required
excerpt: "Các tính chất thừa nhận của hình học không gian, cách xác định một mặt phẳng, hình chóp, tứ diện và phương pháp tìm giao tuyến, giao điểm."
---

Bước ra khỏi trang giấy phẳng hai chiều, hai đường thẳng không song song chưa chắc đã cắt nhau — chúng có thể **chéo nhau** như hai cây cầu vượt khác độ cao! Để vẽ hình và suy luận chính xác trong không gian ba chiều, ta cần nắm vững các tính chất thừa nhận nền tảng, cách xác định một mặt phẳng và hai bài toán chính: tìm **giao tuyến** hai mặt phẳng và tìm **giao điểm** của đường thẳng với mặt phẳng.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- nắm vững các tính chất thừa nhận và $3$ cách xác định duy nhất một mặt phẳng;
- nhận biết **hình chóp**, **tứ diện** và phân biệt đúng các đường đồng phẳng với các đường không đồng phẳng;
- vận dụng thành thạo phương pháp tìm **giao tuyến của hai mặt phẳng** và **giao điểm của đường thẳng với mặt phẳng**;
- xác định **thiết diện** (mặt cắt) đơn giản của hình chóp hoặc tứ diện khi bị một mặt phẳng cắt qua.

</div>

## Bài toán mở đầu

Một chiếc bàn ba chân đặt trên nền sân gồ ghề luôn đứng vững chãi không bao giờ bị cập kênh, trong khi chiếc bàn bốn chân thường xuyên bị khập khiễng nếu một chân ngắn hơn hoặc nền nhà hơi nghiêng. Tương tự, khi cắt một khối chóp pha lê bằng một nhát dao phẳng, vết cắt trên bốn mặt bên khép kín thành một đa giác gọi là **thiết diện**.

Vì sao chỉ $3$ đầu chân bàn không thẳng hàng đã "khoá chặt" được một mặt phẳng duy nhất, còn $4$ đầu chân bàn lại có thể không cùng nằm trên một mặt phẳng?

**Câu hỏi:** Một mặt phẳng được xác định bởi những điều kiện nào, và làm sao tìm chính xác giao tuyến của hai mặt phẳng cũng như giao điểm của đường thẳng với mặt phẳng?

## Trực giác và Khám phá

Trong không gian ba chiều, mặt phẳng giống như một tấm kính phẳng vô hạn và mỏng tuyệt đối:
- Nếu chỉ có $2$ điểm $A, B$, bạn có thể xoay tấm kính quanh thanh trục $AB$ như cánh cửa quay bản lề — có **vô số** mặt phẳng đi qua $A$ và $B$.
- Nhưng chỉ cần thêm một điểm $C$ thứ ba không nằm trên đường thẳng $AB$, tấm kính lập tức bị giữ cố định! Đó chính là lí do chiếc bàn $3$ chân hay giá đỡ máy ảnh $3$ chân không bao giờ bị cập kênh.

Cũng từ hình ảnh hai tấm kính phẳng cắt nhau, vết giao nhau của hai tấm kính luôn là một **đường thẳng** (gọi là **giao tuyến**). Vì một đường thẳng hoàn toàn xác định khi biết $2$ điểm phân biệt, muốn tìm giao tuyến của $(P)$ và $(Q)$, ta chỉ cần săn đúng **$2$ điểm chung phân biệt** của chúng rồi nối lại!

Hãy quan sát hình chóp tứ giác xoay mượt trong không gian 3D dưới đây và bật/tắt mặt phẳng cắt màu vàng để hình dung giao tuyến với bốn mặt bên:

{% include interactive-frame.html path="interactives/chapter48/space-geometry-3d.html" title="Minh hoạ: Hình chóp 3D xoay và thiết diện" description="Xoay hình chóp tứ giác S.ABCD trong không gian 3D và xem thiết diện cắt bởi mặt phẳng." height="450px" %}

## Định nghĩa và Kết quả chính

<div class="textbook-statement" markdown="1">
**Tính chất 1 (Các tính chất thừa nhận và cách xác định mặt phẳng).**

- Có một và chỉ một đường thẳng đi qua hai điểm phân biệt.
- Nếu một đường thẳng có hai điểm phân biệt thuộc một mặt phẳng thì mọi điểm của đường thẳng đều thuộc mặt phẳng đó ($d \subset (P)$).
- Nếu hai mặt phẳng phân biệt có một điểm chung thì chúng có một đường thẳng chung duy nhất chứa tất cả các điểm chung của hai mặt phẳng đó (**giao tuyến**).
- **Ba cách xác định duy nhất một mặt phẳng:**
  1. Ba điểm không thẳng hàng;
  2. Một đường thẳng và một điểm không thuộc đường thẳng đó;
  3. Hai đường thẳng cắt nhau.
</div>

<figure style="text-align:center;margin:1.1rem 0;">
  <img src="{{ '/public/images/chapter48/48_01_mat_phang_khong_gian.svg' | relative_url }}" alt="Mặt phẳng P chứa đường thẳng a và cắt d tại M" style="max-width:410px;width:100%;height:auto;border:1px solid #e2e8f0;border-radius:8px;">
</figure>

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Hình chóp và Tứ diện).**

- **Hình chóp $S.A_1 A_2 \dots A_n$:** Có đáy là đa giác $A_1 A_2 \dots A_n$ và các mặt bên là các tam giác có chung đỉnh $S$.
- **Tứ diện $ABCD$:** Là hình chóp tam giác (có $4$ đỉnh không đồng phẳng, $4$ mặt đều là tam giác và $6$ cạnh).
</div>

<div class="textbook-statement" markdown="1">
**Phương pháp giải hai bài toán cơ bản:**

1. **Tìm giao tuyến $(P) \cap (Q)$:** Tìm **hai điểm chung phân biệt** $M, N$ của $(P)$ và $(Q)$. Khi đó $(P) \cap (Q) = MN$.
2. **Tìm giao điểm $d \cap (P)$:** Chọn một **mặt phẳng phụ** $(Q)$ chứa $d$, tìm giao tuyến $\Delta = (P) \cap (Q)$; khi đó giao điểm $I = d \cap \Delta$ (trong mặt phẳng $(Q)$) chính là $d \cap (P)$.
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Lỗi sai kinh điển: Cho hai đường thẳng cắt nhau khi chúng KHÔNG đồng phẳng!**

Khi vẽ hình trên giấy phẳng, nhiều bạn thấy hai đoạn thẳng vẽ cắt nhau trên mặt giấy (như $SA$ và $BC$ trong hình chóp $S.ABCD$) liền đặt tên giao điểm $E = SA \cap BC$. **Sai hoàn toàn!** Hai đường thẳng chỉ cắt nhau được nếu chúng **cùng nằm trong một mặt phẳng** (ví dụ $AB$ và $CD$ cùng nằm trong mặt phẳng đáy $(ABCD)$, hoặc $AM$ và $BN$ cùng nằm trong mặt phẳng $(ABC)$).
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Tìm giao tuyến hai mặt bên hình chóp).** Cho hình chóp $S.ABCD$ có đáy $ABCD$ là tứ giác với hai cạnh đối $AB$ và $CD$ không song song. Tìm giao tuyến của $(SAB)$ và $(SCD)$.

**Lời giải.**
- Điểm chung thứ nhất của $(SAB)$ và $(SCD)$ là đỉnh **$S$**.
- Trong mặt phẳng đáy $(ABCD)$, hai đường thẳng $AB$ và $CD$ không song song nên cắt nhau tại một điểm $E$.
- Vì $E \in AB \subset (SAB)$ và $E \in CD \subset (SCD)$ nên $E$ là điểm chung thứ hai của hai mặt phẳng.
- Vậy $(SAB) \cap (SCD) = SE$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Tìm giao điểm đường thẳng và mặt phẳng).** Cho hình chóp $S.ABCD$ có đáy $ABCD$ là hình bình hành. Gọi $M$ là trung điểm của cạnh $SC$. Tìm giao điểm $I$ của đường thẳng $AM$ và mặt phẳng $(SBD)$.

**Lời giải.**
- Chọn mặt phẳng phụ $(SAC)$ chứa đường thẳng $AM$.
- Tìm giao tuyến của $(SAC)$ và $(SBD)$:
  - Điểm chung thứ nhất là $S$.
  - Trong mặt phẳng đáy $(ABCD)$, gọi $O = AC \cap BD$. Vì $O \in AC \subset (SAC)$ và $O \in BD \subset (SBD)$ nên $O$ là điểm chung thứ hai.
  - Suy ra $(SAC) \cap (SBD) = SO$.
- Trong mặt phẳng $(SAC)$, hai đường thẳng $AM$ và $SO$ không song song (chúng là hai đường trung tuyến của $\triangle SAC$) nên cắt nhau tại một điểm $I$.
- Vì $I \in SO \subset (SBD)$ nên $I = AM \cap (SBD)$. *(Thực chất $I$ chính là trọng tâm của $\triangle SAC$.)*
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Chứng minh ba điểm thẳng hàng nhờ giao tuyến).** Cho tứ diện $ABCD$. Trên các cạnh $AB, AC$ lần lượt lấy các điểm $M, N$ sao cho $AM = \dfrac{1}{2}AB$ và $AN = \dfrac{2}{3}AC$. Trên cạnh $AD$ lấy điểm $P$ sao cho $AP = \dfrac{1}{3}AD$. Gọi $E = MN \cap BC$, $F = NP \cap CD$ và $K = MP \cap BD$. Chứng minh ba điểm $E, F, K$ thẳng hàng.

**Lời giải.**
- Ta kiểm tra các giao điểm đều tồn tại hợp lệ: trong $(ABC)$ có $\dfrac{AM}{AB} = \dfrac{1}{2} \ne \dfrac{2}{3} = \dfrac{AN}{AC}$ nên $MN$ cắt $BC$ tại $E$; tương tự $NP$ cắt $CD$ tại $F$ trong $(ACD)$ và $MP$ cắt $BD$ tại $K$ trong $(ABD)$.
- Ta có $E \in MN \subset (MNP)$ và $E \in BC \subset (BCD)$, nên $E$ là điểm chung của hai mặt phẳng $(MNP)$ và $(BCD)$.
- Tương tự, $F \in NP \subset (MNP)$ và $F \in CD \subset (BCD)$; $K \in MP \subset (MNP)$ và $K \in BD \subset (BCD)$.
- Vậy cả ba điểm $E, F, K$ đều là điểm chung của hai mặt phẳng phân biệt $(MNP)$ và $(BCD)$, nên chúng cùng nằm trên **giao tuyến** của hai mặt phẳng này — tức là $E, F, K$ **thẳng hàng**.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4 (Tìm thiết diện của tứ diện).** Cho tứ diện $ABCD$. Gọi $M, N$ lần lượt là trung điểm của $AB$ và $AC$, điểm $P$ nằm trên cạnh $AD$ sao cho $AP = 2PD$. Xác định thiết diện của tứ diện $ABCD$ khi cắt bởi mặt phẳng $(MNP)$.

**Lời giải.**
- Thiết diện là đa giác tạo bởi các đoạn giao tuyến của $(MNP)$ với các mặt của tứ diện:
  - $(MNP) \cap (ABC) = MN$.
  - $(MNP) \cap (ACD) = NP$.
  - $(MNP) \cap (ABD) = MP$.
- Vì $M, N, P$ lần lượt nằm trên ba cạnh $AB, AC, AD$ xuất phát từ đỉnh $A$, ba đoạn thẳng $MN, NP, PM$ tạo thành một tam giác khép kín $\triangle MNP$ (không cắt mặt $(BCD)$).
- Vậy thiết diện cần tìm là **tam giác $MNP$**.
</div>

## Ứng dụng

- **Thiết kế kết cấu và giá đỡ 3 chân (Tripod):** Ba điểm không thẳng hàng xác định một mặt phẳng duy nhất giải thích vì sao kiềng 3 chân, giá vẽ, chân máy ảnh hay ghế đẩu 3 chân luôn tiếp xúc hoàn toàn với mặt đất bất kể địa hình lồi lõm.
- **Cắt lát 3D trong Y khoa (CT/MRI) và In 3D:** Khi máy quét CT cắt lớp cơ thể hay phần mềm in 3D (*slicer*) chia nhỏ mô hình 3D thành từng lớp mỏng, mỗi lớp chính là **thiết diện** của khối 3D với một mặt phẳng cắt!
- **Dựng phối cảnh kiến trúc:** Khi kiến trúc sư vẽ bóng của mái nhà lên tường, giao tuyến giữa mặt phẳng tia sáng và mặt phẳng bức tường giúp xác định ranh giới sáng – tối chính xác.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

![Minh họa hình chóp ngũ giác S.ABCDE]({{ site.baseurl }}/public/images/chapter48/ex_48_01_pentagonal_pyramid.svg)

Cho một hình chóp ngũ giác $S.ABCDE$ (đáy là ngũ giác $ABCDE$). Hỏi hình chóp này có tất cả bao nhiêu mặt, bao nhiêu cạnh và bao nhiêu đỉnh?

<details markdown="1">
<summary>Đáp án</summary>

- **Số mặt:** $1$ mặt đáy + $5$ mặt bên = **$6$ mặt**.
- **Số cạnh:** $5$ cạnh đáy + $5$ cạnh bên = **$10$ cạnh**.
- **Số đỉnh:** $5$ đỉnh đáy + $1$ đỉnh $S$ = **$6$ đỉnh**.

</details>

### Bậc 2: Hiểu khái niệm

Cho $5$ điểm $A, B, C, D, E$ trong không gian, trong đó không có $4$ điểm nào đồng phẳng. Có thể xác định được bao nhiêu mặt phẳng phân biệt đi qua $3$ trong $5$ điểm đó?

<details markdown="1">
<summary>Đáp án</summary>

Vì không có $4$ điểm nào đồng phẳng nên cũng không có $3$ điểm nào thẳng hàng (nếu $3$ điểm thẳng hàng thì cùng với điểm thứ tư sẽ đồng phẳng). Do đó cứ $3$ điểm bất kì xác định một mặt phẳng duy nhất, và không có hai bộ $3$ điểm nào trùng mặt phẳng nhau.
Số mặt phẳng là $C_5^3 = \dfrac{5 \cdot 4}{2} = 10$ mặt phẳng.

</details>

### Bậc 3: Phân tích và Chứng minh

![Minh họa tìm giao tuyến (ABM) và (SCD) trong hình chóp S.ABCD]({{ site.baseurl }}/public/images/chapter48/ex_48_01_plane_intersection.svg)

Cho hình chóp $S.ABCD$ có đáy $ABCD$ là tứ giác lồi ($AB$ không song song $CD$, $AD$ không song song $BC$). Gọi $M$ là một điểm thuộc cạnh $SC$ ($M \ne S, C$). Tìm giao điểm của đường thẳng $SD$ với mặt phẳng $(ABM)$.

<details markdown="1">
<summary>Đáp án</summary>

- Chọn mặt phẳng phụ $(SCD)$ chứa đường thẳng $SD$.
- Tìm giao tuyến của $(ABM)$ và $(SCD)$:
  - Điểm chung thứ nhất là $M$ (vì $M \in SC \subset (SCD)$).
  - Trong mặt phẳng đáy $(ABCD)$, gọi $E = AB \cap CD$. Khi đó $E \in AB \subset (ABM)$ và $E \in CD \subset (SCD)$, nên $E$ là điểm chung thứ hai.
  - Suy ra $(ABM) \cap (SCD) = ME$.
- Trong mặt phẳng $(SCD)$, đường thẳng $ME$ cắt $SD$ tại điểm $N$ (vì $M$ nằm trên $SC$ và $E$ nằm trên phần kéo dài của $CD$ nên $ME$ cắt cạnh $SD$ tại điểm $N$ nằm giữa $S$ và $D$).
- Vậy $N = SD \cap (ABM)$.

</details>

### Bậc 4: So sánh và Tư duy phản biện

Khi chứng minh ba điểm $M, N, P$ thẳng hàng trong không gian, bạn thấy hai cách:
- **Cách 1 (Hình học phẳng):** Ép $M, N, P$ vào cùng một mặt phẳng rồi dùng Menelaus, Thales hoặc tính chất hình bình hành.
- **Cách 2 (Hình học không gian):** Chỉ ra $M, N, P$ là $3$ điểm chung của hai mặt phẳng phân biệt $(P)$ và $(Q)$.

Khi nào Cách 2 tỏ ra vượt trội hơn hẳn so với Cách 1?

<details markdown="1">
<summary>Đáp án</summary>

Cách 2 vượt trội hơn hẳn khi ba điểm $M, N, P$ sinh ra từ **các giao điểm ở những mặt khác nhau của hình chóp/tứ diện** (như Ví dụ 3: $E = MN \cap BC$, $F = NP \cap CD$, $K = MP \cap BD$). Lúc đó việc tính tỉ lệ góc cạnh trên từng mặt rồi quy về một mặt phẳng phẳng duy nhất rất rối, còn chỉ ra cả $3$ điểm cùng thuộc hai mặt phẳng $(MNP)$ và $(BCD)$ chỉ mất $3$ dòng là kết luận ngay chúng nằm trên giao tuyến!

</details>

### Bậc 5: Khám phá mở rộng

Khi một mặt phẳng $(P)$ cắt một hình chóp tứ giác $S.ABCD$, thiết diện thu được có thể là tam giác hoặc tứ giác. Liệu thiết diện của hình chóp tứ giác $S.ABCD$ có bao giờ là **ngũ giác** ($5$ cạnh) không? Hãy giải thích dựa trên số mặt tối đa của hình chóp tứ giác mà $(P)$ có thể cắt qua!

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Cho $4$ điểm $A, B, C, D$ không cùng nằm trên một mặt phẳng (tạo thành tứ diện $ABCD$). Có thể xác định được bao nhiêu mặt phẳng từ $4$ điểm này?

<details markdown="1">
<summary>Đáp án</summary>

Cứ $3$ điểm không thẳng hàng xác định $1$ mặt phẳng: $C_4^3 = 4$ mặt phẳng (chính là $4$ mặt của tứ diện).

</details>

**Bài tập 2 (Thông hiểu).** Cho hình chóp $S.ABCD$ có đáy $ABCD$ là hình thang ($AB \parallel CD$). Giao tuyến của hai mặt phẳng $(SAC)$ và $(SBD)$ là đường thẳng nào?

<details markdown="1">
<summary>Đáp án</summary>

Điểm chung thứ nhất là $S$. Trong mặt phẳng đáy $(ABCD)$, gọi $O = AC \cap BD$. Khi đó $O$ là điểm chung thứ hai. Vậy giao tuyến là đường thẳng **$SO$**.

</details>

**Bài tập 3 (Vận dụng).** Cho tứ diện $ABCD$. Gọi $M$ là trung điểm của $AB$ và $N$ thuộc cạnh $AC$ sao cho $AN = \dfrac{1}{3}AC$. Tìm giao điểm của đường thẳng $MN$ với mặt phẳng $(BCD)$.

<details markdown="1">
<summary>Đáp án</summary>

Chọn mặt phẳng phụ $(ABC)$ chứa $MN$. Giao tuyến của $(ABC)$ và $(BCD)$ là đường thẳng $BC$.
Trong $(ABC)$, vì $\dfrac{AM}{AB} = \dfrac{1}{2} \neq \dfrac{1}{3} = \dfrac{AN}{AC}$ nên $MN$ không song song $BC$, do đó $MN$ cắt $BC$ tại một điểm $E$. Điểm $E$ chính là giao điểm $MN \cap (BCD)$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- Một mặt phẳng xác định duy nhất bởi: $3$ điểm không thẳng hàng; hoặc $1$ điểm và $1$ đường thẳng không đi qua nó; hoặc $2$ đường thẳng cắt nhau.
- **Tìm giao tuyến $(P) \cap (Q)$:** Tìm $2$ điểm chung phân biệt (chỉ cho hai đường cắt nhau khi chúng nằm trong cùng một mặt phẳng!).
- **Tìm giao điểm $d \cap (P)$:** Chọn mặt phẳng phụ $(Q) \supset d$, tìm $\Delta = (P) \cap (Q)$, giao điểm chính là $d \cap \Delta$.

</div>
