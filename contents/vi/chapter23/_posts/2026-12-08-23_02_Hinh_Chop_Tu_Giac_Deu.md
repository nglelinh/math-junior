---
layout: post
title: "Hình chóp tứ giác đều"
chapter: '23'
order: 2
lang: vi
categories:
- chapter23
lesson_type: required
excerpt: "Đặc điểm hình chóp tứ giác đều, diện tích xung quanh, diện tích toàn phần, thể tích và ứng dụng kim tự tháp."
---

Kim tự tháp Giza ở Ai Cập hay mái kính bảo tàng Louvre ở Paris là những **hình chóp tứ giác đều** khổng lồ: mặt đáy là hình vuông vững chãi, còn bốn mặt bên là bốn tam giác cân giống hệt nhau chụm lại tại đỉnh.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- mô tả mặt đáy (hình vuông), $4$ mặt bên (tam giác cân), đường cao và trung đoạn của hình chóp tứ giác đều;
- tính diện tích xung quanh, diện tích toàn phần và thể tích hình chóp tứ giác đều;
- vận dụng định lí Pythagore liên hệ giữa chiều cao $h$, trung đoạn $d$ và nửa cạnh đáy $\dfrac{a}{2}$.

</div>

## Cấu tạo và công thức

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Hình chóp tứ giác đều).** **Hình chóp tứ giác đều** $S.ABCD$ có:
- Mặt đáy $ABCD$ là **hình vuông** cạnh $a$.
- Bốn mặt bên là các **tam giác cân bằng nhau** chung đỉnh $S$.
- Đường cao $SO$ ($h$) hạ từ đỉnh $S$ xuống giao điểm $O$ của hai đường chéo đáy.
- Trung đoạn $d$ là đường cao của mỗi mặt bên kẻ từ đỉnh $S$.
</div>

<div class="textbook-theorem" markdown="1">
**Quy tắc 1 (Công thức hình chóp tứ giác đều cạnh đáy $a$).**
- **Diện tích xung quanh:** $S_{\text{xq}} = p \cdot d = 2a \cdot d$.
- **Diện tích toàn phần:** $S_{\text{tp}} = S_{\text{xq}} + a^2$.
- **Thể tích:** $V = \dfrac{1}{3} a^2 \cdot h$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Một đèn lồng hình chóp tứ giác đều có cạnh đáy $a = 12\text{ cm}$, chiều cao $h = 8\text{ cm}$. Tính thể tích và diện tích xung quanh của đèn lồng.

- Thể tích: $V = \dfrac{1}{3} \cdot 12^2 \cdot 8 = 384\text{ cm}^3$.
- Gọi $O$ là tâm đáy và $M$ là trung điểm một cạnh đáy: $OM = \dfrac{a}{2} = 6\text{ cm}$.
  Theo định lí Pythagore trong tam giác vuông $\triangle SOM$: trung đoạn $d = \sqrt{h^2 + OM^2} = \sqrt{8^2 + 6^2} = 10\text{ cm}$.
- Diện tích xung quanh: $S_{\text{xq}} = 2 \cdot 12 \cdot 10 = 240\text{ cm}^2$.
</div>

## Minh hoạ: Trải phẳng hình chóp tứ giác đều

Hãy thay đổi cạnh đáy $a$, trung đoạn $d$ và chiều cao $h$ để quan sát $4$ mặt bên tam giác cân ghép quanh đáy hình vuông:

{% include interactive-frame.html path="interactives/chapter23/pyramid-net.html" title="Minh hoạ: Trải phẳng hình chóp tứ giác đều" description="Thay đổi a, d, h để xem hình trải phẳng, Sxq, Stp và thể tích V." height="450px" %}

## Bài tập

**Bài tập 1 (Nhận biết).** Tính thể tích của một kim tự tháp mô hình hình chóp tứ giác đều có cạnh đáy $10\text{ cm}$ và chiều cao $9\text{ cm}$.

<details>
<summary>Đáp án</summary>

$V = \dfrac{1}{3} \cdot 10^2 \cdot 9 = 300\text{ cm}^3$.

</details>

**Bài tập 2 (Thông hiểu).** Một hộp quà hình chóp tứ giác đều có cạnh đáy $8\text{ cm}$ và trung đoạn $10\text{ cm}$. Tính diện tích giấy màu tối thiểu cần dùng để bọc kín toàn bộ các mặt ngoài của hộp quà.

<details>
<summary>Đáp án</summary>

$S_{\text{xq}} = 2 \cdot 8 \cdot 10 = 160\text{ cm}^2$.
$S_{\text{đáy}} = 8^2 = 64\text{ cm}^2$.
$S_{\text{tp}} = 160 + 64 = 224\text{ cm}^2$.

</details>

**Bài tập 3 (Vận dụng).** Một hình chóp tứ giác đều có diện tích xung quanh là $180\text{ cm}^2$ và trung đoạn bằng $9\text{ cm}$. Tính độ dài cạnh đáy.

<details>
<summary>Đáp án</summary>

Từ $S_{\text{xq}} = 2a \cdot d \implies 180 = 2a \cdot 9 = 18a \implies a = 10\text{ cm}$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Hình chóp tứ giác đều đáy vuông cạnh $a$: $S_{\text{xq}} = 2ad$, $S_{\text{tp}} = 2ad + a^2$, $V = \dfrac{1}{3} a^2 h$.
- Liên hệ Pythagore: $d^2 = h^2 + \left(\dfrac{a}{2}\right)^2$.
</div>
