---
layout: thtt_article
title: "Về một phương trình hàm"
slug: "01-ve-mot-phuong-trinh-ham"
section: "Nói chuyện với các bạn trẻ yêu toán"
author: "Phan Đức Chính"
issue: 129
month: "1–2"
year: 1983
magazine_pages: "1–3"
lang: vi
permalink: /thtt/129/01-ve-mot-phuong-trinh-ham/
---

Tòa soạn báo *Toán học và Tuổi trẻ* có nhận được một số lời giải bài toán số 1 trong kỳ thi Toán ở Lúc-xem-bua:

**Bài toán 1.** *Hãy tìm một hàm số $f(x)$ xác định với mọi $x$ hữu tỷ, thỏa mãn các điều kiện*

$$f(1) = 2, \qquad f(xy) = f(x)f(y) - f(x + y) + 1$$

*với mọi $x, y$ hữu tỷ.*

Các lời giải gửi đến kể ra cũng đáp ứng được yêu cầu đòi hỏi, vì bài toán nói rằng: *hãy tìm một hàm...* Do đó chẳng cần dài dòng có thể đưa ngay ra hàm số $f(x) = x + 1$, xác định với mọi số hữu tỷ.

Nhưng đó không phải là thâm ý của bài toán! Thực chất bài toán đòi hỏi tìm tất cả các hàm số thỏa mãn các điều kiện đã nêu. Và thực tế là $f(x) = x + 1$ ($x$ hữu tỷ) là nghiệm duy nhất của bài toán. Rất tiếc trong các lời giải gửi đến không có bạn nào chứng minh được tính duy nhất ấy.

Đồng chí *Phạm Quang Giám* ở tòa soạn có hỏi tôi: trong bài toán 1, hàm $f(x)$ xác định với $x$ hữu tỷ, liệu có mở rộng được cho mọi số thực $x$ chăng?

Bài toán 1 thuộc loại «phương trình hàm», tức là ẩn là hàm số và phải tìm tất cả các hàm số nghiệm bài toán. Phép giải một phương trình thông thường nói chung đã là việc không đơn giản, lẽ dĩ nhiên phép giải một phương trình hàm lại càng phức tạp hơn.

Trong một bài toán về phương trình hàm, hàm số phải tìm buộc phải thỏa mãn một (hay nhiều) hệ thức đại số cơ bản. Và nói chung, nếu không buộc thêm một vài điều kiện phụ, thì có vô số hàm số có dạng rất khác nhau, nghiệm bài toán. Chẳng hạn:

**Bài toán 2.** *Tìm tất cả các hàm $f(x)$, xác định với mọi số thực $x$, và thỏa mãn điều kiện*

$$f(x + y) = f(x) + f(y)$$

*với mọi số thực $x$ và $y$.*

Dễ thấy ngay rằng hàm số nghiệm bài toán có dạng $f(x) = Cx$, trong đó $C$ là một hằng số tùy ý, cố định. Nhưng không thể kết luận rằng

$$f(x) = Cx \quad \text{với mọi số thực } x. \qquad (1)$$

Chẳng hạn, với $A$ và $C$ là hai hằng số tùy ý, cố định, hàm

$$f(x) = \begin{cases} Ar + Cs & \text{nếu } x \text{ có dạng } x = r\sqrt{2} + s,\ \text{với } r, s \text{ hữu tỷ,} \\ 0 & \text{nếu } x \text{ không biểu diễn dưới dạng trên} \end{cases}$$

là một nghiệm của bài toán.

Để bài toán 2 chỉ có nghiệm $(1)$, cần đặt thêm điều kiện phụ. Thông thường, đối với đa số các phương trình hàm, đó là điều kiện: *$f(x)$ liên tục*.

Khái niệm liên tục hết sức quan trọng trong toán học. Nhưng khái niệm ấy rất tinh vi, nó phải dựa trên quan niệm chặt chẽ về số thực. Vì vậy, ở trình độ phổ thông, nếu có thì cũng chỉ có thể đề cập đến khái niệm liên tục một cách sơ lược.

Đến đây các bạn đã hiểu vì sao trong bài toán 1, chỉ nói đến hàm $f(x)$ xác định với $x$ hữu tỷ. Dù sao câu hỏi của đồng chí Giám đã thôi thúc tôi: mở rộng bài toán 1 cho các số thực, không phải sử dụng khái niệm liên tục. Nói cách khác, có thể là hệ thức đại số trong bài toán 1 đã ngầm bao gồm khái niệm liên tục?

Nghĩ sâu hơn, tôi thấy rằng đúng là như vậy. Đồng thời có thể giảm nhẹ giả thiết, tôi đã đi đến:

**Bài toán 3.** *Giả sử $f(x)$ là một hàm số xác định với mọi số thực $x$, và thỏa mãn điều kiện*

$$f(xy) = f(x)f(y) - f(x + y) + 1 \qquad (2)$$

*với mọi $x$ và $y$. Thế thì $f(x)$ phải là một trong hai hàm sau đây:*

- *hoặc $f(x) = 1$ với mọi $x$;*
- *hoặc $f(x) = x + 1$ với mọi $x$.*

Hệ thức $(2)$ tuy có vẻ đơn giản, nhưng hơi khó làm việc. Đặt $g(x) = f(x) - 1$, thì bài toán 3 tương đương với:

**Bài toán 3'.** *Giả sử $g(x)$ là một hàm số xác định với mọi số thực $x$, và thỏa mãn điều kiện*

