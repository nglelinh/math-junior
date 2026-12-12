---
layout: thtt_article
title: "Sử dụng bất đẳng thức vào bài toán giải phương trình vô tỷ"
slug: 02-su-dung-bat-dang-thuc-vao-bai-toan-giai-phuong-trinh-vo-ty
section: "Dành cho Trung học Cơ sở"
author: "Hoàng Lê Nhật Tùng (SV K61 SP Toán, ĐHQG Hà Nội)"
issue: 505
month: "07"
year: 2019
magazine_pages: "7–9"
pages: [9, 10, 11]
lang: vi
permalink: /thtt/505/02-su-dung-bat-dang-thuc-vao-bai-toan-giai-phuong-trinh-vo-ty/
---

- **Lời mở đầu.** Giải phương trình (PT) là dạng toán thường xuyên gặp nằm trong các đề thi Toán bậc THCS, THPT. Có nhiều phương pháp để giải những dạng bài này; trong bài viết này chúng tôi xin khai thác một phương pháp: *sử dụng Bất đẳng thức* để giải PT.
- **Phương pháp.** Nhẩm nghiệm $x_0$ của phương trình; sau đó sử dụng các bất đẳng thức quen thuộc như: Cauchy (AM–GM), Bunyakovsky, Minkowski,... để đánh giá theo vế, từ đó tìm ra nghiệm của PT. Sau đây, xin đi vào các thí dụ cụ thể:

**Thí dụ 1.** *Giải phương trình:*

$$\sqrt{x} + \sqrt{x^2 - x + 1} = x^2 - x + 2. \quad (1)$$

**Lời giải.** ĐK: $x \ge 0$. Dễ thấy $x = 1$ là nghiệm của PT (1). Từ đó, do $x^2 - x + 1 = \left(x - \dfrac{1}{2}\right)^2 + \dfrac{3}{4} > 0$, biểu thức vế trái chứa căn bậc 2 nên áp dụng bất đẳng thức Cauchy cho hai số không âm, ta có:

$$\sqrt{x} + \sqrt{x^2 - x + 1} = \sqrt{x \cdot 1} + \sqrt{(x^2 - x + 1) \cdot 1} \le \frac{x + 1}{2} + \frac{(x^2 - x + 1) + 1}{2} = \frac{x^2 + 3}{2}.$$

Từ (1) suy ra:

$$x^2 - x + 2 \le \frac{x^2 + 3}{2} \Leftrightarrow 2x^2 - 2x + 4 \le x^2 + 3 \Leftrightarrow x^2 - 2x + 1 \le 0 \Leftrightarrow (x - 1)^2 \le 0$$

$$\Rightarrow \begin{cases} (x - 1)^2 = 0 \\ x = 1 \\ x^2 - x + 1 = 1 \end{cases} \Leftrightarrow x = 1 \text{ (thỏa mãn).}$$

Do đó $x = 1$ là nghiệm duy nhất của bài toán.

**Thí dụ 2.** *Giải phương trình:*

$$16x^4 + 5 = 6\sqrt[3]{4x^3 + x}. \quad (2)$$

**Lời giải.** Do $16x^4 + 5 \ge 5 > 0$, nên từ (2) suy ra $4x^3 + x > 0 \Leftrightarrow x(4x^2 + 1) > 0 \Leftrightarrow x > 0$. Ta thấy $x = \dfrac{1}{2}$ là nghiệm của (2) và biểu thức vế phải chứa căn bậc 3. Từ đó, áp dụng bất đẳng thức Cauchy cho 3 số thực dương ta có:

$$6\sqrt[3]{4x^3 + x} = 3\sqrt[3]{2 \cdot 4x \cdot (4x^2 + 1)} \le 2 + 4x + (4x^2 + 1) = 4x^2 + 4x + 3.$$

Do đó, từ (2) suy ra:

$$16x^4 + 5 \le 4x^2 + 4x + 3 \Leftrightarrow 16x^4 - 4x^2 - 4x + 2 \le 0 \Leftrightarrow 8x^4 - 2x^2 - 2x + 1 \le 0$$

