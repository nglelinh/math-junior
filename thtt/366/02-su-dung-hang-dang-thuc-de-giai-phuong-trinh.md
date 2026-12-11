---
layout: thtt_article
title: "Sử dụng hằng đẳng thức (A ± B)² = A² ± 2AB + B² để giải phương trình"
slug: "02-su-dung-hang-dang-thuc-de-giai-phuong-trinh"
section: "Dành cho Trung học cơ sở"
author: "Vũ Văn Dũng (GV THCS Nam Sơn, Nam Trực, Nam Định)"
issue: 366
month: "12"
year: 2007
magazine_pages: "2–3"
pages: "2–3"
lang: vi
permalink: /thtt/366/02-su-dung-hang-dang-thuc-de-giai-phuong-trinh/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/366/photos/banner-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho Trung học cơ sở">
</figure>

Trong chương trình toán THCS, giải phương trình là dạng toán cơ bản và khó, thường gặp trong các kì thi học sinh giỏi và thi vào lớp 10. Có rất nhiều phương pháp giải phương trình như dùng ẩn phụ, đưa về phương trình tích, dùng bất đẳng thức, quy về phương trình bậc hai... trong đó có khá nhiều phương trình nếu biết sử dụng các hằng đẳng thức

$$(A \pm B)^2 = A^2 \pm 2AB + B^2$$

thì việc giải phương trình sẽ trở nên đơn giản, ngắn gọn và rất hiệu quả. Bài viết này giới thiệu một số dạng cơ bản của những phương trình thuộc loại này.

## DẠNG 1. PT quy về dạng $(A \pm B)^2 = 0 \Leftrightarrow A \pm B = 0$

### Thí dụ 1

*Giải phương trình*

$$x^2(x^4 - 1)(x^2 + 2) + 1 = 0 \qquad (1)$$

**Lời giải.**

$$\begin{aligned}
\text{PT (1)} &\Leftrightarrow x^2(x^2 + 1)(x^2 - 1)(x^2 + 2) + 1 = 0 \\
&\Leftrightarrow (x^4 + x^2)(x^4 + x^2 - 2) + 1 = 0 \\
&\Leftrightarrow (x^4 + x^2)^2 - 2(x^4 + x^2) + 1 = 0 \\
&\Leftrightarrow (x^4 + x^2 - 1)^2 = 0 \\
&\Leftrightarrow x^4 + x^2 - 1 = 0.
\end{aligned}$$

Giải phương trình trùng phương trên ta được tập nghiệm của PT (1) là $\left\{-\sqrt{\dfrac{\sqrt{5} - 1}{2}};\, \sqrt{\dfrac{\sqrt{5} - 1}{2}}\right\}$. $\square$

### Thí dụ 2

*Giải phương trình*

$$20\left(\frac{x - 2}{x + 1}\right)^2 + 5\left(\frac{x + 2}{x - 1}\right)^2 - 20\frac{x^2 - 4}{x^2 - 1} = 0 \qquad (2)$$

**Lời giải.** Điều kiện: $x \ne \pm 1$. Đặt $\dfrac{x - 2}{x + 1} = y$, $\dfrac{x + 2}{x - 1} = z$. PT (2) có dạng

$$20y^2 + 5z^2 - 20yz = 0 \Leftrightarrow 5(2y - z)^2 = 0 \Leftrightarrow 2y = z.$$

Dẫn đến

$$\begin{aligned}
2 \cdot \frac{x - 2}{x + 1} = \frac{x + 2}{x - 1} &\Leftrightarrow 2(x - 2)(x - 1) = (x + 2)(x + 1) \\
&\Leftrightarrow 2x^2 - 6x + 4 = x^2 + 3x + 2 \\
&\Leftrightarrow x^2 - 9x + 2 = 0 \\
&\Leftrightarrow x = \frac{9 + \sqrt{73}}{2} \quad \text{và} \quad x = \frac{9 - \sqrt{73}}{2} \quad (\text{thỏa mãn điều kiện}).
\end{aligned}$$

