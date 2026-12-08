---
layout: post
title: "Tính chất của dãy tỉ số bằng nhau"
chapter: '10'
order: 2
lang: vi
categories:
- chapter10
lesson_type: required
excerpt: "Mở rộng tỉ lệ thức sang dãy tỉ số bằng nhau và cách giải bài toán chia một đại lượng theo tỉ lệ cho trước."
---

Một xưởng in chia $360$ quyển sách cho ba lớp theo tỉ lệ $3 : 4 : 5$. Làm sao tính nhanh số sách mỗi lớp? Bí quyết nằm ở một tính chất cực kì gọn của **dãy tỉ số bằng nhau**: cộng tử với tử, cộng mẫu với mẫu vẫn giữ nguyên giá trị tỉ số!

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- phát biểu và áp dụng tính chất dãy tỉ số bằng nhau cho hai hoặc ba tỉ số;
- đặt ẩn phụ $k$ hoặc áp dụng trực tiếp dãy tỉ số bằng nhau để giải bài toán tìm $x, y, z$;
- giải các bài toán thực tế về chia một số thành các phần tỉ lệ với các số cho trước.

</div>

## Tính chất dãy tỉ số bằng nhau

<div class="textbook-theorem" markdown="1">
**Tính chất 1 (Dãy tỉ số bằng nhau).** Từ tỉ lệ thức $\dfrac{a}{b} = \dfrac{c}{d}$, ta suy ra:

$$\dfrac{a}{b} = \dfrac{c}{d} = \dfrac{a + c}{b + d} = \dfrac{a - c}{b - d} \quad (\text{giả sử các mẫu đều khác } 0).$$

Mở rộng cho ba tỉ số bằng nhau $\dfrac{a}{b} = \dfrac{c}{d} = \dfrac{e}{f}$:

$$\dfrac{a}{b} = \dfrac{c}{d} = \dfrac{e}{f} = \dfrac{a + c + e}{b + d + f} = \dfrac{a - c + e}{b - d + f} = \ldots$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Tìm $x, y, z$ biết $\dfrac{x}{3} = \dfrac{y}{4} = \dfrac{z}{5}$ và $x + y + z = 360$.

Áp dụng tính chất dãy tỉ số bằng nhau:

$$\dfrac{x}{3} = \dfrac{y}{4} = \dfrac{z}{5} = \dfrac{x + y + z}{3 + 4 + 5} = \dfrac{360}{12} = 30.$$

Suy ra: $x = 3 \cdot 30 = 90$, $y = 4 \cdot 30 = 120$, $z = 5 \cdot 30 = 150$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Biến đổi hệ số trước khi cộng).** Tìm $x, y$ biết $\dfrac{x}{5} = \dfrac{y}{3}$ và $2x - y = 21$.

Ta nhân tử và mẫu của tỉ số thứ nhất với $2$ để xuất hiện $2x$:

$$\dfrac{2x}{10} = \dfrac{y}{3} = \dfrac{2x - y}{10 - 3} = \dfrac{21}{7} = 3.$$

Do đó $x = 5 \cdot 3 = 15$ và $y = 3 \cdot 3 = 9$.
</div>

## Bài tập

**Bài tập 1 (Nhận biết).** Tìm hai số $x, y$ biết $\dfrac{x}{2} = \dfrac{y}{5}$ và $x + y = 28$.

<details>
<summary>Đáp án</summary>

$\dfrac{x}{2} = \dfrac{y}{5} = \dfrac{x + y}{2 + 5} = \dfrac{28}{7} = 4 \implies x = 8,\; y = 20$.

</details>

**Bài tập 2 (Thông hiểu).** Chu vi của một tam giác là $45\text{ cm}$ và độ dài ba cạnh tỉ lệ với $2; 3; 4$. Tính độ dài mỗi cạnh.

<details>
<summary>Đáp án</summary>

Gọi ba cạnh là $a, b, c$ ($a, b, c > 0$). Ta có $\dfrac{a}{2} = \dfrac{b}{3} = \dfrac{c}{4} = \dfrac{a + b + c}{2 + 3 + 4} = \dfrac{45}{9} = 5$.
Vậy $a = 10\text{ cm}$, $b = 15\text{ cm}$, $c = 20\text{ cm}$.

</details>

**Bài tập 3 (Vận dụng).** Tìm $x, y, z$ biết $2x = 3y$, $4y = 5z$ và $x - z = 28$.

<details>
<summary>Đáp án</summary>

- Từ $2x = 3y \implies \dfrac{x}{3} = \dfrac{y}{2} \implies \dfrac{x}{15} = \dfrac{y}{10}$.
- Từ $4y = 5z \implies \dfrac{y}{5} = \dfrac{z}{4} \implies \dfrac{y}{10} = \dfrac{z}{8}$.
Suy ra $\dfrac{x}{15} = \dfrac{y}{10} = \dfrac{z}{8} = \dfrac{x - z}{15 - 8} = \dfrac{28}{7} = 4$.
Vậy $x = 60$, $y = 40$, $z = 32$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Cộng hoặc trừ tương ứng các tử và các mẫu của dãy tỉ số bằng nhau giữ nguyên giá trị tỉ số (khi mẫu mới khác $0$).
- Nếu đề cho $2x - 3y$, hãy nhân cả tử và mẫu để tạo ra $2x$ và $3y$ rồi mới áp dụng cộng trừ.
</div>