$$\Leftrightarrow 4x^3(2x - 1) + 2x^2(2x - 1) - (2x - 1) \le 0 \Leftrightarrow (2x - 1)(4x^3 + 2x^2 - 1) \le 0 \Leftrightarrow (2x - 1)^2(2x^2 + 2x + 1) \le 0$$

$$\Leftrightarrow (2x - 1)^2 \le 0 \Rightarrow (2x - 1)^2 = 0 \quad (\text{do } x > 0 \text{ nên } 2x^2 + 2x + 1 > 0).$$

Từ đó, đẳng thức đồng thời xảy ra, tức là:

$$\begin{cases} (2x - 1)^2 = 0 \\ 2 = 4x = 4x^2 + 1 \end{cases} \Leftrightarrow x = \frac{1}{2} \text{ (thỏa mãn).}$$

Do đó $x = \dfrac{1}{2}$ là nghiệm duy nhất của phương trình (2).

**Thí dụ 3** *(Bài T2/476, TH&TT số 476 năm 2017)*. *Giải phương trình:*

$$\sqrt{2x^3 - 2x^2 + x} + 2\sqrt[4]{3x - 2x^2} = x^4 - x^3 + 3.$$

**Lời giải.** ĐK:

$$\begin{cases} 2x^3 - 2x^2 + x \ge 0 \\ 3x - 2x^2 \ge 0 \end{cases} \Leftrightarrow \begin{cases} x(2x^2 - 2x + 1) \ge 0 \\ x(3 - 2x) \ge 0 \end{cases} \Leftrightarrow 0 \le x \le \frac{3}{2}.$$

Ta thấy $x = 1$ là nghiệm của phương trình và biểu thức vế trái chứa căn thức bậc 2 và căn bậc 4. Từ đó, áp dụng bất đẳng thức Cauchy cho 2 số, 4 số thực không âm ta được

$$\sqrt{2x^3 - 2x^2 + x} + 2\sqrt[4]{3x - 2x^2} = \sqrt{x(2x^2 - 2x + 1)} + 2\sqrt[4]{x(3 - 2x) \cdot 1 \cdot 1}$$

$$\le \frac{x + 2x^2 - 2x + 1}{2} + \frac{x + 3 - 2x + 1 + 1}{2} = \frac{2x^2 - 2x + 6}{2} = x^2 - x + 3.$$

Từ đó suy ra

$$x^4 - x^3 + 3 \le x^2 - x + 3 \Leftrightarrow x^4 - x^3 - x^2 + x \le 0 \Leftrightarrow x(x^3 - x^2 - x + 1) \le 0 \Leftrightarrow x(x + 1)(x - 1)^2 \le 0$$

$$\Rightarrow x(x + 1)(x - 1)^2 = 0 \quad (\text{do } x \ge 0 \text{ nên } x(x + 1) \ge 0).$$

Từ đó, đẳng thức đồng thời xảy ra, tức là:

$$\begin{cases} x(x + 1)(x - 1)^2 = 0 \\ x = 2x^2 - 2x + 1 \\ x = 3 - 2x = 1 \end{cases} \Leftrightarrow x = 1 \text{ (thỏa mãn).}$$

Do đó $x = 1$ là nghiệm duy nhất của PT đã cho.

**Thí dụ 4.** *Giải phương trình:*

$$\sqrt{x^3 + 2x} + \sqrt{3x - 1} = \sqrt{x^3 + 4x^2 + 4x + 1}. \quad (3)$$

**Lời giải.** ĐK:

$$\begin{cases} x^3 + 2x \ge 0 \\ 3x - 1 \ge 0 \\ x^3 + 4x^2 + 4x + 1 \ge 0 \end{cases} \Leftrightarrow \begin{cases} x(x^2 + 2) \ge 0 \\ x \ge \dfrac{1}{3} \\ (x + 1)(x^2 + 3x + 1) \ge 0 \end{cases} \Leftrightarrow x \ge \frac{1}{3}.$$

$$(3) \Leftrightarrow \sqrt{x(x^2 + 2)} + \sqrt{3x - 1} = \sqrt{(x + 1)(x^2 + 3x + 1)}. \quad (4)$$

