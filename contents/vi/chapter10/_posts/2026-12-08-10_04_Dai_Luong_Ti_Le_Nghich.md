---
layout: post
title: "Đại lượng tỉ lệ nghịch"
chapter: '10'
order: 4
lang: vi
categories:
- chapter10
lesson_type: required
excerpt: "Định nghĩa đại lượng tỉ lệ nghịch y = a/x, tính chất bảo toàn tích xy = a và bài toán năng suất, chuyển động."
---

Một đội thợ gồm $4$ người làm xong công việc trong $6$ ngày. Nếu tăng lên $8$ người (gấp đôi số người, năng suất như nhau) thì thời gian làm việc chỉ còn $3$ ngày (giảm một nửa). Đại lượng này tăng gấp bao nhiêu lần thì đại lượng kia giảm đi bấy nhiêu lần — đó là **tỉ lệ nghịch**.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- nhận biết hai đại lượng tỉ lệ nghịch qua công thức $y = \dfrac{a}{x}$ hay $x \cdot y = a$ ($a \neq 0$);
- áp dụng tính chất $x_1 y_1 = x_2 y_2$ và $\dfrac{x_1}{x_2} = \dfrac{y_2}{y_1}$ (nghịch đảo tỉ số);
- giải các bài toán thực tế về số công nhân và thời gian, vận tốc và thời gian trên cùng quãng đường.

</div>

## Định nghĩa và tính chất

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Đại lượng tỉ lệ nghịch).** Nếu đại lượng $y$ liên hệ với đại lượng $x$ theo công thức $y = \dfrac{a}{x}$ hay $x \cdot y = a$ ($a$ là hằng số khác $0$) thì ta nói **$y$ tỉ lệ nghịch với $x$ theo hệ số tỉ lệ $a$**.
Khi đó $x$ cũng tỉ lệ nghịch với $y$ theo cùng hệ số $a$.
</div>

<div class="textbook-theorem" markdown="1">
**Tính chất 1.** Nếu $x$ và $y$ tỉ lệ nghịch với nhau thì:
1. **Tích hai giá trị tương ứng luôn không đổi:** $x_1 y_1 = x_2 y_2 = x_3 y_3 = \ldots = a$.
2. **Tỉ số hai giá trị của đại lượng này bằng nghịch đảo tỉ số hai giá trị tương ứng của đại lượng kia:** $\dfrac{x_1}{x_2} = \dfrac{y_2}{y_1}$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Một ô tô chạy từ A đến B với vận tốc $50\text{ km/h}$ hết $4{,}2$ giờ. Hỏi nếu chạy với vận tốc $70\text{ km/h}$ thì hết bao nhiêu giờ?

Trên cùng quãng đường AB, vận tốc $v$ và thời gian $t$ tỉ lệ nghịch với nhau ($v \cdot t = S_{\text{AB}}$).
Ta có: $50 \cdot 4{,}2 = 70 \cdot t \implies t = \dfrac{210}{70} = 3$ giờ.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Chia theo tỉ lệ nghịch).** Chia số $130$ thành ba phần tỉ lệ nghịch với $2; 3; 4$.

Gọi ba phần là $x, y, z$. Vì tỉ lệ nghịch với $2; 3; 4$ nên $2x = 3y = 4z$.
Chia cả dãy cho $\operatorname{BCNN}(2, 3, 4) = 12$:

$$\dfrac{x}{6} = \dfrac{y}{4} = \dfrac{z}{3} = \dfrac{x + y + z}{6 + 4 + 3} = \dfrac{130}{13} = 10.$$

Vậy $x = 60$, $y = 40$, $z = 30$.
</div>

## Bài tập

**Bài tập 1 (Nhận biết).** Cho $x$ và $y$ tỉ lệ nghịch, khi $x = 6$ thì $y = -4$. Tìm hệ số tỉ lệ $a$ và tính $y$ khi $x = -3$.

<details>
<summary>Đáp án</summary>

$a = x \cdot y = 6 \cdot (-4) = -24$. Khi $x = -3$ thì $y = \dfrac{-24}{-3} = 8$.

</details>

**Bài tập 2 (Thông hiểu).** $12$ máy cày cày xong một cánh đồng hết $5$ ngày. Hỏi muốn cày xong cánh đồng đó trong $3$ ngày thì cần thêm bao nhiêu máy cày nữa (năng suất các máy như nhau)?

<details>
<summary>Đáp án</summary>

Số máy cày và số ngày tỉ lệ nghịch với nhau. Tổng số máy cần thiết cho $3$ ngày là: $n = \dfrac{12 \cdot 5}{3} = 20$ máy.
Số máy cần thêm là: $20 - 12 = 8$ máy cày.

</details>

**Bài tập 3 (Vận dụng).** Hai bánh răng ăn khớp nhau: bánh lớn có $60$ răng, bánh nhỏ có $24$ răng. Khi bánh lớn quay được $10$ vòng thì bánh nhỏ quay được bao nhiêu vòng?

<details>
<summary>Đáp án</summary>

Trong cùng thời gian, số răng ăn khớp là như nhau nên số vòng quay tỉ lệ nghịch với số răng:
$60 \cdot 10 = 24 \cdot n \implies n = \dfrac{600}{24} = 25$ vòng.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Tỉ lệ thuận:** $\dfrac{y}{x} = k$ (thương không đổi).
- **Tỉ lệ nghịch:** $x \cdot y = a$ (tích không đổi).
- Chia một số tỉ lệ nghịch với $m, n, p$ nghĩa là chia tỉ lệ thuận với $\dfrac{1}{m}, \dfrac{1}{n}, \dfrac{1}{p}$.
</div>
