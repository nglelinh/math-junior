---
layout: post
title: "Chuyên đề: Giới thiệu lí thuyết đồ thị và thuật toán đường đi"
chapter: '51'
order: 3
lang: vi
categories:
- chapter51
lesson_type: optional
excerpt: "Chuyên đề học tập Toán 11 (GDPT 2018): khái niệm đồ thị, bậc của đỉnh, đường đi Euler, đường đi Hamilton và ứng dụng."
---

Một mạng lưới giao thông, bản đồ đường bay hay sơ đồ kết bạn trên mạng xã hội đều có thể thu gọn thành các **đỉnh** nối với nhau bằng các **cạnh** — đó là đối tượng nghiên cứu của **Lí thuyết đồ thị** (một chuyên đề học tập rất thú vị của Toán 11 mới, nối thẳng sang Tin học và khoá Toán rời rạc!).

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài chuyên đề này, học sinh có thể:

- nhận biết **đồ thị vô hướng**, đỉnh, cạnh và **bậc của đỉnh** ($\deg(v)$);
- áp dụng định lí tổng bậc các đỉnh bằng $2$ lần số cạnh;
- nhận biết điều kiện tồn tại **đường đi / chu trình Euler** (đi qua mỗi cạnh đúng $1$ lần) và **đường đi Hamilton** (qua mỗi đỉnh đúng $1$ lần).

</div>

## Đồ thị, bậc của đỉnh và bài toán Euler

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Đồ thị và bậc của đỉnh).**
- Một **đồ thị** $G = (V, E)$ gồm tập các **đỉnh** $V$ và tập các **cạnh** $E$ nối hai đỉnh.
- **Bậc của đỉnh $v$** (kí hiệu $\deg(v)$) là số cạnh nối với đỉnh $v$.
</div>

<div class="textbook-theorem" markdown="1">
**Định lí 1 (Bắt tay & Chu trình Euler).**
1. Trong mọi đồ thị vô hướng, tổng bậc của tất cả các đỉnh luôn bằng **hai lần số cạnh** ($\sum \deg(v) = 2\lvert E \rvert$), nên **số đỉnh bậc lẻ luôn là số chẵn**.
2. **Định lí Euler:** Một đồ thị liên thông có:
   - **Chu trình Euler** (đi qua mọi cạnh đúng $1$ lần và quay về điểm xuất phát) $\iff$ mọi đỉnh đều có **bậc chẵn**.
   - **Đường đi Euler** (không cần quay về điểm đầu) $\iff$ có đúng **$0$ hoặc $2$ đỉnh bậc lẻ**.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Bài toán 7 cây cầu Königsberg kinh điển).** Thành phố Königsberg có $4$ vùng đất nối bởi $7$ cây cầu. Khi vẽ thành đồ thị $4$ đỉnh, bậc của $4$ đỉnh lần lượt là $3, 3, 3, 5$ — có tới **$4$ đỉnh bậc lẻ**! Theo định lí Euler, không thể nào đi dạo qua tất cả $7$ cây cầu mỗi cầu đúng $1$ lần được.
</div>

## Bài tập

**Bài tập 1 (Nhận biết).** Một đồ thị có $5$ đỉnh với bậc lần lượt là $2, 2, 3, 3, 4$. Đồ thị này có bao nhiêu cạnh và có đường đi Euler không (giả sử liên thông)?

<details>
<summary>Đáp án</summary>

Tổng bậc: $2 + 2 + 3 + 3 + 4 = 14 \implies$ số cạnh là $\dfrac{14}{2} = 7$ cạnh.
Vì đồ thị có đúng **$2$ đỉnh bậc lẻ** (hai đỉnh bậc $3$) nên **có đường đi Euler** (bắt đầu từ một đỉnh bậc $3$ và kết thúc ở đỉnh bậc $3$ kia).

</details>

**Bài tập 2 (Vận dụng).** Có thể vẽ một hình gồm $6$ đường nối sao cho tại mỗi đỉnh trong $5$ đỉnh của hình đều có đúng $3$ đường nối tới nó không?

<details>
<summary>Đáp án</summary>

**Không thể**, vì tổng bậc của $5$ đỉnh sẽ là $5 \cdot 3 = 15$ (là số lẻ!), trái với định lí tổng bậc luôn là số chẵn ($2\lvert E \rvert$).

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Tổng bậc = $2 \times$ số cạnh (luôn chẵn).
- Chu trình Euler $\iff 0$ đỉnh bậc lẻ; Đường đi Euler $\iff 0$ hoặc $2$ đỉnh bậc lẻ.
</div>
