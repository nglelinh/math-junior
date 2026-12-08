---
layout: post
title: "Cộng, trừ số nguyên và quy tắc dấu ngoặc"
chapter: '02'
order: 2
lang: vi
categories:
- chapter02
lesson_type: required
excerpt: "Cộng, trừ hai số nguyên trên trục số và quy tắc bỏ dấu ngoặc."
---

Sáng sớm ở Mẫu Sơn nhiệt độ là $-2^\circ\text{C}$, đến trưa tăng thêm $5^\circ\text{C}$ thì nhiệt độ lúc trưa là bao nhiêu? Hãy hình dung bạn đứng tại vạch $-2$ trên trục số rồi bước sang phải $5$ bước: bạn dừng đúng ở vạch $+3$. Đó chính là phép cộng $(-2) + 5 = 3$.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- cộng hai số nguyên cùng dấu và khác dấu;
- chuyển phép trừ $a - b$ thành phép cộng với số đối $a + (-b)$;
- áp dụng quy tắc dấu ngoặc để tính nhanh tổng đại số.

</div>

## Minh hoạ: Bước đi trên trục số

Kéo thanh trượt **Điểm đầu $a$** và **Bước nhảy $b$**: cộng số dương là bước sang phải (mũi tên xanh), cộng số âm là bước sang trái (mũi tên đỏ):

{% include interactive-frame.html path="interactives/chapter02/number-line.html" title="Minh hoạ: Cộng trừ số nguyên trên trục số" description="Thay đổi điểm đầu a và bước nhảy b để quan sát phép cộng số nguyên." height="280px" %}

## Quy tắc cộng, trừ và dấu ngoặc

<div class="textbook-definition" markdown="1">
**Quy tắc 1 (Cộng và trừ hai số nguyên).**

1. **Cộng hai số nguyên âm:** Cộng hai phần số tự nhiên của chúng rồi đặt dấu "$-$" trước kết quả: $(-a) + (-b) = -(a + b)$.
2. **Cộng hai số nguyên khác dấu (không đối nhau):** Lấy phần số tự nhiên lớn hơn trừ đi phần nhỏ hơn, rồi đặt dấu của số có phần tự nhiên lớn hơn. Hai số đối nhau có tổng bằng $0$.
3. **Phép trừ:** Muốn trừ số nguyên $a$ cho số nguyên $b$, ta cộng $a$ với số đối của $b$:
   $$a - b = a + (-b).$$
</div>

<div class="textbook-theorem" markdown="1">
**Quy tắc 2 (Quy tắc dấu ngoặc).**

- Khi bỏ dấu ngoặc có dấu "$+$" đằng trước: **giữ nguyên dấu** của tất cả các số hạng trong ngoặc.
- Khi bỏ dấu ngoặc có dấu "$-$" đằng trước: **đổi dấu** tất cả các số hạng trong ngoặc ($+$ thành $-$, $-$ thành $+$).
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Tính nhanh:

1. $(-15) + (-25) = -(15 + 25) = -40$.
2. $12 - (-8) = 12 + 8 = 20$.
3. $(27 + 65) - (346 + 27 - 35) = 27 + 65 - 346 - 27 + 35 = (27 - 27) + (65 + 35) - 346 = 100 - 346 = -246$.
</div>

## Bài tập

**Bài tập 1 (Nhận biết).** Tính: $(-18) + 7$ và $5 - 19$.

<details>
<summary>Đáp án</summary>

$(-18) + 7 = -(18 - 7) = -11$; $5 - 19 = 5 + (-19) = -14$.

</details>

**Bài tập 2 (Thông hiểu).** Bỏ dấu ngoặc rồi tính: $135 - (135 - 48) + (-48 + 12)$.

<details>
<summary>Đáp án</summary>

$135 - 135 + 48 - 48 + 12 = 12$.

</details>

**Bài tập 3 (Vận dụng).** Một chiếc tàu ngầm đang ở độ sâu $120\text{ m}$ (tức $-120\text{ m}$). Tàu nổi lên $45\text{ m}$, rồi lại lặn xuống thêm $30\text{ m}$. Hỏi sau hai lần di chuyển, tàu ngầm ở độ sâu nào?

<details>
<summary>Đáp án</summary>

$-120 + 45 - 30 = -75 - 30 = -105\text{ m}$ (tức độ sâu $105\text{ m}$ dưới mực nước biển).

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Phép trừ $a - b$ luôn đổi thành $a + (-b)$.
- Trước ngoặc là dấu "$-$": khi mở ngoặc phải đổi dấu **mọi** số hạng bên trong.
</div>
