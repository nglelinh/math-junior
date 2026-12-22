---
layout: post
title: "Khoảng cách trong không gian"
chapter: '49'
order: 4
lang: vi
categories:
- chapter49
lesson_type: required
excerpt: "Khoảng cách từ một điểm đến mặt phẳng, khoảng cách giữa đường thẳng song song mặt phẳng và khoảng cách giữa hai đường thẳng chéo nhau."
---

Độ dài đoạn thẳng vuông góc hạ từ đỉnh tháp xuống mặt sân hay chiều dài thanh nối ngắn nhất giữa hai đường ống bắt chéo nhau đều là bài toán **khoảng cách trong không gian**. Chỉ cần nắm vững mẫu dựng $2$ nét vuông góc từ chân đường cao và kĩ thuật dời điểm theo tỉ lệ, mọi bài toán khoảng cách đều có thể xử lí gọn gàng.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- dựng và tính **khoảng cách từ một điểm đến mặt phẳng** $d(M, (P))$, đặc biệt từ chân đường cao $A$;
- vận dụng linh hoạt kĩ thuật **dời điểm** (khi song song hoặc khi cắt nhau tại giao điểm);
- tính **khoảng cách giữa hai đường thẳng chéo nhau** bằng đoạn vuông góc chung hoặc đưa về khoảng cách từ đường thẳng đến mặt phẳng song song.

</div>

## Bài toán mở đầu

Trong một nhà xưởng cao tầng, hai đường ống dẫn khí thẳng $a$ và $b$ được lắp đặt ở hai độ cao khác nhau và **chéo nhau** trong không gian. Kĩ sư cần lắp một van nối ngắn nhất bắc trực tiếp từ ống $a$ sang ống $b$.

**Câu hỏi:** Thanh nối ngắn nhất giữa hai đường thẳng chéo nhau $a$ và $b$ phải thoả mãn điều kiện hình học gì, và nếu chưa dễ nhìn thấy thanh nối đó thì làm sao tính được độ dài của nó thông qua khoảng cách tới một mặt phẳng?

## Trực giác và Khám phá

Mọi khái niệm khoảng cách trong hình học đều xuất phát từ nguyên tắc **"đường ngắn nhất là đường vuông góc"**:
- Từ một điểm $M$ tới mặt phẳng $(P)$, đoạn thẳng ngắn nhất nối $M$ với một điểm trên $(P)$ chính là đoạn vuông góc $MH$ ($H \in (P)$).
- Nếu một đường thẳng $a$ song song với $(P)$ thì mọi điểm trên $a$ đều cách $(P)$ một khoảng bằng nhau.
- Với hai đường thẳng chéo nhau $a$ và $b$, tồn tại duy nhất một đoạn thẳng $MN$ ($M \in a, N \in b$) vừa vuông góc với $a$, vừa vuông góc với $b$ — gọi là **đoạn vuông góc chung**. Khi không tiện dựng trực tiếp $MN$, ta dựng một mặt phẳng $(P)$ chứa $b$ và song song với $a$; lúc này khoảng cách giữa hai đường chéo nhau $a, b$ quy gọn thành khoảng cách từ một điểm bất kì trên $a$ đến $(P)$!

Đặc biệt, khi tính khoảng cách từ chân đường cao $A$ (với $SA \perp$ đáy) tới một mặt bên $(SBC)$, bạn chỉ cần nhớ **kĩ thuật $2$ nét kẻ**: nét 1 từ $A$ kẻ vuông góc xuống giao tuyến đáy $BC$ (tại $M$), nét 2 từ $A$ kẻ vuông góc lên $SM$ (tại $H$). Độ dài $AH$ tính ngay bằng hệ thức lượng tam giác vuông $\triangle SAM$.

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Các loại khoảng cách trong không gian).**

- **Khoảng cách từ điểm $M$ đến mặt phẳng $(P)$:** là độ dài đoạn $MH$ với $H$ là hình chiếu vuông góc của $M$ lên $(P)$, kí hiệu $d(M, (P))$.
- **Khoảng cách giữa đường thẳng $a$ song song $(P)$ và $(P)$:** $d(a, (P)) = d(M, (P))$ với $M \in a$ bất kì.
- **Khoảng cách giữa hai mặt phẳng song song $(P), (Q)$:** $d((P), (Q)) = d(M, (Q))$ với $M \in (P)$ bất kì.
- **Khoảng cách giữa hai đường thẳng chéo nhau $a, b$:** là độ dài **đoạn vuông góc chung** $MN$ ($M \in a, N \in b, MN \perp a, MN \perp b$), đồng thời bằng $d(a, (P))$ với $(P)$ là mặt phẳng chứa $b$ và song song với $a$.
</div>

