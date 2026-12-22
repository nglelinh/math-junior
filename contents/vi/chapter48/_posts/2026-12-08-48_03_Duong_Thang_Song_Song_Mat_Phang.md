---
layout: post
title: "Đường thẳng và mặt phẳng song song"
chapter: '48'
order: 3
lang: vi
categories:
- chapter48
lesson_type: required
excerpt: "Ba vị trí tương đối giữa đường thẳng và mặt phẳng, điều kiện để đường thẳng song song mặt phẳng và tính chất tìm giao tuyến."
---

Thanh xà ngang trên khung thành song song với mặt sân cỏ, dù không cắt mặt sân ở bất kì điểm nào. Để chứng minh một đường thẳng $d$ song song với cả một mặt phẳng $(P)$ rộng lớn vô tận, ta không cần kiểm tra từng điểm trên $(P)$ mà chỉ cần tìm đúng **một đường thẳng** nằm trong $(P)$ song song với $d$.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- nhận biết $3$ vị trí tương đối giữa đường thẳng và mặt phẳng (**nằm trong**, **cắt nhau**, **song song**) dựa vào số điểm chung;
- chứng minh đường thẳng song song với mặt phẳng bằng dấu hiệu $d \not\subset (P)$, $d' \subset (P)$, $d \parallel d'$;
- vận dụng tính chất chiều ngược lại để xác định giao tuyến song song và thiết diện song song với đường thẳng cho trước.

</div>

## Bài toán mở đầu

Trong một khu vườn có một bức tường phẳng $(P)$ và một thanh sắt thẳng $a$ đặt song song với bức tường. Khi thợ xây căng một tấm bạt phẳng $(Q)$ tựa vào thanh sắt $a$ và chạm vào bức tường $(P)$ tạo thành một vệt thẳng $b$, người thợ nhận thấy vệt $b$ trên tường lúc nào cũng chạy song song với thanh sắt $a$, bất kể tấm bạt nghiêng góc bao nhiêu độ!

Tại sao một đường thẳng $a$ song song với mặt phẳng $(P)$ lại ép mọi giao tuyến của các mặt phẳng chứa $a$ khi cắt $(P)$ đều phải song song với $a$?

**Câu hỏi:** Điều kiện cần và đủ để một đường thẳng song song với mặt phẳng là gì, và tính chất chiều ngược lại giúp ta giải quyết bài toán giao tuyến như thế nào?

## Trực giác và Khám phá

Xét số điểm chung giữa đường thẳng $d$ và mặt phẳng $(P)$:
- Nếu có từ $2$ điểm chung trở lên: cả đường thẳng $d$ nằm trọn trong $(P)$ ($d \subset (P)$).
- Nếu có đúng $1$ điểm chung: $d$ **cắt** $(P)$ tại điểm đó ($d \cap (P) = \{I\}$).
- Nếu không có điểm chung nào: $d$ **song song** với $(P)$ ($d \parallel (P)$).

Vì sao chỉ cần $d \not\subset (P)$ và tìm được một đường $d' \subset (P)$ sao cho $d \parallel d'$ là đủ kết luận $d \parallel (P)$? Vì hai đường thẳng song song $d$ và $d'$ nằm chung trong một mặt phẳng phụ $(Q)$. Giao tuyến của $(Q)$ với $(P)$ chính là $d'$. Nếu $d$ muốn cắt $(P)$ tại một điểm $M$ nào đó, thì $M$ vừa thuộc $(Q)$ vừa thuộc $(P)$ nên phải nằm trên giao tuyến $d'$, kéo theo $d$ cắt $d'$ — vô lí vì $d \parallel d'$!

Cũng chính lí luận đó cho ta chiều ngược lại cực kì lợi hại: nếu đã biết $a \parallel (P)$, thì bất kì mặt phẳng $(Q)$ nào chứa $a$ mà cắt $(P)$ theo giao tuyến $b$, giao tuyến $b$ đó **bắt buộc phải song song với $a$**!

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Vị trí tương đối của đường thẳng và mặt phẳng).** Cho đường thẳng $d$ và mặt phẳng $(P)$:

