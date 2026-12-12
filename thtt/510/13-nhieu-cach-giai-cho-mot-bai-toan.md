---
layout: thtt_article
title: "Nhiều cách giải cho một bài toán (Bài toán 31 & Đố vui)"
issue: 510
volume: 56
month: "12"
year: 2019
section: "Nhiều cách giải cho một bài toán"
author: "Trần Ngọc Cường, Lê Mai, Nguyễn Quang Nam, Nguyễn Việt Hải"
pages: "43–45"
permalink: /thtt/510/nhieu-cach-giai-cho-mot-bai-toan/
lang: vi
---

<figure class="thtt-fig thtt-fig-banner">
  <img src="{{ '/public/thtt/510/photos/header-nhieu-cach-giai.webp' | relative_url }}" alt="Mục Nhiều cách giải cho một bài toán">
</figure>

## Bài toán 31

Giải phương trình:
$$\sqrt{3 + \sqrt{3 + x}} = x.$$

*Lời giải của Trần Ngọc Cường* (GV Trường THPT Mường Quạ, Con Cuông, Nghệ An)

**Điều kiện:** $x + 3 \ge 0$ và $x = \sqrt{3 + \sqrt{3 + x}} \ge \sqrt{3}$.

**Cách 1 (Bình phương hai vế đưa về phương trình bậc 4).**
$$\sqrt{3 + \sqrt{3 + x}} = x \iff \sqrt{3 + x} = x^2 - 3 \iff 3 + x = (x^2 - 3)^2 \iff x^4 - 6x^2 - x + 6 = 0.$$
Phân tích thành nhân tử:
$$(x - 1)(x + 2)(x^2 - x - 3) = 0.$$
Đối chiếu điều kiện $x \ge \sqrt{3}$, thu được nghiệm duy nhất $x = \frac{1 + \sqrt{13}}{2}$.

**Cách 2 (Đặt ẩn phụ đưa về hệ đối xứng loại II).** Đặt $y = \sqrt{3 + x} \ge 0$, ta có hệ:
$$\begin{cases} x = \sqrt{3 + y}, \\ y = \sqrt{3 + x}. \end{cases}$$
Trừ theo vế và trục căn thức:
$$x - y = \frac{y - x}{\sqrt{3 + y} + \sqrt{3 + x}} \iff (x - y)\left(1 + \frac{1}{\sqrt{3 + y} + \sqrt{3 + x}}\right) = 0 \iff x = y.$$
Từ đó $x = \sqrt{3 + x} \Rightarrow x^2 - x - 3 = 0 \Rightarrow x = \frac{1 + \sqrt{13}}{2}$.

**Cách 3 (Bình phương hệ đối xứng).** Từ $y = \sqrt{3 + x} \ge 0$ và $x = \sqrt{3 + y} \ge 0$ suy ra:
$$\begin{cases} y^2 = 3 + x, \\ x^2 = 3 + y \end{cases} \implies x^2 - y^2 = y - x \iff (x - y)(x + y + 1) = 0 \iff x = y,$$
cho nghiệm $x = \frac{1 + \sqrt{13}}{2}$.

**Cách 4 (Nhân liên hợp sau một lần bình phương).**
$$\sqrt{3 + x} = x^2 - 3 \iff \sqrt{3 + x} - x = x^2 - x - 3 \iff (x^2 - x - 3)\left(1 + \frac{1}{\sqrt{3 + x} + x}\right) = 0 \iff x = \frac{1 + \sqrt{13}}{2}.$$

**Cách 5 (Sử dụng hằng đẳng thức).**
$$\sqrt{3 + x} = x^2 - 3 \iff \left(x - \sqrt{3 + x}\right)^2 + (2x + 1)(x^2 - x - 3) = 0 \iff (x^2 - x - 3)\left(\frac{x^2 - x - 3}{(x + \sqrt{3 + x})^2} + 2x + 1\right) = 0.$$
Vì biểu thức trong ngoặc thứ hai dương với mọi $x \ge \sqrt{3}$, suy ra $x^2 - x - 3 = 0 \Rightarrow x = \frac{1 + \sqrt{13}}{2}$.

**Cách 6 (Nhân liên hợp trực tiếp).**
$$\sqrt{3 + \sqrt{3 + x}} - \sqrt{3 + x} = x - \sqrt{3 + x} \iff (\sqrt{3 + x} - x)\left(\frac{1}{\sqrt{3 + \sqrt{3 + x}} + \sqrt{3 + x}} + 1\right) = 0 \iff \sqrt{3 + x} = x,$$
cho nghiệm $x = \frac{1 + \sqrt{13}}{2}$.

**Cách 7 (Tính đồng biến của hàm số).** Xét $f(x) = \sqrt{3 + x}$ đồng biến trên $[\sqrt{3}, +\infty)$, phương trình là $f(f(x)) = x$. Nếu $f(x) > x$ thì $x = f(f(x)) > f(x)$ (vô lí); tương tự loại $f(x) < x$. Do đó $f(x) = x \Rightarrow x = \frac{1 + \sqrt{13}}{2}$.

**Cách 8 (Phương pháp hằng số biến thiên).** Xem $3$ là ẩn $t$ trong phương trình $t^2 - (2x^2 + 1)t + x^4 - x = 0$. Biệt thức $\Delta = (2x^2 + 1)^2 - 4(x^4 - x) = (2x + 1)^2$, suy ra $t = x^2 + x + 1$ hoặc $t = x^2 - x$. Thay $t = 3$ ta được $x^2 + x - 2 = 0$ (loại) hoặc $x^2 - x - 3 = 0 \Rightarrow x = \frac{1 + \sqrt{13}}{2}$.

## Bài toán 33 (Đề mới)

*Nguyễn Quang Nam* (GV Trường THPT Quỳ Hợp 2, Quỳ Hợp, Nghệ An)

Cho hình chóp $S.ABCD$ có đáy $ABCD$ là hình thang vuông tại $A$ và $D$, $AB = 2a$, $AD = DC = a$, $SA \perp (ABCD)$ và $SA = a\sqrt{2}$. Tính côsin của góc giữa hai mặt phẳng $(SBC)$ và $(SCD)$.

## Đố vui: Ma phương $4 \times 4$ với số $2019$

*Nguyễn Việt Hải* (Hà Nội)

Cho hình vuông $ABCD$ gồm $16$ ô vuông như bảng dưới. Hãy điền tiếp vào mỗi ô trống một số có ba chữ số tạo từ tập chữ số $\{3, 4, 5, 6\}$ sao cho tất cả $16$ số trong bảng đôi một khác nhau và tổng các số trên mỗi hàng ngang, mỗi cột dọc cũng như hai đường chéo $AC, BD$ đều bằng $2019$.

| | | | |
| :---: | :---: | :---: | :---: |
| $346$ | | | |
| | $464$ | | |
| | | $545$ | |
| | | | $664$ |