Ta thấy biểu thức vế trái (4) là tổng của hai căn thức bậc 2, để ý rằng $(\sqrt{x})^2 + 1^2 = x + 1$ và $\left(\sqrt{x^2 + 2}\right)^2 + \left(\sqrt{3x - 1}\right)^2 = x^2 + 3x + 1$ là hai số hạng có tích ở vế phải. Từ đó áp dụng bất đẳng thức Bunyakovsky ta được

$$\left(\sqrt{x(x^2 + 2)} + 1 \cdot \sqrt{3x - 1}\right)^2 \le \left[(\sqrt{x})^2 + 1^2\right]\left[\left(\sqrt{x^2 + 2}\right)^2 + \left(\sqrt{3x - 1}\right)^2\right] = (x + 1)(x^2 + 3x + 1)$$

$$\Rightarrow \sqrt{x(x^2 + 2)} + \sqrt{3x - 1} \le \sqrt{(x + 1)(x^2 + 3x + 1)}.$$

Kết hợp với (4), đẳng thức xảy ra khi

$$\begin{cases} x \ge \dfrac{1}{3} \\ \sqrt{x} \cdot \sqrt{3x - 1} = 1 \cdot \sqrt{x^2 + 2} \end{cases} \Leftrightarrow \begin{cases} x \ge \dfrac{1}{3} \\ x(3x - 1) = x^2 + 2 \end{cases} \Leftrightarrow \begin{cases} x \ge \dfrac{1}{3} \\ 2x^2 - x - 2 = 0 \end{cases} \Rightarrow x = \frac{1 + \sqrt{17}}{4} \text{ (thỏa mãn).}$$

Do đó $x = \dfrac{1 + \sqrt{17}}{4}$ là nghiệm duy nhất của PT (3).

**Thí dụ 5.** *Giải phương trình:*

$$\sqrt[4]{x - 2} + \sqrt[4]{4 - x} = x^2 - 6x + 11. \quad (5)$$

**Lời giải.** ĐK: $\begin{cases} x - 2 \ge 0 \\ 4 - x \ge 0 \end{cases} \Leftrightarrow 2 \le x \le 4$. Ta thấy biểu thức vế trái là tổng của 2 căn thức bậc 4 và $(x - 2) + (4 - x) = 2$. Từ đó, áp dụng liên tiếp bất đẳng thức Bunyakovsky ta được

$$\left(\sqrt[4]{x - 2} + \sqrt[4]{4 - x}\right)^4 = \left[\left(\sqrt[4]{x - 2} + \sqrt[4]{4 - x}\right)^2\right]^2 \le \left[2\left(\sqrt{x - 2} + \sqrt{4 - x}\right)\right]^2 = 4\left(\sqrt{x - 2} + \sqrt{4 - x}\right)^2$$

$$\le 4 \cdot 2 \cdot \left[(x - 2) + (4 - x)\right] = 4 \cdot 2 \cdot 2 = 16 \Rightarrow \sqrt[4]{x - 2} + \sqrt[4]{4 - x} \le \sqrt[4]{16} = 2.$$

Từ (5) suy ra

$$x^2 - 6x + 11 \le 2 \Leftrightarrow x^2 - 6x + 9 \le 0 \Leftrightarrow (x - 3)^2 \le 0 \Rightarrow (x - 3)^2 = 0$$

và dấu "$=$" xảy ra khi thỏa mãn đồng thời $\begin{cases} x - 2 = 4 - x \\ x - 3 = 0 \end{cases} \Leftrightarrow x = 3$. Do đó $x = 3$ là nghiệm duy nhất của PT (5).

**Thí dụ 6.** *Giải phương trình:*

$$2\sqrt{x^3 + 1} + \sqrt{\frac{x^4 + 16}{2}} = 3x^2 - 6x + 10. \quad (6)$$

**Lời giải.** ĐK: $x^3 + 1 \ge 0 \Leftrightarrow x \ge -1$. Ta thấy $x = 2$ là nghiệm của PT (6), biểu thức vế trái chứa căn bậc 2. Từ bất đẳng thức Cauchy cho 2 số thực không âm và bất đẳng thức Bunyakovsky ta có

