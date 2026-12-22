---
layout: post
title: "Hai đường thẳng song song trong không gian"
chapter: '48'
order: 2
lang: vi
categories:
- chapter48
lesson_type: required
excerpt: "Vị trí tương đối của hai đường thẳng trong không gian (cắt nhau, song song, chéo nhau) và định lí giao tuyến của ba mặt phẳng."
---

Trong mặt phẳng $2$ chiều, hai đường thẳng phân biệt không cắt nhau thì bắt buộc phải song song. Nhưng khi bước vào không gian $3$ chiều, hai đường thẳng không cắt nhau vẫn có thể **chéo nhau** — chúng chẳng bao giờ gặp nhau mà cũng không hề song song! Nhờ **định lí về giao tuyến của ba mặt phẳng**, ta có thể tìm nhanh giao tuyến song song mà không cần kéo dài hình ra ngoài khung vẽ.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- phân biệt $4$ vị trí tương đối của hai đường thẳng trong không gian: **trùng nhau**, **cắt nhau**, **song song** (đồng phẳng) và **chéo nhau** (không đồng phẳng);
- nắm vững tính chất bắc cầu của hai đường thẳng song song trong không gian;
- vận dụng **định lí về giao tuyến của ba mặt phẳng** để tìm giao tuyến song song và chứng minh ba đường thẳng đồng quy hoặc song song.

</div>

## Bài toán mở đầu

Trong một căn phòng hình hộp chữ nhật, mép tường thẳng đứng ở góc phòng và mép bàn ngang ở giữa phòng không hề cắt nhau, nhưng chúng cũng không song song với nhau (một đường dựng đứng, một đường nằm ngang). Trong khi đó, xét một hình chóp $S.ABCD$ có đáy $ABCD$ là hình bình hành: hai mặt bên đối diện $(SAB)$ và $(SCD)$ chỉ thấy chung nhau đúng một đỉnh $S$ trên hình vẽ, còn hai cạnh đáy $AB$ và $CD$ lại song song với nhau nên kéo dài mãi cũng không cắt nhau!

Vậy giao tuyến đi qua $S$ của hai mặt phẳng $(SAB)$ và $(SCD)$ sẽ hướng về phía nào?

**Câu hỏi:** Hai đường thẳng trong không gian có những vị trí tương đối nào, và khi hai mặt phẳng cắt nhau lần lượt chứa hai đường thẳng song song thì giao tuyến của chúng có đặc điểm gì?

## Trực giác và Khám phá

Để phân biệt bốn vị trí tương đối của hai đường thẳng $a$ và $b$ trong không gian, ta chỉ cần đặt hai câu hỏi theo thứ tự:
1. **Hai đường thẳng $a$ và $b$ có cùng nằm trong một mặt phẳng nào không (đồng phẳng)?**
   - Nếu **Không**: chúng **chéo nhau** (ví dụ hai cạnh đối diện $AB$ và $CD$ của một tứ diện $ABCD$).
   - Nếu **Có**: cả hai nằm trong cùng một mặt phẳng phẳng lìu, nên quay về đúng bài toán lớp 7: chúng có thể **cắt nhau** (1 điểm chung), **song song** (0 điểm chung) hoặc **trùng nhau** (vô số điểm chung).

Bây giờ, xét hình ảnh hai trang vở mở ra $(P)$ và $(Q)$ gặp nhau ở gáy vở (giao tuyến $d$). Nếu trên trang $(P)$ bạn kẻ một đường $a$ song song với đường $b$ trên trang $(Q)$, thì đường $a$ không thể cắt gáy vở $d$ được (vì nếu $a$ cắt $d$ tại một điểm, điểm đó thuộc $(Q)$ sẽ buộc $a$ và $b$ đồng phẳng mà lại cắt nhau hoặc chéo nhau!). Kết quả tất yếu: giao tuyến $d$ phải **song song** (hoặc trùng) với cả $a$ và $b$!

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Vị trí tương đối của hai đường thẳng trong không gian).** Cho hai đường thẳng $a$ và $b$ trong không gian:

- **Đồng phẳng:** Có một mặt phẳng chứa cả $a$ và $b$. Khi đó xảy ra $3$ trường hợp: **$a$ và $b$ trùng nhau**, **$a$ và $b$ cắt nhau** (có đúng $1$ điểm chung), hoặc **$a$ và $b$ song song** ($a \parallel b$: đồng phẳng và không có điểm chung).
- **Chéo nhau:** Không có mặt phẳng nào chứa cả $a$ và $b$.
</div>

<figure style="text-align:center;margin:1.1rem 0;">
  <img src="{{ '/public/images/chapter48/48_02_cheo_nhau_song_song.svg' | relative_url }}" alt="Hai đường thẳng song song và chéo nhau trong hình hộp" style="max-width:410px;width:100%;height:auto;border:1px solid #e2e8f0;border-radius:8px;">
</figure>

<div class="textbook-theorem" markdown="1">
**Tính chất 1 (Tiên đề Euclid & Tính chất bắc cầu).**

- Trong không gian, qua một điểm không nằm trên đường thẳng cho trước, có **một và chỉ một** đường thẳng song song với đường thẳng đã cho.
- Hai đường thẳng phân biệt cùng song song với đường thẳng thứ ba thì **song song với nhau** ($a \parallel c$ và $b \parallel c \implies a \parallel b$).
</div>

<div class="textbook-theorem" markdown="1">
**Định lí 1 (Về giao tuyến của ba mặt phẳng / Hệ quả giao tuyến song song).**

- Nếu ba mặt phẳng đôi một cắt nhau theo ba giao tuyến phân biệt thì ba giao tuyến ấy hoặc **đồng quy** (cùng đi qua một điểm), hoặc **đôi một song song**.
- **Hệ quả hay dùng nhất:** Nếu hai mặt phẳng phân biệt $(P)$ và $(Q)$ cắt nhau theo giao tuyến $d$, và lần lượt chứa hai đường thẳng song song $a \subset (P), b \subset (Q)$ ($a \parallel b$), thì giao tuyến $d$ **song song với cả $a$ và $b$** (hoặc trùng với một trong hai đường đó).
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Cẩn thận khi phân biệt "song song" và "chéo nhau"!**

1. **Không cắt nhau chưa chắc song song:** Trong không gian, $a \cap b = \varnothing$ có tới **hai** khả năng: $a \parallel b$ (nếu đồng phẳng) hoặc $a$ và $b$ chéo nhau (nếu không đồng phẳng). Để chứng minh $a \parallel b$, không được chỉ nói "không cắt nhau" mà phải dùng đường trung bình, định lí Thalès, cạnh đối hình bình hành, hoặc định lí giao tuyến song song!
2. **Hai đường thẳng phân biệt cùng vuông góc với một đường thẳng thứ ba chưa chắc song song:** Trong mặt phẳng thì đúng, nhưng trong không gian hai cạnh góc vuông $Ox, Oy$ cùng vuông góc với $Oz$ lại cắt nhau (hoặc hai đường chéo nhau vẫn có thể cùng vuông góc với một trục)!
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Tìm giao tuyến song song của hai mặt bên).** Cho hình chóp $S.ABCD$ có đáy $ABCD$ là hình bình hành. Tìm giao tuyến của hai mặt phẳng $(SAB)$ và $(SCD)$.

**Lời giải.**
- Điểm chung thứ nhất của $(SAB)$ và $(SCD)$ là đỉnh $S$.
- Mặt phẳng $(SAB)$ chứa $AB$, mặt phẳng $(SCD)$ chứa $CD$, và $AB \parallel CD$ (hai cạnh đối của hình bình hành $ABCD$).
- Theo hệ quả của định lí giao tuyến ba mặt phẳng, giao tuyến của $(SAB)$ và $(SCD)$ là đường thẳng $Sx$ đi qua $S$ và **song song với $AB$ và $CD$**.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Chứng minh hai đường thẳng chéo nhau bằng phản chứng).** Cho tứ diện $ABCD$. Gọi $M$ là trung điểm của $AB$ và $N$ là trung điểm của $CD$. Chứng minh hai đường thẳng $MN$ và $BC$ chéo nhau.