- **$d$ nằm trong $(P)$** ($d \subset (P)$) nếu $d$ và $(P)$ có từ hai điểm chung trở lên (vô số điểm chung).
- **$d$ cắt $(P)$** ($d \cap (P) = \{M\}$) nếu $d$ và $(P)$ có đúng một điểm chung.
- **$d$ song song với $(P)$** ($d \parallel (P)$) nếu $d$ và $(P)$ không có điểm chung nào.
</div>

<figure style="text-align:center;margin:1.1rem 0;">
  <img src="{{ '/public/images/chapter48/48_03_duong_song_song_mat.svg' | relative_url }}" alt="Đường thẳng d song song mặt phẳng P" style="max-width:410px;width:100%;height:auto;border:1px solid #e2e8f0;border-radius:8px;">
</figure>

<div class="textbook-theorem" markdown="1">
**Định lí 1 (Dấu hiệu đường thẳng song song với mặt phẳng).** Nếu đường thẳng $d$ không nằm trong mặt phẳng $(P)$ và $d$ **song song** với một đường thẳng $d'$ nằm trong $(P)$ thì $d$ **song song** với $(P)$:

$$\begin{cases} d \not\subset (P) \\ d' \subset (P) \\ d \parallel d' \end{cases} \implies d \parallel (P).$$
</div>

<div class="textbook-theorem" markdown="1">
**Định lí 2 (Tính chất giao tuyến song song).** Cho đường thẳng $a$ song song với mặt phẳng $(P)$. Nếu mặt phẳng $(Q)$ chứa $a$ và cắt $(P)$ theo giao tuyến $b$ thì **$b \parallel a$**.
</div>

<div class="textbook-statement" markdown="1">
**Hệ quả (Hai mặt phẳng cùng song song một đường thẳng).** Nếu hai mặt phẳng phân biệt $(P)$ và $(Q)$ cắt nhau theo giao tuyến $\Delta$ và cùng song song với một đường thẳng $a$ thì giao tuyến $\Delta$ cũng **song song với $a$** ($\Delta \parallel a$).
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Hai lỗi sai hay mất điểm khi chứng minh $d \parallel (P)$!**

1. **Quên ghi điều kiện $d \not\subset (P)$:** Theo định lí, đường thẳng $d$ phải **không nằm trong** $(P)$. Nếu thiếu ý $d \not\subset (P)$, $d$ có thể trùng hoặc nằm ngay bên trong $(P)$ mà vẫn song song với một đường $d' \subset (P)$!
2. **Ngộ nhận $a \parallel (P)$ và $b \subset (P) \implies a \parallel b$:** Sai! Nếu $a \parallel (P)$ thì mọi đường thẳng $b$ nằm trong $(P)$ không cắt $a$, nhưng chúng có thể **song song** hoặc **chéo nhau** với $a$. Chỉ khi $b$ là giao tuyến của $(P)$ với một mặt phẳng chứa $a$ thì mới chắc chắn $a \parallel b$.
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Chứng minh đường thẳng song song mặt phẳng qua đường trung bình).** Cho tứ diện $ABCD$, gọi $M, N$ lần lượt là trung điểm của $AB$ và $AC$. Chứng minh $MN \parallel (BCD)$.

**Lời giải.**
- Trong $\triangle ABC$, $M$ là trung điểm $AB$ và $N$ là trung điểm $AC$, nên $MN$ là đường trung bình $\implies MN \parallel BC$.
- Ta có:
  - $MN \not\subset (BCD)$ (vì $A, B, C, D$ không đồng phẳng nên $M, N \notin (BCD)$);
  - $BC \subset (BCD)$;
  - $MN \parallel BC$.
- Vậy $MN \parallel (BCD)$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Dùng trọng tâm tam giác chứng minh song song mặt phẳng).** Cho hình chóp $S.ABCD$ có đáy $ABCD$ là hình bình hành tâm $O$. Gọi $G$ là trọng tâm của $\triangle SAB$ và $E$ là điểm thuộc cạnh $AD$ sao cho $AD = 3AE$. Chứng minh $GE \parallel (SCD)$.

