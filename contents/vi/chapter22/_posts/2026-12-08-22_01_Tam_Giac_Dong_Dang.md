---
layout: post
title: "Hai tam giác đồng dạng"
chapter: '22'
order: 1
lang: vi
categories:
- chapter22
lesson_type: required
excerpt: "Định nghĩa hai tam giác đồng dạng, tỉ số đồng dạng k và định lí tạo tam giác đồng dạng từ đường thẳng song song."
---

Khi phóng to hay thu nhỏ một bức ảnh tam giác trên điện thoại, kích thước các cạnh thay đổi theo cùng một tỉ lệ, nhưng hình dáng và số đo các góc vẫn giữ nguyên vẹn. Hai tam giác có hình dáng giống hệt nhau nhưng khác kích thước như vậy gọi là **hai tam giác đồng dạng**.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- nắm vững định nghĩa hai tam giác đồng dạng và đọc **đúng thứ tự các đỉnh tương ứng**;
- tính **tỉ số đồng dạng $k$** và độ dài các cạnh chưa biết;
- vận dụng định lí đường thẳng song song tạo thành tam giác mới đồng dạng với tam giác đã cho.

</div>

## Định nghĩa hai tam giác đồng dạng

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Tam giác đồng dạng).** $\triangle A'B'C'$ gọi là **đồng dạng** với $\triangle ABC$ (kí hiệu $\triangle A'B'C' \backsim \triangle ABC$) nếu:

$$\widehat{A'} = \widehat{A}, \quad \widehat{B'} = \widehat{B}, \quad \widehat{C'} = \widehat{C} \qquad \text{và} \qquad \dfrac{A'B'}{AB} = \dfrac{B'C'}{BC} = \dfrac{C'A'}{CA} = k.$$

Số $k$ gọi là **tỉ số đồng dạng** của $\triangle A'B'C'$ đối với $\triangle ABC$.
</div>

**Tính chất cơ bản:**
- Nếu $\triangle A'B'C' \backsim \triangle ABC$ theo tỉ số $k$ thì $\triangle ABC \backsim \triangle A'B'C'$ theo tỉ số $\dfrac{1}{k}$.
- Hai tam giác bằng nhau là hai tam giác đồng dạng với tỉ số $k = 1$.
- Tỉ số hai chu vi bằng tỉ số đồng dạng $k$.

## Định lí tạo tam giác đồng dạng từ đường song song

<div class="textbook-theorem" markdown="1">
**Định lí 1.** Nếu một đường thẳng cắt hai cạnh của tam giác và song song với cạnh còn lại thì nó tạo thành một tam giác mới **đồng dạng** với tam giác đã cho. (Định lí vẫn đúng nếu đường thẳng cắt phần kéo dài của hai cạnh.)
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Cho $\triangle ABC$ có $MN \parallel BC$ ($M \in AB, N \in AC$), biết $AM = 3\text{ cm}, AB = 9\text{ cm}$ và chu vi $\triangle ABC$ bằng $24\text{ cm}$. Tính chu vi $\triangle AMN$.

Vì $MN \parallel BC$ nên $\triangle AMN \backsim \triangle ABC$ với tỉ số đồng dạng $k = \dfrac{AM}{AB} = \dfrac{3}{9} = \dfrac{1}{3}$.
Suy ra chu vi $\triangle AMN$ bằng $\dfrac{1}{3} \cdot 24 = 8\text{ cm}$.
</div>

## Bài tập

**Bài tập 1 (Nhận biết).** Cho $\triangle MNP \backsim \triangle ABC$ theo tỉ số $k = \dfrac{2}{3}$. Biết $AB = 9\text{ cm}$, tính $MN$.

<details>
<summary>Đáp án</summary>

$\dfrac{MN}{AB} = \dfrac{2}{3} \implies MN = \dfrac{2}{3} \cdot 9 = 6\text{ cm}$.

</details>

**Bài tập 2 (Thông hiểu).** Cho $\triangle ABC$ có $AB = 4\text{ cm}, BC = 6\text{ cm}, AC = 5\text{ cm}$, biết $\triangle DEF \backsim \triangle ABC$ với chu vi $\triangle DEF$ bằng $30\text{ cm}$. Tính các cạnh của $\triangle DEF$.

<details>
<summary>Đáp án</summary>

Chu vi $\triangle ABC = 4 + 6 + 5 = 15\text{ cm}$.
Tỉ số đồng dạng $k = \dfrac{30}{15} = 2$.
Vậy $DE = 8\text{ cm}$, $EF = 12\text{ cm}$, $DF = 10\text{ cm}$.

</details>

**Bài tập 3 (Vận dụng).** Cho hình thang $ABCD$ ($AB \parallel CD$), hai đường chéo $AC$ và $BD$ cắt nhau tại $O$. Chứng minh $\triangle OAB \backsim \triangle OCD$.

<details>
<summary>Đáp án</summary>

Trong $\triangle OCD$, đường thẳng $AB \parallel CD$ cắt hai đường thẳng chứa hai cạnh $OC$ và $OD$ (kéo dài qua $O$). Theo Định lí 1 (trường hợp cắt phần kéo dài), $\triangle OAB \backsim \triangle OCD$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- $\triangle A'B'C' \backsim \triangle ABC$: các góc tương ứng bằng nhau, các cạnh tương ứng tỉ lệ theo tỉ số $k$.
- Đường thẳng song song với một cạnh cắt hai cạnh kia (hoặc phần kéo dài) tạo ra tam giác mới đồng dạng với tam giác đã cho.
</div>
