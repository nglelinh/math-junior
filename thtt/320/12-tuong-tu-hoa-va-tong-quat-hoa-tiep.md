---
layout: thtt_article
title: "Tương tự hóa và tổng quát hóa (Tiếp theo số 318 tháng 12/2003)"
slug: "12-tuong-tu-hoa-va-tong-quat-hoa-tiep"
section: "Diễn đàn dạy học toán"
author: "Phan Doãn Thoại (NXB Giáo dục)"
issue: 320
month: "02"
year: 2004
magazine_pages: "tr. 24–25"
pages: "tr. 24–25"
lang: vi
permalink: /thtt/320/12-tuong-tu-hoa-va-tong-quat-hoa-tiep/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/320/photos/banner-dien-dan-day-hoc-toan.webp' | relative_url }}" alt="Tiêu mục Diễn đàn dạy học toán">
</figure>

## 2. Lời giải của Phéc-ma

Trong bài trước, tiếp theo bài toán của Đi-ô-phăng ta đã nêu bài toán Phéc-ma: *"Tìm bốn số nguyên sao cho tích của hai số bất kì cộng thêm $1$ là một số chính phương"*.

Phéc-ma đã tìm ra ba số có tính chất đó: $1, 3$ và $8$. Ông đặt vấn đề tìm số nguyên dương $n$ sao cho $1, 3, 8, n$ là một lời giải của bài toán. Muốn thế, chỉ cần các số $n + 1$, $3n + 1$, $8n + 1$ là số chính phương. Đặt $n = x^2 + 2x$, thì $n + 1 = (x + 1)^2$ là số chính phương nếu $x$ nguyên. Do đó chỉ cần tìm số nguyên dương $x$ sao cho $3x^2 + 6x + 1 = u^2$ và $8x^2 + 16x + 1 = v^2$ với $u, v$ nguyên (1).

Trừ theo từng vế của hai đẳng thức trên ta được $5x(x + 2) = v^2 - u^2$. Bằng cách lấy $v + u = 5x$ và $v - u = x + 2$, ta được $v = 3x + 1$ và $u = 2x - 1$. Thay các kết quả này vào một trong hai phương trình của (1) ta được $x(x - 10) = 0 \Rightarrow x = 10$ (vì $x > 0$). Do đó $n = 120$.

Việc tìm $n$ dưới dạng $x^2 + 2x$ làm cho ta nghi ngờ rằng còn có thể tìm được $n$ dưới dạng khác và do đó còn có những giá trị $n \ne 120$ để cùng với $1, 3, 8$ làm thành một lời giải của bài toán. Song bằng máy tính người ta đã kiểm tra rằng cho tới số $10^{1700000}$ thì $n = 120$ là duy nhất. Ngày nay, người ta đã chứng minh được $120$ là số duy nhất để $1, 3, 8, 120$ là một nghiệm của bài toán.

*Nhận xét.* Nếu xuất phát từ ba số $1, 3, 8$ thì tìm được số $120$ để bốn số là nghiệm của bài toán Phéc-ma. Thay thế vai trò của ba số xuất phát ta có:
- Nếu đã cho $1, 3, 120$ thì tìm được $n = 8$ và $n = 1680$,
- Nếu đã cho $1, 8, 120$ thì tìm được $n = 3$ và $n = 4095$,
- Nếu đã cho $3, 8, 120$ thì tìm được $n = 1$ và $n = 11781$.

Như vậy, phép tương tự hóa cho phép ta thiết lập những bài toán tương tự song kết quả có thể không tương tự như kết quả của bài toán ban đầu.

## 3. Bài toán Ơ-le

Ơ-le đã tổng quát hóa bài toán Đi-ô-phăng như sau: *"Cho số hữu tỉ $a$, tìm bốn số hữu tỉ $x, y, z, v$ sao cho mỗi số sau $xy + a$, $xz + a$, $yz + a$, $xv + a$, $yv + a$, $zv + a$ đều là bình phương của một số hữu tỉ"*.

Khi $a = 1$, Ơ-le đã đưa ra một lời giải cho bài toán Đi-ô-phăng khác với kết quả của Đi-ô-phăng đã nêu ở bài trước. Lời giải đó như sau. Giả sử $x = r, y = s$ là hai số nguyên tùy ý sao cho $rs + 1 = t^2$. Đặt $z = r + s + 2t$, giả sử điều kiện đối với $x, y, z$ được thỏa mãn: $xy + 1 = t^2$, $xz + 1 = (t + r)^2$, $yz + 1 = (t + s)^2$.

Ta còn phải tìm điều kiện của $r, s$ sao cho các số sau là số chính phương:
$$rv + 1, \quad sv + 1, \quad (r + s + 2t)v + 1.$$

Nếu ba số này là số chính phương thì tích của chúng cũng là số chính phương:
$$1 + 2(r + s + t)v + \big[(r + s + t)^2 - 1\big]v^2 + rs(r + s + 2t)v^3.$$

