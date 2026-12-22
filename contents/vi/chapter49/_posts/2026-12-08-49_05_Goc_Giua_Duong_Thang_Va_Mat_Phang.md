---
layout: post
title: "Góc giữa đường thẳng và mặt phẳng"
chapter: '49'
order: 5
lang: vi
categories:
- chapter49
lesson_type: required
excerpt: "Định nghĩa góc giữa đường thẳng và mặt phẳng (từ 0° đến 90°) qua hình chiếu vuông góc và ứng dụng trong bài toán thực tế."
---

Một mái nhà nghiêng, một chiếc thang tựa vào tường hay một tia nắng chiếu xiên xuống mặt sân đều tạo với mặt phẳng ngang một góc xác định. Để đo góc giữa một đường thẳng $d$ và một mặt phẳng $(P)$, ta chỉ cần hạ bóng vuông góc của $d$ xuống $(P)$ — góc nhọn tạo bởi $d$ và **hình chiếu vuông góc $d'$** của nó chính là góc cần tìm.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- xác định đúng **góc giữa đường thẳng và mặt phẳng** qua **hình chiếu vuông góc** ($0^\circ \le (d, (P)) \le 90^\circ$);
- thực hành thành thạo quy trình $3$ bước tìm góc giữa cạnh bên và mặt đáy (hoặc mặt bên) của hình chóp, hình lăng trụ;
- tính chính xác số đo góc và các tỉ số lượng giác liên quan trong bài toán không gian và thực tế.

</div>

## Bài toán mở đầu

Một chiếc cầu trượt tại công viên có đường trượt dài thẳng tắp nối từ đỉnh sàn cao $S$ xuống điểm chạm đất $B$. Để bảo đảm an toàn cho trẻ em, độ nghiêng của cầu trượt so với mặt đất phẳng $(P)$ phải nằm trong khoảng $30^\circ$ đến $45^\circ$.

**Câu hỏi:** Khi đo góc nghiêng của đường trượt $SB$ so với mặt đất $(P)$, tại sao người ta lại phải hạ thẳng đứng một dây dọi từ đỉnh $S$ xuống mặt đất tại $H$ rồi mới đo góc $\widehat{SBH}$, chứ không đo góc giữa $SB$ và một đường kẻ tuỳ ý khác trên mặt đất?

## Trực giác và Khám phá

Trên mặt phẳng $(P)$ có vô số đường thẳng đi qua giao điểm $B$, và đường thẳng $SB$ tạo với mỗi đường đó một góc khác nhau. Nếu chọn một đường chạy ngang qua $B$, góc có thể lên tới $90^\circ$; nhưng nếu chọn đúng **hình chiếu vuông góc $HB$** (tức "cái bóng" thẳng đứng của $SB$ trên mặt đất), góc $\widehat{SBH}$ là **góc nhỏ nhất** trong tất cả các góc ấy — phản ánh đúng độ dốc thực sự của đường trượt!

Nhờ quy tắc đó, mọi bài toán tìm góc giữa đường thẳng $d$ (giả sử là $SB$) và mặt phẳng $(P)$ đều thu gọn về **quy trình $3$ bước**:
1. Tìm **giao điểm** của đường thẳng với mặt phẳng (điểm $B$).
2. Từ một điểm khác trên đường thẳng (điểm $S$), tìm **hình chiếu vuông góc** lên mặt phẳng (điểm $H$).
3. Nối $H$ với $B$: hình chiếu của $SB$ là $HB$, và góc cần tìm chính là góc nhọn **$\widehat{SBH}$** nằm trong tam giác vuông $\triangle SHB$ (vuông tại $H$).

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Góc giữa đường thẳng và mặt phẳng).** Cho đường thẳng $d$ và mặt phẳng $(P)$:

- Nếu $d \perp (P)$ thì góc giữa $d$ và $(P)$ bằng **$90^\circ$**.
- Nếu $d$ không vuông góc với $(P)$, gọi $d'$ là **hình chiếu vuông góc** của $d$ lên $(P)$. Khi đó góc giữa $d$ và $(P)$, kí hiệu $(d, (P))$, chính là **góc giữa $d$ và $d'$**.