**Lời giải.**
- Gọi $M$ là trung điểm của $AB$. Vì $G$ là trọng tâm $\triangle SAB$ nên $G \in SM$ và $\dfrac{MG}{MS} = \dfrac{1}{3}$.
- Trong mặt phẳng đáy $(ABCD)$, xét giao điểm $P$ của $ME$ và $CD$:
  - Vì $AM \parallel CD$ (và $AM = \dfrac{1}{2}AB = \dfrac{1}{2}CD$), xét $\triangle EAM$ và $\triangle EDP$: $\widehat{EAM} = \widehat{EDP}$ (so le trong), $\widehat{AEM} = \widehat{DEP}$ (đối đỉnh), nên $\triangle EAM \backsim \triangle EDP$ (g.g).
  - Suy ra $\dfrac{EM}{EP} = \dfrac{EA}{ED} = \dfrac{1}{2}$ (vì $AD = 3AE \implies ED = 2AE$).
  - Vậy $\dfrac{EM}{MP} = \dfrac{1}{1 + 2} = \dfrac{1}{3}$!
- Xét $\triangle SMP$ có $\dfrac{MG}{MS} = \dfrac{1}{3}$ và $\dfrac{ME}{MP} = \dfrac{1}{3}$ (hoặc $\dfrac{MG}{GS} = \dfrac{ME}{EP} = \dfrac{1}{2}$). Theo định lí Thalès đảo, $GE \parallel SP$.
- Vì $GE \not\subset (SCD)$, $SP \subset (SCD)$ (do $P \in CD$) và $GE \parallel SP$, nên $GE \parallel (SCD)$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Dùng tính chất giao tuyến tìm thiết diện song song).** Cho hình chóp $S.ABCD$ có đáy $ABCD$ là hình thang ($AB \parallel CD$, $AB > CD$). Mặt phẳng $(P)$ đi qua trung điểm $M$ của cạnh $BC$ và song song với cả $AB$ và $SC$. Tìm thiết diện của hình chóp cắt bởi $(P)$.

**Lời giải.**
- Trong mặt phẳng đáy $(ABCD)$ chứa $M$ và $AB$: vì $AB \parallel (P)$ nên giao tuyến của $(P)$ và $(ABCD)$ là đường thẳng qua $M$ song song với $AB$, cắt $AD$ tại $N$ (vì $AB \parallel CD$ và $M$ là trung điểm $BC$ nên $N$ là trung điểm $AD$, $MN \parallel AB \parallel CD$).
- Trong mặt phẳng $(SBC)$ chứa $M$ và $SC$: vì $SC \parallel (P)$ nên giao tuyến của $(P)$ và $(SBC)$ là đường thẳng qua $M$ song song với $SC$, cắt $SB$ tại $P$ ($P$ là trung điểm $SB$).
- Trong mặt phẳng $(SAB)$ chứa $P$ và $AB$: vì $AB \parallel (P)$ nên giao tuyến của $(P)$ và $(SAB)$ là đường thẳng qua $P$ song song với $AB$, cắt $SA$ tại $Q$ ($Q$ là trung điểm $SA$).
- Nối $Q$ với $N$ ta được giao tuyến $QN$ của $(P)$ và $(SAD)$.
- Vậy thiết diện là tứ giác $MNPQ$ (có $MN \parallel PQ$, là **hình thang**).
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4 (Hệ quả hai mặt phẳng cùng song song một đường thẳng).** Cho tứ diện $ABCD$. Gọi $M, N$ lần lượt là trung điểm của $AB$ và $AC$. Mặt phẳng $(\alpha)$ chứa $MN$ và cắt hai cạnh $BD, CD$ lần lượt tại $P$ và $Q$. Chứng minh $PQ \parallel BC$.

