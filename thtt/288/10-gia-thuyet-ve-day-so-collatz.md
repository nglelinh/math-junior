---
layout: thtt_article
title: "Giả thuyết về dãy số Collatz"
slug: "10-gia-thuyet-ve-day-so-collatz"
section: "Bạn có biết"
author: "Phạm Thành Luân (Tp Hồ Chí Minh)"
issue: 288
month: "06"
year: 2001
magazine_pages: "13"
pages: "13"
lang: vi
permalink: /thtt/288/10-gia-thuyet-ve-day-so-collatz/
---

Dãy số Collatz được xác định như sau: Số hạng đầu $u_0$ là số tự nhiên $\ne 0$ bất kì,
$$u_{n+1} = \begin{cases} 3u_n + 1 & \text{nếu } u_n \text{ là số lẻ} \\[4pt] \dfrac{u_n}{2} & \text{nếu } u_n \text{ là số chẵn.} \end{cases}$$

**Ví dụ:** Cho $u_0 = 1$, ta có dãy số: $1, \mathbf{4, 2, 1}, \dots$

Cho $u_0$ một giá trị khác, ta có các dãy số tương ứng như sau:
- $u_0 = 2$ có dãy $2, 1, \mathbf{4, 2, 1}, \dots$
- $u_0 = 3$ có dãy $3, 10, 5, 16, 8, \mathbf{4, 2, 1}, \dots$
- $u_0 = 4$ có dãy $\mathbf{4, 2, 1}, \dots$
- $u_0 = 5$ có dãy $5, 16, 8, \mathbf{4, 2, 1}, \dots$
- $u_0 = 9$ có dãy $9, 28, 14, 7, 22, 11, 34, 17, 52, 26, 13, 40, 20, 10, 5, 16, 8, \mathbf{4, 2, 1}, \dots$

Điều đáng chú ý là với một giá trị $u_0$ cho trước, đến một lúc nào đó *trong dãy Collatz sẽ xuất hiện một số hạng bằng $4$, và lúc đó ta có chu kì gồm $3$ số $\mathbf{4, 2, 1}$.*

Bạn hãy thử kiểm tra lại xem sao! Ví dụ với $u_0 = 123$, ta có $u_{45} = 4$, còn với $u_0 = 10635$, ta có $u_{215} = 4$.

Nếu biết lập trình, bạn dễ dàng viết được một chương trình để tìm dãy số Collatz theo $u_0$ cho trước và tìm ra nhanh chóng các kết quả đó. Dùng máy tính, người ta đã thấy rằng tính chất lí thú nói trên của dãy Collatz đúng với mọi $u_0 < 3 \cdot 10^{12}$. Nhưng chứng minh điều đó với mọi số tự nhiên $u_0 \ne 0$ là một bài toán chưa có lời giải.
