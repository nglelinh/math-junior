---
layout: thtt_article
title: "Số bập bênh"
slug: "05-so-bap-benh"
section: "Bạn có biết?"
author: "Phạm Văn Hùng"
issue: 341
month: "11"
year: 2005
magazine_pages: "8"
pages: "8"
lang: vi
permalink: /thtt/341/05-so-bap-benh/
---

*Phạm Văn Hùng (GV khối PT Chuyên Toán – Tin, ĐHKHTN – ĐHQG Hà Nội)*

Trước hết, để ý rằng $1089 \times 9 = 9801$, tức là khi nhân số $1089$ với $9$ ta được kết quả là số $9801$, tức là số mà các chữ số được viết theo thứ tự ngược lại của số $1089$.

Ta gọi một số là **số bập bênh (Flip)** nếu khi nhân số đó với $9$ ta được một số cũng có các chữ số như thế nhưng viết theo thứ tự ngược lại.

Câu hỏi đặt ra là tìm tất cả các số bập bênh có $n$ chữ số. Đây là một bài toán rất thú vị.

Dễ dàng thấy rằng với $n = 1, n = 2, n = 3$ đáp số là tập rỗng.

Số $F_1 = 1089$ là số duy nhất có bốn chữ số thỏa mãn điều kiện đặt ra. Cho $n$ tăng lên ta thấy:
- Với $n = 5$ thì số $F_2 = 10989$ là số bập bênh duy nhất;
- Với $n = 6$ thì số $F_3 = 109989$ là số bập bênh duy nhất;
- Với $n = 7$ thì số $F_4 = 1099989$ là số bập bênh duy nhất.

Đến đây chắc các bạn đã phát hiện ra được một quy tắc viết số bập bênh: *Viết thêm một số tùy ý chữ số $9$ vào giữa hai số $10$ và $89$ chúng ta sẽ được một số bập bênh (cách 1).*

Đó là số gồm $n$ chữ số có dạng:
$$F = 10\underbrace{99\dots 9}_{n-4 \text{ chữ số } 9}89.$$

Nhưng đây có phải là cách duy nhất để tìm số bập bênh không? Đến đây bài toán đã bắt đầu hấp dẫn.

Tiếp tục với $n = 8$, ngoài số $F_5 = 10999989$ không khó khăn lắm ta tìm thêm được một số bập bênh nữa là: $F_6 = 10891089$.

Từ đó ta phát hiện thêm một quy tắc viết số bập bênh nữa: *Viết một số bập bênh tiếp theo chính nó sẽ cho ta một số bập bênh mới (cách 2).*

Đi xa hơn một chút nữa, với $n = 9$ ta có hai số bập bênh:
$$F_7 = 109999989; \qquad F_8 = 108901089.$$
Với $n = 10$ ta có ba số bập bênh:
$$F_9 = 1099999989; \qquad F_{10} = 1098910989; \qquad F_{11} = 1089001089.$$

Hãy để ý đến số $F_{11}$ ta lại rút ra quy tắc viết số bập bênh: *Giữa hai số bập bênh $1089$ nếu ta viết thêm một số tùy ý chữ số $0$ ta sẽ nhận được một số bập bênh mới (cách 3).*

Đó là số gồm $n$ chữ số có dạng:
$$F = 1089\underbrace{000\dots 0}_{n-8 \text{ chữ số } 0}1089.$$

Ngoài ba quy tắc viết số bập bênh đã nêu trên, liệu có còn quy tắc nào khác không?

Với $n$ càng lớn, số các số bập bênh càng tăng. Sau đây là số các số bập bênh có ít hơn $16$ chữ số mà chúng tôi đã tìm được:
- Với $n$ bằng $4, 5, 6, 7$ thì có $1$ số bập bênh;
- Với $n$ bằng $8, 9$ thì có $2$ số bập bênh;
- Với $n$ bằng $10, 11$ thì có $3$ số bập bênh;
- Với $n$ bằng $12, 13$ thì có $5$ số bập bênh;
- Với $n$ bằng $14, 15$ thì có $8$ số bập bênh.

Các bạn có nghĩ rằng số các số bập bênh liên quan tới dãy Fibonacci không? Kết quả cuối cùng thật thú vị:

Gọi $f(n)$ là số các số bập bênh có $n$ chữ số ($n \ge 4$), khi đó:
$$f(n) = u_{\left[\frac{n}{2}\right] - 1} = \frac{1}{\sqrt{5}}\left(\left(\frac{1 + \sqrt{5}}{2}\right)^{\left[\frac{n}{2}\right] - 1} - \left(\frac{1 - \sqrt{5}}{2}\right)^{\left[\frac{n}{2}\right] - 1}\right),$$
trong đó $(u_n)$ ($n = 1, 2, \dots$) là dãy Fibonacci: $u_1 = u_2 = 1$, $u_n = u_{n-1} + u_{n-2}$ với mọi $n \ge 3$, còn $[x]$ là kí hiệu phần nguyên của số thực $x$.

Việc chứng minh kết quả trên, xin dành cho các bạn say mê thích tìm tòi khám phá quy luật về các số.
