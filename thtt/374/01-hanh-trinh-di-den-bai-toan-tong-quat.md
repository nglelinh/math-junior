---
layout: thtt_article
title: "Hành trình đi đến bài toán tổng quát"
slug: "01-hanh-trinh-di-den-bai-toan-tong-quat"
section: "Dành cho Trung học cơ sở"
author: "Nguyễn Duy Liên (GV THPT chuyên Vĩnh Phúc)"
issue: 374
month: "08"
year: 2008
magazine_pages: "1–2"
pages: "1–2"
lang: vi
permalink: /thtt/374/01-hanh-trinh-di-den-bai-toan-tong-quat/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/374/photos/banner-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho Trung học cơ sở">
</figure>

Bất đẳng thức (BĐT) có điều kiện là một mảng khó thường gặp trong các kì thi học sinh giỏi THCS và kì thi vào lớp 10 THPT chuyên. Thông qua việc xây dựng bài toán tổng quát để giúp các em hệ thống được phần nào các bài toán BĐT có điều kiện là điều cần thiết. Dưới đây, ta sẽ bắt đầu từ một bài toán trong đề thi tuyển sinh vào lớp 10 chuyên toán trường THPT chuyên Vĩnh Phúc năm học 2006 – 2007.

### Bài toán 1

*Cho các số thực dương $a, b, c$ thỏa mãn $a^2 + b^2 + c^2 = 3$. Chứng minh rằng*

$$\frac{1}{a} + \frac{1}{b} + \frac{1}{c} + \frac{3}{2}(a + b + c) \ge \frac{15}{2}. \qquad (*)$$

**Lời giải.**

**Cách 1** *(đáp án đề thi).* Từ giả thiết dễ thấy $a, b, c$ thuộc khoảng $(0; \sqrt{3})$. Trước hết ta chứng minh BĐT sau đây:

$$\frac{1}{a} + \frac{3}{2}a \ge \frac{1}{4}a^2 + \frac{9}{4}, \quad \text{với } a \in (0; \sqrt{3}). \qquad (1)$$

Thật vậy, ta có

$$(1) \Leftrightarrow 4 + 6a^2 \ge a^3 + 9a \Leftrightarrow a^3 - 6a^2 + 9a - 4 \le 0 \Leftrightarrow (a - 1)^2(a - 4) \le 0$$

(đúng với $a \in (0; \sqrt{3})$). Đẳng thức xảy ra khi và chỉ khi $a = 1$.

Tương tự ta có

$$\frac{1}{b} + \frac{3}{2}b \ge \frac{1}{4}b^2 + \frac{9}{4}, \quad \text{với } b \in (0; \sqrt{3}) \qquad (2)$$

(đẳng thức xảy ra khi và chỉ khi $b = 1$); và

$$\frac{1}{c} + \frac{3}{2}c \ge \frac{1}{4}c^2 + \frac{9}{4}, \quad \text{với } c \in (0; \sqrt{3}) \qquad (3)$$

(đẳng thức xảy ra khi và chỉ khi $c = 1$).

Cộng $(1)$, $(2)$ và $(3)$ theo vế ta được

$$\frac{1}{a} + \frac{1}{b} + \frac{1}{c} + \frac{3}{2}(a + b + c) \ge \frac{a^2 + b^2 + c^2}{4} + \frac{27}{4} = \frac{15}{2}.$$

Đẳng thức xảy ra khi và chỉ khi $a = b = c = 1$. $\square$

Đây là một bài toán tương đối khó. Bất đẳng thức $(1)$ trong lời giải trên xuất hiện không được tự nhiên. Khi các hệ số trong $(*)$ thay đổi, BĐT $(1)$ cũng thay đổi, các em học sinh sẽ không biết xuất phát từ BĐT nào!

Liệu có phép chứng minh nào phù hợp hơn với học sinh THCS để giải quyết không chỉ bài toán 1 ở trên mà cả một lớp các bài toán dạng này? Bây giờ ta hãy thử đi tìm lời giải khác cho bài toán 1.

**Cách 2.** Đặt $X = \dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c}$; $Y = a + b + c$. Ta sẽ chứng minh $XY^2 \ge 27$.

Thật vậy, với $a^2 + b^2 + c^2 = 3$ ta có

