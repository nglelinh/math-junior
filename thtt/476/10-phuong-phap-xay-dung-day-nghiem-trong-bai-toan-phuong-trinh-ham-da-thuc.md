---
layout: thtt_article
title: "Phương pháp xây dựng dãy nghiệm trong bài toán phương trình hàm đa thức"
slug: 10-phuong-phap-xay-dung-day-nghiem-trong-bai-toan-phuong-trinh-ham-da-thuc
section: "Phương pháp giải toán"
author: "Kiều Đình Minh (GV THPT chuyên Hùng Vương, Phú Thọ)"
issue: 476
month: "02"
year: 2017
magazine_pages: "34–36"
pages: "34–36"
lang: vi
permalink: /thtt/476/10-phuong-phap-xay-dung-day-nghiem-trong-bai-toan-phuong-trinh-ham-da-thuc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/476/photos/header-phuong-phap-giai-toan.webp' | relative_url }}" alt="Phương pháp giải toán">
</figure>

Xây dựng một dãy số vô hạn các nghiệm (hoặc các điểm thỏa mãn cùng một đẳng thức) là công cụ rất hiệu quả để giải phương trình hàm đa thức, nhờ tính chất cơ bản: một đa thức khác hằng chỉ có hữu hạn nghiệm.

## Thí dụ 1

Tìm tất cả các đa thức $P(x) \in \mathbb{R}[x]$ thỏa mãn $P(0) = 0$ và $P(x^2 + 1) = (P(x))^2 + 1,\;\forall x \in \mathbb{R}$.

**Lời giải.** Xét dãy $(\alpha_n)$: $\alpha_0 = 0$, $\alpha_{n+1} = \alpha_n^2 + 1$ ($n \ge 0$). Đây là dãy tăng thực sự và bằng quy nạp ta có $P(\alpha_n) = \alpha_n\;\forall n \ge 0$. Do đó đa thức $Q(x) = P(x) - x$ có vô số nghiệm $\alpha_n$, suy ra $Q(x) \equiv 0 \Rightarrow P(x) = x$. Thử lại thỏa mãn.

## Thí dụ 2

Tìm tất cả các đa thức $P(x) \in \mathbb{R}[x]$ thỏa mãn $P(0) = 6$ và $P(x) = \sqrt{P(x^2 + 1) - 7} + 6,\;\forall x \ge 0$.

**Lời giải.** Từ giả thiết suy ra $P(x^2 + 1) = (P(x) - 6)^2 + 7,\;\forall x \ge 0$. Với cùng dãy $\alpha_0 = 0$, $\alpha_{n+1} = \alpha_n^2 + 1$, bằng quy nạp ta có $P(\alpha_n) = \alpha_n + 6\;\forall n \ge 0$. Suy ra $P(x) = x + 6$.

## Thí dụ 3

Tìm tất cả các đa thức $P(x) \in \mathbb{R}[x]$ thỏa mãn $P(x)P(x + 1) = P(x^2 + 2),\;\forall x \in \mathbb{R}$.

**Lời giải.** Nếu $P(x) \equiv c$ thì $c^2 = c \Rightarrow P(x) \equiv 0$ hoặc $P(x) \equiv 1$. Xét $\deg P = n \ge 1$. Nếu $n$ lẻ thì $P$ có nghiệm thực $x_0$, kéo theo dãy tăng thực sự $x_{n+1} = x_n^2 + 2$ toàn là nghiệm của $P$ (vô lí). Do đó $n = 2m$ ($m \in \mathbb{N}^*$) và hệ số cao nhất của $P$ bằng $1$.

Nhận thấy $x^2 - x + 2$ là một nghiệm đa thức bậc $2$; đặt $P(x) = (x^2 - x + 2)^m + Q(x)$ với $\deg Q = q < 2m$. Thay vào phương trình ban đầu:

$$(x^2 + x + 2)^m Q(x) + (x^2 - x + 2)^m Q(x + 1) + Q(x)Q(x + 1) = Q(x^2 + 2).$$

Nếu $Q(x) \not\equiv c$ thì so sánh bậc hai vế dẫn tới $q \ge 2m$ (vô lí). Do đó $Q(x) \equiv c$, thay lại được $c = 0$. Vậy $P(x) \equiv 0$, $P(x) \equiv 1$, hoặc $P(x) = (x^2 - x + 2)^m$ ($m \in \mathbb{N}^*$).

## Thí dụ 4

Tìm tất cả các đa thức $P(x) \in \mathbb{R}[x]$ thỏa mãn $P(x)P(x + 1) = P(x^2 + x + 1),\;\forall x \in \mathbb{R}$.

