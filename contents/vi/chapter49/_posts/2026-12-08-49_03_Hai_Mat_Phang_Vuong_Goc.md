---
layout: post
title: "Hai mặt phẳng vuông góc và góc nhị diện"
chapter: '49'
order: 3
lang: vi
categories:
- chapter49
lesson_type: required
excerpt: "Khái niệm góc nhị diện, góc phẳng nhị diện, điều kiện hai mặt phẳng vuông góc và các hình khối đứng (lăng trụ đứng, chóp đều)."
---

Khi mở một cuốn sách đặt trên mặt bàn, gáy sách đóng vai trò một đường thẳng bờ và hai trang sách tạo thành một **góc nhị diện**. Khi một trang sách dựng thẳng đứng $90^\circ$ so với mặt bàn, ta nói **hai mặt phẳng vuông góc nhau**. Trong chương trình GDPT 2018, khái niệm góc nhị diện giúp ta đo chính xác độ mở giữa hai mặt phẳng trong hình chóp và hình lăng trụ.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- xác định và tính số đo **góc phẳng nhị diện** của góc nhị diện $[P, d, Q]$ ($0^\circ \le \alpha \le 180^\circ$);
- chứng minh **hai mặt phẳng vuông góc** ($(P) \perp (Q)$) và vận dụng tính chất đường vuông góc với giao tuyến;
- nhận biết các hình khối đặc biệt: **hình lăng trụ đứng**, **hình chóp đều** và **hình chóp cụt đều**.

</div>

## Bài toán mở đầu

Một mái nhà chữ A gồm hai mái dốc gặp nhau tại đường nóc $d$. Để tính độ dốc của mái so với trần nhà nằm ngang (hoặc góc mở giữa hai mái tại đường nóc), người thợ mộc đặt thước đo góc áp sát vào hai mặt phẳng sao cho hai cạnh thước cùng vuông góc với đường nóc $d$.

**Câu hỏi:** Tại sao hai cạnh thước đo bắt buộc phải cùng **vuông góc với đường giao tuyến $d$** tại một điểm chung thì góc đo được mới phản ánh đúng độ mở của hai mặt phẳng, và điều kiện nào giúp hai mặt phẳng dựng vuông góc $90^\circ$ với nhau?

## Trực giác và Khám phá

Hãy tưởng tượng một cánh cửa xoay quanh bản lề thẳng đứng $d$ gắn trên tường:
- Khi cánh cửa mở một góc bất kì, hình tạo bởi mặt tường $(P)$, trục bản lề $d$ và mặt cánh cửa $(Q)$ là một **góc nhị diện** $[P, d, Q]$.
- Để đo xem cánh cửa mở rộng bao nhiêu độ, ta nhìn từ trên trần nhà nhìn thẳng xuống theo phương bản lề $d$: hai cạnh mép dưới của tường và cửa cùng **vuông góc với $d$**, tạo thành góc $\widehat{xOy}$ chính là **góc phẳng nhị diện**. Nếu bạn đặt thước nghiêng (không vuông góc với $d$), góc đo được sẽ bị méo đi và không còn cố định dọc theo bản lề $d$!
- Đặc biệt, khi cánh cửa mở đúng $90^\circ$ so với tường, mép dưới của cánh cửa vuông góc với mép tường — tức là trong mặt phẳng $(Q)$ có một đường thẳng vuông góc với $(P)$. Đó chính là điều kiện để **hai mặt phẳng vuông góc**.

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Góc nhị diện và góc phẳng nhị diện).** Hình gồm hai nửa mặt phẳng $(P), (Q)$ có chung bờ là đường thẳng $d$ gọi là **góc nhị diện**, kí hiệu $[P, d, Q]$.

Từ một điểm $O \in d$, vẽ hai tia $Ox \subset (P)$ và $Oy \subset (Q)$ cùng **vuông góc với $d$**. Góc $\widehat{xOy}$ gọi là **góc phẳng nhị diện** của góc nhị diện đã cho (có số đo từ $0^\circ$ đến $180^\circ$).
</div>

