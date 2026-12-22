---
layout: post
title: "Đường thẳng vuông góc với mặt phẳng"
chapter: '49'
order: 2
lang: vi
categories:
- chapter49
lesson_type: required
excerpt: "Điều kiện đường thẳng vuông góc với mặt phẳng, định lí ba đường vuông góc và phép chiếu vuông góc."
---

Một cột cờ dựng thẳng đứng trên mặt sân phẳng: nó không chỉ vuông góc với một vạch kẻ mà vuông góc với **mọi đường thẳng** trên mặt sân đi qua chân cột. Thế nhưng khi kiểm tra bằng thước góc thợ xây, ta không cần xoay thước đủ mọi hướng — chỉ cần đặt thước vuông góc theo **hai phương cắt nhau** là đủ bảo đảm cột cờ thẳng đứng hoàn toàn.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- chứng minh một đường thẳng **vuông góc với mặt phẳng** ($d \perp (P)$) bằng cách chỉ ra $d$ vuông góc với **hai đường thẳng cắt nhau** trong $(P)$;
- suy ra $d$ vuông góc với **mọi** đường thẳng nằm trong $(P)$ (kể cả những đường không đi qua giao điểm);
- phát biểu và vận dụng **định lí ba đường vuông góc** cùng các tính chất liên hệ giữa quan hệ song song và quan hệ vuông góc.

</div>

## Bài toán mở đầu

Khi dựng một chiếc cột đèn thẳng đứng trên sân bê tông phẳng, bác thợ chỉ dùng một chiếc ê-ke gỗ để kiểm tra xem cột có vuông góc với hai vạch kẻ đặt chéo nhau trên mặt sân hay không. Một học sinh thắc mắc: *"Trên mặt sân có vô số đường thẳng khác nhau. Tại sao chỉ kiểm tra vuông góc với đúng $2$ đường mà bác thợ dám chắc cột đèn đã vuông góc với cả mặt sân?"*

**Câu hỏi:** Điều kiện tối thiểu nào bảo đảm một đường thẳng vuông góc với **mọi** đường thẳng trong một mặt phẳng, và tại sao hai đường thẳng kiểm tra đó bắt buộc phải cắt nhau chứ không được song song?

## Trực giác và Khám phá

Để hiểu vì sao chỉ cần **hai đường thẳng cắt nhau**, hãy nhớ lại kiến thức vectơ: hai đường thẳng $a$ và $b$ cắt nhau nằm trong mặt phẳng $(P)$ có hai vectơ chỉ phương $\overrightarrow{u}_a$ và $\overrightarrow{u}_b$ **không cùng phương**. Nhờ vậy, vectơ chỉ phương của **bất kì** đường thẳng $c$ nào khác trong $(P)$ đều có thể biểu diễn thành tổng $m\overrightarrow{u}_a + n\overrightarrow{u}_b$.

Khi đường thẳng $d$ vuông góc với cả $a$ và $b$, tích vô hướng $\overrightarrow{u}_d \cdot \overrightarrow{u}_a = 0$ và $\overrightarrow{u}_d \cdot \overrightarrow{u}_b = 0$. Do đó:

$$\overrightarrow{u}_d \cdot (m\overrightarrow{u}_a + n\overrightarrow{u}_b) = m(\overrightarrow{u}_d \cdot \overrightarrow{u}_a) + n(\overrightarrow{u}_d \cdot \overrightarrow{u}_b) = 0.$$

Nói cách khác, $d$ tự động vuông góc với **mọi** đường thẳng $c$ nằm trong $(P)$! Ngược lại, nếu $a$ và $b$ song song nhau (như hai thanh ray tàu hoả), một cột nghiêng vuông góc với hai thanh ray vẫn có thể đổ dọc theo hướng của hai thanh ray — vì chúng chỉ kiểm soát được $1$ phương duy nhất!

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Đường thẳng vuông góc với mặt phẳng).** Đường thẳng $d$ gọi là **vuông góc với mặt phẳng $(P)$** (kí hiệu $d \perp (P)$) nếu $d$ vuông góc với **mọi đường thẳng** nằm trong mặt phẳng $(P)$.
</div>

<figure style="text-align:center;margin:1.1rem 0;">
  <img src="{{ '/public/images/chapter49/49_02_duong_vuong_goc_mat.svg' | relative_url }}" alt="Đường thẳng d vuông góc với mặt phẳng P" style="max-width:410px;width:100%;height:auto;border:1px solid #e2e8f0;border-radius:8px;">
</figure>

