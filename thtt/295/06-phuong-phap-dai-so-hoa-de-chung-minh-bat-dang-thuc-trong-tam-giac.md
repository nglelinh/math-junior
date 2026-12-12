---
layout: thtt_article
title: "Phương pháp đại số hóa để chứng minh bất đẳng thức trong tam giác"
slug: "06-phuong-phap-dai-so-hoa-de-chung-minh-bat-dang-thuc-trong-tam-giac"
section: "Chuẩn bị thi vào đại học"
author: "Phạm Văn Thuận (SV K32A, ĐH Ngoại ngữ, ĐHQG Hà Nội)"
issue: 295
month: "01"
year: 2002
magazine_pages: "7–9"
pages: "7–9"
lang: vi
permalink: /thtt/295/06-phuong-phap-dai-so-hoa-de-chung-minh-bat-dang-thuc-trong-tam-giac/
---

Lời giải cho việc chứng minh các BĐT trong tam giác có thể trở nên gọn đẹp nhờ việc biểu diễn $\sin\alpha, \cos\alpha$ và $\operatorname{tg}\alpha$ theo $t = \operatorname{tg}\dfrac{\alpha}{2}$ có trong SGK lớp 11.

Nếu ta quy ước $x = \operatorname{tg}\dfrac{A}{2}, y = \operatorname{tg}\dfrac{B}{2}, z = \operatorname{tg}\dfrac{C}{2}$ ($x, y, z$ đều dương) thống nhất cho tất cả các bài toán minh họa dưới đây thì nhiều hệ thức lượng giác trở thành hệ thức đại số và bài toán BĐT lượng giác có thể chuyển về BĐT đại số và các BĐT đại số có thể gợi ý cho ta hướng chứng minh, ngoài ra việc trình bày biến đổi đại số đỡ phức tạp hơn biến đổi lượng giác.

Các kết quả sau đây là rất quen thuộc (bạn đọc tự chứng minh) và được sử dụng nhiều trong bài viết này.

Với $A, B, C$ là các góc của tam giác $ABC$ thì:

1) $\operatorname{tg}\dfrac{A}{2}\operatorname{tg}\dfrac{B}{2} + \operatorname{tg}\dfrac{B}{2}\operatorname{tg}\dfrac{C}{2} + \operatorname{tg}\dfrac{C}{2}\operatorname{tg}\dfrac{A}{2} = 1$, hay $xy + yz + zx = 1$.

2) $\operatorname{cotg}\dfrac{A}{2} + \operatorname{cotg}\dfrac{B}{2} + \operatorname{cotg}\dfrac{C}{2} = \operatorname{cotg}\dfrac{A}{2}\operatorname{cotg}\dfrac{B}{2}\operatorname{cotg}\dfrac{C}{2}$, hay $\dfrac{1}{x} + \dfrac{1}{y} + \dfrac{1}{z} = \dfrac{1}{xyz}$.

**Ví dụ 1.** *Cho tam giác $ABC$ nhọn, chứng minh:*
$$\left(1 + \frac{1}{\cos A}\right)\left(1 + \frac{1}{\cos B}\right)\left(1 + \frac{1}{\cos C}\right) \ge 27. \qquad (3)$$

**Lời giải.** Với cách quy ước trên và do tam giác $ABC$ nhọn nên $x, y, z$ đều nhỏ hơn $1$, ta có:
$$(3) \iff \left(1 + \frac{1 + x^2}{1 - x^2}\right)\left(1 + \frac{1 + y^2}{1 - y^2}\right)\left(1 + \frac{1 + z^2}{1 - z^2}\right) \ge 27 \iff (1 - x^2)(1 - y^2)(1 - z^2) \le \frac{8}{27}.$$
Áp dụng BĐT Côsi ta có:
$$(1 - x^2)(1 - y^2)(1 - z^2) \le \left(\frac{3 - (x^2 + y^2 + z^2)}{3}\right)^3 \le \left(\frac{3 - (xy + yz + zx)}{3}\right)^3 = \frac{8}{27}.$$
Đẳng thức ở (3) xảy ra $\iff x = y = z \iff$ tam giác $ABC$ đều.

*Nhận xét.* Rõ ràng lời giải trên có ưu điểm hơn cách làm thường thấy là khai triển vế trái của (3) dẫn đến việc phải tìm giá trị nhỏ nhất của các biểu thức thành phần khá phức tạp.

