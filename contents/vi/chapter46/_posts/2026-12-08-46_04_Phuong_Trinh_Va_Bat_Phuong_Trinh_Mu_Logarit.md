---
layout: post
title: "Phương trình và bất phương trình mũ, logarit"
chapter: '46'
order: 4
lang: vi
categories:
- chapter46
lesson_type: required
excerpt: "Cách giải phương trình và bất phương trình mũ, logarit cơ bản bằng đưa về cùng cơ số hoặc logarit hoá, chú ý chiều bất đẳng thức."
---

Nếu gửi $100$ triệu đồng lãi kép $7\%$/năm, sau bao nhiêu năm số tiền tăng gấp đôi lên $200$ triệu? Phương trình cần giải là $100 \cdot (1{,}07)^n = 200 \iff (1{,}07)^n = 2$. Đáp số chính là $n = \log_{1{,}07} 2 \approx 10{,}24$ năm! Việc giải **phương trình và bất phương trình mũ, logarit** luôn dựa trên hai kĩ năng chính: đưa về **cùng cơ số** và đặt **điều kiện xác định**.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- giải thành thạo phương trình mũ cơ bản $a^x = b$ và phương trình logarit $\log_a x = b$;
- giải bất phương trình mũ và logarit cơ bản (chú ý **giữ chiều khi $a > 1$**, **đảo chiều khi $0 < a < 1$**);
- nhớ đặt điều kiện $f(x) > 0$ trước khi giải phương trình, bất phương trình logarit.

</div>

## Phương trình và bất phương trình cơ bản ($0 < a \neq 1$)

<div class="textbook-theorem" markdown="1">
**Quy tắc 1 (Phương trình cơ bản).**
- **Mũ:** $a^{f(x)} = b$: nếu $b \le 0$ thì **vô nghiệm**; nếu $b > 0$ thì $f(x) = \log_a b$.
- **Logarit:** $\log_a f(x) = b \iff f(x) = a^b$ (tự động thoả mãn $f(x) = a^b > 0$!).
</div>

<div class="textbook-theorem" markdown="1">
**Quy tắc 2 (Bất phương trình cơ bản — chú ý cơ số $a$!).**
- Khi **$a > 1$** (giữ nguyên chiều):
  $$a^{f(x)} > a^{g(x)} \iff f(x) > g(x); \qquad \log_a f(x) > \log_a g(x) \iff f(x) > g(x) > 0.$$
- Khi **$0 < a < 1$** (**đảo chiều!**):
  $$a^{f(x)} > a^{g(x)} \iff f(x) < g(x); \qquad \log_a f(x) > \log_a g(x) \iff 0 < f(x) < g(x).$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Giải bất phương trình: $\log_{0{,}5}(x - 1) \ge -2$.

- Điều kiện xác định: $x - 1 > 0 \iff x > 1$.
- Viết $-2 = \log_{0{,}5}(0{,}5^{-2}) = \log_{0{,}5} 4$.
- Vì cơ số $0 < 0{,}5 < 1$, ta **đổi chiều $\ge$ thành $\le$**: $x - 1 \le 4 \iff x \le 5$.
- Kết hợp điều kiện $x > 1$, tập nghiệm là $S = (1; 5]$.
</div>

## Bài tập

**Bài tập 1 (Nhận biết).** Giải phương trình: $3^{2x - 1} = 27$.

<details>
<summary>Đáp án</summary>

$3^{2x - 1} = 3^3 \iff 2x - 1 = 3 \iff x = 2$.

</details>

**Bài tập 2 (Thông hiểu).** Giải phương trình: $\log_2(x^2 - 3x) = 2$.

<details>
<summary>Đáp án</summary>

$x^2 - 3x = 2^2 = 4 \iff x^2 - 3x - 4 = 0 \implies x = 4$ hoặc $x = -1$.
(Kiểm tra điều kiện $x^2 - 3x > 0$: cả $4$ và $-1$ đều cho $x^2 - 3x = 4 > 0$, nên đều nhận.)

</details>

**Bài tập 3 (Vận dụng).** Giải bất phương trình: $\left(\dfrac{1}{3}\right)^{x^2 - 2x} \ge \dfrac{1}{27}$.

<details>
<summary>Đáp án</summary>

Viết $\dfrac{1}{27} = \left(\dfrac{1}{3}\right)^3$. Vì cơ số $0 < \dfrac{1}{3} < 1$ nên đổi chiều bất đẳng thức:
$x^2 - 2x \le 3 \iff x^2 - 2x - 3 \le 0 \iff -1 \le x \le 3$. Tập nghiệm $S = [-1; 3]$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Cơ số $a > 1 \to$ giữ chiều; cơ số $0 < a < 1 \to$ **đổi chiều**.
- Với bất phương trình logarit $\log_a f(x) < b$, **không bao giờ quên** điều kiện $f(x) > 0$!
</div>