<figure style="text-align:center;margin:1.1rem 0;">
  <img src="{{ '/public/images/chapter49/49_03_goc_nhi_dien.svg' | relative_url }}" alt="Góc nhị diện giữa hai mặt phẳng P và Q" style="max-width:410px;width:100%;height:auto;border:1px solid #e2e8f0;border-radius:8px;">
</figure>

<div class="textbook-theorem" markdown="1">
**Định lí 1 (Điều kiện và tính chất hai mặt phẳng vuông góc).**

1. **Dấu hiệu nhận biết:** Nếu mặt phẳng $(P)$ **chứa một đường thẳng** vuông góc với mặt phẳng $(Q)$ thì $(P) \perp (Q)$.
2. **Tính chất 1 (Đường vuông góc giao tuyến):** Nếu hai mặt phẳng $(P) \perp (Q)$ cắt nhau theo giao tuyến $d$, thì mọi đường thẳng nằm trong $(P)$ và **vuông góc với giao tuyến $d$** đều **vuông góc với mặt phẳng $(Q)$**.
3. **Tính chất 2 (Giao tuyến của hai mặt cùng vuông góc mặt thứ ba):** Nếu hai mặt phẳng $(P)$ và $(Q)$ cắt nhau theo giao tuyến $d$ và cùng vuông góc với mặt phẳng $(R)$ thì **$d \perp (R)$**.
</div>

<div class="textbook-statement" markdown="1">
**Một số hình khối đứng và đều thường gặp.**

- **Hình lăng trụ đứng:** Có các cạnh bên vuông góc với mặt đáy (các mặt bên đều là hình chữ nhật và vuông góc với đáy). Nếu đáy là đa giác đều thì gọi là *lăng trụ đều*.
- **Hình chóp đều:** Đáy là đa giác đều và các cạnh bên bằng nhau; chân đường cao hạ từ đỉnh trùng với **tâm đường tròn ngoại tiếp đáy**.
- **Hình chóp cụt đều:** Phần hình chóp đều nằm giữa mặt đáy và một mặt phẳng song song với đáy cắt hình chóp; các mặt bên là các **hình thang cân** bằng nhau.
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Lỗi sai thường gặp.**

- **Xác định sai góc phẳng nhị diện vì chọn hai tia không vuông góc với bờ $d$:** Với góc nhị diện $[S, BC, A]$, nhiều bạn nối bừa $SA$ và $AB$ mà không kiểm tra xem $SB$ và $AB$ có vuông góc với $BC$ hay không!
- **Nhầm góc nhị diện với góc giữa hai mặt phẳng:** Góc giữa hai mặt phẳng luôn nằm trong $[0^\circ; 90^\circ]$, còn góc nhị diện $[P, d, Q]$ có thể là góc **tù** (từ $0^\circ$ đến $180^\circ$).
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Chứng minh hai mặt phẳng vuông góc và tìm góc nhị diện).** Cho hình chóp $S.ABCD$ có $SA \perp (ABCD)$ và đáy $ABCD$ là hình vuông. Chứng minh $(SAC) \perp (SBD)$ và xác định góc phẳng nhị diện $[S, BC, A]$.

*Lời giải.*

- Trong đáy hình vuông $ABCD$, $BD \perp AC$. Lại có $BD \perp SA$ ($SA \perp (ABCD)$), suy ra $BD \perp (SAC)$. Vì $BD \subset (SBD)$ nên **$(SBD) \perp (SAC)$**.
- Xét góc nhị diện $[S, BC, A]$ có bờ là $BC$:
  - Trong $(ABCD)$: $BA \perp BC$ tại $B$.
  - Vì $BC \perp AB$ và $BC \perp SA$ nên $BC \perp (SAB) \implies SB \perp BC$ tại $B$.
  Vậy góc phẳng nhị diện của $[S, BC, A]$ là **$\widehat{SBA}$**.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Vận dụng tính chất mặt bên vuông góc với đáy).** Cho hình chóp $S.ABC$ có mặt bên $(SAB)$ là tam giác đều cạnh $a$ và nằm trong mặt phẳng vuông góc với đáy $(ABC)$. Tính chiều cao $SH$ của hình chóp.