**Ví dụ 2.** *Chứng minh rằng trong mọi tam giác $ABC$ ta luôn có:*
$$\operatorname{cotg}\frac{A}{2} + \operatorname{cotg}\frac{B}{2} + \operatorname{cotg}\frac{C}{2} \ge 3\left(\operatorname{tg}\frac{A}{2} + \operatorname{tg}\frac{B}{2} + \operatorname{tg}\frac{C}{2}\right). \qquad (4)$$
*(Đề thi Học viện Quan hệ Quốc tế 1997)*

**Lời giải.**
$$(4) \iff \frac{1}{x} + \frac{1}{y} + \frac{1}{z} \ge 3(x + y + z). \qquad (5)$$
$$(5) \iff \left(\frac{1}{x} + \frac{1}{y} + \frac{1}{z}\right)^2 \ge \frac{3(x + y + z)}{xyz} \iff \left(\frac{1}{x} - \frac{1}{y}\right)^2 + \left(\frac{1}{y} - \frac{1}{z}\right)^2 + \left(\frac{1}{z} - \frac{1}{x}\right)^2 \ge 0.$$
Đẳng thức xảy ra khi $x = y = z \iff \triangle ABC$ đều.

**Ví dụ 3.** *Với $A, B, C$ là các góc của một tam giác $ABC$, chứng minh:*
$$\left(\frac{1}{\sin A} + \frac{1}{\sin B} + \frac{1}{\sin C}\right)\left(\operatorname{cotg}\frac{A}{2} + \operatorname{cotg}\frac{B}{2} + \operatorname{cotg}\frac{C}{2}\right) \le 2\left(\operatorname{cotg}^2\frac{A}{2} + \operatorname{cotg}^2\frac{B}{2} + \operatorname{cotg}^2\frac{C}{2}\right). \qquad (6)$$

**Lời giải.**
$$\begin{aligned}
(6) &\iff \left(\frac{1 + x^2}{2x} + \frac{1 + y^2}{2y} + \frac{1 + z^2}{2z}\right)\left(\frac{1}{x} + \frac{1}{y} + \frac{1}{z}\right) \le 2\left(\frac{1}{x^2} + \frac{1}{y^2} + \frac{1}{z^2}\right) \\
&\iff \left(\frac{1 + x^2}{2x} + \frac{1 + y^2}{2y} + \frac{1 + z^2}{2z}\right) \le 2xyz\left[\left(\frac{1}{x} + \frac{1}{y} + \frac{1}{z}\right)^2 - 2\left(\frac{1}{xy} + \frac{1}{yz} + \frac{1}{zx}\right)\right] \\
&\iff 3(x + y + z) \le \left(\frac{1}{x} + \frac{1}{y} + \frac{1}{z}\right) \iff (5) \text{ của VD 2.}
\end{aligned}$$

Trước khi vận dụng hướng giải trên có thể phải biến đổi tương đương. Chẳng hạn:

**Ví dụ 4.** *Chứng minh rằng với mọi tam giác $ABC$ thì:*
$$\frac{1}{\sin^2\frac{A}{2}} + \frac{1}{\sin^2\frac{B}{2}} + \frac{1}{\sin^2\frac{C}{2}} \ge 3\left(\frac{1}{\cos^2\frac{A}{2}} + \frac{1}{\cos^2\frac{B}{2}} + \frac{1}{\cos^2\frac{C}{2}}\right). \qquad (7)$$

