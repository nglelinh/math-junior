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

Khi mở một cuốn sách đặt trên bàn, gáy sách là một đường thẳng và hai trang sách tạo thành một **góc nhị diện**. Khi trang sách dựng thẳng đứng $90^\circ$ so với mặt bàn, ta nói **hai mặt phẳng vuông góc nhau**. Chỉ cần một mặt phẳng chứa một đường thẳng vuông góc với mặt phẳng kia là đủ kết luận chúng vuông góc!

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- xác định **góc phẳng nhị diện** của một góc nhị diện $[P, d, Q]$;
- chứng minh **hai mặt phẳng vuông góc** ($(P) \perp (Q)$) và sử dụng tính chất giao tuyến của chúng;
- nhận biết hình lăng trụ đứng, hình chóp đều và hình chóp cụt đều.

</div>

## Góc nhị diện và hai mặt phẳng vuông góc

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Góc nhị diện và góc phẳng nhị diện).** Hình gồm hai nửa mặt phẳng $(P), (Q)$ có chung bờ là đường thẳng $d$ gọi là **góc nhị diện**, kí hiệu $[P, d, Q]$.
Từ một điểm $O \in d$, vẽ hai tia $Ox \subset (P)$ và $Oy \subset (Q)$ cùng **vuông góc với $d$**; góc $\widehat{xOy}$ ($0^\circ \le \widehat{xOy} \le 180^\circ$) gọi là **góc phẳng nhị diện** (số đo của góc nhị diện).
</div>

<div class="textbook-theorem" markdown="1">
**Định lí 1 (Hai mặt phẳng vuông góc).**
1. **Dấu hiệu nhận biết:** Nếu mặt phẳng $(P)$ **chứa một đường thẳng** vuông góc với mặt phẳng $(Q)$ thì $(P) \perp (Q)$.
2. **Tính chất quan trọng:** Nếu hai mặt phẳng $(P) \perp (Q)$ cắt nhau theo giao tuyến $d$, thì mọi đường thẳng nằm trong $(P)$ mà **vuông góc với giao tuyến $d$** đều **vuông góc với mặt phẳng $(Q)$**!
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Cho hình chóp $S.ABCD$ có $SA \perp (ABCD)$ và đáy $ABCD$ là hình vuông. Chứng minh $(SAC) \perp (SBD)$ và tìm góc phẳng nhị diện $[S, BC, A]$.

- Ta có $BD \perp AC$ và $BD \perp SA \implies BD \perp (SAC)$. Mà $BD \subset (SBD)$ nên **$(SBD) \perp (SAC)$**.
- Xét góc nhị diện $[S, BC, A]$ (bờ là $BC$): có $AB \perp BC$ (trong đáy) và $SB \perp BC$ (vì $BC \perp (SAB)$). Vậy góc phẳng nhị diện chính là **$\widehat{SBA}$**!
</div>

## Bài tập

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
- **Chứng minh $(P) \perp (Q)$:** tìm $a \subset (P)$ sao cho $a \perp (Q)$.
- **Tìm góc nhị diện bờ $d$:** tại một điểm trên $d$, dựng $2$ tia nằm trong $2$ mặt và cùng $\perp d$.
</div>
