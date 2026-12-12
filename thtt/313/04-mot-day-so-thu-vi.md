---
layout: thtt_article
title: "Một dãy số thú vị"
slug: "04-mot-day-so-thu-vi"
section: "Tìm hiểu sâu thêm toán học sơ cấp"
author: "Nguyễn Trọng Tuấn (GV THPT Hùng Vương, Pleiku, Gia Lai)"
issue: 313
month: "07"
year: 2003
magazine_pages: "5, tiếp tr. 4"
pages: "5, tiếp tr. 4"
lang: vi
permalink: /thtt/313/04-mot-day-so-thu-vi/
---

Ta xét hai bài toán sau đây:

**Bài toán 1.** *Cho hàm $f(n)$ xác định trên tập hợp các số nguyên dương và nhận giá trị trên tập hợp các số nguyên không âm thỏa mãn các điều kiện sau: $f(2) = 0$, $f(3) > 0$, $f(9999) = 3333$ và với mỗi cặp số $m, n$ thì $f(m+n) - f(m) - f(n) = r$ với $r$ bằng $0$ hoặc $1$. Tính $f(1982)$.* (Olympic Toán Quốc tế 1982)

**Bài toán 2.** *Giả sử dãy số nguyên không âm $a_1, a_2, \dots, a_{1997}$ thỏa mãn điều kiện $a_m + a_n \le a_{m+n} \le a_m + a_n + 1$ với mỗi cặp số $m, n$ mà $m + n \le 1997$. Chứng minh rằng tồn tại số thực $x$ sao cho $a_n = [nx]$ với mỗi $n$ mà $1 \le n \le 1997$ ($[x]$ là số nguyên lớn nhất $\le x$).* (Olympic Toán Hoa Kỳ 1997)

Cả hai bài toán trên đều đề cập đến một dãy số nguyên không âm $(a_n)$ ($n = 1, 2, \dots$) thỏa mãn bất đẳng thức:
$$a_m + a_n \le a_{m+n} \le a_m + a_n + 1 \qquad (*)$$
với mỗi cặp số $m, n$. Lời giải của bài toán 1 đã được trình bày trong nhiều quyển sách, chẳng hạn *"Thi vô địch toán quốc tế"* của thầy Lê Hải Châu hoặc *"40 năm Olympic toán học quốc tế"* của PGS.TS Vũ Dương Thụy và ThS. Nguyễn Văn Nho. Lời giải trong quyển sách thứ nhất đã dựa vào giả thiết để tính trực tiếp $f(1982)$. Còn lời giải trong quyển sách thứ hai đã chứng minh rằng với $n \le 9999$ thì $f(n) = \left[\dfrac{n}{3}\right]$. Bài toán 2 đã nêu ra một tính chất đặc sắc của dãy số thỏa mãn $(*)$. Rõ ràng bài toán 2 tổng quát hơn bài toán 1 và nếu tìm ra lời giải của bài toán 2 thì áp dụng nó giải được bài toán 1.

**Lời giải bài toán 2.** Từ điều kiện $a_n = [nx]$ suy ra $a_n \le nx < a_n + 1 \iff \dfrac{a_n}{n} \le x < \dfrac{a_n + 1}{n}$.

Điều này gợi ý ta đặt
$$c = \max\left\{\frac{a_n}{n},\ 1 \le n \le 1997\right\}, \qquad b = \min\left\{\frac{a_n + 1}{n},\ 1 \le n \le 1997\right\}$$
và cần chứng tỏ rằng tồn tại số thực $x$ trong khoảng $[c, b)$, nghĩa là cần chứng minh $c < b$.

Gọi $k, m$ với $1 \le k \le 1997$, $1 \le m \le 1997$ là các số nguyên dương nhỏ nhất sao cho $c = \dfrac{a_k}{k}$ và $b = \dfrac{a_m + 1}{m}$. Từ đó có:
$$kc = a_k \text{ và } a_p < pc \text{ với } 1 \le p \le k - 1 \qquad (1)$$
$$mb = a_m + 1 \text{ và } qb < a_q + 1 \text{ với } 1 \le q \le m - 1 \qquad (2)$$