**Lời giải.**
- Giả sử ngược lại $MN$ và $BC$ không chéo nhau, tức là chúng đồng phẳng (cùng nằm trong một mặt phẳng $(P)$).
- Khi đó $M, N, B, C$ đều thuộc $(P)$.
- Vì $B, M \in (P)$ nên đường thẳng $BM$ (tức đường thẳng $AB$) nằm trong $(P) \implies A \in (P)$.
- Vì $C, N \in (P)$ nên đường thẳng $CN$ (tức đường thẳng $CD$) nằm trong $(P) \implies D \in (P)$.
- Suy ra cả $4$ điểm $A, B, C, D$ cùng thuộc mặt phẳng $(P)$ — mâu thuẫn với giả thiết $ABCD$ là tứ diện ($4$ điểm không đồng phẳng)!
- Vậy $MN$ và $BC$ **chéo nhau**.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Tìm thiết diện bằng giao tuyến song song).** Cho hình chóp $S.ABCD$ có đáy $ABCD$ là hình thang ($AB \parallel CD$, $AB > CD$). Gọi $M$ là trung điểm của $SA$. Tìm thiết diện của hình chóp cắt bởi mặt phẳng $(MCD)$.

**Lời giải.**
- Trong mặt phẳng $(SCD)$, có sẵn đoạn giao tuyến $MD$? Không, $M \in SA$ không nằm trong $(SCD)$; giao tuyến đầu tiên là $CD$ (thuộc mặt đáy $(ABCD)$) và $MD$ (thuộc mặt bên $(SAD)$).
- Ta tìm giao tuyến của $(MCD)$ với $(SAB)$: hai mặt phẳng này có điểm chung thứ nhất là $M$, lại lần lượt chứa $CD \subset (MCD)$ và $AB \subset (SAB)$ với $CD \parallel AB$.
- Do đó giao tuyến của $(MCD)$ và $(SAB)$ là đường thẳng qua $M$ song song với $AB$, cắt $SB$ tại điểm $N$ (vì $M$ là trung điểm $SA$ nên $N$ là trung điểm $SB$).
- Khép kín các đoạn giao tuyến trên bốn mặt: $MN \subset (SAB)$, $NC \subset (SBC)$, $CD \subset (ABCD)$, $DM \subset (SAD)$.
- Vậy thiết diện là tứ giác $MNCD$. Vì $MN \parallel AB \parallel CD$ và $MN = \dfrac{1}{2}AB$ (có thể khác $CD$) nên thiết diện $MNCD$ là **hình thang**.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4 (Tính chu vi thiết diện hình bình hành).** Cho tứ diện $ABCD$ có $AC = 10\text{ cm}$ và $BD = 14\text{ cm}$. Gọi $M, N, P, Q$ lần lượt là trung điểm của $AB, BC, CD, DA$. Chứng minh $MNPQ$ là hình bình hành và tính chu vi của $MNPQ$.

**Lời giải.**
- Trong $\triangle ABC$, $MN$ là đường trung bình nên $MN \parallel AC$ và $MN = \dfrac{1}{2}AC = 5\text{ cm}$.
- Trong $\triangle ADC$, $PQ$ là đường trung bình nên $PQ \parallel AC$ và $PQ = \dfrac{1}{2}AC = 5\text{ cm}$.
- Theo tính chất bắc cầu trong không gian, $MN \parallel PQ$ và $MN = PQ = 5\text{ cm}$.
- Do đó bốn điểm $M, N, P, Q$ đồng phẳng (nằm trên mặt phẳng chứa hai đường thẳng song song $MN$ và $PQ$) và tứ giác $MNPQ$ có một cặp cạnh đối vừa song song vừa bằng nhau nên là **hình bình hành**.
- Tương tự, $NP = MQ = \dfrac{1}{2}BD = 7\text{ cm}$.
- Chu vi hình bình hành $MNPQ$: $2(5 + 7) = 24\text{ cm}$.
</div>

