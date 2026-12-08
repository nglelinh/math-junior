---
layout: post
title: "Đường trung bình của tam giác"
chapter: '21'
order: 2
lang: vi
categories:
- chapter21
lesson_type: required
excerpt: "Định nghĩa đường trung bình của tam giác, tính chất song song bằng nửa cạnh thứ ba và cách đo khoảng cách gián tiếp."
---

Nếu nối hai **trung điểm** của hai cạnh trong một tam giác, đường nối đó có hai tính chất cực kì đẹp: nó luôn **song song** với cạnh thứ ba và có độ dài đúng bằng **một nửa** cạnh thứ ba. Trong thực tế, nếu có một hồ nước nằm giữa hai điểm $B$ và $C$ không thể kéo thước đo trực tiếp, người ta chỉ cần chọn một điểm $A$ trên bờ, đo hai trung điểm $M, N$ rồi nhân đôi đoạn $MN$!

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- nhận biết **đường trung bình** của tam giác (đoạn nối trung điểm hai cạnh);
- phát biểu và chứng minh tính chất đường trung bình bằng định lí Thalès đảo;
- vận dụng đường trung bình để chứng minh song song, trung điểm và tính độ dài.

</div>

## Định nghĩa và tính chất

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Đường trung bình).** **Đường trung bình của tam giác** là đoạn thẳng nối **trung điểm hai cạnh** của tam giác. (Mỗi tam giác có $3$ đường trung bình.)
</div>

<div class="textbook-theorem" markdown="1">
**Định lí 1 (Tính chất đường trung bình).** Đường trung bình của tam giác thì **song song với cạnh thứ ba** và **bằng nửa cạnh ấy**:

Nếu $M, N$ lần lượt là trung điểm của $AB, AC$ thì $MN \parallel BC$ và $MN = \dfrac{1}{2} BC$.
</div>

*(Chứng minh: Vì $\dfrac{AM}{AB} = \dfrac{AN}{AC} = \dfrac{1}{2}$ nên theo định lí Thalès đảo $MN \parallel BC$, và theo hệ quả Thalès $\dfrac{MN}{BC} = \dfrac{1}{2}$.)*

**Tính chất bổ sung:** Đường thẳng đi qua trung điểm một cạnh của tam giác và song song với cạnh thứ hai thì **đi qua trung điểm cạnh thứ ba**.

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Cho $\triangle ABC$ có $AB = 6\text{ cm}, BC = 8\text{ cm}, CA = 10\text{ cm}$. Gọi $M, N, P$ lần lượt là trung điểm của $AB, BC, CA$. Tính chu vi $\triangle MNP$.

Ba cạnh của $\triangle MNP$ chính là $3$ đường trung bình của $\triangle ABC$, nên:
$MN = \dfrac{AC}{2} = 5\text{ cm}$, $NP = \dfrac{AB}{2} = 3\text{ cm}$, $PM = \dfrac{BC}{2} = 4\text{ cm}$.
Chu vi $\triangle MNP$: $5 + 3 + 4 = 12\text{ cm}$ (đúng bằng nửa chu vi $\triangle ABC$!).
</div>

## Bài tập

**Bài tập 1 (Nhận biết).** Đoạn thẳng nối hai trung điểm hai cạnh bên của một tam giác dài $7{,}5\text{ cm}$. Độ dài cạnh đáy của tam giác đó là bao nhiêu?

<details>
<summary>Đáp án</summary>

Độ dài cạnh đáy bằng $2 \cdot 7{,}5 = 15\text{ cm}$.

</details>

**Bài tập 2 (Thông hiểu).** Cho tứ giác $ABCD$ bất kì. Gọi $M, N, P, Q$ lần lượt là trung điểm của $AB, BC, CD, DA$. Chứng minh tứ giác $MNPQ$ là hình bình hành.

<details>
<summary>Đáp án</summary>

- Trong $\triangle ABC$, $MN$ là đường trung bình $\implies MN \parallel AC$ và $MN = \dfrac{1}{2}AC$.
- Trong $\triangle ADC$, $QP$ là đường trung bình $\implies QP \parallel AC$ và $QP = \dfrac{1}{2}AC$.
Suy ra $MN \parallel QP$ và $MN = QP$. Vậy $MNPQ$ là hình bình hành!

</details>

**Bài tập 3 (Vận dụng).** Để đo khoảng cách giữa hai điểm $B$ và $C$ bị ngăn bởi một ao nước, người ta chọn điểm $A$ ở ngoài ao, đo $AB = 40\text{ m}, AC = 50\text{ m}$, xác định trung điểm $M$ của $AB$ và $N$ của $AC$, rồi đo được $MN = 24\text{ m}$. Tính khoảng cách $BC$.

<details>
<summary>Đáp án</summary>

Vì $MN$ là đường trung bình của $\triangle ABC$ nên $BC = 2 \cdot MN = 2 \cdot 24 = 48\text{ m}$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Đường trung bình nối trung điểm hai cạnh $\implies$ **song song** và **bằng nửa** cạnh thứ ba.
- Muốn chứng minh $2$ đoạn thẳng tạo nên tỉ số $1:2$ hoặc song song ở tứ giác, hãy nghĩ ngay tới kẻ thêm đường chéo để dùng đường trung bình!
</div>
