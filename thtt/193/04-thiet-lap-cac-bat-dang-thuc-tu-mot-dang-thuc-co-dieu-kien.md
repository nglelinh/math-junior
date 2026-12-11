---
layout: thtt_article
title: "Thiết lập các bất đẳng thức từ một đẳng thức có điều kiện"
slug: "04-thiet-lap-cac-bat-dang-thuc-tu-mot-dang-thuc-co-dieu-kien"
section: "Học sinh tìm tòi"
author: "Đào Hải Long (Lớp 10 CT, Đại học Tổng hợp HN)"
issue: 193
month: "7"
year: 1993
magazine_pages: "4–5"
pages: "4–5"
lang: vi
permalink: /thtt/193/04-thiet-lap-cac-bat-dang-thuc-tu-mot-dang-thuc-co-dieu-kien/
---

Một lần trong khi xem một quyển toán sơ cấp, tôi gặp bài toán sau: *Cho $a, b, c$ là ba số khác nhau, chứng minh rằng*

$$\frac{a + b}{a - b} \cdot \frac{b + c}{b - c} + \frac{b + c}{b - c} \cdot \frac{c + a}{c - a} + \frac{c + a}{c - a} \cdot \frac{a + b}{a - b} = -1. \tag{1}$$

Tác giả của cuốn sách đã đưa ra lời giải như sau. Đặt

$$x = \frac{a + b}{a - b}, \quad y = \frac{b + c}{b - c}, \quad z = \frac{c + a}{c - a}.$$

Khi đó

$$(1) \iff xy + yz + zx = -1. \tag{2}$$

Rõ ràng

$$(x + 1)(y + 1)(z + 1) = (x - 1)(y - 1)(z - 1).$$

Từ đó suy ra

$$xyz + xy + yz + zx + x + y + z + 1 = xyz - (xy + yz + zx) + x + y + z - 1$$

hay $xy + yz + zx = -1$, tức là $(2)$ đúng, như vậy $(1)$ đã được chứng minh.

Từ dạng của đẳng thức $(2)$ khiến tôi nghĩ đến liệu có thể tạo ra một vài bất đẳng thức nào đó hay không đối với các số $x, y, z$, khi nó thỏa mãn $(2)$? Lẽ dĩ nhiên một bất đẳng thức rất quen thuộc liên quan đến $(2)$ là $x^2 + y^2 + z^2 \ge xy + yz + zx$. Nhưng từ đó ta không tìm được một điều gì mới cả. Vì thế tôi suy nghĩ theo một hướng khác. Dựa vào bất đẳng thức

$$x^2 + y^2 + z^2 \ge -2(xy + yz + zx),$$

thì từ bài toán $(1)$, ta thu được ngay bất đẳng thức sau:

$$\left(\frac{a + b}{a - b}\right)^2 + \left(\frac{b + c}{b - c}\right)^2 + \left(\frac{c + a}{c - a}\right)^2 \ge 2. \tag{3}$$

Bằng cách thêm và bớt $3$ vào cả hai vế của $(3)$, ta có:

$$\frac{a^2 + b^2}{(a - b)^2} + \frac{b^2 + c^2}{(b - c)^2} + \frac{c^2 + a^2}{(c - a)^2} \ge \frac{5}{2} \tag{4}$$

và

$$\frac{ab}{(a - b)^2} + \frac{bc}{(b - c)^2} + \frac{ca}{(c - a)^2} \ge -\frac{1}{4}. \tag{5}$$

Cộng từng vế của $(4)$, $(5)$ và sau một biến đổi nhỏ, ta thu được bất đẳng thức

$$\frac{a^3 - b^3}{(a - b)^3} + \frac{b^3 - c^3}{(b - c)^3} + \frac{c^3 - a^3}{(c - a)^3} \ge \frac{9}{4}. \tag{6}$$

Ta biết rằng $(6)$ có dạng rất giống với một bất đẳng thức quen thuộc sau: Nếu $a, b, c > 0$ thì

$$\frac{a^3 + b^3}{(a + b)^3} + \frac{b^3 + c^3}{(b + c)^3} + \frac{c^3 + a^3}{(c + a)^3} \ge \frac{3}{4}. \tag{7}$$

Nhưng giữa $(6)$ và $(7)$ có một khoảng cách khá xa vì hai lí do. Một là $(7)$ chỉ đúng với $a, b, c > 0$, còn $(6)$ đúng với mọi bộ ba số $a, b, c$ từng đôi khác nhau. Hai là bất đẳng thức $(7)$ chứng minh rất dễ vì thực chất việc chứng minh $(7)$ tương đương với việc chứng minh

