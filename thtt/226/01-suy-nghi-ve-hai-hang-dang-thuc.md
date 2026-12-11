---
layout: thtt_article
title: "Suy nghĩ về hai hằng đẳng thức"
slug: "01-suy-nghi-ve-hai-hang-dang-thuc"
section: "Dành cho các bạn Trung học cơ sở"
author: "Hoàng Ngọc Cảnh (Hà Tĩnh)"
issue: 226
month: "04"
year: 1996
magazine_pages: "1, 9"
pages: "1, 9"
lang: vi
permalink: /thtt/226/01-suy-nghi-ve-hai-hang-dang-thuc/
---

Có hai hằng đẳng thức rất quen thuộc với các bạn học sinh giỏi toán, chúng được đưa vào trong chương trình phổ thông như là một bài tập, đó là:
$$a^3 + b^3 + c^3 - 3abc = (a + b + c)(a^2 + b^2 + c^2 - ab - ac - bc) \tag{1}$$
$$(a + b + c)^3 - a^3 - b^3 - c^3 = 3(a + b)(b + c)(c + a). \tag{2}$$

Việc chứng minh chúng các bạn có thể xem trong các sách bồi dưỡng toán. Hai hằng đẳng thức này hầu như bị nhiều người bỏ rơi. Thật là bất công khi mà nó lại đem đến cho ta nhiều điều thú vị. Trước hết ta chú ý rằng từ (1) suy ra:
$$a^3 + b^3 + c^3 = 3abc \iff \left[\begin{array}{l} a + b + c = 0 \\ a = b = c. \end{array}\right. \tag{a}$$

Từ (2) suy ra:
$$(a + b + c)^3 = a^3 + b^3 + c^3 \iff \left[\begin{array}{l} a = -b \\ b = -c \\ c = -a. \end{array}\right. \tag{b}$$

Việc vận dụng hai hằng đẳng thức này thật là hiệu quả và bất ngờ. Sau đây chúng ta cùng xét một số bài toán minh họa.

### Bài 1
Cho $a, b, c$ là các số thực khác $0$ sao cho:
$$a^3b^3 + b^3c^3 + c^3a^3 = 3a^2b^2c^2. \tag{3}$$

Hãy tính giá trị của biểu thức $M = \left(1 + \dfrac{a}{b}\right)\left(1 + \dfrac{b}{c}\right)\left(1 + \dfrac{c}{a}\right)$.

**Lời giải.** Đặt $x = bc$, $y = ac$, $z = ab \Rightarrow xyz \ne 0$.

Từ giả thiết (3) suy ra $x^3 + y^3 + z^3 = 3xyz$, và
$$M = \left(1 + \frac{y}{x}\right)\left(1 + \frac{x}{z}\right)\left(1 + \frac{z}{y}\right).$$

Từ chú ý (a) ta xét hai trường hợp:
1. $x + y + z = 0$. Từ (1), (2) và (a) ta dễ dàng suy ra:
$$3(x + y)(y + z)(x + z) = -3xyz, \text{ suy ra } M = -1.$$
2. Nếu $x = y = z$ (hay $a = b = c$) suy ra $M = 8$.

### Bài 2 *(Câu 3, đề 125, Bộ đề tuyển sinh)*
Giả sử hệ phương trình:
$$\begin{cases} ax + by = c \\ bx + cy = a \\ cx + ay = b \end{cases}$$
có nghiệm. Chứng minh rằng $a^3 + b^3 + c^3 = 3abc$.

**Lời giải.** Do (a) nên ta cần chứng minh:
$$\left[\begin{array}{l} a + b + c = 0 \\ a = b = c. \end{array}\right.$$

Thật vậy, giả sử cặp $(x; y)$ là nghiệm của hệ, cộng cả ba phương trình của hệ theo vế sau đó biến đổi thành:
$$(a + b + c)(x + y - 1) = 0 \iff \left[\begin{array}{l} a + b + c = 0 \\ x + y - 1 = 0. \quad (*) \end{array}\right.$$

Từ $(*)$ thế $y = 1 - x$ vào hệ ta dễ dàng chứng minh được $a = b = c$. Từ đó suy ra điều phải chứng minh.

### Bài 3
Trong mặt phẳng tọa độ vuông góc $Oxy$, hãy tìm tập hợp những điểm $M(x, y)$ sao cho:
$$x^3 - y^3 = 3xy + 1. \tag{4}$$

**Lời giải.**
- Nếu không có cách nhìn nhận sáng suốt, không chú ý đến hằng đẳng thức (1) bạn có thể nhầm tưởng tập hợp $M$ là một đường cong phức tạp.
- Kì thực (4) $\iff x^3 - y^3 - 1 = 3xy \iff \left[\begin{array}{l} x - y - 1 = 0 \\ x = -y = -1. \end{array}\right.$

Vậy tập hợp $M$ là đường thẳng $x - y - 1 = 0$ và điểm $M_0(-1, -1)$.

### Bài 4
Giải phương trình:
$$54x^3 - 9x + \sqrt{2} = 0. \tag{5}$$

**Lời giải.** Ta có $(5) \Rightarrow x^3 - \dfrac{x}{6} + \dfrac{\sqrt{2}}{54} = 0$.

Bây giờ ta tìm cách viết vế trái của phương trình dưới dạng $x^3 + a^3 + b^3 - 3abx$, như vậy $a, b$ thỏa mãn hệ:
$$\begin{cases} a^3 + b^3 = \dfrac{\sqrt{2}}{54} \\ a^3b^3 = \dfrac{1}{18^3}. \end{cases}$$

Suy ra $a^3, b^3$ là nghiệm của phương trình $t^2 - \dfrac{\sqrt{2}}{54}t + \dfrac{1}{18^3} = 0$.

Giải phương trình này ta có $t_1 = t_2 = \dfrac{1}{54\sqrt{2}}$, suy ra $a = b = \dfrac{1}{3\sqrt{2}}$.

Khi đó $(5) \iff (x + a + b)(x^2 + a^2 + b^2 - ax - bx - ab) = 0$.

Vậy phương trình (5) có hai nghiệm là:
$$x_1 = -\frac{2}{3\sqrt{2}}, \qquad x_2 = \frac{1}{3\sqrt{2}}.$$

### Bài 5
Trục căn thức ở mẫu số của biểu thức:
$$A = \frac{1}{4\sqrt[3]{4} + 2\sqrt[3]{2} - 16}.$$

**Lời giải.** Áp dụng (1) coi mẫu số của $A$ có dạng $a + b + c$. Khi đó nhân cả tử số và mẫu số của $A$ với $(a^2 + b^2 + c^2 - ab - ac - bc)$ ta có:
$$A = \frac{16\sqrt[3]{16} + 4\sqrt[3]{4} + 256 + 16 - 64\sqrt[3]{4} - 32\sqrt[3]{2}}{\left(4\sqrt[3]{4}\right)^3 + \left(2\sqrt[3]{2}\right)^3 - 16^3 - 3 \cdot 4\sqrt[3]{4} \cdot 2\sqrt[3]{2} \cdot 16} = \frac{272 - 60\sqrt[3]{4}}{-3056} = \frac{15\sqrt[3]{4} - 68}{764}.$$

---

Sau đây là một số **bài tập đề nghị**:

### Bài 6
Giải các phương trình sau:
a) $6x^3 + 3x - 5 = 0$;
b) $a^3 + bx + c = 0$ ($a \ne 0$). *(Lưu ý: bản in ghi $a^3 + bx + c = 0$, hiểu là phương trình bậc ba $ax^3 + bx + c = 0$).*

### Bài 7
Trục căn thức ở mẫu số của các biểu thức:
$$A = \frac{1}{1 + 3\sqrt[3]{2} - 2\sqrt[3]{4}}; \qquad B = \frac{1}{\sqrt[3]{a} + \sqrt[3]{b} + \sqrt[3]{c}}.$$

### Bài 8
Giải các phương trình lượng giác:
a) $(\sin x + \sin 2x + \sin 3x)^3 = \sin^3 x + \sin^3 2x + \sin^3 3x$;
b) $\sin 3x = 6\sin x - 1$.
