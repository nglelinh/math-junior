---
layout: post
title: "Bất phương trình bậc nhất một ẩn"
chapter: '26'
order: 2
lang: vi
categories:
- chapter26
lesson_type: required
excerpt: "Định nghĩa bất phương trình bậc nhất một ẩn ax + b < 0, hai quy tắc giải và cách biểu diễn tập nghiệm trên trục số."
---

Một chiếc thang máy chịu tải tối đa $600\text{ kg}$. Nếu có $1$ thùng hàng nặng $120\text{ kg}$ và $x$ người nặng trung bình $60\text{ kg}$ cùng bước vào, điều kiện an toàn là $60x + 120 \le 600$. Giải ra ta được $x \le 8$ — không chỉ một con số duy nhất mà là cả một **khoảng giá trị** trên trục số!

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- nhận biết **bất phương trình bậc nhất một ẩn** dạng $ax + b < 0$ (hoặc $>, \le, \ge$) với $a \neq 0$;
- giải bất phương trình bậc nhất một ẩn bằng quy tắc chuyển vế và quy tắc nhân;
- biểu diễn tập nghiệm trên trục số (dùng ngoặc tròn hoặc ngoặc vuông) và giải bài toán thực tế.

</div>

## Giải bất phương trình bậc nhất một ẩn

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Bất phương trình bậc nhất một ẩn).** Là bất phương trình có một trong các dạng $ax + b < 0$, $ax + b > 0$, $ax + b \le 0$, $ax + b \ge 0$, với $a, b$ là hai số đã cho và **$a \neq 0$**.
</div>

Hai quy tắc biến đổi tương đương hoàn toàn tương tự phương trình, **chỉ lưu ý duy nhất một điểm**: khi nhân hoặc chia cả hai vế cho một **số âm**, phải **đổi chiều bất phương trình**.

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Giải bất phương trình: $4 - 3x \le 10$.

- Chuyển $4$ sang vế phải và đổi dấu: $-3x \le 10 - 4 \iff -3x \le 6$.
- Chia cả hai vế cho $-3 < 0$ (**đổi chiều $\le$ thành $\ge$**): $x \ge -2$.
- Trên trục số, tập nghiệm là nửa khoảng $[-2; +\infty)$ (dùng dấu ngoặc vuông `[` tại $-2$ hướng sang phải, gạch bỏ phần bên trái $-2$).
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2.** Giải bất phương trình: $\dfrac{2x + 1}{3} > \dfrac{x - 2}{2}$.

Nhân cả hai vế với $6 > 0$ (giữ nguyên chiều):
$$2(2x + 1) > 3(x - 2) \iff 4x + 2 > 3x - 6 \iff x > -8.$$
</div>


## Minh hoạ tương tác

{% include interactive-frame.html path="interactives/chapter26/inequality-line.html" title="Minh hoạ: Miền nghiệm bất phương trình ax + b > 0" description="Thử đổi dấu a âm và dương để quan sát chiều của tia nghiệm đảo ngược trên trục số." height="320px" %}

## Bài tập

**Bài tập 1 (Nhận biết).** Giải bất phương trình: $2x - 7 > 3$.

<details>
<summary>Đáp án</summary>

$2x > 10 \implies x > 5$.

</details>

**Bài tập 2 (Thông hiểu).** Giải bất phương trình: $5(x - 1) - 7x \ge 9$.

<details>
<summary>Đáp án</summary>

$5x - 5 - 7x \ge 9 \iff -2x \ge 14 \iff x \le -7$ (chia $-2 < 0$, đổi chiều!).

</details>

**Bài tập 3 (Vận dụng).** Bạn Nam có $150\,000$ đồng. Nam muốn mua $1$ chiếc ba lô giá $85\,000$ đồng và một số quyển vở giá $12\,000$ đồng/quyển. Hỏi Nam mua được nhiều nhất bao nhiêu quyển vở?

<details>
<summary>Đáp án</summary>

Gọi số quyển vở mua được là $x$ ($x \in \mathbb{N}$).
Tổng số tiền không vượt quá $150\,000$: $85\,000 + 12\,000x \le 150\,000$.
Suy ra $12\,000x \le 65\,000 \implies x \le \dfrac{65}{12} \approx 5{,}41$.
Vì $x$ là số tự nhiên nên Nam mua được nhiều nhất **$5$ quyển vở**.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Giải bất phương trình bậc nhất giống giải phương trình, **chú ý đổi chiều khi nhân/chia số âm**.
- Biểu diễn trên trục số: `<` hoặc `>` dùng ngoặc tròn `(` `)`; `≤` hoặc `≥` dùng ngoặc vuông `[` `]`.
</div>