**Lời giải.**
- Trong $\triangle ABC$, $MN$ là đường trung bình nên $MN \parallel BC$.
- Suy ra $BC \parallel (\alpha)$ (vì $BC \not\subset (\alpha)$ và $MN \subset (\alpha)$).
- Mặt phẳng $(BCD)$ chứa $BC$ và cắt $(\alpha)$ theo giao tuyến $PQ$.
- Theo Định lí 2, giao tuyến $PQ$ phải song song với $BC$ ($PQ \parallel BC$).
</div>

## Ứng dụng

- **Xây dựng khung kèo mái nhà và cầu đường:** Khi lắp đặt các xà gồ thép song song với mặt sàn (hoặc mặt đường), kĩ sư chỉ cần căn chỉnh thanh xà gồ song song với đúng một đường chuẩn đã vạch sẵn trên mặt sàn là toàn bộ thanh xà gồ sẽ giữ độ cao đều nhau so với mặt sàn.
- **Kĩ thuật cắt gọt khối gỗ theo đường dẫn song song:** Trong xưởng mộc, khi cần xẻ một mặt phẳng song song với cạnh bàn gỗ, thợ mộc áp thước dẫn song song với cạnh đó; vết cưa trên mặt bàn tự động tạo thành giao tuyến song song chuẩn xác.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

![Minh họa chứng minh đường thẳng IJ song song mặt phẳng (ABCD)]({{ site.baseurl }}/public/images/chapter48/ex_48_03_line_parallel_plane.svg)

Cho hình chóp $S.ABCD$ có đáy $ABCD$ là hình bình hành. Gọi $I, J$ lần lượt là trung điểm của $SA$ và $SB$. Chứng minh $IJ \parallel (ABCD)$.

<details markdown="1">
<summary>Đáp án</summary>

- Trong $\triangle SAB$, $IJ$ là đường trung bình nên $IJ \parallel AB$.
- Ta có $IJ \not\subset (ABCD)$, $AB \subset (ABCD)$ và $IJ \parallel AB$.
- Vậy $IJ \parallel (ABCD)$.

</details>

### Bậc 2: Hiểu khái niệm

Cho đường thẳng $a \parallel (P)$ và đường thẳng $b \subset (P)$. Hỏi $a$ và $b$ có nhất thiết song song với nhau không? Lấy một ví dụ minh họa ngay trong hình hộp chữ nhật $ABCD.A'B'C'D'$.

<details markdown="1">
<summary>Đáp án</summary>

**Không nhất thiết song song** — chúng có thể **chéo nhau**.
Ví dụ trong hình hộp chữ nhật $ABCD.A'B'C'D'$: cạnh $A'B' \parallel (ABCD)$ và cạnh $BC \subset (ABCD)$, nhưng $A'B'$ và $BC$ **chéo nhau**.

</details>

### Bậc 3: Phân tích và Chứng minh

