---
layout: thtt_article
title: "Phân tích một số đa thức bậc bốn thành nhân tử"
slug: "02-phan-tich-mot-so-da-thuc-bac-bon-thanh-nhan-tu"
section: "Dành cho Trung học cơ sở"
author: "Nguyễn Phước (GV THCS Kim Long, Huế)"
issue: 315
month: "09"
year: 2003
magazine_pages: "tr. 1–2"
pages: "tr. 1–2"
lang: vi
permalink: /thtt/315/02-phan-tich-mot-so-da-thuc-bac-bon-thanh-nhan-tu/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/315/photos/banner-thcs.webp' | relative_url }}" alt="Tiêu mục Dành cho các bạn Trung học cơ sở">
</figure>

Để phân tích đa thức thành nhân tử, cách thông thường là khéo léo phân tích đa thức đó thành các hạng tử có nhân tử chung. Việc tìm nhân tử chung không dễ dàng đối với đa thức bậc bốn. Bài này trình bày phương pháp phân tích một số dạng đa thức bậc bốn thành nhân tử nhờ cách đặt biến phụ một hoặc nhiều lần khiến cho quá trình phân tích tìm nhân tử dễ dàng hơn. Chú ý rằng phương pháp này có thể thực hiện ở lớp 7, lớp 8 khi chưa biết cách giải phương trình bậc hai.

Ta cần biết hằng đẳng thức (HĐT) cơ sở sau:

Xét đa thức $Q(y) = ay^2 + by + c$. Nếu có các số $m, n$ sao cho
$$m \cdot n = ac \quad \text{và} \quad m + n = b$$
thì $ay^2 + by + c = ay^2 + (m+n)y + mn/a$, hay
$$ay^2 + by + c = a\left(y + \frac{m}{a}\right)\left(y + \frac{n}{a}\right) \qquad (*)$$

Nói riêng khi $a = 1$ thì
$$y^2 + by + c = (y + m)(y + n).$$

Trong trường hợp $a, b, c$ nguyên thì trước hết phân tích số nguyên $ac$ thành tích hai số nguyên $m \cdot n$ sao cho $|m| < b$, $|n| < b$ sau đó chọn $m, n$ thỏa mãn $m + n = b$.

Dưới đây ta xét một số dạng đa thức bậc 4 có thể phân tích thành nhân tử nhờ cách đặt biến phụ và sử dụng hằng đẳng thức trên.

## 1. Đa thức dạng $P(x) = ax^4 + bx^2 + c$

**Cách giải.** Đặt biến phụ $y = x^2$ và áp dụng HĐT $(*)$.

**Ví dụ 1.** *Phân tích $P(x) = 6x^4 + 19x^2 + 15$ thành nhân tử.*

*Lời giải.* Đặt $y = x^2$ có $Q(y) = 6y^2 + 19y + 15$.

Tìm $m, n$ sao cho $m \cdot n = 90$ và $m + n = 19$ với $m < 19, n < 19$. Vì $90 = 6 \cdot 15 = 9 \cdot 10$ nên chọn $m = 9$, $n = 10$ ta có
$$6y^2 + 19y + 15 = 6y^2 + 9y + 10y + 15 = 3y(2y + 3) + 5(2y + 3) = (2y + 3)(3y + 5).$$
Từ đó $P(x) = 6x^4 + 19x^2 + 15 = (2x^2 + 3)(3x^2 + 5)$.

**Ví dụ 2.** *Phân tích $P(x) = 6x^4 + x^2 - 15$ thành nhân tử.*

*Lời giải.* Đặt $y = x^2$ có $Q(y) = 6y^2 + y - 15$. Tìm $m, n$ sao cho $m \cdot n = -90$ và $m + n = 1$. Chọn được $m = 10$, $n = -9$. Từ đó
$$Q(y) = 6y^2 + y - 15 = 6y^2 + 10y - 9y - 15 = 2y(3y + 5) - 3(3y + 5) = (3y + 5)(2y - 3).$$
Từ đó $P(x) = (3x^2 + 5)(2x^2 - 3)$.

