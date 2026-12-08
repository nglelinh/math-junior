---
layout: post
title: "Hàm số mũ và hàm số logarit"
chapter: '46'
order: 3
lang: vi
categories:
- chapter46
lesson_type: required
excerpt: "Tính chất, đồ thị đối xứng qua đường y = x của hàm số mũ y = a^x và hàm số logarit y = log_a(x), cùng ứng dụng độ pH, độ Richter."
---

Đồ thị hàm số mũ $y = 2^x$ tăng vọt chóng mặt, trong khi hàm số logarit $y = \log_2 x$ lại tăng chậm rãi — nhưng khi đặt chung lên một hệ trục toạ độ, hai đường cong đó **đối xứng gương hoàn hảo** qua đường thẳng $y = x$! Đó là vì chúng là hai **hàm số ngược** của nhau.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- nắm vững tập xác định, tập giá trị và chiều biến thiên của $y = a^x$ và $y = \log_a x$ theo cơ số $a > 1$ hay $0 < a < 1$;
- nhận diện đồ thị hàm số mũ (luôn qua $(0; 1)$, nằm trên $Ox$) và đồ thị hàm số logarit (luôn qua $(1; 0)$, nằm bên phải $Oy$);
- giải các bài toán thực tế dùng thang logarit (độ pH dung dịch, độ lớn động đất Richter, mức cường độ âm decibel).

</div>

## Bảng so sánh hàm số mũ và hàm số logarit ($0 < a \neq 1$)

| Tính chất | Hàm số mũ $y = a^x$ | Hàm số logarit $y = \log_a x$ |
|---|---|---|
| **Tập xác định** | $\mathbb{R}$ | $(0; +\infty)$ |
| **Tập giá trị** | $(0; +\infty)$ | $\mathbb{R}$ |
| **Điểm cố định** | $(0; 1)$ | $(1; 0)$ |
| **Tiệm cận** | Trục hoành $Ox$ (tiệm cận ngang) | Trục tung $Oy$ (tiệm cận đứng) |
| **Chiều biến thiên** | Đồng biến khi $a > 1$; nghịch biến khi $0 < a < 1$ | Đồng biến khi $a > 1$; nghịch biến khi $0 < a < 1$ |

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Độ pH trong Hoá học).** Độ pH của một dung dịch tính theo công thức $\text{pH} = -\log[\text{H}^+]$, với $[\text{H}^+]$ là nồng độ ion hydro ($\text{mol/lít}$). Nước tinh khiết có $[\text{H}^+] = 10^{-7}$ nên $\text{pH} = -\log(10^{-7}) = 7$. Nếu nồng độ $[\text{H}^+]$ tăng gấp $100$ lần lên $10^{-5}$ thì $\text{pH} = 5$ (môi trường axit hơn).
</div>

## Minh hoạ: Phản chiếu đối xứng qua đường $y = x$

Hãy kéo thanh trượt cơ số $a$ để quan sát $y = a^x$ (xanh) và $y = \log_a x$ (đỏ) luôn đối xứng qua đường thẳng $y = x$, và cùng đồng biến khi $a > 1$ hay cùng nghịch biến khi $a < 1$:

{% include interactive-frame.html path="interactives/chapter46/exp-log-mirror.html" title="Minh hoạ: Hàm số mũ và hàm số logarit" description="Thay đổi cơ số a để quan sát tính đối xứng qua y = x và chiều biến thiên." height="330px" %}

## Bài tập

**Bài tập 1 (Nhận biết).** Tìm tập xác định của hàm số $y = \log_3(2x - 4)$.

<details>
<summary>Đáp án</summary>

Điều kiện $2x - 4 > 0 \iff x > 2$. Tập xác định $D = (2; +\infty)$.

</details>

**Bài tập 2 (Thông hiểu).** So sánh hai số: a) $0{,}7^{3}$ và $0{,}7^{5}$; $\quad$ b) $\log_{0{,}5} 3$ và $\log_{0{,}5} 4$.

<details>
<summary>Đáp án</summary>

a) Cơ số $0 < 0{,}7 < 1$ (nghịch biến) và $3 < 5 \implies 0{,}7^3 > 0{,}7^5$.
b) Cơ số $0 < 0{,}5 < 1$ (nghịch biến) và $3 < 4 \implies \log_{0{,}5} 3 > \log_{0{,}5} 4$.

</details>

**Bài tập 3 (Vận dụng).** Theo thang Richter, biên độ rung chấn của trận động đất mạnh $7$ độ lớn gấp bao nhiêu lần trận động đất mạnh $5$ độ (biết $M = \log A - \log A_0$)?

<details>
<summary>Đáp án</summary>

$M_1 - M_2 = \log\dfrac{A_1}{A_2} \implies 7 - 5 = 2 = \log\dfrac{A_1}{A_2} \implies \dfrac{A_1}{A_2} = 10^2 = 100$ lần!

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Cơ số **$a > 1$** $\implies$ đồng biến (cùng chiều).
- Cơ số **$0 < a < 1$** $\implies$ nghịch biến (đổi chiều).
</div>