*Lời giải.*

Hai mặt phẳng $(SAB)$ và $(ABC)$ vuông góc với nhau và cắt nhau theo giao tuyến $AB$.

Gọi $H$ là trung điểm của $AB$. Vì $\triangle SAB$ đều cạnh $a$ nên $SH \perp AB$ và $SH = \dfrac{a\sqrt{3}}{2}$.

Theo Tính chất 1 (đường thẳng nằm trong $(SAB)$ vuông góc với giao tuyến $AB$), suy ra **$SH \perp (ABC)$**. Vậy chiều cao của hình chóp là $SH = \dfrac{a\sqrt{3}}{2}$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Tính góc phẳng nhị diện trong hình chóp tứ giác đều).** Cho hình chóp tứ giác đều $S.ABCD$ có cạnh đáy $a$ và cạnh bên $SA = a$. Gọi $O$ là tâm của đáy $ABCD$. Tính $\cos$ của góc phẳng nhị diện $[S, BC, O]$.

*Lời giải.*

Gọi $M$ là trung điểm của $BC$.
- Vì $O$ là tâm hình vuông $ABCD$ và $M$ là trung điểm $BC$ nên $OM \perp BC$ và $OM = \dfrac{a}{2}$.
- Vì $\triangle SBC$ đều cạnh $a$ nên $SM \perp BC$ và $SM = \dfrac{a\sqrt{3}}{2}$.

Hai tia $MO \subset (OBC)$ và $MS \subset (SBC)$ cùng vuông góc với bờ $BC$ tại $M$, nên góc phẳng nhị diện là $\widehat{SMO}$.

Vì $SO \perp (ABCD)$ nên $\triangle SOM$ vuông tại $O$:

$$\cos\widehat{SMO} = \dfrac{OM}{SM} = \dfrac{\dfrac{a}{2}}{\dfrac{a\sqrt{3}}{2}} = \dfrac{1}{\sqrt{3}} = \dfrac{\sqrt{3}}{3}.$$
</div>

## Ứng dụng

- **Xác định đường cao hình chóp từ mặt bên vuông góc đáy:** Khi gặp giả thiết *"mặt bên $(SAB)$ vuông góc với đáy"*, ta chỉ cần hạ đường cao từ $S$ xuống giao tuyến $AB$ là có ngay đường cao của cả hình chóp — đây là mẫu hình xuất hiện dày đặc trong các bài toán thể tích.
- **Kiến trúc và cơ khí:** Đảm bảo tường đứng vuông góc với sàn, góc mở bản lề, và độ nghiêng mái nhà đều chính là ứng dụng trực tiếp của góc nhị diện và hai mặt phẳng vuông góc.
- **Thiết kế bao bì, thùng chứa dạng chóp cụt đều:** Thùng đựng cát, phễu công nghiệp hay chao đèn thường có dạng hình chóp cụt đều với các mặt bên là hình thang cân.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

![Minh họa góc phẳng nhị diện [S, BC, A] bằng 45 độ]({{ site.baseurl }}/public/images/chapter49/ex_49_03_dihedral_45.svg)

1. Cho hình lập phương $ABCD.A'B'C'D'$. Hãy chỉ ra một mặt phẳng vuông góc với $(ABCD)$ và đi qua đường chéo $AC$.

<details markdown="1">
<summary>Đáp án</summary>

Mặt phẳng **$(ACC'A')$** đi qua $AC$ và chứa $AA' \perp (ABCD)$, nên $(ACC'A') \perp (ABCD)$.

</details>

2. Cho hình chóp $S.ABC$ có $SA \perp (ABC)$, $SA = AB = a$ và $\triangle ABC$ vuông tại $B$. Tính số đo góc nhị diện $[S, BC, A]$.

<details markdown="1">
<summary>Đáp án</summary>

