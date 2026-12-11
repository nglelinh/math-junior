---
layout: thtt_article
title: "Dãy con và sự hội tụ của dãy số"
slug: "06-day-con-va-su-hoi-tu-cua-day-so"
section: "Phương pháp giải toán"
author: "Đặng Xuân Sơn (GV THPT NK Trần Phú, Hải Phòng)"
issue: 353
month: "11"
year: 2006
magazine_pages: "9–10"
pages: "9–10"
lang: vi
permalink: /thtt/353/06-day-con-va-su-hoi-tu-cua-day-so/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/353/photos/banner-ppgt.webp' | relative_url }}" alt="Chuyên mục Phương pháp giải toán">
</figure>

Trong nhiều bài toán tìm giới hạn của dãy số, việc khảo sát các dãy con đã góp phần khẳng định sự hội tụ của dãy, đồng thời, nó còn làm cho lời giải đẹp hơn. Bài viết này vừa mang ý nghĩa phương pháp vừa giới thiệu các cách sáng tạo thêm nhiều bài toán mới. Trong bài này luôn coi $n$ lấy giá trị trong tập hợp số tự nhiên và $n$ lớn vô hạn khi tìm giới hạn.

Ta đã biết *mọi dãy con của dãy hội tụ đều hội tụ và ngược lại nếu $\lim x_{2n} = \lim x_{2n+1} = a$ thì $\lim x_n = a$.*

Một cách tổng quát ta có:

> *Cho số nguyên $m \ge 2$, nếu $\lim x_{mn+i} = a,\; \forall i = 0, 1, \dots, m - 1$ thì $\lim x_n = a$.*

Từ kết quả này ta có thể xét sự hội tụ của các dãy số cho bởi công thức phức tạp hơn.

### Bài toán 1

*Dãy $(x_n)$ được xác định bởi công thức:*

$$\begin{cases} x_0 = x_1 = 1 \\ 3x_{n+2} = x_n + x_{n+1}. \end{cases}$$

*Chứng minh rằng dãy $(x_n)$ hội tụ.*

**Lời giải.** Xét dãy số $(a_n)$ được xác định bởi $a_0 = 1$, $a_{n+1} = \dfrac{2a_n}{3}$, dễ thấy $(a_n)$ là dãy giảm dần về $0$. Ta chứng tỏ:

$$\max\{x_{2n}, x_{2n+1}\} \le a_n, \quad \forall n. \qquad (1)$$

Thật vậy, (1) đúng với $n = 0$ và $n = 1$. Giả sử (1) đúng với $n$ và chú ý rằng $(a_n)$ là dãy giảm, ta có:

$$3x_{2n+2} = x_{2n} + x_{2n+1} \le 2a_n \implies x_{2n+2} \le a_{n+1}$$

và

$$3x_{2n+3} = x_{2n+1} + x_{2n+2} \le a_n + a_{n+1} \le 2a_n \implies x_{2n+3} \le a_{n+1}.$$

Như vậy (1) đúng với $n + 1$, theo nguyên lí quy nạp thì (1) được chứng minh. Dễ thấy $x_n > 0,\; \forall n$ và từ (1) theo nguyên lí kẹp có $\lim x_{2n} = \lim x_{2n+1} = 0$, suy ra $\lim x_n = 0$. $\blacksquare$

*Bình luận:* Lời giải trên đã đưa vào dãy phụ $(a_n)$ có tác dụng chặn cả hai dãy con dạng $(x_{2n})$, $(x_{2n+1})$ và làm cho chúng cùng hội tụ về một điểm.

### Bài toán 2

*Dãy $(x_n)$ được xác định bởi công thức:*

$$\begin{cases} x_0 = x_1 = 1 \\ 3x_{n+2} = x_n^2 + x_{n+1}^2. \end{cases}$$

*Chứng minh rằng dãy $(x_n)$ hội tụ.*

**Lời giải.** Xây dựng dãy số $(a_n)$ như sau: $a_0 = 1$, $a_{n+1} = \dfrac{2a_n^2}{3}$. Dễ thấy $(a_n)$ là dãy giảm dần về $0$. Tương tự như ở Bài toán 1 ta chứng minh được:

$$\max\{x_{2n}, x_{2n+1}\} \le a_n, \quad \forall n. \qquad (2)$$

Dễ thấy $x_n > 0,\; \forall n$, từ (2) theo nguyên lí kẹp ta có $\lim x_{2n} = \lim x_{2n+1} = 0 \implies \lim x_n = 0$. $\blacksquare$

*Bình luận:* Cách cho công thức truy hồi của hai dãy là khác nhau nhưng lại cùng chung một cách giải quyết và lại có thể tổng quát hóa cho lớp bài toán mà chúng tôi sẽ dẫn ra sau đây.

### Bài toán 3

*Dãy $(x_n)$ được xác định bởi:*

$$\begin{cases} x_0, x_1, x_2 \in (0; 1) \\ 3x_{n+3} = x_n^2 + x_{n+2}^2. \end{cases}$$

*Chứng minh rằng dãy $(x_n)$ hội tụ.*

**Lời giải.** Xây dựng dãy số $(a_n)$ như sau: $a_0 = \max\{x_0, x_1, x_2\}$, $a_{n+1} = \dfrac{2a_n^2}{3}$. Dễ thấy $(a_n)$ là dãy giảm dần về $0$. Ta chứng tỏ:

$$\max\{x_{3n}, x_{3n+1}, x_{3n+2}\} \le a_n, \quad \forall n. \qquad (3)$$

Thật vậy, (3) đúng với $n = 0, 1, 2$. Giả sử (3) đúng với $n$ và chú ý rằng $(a_n)$ là dãy giảm, ta có:

- $3x_{3n+3} = x_{3n}^2 + x_{3n+2}^2 \le 2a_n^2 \implies x_{3n+3} \le a_{n+1}$;
- $3x_{3n+4} = x_{3n+1}^2 + x_{3n+3}^2 \le a_n^2 + a_{n+1}^2 \le 2a_n^2 \implies x_{3n+4} \le a_{n+1}$;
- $3x_{3n+5} = x_{3n+2}^2 + x_{3n+4}^2 \le a_n^2 + a_{n+1}^2 \le 2a_n^2 \implies x_{3n+5} \le a_{n+1}$.

Như vậy (3) đúng với $n + 1$. Theo nguyên lí quy nạp, (3) được chứng minh. Dễ thấy $x_n > 0,\; \forall n$ và từ (3) theo nguyên lí kẹp ta có $\lim x_{3n+i} = 0\; (i = 0, 1, 2) \implies \lim x_n = 0$. $\blacksquare$

*Bình luận:* Hai bài toán trên có chung một dãy phụ, từ dãy phụ này ta có thể tạo ra một lớp các bài toán khác, chẳng hạn có thể đưa ra các khẳng định sau:

*Các dãy số dương $(x_n)$ cho bởi các công thức sau đều hội tụ về $0$ với $x_0, x_1, x_2, x_3$ đều thuộc $(0; 1)$:*
1. $3x_{n+3} = x_n^2 + x_{n+1}x_{n+2}$, $3x_{n+3} = x_n^2 + x_n x_{n+1}$.
2. $3x_{n+3} = \dfrac{x_n^2 + x_{n+2}^2}{2} + x_{n+1}^2$, $3x_{n+3} = \dfrac{x_n^2 + x_{n+2}^2}{2} + x_n x_{n+1}$.
3. $6x_{n+4} = x_{n+1}x_{n+2} + x_n^2 + 2x_n x_{n+1}, \dots$

### Bài toán 4

*Dãy $(x_n)$ được xác định bởi:*

$$\begin{cases} x_0, x_1, x_2 \text{ dương cho trước} \\ x_{n+3} = \sqrt{x_n + x_{n+2}}. \end{cases}$$

*Chứng minh rằng dãy số $(x_n)$ hội tụ.*

**Lời giải.** Ta xây dựng hai dãy $(a_n)$ và $(b_n)$ như sau:

$$\begin{cases} a_0 = \max\{x_0, x_1, x_2, 2\} \\ a_{n+1} = \sqrt{2a_n} \end{cases} \qquad \begin{cases} b_0 = \min\{x_0, x_1, x_2, 2\} \\ b_{n+1} = \sqrt{2b_n}. \end{cases}$$

Dãy $(a_n)$ là dãy giảm dần về $2$ còn dãy $(b_n)$ tăng dần về $2$. Nhờ đó, bằng quy nạp theo $n$ ta chứng minh được khẳng định sau *(dành cho bạn đọc)*:

$$b_n \le \min\{x_{3n}, x_{3n+1}, x_{3n+2}\} \le \max\{x_{3n}, x_{3n+1}, x_{3n+2}\} \le a_n, \quad \forall n.$$

Từ đó, dẫn đến $\lim x_{3n} = \lim x_{3n+1} = \lim x_{3n+2} = 2 \implies \lim x_n = 2$. $\blacksquare$

*Bình luận:* Từ cặp dãy số $(a_n), (b_n)$ có thể xây dựng thêm nhiều dãy số hội tụ khác. Hi vọng bạn đọc có thể *kiến thiết* được dạng tổng quát của bài toán này. Để kết thúc chúng tôi xin gửi đến các bạn một số bài toán sau đây.

### Bài tập đề nghị

- **Bài 1.** Dãy số dương $(x_n)$ được xác định bởi $x_i\; (i = 0, 1, \dots, m - 1)$ dương cho trước và $x_{n+m+1} \le \alpha_0 x_n + \alpha_1 x_{n+1} + \dots + \alpha_m x_{n+m}$, trong đó số nguyên $m \ge 1$, $\alpha_i \ge 0\; (i = 0, 1, \dots, m)$ sao cho $\displaystyle\sum_{i=0}^m \alpha_i < 1$. Chứng minh rằng dãy $(x_n)$ hội tụ.
- **Bài 2.** Cho các số $\alpha_{ij} \ge 0\; (i = 0, 1, \dots, k)$ và $\displaystyle\sum_{j=0}^m \alpha_{ij} = c$ ($c \ge 1$, $c$ là hằng số); các số $\beta_i \ge 0\; (i = 0, 1, \dots, k)$ và $\displaystyle\sum_{i=0}^k \beta_i < 1$. Đặt $F_i = \beta_i x_n^{\alpha_{i0}} \cdot x_{n+1}^{\alpha_{i1}} \cdots x_{n+m}^{\alpha_{im}}$ với $i = 0, 1, \dots, k$. Chứng minh rằng các dãy xác định bởi $x_0, x_1, \dots, x_m \in (0, 1)$ và $x_{n+m+1} = F_0 + F_1 + \dots + F_k$ đều hội tụ.
- **Bài 3.** Dãy $(x_n)$ được xác định như sau:
  $$\begin{cases} x_0, x_1, x_2 \text{ tùy ý cho trước} \\ x_{n+3} = \log_5(3^{x_n} + 4^{x_{n+2}}). \end{cases}$$
  Chứng minh rằng $\lim x_n = 2$.

*Niềm vui sáng tạo là cảm hứng cho chúng ta theo đuổi các ý tưởng đến tận cùng.*