*(Chú ý: Luôn có $0^\circ \le (d, (P)) \le 90^\circ$; nếu $d \parallel (P)$ hoặc $d \subset (P)$ thì góc bằng $0^\circ$.)*
</div>

<figure style="text-align:center;margin:1.1rem 0;">
  <img src="{{ '/public/images/chapter49/49_05_goc_duong_va_mat.svg' | relative_url }}" alt="Góc giữa đường thẳng d và mặt phẳng P" style="max-width:410px;width:100%;height:auto;border:1px solid #e2e8f0;border-radius:8px;">
</figure>

<div class="textbook-statement" markdown="1">
**Quy trình $3$ bước tìm góc giữa $SB$ và $(P)$.**

1. Tìm giao điểm $B = SB \cap (P)$.
2. Xác định hình chiếu vuông góc $H$ của $S$ lên $(P)$ (tức $SH \perp (P)$).
3. Kết luận $(SB, (P)) = \widehat{SBH}$ và giải tam giác vuông $\triangle SHB$ ($\sin\widehat{SBH} = \dfrac{SH}{SB}$ hoặc $\tan\widehat{SBH} = \dfrac{SH}{HB}$).
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Lỗi sai thường gặp.**

- **Chọn sai hình chiếu khi tính góc với mặt bên:** Khi tìm góc giữa $SC$ và mặt phẳng $(SAB)$ (với $SA \perp (ABCD)$ đáy hình vuông), nhiều bạn thấy $SA \perp$ đáy nên chiếu nhầm $C$ thành $A$ và chọn góc $\widehat{CSA}$! Thực ra ta cần hình chiếu lên **$(SAB)$**: vì $CB \perp (SAB)$ nên hình chiếu của $C$ lên $(SAB)$ là **$B$**, góc đúng phải là **$\widehat{CSB}$**!
- **Quên kiểm tra giao điểm:** Nếu đường thẳng song song hoặc nằm trong mặt phẳng thì góc bằng $0^\circ$, không có giao điểm duy nhất.
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Góc giữa cạnh bên và mặt đáy).** Cho hình chóp $S.ABCD$ có đáy $ABCD$ là hình vuông cạnh $a$, $SA \perp (ABCD)$ và $SA = a\sqrt{2}$. Tính góc giữa đường thẳng $SC$ và mặt phẳng $(ABCD)$.

*Lời giải.*

- Giao điểm của $SC$ và $(ABCD)$ là $C$.
- Vì $SA \perp (ABCD)$ nên hình chiếu vuông góc của $S$ lên $(ABCD)$ là $A$.
- Suy ra hình chiếu của $SC$ lên $(ABCD)$ là $AC$, và góc cần tìm là $\widehat{SCA}$.

Trong $\triangle SAC$ vuông tại $A$ có $AC = a\sqrt{2}$ (đường chéo hình vuông cạnh $a$) và $SA = a\sqrt{2}$:

$$\tan\widehat{SCA} = \dfrac{SA}{AC} = \dfrac{a\sqrt{2}}{a\sqrt{2}} = 1 \implies \widehat{SCA} = 45^\circ.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Góc giữa đường thẳng và mặt bên).** Cho hình chóp $S.ABCD$ có đáy $ABCD$ là hình vuông cạnh $a$, $SA \perp (ABCD)$ và $SA = a$. Tính $\sin$ của góc giữa đường thẳng $SC$ và mặt phẳng $(SAB)$.

*Lời giải.*

- Giao điểm của $SC$ và $(SAB)$ là $S$.
- Vì $BC \perp AB$ và $BC \perp SA$ nên $BC \perp (SAB)$. Do đó hình chiếu vuông góc của $C$ lên $(SAB)$ là $B$.
- Suy ra hình chiếu của $SC$ lên $(SAB)$ là $SB$, và góc cần tìm là $\widehat{CSB}$.

