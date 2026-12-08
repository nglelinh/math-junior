---
layout: post
title: "Bất phương trình bậc nhất hai ẩn"
chapter: '35'
order: 1
lang: vi
categories:
- chapter35
lesson_type: required
excerpt: "Định nghĩa bất phương trình bậc nhất hai ẩn ax + by <= c và cách biểu diễn miền nghiệm là một nửa mặt phẳng trên Oxy."
---

Phương trình $x + 2y = 4$ biểu diễn một đường thẳng chia mặt phẳng $Oxy$ thành hai nửa. Một nửa mặt phẳng chứa tất cả các điểm làm $x + 2y < 4$, nửa còn lại làm $x + 2y > 4$. Việc tô màu xác định đúng nửa mặt phẳng nghiệm chỉ cần kiểm tra duy nhất **một điểm thử**!

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- nhận biết **bất phương trình bậc nhất hai ẩn** $ax + by \le c$ (hoặc $<, \ge, >$) với $a, b$ không đồng thời bằng $0$;
- kiểm tra một cặp số $(x_0; y_0)$ có là nghiệm của bất phương trình không;
- biểu diễn chính xác **miền nghiệm** trên mặt phẳng toạ độ $Oxy$.

</div>

## Biểu diễn miền nghiệm của bất phương trình bậc nhất hai ẩn

<div class="textbook-theorem" markdown="1">
**Quy tắc 1 (Ba bước biểu diễn miền nghiệm của $ax + by \le c$).**
1. Vẽ đường thẳng $d: ax + by = c$ trên mặt phẳng toạ độ $Oxy$ (vẽ **nét liền** nếu có dấu $\le$ hoặc $\ge$; vẽ **nét đứt** nếu là $<$ hoặc $>$).
2. Lấy một điểm $M(x_0; y_0)$ **không nằm trên $d$** (thường chọn gốc $O(0; 0)$ nếu $c \neq 0$).
3. Tính $ax_0 + by_0$ và so sánh với $c$:
   - Nếu thoả mãn bất đẳng thức $\implies$ nửa mặt phẳng **chứa $M$** là miền nghiệm (gạch bỏ nửa còn lại).
   - Nếu không thoả mãn $\implies$ nửa mặt phẳng **không chứa $M$** là miền nghiệm.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Biểu diễn miền nghiệm của bất phương trình $2x - y > 4$.
- Vẽ đường thẳng $d: 2x - y = 4$ (qua $(0; -4)$ và $(2; 0)$) bằng **nét đứt** (vì dấu $>$ không lấy bờ).
- Thử gốc $O(0; 0)$: $2(0) - 0 = 0 > 4$ (sai!).
- Vậy miền nghiệm là nửa mặt phẳng bờ $d$ **không chứa gốc $O$** (không kể đường thẳng $d$).
</div>

## Minh hoạ: Thử điểm trên miền nghiệm nửa mặt phẳng

Hãy bấm vào bất kì điểm nào trên mặt phẳng $Oxy$ để kiểm tra điểm đó có nằm trong miền nghiệm (vùng tô xanh) hay không:

{% include interactive-frame.html path="interactives/chapter35/half-plane.html" title="Minh hoạ: Miền nghiệm bất phương trình hai ẩn" description="Bấm chọn điểm M(x₀; y₀) để kiểm tra miền nghiệm của bất phương trình bậc nhất hai ẩn." height="330px" %}

## Bài tập

**Bài tập 1 (Nhận biết).** Cặp số nào sau đây là nghiệm của bất phương trình $3x + 2y \ge 6$: $A(1; 1)$, $B(2; 1)$?

<details>
<summary>Đáp án</summary>

Thay $A(1; 1)$: $3(1) + 2(1) = 5 < 6$ (loại).
Thay $B(2; 1)$: $3(2) + 2(1) = 8 \ge 6$ (đúng) $\implies B(2; 1)$ là nghiệm.

</details>

**Bài tập 2 (Thông hiểu).** Viết bất phương trình mô tả bài toán: Một xưởng làm $x$ chiếc bàn và $y$ chiếc ghế, mỗi bàn cần $3\text{ giờ}$ và mỗi ghế cần $2\text{ giờ}$ công thợ, tổng thời gian thợ không quá $120\text{ giờ}$.

<details>
<summary>Đáp án</summary>

$3x + 2y \le 120$ (với $x, y \in \mathbb{N}$).

</details>

**Bài tập 3 (Vận dụng).** Cho bất phương trình $x + 3y - 6 < 0$. Miền nghiệm của bất phương trình này có chứa gốc toạ độ $O(0; 0)$ không và có lấy đường thẳng biên $x + 3y - 6 = 0$ không?

<details>
<summary>Đáp án</summary>

Thay $(0; 0)$: $0 + 0 - 6 = -6 < 0$ (đúng) $\implies$ **có chứa gốc toạ độ $O$**.
Vì dấu là $<$ (ngặt) nên **không lấy** đường thẳng biên.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Vẽ đường biên $ax + by = c$, lấy điểm thử $O(0; 0)$ (nếu $d$ không qua $O$) để chọn đúng nửa mặt phẳng.
</div>