**Lời giải.**
$$(7) \iff \operatorname{cotg}^2\frac{A}{2} + \operatorname{cotg}^2\frac{B}{2} + \operatorname{cotg}^2\frac{C}{2} + 3 \ge 3\left(\operatorname{tg}^2\frac{A}{2} + \operatorname{tg}^2\frac{B}{2} + \operatorname{tg}^2\frac{C}{2} + 3\right). \qquad (8)$$
$$\begin{aligned}
(8) &\iff \frac{1}{x^2} + \frac{1}{y^2} + \frac{1}{z^2} \ge 3(x^2 + y^2 + z^2 + 2) \\
&\iff \left(\frac{1}{x} + \frac{1}{y} + \frac{1}{z}\right)^2 - 2\left(\frac{1}{xy} + \frac{1}{yz} + \frac{1}{zx}\right)\frac{xyz}{xyz} - 3\big(x^2 + y^2 + z^2 + 2(xy + yz + zx)\big) \ge 0 \\
&\iff \left(\frac{1}{x} + \frac{1}{y} + \frac{1}{z}\right)^2 - 2\left(\frac{1}{x} + \frac{1}{y} + \frac{1}{z}\right)(x + y + z) - 3(x + y + z)^2 \ge 0 \\
&\iff \left[\left(\frac{1}{x} + \frac{1}{y} + \frac{1}{z}\right) + (x + y + z)\right]\left[\left(\frac{1}{x} + \frac{1}{y} + \frac{1}{z}\right) - 3(x + y + z)\right] \ge 0 \\
&\iff \frac{1}{x} + \frac{1}{y} + \frac{1}{z} \ge 3(x + y + z) \iff (5) \text{ của VD 2.}
\end{aligned}$$

**Ví dụ 5.** *Cho tam giác $ABC$. Chứng minh rằng:*
$$\frac{1}{\sin^2\frac{A}{2}} + \frac{1}{\sin^2\frac{B}{2}} + \frac{1}{\sin^2\frac{C}{2}} \ge 2\left(\operatorname{tg}\frac{A}{2} + \operatorname{tg}\frac{B}{2} + \operatorname{tg}\frac{C}{2}\right)\left(\frac{1}{\sin A} + \frac{1}{\sin B} + \frac{1}{\sin C}\right). \qquad (9)$$

**Lời giải.** Biến đổi vế trái (9) như VD 4:
$$\begin{aligned}
(9) &\iff \frac{1}{x^2} + \frac{1}{y^2} + \frac{1}{z^2} + 3 \ge 2(x + y + z)\left(\frac{1 + x^2}{2x} + \frac{1 + y^2}{2y} + \frac{1 + z^2}{2z}\right) \\
&\iff \frac{1}{x^2} + \frac{1}{y^2} + \frac{1}{z^2} + 3(xy + yz + zx) \ge (x + y + z)^2 + (x + y + z)\left(\frac{1}{x} + \frac{1}{y} + \frac{1}{z}\right) \\
&\iff \frac{1}{x^2} + \frac{1}{y^2} + \frac{1}{z^2} - \left(\frac{1}{xy} + \frac{1}{yz} + \frac{1}{zx}\right) \ge x^2 + y^2 + z^2 - (xy + yz + zx) \\
&\iff \left(\frac{1}{x} - \frac{1}{y}\right)^2 + \left(\frac{1}{y} - \frac{1}{z}\right)^2 + \left(\frac{1}{z} - \frac{1}{x}\right)^2 \ge (x - y)^2 + (y - z)^2 + (z - x)^2 \\
&\iff \left(\frac{x - y}{xy}\right)^2 (1 - xy)(1 + xy) + \left(\frac{y - z}{yz}\right)^2 (1 - yz)(1 + yz) + \left(\frac{z - x}{zx}\right)^2 (1 - zx)(1 + zx) \ge 0. \qquad (10)
\end{aligned}$$
Vì $x > 0, y > 0, z > 0$, $xy + yz + zx = 1$ nên $1 > xy, 1 > yz, 1 > zx \Rightarrow$ BĐT (10) đúng.

Đẳng thức ở (10) xảy ra $\iff x = y = z \iff \triangle ABC$ đều.

---

Với hướng giải trình bày ở trên các bạn có thể giải quyết một cách rất tự nhiên các bài toán trong bài viết cùng chủ đề của tác giả Nguyễn Phú Chiến và bài T8/286 trên THTT 4/2001. Cuối cùng mời các bạn làm thêm các bài tập sau, trong đó để viết gọn ta kí hiệu $A_1 = \dfrac{A}{2}, B_1 = \dfrac{B}{2}, C_1 = \dfrac{C}{2}$.

### Bài tập tự luyện

**Bài 1.** Cho tam giác $ABC$. Chứng minh rằng:

1) $\operatorname{cotg} A + \operatorname{cotg} B + \operatorname{cotg} C + \operatorname{cotg} A_1 \operatorname{cotg} B_1 \operatorname{cotg} C_1 \ge 2\left(\dfrac{1}{\sin A} + \dfrac{1}{\sin B} + \dfrac{1}{\sin C}\right)$

