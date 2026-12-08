---
layout: post
title: "Vị trí tương đối của hai đường tròn"
chapter: '29'
order: 5
lang: vi
categories:
- chapter29
lesson_type: required
excerpt: "Ba vị trí tương đối của hai đường tròn (cắt nhau, tiếp xúc nhau, không giao nhau) dựa vào đoạn nối tâm OO' và hai bán kính R, r."
---

Hai bánh răng cưa ăn khớp ngoài, hai vòng tròn đồng tâm trên bia bắn cung, hay hai vòng tròn giao nhau trên biểu đồ Venn — vị trí của hai đường tròn $(O; R)$ và $(O'; r)$ ($R \ge r$) được quyết định hoàn toàn bởi phép so sánh độ dài **đoạn nối tâm $OO'$** với **tổng $R + r$** và **hiệu $R - r$**.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- phân biệt các vị trí tương đối của hai đường tròn dựa vào số điểm chung và hệ thức giữa $OO'$, $R + r$, $R - r$;
- nhận biết vị trí **tiếp xúc ngoài** ($OO' = R + r$) và **tiếp xúc trong** ($OO' = R - r > 0$);
- vận dụng tính chất đường nối tâm vuông góc với dây chung hoặc đi qua tiếp điểm.

</div>

## Bảng phân loại vị trí tương đối của hai đường tròn

Xét hai đường tròn $(O; R)$ và $(O'; r)$ phân biệt với $R \ge r$, đặt $d = OO'$:

| Vị trí tương đối | Số điểm chung | Hệ thức |
|---|---|---|
| **Cắt nhau** | $2$ | $R - r < d < R + r$ |
| **Tiếp xúc ngoài** | $1$ | $d = R + r$ |
| **Tiếp xúc trong** | $1$ | $d = R - r$ ($R > r$) |
| **Ở ngoài nhau** | $0$ | $d > R + r$ |
| **Đựng nhau** | $0$ | $d < R - r$ |

<div class="textbook-theorem" markdown="1">
**Tính chất 1 (Đường nối tâm).**
- Nếu hai đường tròn **tiếp xúc nhau** thì **tiếp điểm nằm trên đường nối tâm** $OO'$.
- Nếu hai đường tròn **cắt nhau** tại $A$ và $B$ thì đường nối tâm $OO'$ là **đường trung trực** của dây chung $AB$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Cho $(O; 5\text{ cm})$ và $(O'; 3\text{ cm})$. Xác định vị trí tương đối nếu:
- $OO' = 8\text{ cm}$: vì $8 = 5 + 3 = R + r \implies$ **tiếp xúc ngoài**.
- $OO' = 2\text{ cm}$: vì $2 = 5 - 3 = R - r \implies$ **tiếp xúc trong**.
- $OO' = 6\text{ cm}$: vì $2 < 6 < 8 \implies$ **cắt nhau**.
</div>

## Bài tập

**Bài tập 1 (Nhận biết).** Cho hai đường tròn $(O; 7\text{ cm})$ và $(O'; 4\text{ cm})$ với $OO' = 12\text{ cm}$. Hai đường tròn này có vị trí tương đối thế nào?

<details>
<summary>Đáp án</summary>

Ta có $R + r = 7 + 4 = 11\text{ cm} < 12\text{ cm} = OO'$. Vậy hai đường tròn **ở ngoài nhau** (không giao nhau).

</details>

**Bài tập 2 (Thông hiểu).** Hai đường tròn $(O; 6\text{ cm})$ và $(O'; 4\text{ cm})$ cắt nhau tại $A$ và $B$. Biết $OO'$ có thể nhận giá trị nguyên lớn nhất bằng bao nhiêu?

<details>
<summary>Đáp án</summary>

Để hai đường tròn cắt nhau: $6 - 4 < OO' < 6 + 4 \implies 2 < OO' < 10$.
Giá trị nguyên lớn nhất của $OO'$ là $9\text{ cm}$.

</details>

**Bài tập 3 (Vận dụng).** Hai đường tròn $(O; 5\text{ cm})$ và $(O'; 3\text{ cm})$ tiếp xúc ngoài tại $A$. Kẻ tiếp tuyến chung ngoài $BC$ với $B \in (O), C \in (O')$ (tức $OB \perp BC$ và $O'C \perp BC$). Tính độ dài đoạn $BC$.

<details>
<summary>Đáp án</summary>

Vì hai đường tròn tiếp xúc ngoài tại $A$ nên $OO' = R + r = 5 + 3 = 8\text{ cm}$.
Kẻ $O'H \perp OB$ ($H \in OB$). Tứ giác $O'HBC$ là hình chữ nhật nên $O'H = BC$ và $HB = O'C = 3\text{ cm}$.
Suy ra $OH = OB - HB = 5 - 3 = 2\text{ cm}$.
Trong $\triangle OHO'$ vuông tại $H$: $BC = O'H = \sqrt{OO'^2 - OH^2} = \sqrt{8^2 - 2^2} = \sqrt{60} = 2\sqrt{15}\text{ cm}$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- So sánh $d = OO'$ với hai mốc $R - r$ và $R + r$: nằm **giữa** là cắt nhau; **bằng** một trong hai mốc là tiếp xúc; **ngoài** khoảng đó là không giao nhau.
</div>
