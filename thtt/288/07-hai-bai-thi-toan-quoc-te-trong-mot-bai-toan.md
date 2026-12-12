---
layout: thtt_article
title: "Hai bài thi toán quốc tế trong một bài toán"
slug: "07-hai-bai-thi-toan-quoc-te-trong-mot-bai-toan"
section: "Tìm hiểu sâu thêm toán học sơ cấp"
author: "Đặng Hùng Thắng (ĐHKHTN, ĐHQG Hà Nội)"
issue: 288
month: "06"
year: 2001
magazine_pages: "10"
pages: "10"
lang: vi
permalink: /thtt/288/07-hai-bai-thi-toan-quoc-te-trong-mot-bai-toan/
---

Đa số các bài toán trong kì thi Toán Quốc tế (IMO) là các bài toán hay chứa đựng những ý tứ toán học khá sâu sắc, thách thức khả năng sáng tạo của thí sinh. Các bài toán này đã trải qua một quá trình sàng lọc cẩn thận gắt gao trước khi được lựa chọn. Từ các bài toán đó nếu chịu khó đào sâu suy nghĩ ta có thể phát hiện ra các vấn đề mới, các bài toán mới lí thú. Các bài toán IMO thực sự là một mỏ vàng quý giá để các bạn đào bới khai thác, tập dượt sáng tạo đấy. Trên tạp chí THTT của ta và trên một số tạp chí quốc tế khác đã đăng một số kết quả nghiên cứu, nảy sinh từ việc phát triển và đào sâu các bài toán IMO. Trong bài viết này tôi muốn trình bày một bài toán mới, được hình thành trên cơ sở hai bài toán IMO và rồi lại bao lấy cả hai bài toán IMO này.

Trong kì thi IMO lần thứ 31 (năm 1990) tại Bắc Kinh có bài toán số học như sau:

**Bài toán A** *(Rumani đề nghị).* *Tìm tất cả các số nguyên dương $n > 1$ có tính chất:*
$$2^n + 1 \text{ chia hết cho } n^2. \qquad (1)$$
Đội tuyển Việt Nam năm ấy bị hạ gục bởi bài toán này, điểm trung bình của đội chỉ có $1{,}33/7$.

Đến kì thi IMO lần thứ 40 (năm 1999) tại Rumani có bài toán số học sau:

**Bài toán B** *(Đài Loan đề nghị).* *Tìm tất cả các cặp số nguyên dương $(n, p)$ trong đó $n > 1$, $p$ là số nguyên tố sao cho:*
$$n \le 2p \qquad (2)$$
*và*
$$(p - 1)^n + 1 \text{ chia hết cho } n^{p - 1}. \qquad (3)$$
Đội tuyển Việt Nam có điểm trung bình ở bài này là $5{,}33/7$.

Các bạn có thể thấy ngay rằng $(1)$ là trường hợp riêng của $(3)$ ứng với $p = 3$. Nhưng bài toán B không phải là bài toán tổng quát của bài toán A vì nó có thêm điều kiện $(2)$. Điều kiện $(2)$ là khá giả tạo làm bài toán kém hay đi. Vậy thì tại sao ta không bỏ điều kiện $(2)$ đi để được bài toán sau đây.

**Bài toán C.** *Tìm tất cả các cặp số nguyên dương $(n, p)$ trong đó $n > 1$, $p$ là số nguyên tố sao cho $(p - 1)^n + 1$ chia hết cho $n^{p - 1}$.*

Rõ ràng bài toán C này khá đẹp và chứa đựng cả hai bài toán A và bài toán B như một trường hợp riêng. Nhưng liệu có giải được nó không? Phải chăng tác giả của bài toán B lúc đầu đã đặt ra bài toán C nhưng không giải được nên phải thêm vào điều kiện $(2)$ để giải được nó? Rất tiếc là tôi không biết được ai là tác giả bài toán này để viết thư trao đổi. Sau một vài giờ suy nghĩ, tôi có được lời giải của bài toán C như sau:

## Lời giải bài toán C