**Lời giải.** Trường hợp hằng cho $P(x) \equiv 0$ hoặc $P(x) \equiv 1$. Với $\deg P = n \ge 1$, nếu $n$ lẻ thì $P$ có nghiệm thực $x_0$, sinh ra dãy tăng thực sự $\alpha_1 = x_0$, $\alpha_{n+1} = \alpha_n^2 + \alpha_n + 1$ gồm vô số nghiệm của $P$ (vô lí). Vậy $n = 2m$; đặt $P(x) = Q(x) + (x^2 + 1)^m$ và so sánh bậc hai vế thu được $Q \equiv 0$. Kết luận: $P(x) \equiv 0$, $P(x) \equiv 1$, hoặc $P(x) = (x^2 + 1)^m$ ($m \in \mathbb{N}^*$).

## Thí dụ 5

Tìm tất cả các đa thức $P(x) \in \mathbb{R}[x]$ thỏa mãn $P(x)P(2x^2) = P(2x^3 + x),\;\forall x \in \mathbb{R}$.

**Lời giải.** Các đa thức hằng là $P(x) \equiv 0, 1$. Nếu $\deg P = n \ge 1$ lẻ, nghiệm thực $x_0$ sinh ra dãy $\alpha_1 = x_0$, $\alpha_{n+1} = 2\alpha_n^3 + \alpha_n$ vô hạn nghiệm (vô lí, lưu ý nếu $x_0 = 0$ thì xử lí riêng bằng $x \neq 0$ hoặc xét nhân tử $x$). Với $n = 2m$, đặt $P(x) = Q(x) + (x^2 + 1)^m$ ($\deg Q < 2m$) và so sánh bậc suy ra $P(x) = (x^2 + 1)^m$ ($m \in \mathbb{N}^*$).

## Thí dụ 6

Tìm tất cả các đa thức $P(x) \in \mathbb{R}[x]$ thỏa mãn $P(x)P(2x^2) = P(x^3 + x),\;\forall x \in \mathbb{R}$.

**Lời giải.** Các đa thức hằng là $P \equiv 0, 1$. Giả sử $\deg P = n \ge 1$, $P(x) = a_0 x^n + \dots + a_n$. Cho $x = 0 \Rightarrow a_n \in \{0, 1\}$. Nếu $a_n = 0$ thì viết $P(x) = x^m Q(x)$ ($Q(0) \neq 0$); thay vào phương trình được $(2x^2)^m Q(x)Q(2x^2) = (x^2 + 1)^m Q(x^3 + x) \Rightarrow Q(0) = 0$ (vô lí). Vậy $a_n = 1$, và đồng nhất hệ số cao nhất cho $a_0 = \dfrac{1}{2^n}$.

Nếu $P$ có nghiệm thực $x_0 \neq 0$ thì dãy $\alpha_1 = x_0$, $\alpha_{n+1} = \alpha_n^3 + \alpha_n$ đơn điệu ngặt cho vô số nghiệm thực (vô lí). Vậy $P$ chỉ có nghiệm phức $z_1, \dots, z_n$ với $\prod |z_i| = 2^n$, nên tồn tại $z_k$ với $|z_k| \ge 2$. Khi đó $|z_k^2 + 1| \ge |z_k|^2 - 1 \ge 3 \Rightarrow |z_k^3 + z_k| > |z_k|$, tạo thành dãy vô hạn nghiệm phức có môđun tăng ngặt (vô lí). Vậy chỉ có $P(x) \equiv 0$ và $P(x) \equiv 1$.

## Thí dụ 7

Tìm tất cả các đa thức $P(x) \in \mathbb{R}[x]$ thỏa mãn $P(0) = 0$ và $P(x^2 - x + 1) = (P(x))^2 - P(x) + 1,\;\forall x \in \mathbb{R}$.

**Lời giải.** Thay $x$ bởi $1 - x$ suy ra $(P(x))^2 - P(x) + 1 = (P(1-x))^2 - P(1-x) + 1 \Leftrightarrow (P(1-x) + P(x) - 1)(P(1-x) - P(x)) = 0$. Do đó hoặc $P(1-x) + P(x) - 1 \equiv 0$, hoặc $P(1-x) - P(x) \equiv 0$. Cho $x = 0$ được $P(1) = 1 \neq P(0)$, nên $P(1-x) + P(x) = 1\;\forall x \in \mathbb{R}$.

Thay $x = \frac{1}{2}$ được $P\!\left(\frac{1}{2}\right) = \frac{1}{2}$. Vì $0 < x < x^2 - x + 1 < 1$ với mọi $x \in (0; 1)$, dãy $x_0 = \frac{1}{2}$, $x_n = x_{n-1}^2 - x_{n-1} + 1$ tăng ngặt trong $(0; 1)$ và thỏa $P(x_n) = x_n\;\forall n \ge 0$. Do đó $P(x) = x\;\forall x \in \mathbb{R}$.

## Thí dụ 8

Xét tập các đa thức $P(x) \in \mathbb{R}[x]$ có bậc lớn hơn $1$ thỏa mãn $P(x^2 - 1) = P(x)P(-x),\;\forall x \in \mathbb{R}$. Tìm trong tập đó đa thức bậc bé nhất có nghiệm lớn nhất.

