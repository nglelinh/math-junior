---
layout: post
title: "Phương trình bậc hai một ẩn"
chapter: '31'
order: 2
lang: vi
categories:
- chapter31
lesson_type: required
excerpt: "Định nghĩa phương trình bậc hai ax² + bx + c = 0, công thức nghiệm theo biệt thức Delta và công thức nghiệm thu gọn."
---

Phương trình bậc nhất $ax + b = 0$ chỉ có một nghiệm. Khi nâng bậc lên $ax^2 + bx + c = 0$ ($a \neq 0$), đồ thị trở thành đường cong parabola có thể cắt trục hoành tại $2$ điểm, chạm tại $1$ điểm hoặc không chạm điểm nào — tương ứng với **hai nghiệm phân biệt, nghiệm kép hay vô nghiệm**, được quyết định chỉ bởi một con số duy nhất: **biệt thức $\Delta$**.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- nhận biết phương trình bậc hai $ax^2 + bx + c = 0$ ($a \neq 0$) và xác định đúng dấu của $a, b, c$;
- tính **biệt thức $\Delta = b^2 - 4ac$** (hoặc $\Delta' = b'^2 - ac$) và giải chính xác mọi phương trình bậc hai;
- hiểu mối liên hệ giữa dấu của $\Delta$ và số giao điểm của parabola với trục hoành.

</div>

## Công thức nghiệm của phương trình bậc hai

<div class="textbook-theorem" markdown="1">
**Định lí 1 (Công thức nghiệm).** Cho phương trình bậc hai $ax^2 + bx + c = 0$ ($a \neq 0$). Đặt **biệt thức** $\Delta = b^2 - 4ac$:

- Nếu **$\Delta > 0$**: phương trình có **hai nghiệm phân biệt**:
  $$x_1 = \dfrac{-b + \sqrt{\Delta}}{2a}, \qquad x_2 = \dfrac{-b - \sqrt{\Delta}}{2a}.$$
- Nếu **$\Delta = 0$**: phương trình có **nghiệm kép**:
  $$x_1 = x_2 = -\dfrac{b}{2a}.$$
- Nếu **$\Delta < 0$**: phương trình **vô nghiệm** (trên $\mathbb{R}$).
</div>

**Công thức nghiệm thu gọn (khi $b = 2b'$ chẵn):** Đặt $\Delta' = b'^2 - ac$.
- $\Delta' > 0$: $x_1 = \dfrac{-b' + \sqrt{\Delta'}}{a}$, $x_2 = \dfrac{-b' - \sqrt{\Delta'}}{a}$.
- $\Delta' = 0$: $x_1 = x_2 = -\dfrac{b'}{a}$.
- $\Delta' < 0$: vô nghiệm.

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Giải phương trình $2x^2 - 5x + 2 = 0$.

Ta có $a = 2, b = -5, c = 2 \implies \Delta = (-5)^2 - 4 \cdot 2 \cdot 2 = 25 - 16 = 9 > 0$.
Vậy phương trình có $2$ nghiệm phân biệt:
$x_1 = \dfrac{5 + 3}{4} = 2$, $\;x_2 = \dfrac{5 - 3}{4} = \dfrac{1}{2}$.
</div>

## Minh hoạ: Parabola dịch chuyển và dấu của $\Delta$

Hãy bấm **Tạm dừng / Chạy tự động** hoặc kéo $a, b, c$ để thấy khi parabola dịch lên xuống, $\Delta$ đổi dấu và hai giao điểm với trục hoành tách ra ($\Delta > 0$), chập lại ($\Delta = 0$) rồi biến mất ($\Delta < 0$):

{% include interactive-frame.html path="interactives/chapter31/parabola-delta.html" title="Minh hoạ: Parabola và biệt thức Delta" description="Theo dõi số nghiệm của phương trình bậc hai thay đổi theo dấu của biệt thức Delta." height="330px" %}

## Bài tập

**Bài tập 1 (Nhận biết).** Giải phương trình khuyết $b$: $3x^2 - 27 = 0$ và phương trình khuyết $c$: $2x^2 + 6x = 0$.

<details>
<summary>Đáp án</summary>

- $3x^2 = 27 \iff x^2 = 9 \iff x = \pm 3$.
- $2x(x + 3) = 0 \iff x = 0$ hoặc $x = -3$.

</details>

**Bài tập 2 (Thông hiểu).** Giải phương trình bằng công thức nghiệm thu gọn: $x^2 - 6x + 9 = 0$ và $x^2 + 4x + 5 = 0$.

<details>
<summary>Đáp án</summary>

- $x^2 - 6x + 9 = 0$: $b' = -3$, $\Delta' = (-3)^2 - 1 \cdot 9 = 0 \implies$ nghiệm kép $x_1 = x_2 = 3$.
- $x^2 + 4x + 5 = 0$: $b' = 2$, $\Delta' = 2^2 - 1 \cdot 5 = -1 < 0 \implies$ phương trình **vô nghiệm**.

</details>

**Bài tập 3 (Vận dụng).** Tìm giá trị của $m$ để phương trình $x^2 - 2(m - 1)x + m^2 = 0$ có $2$ nghiệm phân biệt.

<details>
<summary>Đáp án</summary>

$a = 1, b' = -(m - 1), c = m^2$.
$\Delta' = [-(m - 1)]^2 - 1 \cdot m^2 = (m^2 - 2m + 1) - m^2 = -2m + 1$.
Để phương trình có $2$ nghiệm phân biệt: $\Delta' > 0 \iff -2m + 1 > 0 \iff m < \dfrac{1}{2}$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Nhớ $\Delta = b^2 - 4ac$: dương ($2$ nghiệm), bằng $0$ (nghiệm kép), âm (vô nghiệm).
- Khi $b$ chẵn, dùng $\Delta' = b'^2 - ac$ số nhỏ gọn hơn $4$ lần!
</div>
