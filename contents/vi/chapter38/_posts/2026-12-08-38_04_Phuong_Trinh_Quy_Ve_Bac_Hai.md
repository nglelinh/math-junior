---
layout: post
title: "Phương trình quy về phương trình bậc hai"
chapter: '38'
order: 4
lang: vi
categories:
- chapter38
lesson_type: required
excerpt: "Cách giải hai dạng phương trình chứa căn thức bậc hai: căn f(x) = căn g(x) và căn f(x) = g(x) bằng phép bình phương và thử lại."
---

Khi giải phương trình chứa căn bậc hai như $\sqrt{x^2 - 3x + 2} = \sqrt{2x - 4}$ hay $\sqrt{2x^2 - 3} = x$, phép bình phương hai vế giúp mất dấu căn để đưa về phương trình bậc hai. Nhưng cẩn thận: bình phương hai vế chỉ là phép biến đổi **hệ quả**, có thể sinh ra **nghiệm ngoại lai**!

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- giải thành thạo hai dạng phương trình vô tỉ cơ bản: $\sqrt{f(x)} = \sqrt{g(x)}$ và $\sqrt{f(x)} = g(x)$;
- hiểu rõ vì sao **bắt buộc thử lại nghiệm** (hoặc đặt điều kiện không âm cho vế phải $g(x) \ge 0$) sau khi bình phương hai vế.

</div>

## Hai dạng phương trình chứa căn cơ bản

<div class="textbook-theorem" markdown="1">
**Quy tắc 1 (Giải phương trình chứa căn bằng bình phương).**
1. **Dạng $\sqrt{f(x)} = \sqrt{g(x)}$:** Bình phương hai vế giải $f(x) = g(x)$, sau đó **thay nghiệm vào $f(x) \ge 0$ (hoặc $g(x) \ge 0$)** để kiểm tra và loại nghiệm ngoại lai.
2. **Dạng $\sqrt{f(x)} = g(x)$:** Bình phương hai vế giải $f(x) = [g(x)]^2$ (hoặc đặt tương đương $\begin{cases} g(x) \ge 0 \\ f(x) = [g(x)]^2 \end{cases}$), rồi **thử lại vào phương trình ban đầu** để loại nghiệm làm $g(x) < 0$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Giải phương trình: $\sqrt{x^2 + 2x - 3} = x + 1$.

- Điều kiện vế phải không âm: $x + 1 \ge 0 \iff x \ge -1$.
- Bình phương hai vế: $x^2 + 2x - 3 = (x + 1)^2 = x^2 + 2x + 1 \iff -3 = 1$ (vô lí!).
Vậy phương trình **vô nghiệm**.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2.** Giải phương trình: $\sqrt{2x^2 - 4x + 9} = x + 1$.

- Bình phương hai vế: $2x^2 - 4x + 9 = (x + 1)^2 = x^2 + 2x + 1 \iff x^2 - 6x + 8 = 0 \implies x = 2$ hoặc $x = 4$.
- Thử lại vào phương trình ban đầu:
  - Với $x = 2$: $\text{VT} = \sqrt{8 - 8 + 9} = 3 = 2 + 1 = \text{VP}$ (nhận).
  - Với $x = 4$: $\text{VT} = \sqrt{32 - 16 + 9} = 5 = 4 + 1 = \text{VP}$ (nhận).
Vậy tập nghiệm là $S = \{2; 4\}$.
</div>

## Bài tập

**Bài tập 1 (Nhận biết).** Giải phương trình: $\sqrt{x^2 - 3x + 6} = \sqrt{2x + 2}$.

<details>
<summary>Đáp án</summary>

Bình phương hai vế: $x^2 - 3x + 6 = 2x + 2 \iff x^2 - 5x + 4 = 0 \implies x = 1$ hoặc $x = 4$.
Thử lại với $2x + 2 \ge 0$: cả $x = 1$ ($4 \ge 0$) và $x = 4$ ($10 \ge 0$) đều thoả mãn. Vậy $S = \{1; 4\}$.

</details>

**Bài tập 2 (Thông hiểu).** Giải phương trình: $\sqrt{3x^2 - 4x + 1} = x - 1$.

<details>
<summary>Đáp án</summary>

Điều kiện $x - 1 \ge 0 \iff x \ge 1$.
Bình phương hai vế: $3x^2 - 4x + 1 = x^2 - 2x + 1 \iff 2x^2 - 2x = 0 \iff 2x(x - 1) = 0 \implies x = 0$ (loại vì $< 1$) hoặc $x = 1$ (nhận).
Vậy nghiệm duy nhất $x = 1$.

</details>

**Bài tập 3 (Vận dụng).** Giải phương trình: $\sqrt{x^2 - 4x + 3} = \sqrt{1 - x}$.

<details>
<summary>Đáp án</summary>

Bình phương hai vế: $x^2 - 4x + 3 = 1 - x \iff x^2 - 3x + 2 = 0 \implies x = 1$ hoặc $x = 2$.
Thử lại điều kiện $1 - x \ge 0$:
- $x = 1$: $1 - 1 = 0 \ge 0$ (nhận);
- $x = 2$: $1 - 2 = -1 < 0$ (loại!).
Vậy tập nghiệm là $S = \{1\}$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Luôn **thử lại nghiệm** trực tiếp vào phương trình gốc sau khi bình phương hai vế!
</div>