Trong $\triangle SBC$ vuông tại $B$ ($BC \perp (SAB) \implies BC \perp SB$):
- $BC = a$, $SC = \sqrt{SA^2 + AC^2} = \sqrt{a^2 + 2a^2} = a\sqrt{3}$.
- Vậy $\sin\widehat{CSB} = \dfrac{BC}{SC} = \dfrac{a}{a\sqrt{3}} = \dfrac{\sqrt{3}}{3}$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Góc trong hình lăng trụ đứng).** Cho hình lăng trụ đứng $ABC.A'B'C'$ có đáy $ABC$ là tam giác đều cạnh $a$, cạnh bên $AA' = a\sqrt{3}$. Tính góc giữa đường thẳng $A'B$ và mặt phẳng đáy $(ABC)$.

*Lời giải.*

- Giao điểm của $A'B$ và $(ABC)$ là $B$.
- Vì $ABC.A'B'C'$ là lăng trụ đứng nên $A'A \perp (ABC)$, suy ra hình chiếu của $A'$ lên $(ABC)$ là $A$.
- Góc giữa $A'B$ và $(ABC)$ là $\widehat{A'BA}$.

Trong $\triangle A'AB$ vuông tại $A$:

$$\tan\widehat{A'BA} = \dfrac{AA'}{AB} = \dfrac{a\sqrt{3}}{a} = \sqrt{3} \implies \widehat{A'BA} = 60^\circ.$$
</div>

## Ứng dụng

- **Thiết kế độ dốc mái nhà, cầu trượt và đường dẫn:** Góc nghiêng so với phương ngang bảo đảm thoát nước mưa, an toàn giao thông và chuẩn ergonomics cho lối đi xe lăn.
- **Tính góc chiếu nắng (góc cao mặt trời):** Góc hợp bởi tia nắng và mặt đất quyết định chiều dài bóng nắng $l = \dfrac{h}{\tan\alpha}$, ứng dụng trong lắp đặt pin năng lượng mặt trời sao cho đón bức xạ tối ưu.
- **Định hướng ăng-ten và vệ tinh:** Góc ngẩng của chảo thu sóng chính là góc giữa đường thẳng nối tới vệ tinh và mặt phẳng tiếp tuyến mặt đất tại trạm thu.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

![Minh họa góc giữa đường thẳng và mặt phẳng đáy trong chóp và hộp]({{ site.baseurl }}/public/images/chapter49/ex_49_05_line_plane_angle.svg)

1. Cho hình chóp $S.ABC$ có $SA \perp (ABC)$, $SA = 2a$ và $AC = 2a$. Tính góc giữa đường thẳng $SC$ và mặt phẳng $(ABC)$.

<details markdown="1">
<summary>Đáp án</summary>

Hình chiếu của $SC$ lên $(ABC)$ là $AC$, nên góc cần tìm là $\widehat{SCA}$.
Trong $\triangle SAC$ vuông cân tại $A$ ($SA = AC = 2a$), ta có $\widehat{SCA} = 45^\circ$.

</details>

2. Cho hình hộp chữ nhật $ABCD.A'B'C'D'$ có $AB = a$, $AD = a\sqrt{3}$, $AA' = 2a$. Tính góc giữa đường thẳng $AC'$ và mặt phẳng $(ABCD)$.

<details markdown="1">
<summary>Đáp án</summary>

Hình chiếu của $C'$ lên $(ABCD)$ là $C$, nên góc cần tìm là $\widehat{C'AC}$.
Ta có $AC = \sqrt{AB^2 + AD^2} = \sqrt{a^2 + 3a^2} = 2a$, và $CC' = AA' = 2a$.
Trong $\triangle ACC'$ vuông cân tại $C$: $\tan\widehat{C'AC} = \dfrac{CC'}{AC} = 1 \implies \widehat{C'AC} = 45^\circ$.

</details>

### Bậc 2: Hiểu khái niệm

![Minh họa quy tắc 3 bước xác định góc giữa đường thẳng và mặt phẳng]({{ site.baseurl }}/public/images/chapter49/ex_49_05_proj_trap.svg)