## 2. Đa thức dạng $P(x) = (x+a)(x+b)(x+c)(x+d) + e$ với $a+b = c+d$

**Cách giải.** Đặt biến phụ $y = (x+a)(x+b)$ và áp dụng HĐT $(*)$. Có thể đặt $y = (x+c)(x+d)$ hoặc $y = x^2 + (a+b)x$.

**Ví dụ 3.** *Phân tích đa thức $P(x) = (x+1)(x+2)(x+3)(x+4) - 15$ thành nhân tử.*

*Lời giải.* Với $a = 1, b = 4, c = 2, d = 3$ thì $a + b = 5 = c + d$. Biến đổi
$$P(x) = (x+1)(x+4)(x+2)(x+3) - 15 = (x^2 + 5x + 4)(x^2 + 5x + 6) - 15.$$
Đặt $y = (x+1)(x+4) = x^2 + 5x + 4$ thì $P(x)$ trở thành $Q(y) = y(y+2) - 15 = y^2 + 2y - 15$.

Áp dụng HĐT $(*)$ với $m = 5$, $n = -3$ có $Q(y) = (y+5)(y-3)$. Từ đó $P(x) = (x^2 + 5x + 9)(x^2 + 5x + 1)$.

Tổng quát nếu đa thức dạng $P(x) = (a_1 x + a_2)(b_1 x + b_2)(c_1 x + c_2)(d_1 x + d_2) + e$ thỏa mãn $a_1 b_1 = c_1 d_1$ và $a_1 b_2 + a_2 b_1 = c_1 d_2 + c_2 d_1$ thì đặt $y = (a_1 x + a_2)(b_1 x + b_2)$ rồi biến đổi như trên. Xét $P(x) / (a_1 b_1 c_1 d_1)$ thì trở về dạng trên.

## 3. Đa thức dạng $P(x) = (a_1 x + a_2)(b_1 x + b_2)(c_1 x + c_2)(d_1 x + d_2) + ex^2$ với $a_1 b_1 = c_1 d_1$ và $a_2 b_2 = c_2 d_2$

**Cách giải.** Đặt biến phụ $y = (a_1 x + a_2)(b_1 x + b_2)$ và áp dụng HĐT $(*)$. Có thể đặt $y = (c_1 x + c_2)(d_1 x + d_2)$.

**Ví dụ 4.** *Phân tích $P(x) = (3x+2)(3x-5)(x-1)(9x+10) + 24x^2$ thành nhân tử.*

*Lời giải.* Dễ thấy $a_1 b_1 = 3 \cdot 3 = 1 \cdot 9 = c_1 d_1$ và $a_2 b_2 = 2 \cdot (-5) = (-1) \cdot 10 = c_2 d_2$.
$$P(x) = (9x^2 - 9x - 10)(9x^2 + x - 10) + 24x^2.$$
Đặt $y = (3x+2)(3x-5) = 9x^2 - 9x - 10$ thì $P(x)$ trở thành $Q(y) = y(y + 10x) + 24x^2 = y^2 + 10xy + 24x^2$. Từ $m \cdot n = 24x^2$ và $m + n = 10x$ ta chọn được $m = 6x$ và $n = 4x$. Áp dụng HĐT $(*)$ được
$$Q(y) = (y + 6x)(y + 4x),$$
suy ra $P(x) = (9x^2 - 3x - 10)(9x^2 - 5x - 10)$.

## 4. Đa thức dạng $P(x) = ax^4 + bx^3 + cx^2 + kbx + a$ với $k = 1$ hoặc $k = -1$

**Cách giải.** Đặt biến phụ $y = x^2 + k$ và biến đổi $P(x)$ về dạng chứa hạng tử $ay^2 + bxy$ rồi sử dụng HĐT $(*)$.

**Ví dụ 5.** *Phân tích $P(x) = 2x^4 + 3x^3 - 9x^2 - 3x + 2$ thành nhân tử.*