Sử dụng $(*)$, $(1)$, $(2)$ để xét 3 trường hợp sau đối với $k$ và $m$:
1. Nếu $k = m$ thì $kc = a_k < a_k + 1 = kb \Rightarrow c < b$.
2. Nếu $k < m$, đặt $m = k + q$ với $1 \le q \le m - 1$. Ta có $mb = a_m + 1 \ge a_k + a_q + 1 > a_k + qb$ nên $kc = a_k < mb - qb = (m - q)b = kb \Rightarrow c < b$.
3. Nếu $k > m$, đặt $k = m + p$ với $1 \le p \le k - 1$. Ta có $kc = a_k \le a_m + a_p + 1 < a_m + pc + 1 = mb + pc$ nên $mc = (k - p)c < mb \Rightarrow c < b$.

Vậy trong mọi trường hợp đều có $c < b$. Do đó tồn tại số thực $x$ sao cho $c \le x < b$, suy ra dãy số $a_n = [nx]$ thỏa mãn đề bài.

Chú ý rằng bài toán 2 vẫn đúng nếu thay $1997$ bởi số nguyên lớn hơn $2$.

**Từ bài toán 2 suy ra lời giải bài toán 1 như sau:**

Xét dãy $f(n) = a_n$ với $n = 1, 2, 3, \dots$, thỏa mãn điều kiện bài toán 1 thì cũng thỏa mãn điều kiện $(*)$ của bài toán 2, cho nên tồn tại số thực $x$ sao cho $a_n = [nx]$ với $n = 1, 2, 3, \dots, 9999, \dots$. Từ $f(9999) = 3333$ có $[9999x] = 3333 \Rightarrow 3333 \le 9999x < 3334 \Rightarrow \dfrac{1}{3} \le x < \dfrac{3334}{9999}$. Vì vậy
$$\frac{1982}{3} \le 1982x < \frac{3334 \cdot 1982}{9999} \Rightarrow 660 < 1982x < 661 \Rightarrow f(1982) = [1982x] = 660.$$

Như thế ta đã giải được bài toán 1 mà không cần dùng đến giả thiết $f(2) = 0$ và $f(3) > 0$. Các giả thiết này có thể chứng minh được bằng các cách sau:

**Cách 1.** Dựa vào kết quả bài toán 2, ta có:
$$\frac{2}{3} \le 2x < \frac{6668}{9999} < 1 \Rightarrow f(2) = [2x] = 0$$
$$1 \le 3x < \frac{10002}{9999} < 2 \Rightarrow f(3) = [3x] = 1$$

**Cách 2.** Chứng minh trực tiếp từ:
$$f(m+n) = f(m) + f(n) + r \text{ với } r \in \{0, 1\} \qquad (3)$$
và
$$f(9999) = 3333 \qquad (4)$$
Đặt $f(1) = a$. Từ $(3)$ có $f(2) = 2f(1) + r_2 = 2a + r_2$.
- Nếu $a \ge 1$ thì $f(2) \ge 2a \ge 2$. Có $f(3) = f(2) + f(1) + r_3 \ge 3a \ge 3$. Bằng phương pháp quy nạp dẫn đến $f(n) \ge n$ với $n \ge 2$, trái với $(4)$. Suy ra $f(1) = a = 0$.
- Lúc đó $f(2) = r_2$. Nếu $r_2 \ne 0$ thì $r_2 = 1 \Rightarrow f(2) = 1$. Có $f(3) = f(2) + f(1) + r_3 = 1 + r_3$. Từ $f(1) + f(3) + r_4 = f(4) = 2f(2) + r_4$ suy ra $1 + r_3 = 2 \Rightarrow r_3 = 1 \Rightarrow f(3) = 2 \Rightarrow f(4) \ge 2$ và $f(5) \ge 3$. Bằng phương pháp quy nạp dẫn đến $f(2n+1) \ge n + 1$, trái với $(4)$. Suy ra $f(2) = r_2 = 0$.
- Lúc đó $f(3) = f(1) + f(2) + r_3 = r_3$. Nếu $r_3 = 0$ thì $f(3) = 0$, $f(4) = f(1) + f(3) + r_4 \le 1$, $f(5) = f(2) + f(3) + r_5 \le 1$, $f(6) = 2f(3) + r_6 \le 1$. Bằng phương pháp quy nạp suy ra $f(3n + t) \le n$ với $1 \le t \le 3$ và mọi $n = 0, 1, 2, \dots$, trái với $(4)$. Suy ra $f(3) = r_3 = 1$ là số dương.

Xin mời các bạn tìm ra những tính chất khác của dãy số thú vị này.