$$2\sqrt{x^3 + 1} = 2\sqrt{(x + 1)(x^2 - x + 1)} \le (x + 1) + (x^2 - x + 1) = x^2 + 2;$$

$$\left(\sqrt{\frac{x^4 + 16}{2}} + 2x\right)^2 \le (1^2 + 1^2)\left(\frac{x^4 + 16}{2} + (2x)^2\right) = x^4 + 8x^2 + 16 = (x^2 + 4)^2$$

$$\Rightarrow \begin{cases} 2\sqrt{x^3 + 1} \le x^2 + 2 \\ \sqrt{\dfrac{x^4 + 16}{2}} + 2x \le x^2 + 4 \end{cases} \Leftrightarrow \begin{cases} 2\sqrt{x^3 + 1} \le x^2 + 2 \\ \sqrt{\dfrac{x^4 + 16}{2}} \le x^2 - 2x + 4 \end{cases} \Rightarrow 2\sqrt{x^3 + 1} + \sqrt{\frac{x^4 + 16}{2}} \le 2x^2 - 2x + 6.$$

Do đó, từ (6) suy ra

$$3x^2 - 6x + 10 \le 2x^2 - 2x + 6 \Leftrightarrow x^2 - 4x + 4 \le 0 \Leftrightarrow (x - 2)^2 \le 0 \Rightarrow (x - 2)^2 = 0$$

và đẳng thức đồng thời xảy ra khi

$$\begin{cases} x + 1 = x^2 - x + 1 \\ \sqrt{\dfrac{x^4 + 16}{2}} = 2x \\ x - 2 = 0 \end{cases} \Leftrightarrow \begin{cases} x(x - 2) = 0 \\ (x^2 - 4)^2 = 0 \\ x = 2 \end{cases} \Leftrightarrow x = 2 \text{ (thỏa mãn).}$$

Do đó $x = 2$ là nghiệm duy nhất của PT (6).

**Thí dụ 7.** *Giải phương trình:*

$$\sqrt{x^2 + 12x + 61} + \sqrt{x^2 - 14x + 113} = \sqrt{338}. \quad (7)$$

**Lời giải.** ĐK: $\begin{cases} x^2 + 12x + 61 \ge 0 \\ x^2 - 14x + 113 \ge 0 \end{cases} \Leftrightarrow \begin{cases} (x + 6)^2 + 25 \ge 0 \\ (x - 7)^2 + 64 \ge 0 \end{cases}$. Do đó căn thức có nghĩa với $\forall x \in \mathbb{R}$.

$$(7) \Leftrightarrow \sqrt{(x + 6)^2 + 5^2} + \sqrt{(7 - x)^2 + 8^2} = \sqrt{338}. \quad (8)$$

Ta thấy, vế trái của (8) là tổng của hai căn thức bậc 2 dạng $\sqrt{a^2 + b^2} + \sqrt{c^2 + d^2}$, gợi cho ta nghĩ tới bất đẳng thức Minkowski có dạng

$$\sqrt{a^2 + b^2} + \sqrt{c^2 + d^2} \ge \sqrt{(a + c)^2 + (b + d)^2}$$

(dấu "$=$" xảy ra khi $ad = bc$). Từ đó

$$\sqrt{(x + 6)^2 + 5^2} + \sqrt{(7 - x)^2 + 8^2} \ge \sqrt{(x + 6 + 7 - x)^2 + (5 + 8)^2} = \sqrt{13^2 + 13^2} = \sqrt{338}.$$

Kết hợp với (8), đẳng thức xảy ra khi $(x + 6) \cdot 8 = 5 \cdot (7 - x) \Leftrightarrow 8x + 48 = 35 - 5x \Leftrightarrow 13x = -13 \Leftrightarrow x = -1$. Do đó $x = -1$ là nghiệm duy nhất của PT.

**Thí dụ 8.** *Giải phương trình:*