1. Trong Ví dụ 2 (tìm góc giữa $SC$ và $(SAB)$), vì sao không được lấy góc $\widehat{CSA}$ làm đáp số?

<details markdown="1">
<summary>Đáp án</summary>

Vì $\widehat{CSA}$ chỉ là góc giữa $SC$ và $SA$ — muốn $SA$ là hình chiếu của $SC$ lên $(SAB)$ thì phải có $CA \perp (SAB)$, điều này sai vì $CA$ không vuông góc với $AB$ (góc $\widehat{CAB} = 45^\circ$). Hình chiếu đúng của $C$ lên $(SAB)$ là $B$ (vì $CB \perp (SAB)$).

</details>

2. Góc giữa đường thẳng $d$ và mặt phẳng $(P)$ có thể lớn hơn $90^\circ$ không? Khi nào góc đó bằng $0^\circ$?

<details markdown="1">
<summary>Đáp án</summary>

**Không thể** lớn hơn $90^\circ$ vì theo định nghĩa $(d, (P)) \in [0^\circ; 90^\circ]$. Góc bằng $0^\circ$ khi $d$ nằm trong $(P)$ hoặc $d$ song song với $(P)$.

</details>

### Bậc 3: Phân tích và Chứng minh

1. Cho hình chóp $S.ABC$ có $SA \perp (ABC)$, đáy $ABC$ là tam giác đều cạnh $a$ và $SA = \dfrac{a}{2}$. Gọi $M$ là trung điểm của $BC$. Tính góc giữa đường thẳng $SM$ và mặt phẳng $(ABC)$.

<details markdown="1">
<summary>Đáp án</summary>

Giao điểm là $M$, hình chiếu của $S$ lên $(ABC)$ là $A$, nên góc là $\widehat{SMA}$.
Vì $\triangle ABC$ đều cạnh $a$ nên $AM = \dfrac{a\sqrt{3}}{2}$. Trong $\triangle SAM$ vuông tại $A$:

$$\tan\widehat{SMA} = \dfrac{SA}{AM} = \dfrac{\dfrac{a}{2}}{\dfrac{a\sqrt{3}}{2}} = \dfrac{1}{\sqrt{3}} \implies \widehat{SMA} = 30^\circ.$$

</details>

2. Cho hình chóp $S.ABCD$ có đáy $ABCD$ là hình vuông cạnh $a$, $SA \perp (ABCD)$ và $SA = a$. Tính góc giữa đường thẳng $SB$ và mặt phẳng $(SAC)$.

<details markdown="1">
<summary>Đáp án</summary>

Gọi $O = AC \cap BD$. Ta có $BO \perp AC$ và $BO \perp SA \implies BO \perp (SAC)$.
Do đó hình chiếu vuông góc của $B$ lên $(SAC)$ là $O$, còn giao điểm của $SB$ và $(SAC)$ là $S$. Vậy góc giữa $SB$ và $(SAC)$ là $\widehat{BSO}$.
Trong $\triangle SOB$ vuông tại $O$ có $BO = \dfrac{a\sqrt{2}}{2}$ và $SB = \sqrt{SA^2 + AB^2} = a\sqrt{2}$:

$$\sin\widehat{BSO} = \dfrac{BO}{SB} = \dfrac{\dfrac{a\sqrt{2}}{2}}{a\sqrt{2}} = \dfrac{1}{2} \implies \widehat{BSO} = 30^\circ.$$

</details>

### Bậc 4: So sánh và Tư duy phản biện

Tổng hợp quy trình xác định ba loại góc cơ bản trong hình học không gian lớp 11 qua bảng sau:

| Loại góc | Phạm vi giá trị | Cách dựng hình phẳng đại diện |
| :--- | :--- | :--- |
| Góc giữa hai đường thẳng $(a, b)$ | $[0^\circ; 90^\circ]$ | Kẻ đường song song đưa về cắt nhau tại $1$ đỉnh |
| Góc giữa đường thẳng và mặt phẳng $(d, (P))$ | $[0^\circ; 90^\circ]$ | Tìm giao điểm $B$, hạ hình chiếu $H$ $\to \widehat{SBH}$ |
| Góc nhị diện $[P, d, Q]$ | $[0^\circ; 180^\circ]$ | Tại $O \in d$, dựng $2$ tia trong $2$ mặt cùng $\perp d$ |

