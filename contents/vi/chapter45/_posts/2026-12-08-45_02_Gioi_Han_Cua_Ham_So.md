---
layout: post
title: "Giới hạn của hàm số"
chapter: '45'
order: 2
lang: vi
categories:
- chapter45
lesson_type: required
excerpt: "Giới hạn hữu hạn của hàm số tại một điểm, giới hạn một phía, giới hạn ở vô cực và cách khử dạng vô định 0/0."
---

Hàm số $f(x) = \dfrac{x^2 - 1}{x - 1}$ không xác định tại $x = 1$ (vì mẫu bằng $0$). Nhưng khi $x$ tiến càng gần $1$ từ hai phía ($0{,}99$; $0{,}999$ hay $1{,}001$), giá trị $f(x)$ tiến sát về đúng $2$! **Giới hạn của hàm số** cho phép ta khảo sát hành vi của $f(x)$ ngay sát những "lỗ thủng" hay ở tận vô cực.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- hiểu ý nghĩa của **giới hạn hữu hạn** $\lim_{x \to x_0} f(x) = L$ và **giới hạn một phía** ($x \to x_0^+$ và $x \to x_0^-$);
- khử dạng vô định $\dfrac{0}{0}$ bằng cách phân tích nhân tử hoặc nhân biểu thức liên hợp;
- tính giới hạn của hàm số khi $x \to \pm\infty$ và nhận biết giới hạn vô cực.

</div>

## Giới hạn tại một điểm và giới hạn một phía

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Giới hạn tại điểm và một phía).**
- $\lim_{x \to x_0} f(x) = L$ nếu với mọi dãy $x_n \to x_0$ ($x_n \neq x_0$), ta đều có $f(x_n) \to L$.
- Hàm số có giới hạn $L$ tại $x_0$ khi và chỉ khi **giới hạn phải** và **giới hạn trái** cùng tồn tại và bằng $L$:
  $$\lim_{x \to x_0} f(x) = L \iff \lim_{x \to x_0^+} f(x) = \lim_{x \to x_0^-} f(x) = L.$$
</div>

**Kĩ thuật khử dạng vô định $\dfrac{0}{0}$:** Khi thay $x = x_0$ vào $\dfrac{P(x)}{Q(x)}$ cho kết quả $\dfrac{0}{0}$, hãy phân tích tử và mẫu để rút gọn nhân tử $(x - x_0)$ (nếu có căn thức thì nhân thêm biểu thức liên hợp).

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Tính các giới hạn sau:
1. $\lim_{x \to 2} \dfrac{x^2 - 4}{x - 2} = \lim_{x \to 2} \dfrac{(x - 2)(x + 2)}{x - 2} = \lim_{x \to 2} (x + 2) = 4$.
2. $\lim_{x \to +\infty} \dfrac{2x - 3}{x + 1} = \lim_{x \to +\infty} \dfrac{2 - \frac{3}{x}}{1 + \frac{1}{x}} = 2$.
</div>

## Minh hoạ: Tiến sát tới lỗ thủng của đồ thị

Hãy quan sát điểm màu đỏ trượt lại gần $x = 1$ từ hai phía để thấy $f(x) = \dfrac{x^2 - 1}{x - 1}$ tiến sát về $2$ dù tại $x = 1$ có một lỗ thủng:

{% include interactive-frame.html path="interactives/chapter45/limit-zoom.html" title="Minh hoạ: Giới hạn hàm số tại một điểm" description="Quan sát giá trị f(x) tiến về 2 khi x tiến sát về 1 từ cả hai phía." height="320px" %}

## Bài tập

**Bài tập 1 (Nhận biết).** Tính $\lim_{x \to 3} (2x^2 - 5x + 1)$.

<details>
<summary>Đáp án</summary>

Thay trực tiếp $x = 3$: $2 \cdot 9 - 5 \cdot 3 + 1 = 4$.

</details>

**Bài tập 2 (Thông hiểu).** Tính $\lim_{x \to 1} \dfrac{\sqrt{x + 3} - 2}{x - 1}$.

<details>
<summary>Đáp án</summary>

Nhân tử và mẫu với biểu thức liên hợp $\sqrt{x + 3} + 2$:
$\lim_{x \to 1} \dfrac{(x + 3) - 4}{(x - 1)(\sqrt{x + 3} + 2)} = \lim_{x \to 1} \dfrac{1}{\sqrt{x + 3} + 2} = \dfrac{1}{2 + 2} = \dfrac{1}{4}$.

</details>

**Bài tập 3 (Vận dụng).** Tính $\lim_{x \to -\infty} \dfrac{4x + 1}{\sqrt{x^2 + 1} - x}$.

<details>
<summary>Đáp án</summary>

Chú ý khi $x \to -\infty$ thì $x < 0$, nên $\sqrt{x^2} = \lvert x \rvert = -x$.
Chia cả tử và mẫu cho $x$ (vào trong căn chia cho $x^2$, nhớ đổi dấu `-` ra ngoài căn):
$\sqrt{x^2 + 1} = -x\sqrt{1 + \frac{1}{x^2}}$.
Biểu thức trở thành $\lim_{x \to -\infty} \dfrac{4 + \frac{1}{x}}{-\sqrt{1 + \frac{1}{x^2}} - 1} = \dfrac{4}{-1 - 1} = -2$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Dạng $\dfrac{0}{0}$: phân tích nhân tử hoặc nhân liên hợp để triệt tiêu $(x - x_0)$.
- Khi $x \to -\infty$, nhớ $\sqrt{x^2} = -x$!
</div>
