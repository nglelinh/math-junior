---
layout: thtt_article
title: "Một bài toán tổng quát"
slug: "07-mot-bai-toan-tong-quat"
section: "Bạn đọc tìm tòi"
author: "Dương Quốc Việt"
issue: 124
month: "3–4"
year: 1982
magazine_pages: "15–16"
lang: vi
permalink: /thtt/124/07-mot-bai-toan-tong-quat/
---

Ở số báo 96 (1977), trong bài «Cái phong phú của một bài toán», các tác giả của nó đã tổng quát hóa bài toán «chứng minh $1/2 + 1/3 + \dots + 1/15$ không là một số nguyên» và đưa đến bài toán «chứng minh $1/2 + 1/3 + \dots + 1/n$ không là một số nguyên» với ba lời giải.

Đây là một bài toán không đơn giản!

Sau khi phân tích kỹ các lời giải, tôi nhận thấy có thể đi đến một bài toán tổng quát hơn mà nội dung của nó được phát biểu dưới dạng một định lý sau đây.

**Định lí.** *Nếu $A = \{u_1, u_2, \dots, u_n, \dots\}$ là một tập hợp những số tự nhiên lớn hơn $1$, đánh số theo thứ tự tăng dần, thỏa mãn hai tính chất:*

1) *$a \in A$, $b \in A$ thì $ab \in A$;*  
2) *$a \in A$, $b$ là số tự nhiên lớn hơn $1$ và $ab \in A$ thì $b \in A$;*

*thì $\dfrac{1}{u_1} + \dfrac{1}{u_2} + \dots + \dfrac{1}{u_n}$ không là một số nguyên.*

*Chứng minh.* Từ tính chất của số tự nhiên: «Nếu $a$ là một số tự nhiên cho trước khác $1$ thì mọi số tự nhiên đều được qui về dạng $a^l \cdot m$, $m$ không chia hết cho $a$», ta suy ra mọi số thuộc $A$ đều có thể viết dưới dạng $u_1^l \cdot m$, $m$ không chia hết cho $u_1$. Mặt khác, theo tính chất 1) của tập hợp $A$ thì $u_1^l \in A$. Vì $u_1^l \cdot m$ cũng thuộc $A$ nên theo tính chất 2) ta có $m \in A$ (khi $m > 1$). Do đó mọi số thuộc $A$ đều được qui về dạng $u_1^l \cdot m$, với $m \in A$ (hoặc $m = 1$) và $m$ không chia hết cho $u_1$.

Gọi $M$ là tập hợp tất cả các số dạng $u_1^k$ mà không vượt quá $u_n$. Rõ ràng bao giờ cũng tồn tại $u_1^{k_0}$ là số lớn nhất trong các số thuộc $M$. Ta sẽ chứng minh: mọi số của tập hợp $A$ khi qui về dạng $u_1^p \cdot q$ ($q$ không chia hết cho $u_1$) mà $u_1^p \cdot q \ne u_1^{k_0}$ (và $u_1^p \cdot q \le u_n$) thì $p < k_0$.

Thật vậy, giả sử $p \ge k_0$ thì:

— Nếu $q = 1$ thì $u_1^p \ge u_1^{k_0} \Rightarrow u_1^p > u_1^{k_0}$ (do $u_1^p \cdot q \ne u_1^{k_0}$), mâu thuẫn với tính chất của $u_1^{k_0}$.

— Nếu $q > 1$ thì vì $q \in A$ và $q$ không chia hết cho $u_1$ nên $q > u_1$. Khi đó $u \ge u_1^p \cdot q > u_1^{p+1} > u_1^{k_0}$, lại mâu thuẫn.

Giả sử $u_i = u_1^{k_0}$ và giả sử $S = \dfrac{1}{u_1} + \dfrac{1}{u_2} + \dots + \dfrac{1}{u_n}$ là một số nguyên. Rõ ràng là

$$\frac{S\, u_1^{k_0} - 1}{u_1^{k_0}} = S - \frac{1}{u_1^{k_0}} = S - \frac{1}{u_i} = \frac{1}{u_1} + \dots + \frac{1}{u_{i-1}} + \frac{1}{u_{i+1}} + \dots + \frac{1}{u_n}.$$

Phân số $\dfrac{S\, u_1^{k_0} - 1}{u_1^{k_0}}$ là phân số tối giản.

Còn tổng $\dfrac{1}{u_1} + \dots + \dfrac{1}{u_{i-1}} + \dfrac{1}{u_{i+1}} + \dots + \dfrac{1}{u_n}$ bằng một phân số có mẫu số là BSCNN của các số $u_1, \dots, u_{i-1}, u_{i+1}, \dots, u_n$ và theo chứng minh trên về tính chất của những số này suy ra BSCNN của chúng có dạng $u_1^m \cdot q$, $m < k_0$ (với $q$ không chia hết cho $u_1$). Do đó phân số biểu diễn tổng là $\dfrac{Z}{u_1^m \cdot q}$, $Z$ là số nguyên nào đó. Vì $\dfrac{S\, u_1^{k_0} - 1}{u_1^{k_0}}$ là phân số tối giản nên

$$u_1^m \cdot q \mathrel{\vdots} u_1^{k_0} \Rightarrow m \ge k_0,$$

mâu thuẫn! Định lí được chứng minh.

Áp dụng định lí trên ta chứng minh được tức khắc bài toán đặt ra ở trên. Thật thế, tập $A = \{2, 3, \dots\}$ hiển nhiên có hai tính chất 1) và 2) nói trên. Do đó $\dfrac{1}{2} + \dfrac{1}{3} + \dots + \dfrac{1}{n}$ không nguyên.

Các tổng sau đây cũng đều không nguyên:

1) $\dfrac{1}{3} + \dfrac{1}{5} + \dots + \dfrac{1}{2n + 1}$;  
2) $\dfrac{1}{5} + \dfrac{1}{9} + \dots + \dfrac{1}{4n + 1}$;  
3) $\dfrac{1}{a + 1} + \dfrac{1}{2a + 1} + \dots + \dfrac{1}{na + 1}$;  
4) $\dfrac{1}{a + 5} + \dfrac{1}{2a + 5} + \dots + \dfrac{1}{na + 5}$ *(với $a$ chia hết cho $5$, hoặc theo dạng $ka + 1$)*.

Chẳng hạn ta chứng minh tổng thứ hai không là số nguyên: Tập $A$ ở đây là tập các số tự nhiên dạng $4k + 1$ ($k \ge 1$).

— Tính chất 1) của $A$ nghiệm đúng vì tích hai số có dạng $4k + 1$ là số có dạng $4k + 1$.

— Tính chất 2) nghiệm đúng vì nếu $a$ có dạng $4k + 1$, $b$ không có dạng $4k + 1$ thì tích $ab$ không có dạng $4k + 1$, suy ra nếu $a$ và $ab$ có dạng $4k + 1$ thì $b$ có dạng $4k + 1$.

Các giả thiết của định lí được thỏa mãn, bài toán được chứng minh.

*DƯƠNG QUỐC VIỆT*