<div class="textbook-statement" markdown="1">
**Mẫu dựng $d(A, (SBC))$ khi $SA \perp (ABC)$ (kĩ thuật $2$ nét kẻ).**

1. **Nét kẻ 1:** Trong mặt phẳng đáy, từ $A$ kẻ $AM \perp BC$ ($M \in BC$) $\implies BC \perp (SAM)$.
2. **Nét kẻ 2:** Trong $\triangle SAM$ vuông tại $A$, kẻ $AH \perp SM$ ($H \in SM$). Khi đó $AH \perp (SBC)$, nên $d(A, (SBC)) = AH$ và:

$$\dfrac{1}{AH^2} = \dfrac{1}{SA^2} + \dfrac{1}{AM^2} \quad \text{hay} \quad AH = \dfrac{SA \cdot AM}{\sqrt{SA^2 + AM^2}}.$$
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Lỗi sai thường gặp.**

- **Kẻ đường cao thẳng tới cạnh bên $SB$ hoặc $SC$ mà quên kiểm tra vuông góc với đáy:** Trong $\triangle ABC$ thường (không vuông tại $B$), nếu từ $A$ kẻ $AH \perp SB$ thì $AH$ **chưa** vuông góc với $(SBC)$! Phải dựng đủ $2$ nét: $AM \perp BC$ trước, rồi mới $AH \perp SM$.
- **Dời điểm sai tỉ số:** Khi tính $d(G, (SBC))$ từ $d(A, (SBC))$ với $G$ là trọng tâm $\triangle ABC$ và $M$ là trung điểm $BC$, chú ý đường thẳng $AG$ cắt $(SBC)$ tại $M$, nên $\dfrac{d(G, (SBC))}{d(A, (SBC))} = \dfrac{GM}{AM} = \dfrac{1}{3}$ (không phải $\dfrac{2}{3}$!).
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Mẫu $2$ nét kẻ khi đáy vuông tại $B$).** Cho hình chóp $S.ABC$ có $SA \perp (ABC)$, $SA = a$, đáy $\triangle ABC$ vuông tại $B$ có $AB = a, BC = 2a$. Tính $d(A, (SBC))$.

*Lời giải.*

- Vì $\triangle ABC$ vuông tại $B$ nên $AB \perp BC$ sẵn rồi — nét kẻ 1 chính là $AB$!
- Nét kẻ 2: trong $\triangle SAB$ vuông tại $A$, kẻ $AH \perp SB$ ($H \in SB$). Vì $BC \perp (SAB)$ nên $BC \perp AH$, suy ra $AH \perp (SBC)$.
- Áp dụng hệ thức lượng trong $\triangle SAB$ vuông tại $A$:

$$\dfrac{1}{AH^2} = \dfrac{1}{SA^2} + \dfrac{1}{AB^2} = \dfrac{1}{a^2} + \dfrac{1}{a^2} = \dfrac{2}{a^2} \implies d(A, (SBC)) = AH = \dfrac{a\sqrt{2}}{2}.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Kĩ thuật dời điểm qua song song và trung điểm).** Cho hình chóp $S.ABCD$ có đáy $ABCD$ là hình chữ nhật, $SA \perp (ABCD)$, $SA = a$ và $AB = a\sqrt{3}$. Gọi $M$ là trung điểm của $SD$. Tính $d(D, (SBC))$ và $d(M, (SBC))$.

*Lời giải.*

- Vì $AD \parallel BC$ nên $AD \parallel (SBC)$, suy ra $d(D, (SBC)) = d(A, (SBC))$.
- Trong mặt phẳng $(SAB)$, kẻ $AH \perp SB$ ($H \in SB$). Tương tự Ví dụ 1, vì $BC \perp (SAB)$ nên $AH \perp (SBC)$, và:

$$d(A, (SBC)) = AH = \dfrac{SA \cdot AB}{\sqrt{SA^2 + AB^2}} = \dfrac{a \cdot a\sqrt{3}}{\sqrt{a^2 + 3a^2}} = \dfrac{a^2\sqrt{3}}{2a} = \dfrac{a\sqrt{3}}{2}.$$

Vậy $d(D, (SBC)) = \dfrac{a\sqrt{3}}{2}$.
- Vì đường thẳng $SD$ cắt $(SBC)$ tại $S$ và $M$ là trung điểm của $SD$ nên:

$$\dfrac{d(M, (SBC))}{d(D, (SBC))} = \dfrac{SM}{SD} = \dfrac{1}{2} \implies d(M, (SBC)) = \dfrac{1}{2} \cdot \dfrac{a\sqrt{3}}{2} = \dfrac{a\sqrt{3}}{4}.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Khoảng cách giữa hai đường thẳng chéo nhau).** Cho hình lập phương $ABCD.A'B'C'D'$ cạnh $a$. Tính khoảng cách giữa hai đường thẳng chéo nhau $AA'$ và $BD$.

*Lời giải.*

Gọi $O = AC \cap BD$ là tâm hình vuông $ABCD$.
- Ta có $AO \perp BD$ (hai đường chéo hình vuông $ABCD$).
- Lại có $AA' \perp (ABCD) \implies AA' \perp AO$.

Vậy $AO$ vừa vuông góc với $AA'$ tại $A$, vừa vuông góc với $BD$ tại $O$, tức là $AO$ chính là **đoạn vuông góc chung** của $AA'$ và $BD$.

