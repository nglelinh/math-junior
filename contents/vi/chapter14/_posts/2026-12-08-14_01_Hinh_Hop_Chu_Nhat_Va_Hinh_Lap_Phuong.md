---
layout: post
title: "Hình hộp chữ nhật và hình lập phương"
chapter: '14'
order: 1
lang: vi
categories:
- chapter14
lesson_type: required
excerpt: "Đặc điểm mặt, cạnh, đỉnh; công thức tính diện tích xung quanh, diện tích toàn phần và thể tích hình hộp chữ nhật, hình lập phương."
---

Bước từ hình học phẳng sang không gian $3$ chiều, những vật dụng quen thuộc nhất quanh ta — hộp bút, thùng các-tông, viên xúc xắc, bể cá — đều có dạng **hình hộp chữ nhật** hoặc **hình lập phương**.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- đếm đúng số mặt ($6$), số cạnh ($12$) và số đỉnh ($8$) của hình hộp chữ nhật và hình lập phương;
- tính **diện tích xung quanh**, **diện tích toàn phần** và **thể tích**;
- giải bài toán thực tế về sơn tường, làm hộp không nắp và tính dung tích bể nước ($1\text{ dm}^3 = 1\text{ lít}$).

</div>

## Đặc điểm hình khối

- **Hình hộp chữ nhật** có $6$ mặt đều là hình chữ nhật (các mặt đối diện bằng nhau), $12$ cạnh và $8$ đỉnh. Kích thước gồm chiều dài $a$, chiều rộng $b$, chiều cao $h$.
- **Hình lập phương** là hình hộp chữ nhật đặc biệt có $6$ mặt đều là hình vuông cạnh $a$.

## Diện tích xung quanh và thể tích

<div class="textbook-theorem" markdown="1">
**Quy tắc 1 (Hình hộp chữ nhật kích thước $a, b, h$).**
- **Diện tích xung quanh** (tổng diện tích $4$ mặt bên): $S_{\text{xq}} = 2(a + b) \cdot h = C_{\text{đáy}} \cdot h$.
- **Diện tích toàn phần**: $S_{\text{tp}} = S_{\text{xq}} + 2ab$.
- **Thể tích**: $V = a \cdot b \cdot h$.

Với **hình lập phương** cạnh $a$: $S_{\text{xq}} = 4a^2$, $S_{\text{tp}} = 6a^2$, và $V = a^3$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Một bể cá hình hộp chữ nhật không nắp có chiều dài $80\text{ cm}$, chiều rộng $50\text{ cm}$, chiều cao $40\text{ cm}$.
a) Tính diện tích kính cần dùng để làm bể.
b) Bể chứa được tối đa bao nhiêu lít nước?

**Lời giải.**
a) Vì bể **không nắp**, diện tích kính gồm $S_{\text{xq}}$ và $1$ mặt đáy:
   $S = 2(80 + 50) \cdot 40 + 80 \cdot 50 = 10\,400 + 4\,000 = 14\,400\text{ cm}^2 = 1{,}44\text{ m}^2$.
b) Thể tích bể: $V = 80 \cdot 50 \cdot 40 = 160\,000\text{ cm}^3 = 160\text{ dm}^3 = 160$ lít.
</div>

## Minh hoạ: Trải phẳng hình hộp chữ nhật

Hãy thay đổi dài $a$, rộng $b$, cao $h$ để xem $4$ mặt bên (màu xanh) và $2$ mặt đáy (màu vàng) trải phẳng ra như thế nào:

{% include interactive-frame.html path="interactives/chapter14/prism-net.html" title="Minh hoạ: Trải phẳng hình hộp chữ nhật" description="Thay đổi kích thước a, b, h để quan sát hình trải phẳng, Sxq, Stp và thể tích V." height="450px" %}

## Bài tập

**Bài tập 1 (Nhận biết).** Tính diện tích toàn phần và thể tích của một hình lập phương có cạnh $a = 5\text{ cm}$.

<details>
<summary>Đáp án</summary>

$S_{\text{tp}} = 6 \cdot 5^2 = 150\text{ cm}^2$; $\quad V = 5^3 = 125\text{ cm}^3$.

</details>

**Bài tập 2 (Thông hiểu).** Một căn phòng hình hộp chữ nhật dài $5\text{ m}$, rộng $4\text{ m}$, cao $3{,}2\text{ m}$. Người ta muốn sơn $4$ bức tường xung quanh và trần nhà (bỏ qua diện tích cửa là $6\text{ m}^2$). Tính diện tích cần sơn.

<details>
<summary>Đáp án</summary>

Diện tích xung quanh ($4$ bức tường): $S_{\text{xq}} = 2(5 + 4) \cdot 3{,}2 = 57{,}6\text{ m}^2$.
Diện tích trần nhà: $5 \cdot 4 = 20\text{ m}^2$.
Diện tích cần sơn: $57{,}6 + 20 - 6 = 71{,}6\text{ m}^2$.

</details>

**Bài tập 3 (Vận dụng).** Một thùng nước hình hộp chữ nhật có đáy dài $6\text{ dm}$, rộng $4\text{ dm}$. Người ta đổ vào thùng $72$ lít nước. Hỏi mực nước trong thùng cao bao nhiêu xăng-ti-mét?

<details>
<summary>Đáp án</summary>

$72$ lít $= 72\text{ dm}^3$. Diện tích đáy là $6 \cdot 4 = 24\text{ dm}^2$.
Chiều cao mực nước: $h = \dfrac{72}{24} = 3\text{ dm} = 30\text{ cm}$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Hình hộp chữ nhật: $S_{\text{xq}} = 2(a + b)h$, $V = abh$. Hình lập phương: $S_{\text{tp}} = 6a^2$, $V = a^3$.
- Nhớ quy đổi: $1\text{ dm}^3 = 1\text{ lít}$, $1\text{ m}^3 = 1\,000\text{ lít}$.
</div>
