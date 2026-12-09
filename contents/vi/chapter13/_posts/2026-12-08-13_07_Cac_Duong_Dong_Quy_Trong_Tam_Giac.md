---
layout: post
title: "Các đường đồng quy trong tam giác"
chapter: '13'
order: 7
lang: vi
categories:
- chapter13
lesson_type: required
excerpt: "Tính chất đồng quy của ba đường trung tuyến (trọng tâm), ba đường phân giác, ba đường trung trực và ba đường cao (trực tâm) trong tam giác."
---

Vẽ một tam giác bất kì, dù nhọn, vuông hay tù, rồi kẻ ba đường trung tuyến nối mỗi đỉnh với trung điểm cạnh đối diện: thật kì diệu, cả ba đường luôn cắt nhau chính xác tại **cùng một điểm**! Không chỉ trung tuyến, cả phân giác, trung trực và đường cao đều có điểm chung kì diệu này.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- phân biệt bốn loại đường đặc biệt trong tam giác: **trung tuyến**, **phân giác**, **trung trực**, **đường cao**;
- nắm vững vị trí và tính chất của **trọng tâm** (tỷ lệ $\dfrac{2}{3}$), **tâm đường tròn nội tiếp**, **tâm đường tròn ngoại tiếp** và **trực tâm**;
- vận dụng tính chất trọng tâm và đường đồng quy để tính độ dài đoạn thẳng.

</div>

## Bốn đường đồng quy và bốn điểm đặc biệt

<div class="textbook-theorem" markdown="1">
**Tính chất 1 (Trọng tâm — Ba đường trung tuyến).** Ba đường trung tuyến của một tam giác cùng đi qua một điểm gọi là **trọng tâm** $G$ (cũng là điểm cân bằng vật lí của tấm tam giác!). Trọng tâm $G$ cách mỗi đỉnh một khoảng bằng **$\dfrac{2}{3}$** độ dài đường trung tuyến đi qua đỉnh ấy:

$$GA = \dfrac{2}{3} AM, \qquad GB = \dfrac{2}{3} BN, \qquad GC = \dfrac{2}{3} CP.$$
</div>

<div class="textbook-theorem" markdown="1">
**Tính chất 2 (Ba đường phân giác).** Ba đường phân giác của một tam giác cùng đi qua một điểm $I$. Điểm $I$ **cách đều ba cạnh** của tam giác (là tâm đường tròn nội tiếp tam giác).
</div>

<div class="textbook-theorem" markdown="1">
**Tính chất 3 (Ba đường trung trực).** Ba đường trung trực của ba cạnh tam giác cùng đi qua một điểm $O$. Điểm $O$ **cách đều ba đỉnh** của tam giác ($OA = OB = OC$, là tâm đường tròn ngoại tiếp tam giác).
</div>

<div class="textbook-theorem" markdown="1">
**Tính chất 4 (Trực tâm — Ba đường cao).** Ba đường cao của một tam giác cùng đi qua một điểm $H$ gọi là **trực tâm** của tam giác.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Cho $\triangle ABC$ có đường trung tuyến $AM = 12\text{ cm}$ và trọng tâm $G$. Tính độ dài $AG$ và $GM$.

Ta có $AG = \dfrac{2}{3} AM = \dfrac{2}{3} \cdot 12 = 8\text{ cm}$, và $GM = AM - AG = 12 - 8 = 4\text{ cm}$.
</div>

## Minh hoạ: Kéo các đỉnh để quan sát điểm đồng quy

Hãy kéo $3$ đỉnh $A, B, C$ (thử tạo tam giác nhọn, tam giác vuông và tam giác tù!) và bật tắt $G, H, O$ để xem vị trí của chúng thay đổi ra sao:

{% include interactive-frame.html path="interactives/chapter13/triangle-centers.html" title="Minh hoạ: Các đường đồng quy trong tam giác" description="Kéo các đỉnh A, B, C và bật tắt trọng tâm G, trực tâm H, tâm ngoại tiếp O." height="350px" %}

## Bài tập

**Bài tập 1 (Nhận biết).** Điền tên điểm thích hợp:
a) Giao điểm ba đường trung tuyến là $\ldots$; $\quad$ b) Giao điểm ba đường cao là $\ldots$; $\quad$ c) Điểm cách đều ba đỉnh của tam giác là giao điểm ba đường $\ldots$

<details>
<summary>Đáp án</summary>

a) **trọng tâm**; $\quad$ b) **trực tâm**; $\quad$ c) **trung trực**.

</details>

**Bài tập 2 (Thông hiểu).** Tam giác $ABC$ có hai đường trung tuyến $BM$ và $CN$ cắt nhau tại $G$. Biết $BG = 6\text{ cm}$, tính độ dài $GM$ và $BM$.

<details>
<summary>Đáp án</summary>

Vì $G$ là trọng tâm nên $BG = \dfrac{2}{3} BM \implies BM = 6 : \dfrac{2}{3} = 9\text{ cm}$, và $GM = 9 - 6 = 3\text{ cm}$.

</details>

**Bài tập 3 (Vận dụng).** Cho $\triangle ABC$ cân tại $A$ ($AB = AC$). Đường trung tuyến $AM$ đồng thời có phải là đường phân giác, đường cao và đường trung trực của $BC$ không?

<details>
<summary>Đáp án</summary>

Có! Trong tam giác cân tại $A$, đường xuất phát từ đỉnh $A$ (trung tuyến $AM$) đồng thời là đường phân giác, đường cao và đường trung trực ứng với cạnh đáy $BC$. Do đó trong tam giác cân, cả $4$ điểm $G, I, O, H$ đều nằm trên trục đối xứng $AM$ (và trong **tam giác đều**, cả $4$ điểm đó trùng khít vào nhau!).

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Trung tuyến $\to$ Trọng tâm ($G$):** tỷ lệ $\dfrac{2}{3}$ từ đỉnh.
- **Phân giác $\to$ Tâm nội tiếp ($I$):** cách đều $3$ cạnh.
- **Trung trực $\to$ Tâm ngoại tiếp ($O$):** cách đều $3$ đỉnh.
- **Đường cao $\to$ Trực tâm ($H$).**
</div>