$$XY^2 = \left(\frac{1}{a} + \frac{1}{b} + \frac{1}{c}\right)(3 + 2ab + 2bc + 2ca) = 3X + 2\left(2(a + b + c) + \frac{ab}{c} + \frac{bc}{a} + \frac{ca}{b}\right). \qquad (4)$$

Mặt khác, áp dụng BĐT Cauchy ta có

$$\frac{1}{2}\left(\frac{ab}{c} + \frac{ca}{b}\right) \ge a; \qquad \frac{1}{2}\left(\frac{ab}{c} + \frac{bc}{a}\right) \ge b; \qquad \frac{1}{2}\left(\frac{bc}{a} + \frac{ca}{b}\right) \ge c.$$

Dẫn đến $\dfrac{ab}{c} + \dfrac{bc}{a} + \dfrac{ca}{b} \ge a + b + c$.

Kết hợp với $(4)$ ta được

$$XY^2 \ge 3X + 2\bigl(2(a + b + c) + (a + b + c)\bigr) = 3(X + Y + Y) \ge 9\sqrt[3]{XY^2}.$$

Suy ra $XY^2 \ge 9\sqrt[3]{XY^2}$, dẫn đến $XY^2 \ge 27$. Đẳng thức xảy ra khi và chỉ khi $a = b = c = 1$.

Mặt khác theo BĐT Cauchy

$$X = \frac{1}{a} + \frac{1}{b} + \frac{1}{c} \ge \frac{9}{a + b + c} \ge \frac{9}{\sqrt{3(a^2 + b^2 + c^2)}} = 3.$$

Suy ra $X \ge 3$. Đẳng thức xảy ra khi và chỉ khi $a = b = c = 1$.

Gọi vế trái của $(*)$ là $P$, ta có

$$P = \frac{1}{a} + \frac{1}{b} + \frac{1}{c} + \frac{3}{2}(a + b + c) = X + \frac{3}{2}Y = \frac{3}{4}(Y + Y + X) + \frac{1}{4}X$$

$$\ge \frac{3}{4}\cdot 3\sqrt[3]{XY^2} + \frac{1}{4}\cdot 3 \ge \frac{3}{4}\cdot 3\cdot \sqrt[3]{27} + \frac{3}{4} = \frac{15}{2}.$$

Đẳng thức xảy ra khi và chỉ khi $a = b = c = 1$. $\square$

Cách giải thứ hai này dẫn chúng ta đến bài toán tổng quát hơn sau đây.

### Bài toán 2

*Cho ba số thực dương $a, b, c$ thỏa mãn $a^2 + b^2 + c^2 = 3$; $m, n$ là các số nguyên dương sao cho $2n \ge m$. Chứng minh rằng*

$$m(a + b + c) + n\left(\frac{1}{a} + \frac{1}{b} + \frac{1}{c}\right) \ge 3(m + n). \qquad (**)$$

**Lời giải.** Gọi vế trái của $(**)$ là $T$, ta có

$$T = \frac{m}{2}(Y + Y + X) + \left(n - \frac{m}{2}\right)X.$$

Với $X = \dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c}$, $Y = a + b + c$, theo bài toán 1 ta có $X \ge 3$; $XY^2 \ge 27$.

Suy ra

$$T \ge \frac{m}{2}\cdot 3\sqrt[3]{XY^2} + \left(n - \frac{m}{2}\right)\cdot 3 \quad (\text{do } 2n \ge m)$$

$$\ge \frac{9m}{2} + 3\left(n - \frac{m}{2}\right) = 3(m + n).$$

Đẳng thức xảy ra khi và chỉ khi $a = b = c = 1$. $\square$

**Nhận xét.** Rõ ràng bài toán 2 là một mở rộng của bài toán 1. Khi $m = 3$ và $n = 2$, bài toán 2 trở về bài toán 1. Ngoài ra, từ bài toán 2 bạn đọc có thể giải quyết được một số BĐT thuộc dạng $(**)$ sau đây.

Với $a, b, c$ là các số thực dương thỏa mãn điều kiện $a^2 + b^2 + c^2 = 3$. Chứng minh rằng:

a) $a + b + c + \dfrac{1}{2}\left(\dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c}\right) \ge \dfrac{9}{2}$;

b) $\dfrac{5}{3}(a + b + c) + \dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c} \ge 8$;

c) $2008(a + b + c) + 1005\left(\dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c}\right) \ge 9039$.

Bài toán 1 liệu có còn mở rộng hơn nữa được không? Rất mong được trao đổi cùng bạn đọc.