Vậy tập nghiệm của PT (2) là $\left\{\dfrac{9 + \sqrt{73}}{2};\, \dfrac{9 - \sqrt{73}}{2}\right\}$. $\square$

### Thí dụ 3

*Giải phương trình*

$$x^2 + 2 = 2\sqrt{x^3 + 1} \qquad (3)$$

**Lời giải.** Điều kiện: $x \ge -1$. Thêm và bớt $x$ ở vế trái (3) để xuất hiện hằng đẳng thức:

$$\begin{aligned}
&\Leftrightarrow x + 1 + x^2 - x + 1 - 2\sqrt{(x + 1)(x^2 - x + 1)} = 0 \\
&\Leftrightarrow \left(\sqrt{x + 1} - \sqrt{x^2 - x + 1}\right)^2 = 0 \\
&\Leftrightarrow \sqrt{x + 1} = \sqrt{x^2 - x + 1} \\
&\Leftrightarrow x + 1 = x^2 - x + 1 \\
&\Leftrightarrow x^2 - 2x = 0 \Leftrightarrow x = 0 \text{ và } x = 2 \quad (\text{thỏa mãn điều kiện}).
\end{aligned}$$

Vậy tập nghiệm của PT (3) là $\{0; 2\}$. $\square$

## DẠNG 2. PT quy về dạng $(A \pm B)^2 = (C \pm D)^2 \Leftrightarrow \left[\begin{array}{l} A \pm B = C \pm D \\ A \pm B = -(C \pm D) \end{array}\right.$

### Thí dụ 4

*Giải phương trình*

$$x^4 = 24x + 32 \qquad (4)$$

**Lời giải.** Thêm $4x^2 + 4$ vào hai vế của phương trình (4) ta được