Ta có $AB \perp BC$ và $BC \perp (SAB) \implies SB \perp BC$. Vậy góc phẳng nhị diện là $\widehat{SBA}$.
Trong $\triangle SAB$ vuông cân tại $A$ ($SA = AB = a$), ta được $\widehat{SBA} = 45^\circ$.

</details>

### Bậc 2: Hiểu khái niệm

![Minh họa giao tuyến d của hai mặt phẳng cùng vuông góc (R)]({{ site.baseurl }}/public/images/chapter49/ex_49_03_two_planes_perp.svg)

1. Phân biệt sự khác nhau về khoảng giá trị giữa **góc giữa hai mặt phẳng** và **góc nhị diện**.

<details markdown="1">
<summary>Đáp án</summary>

- **Góc giữa hai mặt phẳng** cắt nhau luôn nằm trong $[0^\circ; 90^\circ]$ (lấy góc nhọn hoặc vuông).
- **Góc nhị diện** $[P, d, Q]$ tạo bởi hai *nửa mặt phẳng* có chung bờ $d$ nên góc phẳng nhị diện nằm trong $[0^\circ; 180^\circ]$ (có thể nhọn, vuông hoặc tù).

</details>

2. Nếu hai mặt phẳng $(P)$ và $(Q)$ cùng vuông góc với mặt phẳng $(R)$ và cắt nhau theo giao tuyến $d$, thì đường thẳng $d$ có quan hệ gì với $(R)$?

<details markdown="1">
<summary>Đáp án</summary>

Theo Tính chất 2 của hai mặt phẳng vuông góc, giao tuyến $d$ **vuông góc với mặt phẳng $(R)$** ($d \perp (R)$).

</details>

### Bậc 3: Phân tích và Chứng minh

1. Cho hình chóp $S.ABCD$ có đáy $ABCD$ là hình vuông cạnh $a$, mặt bên $(SAB)$ là tam giác đều và nằm trong mặt phẳng vuông góc với đáy $(ABCD)$. Gọi $H$ là trung điểm $AB$. Chứng minh $(SAD) \perp (SAB)$ và $(SHC) \perp (ABCD)$.

<details markdown="1">
<summary>Đáp án</summary>

- Vì $(SAB) \perp (ABCD)$ theo giao tuyến $AB$, mà $AD \subset (ABCD)$ và $AD \perp AB$, suy ra $AD \perp (SAB)$. Vì $AD \subset (SAD)$ nên **$(SAD) \perp (SAB)$**.
- Trong $\triangle SAB$ đều, $SH \perp AB \implies SH \perp (ABCD)$ (do $(SAB) \perp (ABCD)$). Vì $SH \subset (SHC)$ nên **$(SHC) \perp (ABCD)$**.

</details>

2. Cho tứ diện $ABCD$ có $(ABC) \perp (DBC)$, trong đó $\triangle ABC$ và $\triangle DBC$ đều là các tam giác đều cạnh $a$. Tính số đo góc nhị diện $[A, BC, D]$ và tính độ dài cạnh $AD$.

<details markdown="1">
<summary>Đáp án</summary>

Gọi $M$ là trung điểm của $BC$. Vì $\triangle ABC$ và $\triangle DBC$ đều cạnh $a$ nên $AM \perp BC$, $DM \perp BC$ và $AM = DM = \dfrac{a\sqrt{3}}{2}$.
- Góc phẳng nhị diện của $[A, BC, D]$ là $\widehat{AMD}$. Vì $(ABC) \perp (DBC)$ và $AM \perp BC$ nên $AM \perp (DBC) \implies AM \perp DM$, suy ra góc nhị diện bằng **$90^\circ$**.
- Trong $\triangle AMD$ vuông tại $M$: $AD = \sqrt{AM^2 + DM^2} = \sqrt{\dfrac{3a^2}{4} + \dfrac{3a^2}{4}} = \dfrac{a\sqrt{6}}{2}$.

</details>

### Bậc 4: So sánh và Tư duy phản biện

So sánh ba hình khối đặc biệt trong bảng sau:

| Hình khối | Đáy | Cạnh bên / Mặt bên | Vị trí chân đường cao |
| :--- | :--- | :--- | :--- |
| Hình lăng trụ đứng | Đa giác bất kì | Cạnh bên $\perp$ đáy; mặt bên là hình chữ nhật | Chính là các đỉnh đáy |
| Hình chóp đều | Đa giác đều | Cạnh bên bằng nhau; mặt bên là tam giác cân | Tâm đường tròn ngoại tiếp đáy |
| Hình chóp cụt đều | Hai đa giác đều đồng dạng | Mặt bên là hình thang cân | Nối tâm hai đáy |

Hãy giải thích: Một hình lăng trụ đứng có đáy là tam giác đều thì có gọi là *hình lăng trụ đều* không? Và một hình chóp có đáy là hình vuông nhưng các cạnh bên không bằng nhau thì có phải là *hình chóp đều* không?

<details markdown="1">
<summary>Đáp án</summary>

- Lăng trụ đứng có đáy là tam giác đều chính là **lăng trụ tam giác đều**.
- Hình chóp có đáy là hình vuông nhưng các cạnh bên không bằng nhau thì **không phải** hình chóp đều (ví dụ hình chóp $S.ABCD$ có $SA \perp (ABCD)$ đáy hình vuông thì $SA < SB < SC$, không phải chóp đều!).

</details>

### Bậc 5: Khám phá mở rộng

Trong hình chóp tứ giác đều $S.ABCD$, góc phẳng nhị diện $[S, BC, A]$ luôn là góc nhọn. Liệu ta có thể dựng một hình chóp $S.ABCD$ đáy hình vuông $ABCD$ sao cho góc nhị diện $[S, BC, A]$ là một **góc tù** (lớn hơn $90^\circ$) hay không? Nếu có, hình chiếu $H$ của đỉnh $S$ lên mặt phẳng đáy $(ABCD)$ phải nằm ở miền nào ngoài hình vuông $ABCD$?

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Cho hình chóp $S.ABC$ có $SA \perp (ABC)$. Mặt phẳng $(SAB)$ có vuông góc với $(ABC)$ không? Vì sao?

<details>
<summary>Đáp án</summary>

Có, vì mặt phẳng $(SAB)$ chứa đường thẳng $SA \perp (ABC)$.

</details>

**Bài tập 2 (Thông hiểu).** Cho hình chóp $S.ABC$ có hai mặt bên $(SAB)$ và $(SAC)$ cùng vuông góc với mặt phẳng đáy $(ABC)$. Khẳng định nào đúng về cạnh bên $SA$?

<details>
<summary>Đáp án</summary>

Vì $(SAB) \perp (ABC)$, $(SAC) \perp (ABC)$ và hai mặt phẳng $(SAB), (SAC)$ cắt nhau theo giao tuyến $SA$, nên **$SA \perp (ABC)$**!

</details>

**Bài tập 3 (Vận dụng).** Cho hình chóp $S.ABCD$ có đáy $ABCD$ là hình vuông cạnh $a$, $SA \perp (ABCD)$ và $SA = a$. Tính số đo góc nhị diện $[S, CD, A]$.

<details>
<summary>Đáp án</summary>

Giao tuyến là $CD$. Ta có $AD \perp CD$ và $SD \perp CD$ (do $CD \perp (SAD)$), nên góc phẳng nhị diện là $\widehat{SDA}$.
Trong $\triangle SAD$ vuông cân tại $A$ ($SA = AD = a$), ta có $\widehat{SDA} = 45^\circ$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Chứng minh $(P) \perp (Q)$:** Tìm một đường thẳng $d \subset (P)$ sao cho $d \perp (Q)$.
- **Tìm góc nhị diện $[P, d, Q]$:** Từ một điểm $O \in d$, dựng hai tia $Ox \subset (P)$ và $Oy \subset (Q)$ cùng vuông góc với bờ $d$; số đo bằng $\widehat{xOy} \in [0^\circ; 180^\circ]$.
- **Kinh nghiệm:** Hai mặt cùng vuông góc mặt thứ ba $\implies$ giao tuyến của chúng vuông góc mặt thứ ba.
</div>
