---
layout: thtt_article
title: "Phải chăng đây là một phương pháp"
slug: "09-phai-chang-day-la-mot-phuong-phap"
section: "Bạn đọc trao đổi"
author: "Lê Thống Nhất"
issue: 103
month: "7-8"
year: 1978
magazine_pages: "16"
lang: vi
permalink: /thtt/103/09-phai-chang-day-la-mot-phuong-phap/
---

Những người làm toán từ xưa tới nay đều cố gắng luyện cho mình một cách nhìn linh hoạt trước các vấn đề. Xuất phát từ cách nhìn thích hợp, chúng ta sẽ có lời giải khá thú vị của một bài toán. Lời giải sẽ phong phú, nếu cách nhìn bài toán của chúng ta cũng phong phú. Ở bài báo ngắn này, tôi xin trao đổi với các bạn một cách nhìn, mà như tôi đã đặt tên cho bài báo này: *«Phải chăng, đây là một phương pháp».*

Chẳng hạn bây giờ người ta đưa cho bạn (cho rằng bạn mới học lớp 8 thôi) một bài toán sau:

## Bài toán 1

Giải phương trình và biện luận theo tham số $a$:

$$x^4 - 10x^3 - 2(a - 11)x^2 + 2(5a + 6)x + 2a + a^2 = 0.$$

Chắc chắn những phút đầu tiên bạn sẽ có cảm giác quá sức mình. Bởi vì bạn mới học giải phương trình bậc 2 và bậc 4 trùng phương thôi! Bạn nhìn kỹ phương trình đã cho xem nào! Và tự dưng bạn phát hiện ra: đối với tham số $a$ thì chỉ đến bậc 2 thôi, giá mà phải giải phương trình đối với ẩn $a$ nhỉ? Cái ao ước tưởng như «viển vông» ấy lại là điểm xuất phát của một ý nghĩ khá thú vị. Thì bạn cứ viết vế trái phương trình về dạng tam thức bậc 2 đối với $a$ xem sao:

$$a^2 - 2a(x^2 - 5x - 1) + (x^4 - 10x^3 + 22x^2 + 12x) = 0.$$

Nếu giải với ẩn $a$ thì $a$ sẽ tính thông qua $x$, và như vậy $a$ và $x$ có quan hệ với nhau. Rồi ta sẽ làm tiếp được điều gì? Thôi được, thì hãy tính $a$ xem sao? Đây là tam thức bậc 2 đối với $a$ ta tính được:

$$a_1 = x^2 - 6x, \qquad a_2 = x^2 - 4x - 2.$$

Vậy phương trình có thể viết:

$$(a - x^2 + 6x)(a - x^2 + 4x + 2) = 0.$$

Đến đây là bạn có thể giải và biện luận dễ dàng rồi vì phương trình đã cho sẽ tương đương với tập phương trình ẩn $x$:

$$\left[\begin{aligned}
-x^2 + 6x + a &= 0 \\
-x^2 + 4x + 2 + a &= 0.
\end{aligned}\right.$$

Các bạn hãy giải và so sánh với kết quả sau đây:
- Với $a \in (-\infty; -9)$: vô nghiệm.
- Với $a = -9$: $x = 3$.
- Với $a \in (-9; -6)$: $x_{1,2} = 3 \pm \sqrt{9 + a}$.
- Với $a = -6$: $x_{1,2} = 3 \pm \sqrt{3}$; $x_3 = 2$.
- Với $a \in (-6; -5)$ và $a \in (-5; +\infty)$: $x_{1,2} = 3 \pm \sqrt{9 + a}$; $x_{3,4} = 2 \pm \sqrt{6 + a}$.
- Với $a = -5$: $x_1 = 1$; $x_2 = 3$; $x_3 = 5$.

Như vậy ở lời giải trên điều gì là then chốt để nảy ra lời giải? Đó chính là cách nhìn linh hoạt của chúng ta. Chúng ta nhìn rõ được bản chất từng vai trò của mỗi một ký hiệu trong phương trình. Bước đầu chúng ta đã biết nhìn phương trình dưới một góc độ khác: đó là nhìn và đổi vai trò ẩn số và tham số.

Bây giờ đưa cho bạn một bài toán nữa, chắc là bạn đỡ lúng túng rồi:

## Bài toán 2

Giải và biện luận phương trình theo tham số $a$:

$$x^2 - \sqrt{a - x} = a.$$

Bạn sẽ biến đổi được như sau:

$$\begin{aligned}
x^2 - \sqrt{a - x} = a &\iff x^2 - a = \sqrt{a - x} \\
&\iff \begin{cases} (x^2 - a)^2 = a - x \\ x^2 - a \ge 0 \end{cases} \\
&\iff \begin{cases} x^4 - 2ax^2 + a^2 + x - a = 0 & (*) \\ x^2 - a \ge 0. \end{cases}
\end{aligned}$$

Bạn lại nhìn $(*)$ theo cách nhìn của bài toán 1, bạn sẽ viết $(*)$ về dạng:

$$a^2 - a(2x^2 + 1) + (x^4 + x) = 0,$$

từ đó bạn có: $a_1 = x^2 + x$; $a_2 = x^2 - x + 1$, và bạn lại đưa $(*)$ về dạng thuận lợi:

$$(a - x^2 - x)(a - x^2 + x - 1) = 0.$$

Đến đây bạn sẽ giải quyết tiếp tục khá dễ dàng, tôi xin tạm dừng lại.

---

## Bài tập tự luyện

Bằng cách nhìn trên, các bạn hãy giải quyết các bài toán dưới đây, thực chất là những bài tập... nhìn, thú vị:

1. Phân tích đa thức ra thừa số:
$$P = 4x^4 - x^2 y^2 + 2x^2 y - x^2 + 2xy - 2x - 1.$$
2. Giải và biện luận phương trình theo tham số $a$:
$$x + \sqrt{a + \sqrt{x}} = a.$$
3. Giải hệ phương trình đối với ẩn $x, y, z$:
$$\begin{cases}
x^2 + y^2 = bx + cy - az \\
y^2 + z^2 = ay + bz - cx \\
z^2 + x^2 = cz + ax - by.
\end{cases}$$
4. Giải và biện luận phương trình theo tham số $b$ và $c$:
$$x^6 + (c^2 - b^2)x^3 - bc^2 = 0.$$

*In tại Xí nghiệp in Hà Nội xong 30-8-1978.*