2) $\operatorname{cotg} A_1 + \operatorname{cotg} B_1 + \operatorname{cotg} C_1 \ge 2(\operatorname{cotg} A + \operatorname{cotg} B + \operatorname{cotg} C) + \sqrt{3}$

3) $\operatorname{cotg} A + \operatorname{cotg} B + \operatorname{cotg} C + 3\sqrt{3} \le 2\left(\dfrac{1}{\sin A} + \dfrac{1}{\sin B} + \dfrac{1}{\sin C}\right)$

4) $\operatorname{cotg} A_1 \operatorname{cotg} B_1 \operatorname{tg} C_1 + \operatorname{cotg} B_1 \operatorname{cotg} C_1 \operatorname{tg} A_1 + \operatorname{cotg} C_1 \operatorname{cotg} A_1 \operatorname{tg} B_1 \ge 3(\operatorname{tg} A_1 + \operatorname{tg} B_1 + \operatorname{tg} C_1)$

5) $\operatorname{cotg}^2 A_1 + \operatorname{cotg}^2 B_1 + \operatorname{cotg}^2 C_1 \ge 3(\operatorname{tg} A_1 + \operatorname{tg} B_1 + \operatorname{tg} C_1)^2$

6) $\operatorname{cotg}^2 A_1 + \operatorname{cotg}^2 B_1 + \operatorname{cotg}^2 C_1 + 3(\operatorname{tg} A_1 + \operatorname{tg} B_1 + \operatorname{tg} C_1)^2 \ge 2(\operatorname{cotg} A_1 \operatorname{cotg} B_1 + \operatorname{cotg} B_1 \operatorname{cotg} C_1 + \operatorname{cotg} C_1 \operatorname{cotg} A_1)$

7) $\left(\dfrac{1}{\sin A} + \dfrac{1}{\sin B} + \dfrac{1}{\sin C}\right)(\operatorname{cotg} A_1 + \operatorname{cotg} B_1 + \operatorname{cotg} C_1) \ge 2(\operatorname{cotg} A_1 \operatorname{cotg} B_1 + \operatorname{cotg} B_1 \operatorname{cotg} C_1 + \operatorname{cotg} C_1 \operatorname{cotg} A_1)$

**Bài 2.** Cho tam giác $ABC$ nhọn. Chứng minh:

1) $\left(1 + \dfrac{1}{\cos A}\right)\left(1 + \dfrac{1}{\cos B}\right)\left(1 + \dfrac{1}{\cos C}\right) \ge (\operatorname{cotg} A_1 + \operatorname{cotg} B_1 + \operatorname{cotg} C_1)^2$

2) $(\operatorname{tg}^2 A_1 \operatorname{tg}^2 B_1 + \operatorname{tg}^2 B_1 \operatorname{tg}^2 C_1 + \operatorname{tg}^2 C_1 \operatorname{tg}^2 A_1)(\operatorname{tg} A + \operatorname{tg} B + \operatorname{tg} C)^2 \ge \operatorname{cotg}^2 A_1 + \operatorname{cotg}^2 B_1 + \operatorname{cotg}^2 C_1$

**Bài 3.** Cho tam giác $ABC$, tìm giá trị nhỏ nhất của:

1) $P = \dfrac{\operatorname{cotg} A_1 + \operatorname{cotg} B_1 + \operatorname{cotg} C_1}{\sqrt{\dfrac{1}{\sin A} + \dfrac{1}{\sin B} + \dfrac{1}{\sin C}}}$

2) $Q = \dfrac{\dfrac{1}{\sin A} + \dfrac{1}{\sin B} + \dfrac{1}{\sin C}}{\sqrt[3]{\operatorname{tg} A_1 + \operatorname{tg} B_1 + \operatorname{tg} C_1}}$

**Bài 4.** Cho tam giác $ABC$ nhọn, tìm giá trị nhỏ nhất của biểu thức:
$$\frac{\operatorname{tg} A + \operatorname{tg} B + \operatorname{tg} C}{\sqrt[3]{\operatorname{cotg} A_1 \operatorname{cotg} B_1 + \operatorname{cotg} B_1 \operatorname{cotg} C_1 + \operatorname{cotg} C_1 \operatorname{cotg} A_1}}.$$
