---
layout: thtt_article
title: "Về bài toán so sánh phân số"
slug: "01-ve-bai-toan-so-sanh-phan-so"
section: "Dành cho các bạn Trung học cơ sở"
author: "Nguyễn Hữu Bằng (Nghệ An)"
issue: 230
month: "08"
year: 1996
magazine_pages: "1, 10"
pages: "1, 10"
lang: vi
permalink: /thtt/230/01-ve-bai-toan-so-sanh-phan-so/
---

Trong phần ôn tập về bốn phép tính trên $\mathbb{N}$ và $\mathbb{Q}_+$ của SGK Toán 6 (tập 2) có bài toán: *Hãy dùng nhiều phương pháp khác nhau để so sánh hai phân số $\dfrac{5}{7}$ và $\dfrac{13}{16}$.*

Tuy phát biểu đơn giản, bài toán này gắn với nhiều kĩ thuật so sánh phân số quan trọng ở bậc THCS. Dưới đây là 10 cách tiếp cận trên tập hợp $\mathbb{Q}_+$.

## Các phương pháp so sánh quen thuộc

1. **Quy đồng mẫu số:** Đưa hai phân số về cùng mẫu dương rồi so sánh tử số.
2. **Quy đồng tử số:** Viết hai phân số cùng tử dương rồi so sánh mẫu số.
3. **Nhân chéo:** Sử dụng tính chất: nếu $ad < bc$ thì $\dfrac{a}{b} < \dfrac{c}{d}$.
4. **Xét tỉ số với $1$:** Sử dụng tính chất: nếu $x : y < 1$ thì $x < y$ ($y \ne 0$).
5. **Đổi sang số thập phân:** Viết các phân số ở dạng thập phân rồi so sánh.
6. **So sánh nghịch đảo:** Với $a, b, c, d \ne 0$, nếu $\dfrac{b}{a} < \dfrac{d}{c}$ thì $\dfrac{a}{b} > \dfrac{c}{d}$.
7. **Dùng tính chất bắc cầu (phân số trung gian):** Nếu $\dfrac{a}{b} < \dfrac{m}{n}$ và $\dfrac{m}{n} < \dfrac{c}{d}$ thì $\dfrac{a}{b} < \dfrac{c}{d}$.
8. **So sánh phần bù đối với $1$:** Nếu $\dfrac{a}{b}, \dfrac{c}{d} < 1$ và $1 - \dfrac{a}{b} < 1 - \dfrac{c}{d}$ thì $\dfrac{a}{b} > \dfrac{c}{d}$.

## Hai phương pháp bổ sung

**9. Dùng tính chất phân số trung bình cộng tử – mẫu:**

$$\text{Nếu } \frac{a}{b} < \frac{c}{d} \text{ thì } \frac{a}{b} < \frac{a+c}{b+d} < \frac{c}{d}.$$

Áp dụng cho $\dfrac{5}{7}$ và $\dfrac{13}{16}$:

- Vì $\dfrac{5}{7} < \dfrac{3}{2}$ nên $\dfrac{5}{7} < \dfrac{5+3}{7+2} = \dfrac{8}{9} < \dfrac{3}{2}$.
- Từ $\dfrac{5}{7} < \dfrac{8}{9}$ lại suy ra $\dfrac{5}{7} < \dfrac{5+8}{7+9} = \dfrac{13}{16} < \dfrac{8}{9}$.

Vậy $\dfrac{5}{7} < \dfrac{13}{16}$.

**10. Khái quát hóa từ cách 9:**

$$\text{Nếu } \frac{a}{b} < \frac{c}{d} \text{ thì } \frac{a}{b} < \frac{an+c}{bn+d} < \frac{c}{d} \quad (n = 1, 2, 3, \dots)$$

Áp dụng: vì $\dfrac{5}{7} < \dfrac{3}{2}$ nên với $n = 2$ ta có:

$$\frac{5}{7} < \frac{5 \cdot 2 + 3}{7 \cdot 2 + 2} < \frac{3}{2} \implies \frac{5}{7} < \frac{13}{16}.$$

## Một vài nhận xét

**a.** Do $5, 7, 13, 16$ đôi một nguyên tố cùng nhau nên các cách 1, 2, 3, 4 đều dẫn về phép so sánh $5 \cdot 16$ với $7 \cdot 13$.

**b.** Với các cặp phân số như $\dfrac{35}{82}$ và $\dfrac{36}{83}$; $\dfrac{97}{99}$ và $\dfrac{969}{991}$; $\dfrac{1991}{1995}$ và $\dfrac{1993}{1997}$, việc lựa chọn tương ứng các cách 6, 7, 8 sẽ gọn và hiệu quả nhất.

**c.** Cách 10 dựa trên phân tích $13 = 5 \cdot 2 + 3$ và $16 = 7 \cdot 2 + 2$. Tương tự, để so sánh $\dfrac{89}{95}$ và $\dfrac{895}{954}$, ta thấy $\dfrac{89}{95} < \dfrac{5}{4}$, do đó:

$$\frac{89}{95} < \frac{89 \cdot 10 + 5}{95 \cdot 10 + 4} < \frac{5}{4} \implies \frac{89}{95} < \frac{895}{954}.$$

**d.** Từ phép so sánh phân số, ta thu được một chứng minh ngắn gọn cho tính chất quen thuộc sau:

> Với $a, b, c, d \in \mathbb{N}$ thỏa mãn $a < b \le c < d$ và $a + d = b + c$, ta luôn có $ad < bc$.

*Chứng minh.* Từ giả thiết:

$$\begin{cases} b - a = d - c \\ 0 < b < d \end{cases} \implies \frac{b-a}{b} > \frac{d-c}{d} \implies 1 - \frac{a}{b} > 1 - \frac{c}{d} \implies \frac{a}{b} < \frac{c}{d} \implies ad < bc.$$

Nói cách khác, khi hai số tự nhiên có tổng không đổi thì hiệu của chúng càng nhỏ, tích của chúng càng lớn. Chẳng hạn:

$$95 \cdot 98 > 94 \cdot 99, \qquad 1995^2 > 1992 \cdot 1998, \qquad a^2 > (a-1)(a+1).$$

Tính chất này vẫn đúng khi $a, b, c, d \in \mathbb{Q}_+$ (xét tỉ số tương ứng thay cho phân số).

## Bài tập vận dụng

**1.** So sánh các cặp phân số sau bằng phương pháp thích hợp nhất:

$$\frac{47}{96} \text{ và } \frac{49}{100}; \qquad \frac{38}{43} \text{ và } \frac{383}{428}; \qquad \frac{625}{655} \text{ và } \frac{3871}{3874}; \qquad \frac{73}{65} \text{ và } \frac{7345}{6551}.$$

**2.** Chứng minh các bất đẳng thức sau:

a) $\dfrac{1}{2^2} + \dfrac{1}{3^2} + \dots + \dfrac{1}{100^2} < \dfrac{99}{100}$.

b) $\dfrac{1}{2^3} + \dfrac{1}{3^3} + \dots + \dfrac{1}{n^3} < \dfrac{1}{4}$.

*Hướng dẫn:* Sử dụng đánh giá $n^3 > (n-1)n(n+1)$ với $n \ge 2$ để suy ra:

$$\frac{2}{n^3} < \frac{2}{(n-1)n(n+1)} = \frac{1}{(n-1)n} - \frac{1}{n(n+1)}.$$
