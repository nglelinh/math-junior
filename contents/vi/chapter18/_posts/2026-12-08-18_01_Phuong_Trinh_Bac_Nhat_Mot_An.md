---
layout: post
title: "Phương trình bậc nhất một ẩn"
chapter: '18'
order: 1
lang: vi
categories:
- chapter18
lesson_type: required
excerpt: "Khái niệm phương trình một ẩn, giải phương trình bậc nhất ax + b = 0 bằng quy tắc chuyển vế và quy tắc nhân, mô hình cái cân."
---

Một đẳng thức chứa chữ số chưa biết như $2x + 3 = x + 7$ giống hệt một chiếc cân thăng bằng: mỗi khi ta lấy bớt cùng một khối lượng ở cả hai đĩa cân, cân vẫn giữ thăng bằng cho tới khi trên đĩa trái chỉ còn đúng một hộp $x$.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- nhận biết phương trình một ẩn, vế trái, vế phải và kiểm tra một số có phải là **nghiệm** không;
- giải thành thạo **phương trình bậc nhất một ẩn** $ax + b = 0$ ($a \neq 0$) và các phương trình đưa được về dạng bậc nhất;
- hiểu ý nghĩa hai quy tắc biến đổi tương đương (chuyển vế và nhân/chia cùng số khác $0$) qua mô hình cái cân.

</div>

## Phương trình bậc nhất một ẩn

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Phương trình bậc nhất một ẩn).** Phương trình dạng $ax + b = 0$, với $a, b$ là hai số đã cho và **$a \neq 0$**, được gọi là **phương trình bậc nhất một ẩn**.
</div>

Để giải phương trình bậc nhất $ax + b = 0$ ($a \neq 0$), ta dùng hai quy tắc:
1. **Quy tắc chuyển vế:** Chuyển một hạng tử từ vế này sang vế kia thì **đổi dấu** hạng tử đó ($ax = -b$).
2. **Quy tắc nhân (chia):** Chia cả hai vế cho hệ số $a \neq 0$ để được nghiệm duy nhất $x = -\dfrac{b}{a}$.

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Giải phương trình: $3(x - 2) + 5 = 5x - 9$.

- Khai triển và thu gọn: $3x - 6 + 5 = 5x - 9 \iff 3x - 1 = 5x - 9$.
- Chuyển $x$ về một vế, số về vế kia: $3x - 5x = -9 + 1 \iff -2x = -8$.
- Chia cả hai vế cho $-2$: $x = 4$. Vậy phương trình có nghiệm duy nhất $x = 4$.
</div>

## Minh hoạ: Giải phương trình bằng cái cân

Hãy bấm từng bước để thấy phép chuyển vế thực chất là bớt cùng một lượng ở cả hai bên đĩa cân:

{% include interactive-frame.html path="interactives/chapter18/balance-scale.html" title="Minh hoạ: Mô hình cái cân giải phương trình" description="Quan sát từng bước bỏ bớt 3 và x ở hai đĩa cân để tìm nghiệm x = 4." height="450px" %}

## Bài tập

**Bài tập 1 (Nhận biết).** Giải phương trình: $5x - 20 = 0$.

<details>
<summary>Đáp án</summary>

$5x = 20 \implies x = 4$.

</details>

**Bài tập 2 (Thông hiểu).** Giải phương trình chứa mẫu số: $\dfrac{2x - 1}{3} = \dfrac{x + 2}{2}$.

<details>
<summary>Đáp án</summary>

Nhân cả hai vế với mẫu chung $6$:
$2(2x - 1) = 3(x + 2) \iff 4x - 2 = 3x + 6 \iff x = 8$.

</details>

**Bài tập 3 (Vận dụng).** Tìm giá trị của $m$ để phương trình $(m - 2)x + 6 = 0$ nhận $x = 3$ làm nghiệm.

<details>
<summary>Đáp án</summary>

Thay $x = 3$ vào phương trình: $(m - 2) \cdot 3 + 6 = 0 \iff 3m - 6 + 6 = 0 \iff 3m = 0 \iff m = 0$.
(Kiểm tra: khi $m = 0$, hệ số $m - 2 = -2 \neq 0$, phương trình $-2x + 6 = 0$ đúng là nhận $x = 3$.)

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Phương trình bậc nhất $ax + b = 0$ ($a \neq 0$) luôn có **một nghiệm duy nhất** $x = -\dfrac{b}{a}$.
- Khi giải phương trình có mẫu số (số hằng), nhân cả hai vế với BCNN của các mẫu để khử mẫu ngay từ bước đầu.
</div>
