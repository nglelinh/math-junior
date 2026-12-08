---
layout: post
title: "Hằng đẳng thức bình phương và hiệu hai bình phương"
chapter: '16'
order: 3
lang: vi
categories:
- chapter16
lesson_type: required
excerpt: "Ba hằng đẳng thức đáng nhớ đầu tiên: bình phương của một tổng, bình phương của một hiệu và hiệu hai bình phương."
---

Tính nhẩm $103^2$ hay $99 \cdot 101$ mà không cần máy tính? Nhờ ba hằng đẳng thức bậc hai, ta tách ngay $103^2 = (100 + 3)^2 = 10\,000 + 600 + 9 = 10\,609$ và $99 \cdot 101 = (100 - 1)(100 + 1) = 10\,000 - 1 = 9\,999$.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- viết và áp dụng đúng theo **cả hai chiều** ba hằng đẳng thức: $(A + B)^2$, $(A - B)^2$ và $A^2 - B^2$;
- hiểu ý nghĩa hình học của $(a + b)^2$ và $a^2 - b^2$ qua mô hình diện tích;
- vận dụng hằng đẳng thức để tính nhanh, rút gọn biểu thức và chứng minh biểu thức luôn dương.

</div>

## Ba hằng đẳng thức bậc hai

<div class="textbook-theorem" markdown="1">
**Định lí 1 (Ba hằng đẳng thức đầu tiên).** Với hai biểu thức tuỳ ý $A$ và $B$:

1. **Bình phương của một tổng:** $(A + B)^2 = A^2 + 2AB + B^2$.
2. **Bình phương của một hiệu:** $(A - B)^2 = A^2 - 2AB + B^2$.
3. **Hiệu hai bình phương:** $A^2 - B^2 = (A - B)(A + B)$.
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Lỗi hay gặp nhất!** $(A + B)^2$ **không** bằng $A^2 + B^2$! Đừng bao giờ quên hạng tử **$2AB$** ở giữa (chính là $2$ hình chữ nhật màu xanh lá trong Minh hoạ bên dưới).
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 1.**
1. Khai triển: $(2x - 3y)^2 = (2x)^2 - 2(2x)(3y) + (3y)^2 = 4x^2 - 12xy + 9y^2$.
2. Viết thành bình phương: $x^2 + 10x + 25 = x^2 + 2 \cdot x \cdot 5 + 5^2 = (x + 5)^2$.
3. Tính nhanh: $55^2 - 45^2 = (55 - 45)(55 + 45) = 10 \cdot 100 = 1\,000$.
</div>

## Minh hoạ: Diện tích $(a+b)^2$ và $a^2 - b^2$

Hãy kéo thanh trượt $a$ và $b$, và chuyển giữa hai chế độ để thấy tại sao $(a + b)^2$ phải cộng thêm hai hình chữ nhật $ab$ ở hai bên:

{% include interactive-frame.html path="interactives/chapter16/area-identity.html" title="Minh hoạ: Hằng đẳng thức qua diện tích" description="Kéo a, b để quan sát 4 mảnh diện tích của (a+b)² và cách ghép hình của a² − b²." height="450px" %}

## Bài tập

**Bài tập 1 (Nhận biết).** Khai triển: a) $(x + 4)^2$; $\quad$ b) $(3x - 1)(3x + 1)$.

<details>
<summary>Đáp án</summary>

a) $x^2 + 8x + 16$; $\quad$ b) $9x^2 - 1$.

</details>

**Bài tập 2 (Thông hiểu).** Tính nhanh không dùng máy tính: $201^2$ và $73^2 - 27^2$.

<details>
<summary>Đáp án</summary>

- $201^2 = (200 + 1)^2 = 40\,000 + 400 + 1 = 40\,401$.
- $73^2 - 27^2 = (73 - 27)(73 + 27) = 46 \cdot 100 = 4\,600$.

</details>

**Bài tập 3 (Vận dụng).** Tìm giá trị nhỏ nhất của biểu thức $P = x^2 - 6x + 11$.

<details>
<summary>Đáp án</summary>

$P = (x^2 - 6x + 9) + 2 = (x - 3)^2 + 2$.
Vì $(x - 3)^2 \ge 0$ với mọi $x$, nên $P \ge 2$. Dấu bằng xảy ra khi $x = 3$. Vậy giá trị nhỏ nhất của $P$ là $2$ tại $x = 3$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- $(A \pm B)^2 = A^2 \pm 2AB + B^2$ (luôn có $2AB$).
- $A^2 - B^2 = (A - B)(A + B)$ (áp dụng cực nhanh khi tính nhẩm hiệu hai bình phương hoặc phân tích thành nhân tử).
</div>