## Ứng dụng

- **Kiến trúc cầu vượt và hệ thống giao thông nhiều tầng:** Hai tuyến đường trên hai tầng cầu vượt khác nhau là hình ảnh trực quan nhất của **hai đường thẳng chéo nhau** — cho phép dòng xe lưu thông liên tục mà không cần đèn đỏ giao cắt.
- **Thiết kế giàn không gian và kết cấu mái vòm:** Hệ thống thanh giằng thép trên mái nhà ga hoặc sân vận động tận dụng tính chất bắc cầu của song song để truyền lực đồng đều dọc theo các dầm chính song song nhau.
- **Dựng hình chiếu phối cảnh và đồ họa 3D:** Khi vẽ các cạnh song song của một toà nhà trên màn hình máy tính, phần mềm kiểm tra xem các cạnh có thực sự đồng phẳng hay chéo nhau trước khi áp dụng phép biến đổi cách nhìn.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

![Minh họa đường thẳng song song và chéo nhau trên hình lập phương]({{ site.baseurl }}/public/images/chapter48/ex_48_02_cube_parallel_skew.svg)

Cho hình lập phương $ABCD.A'B'C'D'$ có cạnh bằng $a$. Hãy kể tên:
1. $3$ đường thẳng song song với cạnh $AB$;
2. $2$ đường thẳng chéo nhau với cạnh $AB$.

<details markdown="1">
<summary>Đáp án</summary>

1. Ba đường thẳng song song với $AB$ là: **$CD$, $A'B'$, $C'D'$**.
2. Hai đường thẳng chéo nhau với $AB$ (chẳng hạn): **$CC'$, $DD'$, $A'D'$, $B'C'$** (chọn $2$ đường bất kì trong số này).

</details>

### Bậc 2: Hiểu khái niệm

Xét tính đúng/sai của phát biểu sau và giải thích: *"Trong không gian, hai đường thẳng không có điểm chung thì song song với nhau."*

<details markdown="1">
<summary>Đáp án</summary>

**Sai.** Trong không gian, hai đường thẳng không có điểm chung có thể **song song** (nếu đồng phẳng) hoặc **chéo nhau** (nếu không đồng phẳng). Cần bổ sung điều kiện "cùng nằm trong một mặt phẳng" thì phát biểu mới đúng.

</details>

### Bậc 3: Phân tích và Chứng minh

![Minh họa chứng minh tứ giác MNPQ là hình thang trong hình chóp]({{ site.baseurl }}/public/images/chapter48/ex_48_02_trapezoid_mnpq.svg)

Cho hình chóp $S.ABCD$ có đáy $ABCD$ là hình bình hành. Gọi $M, N$ lần lượt là trung điểm của $SA$ và $SD$; $P, Q$ lần lượt là trung điểm của $AB$ và $CD$. Chứng minh $MN \parallel PQ$ và cho biết tứ giác $MNPQ$ là hình gì.

<details markdown="1">
<summary>Đáp án</summary>

- Trong $\triangle SAD$, $MN$ là đường trung bình nên $MN \parallel AD$ và $MN = \dfrac{1}{2}AD$.
- Trong hình bình hành $ABCD$, $P, Q$ là trung điểm $AB, CD$ nên $AP \parallel DQ$ và $AP = DQ = \dfrac{1}{2}AB$. Suy ra $APQD$ là hình bình hành, dẫn đến $PQ \parallel AD$ và $PQ = AD$.
- Theo tính chất bắc cầu: $MN \parallel PQ$, còn độ dài $MN = \dfrac{1}{2}AD = \dfrac{1}{2}PQ \ne PQ$.
- Vậy tứ giác $MNPQ$ là **hình thang** có hai đáy $MN$ và $PQ$.