$$\frac{a^3 + b^3}{(a + b)^3} \ge \frac{1}{4}, \tag{8}$$

mà $(8)$ thì hiển nhiên đúng; còn để chứng minh $(6)$ thì như các bạn thấy đấy, đó là một điều không hề tầm thường.

Thú vị vì hình thức đẹp và đối xứng của bất đẳng thức $(6)$ mới tìm được, tôi lại thử tiếp tục tìm kiếm những dạng số khác nhau mới thỏa mãn đẳng thức $(2)$.

Nếu đặt $x = \dfrac{a}{b - c}$, $y = \dfrac{b}{c - a}$, $z = \dfrac{c}{a - b}$, thì rõ ràng $x, y, z$ thỏa mãn $xy + yz + zx = -1$.

Vì thế theo lập luận trên, ta có:

$$\frac{a^2}{(b - c)^2} + \frac{b^2}{(c - a)^2} + \frac{c^2}{(a - b)^2} \ge 2. \tag{9}$$

Nếu trong $(9)$ cho $c = 0$, thì ta có

$$\left(\frac{a}{b}\right)^2 + \left(\frac{b}{a}\right)^2 \ge 2.$$

Vậy $(9)$ là một mở rộng khá độc đáo của một bất đẳng thức rất quen thuộc. Bây giờ thêm $3$ vào cả $2$ vế của $(9)$, ta đi đến:

$$(a^2 + b^2 + c^2)\left[\frac{1}{(b - c)^2} + \frac{1}{(c - a)^2} + \frac{1}{(a - b)^2}\right] \ge 5 + 2\left[\frac{bc}{(b - c)^2} + \frac{ca}{(c - a)^2} + \frac{ab}{(a - b)^2}\right].$$

*(Chú thích biên tập: Bản in gốc in nhầm mẫu số thứ nhất ở vế phải là $(c - a)^2$ thay vì $(b - c)^2$.)*

Áp dụng $(5)$, ta thu được kết quả sau: Nếu $a, b, c$ đôi một khác nhau, thì

$$(a^2 + b^2 + c^2)\left[\frac{1}{(a - b)^2} + \frac{1}{(b - c)^2} + \frac{1}{(c - a)^2}\right] \ge \frac{9}{2}. \tag{10}$$

Bất đẳng thức $(10)$ có dạng giống với bất đẳng thức quen thuộc sau:

Nếu $a, b, c > 0$, thì

$$(a^2 + b^2 + c^2)\left[\frac{1}{(a + b)^2} + \frac{1}{(b + c)^2} + \frac{1}{(c + a)^2}\right] \ge \frac{9}{4}. \tag{11}$$

Để thấy sự «có giá» hơn của bất đẳng thức $(10)$, ta chỉ cần lưu ý rằng việc chứng minh $(11)$ được thực hiện dễ dàng vì

$$\begin{aligned}
\text{VT}(11) &\ge (a^2 + b^2 + c^2)\left[\frac{1}{2(a^2 + b^2)} + \frac{1}{2(b^2 + c^2)} + \frac{1}{2(c^2 + a^2)}\right] \\
&= \frac{1}{4}\bigl[(a^2 + b^2) + (b^2 + c^2) + (c^2 + a^2)\bigr]\left[\frac{1}{a^2 + b^2} + \frac{1}{b^2 + c^2} + \frac{1}{c^2 + a^2}\right] \ge \frac{9}{4}.
\end{aligned}$$

Như vậy, để tạo ra các bất đẳng thức mới ta chỉ cần tìm các bộ số $x, y, z$ thỏa mãn $(2)$, sau đó áp dụng bất đẳng thức $x^2 + y^2 + z^2 \ge 2$ và thực hiện các phép biến đổi cần thiết để bất đẳng thức thu được là không «tầm thường». Các số $x, y, z$ như vậy rất nhiều, tôi xin đưa ra đây vài ví dụ nữa để các bạn áp dụng:

1. $x = \dfrac{1 - ab}{a - b};\quad y = \dfrac{1 - bc}{b - c};\quad z = \dfrac{1 - ca}{c - a}$.
2. $x = \dfrac{a + m}{b - c};\quad y = \dfrac{b + m}{c - a};\quad z = \dfrac{c + m}{a - b}$.

Để kết thúc, tôi xin cám ơn thầy giáo Phan Huy Khải đã tận tình động viên, giúp đỡ tôi hoàn thành bài viết này.
