---
layout: post
title: "Phân số và phân số bằng nhau"
chapter: '03'
order: 1
lang: vi
categories:
- chapter03
lesson_type: required
excerpt: "Khái niệm phân số với tử và mẫu là số nguyên, hai phân số bằng nhau và cách rút gọn về phân số tối giản."
---

Ở tiểu học, $\dfrac{3}{4}$ chiếc bánh nghĩa là chia chiếc bánh thành $4$ phần bằng nhau rồi lấy $3$ phần. Nhưng nếu nhiệt độ giảm $\dfrac{3}{4}$ độ, hoặc một thương phép chia có số âm như $(-3) : 4$, ta cần mở rộng khái niệm phân số cho cả số nguyên âm.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- viết được kết quả phép chia hai số nguyên dưới dạng phân số $\dfrac{a}{b}$ với $b \neq 0$;
- nhận biết và kiểm tra hai phân số bằng nhau bằng quy tắc tích chéo;
- vận dụng tính chất cơ bản để rút gọn phân số về dạng tối giản và viết phân số có mẫu dương.

</div>

## Khái niệm phân số

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Phân số).** Với $a, b \in \mathbb{Z}$ và $b \neq 0$, ta gọi $\dfrac{a}{b}$ là một **phân số**, trong đó $a$ là **tử số** (tử) và $b$ là **mẫu số** (mẫu). Phân số $\dfrac{a}{b}$ là kết quả của phép chia $a : b$.
</div>

Mọi số nguyên $a$ đều có thể viết dưới dạng phân số với mẫu bằng $1$: $a = \dfrac{a}{1}$. Để thuận tiện tính toán và so sánh, ta thường đổi dấu để mẫu số luôn dương: $\dfrac{a}{-b} = \dfrac{-a}{b}$ (với $b > 0$).

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Viết các phép chia sau dưới dạng phân số có mẫu dương:

- $(-5) : 7 = \dfrac{-5}{7}$;
- $4 : (-9) = \dfrac{4}{-9} = \dfrac{-4}{9}$;
- $(-6) : (-11) = \dfrac{-6}{-11} = \dfrac{6}{11}$.
</div>

## Hai phân số bằng nhau

Khi cắt một thanh sô-cô-la thành $2$ phần lấy $1$ phần, hay cắt thành $4$ phần lấy $2$ phần, lượng sô-cô-la nhận được là như nhau: $\dfrac{1}{2} = \dfrac{2}{4}$. Tổng quát, ta có quy tắc nhận biết hai phân số bằng nhau:

<div class="textbook-theorem" markdown="1">
**Tính chất 1 (Hai phân số bằng nhau).** Hai phân số $\dfrac{a}{b}$ và $\dfrac{c}{d}$ ($b \neq 0, d \neq 0$) bằng nhau khi và chỉ khi tích chéo của chúng bằng nhau:

$$\dfrac{a}{b} = \dfrac{c}{d} \iff a \cdot d = b \cdot c.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2.** Kiểm tra cặp phân số sau có bằng nhau không:

1. $\dfrac{-3}{4}$ và $\dfrac{6}{-8}$: ta có $(-3) \cdot (-8) = 24$ và $4 \cdot 6 = 24$, suy ra $\dfrac{-3}{4} = \dfrac{6}{-8}$.
2. Tìm $x \in \mathbb{Z}$ biết $\dfrac{x}{6} = \dfrac{-10}{12}$: từ $x \cdot 12 = 6 \cdot (-10) = -60$, suy ra $x = (-60) : 12 = -5$.
</div>

## Tính chất cơ bản và rút gọn phân số

<div class="textbook-theorem" markdown="1">
**Tính chất 2 (Tính chất cơ bản của phân số).**

1. Nếu nhân cả tử và mẫu của một phân số với cùng một số nguyên khác $0$ thì được phân số bằng phân số đã cho:
   $$\dfrac{a}{b} = \dfrac{a \cdot m}{b \cdot m} \quad (m \in \mathbb{Z},\; m \neq 0).$$
2. Nếu chia cả tử và mẫu của một phân số cho một **ước chung** của chúng thì được phân số bằng phân số đã cho:
   $$\dfrac{a}{b} = \dfrac{a : n}{b : n} \quad (n \in \operatorname{ƯC}(a, b)).$$
</div>

Khi chia cả tử và mẫu cho $\operatorname{ƯCLN}(\lvert a \rvert, \lvert b \rvert)$, ta thu được **phân số tối giản** — phân số mà tử và mẫu chỉ có ước chung là $1$ và $-1$.

<div class="textbook-example" markdown="1">
**Ví dụ 3.** Rút gọn về phân số tối giản:

$$\dfrac{-36}{48} = \dfrac{-36 : 12}{48 : 12} = \dfrac{-3}{4}, \qquad \dfrac{25}{-75} = \dfrac{-25}{75} = \dfrac{-25 : 25}{75 : 25} = \dfrac{-1}{3}.$$
</div>

## Bài tập

**Bài tập 1 (Nhận biết).** Viết các phân số sau dưới dạng phân số có mẫu dương: $\dfrac{7}{-13}$; $\dfrac{-8}{-15}$; $\dfrac{0}{-5}$.

<details>
<summary>Đáp án</summary>

$\dfrac{7}{-13} = \dfrac{-7}{13}$; $\quad \dfrac{-8}{-15} = \dfrac{8}{15}$; $\quad \dfrac{0}{-5} = \dfrac{0}{5} = 0$.

</details>

**Bài tập 2 (Thông hiểu).** Tìm số nguyên $x$ biết $\dfrac{-4}{9} = \dfrac{12}{x}$.

<details>
<summary>Đáp án</summary>

Ta có $(-4) \cdot x = 9 \cdot 12 = 108 \implies x = 108 : (-4) = -27$.

</details>

**Bài tập 3 (Vận dụng).** Rút gọn biểu thức $\dfrac{15 \cdot 8 - 15 \cdot 3}{35 \cdot 2}$ về phân số tối giản.

<details>
<summary>Đáp án</summary>

Tử số: $15 \cdot (8 - 3) = 15 \cdot 5 = 75$. Mẫu số: $35 \cdot 2 = 70$.
Ta có $\dfrac{75}{70} = \dfrac{75 : 5}{70 : 5} = \dfrac{15}{14}$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Phân số $\dfrac{a}{b}$ ($a, b \in \mathbb{Z}, b \neq 0$) biểu diễn thương của phép chia $a : b$.
- $\dfrac{a}{b} = \dfrac{c}{d} \iff a \cdot d = b \cdot c$.
- Để rút gọn về phân số tối giản có mẫu dương, đổi dấu mẫu thành dương rồi chia cả tử và mẫu cho $\operatorname{ƯCLN}(\lvert a \rvert, \lvert b \rvert)$.
</div>
