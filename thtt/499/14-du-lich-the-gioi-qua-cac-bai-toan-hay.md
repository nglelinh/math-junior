---
layout: thtt_article
title: "Du lịch thế giới qua các bài toán hay (Bài 28 & Bài 30)"
slug: 14-du-lich-the-gioi-qua-cac-bai-toan-hay
section: "Du lịch thế giới qua các bài toán hay"
author: "Như Hoàng & Phùng Chí Tự"
issue: 499
month: "01"
year: 2019
magazine_pages: "46"
pages: [50]
lang: vi
permalink: /thtt/499/14-du-lich-the-gioi-qua-cac-bai-toan-hay/
---

<figure class="thtt-fig">
<img src="{{ '/public/thtt/499/photos/header-du-lich-the-gioi.webp' | relative_url }}" alt="Mục Du lịch thế giới qua các bài toán hay">
</figure>

Trong bài kỳ này là lời giải bài toán được đưa ra trong phần bài tập đề nghị ở TH&TT số 497, T11.2018. Thành thật xin lỗi bạn đọc vì đề bài đã đánh máy nhầm $abc(a+b+c) \le 3$, nhưng đúng ra là như sau:

**Bài 28** *(Romania 2017)*. *Cho $a, b, c$ là các số thực dương thỏa mãn $abc(a+b+c) = 3$. Chứng minh rằng*

$$(a^5 - 2a + 4)(b^5 - 2b + 4)(c^5 - 2c + 4) \ge 9\sqrt{3(a^2 + b^2 + c^2)}.$$

*Dấu đẳng thức xảy ra khi nào?*

**Lời giải.** Ta có

$$a^5 - 2a + 4 - (a^3 + 2) = a^5 - a^3 - 2a + 2 = (a-1)^2(a^3 + 2a^2 + 2a + 2) \ge 0, \quad \forall a > 0$$

$$\Rightarrow a^5 - 2a + 4 \ge a^3 + 2, \quad \forall a > 0.$$

Tương tự $b^5 - 2b + 4 \ge b^3 + 2$, $c^5 - 2c + 4 \ge c^3 + 2$. Suy ra:

$$(a^5 - 2a + 4)(b^5 - 2b + 4)(c^5 - 2c + 4) \ge (a^3 + 2)(b^3 + 2)(c^3 + 2). \qquad (1)$$

Mặt khác theo BĐT Holder ta có:

$$(a^3 + 2)(b^3 + 2)(c^3 + 2) = (a^3 + 1^3 + 1^3)(b^3 + 1 + 1)(c^3 + 1 + 1) \ge (a + b + c)^3. \qquad (2)$$

Từ (1) và (2) suy ra $(a^5 - 2a + 4)(b^5 - 2b + 4)(c^5 - 2c + 4) \ge (a+b+c)^3$. (3)

Theo BĐT Cauchy và BĐT quen thuộc $(ab + bc + ca)^2 \ge 3abc(a+b+c)$:

$$\begin{aligned}
(a+b+c)^6 &= \big[(a+b+c)^2\big]^3 = \big[a^2+b^2+c^2 + (ab+bc+ca) + (ab+bc+ca)\big]^3 \\
&\ge 27(a^2+b^2+c^2)(ab+bc+ca)^2 \\
&\ge 27(a^2+b^2+c^2) \cdot 3abc(a+b+c) = 243(a^2+b^2+c^2)
\end{aligned}$$

$$\Rightarrow (a+b+c)^3 \ge 9\sqrt{3(a^2+b^2+c^2)}. \qquad (4)$$

Từ (3) và (4) suy ra đpcm. Dấu "=" xảy ra khi $a = b = c = 1$.

*Nhận xét.* Bạn *Hoàng Bảo Minh Châu* (10 Toán 1, THPT chuyên Quốc học Huế, Thừa Thiên Huế) đã phát hiện ra nhầm lẫn ở đề bài và chứng minh bài toán đúng với cả $abc(a+b+c) \ge 3$. — *Như Hoàng (Hà Nội)*

### BÀI TẬP ĐỀ NGHỊ

*Bạn đọc hãy gửi lời giải về Tòa soạn TH&TT trước ngày 28.2.2019.*

**Bài 30.** *Cho lục giác đều $ABCDEF$ có cạnh bằng $1$. Từ một điểm $M$ nằm trong lục giác vẽ các đoạn thẳng tới các đỉnh lục giác tạo ra $6$ tam giác. Chứng minh rằng với mọi điểm $M$ thì $6$ tam giác ấy luôn có $2$ tam giác có chu vi lớn hơn hoặc bằng $3$.*

*(Phùng Chí Tự — GV THPT Anhxtanh Hà Nội)*

### Math Jokes

- **Theorem:** A cat has nine tails.
  **Proof:** No cat has eight tails. Since one cat has one more tail than no cat, it must have nine tails.
- *"Students nowadays are so clueless,"* the math professor complains to a colleague, *"Yesterday, a student came to my office hours and wanted to know if General Calculus was a Roman war hero..."*