</details>

### Bậc 4: So sánh và Tư duy phản biện

So sánh $3$ công cụ chứng minh hai đường thẳng $a$ và $b$ song song trong không gian:
1. Chỉ ra $a, b$ cùng nằm trong một mặt phẳng rồi dùng đường trung bình / định lí Thalès phẳng / hình bình hành;
2. Dùng tính chất bắc cầu qua đường thẳng thứ ba $c$ ($a \parallel c$ và $b \parallel c$);
3. Dùng định lí giao tuyến của hai mặt phẳng chứa hai đường thẳng song song.

Trong bài toán chứng minh $MN \parallel CD$ (với $M, N$ là trung điểm $SA, SB$ của hình chóp đáy hình bình hành $ABCD$), bạn dùng công cụ nào?

<details markdown="1">
<summary>Đáp án</summary>

Trong bài toán đó, $MN$ nằm trong $(SAB)$ còn $CD$ nằm ngoài $(SAB)$ nên $MN$ và $CD$ chưa nằm sẵn trong một mặt phẳng dễ thấy để dùng công cụ 1 trực tiếp. Ta kết hợp **công cụ 1** (trong $(SAB)$ có $MN \parallel AB$ do đường trung bình) và **công cụ 2** (bắc cầu qua $AB$: $MN \parallel AB$ và $AB \parallel CD \implies MN \parallel CD$).

</details>

### Bậc 5: Khám phá mở rộng

Cho ba đường thẳng $a, b, c$ đôi một chéo nhau trong không gian. Liệu có đường thẳng $d$ nào cắt đồng thời cả ba đường thẳng $a, b, c$ đó không? Hãy tưởng tượng lấy một điểm $M$ bất kì trên $a$, dựng mặt phẳng $(M, b)$ và mặt phẳng $(M, c)$ rồi tìm giao tuyến của hai mặt phẳng đó!

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Cho tứ diện $ABCD$. Hai đường thẳng $AB$ và $CD$ có vị trí tương đối gì?

<details markdown="1">
<summary>Đáp án</summary>

Vì $4$ điểm $A, B, C, D$ không đồng phẳng nên $AB$ và $CD$ **chéo nhau**.

</details>

**Bài tập 2 (Thông hiểu).** Cho hình chóp $S.ABCD$ có đáy $ABCD$ là hình thang ($AB \parallel CD$). Giao tuyến của $(SAD)$ và $(SBC)$ cắt nhau tại $I$, còn giao tuyến của $(SAB)$ và $(SCD)$ là đường thẳng nào?

<details markdown="1">
<summary>Đáp án</summary>

Vì $AB \parallel CD$ nên giao tuyến của $(SAB)$ và $(SCD)$ là đường thẳng $Sx$ đi qua $S$ và song song với $AB, CD$.

</details>

**Bài tập 3 (Vận dụng).** Cho hình chóp $S.ABCD$ đáy $ABCD$ là hình bình hành. Gọi $M, N$ lần lượt là trung điểm của $SA$ và $SB$. Chứng minh $MN \parallel CD$.

<details markdown="1">
<summary>Đáp án</summary>

Trong $\triangle SAB$, $MN$ là đường trung bình nên $MN \parallel AB$.
Lại có $AB \parallel CD$ ($ABCD$ là hình bình hành). Theo tính chất bắc cầu trong không gian, **$MN \parallel CD$**.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- **Chéo nhau** $\iff$ không cùng nằm trong bất kì mặt phẳng nào.
- **Tính chất bắc cầu:** $a \parallel c$ và $b \parallel c \implies a \parallel b$ (với $a, b$ phân biệt).
- **Định lí giao tuyến:** Nếu $(P) \cap (Q) = d$ với $a \subset (P), b \subset (Q)$ và $a \parallel b$ thì $d \parallel a \parallel b$ (hoặc trùng).

</div>
