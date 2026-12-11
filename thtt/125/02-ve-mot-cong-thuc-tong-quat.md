---
layout: thtt_article
title: "Về một công thức tổng quát"
slug: "02-ve-mot-cong-thuc-tong-quat"
section: "Tìm hiểu sâu thêm toán học phổ thông"
author: "Nguyễn Hoàng"
issue: 125
month: "5–6"
year: 1982
magazine_pages: "3–4"
lang: vi
permalink: /thtt/125/02-ve-mot-cong-thuc-tong-quat/
---

Trong đại số, chúng ta thường gặp biểu thức nguyên:

$$F(n, k) = 1^k + 2^k + 3^k + \dots + n^k \tag{1}$$

với $n$ và $k$ là những số tự nhiên. Các biểu thức dạng $(1)$ nhiều khi làm cho lời giải của một số bài toán trở nên cồng kềnh và nếu thực hiện các phép toán với $n$ khá lớn thì mất nhiều thời gian, dù có làm trên máy tính điện tử đi nữa. Bởi vậy, người ta đã tìm các biểu thức giải tích khác tương đương, thay thế cho dạng $(1)$. Chẳng hạn, chúng ta đã quen biết các biểu thức với $k = 1, 2, 3, 4$ như sau:

$$\left.
\begin{aligned}
F(n, 1) &= \frac{n(n + 1)}{2} \\[4pt]
F(n, 2) &= \frac{n(n + 1)(2n + 1)}{6} \\[4pt]
F(n, 3) &= \frac{n^2(n + 1)^2}{4} \\[4pt]
F(n, 4) &= \frac{n(n + 1)(2n + 1)[3n(n + 1) - 1]}{30}
\end{aligned}
\right\} \tag{2}$$

Tuy vậy, việc tìm kiếm các biểu thức dạng $(2)$ không đơn giản. Thông thường, chúng được tìm thấy trong một số bài toán riêng biệt, không có quan hệ trực tiếp với nhau. Còn các biểu thức dạng $(2)$ với $k > 4$ thì vẫn chưa được đề cập rộng rãi trong các sách toán.

Dưới đây, chúng ta sẽ xét một công thức tổng quát mà từ đó cho phép tìm ra tất cả các biểu thức dạng $(2)$ với $k$ là số tự nhiên tùy ý.

Trước hết, ta quy ước $0^0 = 1$ và chứng minh đẳng thức sau đúng với mọi số tự nhiên $n, k$:

$$(n + 1)^{k + 1} = \sum_{i=1}^{k+1} C_{k+1}^i \sum_{j=0}^{n} j^{k + 1 - i} \tag{3}$$

Thật vậy, từ đẳng thức hiển nhiên:

$$(n + 1)^{k + 1} = \sum_{j=0}^{n} \left[ (j + 1)^{k + 1} - j^{k + 1} \right] \tag{4}$$

áp dụng công thức nhị thức Niu-tơn đối với $(j + 1)^{k + 1}$, ta có:

$$(n + 1)^{k + 1} = \sum_{j=0}^{n} \left[ \sum_{i=0}^{k+1} C_{k+1}^i \, j^{k + 1 - i} - j^{k + 1} \right] \tag{5}$$

Hay là:

$$(n + 1)^{k + 1} = \sum_{j=0}^{n} \left[ \sum_{i=1}^{k+1} C_{k+1}^i \, j^{k + 1 - i} \right] \tag{6}$$

Ở vế phải của $(6)$, chuyển dấu xích-ma từ ngoài vào trong sẽ thu được đẳng thức $(3)$.

Bây giờ, chúng ta sẽ dẫn tới công thức tổng quát mong muốn.

Khai triển vế phải của $(3)$, ta có:

$$(n + 1)^{k + 1} = C_{k+1}^1 \sum_{j=0}^{n} j^k + \sum_{i=2}^{k+1} C_{k+1}^i \sum_{j=0}^{n} j^{k + 1 - i} \tag{7}$$

Chú ý rằng, $C_{k+1}^1 = k + 1$ và $0^k = 0$ (với $k \ge 1$), nên $(7)$ có thể viết lại:

$$(k + 1) \sum_{j=1}^{n} j^k = (n + 1)^{k + 1} - \sum_{i=2}^{k+1} C_{k+1}^i \sum_{j=0}^{n} j^{k + 1 - i}$$

Hay là:

$$\sum_{j=1}^{n} j^k = F(n, k) = \frac{1}{k + 1} \left\{ (n + 1)^{k + 1} - \sum_{i=2}^{k+1} C_{k+1}^i \sum_{j=0}^{n} j^{k + 1 - i} \right\} \tag{8}$$

Đây chính là công thức tổng quát cần tìm. Các bạn có thể kiểm chứng các biểu thức dạng $(2)$ với $k > 4$ được lập ra bởi công thức $(8)$:

$$\begin{aligned}
F(n, 5) &= \frac{n^2(n + 1)^2 [2n(n + 1) - 1]}{12} \\[4pt]
F(n, 6) &= \frac{n(n + 1)(2n + 1)[3n^2(n + 1)^2 - 3n(n + 1) + 1]}{42} \\[4pt]
F(n, 7) &= \frac{n^2(n + 1)^2 [3n^2(n + 1)^2 - 4n(n + 1) + 2]}{24}
\end{aligned}$$

v.v...

Tuy nhiên, độc giả cần lưu ý thêm, việc tìm ra các biểu thức dạng $(2)$ nhờ công thức $(8)$ sẽ không đơn giản trong thực hành khi $k$ khá lớn. Vì vậy, có thể dùng các công thức tổng quát dưới đây để xác lập đúng đắn các biểu thức dạng $(2)$ một cách nhanh chóng hơn:

Nếu ký hiệu:

$$f(n, l) = \frac{a_{l-1} n^{l-1}(n + 1)^{l-1} - a_{l-2} n^{l-2}(n + 1)^{l-2} + \dots + (-1)^{l+1} a_0}{a_l} \tag{9}$$

trong đó $a_j$ ($j = 0, 1, \dots, l$) là các số nguyên đã tối giản, thì với $k$ chẵn hoặc lẻ sẽ có các công thức tổng quát tương ứng như sau:

$$\begin{aligned}
F(n, 2l) &= n(n + 1)(2n + 1) f(n, l) \qquad (k = 2l) \tag{10a} \\
F(n, 2l + 1) &= n^2(n + 1)^2 f(n, l) \qquad (k = 2l + 1) \tag{10b}
\end{aligned}$$

Khi cần tìm biểu thức dạng $(2)$ cho $F(n, k)$ bất kỳ, ta chỉ việc thiết lập $l$ phương trình bậc nhất với $l + 1$ ẩn số là $a_0, a_1, \dots, a_l$. Từ hệ phương trình này, ta dễ dàng tìm được $l$ biểu thức biểu diễn $l$ ẩn số qua một ẩn số còn lại. Chỉ việc chọn giá trị nguyên nhỏ nhất cho ẩn số đó sao cho tất cả các ẩn số được biểu diễn qua nó đều nguyên là thu được $f(n, l)$ cụ thể. Cuối cùng là việc ghép $f(n, l)$ vào $(10a)$ hoặc $(10b)$ tùy theo $k = 2l$ hay $k = 2l + 1$. Độc giả có thể kiểm tra lại phương pháp này một cách dễ dàng.