<div class="textbook-theorem" markdown="1">
**Định lí 1 (Dấu hiệu nhận biết $d \perp (P)$).** Nếu một đường thẳng $d$ **vuông góc với hai đường thẳng cắt nhau** $a$ và $b$ cùng thuộc mặt phẳng $(P)$ thì $d \perp (P)$.
</div>

<div class="textbook-theorem" markdown="1">
**Định lí 2 (Định lí ba đường vuông góc).** Cho đường thẳng $a$ nằm trong mặt phẳng $(P)$ và đường thẳng $b$ không nằm trong $(P)$ (và không vuông góc với $(P)$). Gọi $b'$ là **hình chiếu vuông góc** của $b$ lên $(P)$. Khi đó:

$$a \perp b \iff a \perp b'.$$
</div>

<div class="textbook-statement" markdown="1">
**Tính chất liên hệ giữa song song và vuông góc.**

- Nếu $d \perp (P)$ và $a \parallel d$ thì $a \perp (P)$.
- Hai đường thẳng phân biệt cùng vuông góc với một mặt phẳng thì **song song** với nhau.
- Nếu $d \perp (P)$ và $(Q) \parallel (P)$ thì $d \perp (Q)$.
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Lỗi sai thường gặp.**

- **Chọn hai đường thẳng song song trong $(P)$:** Chỉ ra $d \perp a$ và $d \perp b$ với $a \parallel b$ thì **không** suy ra được $d \perp (P)$. Luôn phải ghi rõ *"cắt nhau"* (ví dụ: *$AB$ và $SA$ cắt nhau tại $A$ trong $(SAB)$*).
- **Quên rằng $d \perp (P)$ suy ra $d \perp x$ với mọi $x \subset (P)$:** Rất nhiều bài chứng minh hai đường thẳng chéo nhau vuông góc (như $BD \perp SC$) chỉ cần $3$ dòng bằng cách chứng minh một đường vuông góc với mặt phẳng chứa đường kia!
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Mẫu hình chóp có cạnh bên $SA \perp$ đáy).** Cho hình chóp $S.ABCD$ có $SA \perp (ABCD)$ và đáy $ABCD$ là hình vuông. Chứng minh:
a) $BC \perp (SAB)$; $\qquad$ b) $BD \perp SC$.

*Lời giải.*

a) Ta có:
- $BC \perp AB$ (vì $ABCD$ là hình vuông);
- $BC \perp SA$ (vì $SA \perp (ABCD)$ và $BC \subset (ABCD)$).

Mà $AB$ và $SA$ cắt nhau tại $A$ trong mặt phẳng $(SAB)$, nên $BC \perp (SAB)$.

b) Trong mặt phẳng đáy $(ABCD)$, ta có $BD \perp AC$ (hai đường chéo hình vuông). Lại có $BD \perp SA$ (vì $SA \perp (ABCD)$). Vì $AC$ và $SA$ cắt nhau tại $A$ trong $(SAC)$, suy ra $BD \perp (SAC)$. Mà $SC \subset (SAC)$ nên **$BD \perp SC$**.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Hình chóp đáy tam giác vuông — mẫu dựng hai nét vuông góc).** Cho hình chóp $S.ABC$ có $SA \perp (ABC)$ và $\triangle ABC$ vuông tại $B$. Kẻ $AH \perp SB$ ($H \in SB$). Chứng minh $AH \perp (SBC)$ và $AH \perp SC$.

*Lời giải.*

- Theo giả thiết: $BC \perp AB$ và $BC \perp SA$ (do $SA \perp (ABC)$). Mà $AB$ cắt $SA$ tại $A$ nên $BC \perp (SAB)$.
- Vì $AH \subset (SAB)$ nên $BC \perp AH$, hay $AH \perp BC$.
- Kết hợp với $AH \perp SB$ (theo cách dựng) và $SB$ cắt $BC$ tại $B$ trong $(SBC)$, suy ra **$AH \perp (SBC)$**.
- Vì $SC \subset (SBC)$ nên **$AH \perp SC$**.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Vận dụng định lí ba đường vuông góc).** Cho hình chóp $S.ABCD$ có $SA \perp (ABCD)$ và đáy $ABCD$ là hình chữ nhật. Kẻ $AK \perp BD$ ($K \in BD$). Chứng minh $SK \perp BD$.

*Lời giải.*

Xét mặt phẳng đáy $(ABCD)$:
- Đường thẳng $BD$ nằm trong $(ABCD)$.
- Đường thẳng $SK$ có hình chiếu vuông góc lên $(ABCD)$ chính là đường thẳng $AK$ (vì $SA \perp (ABCD)$ nên hình chiếu của $S$ là $A$, hình chiếu của $K$ là $K$).
- Vì $BD \perp AK$ (theo cách dựng), áp dụng **định lí ba đường vuông góc** ta suy ra ngay $BD \perp SK$, hay $SK \perp BD$.
</div>

