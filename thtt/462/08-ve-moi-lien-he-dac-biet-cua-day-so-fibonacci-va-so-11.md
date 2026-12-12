---
layout: thtt_article
title: "Về mối liên hệ đặc biệt của dãy số Fibonacci và số 11"
slug: "08-ve-moi-lien-he-dac-biet-cua-day-so-fibonacci-va-so-11"
section: "Bạn đọc tìm tòi"
author: "Phạm Thị Liên (Lớp Cao học Toán 2013 – 2015, ĐH KHTN – ĐHQG Hà Nội)"
issue: 462
month: "12"
year: 2015
magazine_pages: "14–15"
pages: "14–15"
lang: vi
permalink: /thtt/462/08-ve-moi-lien-he-dac-biet-cua-day-so-fibonacci-va-so-11/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/462/photos/header-ban-doc-tim-toi.webp' | relative_url }}" alt="Bạn đọc tìm tòi">
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/462/photos/portrait-fibonacci.webp' | relative_url }}" alt="Fibonacci (1170 - 1240)">
  <figcaption>Fibonacci (1170 – 1240), hay Leonardo of Pisa.</figcaption>
</figure>

Dãy Fibonacci $\{F_n\}_{n=0}^{\infty}$ xuất phát từ bài toán sự sinh sản của một cặp thỏ của nhà toán học thời Trung đại Fibonacci (1170 – 1240): $0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 144, 233, 377, 610, 987, \dots$, được xác định bởi công thức truy hồi:

$$F_n = \begin{cases} 0 & \text{nếu } n = 0, \\ 1 & \text{nếu } n = 1, \\ F_{n-1} + F_{n-2} & \text{nếu } n \ge 2. \end{cases}$$

*(Ghi chú biên tập: bản in gốc ghi nhầm $n = 0$ ở dòng thứ hai thay vì $n = 1$.)*

Bài viết xét hai mối liên hệ đặc biệt giữa dãy Fibonacci và số $11$.

### 1. Mối liên hệ thứ nhất

Ta biết $F_{11} = 89$, và nghịch đảo của $F_{11}$ là

$$\frac{1}{89} = 0{,}01123595505617\dots$$

Sáu chữ số đầu sau dấu phẩy là $0, 1, 1, 2, 3, 5$ — các số Fibonacci liên tiếp nhau; các chữ số tiếp theo lại là tổng của các số Fibonacci liên tiếp viết lệch nhau một hàng (phát hiện của *Jekuthiel Ginsburg*):

$$\begin{aligned}
0{,}0112358\phantom{0000000} \\
+\;\phantom{0{,}011235}13\phantom{000000} \\
+\;\phantom{0{,}0112358}21\phantom{00000} \\
+\;\phantom{0{,}01123580}34\phantom{0000} \\
+\;\phantom{0{,}011235800}55\phantom{000} \\
+\;\phantom{0{,}0112358000}89\phantom{00} \\
+\;\phantom{0{,}0112358000}144\phantom{0} \\
+\;\phantom{0{,}01123580000}233 \\
\hline
= 0{,}01123595505617\dots
\end{aligned}$$

### 2. Mối liên hệ thứ hai

Lấy $10$ số Fibonacci đầu tiên $0, 1, 1, 2, 3, 5, 8, 13, 21, 34$ chia cho $11$ được dãy số dư $0, 1, 1, 2, 3, 5, 8, 2, 10, 1$; lấy $10$ số tiếp theo $55, 89, 144, 233, 377, 610, 987, 1597, 2584, 4181$ chia cho $11$ lại thu đúng dãy số dư $0, 1, 1, 2, 3, 5, 8, 2, 10, 1$, có tổng bằng $33 \;\vdots\; 11$.

Từ đó phát hiện hai tính chất:
- a) Tổng $10$ số Fibonacci liên tiếp chia hết cho $11$.
- b) Khi chia các số của dãy Fibonacci cho $11$ thì được dãy các phần dư vô hạn tuần hoàn chu kỳ $10$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/462/figures/fig-08-fibonacci-mod11.svg' | relative_url }}" alt="Chu kỳ 10 của số dư dãy Fibonacci khi chia cho 11">
  <figcaption>Minh họa chu kỳ tuần hoàn độ dài 10 của dãy số dư Fibonacci khi chia cho 11.</figcaption>
</figure>

Để chứng minh tổng quát, ta thiết lập bổ đề và định lý sau:

