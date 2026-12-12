---
layout: thtt_article
title: "Du lịch thế giới qua các bài toán hay — Bài 22 (Putnam 1988) & Bài 24"
slug: 16-du-lich-the-gioi-qua-cac-bai-toan-hay
section: "Du lịch thế giới qua các bài toán hay"
author: "Như Hoàng (Hà Nội)"
issue: 493
month: "07"
year: 2018
magazine_pages: "46"
pages: [48]
lang: vi
permalink: /thtt/493/16-du-lich-the-gioi-qua-cac-bai-toan-hay/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/493/photos/header-du-lich-the-gioi.webp' | relative_url }}" alt="Chuyên mục Du lịch thế giới qua các bài toán hay">
</figure>

Trong bài kỳ này là lời giải bài toán được đưa ra trong phần bài tập đề nghị ở TH&amp;TT số 489, T3.2018.

**Bài 22 (Putnam 1988).** *Chứng minh rằng với mọi số thực $a$, phương trình*

$$x_1^2 + x_2^2 + x_3^2 + x_4^2 = x_1 x_2 x_3 + x_1 x_2 x_4 + x_1 x_3 x_4 + x_2 x_3 x_4$$

*có một nghiệm $(x_1, x_2, x_3, x_4)$ mà $x_1, x_2, x_3, x_4$ là các số nguyên đều lớn hơn $a$.*

**Lời giải.** Chú ý rằng phương trình có một nghiệm tầm thường là $(1; 1; 1; 1)$. Đây chính là phần tử (nghiệm) sinh ra các nghiệm khác của phương trình. Chúng ta sẽ tìm một dạng nghiệm khác theo các biến khác với $x_1$ để giá trị mới của $x_1$ vẫn thỏa mãn phương trình. Để làm được điều này ta tách các biến và viết phương trình đã cho thành dạng bậc hai theo $x_1$:

$$x_1^2 - (x_2 x_3 + x_2 x_4 + x_3 x_4)x_1 + x_2^2 + x_3^2 + x_4^2 - x_2 x_3 x_4 = 0 \qquad (1)$$

Khi đó nếu nghiệm của $(1)$ (đối với $x_1$) là $r_1, r_2$ thì theo định lý Viète ta có:

$$r_1 + r_2 = x_2 x_3 + x_2 x_4 + x_3 x_4. \qquad (2)$$

Giả sử $(x_1, x_2, x_3, x_4) = (r_1, s_1, t_1, u_1)$ là một nghiệm của phương trình đã cho. Không mất tính tổng quát ta có thể giả sử: $r_1 \le s_1 \le t_1 \le u_1$.

Do $(2)$ nên $(x_1', x_2, x_3, x_4) = (s_1 t_1 + s_1 u_1 + t_1 u_1 - r_1, s_1, t_1, u_1)$ cũng là nghiệm của phương trình.

Chú ý rằng $x_1' = s_1 t_1 + s_1 u_1 + t_1 u_1 - r_1 > u_1 \ge t_1 \ge s_1 \ge r_1 = x_1$.

Như vậy giá trị mới $x_1'$ lớn hơn giá trị ban đầu $x_1$. Lặp lại quá trình này cho đến khi ta được giá trị mới lớn hơn $a$ và áp dụng quá trình trên cho các biến $x_2, x_3, x_4$ ta sẽ luôn tìm được các giá trị mới, các giá trị này tiến tới $+\infty$ và do đó sẽ có các giá trị $x_1, x_2, x_3, x_4$ thỏa mãn bài toán, lớn hơn $a$.

*Nhận xét.* Lời giải trong bài toán trên đã sử dụng phương pháp "bước nhảy Viète", một phương pháp thường được dùng trong các bài toán số học liên quan đến phương trình Diophant (bạn đọc có thể tham khảo rõ hơn về phương pháp này trong Tạp chí TH&amp;TT số 478, T4.2017).

## Bài tập đề nghị

**Bài 24.** Tìm tất cả các số nguyên dương $w, x, y$ và $z$ sao cho $w! = x! + y! + z!$.

## Math Jokes

The math professor's six-year-old son knocks at the door of his father's study.

"Daddy," he says. *"I need help with a math problem I couldn't do at school."*

"Sure," the father says and smiles. *"Just tell me what's bothering you."*

*"Well, it's a really hard problem: There are four ducks swimming in a pond when two more ducks come and join them. How many ducks are now swimming in the pond?"*

The professor stares at his son in disbelief. *"You couldn't do that?! All you need to know is that $4 + 2 = 6$!"*

*"Do you think I'm stupid?! Of course I know that $4 + 2 = 6$. But what does this have to do with ducks!?"*
