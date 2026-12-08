---
layout: post
title: "Vị trí tương đối của đường thẳng và đường tròn"
chapter: '29'
order: 4
lang: vi
categories:
- chapter29
lesson_type: required
excerpt: "Ba vị trí tương đối giữa đường thẳng và đường tròn, dấu hiệu nhận biết tiếp tuyến và tính chất hai tiếp tuyến cắt nhau."
---

Một bánh xe hình tròn chạm mặt đường tại **đúng một điểm** — mặt đường chính là **tiếp tuyến** của bánh xe, và bán kính nối tâm bánh xe tới điểm chạm luôn vuông góc với mặt đường. Khi đường thẳng dịch gần vào tâm hơn thì trở thành **cát tuyến** cắt tại hai điểm, còn dịch ra xa hơn thì không chạm vào đường tròn nữa.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- nhận biết $3$ vị trí tương đối của đường thẳng và đường tròn dựa vào khoảng cách $d$ từ tâm đến đường thẳng so với bán kính $R$;
- vận dụng **tính chất** và **dấu hiệu nhận biết tiếp tuyến**;
- chứng minh và áp dụng **tính chất của hai tiếp tuyến cắt nhau**.

</div>

## Ba vị trí tương đối và tiếp tuyến

Xét đường tròn $(O; R)$ và đường thẳng $a$, gọi $d$ là khoảng cách từ tâm $O$ đến $a$:

| Vị trí tương đối | Số điểm chung | Hệ thức giữa $d$ và $R$ | Tên gọi đường thẳng $a$ |
|---|---|---|---|
| **Cắt nhau** | $2$ | $d < R$ | Cát tuyến |
| **Tiếp xúc nhau** | $1$ | $d = R$ | **Tiếp tuyến** (điểm chung là tiếp điểm) |
| **Không giao nhau** | $0$ | $d > R$ | — |

<div class="textbook-theorem" markdown="1">
**Tính chất 1 (Tiếp tuyến).** Nếu đường thẳng $a$ là tiếp tuyến của đường tròn $(O)$ tại tiếp điểm $C$ thì $a$ **vuông góc** với bán kính $OC$ ($a \perp OC$).
Ngược lại, nếu đường thẳng đi qua một điểm $C$ của $(O)$ và vuông góc với bán kính $OC$ thì nó là tiếp tuyến của $(O)$.
</div>

<div class="textbook-theorem" markdown="1">
**Định lí 1 (Hai tiếp tuyến cắt nhau).** Nếu hai tiếp tuyến của $(O)$ cắt nhau tại điểm $M$ (với $A, B$ là hai tiếp điểm) thì:
1. $MA = MB$ (điểm $M$ cách đều hai tiếp điểm);
2. $MO$ là **tia phân giác** của góc $\widehat{AMB}$;
3. $OM$ là **tia phân giác** của góc $\widehat{AOB}$ (và $OM$ là đường trung trực của $AB$).
</div>

## Minh hoạ: Đường thẳng tiến vào đường tròn

Hãy bấm **Tạm dừng / Chạy tự động** hoặc kéo thanh trượt khoảng cách $d$ để thấy đường thẳng chuyển mượt từ **cát tuyến** ($2$ giao điểm) qua trạng thái **tiếp tuyến** ($d = R$, màu đỏ) rồi rời ra ngoài:

{% include interactive-frame.html path="interactives/chapter29/circle-chords-tangents.html" title="Minh hoạ: Vị trí tương đối đường thẳng và đường tròn" description="Quan sát chuyển động của đường thẳng khi khoảng cách d thay đổi so với bán kính R." height="450px" %}

## Bài tập

**Bài tập 1 (Nhận biết).** Cho đường tròn $(O; 6\text{ cm})$ và đường thẳng $a$ cách $O$ một khoảng $d = 6\text{ cm}$. Vị trí tương đối của $a$ và $(O)$ là gì?

<details>
<summary>Đáp án</summary>

Vì $d = R = 6\text{ cm}$ nên đường thẳng $a$ **tiếp xúc** với $(O)$ ($a$ là tiếp tuyến của $(O)$).

</details>

**Bài tập 2 (Thông hiểu).** Từ điểm $M$ nằm ngoài $(O; 5\text{ cm})$, kẻ tiếp tuyến $MA$ với $(O)$ ($A$ là tiếp điểm). Biết $OM = 13\text{ cm}$, tính độ dài đoạn $MA$.

<details>
<summary>Đáp án</summary>

Vì $MA$ là tiếp tuyến nên $MA \perp OA$ ($\triangle OAM$ vuông tại $A$).
Theo định lí Pythagore: $MA = \sqrt{OM^2 - OA^2} = \sqrt{13^2 - 5^2} = 12\text{ cm}$.

</details>

**Bài tập 3 (Vận dụng).** Từ điểm $M$ ngoài $(O)$, kẻ hai tiếp tuyến $MA, MB$ ($A, B$ là tiếp điểm). Biết $\widehat{AMB} = 60^\circ$ và $OA = 4\text{ cm}$. Tính độ dài đoạn $OM$.

<details>
<summary>Đáp án</summary>

Theo tính chất hai tiếp tuyến cắt nhau, $MO$ là tia phân giác $\widehat{AMB}$ nên $\widehat{AMO} = 30^\circ$.
Trong $\triangle OAM$ vuông tại $A$: $OM = \dfrac{OA}{\sin 30^\circ} = \dfrac{4}{0{,}5} = 8\text{ cm}$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Tiếp tuyến tại $C \iff$ đi qua $C \in (O)$ và vuông góc bán kính $OC$ ($d = R$).
- Hai tiếp tuyến $MA, MB$ cắt nhau tại $M$: $MA = MB$, $MO$ và $OM$ lần lượt là phân giác góc ở $M$ và ở $O$.
</div>