**Bổ đề.** *Với mọi số tự nhiên $m, n$ sao cho $1 \le m \le n$, ta đều có $F_n = F_{n-m+1}F_m + F_{n-m}F_{m-1}$.*

**Chứng minh** *(Bằng quy nạp theo $m$).* Với $m = 1$, ta được $F_{n-1+1}F_1 + F_{n-1}F_{1-1} = F_n \cdot 1 + F_{n-1}\cdot 0 = F_n$.

Với $m = 2$, ta được $F_{n-2+1}F_2 + F_{n-2}F_{2-1} = F_{n-1}\cdot 1 + F_{n-2}\cdot 1 = F_{n-1} + F_{n-2} = F_n$.

Giả sử đẳng thức đúng đến $m = k$, tức $F_n = F_{n-k+1}F_k + F_{n-k}F_{k-1}$. Ta cần chứng minh đẳng thức đúng với $m = k + 1$, tức $F_n = F_{n-k}F_{k+1} + F_{n-k-1}F_k$.

Thật vậy, theo định nghĩa số Fibonacci và giả thiết quy nạp:

$$\begin{aligned}
F_{n-k}F_{k+1} + F_{n-k-1}F_k &= F_{n-k}(F_{k-1} + F_k) + F_{n-k-1}F_k \\
&= F_{n-k}F_{k-1} + F_{n-k}F_k + F_{n-k-1}F_k \\
&= F_{n-k}F_{k-1} + F_k(F_{n-k} + F_{n-k-1}) \\
&= F_{n-k}F_{k-1} + F_k F_{n-k+1} = F_n.
\end{aligned}$$

Vậy bổ đề được chứng minh. Chẳng hạn, với $n = 10$ và $m = 7$, ta được $F_4 F_7 + F_3 F_6 = 3\cdot 13 + 2\cdot 8 = 55 = F_{10}$.

**Định lý.** *Với mọi $n \in \mathbb{N}$ và $k = 0, 1, \dots, 9$, ta có $F_{10n+k} \equiv F_k \pmod{11}$.*

**Chứng minh.** Áp dụng bổ đề trên khi thay $n$ bởi $10n + k$ và $m = 10$, ta được

$$F_{10n+k} = F_{10n+k-10+1}F_{10} + F_{10n+k-10}F_{10-1} = F_{10(n-1)+k+1}F_{10} + F_{10(n-1)+k}F_9.$$

Do $F_{10} = 55 = 11\cdot 5$, còn $F_9 = 34 = 11\cdot 3 + 1$, nên $F_{10n+k} \equiv F_{10(n-1)+k} \pmod{11}$.

Tiếp tục thay $n$ bởi $10(n-1)+k$ và $m = 10$, ta được $F_{10(n-1)+k} \equiv F_{10(n-2)+k} \pmod{11}$. Cứ tiếp tục như vậy $n$ lần, ta được

$$F_{10n+k} \equiv F_k \pmod{11} \quad \text{với } k = 0, 1, \dots, 9.$$

Chẳng hạn, với $n = 1$ và $k = 5$, ta được $F_{15} = 610$ và $F_5 = 5$, rõ ràng $F_{15} \equiv F_5 \pmod{11}$.

**Hệ quả.**
- a) Khi chia các số của dãy Fibonacci cho $11$ ta được một dãy vô hạn tuần hoàn các phần dư chu kỳ $10$.
- b) Tổng các phần dư của $10$ số Fibonacci liên tiếp khi chia cho $11$ là một số không đổi và bằng $33$.
- c) Tổng $10$ số Fibonacci liên tiếp thì chia hết cho $11$.

**Chứng minh.**
- a) Mười số Fibonacci đầu tiên $F_0, F_1, \dots, F_9$ khi chia cho $11$ có phần dư $0, 1, 1, 2, 3, 5, 8, 2, 10, 1$. Theo Định lý trên, mỗi nhóm $10$ số liên tiếp tiếp theo đều có cùng dãy số dư này, nên dãy số dư tuần hoàn chu kỳ $10$.
- b) Trong dãy tuần hoàn $0, 1, 1, 2, 3, 5, 8, 2, 10, 1, 0, 1, 1, 2, 3, 5, 8, 2, 10, 1, \dots$, tổng $10$ số liên tiếp bất kỳ đều gồm trọn vẹn một chu kỳ và bằng $33$.
- c) Vì tổng $10$ số dư của $10$ số Fibonacci liên tiếp khi chia cho $11$ bằng $33 \;\vdots\; 11$, nên tổng $10$ số Fibonacci liên tiếp chia hết cho $11$.