*Lời giải.* Đặt $y = x^2 - 1 \Rightarrow y^2 = x^4 - 2x^2 + 1$. Biến đổi
$$P(x) = 2(x^4 - 2x^2 + 1) + 3x^3 - 5x^2 - 3x = 2(x^2 - 1)^2 + 3x(x^2 - 1) - 5x^2.$$
Từ đó $Q(y) = 2y^2 + 3xy - 5x^2$.

Tìm $m, n$ sao cho $m \cdot n = -10x^2$ và $m + n = 3x$. Chọn $m = 5x$ và $n = -2x$ ta có
$$Q(y) = 2y^2 + (5x - 2x)y - 5x^2 = 2y^2 - 2xy + 5xy - 5x^2 = 2y(y - x) + 5x(y - x) = (y - x)(2y + 5x).$$
Từ đó $P(x) = (x^2 - 1 - x)(2x^2 - 2 + 5x)$.

## 5. Đa thức dạng $P(x) = x^4 + bx^3 + cx^2 + dx + e$ với $e = d^2 / b^2$

**Cách giải.** Đặt biến phụ $y = x^2 + \dfrac{d}{b}$ và biến đổi $P(x)$ về dạng chứa hạng tử $y^2 + bxy$ rồi sử dụng HĐT $(*)$.

**Ví dụ 6.** *Phân tích $P(x) = x^4 - x^3 - 10x^2 + 2x + 4$ thành nhân tử.*

*Lời giải.* Dễ thấy $b = -1, d = 2, e = 4$. Đặt $y = x^2 - 2 \Rightarrow y^2 = x^4 - 4x^2 + 4$. Biến đổi
$$P(x) = x^4 - 4x^2 + 4 - x^3 - 6x^2 + 2x = (x^2 - 2)^2 - x(x^2 - 2) - 6x^2.$$
Từ đó $Q(y) = y^2 - xy - 6x^2$.

Tìm $m, n$ sao cho $m \cdot n = -6x^2$ và $m + n = -x$. Chọn $m = 2x$ và $n = -3x$ ta có
$$Q(y) = y^2 + (2x - 3x)y - 6x^2 = y^2 + 2xy - 3xy - 6x^2 = y(y + 2x) - 3x(y + 2x) = (y + 2x)(y - 3x).$$
Từ đó $P(x) = (x^2 - 2 + 2x)(x^2 - 2 - 3x)$.

Nếu đa thức $P(x)$ có chứa $ax^4$ thì có thể xét đa thức $Q(x) = \dfrac{P(x)}{a}$ theo cách trên.

## 6. Đa thức dạng $P(x) = (x+a)^4 + (x+b)^4 + c$

**Cách giải.** Đặt biến phụ $y = x + \dfrac{a+b}{2}$ và biến đổi $P(x)$ về dạng $my^4 + ny^2 + p$.

**Ví dụ 7.** *Phân tích $P(x) = (x-3)^4 + (x-1)^4 - 16$ ra thừa số.*

*Lời giải.* Đặt $y = x - 2$. Lúc đó $P(x)$ trở thành
$$Q(y) = (y-1)^4 + (y+1)^4 - 16 = 2y^4 + 12y^2 - 14 = 2(y^4 + 6y^2 - 7) = 2(y^2 + 7)(y^2 - 1) = 2(y^2 + 7)(y - 1)(y + 1)$$
nhờ sử dụng HĐT $(*)$.

Suy ra $P(x) = 2(x^2 - 4x + 11)(x - 3)(x - 1)$.

## Bài tập

Mời các bạn sử dụng phương pháp trên để làm các bài tập dưới đây. Phân tích mỗi đa thức sau thành nhân tử:

1. $A(x) = (48x^2 + 8x - 1)(3x^2 + 5x + 2) - 4$
2. $B(x) = (12x - 1)(6x - 1)(4x - 1)(3x - 1) - 330$
3. $C(x) = 4(x^2 + 11x + 30)(x^2 + 22x + 120) - 3x^2$
4. $D(x) = (7 - x)^4 + (5 - x)^4 - 2$
5. $E(x) = x^4 - 9x^3 + 28x^2 - 36x + 16$
6. $F(x) = x^4 - 3x^3 - 6x^2 + 3x + 1$
