---
layout: post
title: "Giá trị lớn nhất và giá trị nhỏ nhất của hàm số"
chapter: '52'
order: 2
lang: vi
categories:
- chapter52
lesson_type: required
excerpt: "Phân biệt cực trị (cục bộ) với GTLN/GTNN (toàn cục) và quy trình tìm GTLN, GTNN của hàm số liên tục trên đoạn [a; b]."
---

Đỉnh núi cao nhất trong một dãy đồi nhỏ gọi là **cực đại** (cục bộ), nhưng điểm cao nhất trên toàn bộ một cung đường giới hạn từ điểm $a$ đến điểm $b$ gọi là **giá trị lớn nhất (GTLN)**. Trên một đoạn đóng $[a; b]$, một hàm số liên tục chắc chắn luôn có cả GTLN lẫn GTNN — và ta chỉ cần so sánh giá trị tại hai đầu mút với các điểm $f'(x) = 0$ ở giữa!

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- nắm vững định nghĩa **GTLN ($\max$)** và **GTNN ($\min$)** của hàm số trên một tập $D$;
- thực hiện quy trình $3$ bước tìm GTLN, GTNN của hàm số liên tục trên đoạn $[a; b]$;
- tìm GTLN, GTNN trên khoảng hoặc nửa khoảng bằng bảng biến thiên.

</div>

## Quy trình tìm GTLN, GTNN trên đoạn $[a; b]$

<div class="textbook-theorem" markdown="1">
**Quy tắc 1 (Tìm $\max_{[a; b]} f(x)$ và $\min_{[a; b]} f(x)$).** Cho hàm số $y = f(x)$ liên tục trên đoạn $[a; b]$:
1. Tìm các điểm $x_1, x_2, \ldots \in (a; b)$ mà tại đó $f'(x) = 0$ hoặc $f'(x)$ không xác định.
2. Tính tất cả các giá trị $f(a)$, $f(b)$ và $f(x_1), f(x_2), \ldots$
3. Số **lớn nhất** trong các giá trị vừa tính là $\max_{[a; b]} f(x)$; số **nhỏ nhất** là $\min_{[a; b]} f(x)$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Tìm GTLN và GTNN của hàm số $f(x) = x^3 - 3x^2 - 9x + 5$ trên đoạn $[-2; 4]$.

- $f'(x) = 3x^2 - 6x - 9 = 0 \iff x = -1 \in (-2; 4)$ hoặc $x = 3 \in (-2; 4)$.
- Tính giá trị tại hai đầu mút và hai điểm dừng:
  $f(-2) = -8 - 12 + 18 + 5 = 3$;
  $f(-1) = -1 - 3 + 9 + 5 = \mathbf{10}$;
  $f(3) = 27 - 27 - 27 + 5 = \mathbf{-22}$;
  $f(4) = 64 - 48 - 36 + 5 = -15$.
- Kết luận: $\max_{[-2; 4]} f(x) = 10$ (tại $x = -1$) và $\min_{[-2; 4]} f(x) = -22$ (tại $x = 3$).
</div>

## Bài tập

**Bài tập 1 (Nhận biết).** Tìm GTLN và GTNN của hàm số $y = \dfrac{2x - 1}{x + 1}$ trên đoạn $[0; 2]$.

<details>
<summary>Đáp án</summary>

$y' = \dfrac{3}{(x + 1)^2} > 0 \;\forall x \in [0; 2]$ (hàm đồng biến trên $[0; 2]$).
Vậy $\min_{[0; 2]} y = y(0) = -1$ và $\max_{[0; 2]} y = y(2) = \dfrac{3}{3} = 1$.

</details>

**Bài tập 2 (Thông hiểu).** Tìm GTNN của hàm số $y = x + \dfrac{4}{x}$ trên khoảng $(0; +\infty)$.

<details>
<summary>Đáp án</summary>

$y' = 1 - \dfrac{4}{x^2} = 0 \iff x = 2$ (vì $x > 0$).
Bảng biến thiên cho thấy $y'$ đổi dấu từ âm sang dương qua $x = 2$, nên $\min_{(0; +\infty)} y = y(2) = 2 + \dfrac{4}{2} = 4$.

</details>

**Bài tập 3 (Vận dụng).** Tìm giá trị lớn nhất của hàm số $y = x\sqrt{8 - x^2}$ trên tập xác định của nó.

<details>
<summary>Đáp án</summary>

Tập xác định: $D = [-2\sqrt{2}; 2\sqrt{2}]$.
Đạo hàm: $y' = \sqrt{8 - x^2} + x \cdot \dfrac{-x}{\sqrt{8 - x^2}} = \dfrac{8 - 2x^2}{\sqrt{8 - x^2}} = 0 \iff x = \pm 2 \in (-2\sqrt{2}; 2\sqrt{2})$.
Tính các giá trị: $y(\pm 2\sqrt{2}) = 0$, $y(-2) = -4$, $y(2) = 4$. Vậy $\max y = 4$ tại $x = 2$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Trên đoạn $[a; b]$: chỉ giữ các nghiệm $f'(x) = 0$ nằm **bên trong $(a; b)$**, rồi so sánh trực tiếp $f(a), f(b), f(x_i)$.
</div>