**Lời giải.** Nếu $x_0$ là nghiệm của $P$ thì $x_0^2 - 1$ cũng là nghiệm. Nếu $x_0 > \dfrac{1 + \sqrt{5}}{2}$ thì $x_0^2 - x_0 - 1 > 0 \Rightarrow x_0^2 - 1 > x_0 > \dfrac{1 + \sqrt{5}}{2}$, sinh ra dãy tăng ngặt vô hạn nghiệm (vô lí). Vậy mọi nghiệm thực đều thỏa $x_0 \le \dfrac{1 + \sqrt{5}}{2}$. Xét $P(x) = x^2 - x - 1$: ta có $P(x^2 - 1) = x^4 - 3x^2 + 1 = P(x)P(-x)$ và $P$ nhận $\dfrac{1 + \sqrt{5}}{2}$ làm nghiệm. Vậy $P(x) = x^2 - x - 1$.

## Thí dụ 9

Chứng minh rằng nếu đa thức $P(x)$ thỏa mãn $P(2x^2 - 1) = \dfrac{(P(x))^2}{2} - 1,\;\forall x \in \mathbb{R}$ thì $P(x)$ là hằng số.

**Lời giải.** Xét dãy $u_1 = 1$, $u_2 = -1$, $u_n = \sqrt{\dfrac{u_{n-1} + 1}{2}}$ ($n \ge 3$). Khi đó $u_n < u_{n+1} < 1$ ($n \ge 2$) và $P(u_n) = \dfrac{(P(u_{n+1}))^2}{2} - 1$. Ta có $P(u_n) \neq 0\;\forall n \ge 1$ (vì nếu $P(u_n) = 0$ thì truy ngược dẫn đến $P(1) \in \mathbb{Q}$, trái với $P(1) = 1 \pm \sqrt{3}$).

Lấy đạo hàm hai vế phương trình hàm: $4xP'(2x^2 - 1) = P(x)P'(x)$. Cho $x = 1$ (do $P(1) \neq 4$) được $P'(u_1) = P'(1) = 0$, suy ra $0 = P'(u_2) = P'(u_3) = \dots$. Do đó $P'(x) \equiv 0$, tức $P(x)$ là đa thức hằng.

## Bài tập

1. Tìm tất cả đa thức $P(x) \in \mathbb{R}[x]$ thỏa mãn $P(0) = 0$ và $P(x^3 + 1) = (P(x))^3 + 1,\;\forall x \in \mathbb{R}$.
2. Tìm tất cả đa thức $P(x) \in \mathbb{R}[x]$ thỏa mãn $P(x)P(x - 1) = P(x^2),\;\forall x \in \mathbb{R}$.
3. Tìm tất cả đa thức $P(x) \in \mathbb{R}[x]$ thỏa mãn $P(x)P(x + 1) = P(x^2 + x),\;\forall x \in \mathbb{R}$.
4. Tìm tất cả đa thức $P(x) \in \mathbb{R}[x]$ thỏa mãn $P(x^3 + 2x)P(x^3 + 2x + 1) = P(x^6 + 4x^4 + 4x^2),\;\forall x \in \mathbb{R}$.
5. Tìm tất cả đa thức $P(x) \in \mathbb{R}[x]$ thỏa mãn $P(x)P(3x^2) = P(3x^3 + x),\;\forall x \in \mathbb{R}$.
6. Tìm tất cả đa thức $P(x) \in \mathbb{R}[x]$ thỏa mãn $P(x)P(2x^2 - 1) = P(x^2)P(2x - 1),\;\forall x \in \mathbb{R}$.
7. Chứng minh không tồn tại đa thức $P(x) \in \mathbb{R}[x]$ bậc $998$ thỏa mãn $(P(x))^2 - 1 = P(x^2 + 1),\;\forall x \in \mathbb{R}$.
8. Cho $P(x), Q(x) \in \mathbb{R}[x]$ thỏa mãn $P(1 + x + Q(x) + (Q(x))^2) = Q(1 + x + P(x) + (P(x))^2),\;\forall x \in \mathbb{R}$. Chứng minh nếu $P(x) = Q(x)$ có nghiệm thực thì $P(x) \equiv Q(x)$.
9. Với mỗi đa thức $P(x) \in \mathbb{R}[x]$, đặt $A_P = \{x \in \mathbb{R} : P(x) = 0\}$. Tìm số phần tử lớn nhất có thể của $A_P$ khi $\deg P \ge 1$ và $P(x^2 - 1) = P(x)P(-x),\;\forall x \in \mathbb{R}$.
10. Tìm tất cả đa thức $P(x) \in \mathbb{C}[x]$ chỉ có nghiệm thực và thỏa mãn $P(x^2 - 1) = P(x)P(-x),\;\forall x \in \mathbb{R}$.
