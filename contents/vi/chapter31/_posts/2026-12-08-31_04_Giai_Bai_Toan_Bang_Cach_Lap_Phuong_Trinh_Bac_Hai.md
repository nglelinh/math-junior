---
layout: post
title: "Giải bài toán bằng cách lập phương trình bậc hai"
chapter: '31'
order: 4
lang: vi
categories:
- chapter31
lesson_type: required
excerpt: "Áp dụng phương trình bậc hai giải các bài toán thực tế về diện tích, chuyển động, năng suất và làm chung công việc."
---

Một mảnh vườn hình chữ nhật có diện tích $180\text{ m}^2$ và chiều dài hơn chiều rộng $3\text{ m}$. Khi lập phương trình tính chiều rộng $x$, ta thu được $x(x + 3) = 180 \iff x^2 + 3x - 180 = 0$. Không chỉ bài toán diện tích, rất nhiều bài toán chuyển động hay năng suất trong đề thi vào lớp 10 cũng dẫn thẳng về phương trình bậc hai!

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- thiết lập phương trình bậc hai từ các bài toán thực tế (hình học, chuyển động, năng suất);
- giải phương trình bậc hai và kiểm tra cẩn thận **điều kiện của ẩn** (thường loại nghiệm âm!).

</div>

## Ví dụ mẫu

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Bài toán năng suất).** Một đội xe dự định chở $120$ tấn hàng. Đến ngày khởi hành có $2$ xe bị hỏng nên mỗi xe còn lại phải chở thêm $3$ tấn hàng so với dự định. Hỏi ban đầu đội có bao nhiêu xe (biết mỗi xe chở khối lượng bằng nhau)?

- Gọi số xe ban đầu của đội là $x$ (xe, điều kiện $x \in \mathbb{N}^*, x > 2$).
- Theo dự định, mỗi xe chở $\dfrac{120}{x}$ tấn; thực tế còn $x - 2$ xe nên mỗi xe chở $\dfrac{120}{x - 2}$ tấn.
- Ta có phương trình:
  $$\dfrac{120}{x - 2} - \dfrac{120}{x} = 3.$$
- Chia cả hai vế cho $3$ rồi quy đồng khử mẫu $x(x - 2)$:
  $$40x - 40(x - 2) = x(x - 2) \iff 80 = x^2 - 2x \iff x^2 - 2x - 80 = 0.$$
- Giải phương trình bậc hai ($\Delta' = 1 + 80 = 81$): $x_1 = 10$ (nhận), $x_2 = -8$ (loại vì $x > 2$).
- Vậy ban đầu đội có **$10$ xe**.
</div>

## Bài tập

**Bài tập 1 (Nhận biết).** Tích của hai số tự nhiên liên tiếp bằng $132$. Tìm hai số đó.

<details>
<summary>Đáp án</summary>

Gọi số nhỏ là $x$ ($x \in \mathbb{N}$). Ta có $x(x + 1) = 132 \iff x^2 + x - 132 = 0$.
$\Delta = 1 + 528 = 529 = 23^2 \implies x = 11$ (nhận) hoặc $x = -12$ (loại). Hai số cần tìm là $11$ và $12$.

</details>

**Bài tập 2 (Thông hiểu).** Một tam giác vuông có cạnh huyền bằng $13\text{ cm}$ và hai cạnh góc vuông hơn kém nhau $7\text{ cm}$. Tính độ dài hai cạnh góc vuông.

<details>
<summary>Đáp án</summary>

Gọi cạnh góc vuông nhỏ là $x$ ($\text{cm}, x > 0$), cạnh kia là $x + 7$.
Theo định lí Pythagore: $x^2 + (x + 7)^2 = 13^2 \iff 2x^2 + 14x + 49 = 169 \iff x^2 + 7x - 60 = 0$.
Giải ra $x = 5$ (nhận) hoặc $x = -12$ (loại). Vậy hai cạnh góc vuông dài $5\text{ cm}$ và $12\text{ cm}$.

</details>

**Bài tập 3 (Vận dụng).** Hai vòi nước cùng chảy vào một bể thì sau $4{,}8$ giờ ($4$ giờ $48$ phút) đầy bể. Nếu chảy riêng thì vòi thứ nhất chảy nhanh hơn vòi thứ hai $4$ giờ. Hỏi mỗi vòi chảy riêng bao lâu thì đầy bể?

<details>
<summary>Đáp án</summary>

Gọi thời gian vòi 1 chảy riêng đầy bể là $x$ (giờ, $x > 4{,}8$), vòi 2 là $x + 4$ (giờ).
Phương trình: $\dfrac{1}{x} + \dfrac{1}{x + 4} = \dfrac{1}{4{,}8} = \dfrac{5}{24}$.
Quy đồng khử mẫu: $24(2x + 4) = 5x(x + 4) \iff 5x^2 - 28x - 96 = 0$.
$\Delta' = 14^2 - 5(-96) = 196 + 480 = 676 = 26^2 \implies x = \dfrac{14 + 26}{5} = 8$ (nhận) hoặc $x = -\dfrac{12}{5}$ (loại).
Vậy vòi 1 chảy riêng hết $8$ giờ, vòi 2 chảy riêng hết $12$ giờ.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Sau khi giải phương trình bậc hai tìm được $x_1, x_2$, **luôn kiểm tra lại điều kiện** ($x > 0$, $x \in \mathbb{N}^*$,...) để loại nghiệm âm hoặc không hợp lí.
</div>
