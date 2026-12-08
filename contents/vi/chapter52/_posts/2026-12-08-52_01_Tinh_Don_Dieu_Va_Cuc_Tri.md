---
layout: post
title: "Tính đơn điệu và cực trị của hàm số"
chapter: '52'
order: 1
lang: vi
categories:
- chapter52
lesson_type: required
excerpt: "Mối liên hệ giữa dấu đạo hàm f'(x) với khoảng đồng biến, nghịch biến và hai quy tắc tìm điểm cực đại, cực tiểu của hàm số."
---

Một chiếc tàu lượn siêu tốc đang lao lên dốc khi vận tốc theo chiều thẳng đứng mang dấu dương ($f'(x) > 0$), lao xuống dốc khi dấu âm ($f'(x) < 0$), và đạt tới đỉnh cao nhất hay đáy sâu nhất đúng tại khoảnh khắc đạo hàm đổi dấu qua $0$! Chỉ cần lập **bảng xét dấu $f'(x)$**, ta nắm gọn hình dáng lên xuống của mọi đồ thị hàm số.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- xác định khoảng **đồng biến**, **nghịch biến** dựa vào dấu của $f'(x)$;
- phân biệt **điểm cực trị của hàm số ($x_0$)**, **giá trị cực trị ($y_{\text{CT}}$)** và **điểm cực trị của đồ thị ($M(x_0; y_0)$)**;
- tìm cực trị bằng **bảng biến thiên** ($f'(x)$ đổi dấu qua $x_0$) hoặc quy tắc đạo hàm cấp hai.

</div>

## Tính đơn điệu và cực trị

<div class="textbook-theorem" markdown="1">
**Định lí 1 (Tính đơn điệu).** Cho hàm số $y = f(x)$ có đạo hàm trên khoảng $K$:
- Nếu $f'(x) > 0$ với mọi $x \in K$ thì hàm số **đồng biến** trên $K$.
- Nếu $f'(x) < 0$ với mọi $x \in K$ thì hàm số **nghịch biến** trên $K$.
</div>

<div class="textbook-theorem" markdown="1">
**Định lí 2 (Điều kiện đủ để có cực trị).** Giả sử hàm số $y = f(x)$ liên tục trên $(a; b)$ chứa $x_0$ và có đạo hàm (hoặc trừ tại $x_0$):
- Nếu $f'(x)$ đổi dấu từ **dương sang âm** khi đi qua $x_0$ $\implies x_0$ là **điểm cực đại**.
- Nếu $f'(x)$ đổi dấu từ **âm sang dương** khi đi qua $x_0$ $\implies x_0$ là **điểm cực tiểu**.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Tìm khoảng đồng biến, nghịch biến và cực trị của hàm số $y = x^3 - 3x$.

- Tập xác định: $D = \mathbb{R}$. Đạo hàm: $y' = 3x^2 - 3 = 0 \iff x = -1$ hoặc $x = 1$.
- Dấu của $y'$ ("trong trái, ngoài cùng"): $y' > 0$ trên $(-\infty; -1) \cup (1; +\infty)$; $y' < 0$ trên $(-1; 1)$.
- Hàm số đồng biến trên $(-\infty; -1)$ và $(1; +\infty)$; nghịch biến trên $(-1; 1)$.
- Đạt **cực đại** tại $x = -1$ với $y_{\text{CĐ}} = 2$; đạt **cực tiểu** tại $x = 1$ với $y_{\text{CT}} = -2$.
</div>

## Minh hoạ: Dấu đạo hàm $f'(x)$ và cực trị của $f(x)$

Hãy quan sát điểm chạy dọc trên đồ thị $f(x) = x^3 - 3x$ (xanh) đồng bộ với đồ thị đạo hàm $f'(x) = 3x^2 - 3$ (vàng): mỗi khi $f'(x)$ cắt trục hoành, $f(x)$ đạt cực đại hoặc cực tiểu!

{% include interactive-frame.html path="interactives/chapter52/function-analyzer.html" title="Minh hoạ: Dấu đạo hàm và cực trị" description="Theo dõi đồng thời f(x) và f'(x) để thấy mối liên hệ giữa dấu đạo hàm và chiều biến thiên." height="450px" %}

## Bài tập

**Bài tập 1 (Nhận biết).** Tìm khoảng nghịch biến của hàm số $y = -x^3 + 3x^2 + 1$.

<details>
<summary>Đáp án</summary>

$y' = -3x^2 + 6x = 0 \iff x = 0$ hoặc $x = 2$.
Vì $a = -3 < 0$ nên $y' < 0$ ngoài khoảng hai nghiệm: hàm số nghịch biến trên $(-\infty; 0)$ và $(2; +\infty)$.

</details>

**Bài tập 2 (Thông hiểu).** Tìm điểm cực tiểu của hàm số $y = x^4 - 2x^2 + 3$.

<details>
<summary>Đáp án</summary>

$y' = 4x^3 - 4x = 4x(x^2 - 1) = 0 \iff x = -1, x = 0, x = 1$.
Lập bảng xét dấu (đổi dấu `- , + , - , +`): hàm số đạt cực tiểu tại $x = -1$ và $x = 1$ (với $y_{\text{CT}} = 2$).

</details>

**Bài tập 3 (Vận dụng).** Tìm các giá trị của $m$ để hàm số $y = \dfrac{1}{3}x^3 - mx^2 + (m + 2)x + 1$ đồng biến trên $\mathbb{R}$.

<details>
<summary>Đáp án</summary>

$y' = x^2 - 2mx + m + 2$. Hàm số đồng biến trên $\mathbb{R} \iff y' \ge 0\;\forall x \in \mathbb{R}$.
Vì $a = 1 > 0$, điều kiện là $\Delta' \le 0 \iff m^2 - (m + 2) \le 0 \iff m^2 - m - 2 \le 0 \iff -1 \le m \le 2$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Cực trị xảy ra tại điểm mà $f'(x)$ **đổi dấu** (nếu $f'(x_0) = 0$ nhưng không đổi dấu, như $y = x^3$ tại $0$, thì **không phải cực trị**!).
</div>
