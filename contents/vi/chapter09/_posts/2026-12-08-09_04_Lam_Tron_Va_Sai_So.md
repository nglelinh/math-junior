---
layout: post
title: "Làm tròn và ước lượng theo độ chính xác"
chapter: '09'
order: 4
lang: vi
categories:
- chapter09
lesson_type: required
excerpt: "Cách làm tròn số thực đến một độ chính xác d cho trước (như d = 0,05 hay d = 500) và đánh giá sai số."
---

Khi tính $\sqrt{2} \approx 1{,}4142135\ldots$ hay $\pi \approx 3{,}1415926\ldots$, ta không thể viết vô hạn chữ số mà phải làm tròn. Ở lớp 6 ta làm tròn theo **tên hàng** (hàng phần mười, hàng trăm). Lên lớp 7, kĩ thuật **làm tròn theo độ chính xác $d$** cho phép ta kiểm soát chặt chẽ sai số không vượt quá một ngưỡng $d$ định trước.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- xác định đúng **hàng quy tròn** tương ứng với một **độ chính xác $d$** cho trước;
- làm tròn số thập phân và số vô tỉ theo độ chính xác $d$;
- hiểu ý nghĩa của sai số tuyệt đối không vượt quá $d$.

</div>

## Quy tắc làm tròn theo độ chính xác $d$

Khi làm tròn một số $a$ đến một hàng có giá trị đơn vị là $h$ (ví dụ hàng phần trăm có $h = 0{,}01$; hàng trăm có $h = 100$), sai số mắc phải tối đa là một nửa đơn vị hàng đó: $\dfrac{h}{2}$. Từ đó suy ra quy tắc ngược lại:

<div class="textbook-theorem" markdown="1">
**Quy tắc 1 (Làm tròn với độ chính xác $d$).** Để làm tròn một số thực với độ chính xác $d$ (tức sai số không vượt quá $d$):

- Bước 1: Tìm **hàng của chữ số khác $0$ đầu tiên** bên trái của $d$ (hoặc dùng bảng quy đổi: $d = 0{,}5 \to$ hàng đơn vị; $d = 0{,}05 \to$ hàng phần mười; $d = 0{,}005 \to$ hàng phần trăm; $d = 50 \to$ hàng trăm).
- Bước 2: Làm tròn số đã cho **đến hàng nằm ngay bên trái** hàng vừa tìm được (hay nói gọn: hàng quy tròn ứng với $2d$).
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 1.**
1. Làm tròn số $\pi = 3{,}14159\ldots$ với độ chính xác $d = 0{,}005$:
   Vì $2d = 0{,}01$ (hoặc chữ số $5$ ở hàng phần nghìn, hàng bên trái là **hàng phần trăm**), ta làm tròn $\pi$ đến hàng phần trăm $\implies 3{,}14$. (Sai số thực tế $\lvert 3{,}14159\ldots - 3{,}14 \rvert \approx 0{,}00159 < 0{,}005$.)
2. Làm tròn dân số $12\,483\,200$ người với độ chính xác $d = 500$:
   Chữ số $5$ của $500$ ở hàng trăm $\implies$ làm tròn đến **hàng nghìn** $\implies 12\,483\,000$.
</div>

## Bài tập

**Bài tập 1 (Nhận biết).** Làm tròn số $\sqrt{2} = 1{,}414213\ldots$ với độ chính xác $d = 0{,}05$.

<details>
<summary>Đáp án</summary>

$d = 0{,}05$ ứng với làm tròn đến hàng phần mười $\implies 1{,}4$.

</details>

**Bài tập 2 (Thông hiểu).** Một chiếc cân điện tử báo khối lượng quả dưa hấu là $2{,}746\text{ kg}$. Hãy làm tròn kết quả này với độ chính xác $d = 0{,}005\text{ kg}$.

<details>
<summary>Đáp án</summary>

Độ chính xác $d = 0{,}005$ ứng với hàng phần trăm. Chữ số phần nghìn là $6 \ge 5 \implies 2{,}75\text{ kg}$.

</details>

**Bài tập 3 (Vận dụng).** Chu vi đường tròn bán kính $R = 5\text{ cm}$ là $C = 2\pi R = 10\pi$. Lấy $\pi = 3{,}1415926\ldots$, hãy tính $C$ rồi làm tròn kết quả với độ chính xác $d = 0{,}05\text{ cm}$.

<details>
<summary>Đáp án</summary>

$C = 10 \cdot 3{,}1415926\ldots = 31{,}415926\ldots\text{ cm}$.
Làm tròn với độ chính xác $d = 0{,}05$ (hàng phần mười): $C \approx 31{,}4\text{ cm}$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Độ chính xác $d = 0{,}5 \to$ hàng đơn vị; $d = 0{,}05 \to$ hàng phần mười; $d = 0{,}005 \to$ hàng phần trăm; $d = 50 \to$ hàng trăm.
- Sau khi làm tròn, kết quả chênh lệch so với số đúng không vượt quá $d$.
</div>