Hãy nhận xét: Ở cả hai loại góc $(d, (P))$ và $[P, d, Q]$, yếu tố nào luôn là điểm bắt buộc phải xác định được đầu tiên?

<details markdown="1">
<summary>Đáp án</summary>

Yếu tố quan trọng nhất là **đường vuông góc với mặt phẳng** (chân đường cao $H$): có đường vuông góc mặt phẳng thì mới có hình chiếu vuông góc của đường thẳng (để tìm $(d, (P))$), và cũng từ đó mới áp dụng được định lí ba đường vuông góc để dựng $2$ tia cùng vuông góc với giao tuyến (để tìm góc nhị diện).

</details>

### Bậc 5: Khám phá mở rộng

Cho đường thẳng $d_1$ cắt mặt phẳng $(P)$ tại $O$ và tạo với $(P)$ góc $\alpha$, có hình chiếu lên $(P)$ là $d'$. Lấy một đường thẳng $d_2$ bất kì nằm trong $(P)$ đi qua $O$ và tạo với $d'$ góc $\beta$. Bằng cách xét một tam giác vuông và áp dụng định lí ba góc (công thức $\cos(d_1, d_2) = \cos\alpha \cdot \cos\beta$), hãy giải thích vì sao góc $\alpha = (d_1, (P))$ luôn là **góc nhỏ nhất** trong tất cả các góc giữa $d_1$ và một đường thẳng bất kì nằm trong $(P)$.

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Cho hình chóp $S.ABC$ có $SA \perp (ABC)$, $SA = a$ và $AB = a\sqrt{3}$. Tính góc giữa $SB$ và $(ABC)$.

<details>
<summary>Đáp án</summary>

Góc cần tìm là $\widehat{SBA}$. Ta có $\tan\widehat{SBA} = \dfrac{SA}{AB} = \dfrac{a}{a\sqrt{3}} = \dfrac{1}{\sqrt{3}} \implies \widehat{SBA} = 30^\circ$.

</details>

**Bài tập 2 (Thông hiểu).** Cho hình chóp tứ giác đều $S.ABCD$ có tất cả các cạnh đều bằng $a$. Tính góc giữa cạnh bên $SA$ và mặt đáy $(ABCD)$.

<details>
<summary>Đáp án</summary>

Gọi $O = AC \cap BD \implies SO \perp (ABCD)$, nên góc là $\widehat{SAO}$.
Ta có $AO = \dfrac{AC}{2} = \dfrac{a\sqrt{2}}{2}$, $SA = a$.
$\cos\widehat{SAO} = \dfrac{AO}{SA} = \dfrac{\sqrt{2}}{2} \implies \widehat{SAO} = 45^\circ$.

</details>

**Bài tập 3 (Vận dụng).** Cho hình lập phương $ABCD.A'B'C'D'$ cạnh $a$. Tính $\sin$ của góc giữa đường thẳng $AC'$ và mặt đáy $(ABCD)$.

<details>
<summary>Đáp án</summary>

Hình chiếu của $C'$ lên $(ABCD)$ là $C$, nên góc là $\widehat{C'AC}$.
Trong $\triangle ACC'$ vuông tại $C$: $CC' = a$, $AC' = \sqrt{a^2 + a^2 + a^2} = a\sqrt{3}$.
Vậy $\sin\widehat{C'AC} = \dfrac{CC'}{AC'} = \dfrac{a}{a\sqrt{3}} = \dfrac{\sqrt{3}}{3}$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Quy trình $3$ bước tìm $(SB, (P))$:** Giao điểm ($B$) $+$ Hình chiếu vuông góc của $S$ lên $(P)$ ($H$) $\implies$ Góc nhọn **$\widehat{SBH}$** trong $\triangle SHB$ vuông tại $H$.
- **Luôn nhớ:** $0^\circ \le (d, (P)) \le 90^\circ$.
</div>
