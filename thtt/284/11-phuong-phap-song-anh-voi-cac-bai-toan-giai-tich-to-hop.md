---
layout: thtt_article
title: "Phương pháp song ánh với các bài toán giải tích tổ hợp"
slug: "11-phuong-phap-song-anh-voi-cac-bai-toan-giai-tich-to-hop"
section: "Tìm hiểu sâu thêm toán học sơ cấp"
author: "Trần Nam Dũng (GV khoa Toán ĐHKHTN, ĐHQG Tp Hồ Chí Minh)"
issue: 284
month: "02"
year: 2001
magazine_pages: "22–23"
pages: "22–23"
lang: vi
permalink: /thtt/284/11-phuong-phap-song-anh-voi-cac-bai-toan-giai-tich-to-hop/
---

*(Tiếp theo số 283)*

Mỗi cách giải một bài toán đều có nét hay riêng. Điểm mạnh của phương pháp song ánh là không chỉ cho lời giải ngắn gọn, độc đáo mà còn có thể vận dụng vào hàng loạt bài toán đếm và chứng minh đẳng thức tổ hợp. Dưới đây là hai ví dụ tiêu biểu cùng các bài tập tự luyện.

**Bài toán 2** *(Vô địch Ucraina 1996)*. *Gọi $M$ là số tất cả các số nguyên dương viết trong hệ thập phân có $n$ chữ số $1$, $n$ chữ số $2$ và không có một chữ số nào khác. Gọi $N$ là số tất cả các số viết trong hệ thập phân có $n$ chữ số, chỉ chứa các chữ số $1, 2, 3, 4$ và có số các chữ số $1$ bằng số các chữ số $2$. Chứng minh rằng $M = N$.*

**Lời giải.** Ta xây dựng một song ánh từ tập hợp thứ hai vào tập hợp thứ nhất như sau: với mỗi số có $n$ chữ số gồm các chữ số $1, 2, 3, 4$ và có số chữ số $1$ bằng số chữ số $2$, ta "nhân đôi" thành số có $2n$ chữ số bằng cách viết liền hai bản sao của số đó cạnh nhau. Sau đó:
- Ở $n$ chữ số đầu: đổi mỗi chữ số $3$ thành $1$, đổi mỗi chữ số $4$ thành $2$.
- Ở $n$ chữ số sau: đổi mỗi chữ số $3$ thành $2$, đổi mỗi chữ số $4$ thành $1$.

Ví dụ với $A = 123412$ ($n = 6$), ta có biến đổi: $123412 \to 123412123412 \to 121212212211$.

Rõ ràng số thu được có đúng $n$ chữ số $1$ và $n$ chữ số $2$, và ánh xạ trên là đơn ánh. Để chứng minh đây là song ánh, ta xây dựng ánh xạ ngược: với một số gồm $n$ chữ số $1$ và $n$ chữ số $2$, ta tách $n$ chữ số đầu và $n$ chữ số cuối đặt song song nhau rồi "cộng" từng vị trí theo quy tắc $1 + 1 = 1$, $2 + 2 = 2$, $1 + 2 = 3$, $2 + 1 = 4$. Khi đó thu được số có $n$ chữ số từ $\{1, 2, 3, 4\}$ với số chữ số $1$ bằng số chữ số $2$. Ví dụ với $B = 112121222211$:
$$\begin{array}{c} 112121 \\ 222211 \\ \hline 332341 \end{array}$$

Như vậy song ánh được thiết lập và $M = N = C_{2n}^n$.

Điều thú vị là nếu đếm trực tiếp $N$ theo số chữ số $1$ (và $2$) là $i \le [n/2]$, ta có $N = \sum_{i=0}^{[n/2]} C_n^i C_{n-i}^i 2^{n-2i}$. Nhờ song ánh trên, ta chứng minh được ngay đẳng thức tổ hợp đẹp:
$$\sum_{i=0}^{[n/2]} C_n^i C_{n-i}^i 2^{n-2i} = C_{2n}^n.$$

**Bài toán 3** *(Đề thi Olympic Toán quốc tế lần thứ 29 – 1987)*. *Gọi $p_n(k)$ là số các hoán vị của tập hợp $\{1, 2, \dots, n\}$ có đúng $k$ điểm cố định. Chứng minh rằng:*
$$\sum_{k=0}^{n} k \cdot p_n(k) = n!.$$

**Lời giải.** Đếm bằng hai cách số cặp $(x, s)$ trong đó $s$ là một hoán vị của $\{1, 2, \dots, n\}$ nhận $x$ làm điểm cố định:
- Đếm theo $x$: với mỗi $x \in \{1, 2, \dots, n\}$, có $(n - 1)!$ hoán vị $s$ giữ cố định $x$, nên tổng số cặp là $n \cdot (n - 1)! = n!$.
- Đếm theo $s$: với mỗi $k$ ($0 \le k \le n$), có $p_n(k)$ hoán vị có đúng $k$ điểm cố định, mỗi hoán vị này đóng góp $k$ cặp $(x, s)$, nên tổng số cặp là $\sum_{k=0}^{n} k \cdot p_n(k)$.

So sánh hai cách đếm ta được điều phải chứng minh.

## Bài tập

**Bài 1** *(Cuộc thi Toán Áo – Ba Lan 1995)*. Câu lạc bộ leo núi gồm $n$ thành viên tổ chức $4$ cuộc leo núi cho các thành viên của mình. Giả sử $E_1, E_2, E_3, E_4$ là các đội tham gia vào các cuộc leo núi này. Có bao nhiêu cách chia đội sao cho điều kiện sau luôn được thỏa mãn: $E_1 \cap E_2 \ne \varnothing$, $E_2 \cap E_3 \ne \varnothing$, $E_3 \cap E_4 \ne \varnothing$?

**Bài 2.** Chứng minh rằng với mọi số nguyên dương $n$ ta có:
$$\sum_{k=1}^{n} k (C_n^k)^2 = n \cdot C_{2n-1}^{n-1}.$$

**Bài 3.** Có $n$ người xếp thành một hàng dọc. Hỏi với một số nguyên dương $k \le [n/2]$ cho trước, có bao nhiêu cách chọn ra $k$ người từ $n$ người trên sao cho không có hai người đứng kề nhau được chọn?
