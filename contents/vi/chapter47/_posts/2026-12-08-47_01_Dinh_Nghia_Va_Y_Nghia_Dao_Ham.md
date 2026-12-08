---
layout: post
title: "Định nghĩa và ý nghĩa của đạo hàm"
chapter: '47'
order: 1
lang: vi
categories:
- chapter47
lesson_type: required
excerpt: "Định nghĩa đạo hàm tại một điểm qua giới hạn, ý nghĩa vật lí (vận tốc tức thời) và ý nghĩa hình học (hệ số góc tiếp tuyến)."
---

Một chiếc ô tô đi $100\text{ km}$ hết $2$ giờ thì vận tốc **trung bình** là $50\text{ km/h}$. Nhưng trên đồng hồ công-tơ-mét ngay tại giây phút đi qua vạch đích, kim chỉ $72\text{ km/h}$ — đó là **vận tốc tức thời**, tốc độ thay đổi trong một khoảng thời gian $\Delta t \to 0$ vô cùng nhỏ! Phép toán tìm tốc độ thay đổi tức thời đó chính là **đạo hàm** — khái niệm trung tâm của Giải tích.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- nắm vững định nghĩa **đạo hàm tại một điểm $x_0$**: $f'(x_0) = \lim_{\Delta x \to 0} \dfrac{f(x_0 + \Delta x) - f(x_0)}{\Delta x}$;
- hiểu **ý nghĩa vật lí** ($v(t) = s'(t)$) và **ý nghĩa hình học** ($f'(x_0)$ là hệ số góc tiếp tuyến);
- viết được **phương trình tiếp tuyến** của đồ thị hàm số tại điểm $M_0(x_0; y_0)$.

</div>

## Định nghĩa đạo hàm và phương trình tiếp tuyến

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Đạo hàm tại một điểm).** Cho hàm số $y = f(x)$ xác định trên $(a; b)$ và $x_0 \in (a; b)$. Nếu tồn tại giới hạn hữu hạn:

$$f'(x_0) = \lim_{x \to x_0} \dfrac{f(x) - f(x_0)}{x - x_0} = \lim_{\Delta x \to 0} \dfrac{f(x_0 + \Delta x) - f(x_0)}{\Delta x},$$

thì giới hạn đó gọi là **đạo hàm của hàm số $f$ tại $x_0$**, kí hiệu $f'(x_0)$ hay $y'(x_0)$.
</div>

<div class="textbook-theorem" markdown="1">
**Định lí 1 (Phương trình tiếp tuyến).** Đạo hàm $f'(x_0)$ chính là **hệ số góc của tiếp tuyến** với đồ thị $(C): y = f(x)$ tại tiếp điểm $M_0(x_0; f(x_0))$. Phương trình tiếp tuyến tại $M_0$ là:

$$y - f(x_0) = f'(x_0)(x - x_0) \iff y = f'(x_0)(x - x_0) + f(x_0).$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Tính đạo hàm của $f(x) = x^2$ tại $x_0 = 2$ bằng định nghĩa và viết phương trình tiếp tuyến tại $M(2; 4)$.

- $f'(2) = \lim_{x \to 2} \dfrac{x^2 - 4}{x - 2} = \lim_{x \to 2} (x + 2) = 4$.
- Phương trình tiếp tuyến tại $M(2; 4)$: $y = 4(x - 2) + 4 \iff y = 4x - 4$.
</div>

## Minh hoạ: Cát tuyến $PQ$ xoay thành tiếp tuyến khi $h \to 0$

Hãy bấm **Tạm dừng / Chạy tự động** hoặc kéo thanh trượt $h$ về $0$ để thấy đường cát tuyến đỏ $PQ$ quay dần và trùng khít với đường tiếp tuyến xanh tại $P$:

{% include interactive-frame.html path="interactives/chapter47/secant-tangent.html" title="Minh hoạ: Cát tuyến đến tiếp tuyến" description="Quan sát cát tuyến PQ tiến dần thành tiếp tuyến khi khoảng h tiến về 0." height="320px" %}

## Bài tập

**Bài tập 1 (Nhận biết).** Một vật chuyển động theo phương trình $s(t) = t^2 + 3t$ (mét, $t$ tính bằng giây). Tính vận tốc trung bình từ $t = 1$ đến $t = 3$.

<details>
<summary>Đáp án</summary>

$v_{\text{tb}} = \dfrac{s(3) - s(1)}{3 - 1} = \dfrac{(9 + 9) - (1 + 3)}{2} = \dfrac{14}{2} = 7\text{ m/s}$.

</details>

**Bài tập 2 (Thông hiểu).** Dùng định nghĩa tính đạo hàm của hàm số $f(x) = 3x^2 - 1$ tại $x_0 = 1$.

<details>
<summary>Đáp án</summary>

$f'(1) = \lim_{x \to 1} \dfrac{(3x^2 - 1) - 2}{x - 1} = \lim_{x \to 1} \dfrac{3(x^2 - 1)}{x - 1} = \lim_{x \to 1} 3(x + 1) = 6$.

</details>

**Bài tập 3 (Vận dụng).** Viết phương trình tiếp tuyến của đồ thị $(P): y = x^2 - 2x + 3$ tại điểm có hoành độ $x_0 = 3$ (biết $f'(3) = 4$).

<details>
<summary>Đáp án</summary>

Tung độ tiếp điểm: $y_0 = 3^2 - 2(3) + 3 = 6$.
Phương trình tiếp tuyến: $y = 4(x - 3) + 6 \iff y = 4x - 6$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- $f'(x_0)$ vừa là **vận tốc tức thời** (Vật lí), vừa là **hệ số góc tiếp tuyến** (Hình học).
- Phương trình tiếp tuyến tại $(x_0; y_0)$: $y = f'(x_0)(x - x_0) + y_0$.
</div>