$$\sqrt{8x^2 - 16x + 10} + \sqrt{2x^2 - 4x + 4} = \sqrt{7 - x^2 + 2x}. \quad (9)$$

**Lời giải.** ĐK:

$$\begin{cases} 8x^2 - 16x + 10 \ge 0 \\ 2x^2 - 4x + 4 \ge 0 \\ 7 - x^2 + 2x \ge 0 \end{cases} \Leftrightarrow \begin{cases} 8(x - 1)^2 + 2 \ge 0 \\ 2(x - 1)^2 + 2 \ge 0 \\ (x - 1)^2 \le 8 \end{cases} \Leftrightarrow 1 - 2\sqrt{2} \le x \le 1 + 2\sqrt{2}.$$

$$\text{PT (9)} \Leftrightarrow \sqrt{(4x^2 - 4x + 1) + (4x^2 - 12x + 9)} + \sqrt{(x^2 - 4x + 4) + x^2} = \sqrt{8 - (x^2 - 2x + 1)}$$

$$\Leftrightarrow \sqrt{(2x - 1)^2 + (3 - 2x)^2} + \sqrt{(2 - x)^2 + x^2} = \sqrt{8 - (x - 1)^2}. \quad (10)$$

Vế trái của (10) là tổng của hai căn thức bậc 2 dạng $\sqrt{a^2 + b^2} + \sqrt{c^2 + d^2}$. Từ đó theo bất đẳng thức Minkowski ta có

$$\sqrt{(2x - 1)^2 + (3 - 2x)^2} + \sqrt{(2 - x)^2 + x^2} \ge \sqrt{(2x - 1 + 2 - x)^2 + (3 - 2x + x)^2}$$

$$= \sqrt{(x + 1)^2 + (3 - x)^2} = \sqrt{2x^2 - 4x + 10} = \sqrt{2(x - 1)^2 + 8} \ge \sqrt{8}.$$

Kết hợp với (10) ta có: $\sqrt{8 - (x - 1)^2} \ge \sqrt{8} \Leftrightarrow 8 - (x - 1)^2 \ge 8 \Leftrightarrow (x - 1)^2 \le 0 \Rightarrow (x - 1)^2 = 0$, và dấu "$=$" xảy ra khi đồng thời thỏa mãn

$$\begin{cases} x - 1 = 0 \\ (2x - 1) \cdot x = (3 - 2x)(2 - x) \end{cases} \Leftrightarrow \begin{cases} x = 1 \\ 2x^2 - x = 2x^2 - 7x + 6 \end{cases} \Leftrightarrow \begin{cases} x = 1 \\ 6x = 6 \end{cases} \Leftrightarrow x = 1.$$

Do đó $x = 1$ là nghiệm duy nhất của PT (9).

Như vậy việc sử dụng bất đẳng thức trong bài toán giải phương trình khá hữu hiệu; nó giúp việc biến đổi đại số trở nên đơn giản, tránh cồng kềnh, đồng thời không làm mất cái đẹp bản chất của mỗi bài toán. Sau đây là một số bài tập áp dụng cho phương pháp trên:

### Giải các phương trình sau

1. $8x^2 + \dfrac{1}{\sqrt{x}} = \dfrac{5}{2}$.
2. $\sqrt{\dfrac{x^4 + 16}{2}} + \sqrt{2(x^2 + 4)} = 3x + 2$.
3. $\sqrt{2x^2 + 2x + 5} + \sqrt{2x^2 - 10x + 17} = 6$.
4. $\sqrt{x^3 - 2x^2 + 2x} + 3\sqrt[3]{x^2 - x + 1} + 2\sqrt[4]{2x - x^4} = \dfrac{x^4 - x^3}{2} + 6$.
5. $\sqrt{2(x^4 + 1)} + 3\sqrt[3]{x} = x^2 + 4$.
6. $3\sqrt[3]{x^2 - x + 1} + \sqrt[4]{\dfrac{x^8 + 1}{2}} = 2(x^4 - 3x + 4)$.
7. $8x^4 - 8x^2 + 1 = \sqrt{\dfrac{1 + x}{2}}$.