$$\begin{aligned}
x^4 + 4x^2 + 4 &= 4x^2 + 24x + 36 \\
\Leftrightarrow (x^2 + 2)^2 &= (2x + 6)^2 \\
\Leftrightarrow \left[\begin{array}{l} x^2 + 2 = 2x + 6 \\ x^2 + 2 = -2x - 6 \end{array}\right. &\Leftrightarrow \left[\begin{array}{ll} x^2 - 2x - 4 = 0 & \text{(i)} \\ x^2 + 2x + 8 = 0 & \text{(ii)} \end{array}\right.
\end{aligned}$$

PT (i) có hai nghiệm $x = 1 \pm \sqrt{5}$; PT (ii) vô nghiệm. Vậy tập nghiệm của PT (4) là $\{1 + \sqrt{5};\, 1 - \sqrt{5}\}$. $\square$

## DẠNG 3. PT quy về dạng $(A \pm B)^2 + (C \pm D)^2 + (E \pm F)^2 = 0 \Leftrightarrow \begin{cases} A \pm B = 0 \\ C \pm D = 0 \\ E \pm F = 0 \end{cases}$

### Thí dụ 5

*Giải phương trình*

$$x + y + z + 4 = 2\sqrt{x - 2} + 4\sqrt{y - 3} + 6\sqrt{z - 5} \qquad (5)$$

**Lời giải.** Điều kiện $x \ge 2$, $y \ge 3$, $z \ge 5$.

$$\begin{aligned}
\text{PT (5)} &\Leftrightarrow x - 2 - 2\sqrt{x - 2} + 1 + y - 3 - 4\sqrt{y - 3} + 4 + z - 5 - 6\sqrt{z - 5} + 9 = 0 \\
&\Leftrightarrow (\sqrt{x - 2} - 1)^2 + (\sqrt{y - 3} - 2)^2 + (\sqrt{z - 5} - 3)^2 = 0.
\end{aligned}$$

Vế trái của PT là tổng của ba biểu thức không âm nên sẽ bằng $0$ khi và chỉ khi

$$\begin{cases} \sqrt{x - 2} = 1 \\ \sqrt{y - 3} = 2 \\ \sqrt{z - 5} = 3 \end{cases} \Leftrightarrow \begin{cases} x - 2 = 1 \\ y - 3 = 4 \\ z - 5 = 9 \end{cases} \Leftrightarrow \begin{cases} x = 3 \\ y = 7 \\ z = 14 \end{cases} \quad (\text{thỏa mãn điều kiện}).$$

Vậy nghiệm của phương trình là $(x; y; z) = (3; 7; 14)$. $\square$

## DẠNG 4. PT nghiệm nguyên quy về dạng $(A \pm B)^2 \le p$ với $A, B$ nguyên và $p$ nguyên dương

### Thí dụ 6

*Tìm nghiệm nguyên của PT*

$$2x^2 + 2y^2 - 2xy + x + y - 10 = 0 \qquad (6)$$

**Lời giải.** Đặt $S_1 = x + y$, $S_2 = xy$ thì PT (6) có dạng

$$2S_1^2 - 6S_2 + S_1 - 10 = 0 \Leftrightarrow S_2 = \frac{1}{6}(2S_1^2 + S_1 - 10).$$

Do $S_2 \in \mathbb{Z}$ nên $S_1 \;\vdots\; 2$. Mặt khác $(x - y)^2 \ge 0 \Leftrightarrow (x + y)^2 - 4xy \ge 0 \Leftrightarrow S_2 \le \dfrac{S_1^2}{4}$. Do đó

$$\frac{1}{6}(2S_1^2 + S_1 - 10) \le \frac{S_1^2}{4} \Leftrightarrow S_1^2 + 2S_1 - 20 \le 0 \Leftrightarrow (S_1 + 1)^2 \le 21.$$

Vì $S_1$ là số nguyên chẵn nên $(S_1 + 1)^2 \in \{1; 9\}$. Do đó $S_1 \in \{-4; -2; 0; 2\}$. Muốn cho $S_2 = \dfrac{1}{6}(2S_1^2 + S_1 - 10)$ là số nguyên ta chỉ chọn được

$$\begin{cases} S_1 = -4 \\ S_2 = 3 \end{cases} \quad \text{hoặc} \quad \begin{cases} S_1 = 2 \\ S_2 = 0. \end{cases}$$

Do đó $\begin{cases} x + y = -4 \\ xy = 3 \end{cases}$ hoặc $\begin{cases} x + y = 2 \\ xy = 0. \end{cases}$

Giải hai hệ này ta tìm được các nghiệm nguyên $(x; y)$ của PT (6) là $(-1; -3)$, $(-3; -1)$, $(0; 2)$, $(2; 0)$. $\square$

*Nhận xét.* Việc sử dụng hằng đẳng thức $(A \pm B)^2 = A^2 \pm 2AB + B^2$ để giải phương trình mang lại một lời giải ngắn gọn, hiệu quả. Tuy nhiên cần linh hoạt sáng tạo để tìm cách giải hợp lí cho từng trường hợp cụ thể.

## Bài tập tự luyện

Cuối cùng các bạn hãy vận dụng phương pháp nêu trên để giải một số bài toán sau đây:

- **Bài 1.** Giải các phương trình:
  a) $x^4 + \sqrt{x^2 + 1995} = 1995$;
  b) $4(x + 5)(x + 6)(x + 10)(x + 12) + x^2 = 0$;
  c) $x + \sqrt{x + \dfrac{1}{2} + \sqrt{x + \dfrac{1}{4}}} = 2$.
- **Bài 2.** Tìm nghiệm nguyên của phương trình $x^6 + 3x^3 + 1 = y^4$.
- **Bài 3.** Giải hệ phương trình
  $$\begin{cases} x^2 + y^2 + z^2 = xy + yz + zx \\ x^{2007} + y^{2007} + z^{2007} = 3^{2008}. \end{cases}$$