Do đó $d(AA', BD) = AO = \dfrac{AC}{2} = \dfrac{a\sqrt{2}}{2}$.
</div>

## Ứng dụng

- **Tính khoảng cách an toàn trong xây dựng và hàng không:** Xác định khoảng cách tối thiểu giữa hai tuyến cáp treo, đường ống hoặc đường bay chéo nhau để tránh va chạm.
- **Tính chiều cao vật thể và khoảng hở máy móc:** Mọi phép đo chiều cao từ một điểm tới mặt phẳng nghiêng đều quy về bài toán $d(M, (P))$.
- **Kiểm tra va chạm trong đồ hoạ 3D và robot:** Thuật toán tính khoảng cách giữa hai đoạn thẳng chéo nhau giúp cánh tay robot tránh va chạm với khung máy trong không gian làm việc.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

![Minh họa khoảng cách trong hình hộp chữ nhật 3x4x5]({{ site.baseurl }}/public/images/chapter49/ex_49_04_dist_box.svg)

1. Cho hình hộp chữ nhật $ABCD.A'B'C'D'$ có $AB = 3$, $AD = 4$, $AA' = 5$. Tính $d(A, (BCC'B'))$ và $d(AA', CC')$.

<details markdown="1">
<summary>Đáp án</summary>

- Vì $AB \perp (BCC'B')$ nên $d(A, (BCC'B')) = AB = 3$.
- Hai đường thẳng $AA'$ và $CC'$ song song và nằm trong $(ACC'A')$, với $AC \perp AA', AC \perp CC'$, nên $d(AA', CC') = AC = \sqrt{3^2 + 4^2} = 5$.

</details>

2. Cho hình chóp $S.ABC$ có $SA \perp (ABC)$, $SA = 3a$, đáy $\triangle ABC$ vuông tại $B$ với $AB = 4a$. Tính $d(A, (SBC))$.

<details markdown="1">
<summary>Đáp án</summary>

Kẻ $AH \perp SB \implies AH \perp (SBC)$. Ta có:

$$d(A, (SBC)) = AH = \dfrac{SA \cdot AB}{\sqrt{SA^2 + AB^2}} = \dfrac{3a \cdot 4a}{\sqrt{9a^2 + 16a^2}} = \dfrac{12a}{5} = 2{,}4a.$$

</details>

### Bậc 2: Hiểu khái niệm

![Minh họa khoảng cách từ A đến (SBC) qua đường cao AH]({{ site.baseurl }}/public/images/chapter49/ex_49_04_dist_pyramid.svg)

1. Vì sao khi đường thẳng $AB$ song song với mặt phẳng $(P)$ thì $d(A, (P)) = d(B, (P))$?

<details markdown="1">
<summary>Đáp án</summary>

Gọi $H, K$ lần lượt là hình chiếu vuông góc của $A, B$ lên $(P)$. Khi đó $AH \parallel BK$ (cùng vuông góc $(P)$) và $AB \parallel HK$ (do $AB \parallel (P)$). Tứ giác $ABKH$ là hình chữ nhật nên $AH = BK$, tức $d(A, (P)) = d(B, (P))$.

</details>

2. Để tính khoảng cách giữa hai đường thẳng chéo nhau $a$ và $b$, khi nào ta nên tìm thẳng **đoạn vuông góc chung** và khi nào nên chuyển về **mặt phẳng song song** $d(a, (P))$?

<details markdown="1">
<summary>Đáp án</summary>

- Nên dựng thẳng **đoạn vuông góc chung** khi một đường thẳng (như $SA$) đã vuông góc với mặt phẳng chứa đường kia ($BC$) — chỉ cần kẻ $1$ đường vuông góc từ chân $A$ tới $BC$ là xong.
- Nên chuyển về **mặt phẳng song song** $d(a, (P))$ khi không có mặt phẳng nào vuông góc sẵn với $a$ hoặc $b$, nhưng có sẵn một đường song song (như cạnh đối hình vuông, hình chữ nhật) giúp dựng mặt $(P)$ chứa $b$ song song $a$ dễ dàng.

</details>

### Bậc 3: Phân tích và Chứng minh

1. Cho hình chóp $S.ABCD$ đáy hình vuông cạnh $a$, $SA \perp (ABCD)$ và $SA = a$. Tính $d(A, (SCD))$ và khoảng cách giữa hai đường thẳng chéo nhau $AB$ và $SC$.

<details markdown="1">
<summary>Đáp án</summary>

- Vì $CD \perp (SAD)$ nên kẻ $AK \perp SD \implies AK \perp (SCD)$. Trong $\triangle SAD$ vuông cân tại $A$ ($SA = AD = a$), ta có $d(A, (SCD)) = AK = \dfrac{a\sqrt{2}}{2}$.
- Vì $AB \parallel CD \implies AB \parallel (SCD)$, nên:

$$d(AB, SC) = d(AB, (SCD)) = d(A, (SCD)) = \dfrac{a\sqrt{2}}{2}.$$

</details>

2. Cho hình chóp $S.ABC$ có $SA \perp (ABC)$, $SA = a$, đáy $ABC$ là tam giác đều cạnh $a$. Gọi $G$ là trọng tâm $\triangle ABC$. Tính $d(A, (SBC))$ và $d(G, (SBC))$.

<details markdown="1">
<summary>Đáp án</summary>

- Gọi $M$ là trung điểm $BC$. Vì $\triangle ABC$ đều cạnh $a$ nên $AM \perp BC$ và $AM = \dfrac{a\sqrt{3}}{2}$.
- Kẻ $AH \perp SM \implies AH \perp (SBC)$. Ta có:

$$\dfrac{1}{AH^2} = \dfrac{1}{SA^2} + \dfrac{1}{AM^2} = \dfrac{1}{a^2} + \dfrac{4}{3a^2} = \dfrac{7}{3a^2} \implies d(A, (SBC)) = AH = \dfrac{a\sqrt{21}}{7}.$$

- Đường thẳng $AG$ cắt $(SBC)$ tại $M$, với $\dfrac{GM}{AM} = \dfrac{1}{3}$ (tính chất trọng tâm). Do đó:

$$d(G, (SBC)) = \dfrac{1}{3}d(A, (SBC)) = \dfrac{a\sqrt{21}}{21}.$$

</details>

### Bậc 4: So sánh và Tư duy phản biện

Tổng hợp ba quy tắc dời điểm khi tính khoảng cách tới mặt phẳng $(P)$ qua bảng sau:

| Quan hệ của điểm cần tính $M$ và điểm chuẩn $A$ | Công thức dời điểm |
| :--- | :--- |
| $MA \parallel (P)$ | $d(M, (P)) = d(A, (P))$ |
| Đường thẳng $MA$ cắt $(P)$ tại $I$ | $\dfrac{d(M, (P))}{d(A, (P))} = \dfrac{IM}{IA}$ |
| $M$ là trung điểm đoạn $AB$ (với $A, B$ cùng phía) | $d(M, (P)) = \dfrac{d(A, (P)) + d(B, (P))}{2}$ |

Nếu $M$ và $A$ nằm về **hai phía** của mặt phẳng $(P)$ và đường thẳng $MA$ cắt $(P)$ tại $I$, tỉ số $\dfrac{d(M, (P))}{d(A, (P))} = \dfrac{IM}{IA}$ có còn đúng không?

<details markdown="1">
<summary>Đáp án</summary>

**Vẫn đúng hoàn toàn!** Hai tam giác vuông tạo bởi hai đường vuông góc hạ từ $M$ và $A$ xuống $(P)$ cùng giao điểm $I$ luôn đồng dạng (góc – góc, kể cả khi hai góc tại $I$ đối đỉnh), nên $\dfrac{d(M, (P))}{d(A, (P))} = \dfrac{IM}{IA}$ đúng trong cả hai trường hợp cùng phía và khác phía!

</details>

### Bậc 5: Khám phá mở rộng

Trong nhiều bài toán khó, việc dựng chân đường vuông góc $H$ từ $M$ lên mặt phẳng $(ABC)$ rất phức tạp, nhưng ta lại tính được dễ dàng **thể tích** khối chóp $V_{M.ABC}$ (bằng cách chọn một đỉnh khác làm đỉnh chóp) và **diện tích** $S_{\triangle ABC}$. Từ công thức $V_{M.ABC} = \dfrac{1}{3} d(M, (ABC)) \cdot S_{\triangle ABC}$, hãy suy ra công thức tính $d(M, (ABC))$ và thử áp dụng cho tứ diện $OABC$ có $OA = OB = OC = a$ đôi một vuông góc để tính $d(O, (ABC))$.

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Cho hình lập phương $ABCD.A'B'C'D'$ cạnh $a$. Tính khoảng cách giữa hai mặt phẳng đáy $(ABCD)$ và $(A'B'C'D')$, và khoảng cách từ $A$ đến $(BCC'B')$.

<details>
<summary>Đáp án</summary>

Cả hai khoảng cách đều bằng độ dài cạnh **$a$** (vì $AA' \perp (ABCD)$ và $AB \perp (BCC'B')$).

</details>

**Bài tập 2 (Thông hiểu).** Cho hình chóp $S.ABCD$ đáy hình vuông cạnh $a$, $SA \perp (ABCD)$ và $SA = a\sqrt{3}$. Tính $d(A, (SBD))$.

<details>
<summary>Đáp án</summary>

Gọi $O = AC \cap BD$. Vì $AO \perp BD$ và $AO = \dfrac{a\sqrt{2}}{2}$:
Kẻ $AH \perp SO \implies AH \perp (SBD)$.
$\dfrac{1}{AH^2} = \dfrac{1}{SA^2} + \dfrac{1}{AO^2} = \dfrac{1}{3a^2} + \dfrac{2}{a^2} = \dfrac{7}{3a^2} \implies AH = \dfrac{a\sqrt{21}}{7}$.

</details>

**Bài tập 3 (Vận dụng).** Cho hình chóp $S.ABC$ có $SA \perp (ABC)$, $SA = a$, $\triangle ABC$ vuông tại $B$ với $AB = a$. Tính khoảng cách giữa hai đường thẳng chéo nhau $SA$ và $BC$.

<details>
<summary>Đáp án</summary>

Ta có $AB \perp SA$ (vì $SA \perp$ đáy) và $AB \perp BC$ (GT). Vậy $AB$ chính là **đoạn vuông góc chung** của $SA$ và $BC$!
Khoảng cách $d(SA, BC) = AB = a$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Mẫu $2$ nét kẻ từ chân đường cao $A$ ($SA \perp$ đáy):** Kẻ $AM \perp BC$, rồi $AH \perp SM \implies \dfrac{1}{AH^2} = \dfrac{1}{SA^2} + \dfrac{1}{AM^2}$.
- **Dời điểm:** Song song giữ nguyên khoảng cách; cắt tại $I$ thì nhân tỉ số $\dfrac{IM}{IA}$.
- **Hai đường chéo nhau:** Dựng đoạn vuông góc chung hoặc chuyển về $d(a, (P))$ với $(P) \supset b, (P) \parallel a$.
</div>