$$g(xy) = g(x)g(y) + g(x) + g(y) - g(x + y) \qquad (3)$$

*với mọi $x$ và $y$. Thế thì:*

- *hoặc $g(x)$ đồng nhất bằng $0$;*
- *hoặc $g(x) = x$ với mọi $x$.*

*Chứng minh.* Giả sử $g(x)$ không đồng nhất bằng $0$. Ta chứng minh $g(x) = x$ với mọi $x$:

1) Trong $(3)$, cho $x = y = 0$ thì được

$$g(0) = g^2(0) + 2g(0) - g(0),$$

vậy $g(0) = 0$.

2) Trong $(3)$, cho $y = 1$, ta được

$$g(x) = g(x)g(1) + g(x) + g(1) - g(x + 1).$$

Vậy

$$g(x + 1) = g(1)\,[g(x) + 1]. \qquad (4)$$

Nếu $g(1) = 0$, thì $g(x + 1) = 0$ với mọi $x$, tức là $g(x)$ đồng nhất bằng $0$, trái với giả thiết. Thành thử $g(1) \ne 0$. Trong $(4)$, cho $x = -1$, thì được

$$0 = g(0) = g(-1 + 1) = g(1)\,[g(-1) + 1],$$

mà $g(1) \ne 0$, nên $g(-1) = -1$.

3) Trong $(3)$, cho $y = -1$ thì được

$$g(-x) = g(-1)g(x) + g(-1) + g(x) - g(x - 1) = -1 - g(x - 1).$$

Nhân cả hai vế này với $-g(1)$, thì theo $(4)$:

$$-g(1)g(-x) = g(1)\,[1 + g(x - 1)] = g(x). \qquad (5)$$

Trong hệ thức này, cho $x = -1$, thì được

$$-g^2(1) = g(-1) = -1,$$

vậy $g^2(1) = 1$. Nếu $g(1) = -1$, thì $(4)$ trở thành

$$g(x + 1) = -1 - g(x),$$

do đó

$$g(x + 2) = -1 - g(x + 1) = -1 + 1 + g(x) = g(x),$$

đặc biệt $g(2) = g(0) = 0$. Nhưng khi đó

$$-1 = g(1) = g(2 \cdot 1/2) = g(2)g(1/2) + g(2) + g(1/2) - g(2 + 1/2) = g(1/2) - g(1/2) = 0,$$

mâu thuẫn. Vậy ta phải có $g(1) = 1$; và $(4)$, $(5)$ trở thành

$$g(x + 1) = g(x) + 1, \qquad g(-x) = -g(x).$$

4) Lại theo $(3)$, (và theo trên, $g(x + 2) = g(x + 1) + 1 = g(x) + 2$ và $g(2) = 2$):

$$g(2x) = g(2)g(x) + g(2) + g(x) - g(x + 2) = 2g(x) + 2 + g(x) - g(x) - 2 = 2g(x).$$

5) Để ý rằng

$$\begin{aligned}
-g(xy) &= g(-xy) \\
&= g(x)g(-y) + g(x) + g(-y) - g(x - y) \\
&= -g(x)g(y) + g(x) - g(y) - g(x - y).
\end{aligned}$$

Cộng đẳng thức này với $(3)$, suy ra

$$g(x + y) + g(x - y) = 2g(x) = g(2x).$$

Đặt $u = x + y$, $v = x - y$ (suy ra $2x = u + v$) thì ta có

$$g(u) + g(v) = g(u + v)$$

đúng với mọi $u, v$, hay viết lại

$$g(x) + g(y) = g(x + y).$$

Khi đó từ $(3)$, ta được

$$g(xy) = g(x)g(y).$$

Tóm lại, hàm $g(x)$ có các tính chất:

i) $g(1) = 1$,

ii) $g(x + y) = g(x) + g(y)$ với mọi $x, y$,

iii) $g(xy) = g(x)g(y)$ với mọi $x, y$.

Từ ii) bằng phép quy nạp, ta được $g(nx) = ng(x)$ với mọi $n$ nguyên. Do đó với $n$ nguyên, $m$ nguyên dương:

$$g(n/m) = ng(1/m), \qquad 1 = g(m \cdot 1/m) = mg(1/m).$$

Vậy

$$g(n/m) = n/m.$$

Từ iii) để ý rằng nếu $x \ge 0$ thì $g(x) \ge 0$, bởi vì khi đó

$$g(x) = g(\sqrt{x} \cdot \sqrt{x}) = g^2(\sqrt{x}) \ge 0,$$

thành thử nếu $x \ge y$ thì

$$0 \le g(x - y) = g(x) + g(-y) = g(x) - g(y),$$

hay $g(x) \ge g(y)$.

Giả sử $x$ là một số thực tùy ý. Nếu $x$ hữu tỷ, ta có ngay $g(x) = x$. Nếu $x$ vô tỷ, chẳng hạn bằng cách xấp xỉ thiếu và thừa số $x$, ta tìm được hai dãy số hữu tỷ

$$r_1 > r_2 > \dots > r_n > \dots, \qquad \lim r_n = x,$$
$$s_1 < s_2 < \dots < s_n < \dots, \qquad \lim s_n = x.$$

Vì với mọi $n$

$$s_n < x < r_n$$

nên

$$g(s_n) \le g(x) \le g(r_n)$$

hay

$$s_n \le g(x) \le r_n.$$

Cho $n \to \infty$ thì $s_n \to x$, $r_n \to x$, vậy $g(x) = x$.