**Bước 1.** Nếu $p = 2$ thì hiển nhiên $n = 2$. Xét $p > 2$. Ta chứng minh $n$ chia hết cho $p$. Gọi $q$ là ước nguyên tố bé nhất của $n$. Ta có $(p - 1)^n \equiv -1 \pmod{q} \Rightarrow (1 - p)^n \equiv 1 \pmod{q}$ vì $n$ lẻ. Gọi $h$ là số mũ nhỏ nhất của $1 - p$ trong đồng dư thức trên. Khi đó dễ chứng minh rằng $h \mid (q - 1)$ và $h \mid n$. Vì $q$ là ước nguyên tố bé nhất của $n$ nên suy ra $h = 1$. Vậy $1 - p \equiv 1 \pmod{q} \Rightarrow p \equiv 0 \pmod{q} \Rightarrow p = q$. Vậy $p \mid n$.

Đến đây ta dễ dàng suy ra lời giải bài toán B. Thật vậy vì $p \mid n$ và $n \le 2p$, $n$ lẻ nên $n = p$. Ta có
$$(p - 1)^p + 1 = p^p - \dots + \frac{p(p - 1)}{2}p^2 - p^2 + p^2$$
chỉ chia hết cho $p^2$ mà không chia hết cho $p^3$. Do đó ta có $p - 1 = 2$ hay $n = p = 3$.

**Bước 2.** Ta chứng minh $p = 3$, $n = 3q$, $(q, 3) = 1$. Theo bước 1 ta có $n = p^k q$, $(p, q) = 1$, $k \ge 1$. Ta chỉ ra $(p - 1)^{p^k q} + 1 = p^{k+1} m$ với $(m, p) = 1$.

Chứng minh quy nạp theo $k$.
- Với $k = 1$ khẳng định đúng. Thật vậy đặt $A = (p - 1)^p$, ta có
$$A + 1 = p^p - \dots + \frac{p(p - 1)}{2}p^2$$
chia hết cho $p^2$ và không chia hết cho $p^3$. Khi đó
$$(p - 1)^{pq} + 1 = A^q + 1 = (A + 1)(A^{q-1} - \dots - A + 1) = (A + 1)B.$$
Vì $A \equiv -1 \pmod{p} \Rightarrow B \equiv q \not\equiv 0 \pmod{p}$. Vậy $A^q + 1$ chia hết cho $p^2$ và không chia hết cho $p^3$.
- Giả sử khẳng định đúng với $k$, tức là $(p - 1)^{p^k q} + 1 = p^{k+1} m$, với $(m, p) = 1$. Đặt $a = (p - 1)^{p^k q}$. Ta có:
$$(p - 1)^{p^{k+1} q} + 1 = a^p + 1 = (a + 1)C = p^{k+1} m C, \qquad (4)$$
trong đó $C = a^{p-1} - \dots + 1$. Theo trên $a \equiv -1 \pmod{p^{k+1}} \Rightarrow a \equiv -1 \pmod{p^2}$. Vậy $C \equiv p \pmod{p^2}$ hay $C$ chia hết cho $p$ mà không chia hết cho $p^2$. Kết hợp điều này với $(4)$ ta có điều phải chứng minh.

Vậy $k + 1 \ge (p - 1)k \Rightarrow 1 \ge (p - 2)k \Rightarrow p = 3,\; k = 1$.

**Bước cuối.** Ta chứng minh $n = 3$. Theo bước 2 ta có $n = 3q$, $(q, 3) = 1$. Ta chứng minh $q = 1$. Giả sử trái lại $q > 1$. Gọi $s$ là ước nguyên tố bé nhất của $q$. Ta có $2^{3q} = 8^q \equiv -1 \pmod{s} \Rightarrow (-8)^q \equiv 1 \pmod{s}$. Gọi $h$ là số mũ nhỏ nhất của đồng dư thức trên, khi đó dễ chứng minh rằng $h \mid q$ và $h \mid (s - 1)$. Vì $s$ là ước nguyên tố bé nhất của $q$ ta suy ra $h = 1$. Vậy $-8 \equiv 1 \pmod{s} \Rightarrow s \mid 9 \Rightarrow s = 3$. Vậy $3 \mid q$, mâu thuẫn. Thành thử $q = 1 \Rightarrow n = 3$. Bài toán được giải xong.

**Đáp số:** $n = p = 2$ và $n = p = 3$.