![Minh họa hai hình bình hành không đồng phẳng và OO' song song (ADF)]({{ site.baseurl }}/public/images/chapter48/ex_48_03_two_parallelograms.svg)

Cho hai hình bình hành $ABCD$ và $ABEF$ không cùng nằm trong một mặt phẳng. Gọi $O, O'$ lần lượt là tâm của $ABCD$ và $ABEF$. Chứng minh $OO' \parallel (ADF)$ và $OO' \parallel (BCE)$.

<details markdown="1">
<summary>Đáp án</summary>

- Vì $O$ là tâm hình bình hành $ABCD$ nên $O$ là trung điểm của $BD$; vì $O'$ là tâm hình bình hành $ABEF$ nên $O'$ là trung điểm của $BF$.
- Trong $\triangle BDF$, $OO'$ là đường trung bình nên $OO' \parallel DF$.
  Ta có $OO' \not\subset (ADF)$, $DF \subset (ADF)$ và $OO' \parallel DF$, nên **$OO' \parallel (ADF)$**.
- Tương tự, $O$ là trung điểm $AC$ và $O'$ là trung điểm $AE$ nên trong $\triangle ACE$, $OO'$ là đường trung bình $\implies OO' \parallel CE$.
  Do $OO' \not\subset (BCE)$ và $CE \subset (BCE)$ nên **$OO' \parallel (BCE)$**.

</details>

### Bậc 4: So sánh và Tư duy phản biện

Khi tìm thiết diện của hình chóp $S.ABCD$ cắt bởi mặt phẳng $(P)$ đi qua $M$ và **song song** với một đường thẳng $d$ cho trước, vì sao bước đầu tiên luôn là tìm một mặt phẳng của hình chóp có chứa (hoặc song song sẵn) với $d$ và chứa điểm $M$?

<details markdown="1">
<summary>Đáp án</summary>

Theo Định lí 2, nếu mặt phẳng phụ $(Q)$ **chứa $d$** và có sẵn điểm chung $M$ với $(P)$, thì giao tuyến của $(P)$ và $(Q)$ lập tức xác định được là đường thẳng qua $M$ song song với $d$. Nếu $(Q)$ không chứa $d$ (cũng không song song với $d$), ta không áp dụng trực tiếp được Định lí 2 để kẻ đường song song ngay!

</details>

### Bậc 5: Khám phá mở rộng

Cho hai đường thẳng chéo nhau $a$ và $b$. Có tồn tại hay không một mặt phẳng $(P)$ vừa chứa $a$ lại vừa song song với $b$? Hãy thử dựng mặt phẳng $(P)$ đó bằng cách lấy một điểm $M \in a$ rồi kẻ đường thẳng $b'$ qua $M$ song song với $b$! Có bao nhiêu mặt phẳng $(P)$ như vậy?

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Cho hình chóp $S.ABCD$ có đáy $ABCD$ là hình bình hành. Đường thẳng $AD$ song song với mặt phẳng nào chứa cạnh bên $SB, SC$?

<details markdown="1">
<summary>Đáp án</summary>

Vì $AD \parallel BC$ và $BC \subset (SBC)$, $AD \not\subset (SBC)$, nên **$AD \parallel (SBC)$**.

</details>

**Bài tập 2 (Thông hiểu).** Cho hình chóp $S.ABCD$ đáy hình bình hành $ABCD$, tâm $O$. Gọi $M$ là trung điểm $SC$. Chứng minh $SA \parallel (MBD)$.

<details markdown="1">
<summary>Đáp án</summary>

Trong $\triangle SAC$, $O$ là trung điểm $AC$ và $M$ là trung điểm $SC$, nên $OM$ là đường trung bình $\implies OM \parallel SA$.
Vì $OM \subset (MBD)$ và $SA \not\subset (MBD)$ nên $SA \parallel (MBD)$.

</details>

**Bài tập 3 (Vận dụng).** Cho tứ diện $ABCD$. Mặt phẳng $(P)$ qua trung điểm $M$ của $AB$ và song song với cả $AC$ và $BD$, cắt $BC, CD, DA$ lần lượt tại $N, P, Q$. Tứ giác $MNPQ$ là hình gì?

<details markdown="1">
<summary>Đáp án</summary>

- Vì $AC \parallel (P)$ nên giao tuyến của $(ABC)$ và $(P)$ là $MN \parallel AC$; tương tự giao tuyến của $(ADC)$ và $(P)$ là $PQ \parallel AC \implies MN \parallel PQ$.
- Tương tự $BD \parallel (P)$ nên $MQ \parallel BD$ và $NP \parallel BD \implies MQ \parallel NP$.
Vậy tứ giác $MNPQ$ là **hình bình hành** (thực chất là hình bình hành với các đỉnh là trung điểm các cạnh!).

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- **Dấu hiệu $d \parallel (P)$:** $d \not\subset (P)$, $d' \subset (P)$ và $d \parallel d'$.
- **Tính chất giao tuyến:** Nếu $a \parallel (P)$ và $(Q) \supset a$ cắt $(P)$ theo giao tuyến $b$ thì $b \parallel a$.
- Nếu hai mặt phẳng cắt nhau cùng song song với đường thẳng $a$ thì giao tuyến của chúng cũng song song với $a$.

</div>
