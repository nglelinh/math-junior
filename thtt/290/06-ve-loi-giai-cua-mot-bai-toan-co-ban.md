---
layout: thtt_article
title: "Về lời giải của một bài toán cơ bản"
slug: "06-ve-loi-giai-cua-mot-bai-toan-co-ban"
section: "Diễn đàn dạy và học toán"
author: "Trần Tử Quảng (GV THPT Huỳnh Thúc Kháng, Vinh, Nghệ An)"
issue: 290
month: "08"
year: 2001
magazine_pages: "6–7"
pages: "6–7"
lang: vi
permalink: /thtt/290/06-ve-loi-giai-cua-mot-bai-toan-co-ban/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/290/photos/header-dien-dan.webp' | relative_url }}" alt="Diễn đàn Dạy và Học toán">
</figure>

Trong các kì thi tuyển sinh vào Đại học, ta thường gặp các bài toán có dạng xét phương trình bậc hai có ít nhất 1 nghiệm trong một khoảng hoặc một đoạn, chẳng hạn:

> *Xác định $a$ để phương trình $(a + 1)x^2 - (8a + 1)x + 6a = 0$ có đúng một nghiệm thuộc khoảng $(0; 1)$.* (Đề 18 câu II, Bộ đề thi tuyển sinh vào Đại học)

Một số tài liệu luyện thi đã ghi điều kiện cần và đủ để tam thức bậc hai $f(x)$ có hai nghiệm, trong đó một nghiệm nằm trong $(\alpha; \beta)$ và nghiệm kia nằm ngoài $(\alpha; \beta)$, là $f(\alpha) \cdot f(\beta) < 0$. Thực ra, điều kiện $f(\alpha) \cdot f(\beta) < 0$ là điều kiện cần và đủ để $f(x)$ có một nghiệm thuộc $(\alpha; \beta)$ và một nghiệm nằm ngoài **đoạn** $[\alpha; \beta]$.

Như vậy, ngoài các trường hợp đó, khi tam thức bậc hai $f(x) = ax^2 + bx + c$ có 2 nghiệm phân biệt ta cần xét thêm 2 trường hợp mà một nghiệm trùng với đầu mút $\alpha$ hoặc $\beta$ (với $S = -\dfrac{b}{a}$ là tổng hai nghiệm):

$$\begin{cases} f(\alpha) = 0 \\ a f(\beta) > 0 \\ \dfrac{S}{2} > \alpha \end{cases} \qquad \text{hoặc} \qquad \begin{cases} f(\beta) = 0 \\ a f(\alpha) > 0 \\ \dfrac{S}{2} < \beta \end{cases}$$

### Điều kiện cần và đủ tổng quát

Điều kiện cần và đủ để phương trình $ax^2 + bx + c = 0$, trong đó $f(x) = ax^2 + bx + c$, có đúng một nghiệm thuộc khoảng $(\alpha; \beta)$ là thỏa mãn một trong 5 trường hợp sau:

1. $\begin{cases} a = 0 \\ x = -\dfrac{c}{b} \in (\alpha; \beta) \end{cases}$ *(bản in viết nhầm mẫu $a$)*
2. $\begin{cases} a \ne 0 \\ f(\alpha) \cdot f(\beta) < 0 \end{cases}$
3. $\begin{cases} a \ne 0 \\ f(\alpha) = 0 \\ a f(\beta) > 0;\; \dfrac{S}{2} > \alpha \end{cases}$
4. $\begin{cases} a \ne 0 \\ f(\beta) = 0 \\ a f(\alpha) > 0;\; \dfrac{S}{2} < \beta \end{cases}$
5. $\begin{cases} a \ne 0,\; \Delta = 0 \\ x = -\dfrac{b}{2a} \in (\alpha; \beta) \end{cases}$

Trong thực hành giải toán, ta nên xử lí các trường hợp (3), (4) bằng cách giải $f(\alpha) = 0$, $f(\beta) = 0$ để tìm giá trị cụ thể của tham số, rồi thay trực tiếp vào phương trình ban đầu để kiểm tra xem có đúng 1 nghiệm nằm trong khoảng $(\alpha; \beta)$ còn nghiệm kia nằm ngoài khoảng đó hay không.

### Ví dụ áp dụng

*Tìm $m$ để phương trình $mx^2 + (7 - 8m)x + 6(m - 1) = 0$ có đúng một nghiệm thuộc khoảng $(0; 2)$.* (Đề thi vào Học viện Quân sự 1995)

**Lời giải.** Gọi $f(x) = mx^2 + (7 - 8m)x + 6(m - 1)$.

1. Xét với $m = 0$ thì phương trình $f(x) = 0$ có dạng $7x - 6 = 0 \Rightarrow x = \dfrac{6}{7} \in (0; 2)$. Vậy $m = 0$ thỏa mãn điều kiện bài toán.
2. Với $m \ne 0$, phương trình $f(x) = 0$ có $\Delta(x) = 40m^2 - 88m + 49$. Tam thức này có $\Delta'(m) = 1936 - 1960 < 0$ *(tức $\Delta(m) = 7744 - 7840 < 0$)* nên $\Delta(x) > 0$ với mọi $m$, do đó phương trình $f(x) = 0$ luôn có 2 nghiệm phân biệt. Phương trình có đúng một nghiệm thuộc khoảng $(0; 2)$ khi và chỉ khi thỏa mãn một trong ba điều kiện:
   - **(1)** $f(0) \cdot f(2) < 0 \Leftrightarrow 6(m - 1)(8 - 6m) < 0 \Leftrightarrow \left[\begin{array}{l} m < 1 \\ m > \dfrac{4}{3} \end{array}\right.$
   - **(2)** $f(0) = 0 \Leftrightarrow m = 1$. Khi đó $f(x) = 0$ thành $x^2 - x = 0 \Leftrightarrow x = 0$ hoặc $x = 1$, thỏa mãn có đúng 1 nghiệm $1 \in (0; 2)$ còn $0 \notin (0; 2)$.
   - **(3)** $f(2) = 0 \Leftrightarrow m = \dfrac{4}{3}$. Khi đó $f(x) = 0$ thành $4x^2 - 11x + 6 = 0 \Leftrightarrow x = \dfrac{3}{4}$ hoặc $x = 2$, thỏa mãn có đúng 1 nghiệm $\dfrac{3}{4} \in (0; 2)$ còn $2 \notin (0; 2)$.

Vậy các giá trị của tham số $m$ thỏa mãn đề bài là $m \le 1$ hoặc $m \ge \dfrac{4}{3}$.

*Lưu ý:* Nếu chỉ dùng điều kiện $f(\alpha) \cdot f(\beta) < 0$ ta sẽ bị sót mất hai giá trị biên $m = 1$ và $m = \dfrac{4}{3}$.
