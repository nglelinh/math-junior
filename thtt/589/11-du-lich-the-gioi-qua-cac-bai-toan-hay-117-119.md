---
layout: thtt_article
title: "Du lịch thế giới qua các bài toán hay – Giải bài toán 117 – Đề bài toán 119"
slug: "du-lich-the-gioi-qua-cac-bai-toan-hay-117-119"
section: "Du lịch thế giới qua các bài toán hay"
author: "Như Hoàng – Khánh Hữu"
issue: 589
month: 7
year: 2026
magazine_pages: "46"
pages: "46"
lang: vi
permalink: /thtt/589/du-lich-the-gioi-qua-cac-bai-toan-hay-117-119/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/589/photos/sec-dulich.webp' | relative_url }}" alt="Chuyên mục Du lịch thế giới qua các bài toán hay">
</figure>

## Giải bài toán 117

**BÀI TOÁN 117 (Vô địch Quốc gia Toán Hungary, 1997).** *Tìm tất cả các nghiệm nguyên của phương trình:*

$$x^3 + (x + 1)^3 + (x + 2)^3 + \dots + (x + 7)^3 = y^3.$$

**Lời giải.** Đặt

$$\begin{aligned}
P(x) &= x^3 + (x + 1)^3 + (x + 2)^3 + (x + 3)^3 + (x + 4)^3 + (x + 5)^3 + (x + 6)^3 + (x + 7)^3 \\
&= x^3 + (x^3 + 3x^2 + 3x + 1) + (x^3 + 6x^2 + 12x + 8) + (x^3 + 9x^2 + 27x + 27) \\
&\quad + (x^3 + 12x^2 + 48x + 64) + (x^3 + 15x^2 + 75x + 125) + (x^3 + 18x^2 + 108x + 216) \\
&\quad + (x^3 + 21x^2 + 147x + 343) \\
&= 8x^3 + 84x^2 + 420x + 784.
\end{aligned}$$

- **Nếu $x \ge 0$**, ta có:

$$(2x + 7)^3 = 8x^3 + 84x^2 + 294x + 343 < P(x) < 8x^3 + 120x^2 + 600x + 1000 = (2x + 10)^3,$$

do đó $2x + 7 < y < 2x + 10$. Suy ra $y = 2x + 8$ hoặc $y = 2x + 9$.

Tuy nhiên các phương trình:

$$P(x) - (2x + 8)^3 = -12x^2 + 36x + 272 = 0$$

$$P(x) - (2x + 9)^3 = -24x^2 - 66x + 55 = 0$$

không thể có bất cứ nghiệm nguyên nào. Vậy với $x \ge 0$ thì phương trình đã cho không có nghiệm nguyên.

- **Ta xét trường hợp $x < 0$.** Ta có:

$$P(-x - 7) = (-x - 7)^3 + (-x - 6)^3 + (-x - 5)^3 + \dots + (-x)^3 = -P(x)$$

nên nếu $(x; y)$ là một nghiệm của phương trình thì $(-x - 7; -y)$ (*) cũng là một nghiệm của phương trình. Do đó phương trình sẽ không có nghiệm nguyên nếu $-x - 7 \ge 0$ hay $x \le -7$. Vậy ta chỉ cần xét $-6 \le x \le -1$.

Với $-3 \le x \le -1$ ta có:
- $P(-1) = -8 + 84 - 420 + 784 = 440$;
- $P(-2) = 8 \cdot (-8) + 84 \cdot 4 + 420 \cdot (-2) + 784 = 216 = 6^3$;
- $P(-3) = 8 \cdot (-27) + 84 \cdot 9 + 420 \cdot (-3) + 784 = 64 = 4^3$.

Suy ra $(-2; 6)$ và $(-3; 4)$ là các nghiệm nguyên thỏa mãn $-3 \le x \le -1$.

Do (*) nên $(-5; -6)$ và $(-4; -4)$ cũng là các nghiệm của phương trình thỏa mãn $-6 \le x \le -1$.

Tóm lại, các nghiệm nguyên của phương trình đã cho là: $(-2; 6), (-3; 4), (-5; -6), (-4; -4)$.

*Nhận xét.* Rất tiếc là Tòa soạn không nhận được lời giải nào cho bài toán này.

*Như Hoàng (Hà Nội)*

## Đề bài toán 119

*Sau đây là bài tập đề nghị. Bạn đọc hãy gửi lời giải về Tòa soạn TH&TT trước ngày 30/6/2026.*

**BÀI TOÁN 119** *(trên tạp chí in là Bài toán 117)*. Với những tứ giác lồi $ABCD$ nào thì ta có thể tìm được một điểm $P$ trong mặt phẳng của tứ giác đó sao cho cả bốn tam giác $PAB, PBC, PCD, PDA$ đều có cùng diện tích. Với một tứ giác cho trước, số lớn nhất các điểm như thế là bao nhiêu?

*Khánh Hữu (Hà Nội)*

## MATH JOKES

> $\pi$ to $i$: *Get real!*  
> $i$ to $\pi$: *Get rational!*

An infinite crowd of mathematicians enters a bar. The first one orders a pint, the second one a half pint, the third one a quarter pint ... *"I understand"*, says the bartender — and pours two pints.

**Q:** *Why do you rarely find mathematicians spending time at the beach?*  
**A:** *Because they have sine and cosine to get a tan and don't need the sun!*