Ơ-le đã đồng nhất tích trên với số chính phương $\left[1 + (r + s + t)v - \dfrac{1}{2}v^2\right]^2$.

Khi đó đồng nhất thức thu được tương đương với:
$$v = 4t(t + r)(t + s).$$

Chú ý rằng $rs = t^2 - 1$, ta có thể kiểm tra:
- $rv + 1 = (2t^2 + 2tr - 1)^2$,
- $sv + 1 = (2t^2 + 2ts - 1)^2$,
- $(r + s + 2t)v + 1 = (4t^2 + 2tr + 2ts - 1)^2$.

Tóm lại, với $r$ và $s$ là hai số nguyên tùy ý đã cho sao cho $rs + 1 = t^2$ thì ta tìm được các số nguyên $z, v$ thỏa mãn điều kiện bài toán. Trong trường hợp đặc biệt $r = 3$ và $s = 8$, ta có $t = 5$ hoặc $t = -5$. Với $t = 5$, một nghiệm của bài toán là $3, 8, 21, 2080$. Với $t = -5$, một nghiệm của bài toán là $3, 8, 1, 120$.

Bạn có suy nghĩ gì về bài toán Ơ-le khi $a \ne 1$?

## 4. Bài toán tương tự đối với các số Phi-bô-na-xi

Dãy số Phi-bô-na-xi (Fibonacci) được cho bằng công thức truy hồi $F_0 = 0, \; F_1 = 1, \; F_{n+2} = F_{n+1} + F_n$ với $n = 0, 1, 2, \dots$

Đó là một dãy số có nhiều tính chất lí thú và có rất nhiều ứng dụng trong toán học. Chẳng hạn, bằng phép quy nạp theo các số tự nhiên $n, r$ người ta đã chứng minh được:
$$F_n F_{n+2r} + (-1)^2 F_r^2 = F_{n+r}^2, \quad n \in \mathbb{N}^*, \; r \in \mathbb{N}. \qquad (2)$$
*(Chính xác theo đồng nhất thức Catalan: $F_n F_{n+2r} + (-1)^{n+r+1} F_r^2 = F_{n+r}^2$, với $r = 1$ và $n = 2t$ chẵn ta có $(-1)^{2t+2} = +1$.)*

Vào năm 1977, V. E. Hoggat và G. E. Bergum (viết tắt là H–B) đã trở lại với bài toán Phéc-ma. Họ đã nhận thấy rằng các số nguyên $1, 3, 8$ tương ứng bằng các số hạng $F_2, F_4, F_6$ của dãy Phi-bô-na-xi, và $120 = 4 \cdot 2 \cdot 3 \cdot 5 = 4 \cdot F_3 \cdot F_4 \cdot F_5$. Từ kết quả này H–B xét bài toán tổng quát sau: *"Với mỗi số nguyên $t \ge 0$ tìm số nguyên dương $n$, sao cho mỗi số sau đây:*
$$nF_{2t} + 1, \quad nF_{2t+2} + 1, \quad nF_{2t+4} + 1 \qquad (3)$$
*là một số chính phương"*.

Từ (2) ta suy ra rằng với mọi số nguyên $t \ge 0$, các số nguyên
$$F_{2t}F_{2t+2} + 1, \quad F_{2t+2}F_{2t+4} + 1, \quad F_{2t+4}F_{2t} + 1 \qquad (4)$$
là những số chính phương. Do đó H–B đã chọn $n = 4 \cdot F_{2t+1} \cdot F_{2t+2} \cdot F_{2t+3}$. Bạn đọc có thể kiểm tra rằng $n$ thỏa mãn (3).

Như vậy, với mỗi số nguyên $t \ge 0$, bốn số
$$F_{2t}, \quad F_{2t+2}, \quad F_{2t+4}, \quad 4 \cdot F_{2t+1} \cdot F_{2t+2} \cdot F_{2t+3}$$
là một nghiệm của bài toán Ơ-le. Kết quả thú vị này chứng tỏ tập nghiệm của bài toán Ơ-le là vô hạn và nghiệm $\{1, 3, 8, 120\}$ mà Ơ-le chỉ ra chỉ là một trường hợp đặc biệt.

Sự tổng quát hóa bài toán Ơ-le cho thấy rằng bài toán được giải trong trường hợp tổng quát bao giờ cũng sáng sủa hơn về mặt phương pháp và kết quả thu được cũng cho thấy rõ bản chất của vấn đề. Tuy nhiên bạn đọc cũng cần lưu ý rằng đứng trước một bài toán cụ thể người ta luôn có xu hướng tổng quát hóa và việc làm này không phải lúc nào cũng thực hiện được.

Xung quanh bài toán Ơ-le cho dãy Phi-bô-na-xi còn nhiều bài toán tương tự lí thú khác. Bạn hãy thử bắt đầu sáng tạo xem, chắc chắn sẽ thu được những kết quả đẹp.