## Ứng dụng

- **Kiểm tra phương thẳng đứng trong xây dựng:** Thước thuỷ (ni-vô) hoặc dây dọi giúp kiểm tra cột nhà, tường xây vuông góc với sàn theo hai phương trực giao trên mặt phẳng ngang.
- **Chiếu hình 3D lên mặt phẳng 2D:** Phép chiếu vuông góc lên mặt phẳng là cơ sở của bản vẽ kĩ thuật (hình chiếu đứng, hình chiếu bằng, hình chiếu cạnh) và quá trình kết xuất bóng đổ trong đồ hoạ 3D.
- **Tính khoảng cách và góc trong không gian:** Mọi bài toán khoảng cách từ điểm đến mặt phẳng và góc giữa đường thẳng với mặt phẳng đều bắt đầu bằng việc xác định được đường thẳng vuông góc với mặt phẳng (chân đường cao).

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

![Minh họa mặt phẳng vuông góc với AA' và BC trong hình lập phương]({{ site.baseurl }}/public/images/chapter49/ex_49_02_cube_perp_planes.svg)

1. Cho hình lập phương $ABCD.A'B'C'D'$. Hãy kể tên hai mặt phẳng vuông góc với đường thẳng $AA'$ và hai mặt phẳng vuông góc với đường thẳng $BC$.

<details markdown="1">
<summary>Đáp án</summary>

- Hai mặt phẳng vuông góc với $AA'$: $(ABCD)$ và $(A'B'C'D')$.
- Hai mặt phẳng vuông góc với $BC$: $(ABB'A')$ và $(CDD'C')$.

</details>

2. Cho hình chóp $S.ABCD$ có $SA \perp (ABCD)$. Giải thích vì sao $SA \perp BD$ và $SA \perp CD$.

<details markdown="1">
<summary>Đáp án</summary>

Vì $SA \perp (ABCD)$ nên $SA$ vuông góc với **mọi** đường thẳng nằm trong $(ABCD)$. Do $BD \subset (ABCD)$ và $CD \subset (ABCD)$ nên $SA \perp BD$ và $SA \perp CD$.

</details>

### Bậc 2: Hiểu khái niệm

![Minh họa SA vuông góc mặt đáy và điều kiện hai đường cắt nhau]({{ site.baseurl }}/public/images/chapter49/ex_49_02_line_perp_plane.svg)

1. Vì sao trong Định lí 1 ($d \perp (P)$), hai đường thẳng $a$ và $b$ nằm trong $(P)$ bắt buộc phải **cắt nhau**?

<details markdown="1">
<summary>Đáp án</summary>

Nếu $a \parallel b$ thì $a$ và $b$ cùng một phương, nên $d \perp a$ và $d \perp b$ thực chất chỉ là **một** điều kiện vuông góc duy nhất. Khi đó $d$ có thể nghiêng tự do theo phương vuông góc với $a$ mà vẫn vuông góc với cả $a$ và $b$, nên chưa chắc vuông góc với $(P)$.

</details>

2. Cho đường thẳng $d \perp (P)$ và đường thẳng $a \parallel d$. Có suy ra được $a \perp (P)$ không?

<details markdown="1">
<summary>Đáp án</summary>

**Có.** Vì $a \parallel d$ nên với mọi đường thẳng $x \subset (P)$, góc $(a, x) = (d, x) = 90^\circ$. Do đó $a$ vuông góc với mọi đường thẳng trong $(P)$, tức $a \perp (P)$.

</details>

### Bậc 3: Phân tích và Chứng minh

1. Cho hình chóp $S.ABC$ có $SA \perp (ABC)$ và $\triangle ABC$ vuông tại $B$. Kẻ $AH \perp SB$ ($H \in SB$) và $AK \perp SC$ ($K \in SC$). Chứng minh rằng $SC \perp (AHK)$.

<details markdown="1">
<summary>Đáp án</summary>

- Như Ví dụ 2, ta có $BC \perp AB$ và $BC \perp SA \implies BC \perp (SAB) \implies BC \perp AH$.
- Kết hợp $AH \perp SB$ (GT) $\implies AH \perp (SBC) \implies AH \perp SC$.
- Lại có $AK \perp SC$ (GT), mà $AH$ và $AK$ cắt nhau tại $A$ trong $(AHK)$, suy ra **$SC \perp (AHK)$**.

</details>

2. Cho hình chóp $S.ABCD$ có $SA \perp (ABCD)$, đáy $ABCD$ là hình vuông. Gọi $H, K$ lần lượt là hình chiếu vuông góc của $A$ lên $SB$ và $SD$. Chứng minh rằng $SC \perp (AHK)$.

<details markdown="1">
<summary>Đáp án</summary>

- Tương tự Bài 1: $BC \perp (SAB) \implies BC \perp AH$, kết hợp $AH \perp SB \implies AH \perp (SBC) \implies AH \perp SC$.
- Chứng minh hoàn toàn tương tự ở mặt bên $(SAD)$: $CD \perp (SAD) \implies CD \perp AK$, kết hợp $AK \perp SD \implies AK \perp (SCD) \implies AK \perp SC$.
- Vì $SC \perp AH$ và $SC \perp AK$ ($AH$ cắt $AK$ tại $A$), nên **$SC \perp (AHK)$**.

</details>

### Bậc 4: So sánh và Tư duy phản biện

So sánh hai chiến thuật chứng minh hai đường thẳng $a$ và $b$ vuông góc trong không gian qua bảng sau:

| Phương pháp | Ý tưởng chính | Khi nào dùng thuận lợi |
| :--- | :--- | :--- |
| Dùng dấu hiệu $a \perp (P)$ | Chứng minh $a$ vuông góc với $2$ đường cắt nhau trong $(P)$ chứa $b$ | Khi $b$ nằm trong một mặt phẳng chứa nhiều yếu tố vuông góc sẵn (như $(SAC), (SAB)$) |
| Dùng định lí ba đường vuông góc | Chiếu $b$ xuống $(P)$ chứa $a$ thành $b'$ rồi chứng minh $a \perp b'$ | Khi đã có sẵn chân đường cao từ $b$ xuống $(P)$ (như $SA \perp (ABCD)$) |

Hãy cho biết trong Ví dụ 3 (chứng minh $SK \perp BD$), ngoài định lí ba đường vuông góc, ta có thể chứng minh bằng cách đưa $BD$ vuông góc với mặt phẳng nào?

<details markdown="1">
<summary>Đáp án</summary>

Ta có $BD \perp AK$ (cách dựng) và $BD \perp SA$ ($SA \perp (ABCD)$), suy ra $BD \perp (SAK)$, từ đó $BD \perp SK$. Hai cách hoàn toàn tương đương và bổ trợ cho nhau!

</details>

### Bậc 5: Khám phá mở rộng

Cho hình chóp $S.ABC$ có ba cạnh bên bằng nhau: $SA = SB = SC$. Gọi $H$ là hình chiếu vuông góc của đỉnh $S$ lên mặt phẳng đáy $(ABC)$. Dựa vào định lí Pythagore trong các tam giác vuông $\triangle SHA, \triangle SHB, \triangle SHC$, hãy khám phá xem điểm $H$ nằm ở vị trí đặc biệt nào của $\triangle ABC$!

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Để chứng minh $SA \perp (ABC)$, bạn An chỉ ra $SA \perp AB$ và $SA \perp CD$ với $CD \parallel AB$. Cách làm của An đúng hay sai?

<details>
<summary>Đáp án</summary>

**Sai!** Vì $AB$ và $CD$ song song (không cắt nhau), nên hai điều kiện này thực chất chỉ là một. Phải chứng minh $SA$ vuông góc với **hai đường thẳng cắt nhau** trong $(ABC)$ (ví dụ $AB$ và $AC$).

</details>

**Bài tập 2 (Thông hiểu).** Cho hình chóp $S.ABC$ có $SA \perp (ABC)$ và $\triangle ABC$ vuông tại $B$. Chứng minh $BC \perp SB$.

<details>
<summary>Đáp án</summary>

$BC \perp AB$ (GT) và $BC \perp SA$ ($SA \perp (ABC)$) $\implies BC \perp (SAB) \implies BC \perp SB$.

</details>

**Bài tập 3 (Vận dụng).** Cho hình chóp $S.ABCD$ có $SA \perp (ABCD)$, đáy $ABCD$ là hình thoi. Chứng minh $BD \perp SC$.

<details>
<summary>Đáp án</summary>

Vì $ABCD$ là hình thoi nên hai đường chéo vuông góc: $BD \perp AC$.
Mà $BD \perp SA$ ($SA \perp (ABCD)$) $\implies BD \perp (SAC) \implies BD \perp SC$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Chứng minh $d \perp (P)$:** Chỉ ra $d$ vuông góc với **hai đường thẳng cắt nhau** trong $(P)$.
- **Chiến thuật chứng minh $a \perp b$:** Đưa về chứng minh $a \perp (P)$ với $(P)$ chứa $b$, hoặc dùng định lí ba đường vuông góc ($a \perp b \iff a \perp b'$).
</div>
