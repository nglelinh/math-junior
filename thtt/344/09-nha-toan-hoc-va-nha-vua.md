---
layout: thtt_article
title: "Nhà toán học và nhà vua"
slug: "09-nha-toan-hoc-va-nha-vua"
section: "Bạn có biết?"
author: "Phạm Huy Thông (Hà Nội, dựa theo bài của G.W. Walker)"
issue: 344
month: "02"
year: 2006
magazine_pages: "13"
pages: "13"
lang: vi
permalink: /thtt/344/09-nha-toan-hoc-va-nha-vua/
---

Một hôm, nhà toán học làm việc trong triều đình, sau khi nhận được lương, liền chia số tiền lương ra 9 phần (không bằng nhau) rồi xếp vào 9 ô thành một ma phương bậc 3 (bảng $3 \times 3$ sao cho tổng ba số ở mỗi hàng, mỗi cột và mỗi đường chéo bằng nhau). Nhà vua đi qua, vốn là người thích toán, sau khi nhẩm tính số tiền đã xếp ở mỗi ô, tỏ lời khen ngợi nhà toán học đã khéo xếp số tiền thành một ma phương, nhưng nhà vua cũng tỏ ý lấy làm tiếc rằng trong ma phương không có số nào là số nguyên tố.

Nhà toán học tâu với nhà vua rằng nếu nhà vua cho tăng thêm $9$ lia, mỗi ô thêm $1$ lia (lia là đơn vị tiền Italia) thì cả 9 ô sẽ đều là số nguyên tố. Nhà vua tính thử thấy đúng như vậy, liền đồng ý tăng lương cho nhà toán học.

Vừa lúc ấy chàng hề đi đến. Biết chuyện, anh chàng liền lấy bớt đi mỗi ô $1$ lia ở bảng ban đầu thì cả 9 ô cũng là các số nguyên tố.

**Hỏi lương nhà toán học là bao nhiêu lia?**

### Lời giải

Kí hiệu $a_{ij}$ là số hạng của ma phương ở dòng thứ $i$ và cột thứ $j$ ($1 \le i \le 3, 1 \le j \le 3$). Ta có $a_{22} = \dfrac{1}{3}$ hằng số ma phương *(bản in ghi nhầm là $a_{33}$)*. Nhận xét: để $a_{ij}$ là số nguyên tố thì nó phải là số lẻ và không tận cùng là $5$. Do đó với ma phương mà chàng hề đã lấy đi $9$ lia thì $a_{ij}$ chỉ có thể tận cùng là $1$, $7$ hoặc $9$. Ma phương đó có các số hạng là các số nguyên tố có chữ số tận cùng dạng như sau (sai khác một phép quay nào đó với tâm ở ô chính giữa):

$$\begin{matrix} 1 & 7 & 9 \\ 7 & 9 & 1 \\ 9 & 1 & 7 \end{matrix}$$

Trong $2000$ số tự nhiên đầu tiên có $61$ cặp số nguyên tố sinh đôi. Có $10$ giá trị $2P$ ($P$ là số nguyên tố và $2P$ có thể tách thành 4 cặp số nguyên tố khác nhau) là $298, 838, 1318, 1618, 1762, 2038, 2098, 2122, 2182, 2638$.

Nghiệm nhỏ nhất phù hợp với yêu cầu của đề bài là:

$$\begin{matrix} 192 & 18 & 240 \\ 198 & 150 & 102 \\ 60 & 282 & 108 \end{matrix}$$

- Bớt $1$ ở mỗi ô được ma phương nguyên tố: $\begin{pmatrix} 191 & 17 & 239 \\ 197 & 149 & 101 \\ 59 & 281 & 107 \end{pmatrix}$.
- Thêm $1$ ở mỗi ô được ma phương nguyên tố: $\begin{pmatrix} 193 & 19 & 241 \\ 199 & 151 & 103 \\ 61 & 283 & 109 \end{pmatrix}$.

Lương nhà toán học tương ứng là $9 \times 150 = 1350$ (lia).

Có thể kể thêm 2 nghiệm khác:

$$\begin{pmatrix} 2088 & 1302 & 4800 \\ 5442 & 2730 & 18 \\ 660 & 4158 & 3372 \end{pmatrix} \text{ (lương } 24570\text{)} \qquad \text{và} \qquad \begin{pmatrix} 6198 & 5502 & 3330 \\ 2142 & 5010 & 7878 \\ 6690 & 4518 & 3822 \end{pmatrix} \text{ (lương } 45090\text{).}$$
