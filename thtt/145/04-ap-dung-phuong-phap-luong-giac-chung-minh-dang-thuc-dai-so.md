---
layout: thtt_article
title: "Áp dụng phương pháp lượng giác để chứng minh các đẳng thức đại số"
slug: "04-ap-dung-phuong-phap-luong-giac-chung-minh-dang-thuc-dai-so"
section: "Tìm hiểu sâu thêm toán học phổ thông"
author: "Nguyễn Văn Mậu"
issue: 145
month: "9–10"
year: 1985
magazine_pages: "6–8"
lang: vi
permalink: /thtt/145/04-ap-dung-phuong-phap-luong-giac-chung-minh-dang-thuc-dai-so/
---

Trong chương trình toán phổ thông trung học chúng ta thường gặp những bài toán về chứng minh các đẳng thức có điều kiện. Xuất phát từ một loại ràng buộc ban đầu ta cần phải kiểm tra tính đúng đắn của những đẳng thức khác. Các phương pháp cơ bản để giải chúng thường dựa vào các hằng đẳng thức đáng nhớ, các đồng nhất thức, các phép biến đổi đại số tương đương (như phân tích ra thừa số, đặt thừa số chung, mũ hóa...). Trong những năm cuối bậc phổ thông trung học, sau khi đã thành thạo các công thức biến đổi lượng giác, thì chúng ta lại được trang bị thêm một phương pháp hiệu lực khác, đó là *phương pháp lượng giác*. Phương pháp này rất đa dạng, tuy nhiên việc sử dụng chúng không phải là dễ. Cái khó ở đây là việc chọn phương án xử lý. Trong mỗi bài toán cụ thể, tùy theo từng đặc thù riêng cần phải biết chọn một loại biến đổi thích hợp (những bài có từ hai loại biến đổi trở lên thường được xem là loại toán khó). Trên các trang báo *Toán học và Tuổi trẻ*, các bạn đã có nhiều dịp làm quen và thử sức với nhiều bài toán và những bài viết về các ứng dụng khác nhau của lượng giác trong đại số, hình học.

Trong bài này, chúng tôi muốn giới thiệu với các bạn một cách tương đối hệ thống một số dạng đẳng thức mà cơ sở xuất phát của chúng bắt nguồn từ các đẳng thức quen thuộc trong tam giác.

## 1. Các hệ thức cơ bản

### Bài toán 1

*Chứng minh rằng điều kiện cần và đủ để*

$$\operatorname{tg}A + \operatorname{tg}B + \operatorname{tg}C = \operatorname{tg}A \operatorname{tg}B \operatorname{tg}C \tag{1}$$

*là $A + B + C = k\pi$ ($A, B, C \ne \dfrac{\pi}{2} + n\pi$).*

**Giải:** Ta có

$$\begin{aligned}
(1) &\iff \operatorname{tg}A + \operatorname{tg}B + \operatorname{tg}C(1 - \operatorname{tg}A\operatorname{tg}B) = 0 \\
&\iff \left[\begin{array}{l}
\begin{cases} \operatorname{tg}A\operatorname{tg}B = 1 \\ \operatorname{tg}A + \operatorname{tg}B = 0 \end{cases} \\
\dfrac{\operatorname{tg}A + \operatorname{tg}B}{1 - \operatorname{tg}A\operatorname{tg}B} + \operatorname{tg}C = 0
\end{array}\right. \\
&\iff \left[\begin{array}{l}
\begin{cases} \cos(A + B) = 0 \\ \sin(A + B) = 0 \end{cases} \quad (\text{không xảy ra}) \\
\sin(A + B + C) = 0
\end{array}\right. \\
&\iff \sin(A + B + C) = 0 \iff A + B + C = k\pi.
\end{aligned}$$

### Bài toán 2

*Chứng minh rằng điều kiện cần và đủ để*

$$\operatorname{tg}A\operatorname{tg}B + \operatorname{tg}B\operatorname{tg}C + \operatorname{tg}C\operatorname{tg}A = 1 \tag{2}$$

*là*

$$\begin{cases} A + B + C = \dfrac{\pi}{2} + k\pi \\ A, B, C \ne \dfrac{\pi}{2} + n\pi. \end{cases}$$

**Giải:** $(2) \iff \operatorname{tg}B(\operatorname{tg}A + \operatorname{tg}C) = 1 - \operatorname{tg}A\operatorname{tg}C$ $(2')$.

a) Nếu $\operatorname{tg}A\operatorname{tg}C = 1$ thì $\operatorname{tg}B(\operatorname{tg}A + \operatorname{tg}C) = 0$. Khi đó

$$(2') \iff \left[\begin{array}{l}
\begin{cases} \operatorname{tg}A\operatorname{tg}C = 1 \\ \operatorname{tg}A + \operatorname{tg}C = 0 \end{cases} \quad (\text{không xảy ra}) \\
\begin{cases} \operatorname{tg}A\operatorname{tg}C = 1 \\ \operatorname{tg}B = 0 \end{cases}
\end{array}\right.
\iff \begin{cases} \cos(A + C) = 0 \\ \sin B = 0 \end{cases}$$

$$\iff \begin{cases} A + C = \dfrac{\pi}{2} + m\pi \\ B = n\pi \end{cases} \iff \begin{cases} A + C = \dfrac{\pi}{2} + m\pi \\ A + B + C = \dfrac{\pi}{2} + (n + m)\pi. \end{cases}$$

b) Nếu $\operatorname{tg}A\operatorname{tg}C \ne 1$ thì

$$\begin{aligned}
(2) &\iff \operatorname{tg}B \cdot \frac{\operatorname{tg}A + \operatorname{tg}C}{1 - \operatorname{tg}A\operatorname{tg}C} = 1 \\
&\iff \operatorname{tg}B\operatorname{tg}(A + C) = 1 \iff \cos(A + B + C) = 0 \\
&\iff A + B + C = \frac{\pi}{2} + k\pi.
\end{aligned}$$

Kết hợp cả hai trường hợp a) và b) ta được đpcm.

### Bài toán 3

*Chứng minh rằng điều kiện cần và đủ để*

$$\cos^2 A + \cos^2 B + \cos^2 C + 2\cos A\cos B\cos C = 1$$

*là*

$$\cos\frac{A+B+C}{2}\cos\frac{A+B-C}{2}\cos\frac{B+C-A}{2}\cos\frac{A+C-B}{2} = 0. \tag{3}$$

**Giải:**

$$\begin{aligned}
(3) &\iff 1 - \cos^2 A - \cos^2 B - \cos^2 C - 2\cos A\cos B\cos C = 0 \\
&\iff (1 - \cos^2 A)(1 - \cos^2 B) - (\cos^2 A\cos^2 B + 2\cos A\cos B\cos C + \cos^2 C) = 0 \\
&\iff (\sin A\sin B)^2 - (\cos A\cos B + \cos C)^2 = 0 \\
&\iff (\sin A\sin B - \cos A\cos B - \cos C)(\sin A\sin B + \cos A\cos B + \cos C) = 0 \\
&\iff [\cos(A + B) + \cos C][\cos(A - B) + \cos C] = 0 \\
&\iff 4\cos\frac{A+B+C}{2}\cos\frac{A+B-C}{2}\cos\frac{A+C-B}{2}\cos\frac{B+C-A}{2} = 0 \quad (\text{đpcm}).
\end{aligned}$$

Bằng phương pháp tương tự, ta dễ dàng chứng minh các hệ thức cơ bản sau đây:

### Bài toán 4

*Chứng minh rằng điều kiện cần và đủ để*

$$\operatorname{tg}A + \operatorname{tg}B + \operatorname{tg}C - \operatorname{tg}A\operatorname{tg}B\operatorname{tg}C = 1 - \operatorname{tg}A\operatorname{tg}B - \operatorname{tg}B\operatorname{tg}C - \operatorname{tg}C\operatorname{tg}A$$

*là $A + B + C = \dfrac{\pi}{4} + k\pi$; $A, B, C \ne \dfrac{\pi}{2} + n\pi$.*

### Bài toán 5

*Chứng minh rằng điều kiện cần và đủ để*

$$\frac{1 + \operatorname{tg}A}{1 - \operatorname{tg}A} + \frac{1 + \operatorname{tg}B}{1 - \operatorname{tg}B} + \frac{1 + \operatorname{tg}C}{1 - \operatorname{tg}C} = \frac{1 + \operatorname{tg}A}{1 - \operatorname{tg}A}\cdot\frac{1 + \operatorname{tg}B}{1 - \operatorname{tg}B}\cdot\frac{1 + \operatorname{tg}C}{1 - \operatorname{tg}C}$$

*là $A + B + C = \dfrac{\pi}{4} + k\pi$; $A, B, C \ne \dfrac{\pi}{2} + n\pi$, $A, B, C \ne \dfrac{\pi}{4} + n\pi$.*

### Bài toán 6

*Chứng minh rằng điều kiện cần và đủ để $\sin^2 A + \sin^2 B + \sin^2(A + B) = 2$ là $\cos A\cos B\cos(A + B) = 0$.*

## 2. Áp dụng

### Ví dụ 1

*Cho $ab \ne -1$, $bc \ne -1$, $ca \ne -1$. Chứng minh rằng:*

$$\frac{a - b}{1 + ab} + \frac{b - c}{1 + bc} + \frac{c - a}{1 + ca} = \frac{a - b}{1 + ab}\cdot\frac{b - c}{1 + bc}\cdot\frac{c - a}{1 + ca}. \tag{4}$$

**Giải:** Đặt $a = \operatorname{tg}A$, $b = \operatorname{tg}B$, $c = \operatorname{tg}C$ và sử dụng công thức $\dfrac{\operatorname{tg}A - \operatorname{tg}B}{1 + \operatorname{tg}A\operatorname{tg}B} = \operatorname{tg}(A - B)$ ta có thể viết $(4)$ dưới dạng:

$$\operatorname{tg}(A - B) + \operatorname{tg}(B - C) + \operatorname{tg}(C - A) = \operatorname{tg}(A - B)\operatorname{tg}(B - C)\operatorname{tg}(C - A).$$

Đẳng thức này đúng vì $(A - B) + (B - C) + (C - A) = k\pi$ (với $k = 0$) (xem Bài toán 1).

### Ví dụ 2

*Cho $xy + yz + zx = 1$; $xyz \ne 0$ $(5)$. Chứng minh rằng*

$$\left(x - \frac{1}{x}\right)\left(y - \frac{1}{y}\right) + \left(y - \frac{1}{y}\right)\left(z - \frac{1}{z}\right) + \left(z - \frac{1}{z}\right)\left(x - \frac{1}{x}\right) = 4. \tag{6}$$

**Giải:** Đặt $x = \operatorname{tg}A$, $y = \operatorname{tg}B$, $z = \operatorname{tg}C$ thì $(5) \iff \operatorname{tg}A\operatorname{tg}B + \operatorname{tg}B\operatorname{tg}C + \operatorname{tg}C\operatorname{tg}A = 1$. Theo Bài toán 2 thì $A + B + C = \dfrac{\pi}{2} + k\pi$, do vậy $2A + 2B + 2C = \pi + 2k\pi$. Theo Bài toán 1 thì

$$\operatorname{tg}2A + \operatorname{tg}2B + \operatorname{tg}2C = \operatorname{tg}2A\operatorname{tg}2B\operatorname{tg}2C,$$

hay

$$\operatorname{cotg}2A\operatorname{cotg}2B + \operatorname{cotg}2B\operatorname{cotg}2C + \operatorname{cotg}2C\operatorname{cotg}2A = 1.$$

Khai triển góc nhân đôi ta được $(6)$.

### Ví dụ 3

*Cho $x + y + z = xyz$; $x, y, z \ne \pm\dfrac{\sqrt{3}}{3}$ $(7)$. Chứng minh rằng*

$$\frac{3x - x^3}{1 - 3x^2} + \frac{3y - y^3}{1 - 3y^2} + \frac{3z - z^3}{1 - 3z^2} = \frac{3x - x^3}{1 - 3x^2}\cdot\frac{3y - y^3}{1 - 3y^2}\cdot\frac{3z - z^3}{1 - 3z^2}. \tag{8}$$

**Giải:** Đặt $x = \operatorname{tg}A$, $y = \operatorname{tg}B$, $z = \operatorname{tg}C$ thì $(7) \iff \operatorname{tg}A + \operatorname{tg}B + \operatorname{tg}C = \operatorname{tg}A\operatorname{tg}B\operatorname{tg}C$. Theo Bài toán 1 thì $A + B + C = k\pi$, vậy $3A + 3B + 3C = 3k\pi$. Cũng theo Bài toán 1 thì

$$\operatorname{tg}3A + \operatorname{tg}3B + \operatorname{tg}3C = \operatorname{tg}3A\operatorname{tg}3B\operatorname{tg}3C.$$

Sử dụng công thức khai triển góc nhân ba ta được $(8)$.

### Ví dụ 4

*Cho $x + y + z - xyz = 1 - xy - yz - zx$; $xyz \ne 0$ $(9)$. Chứng minh rằng*

$$\frac{1 - x^2}{x} + \frac{1 - y^2}{y} + \frac{1 - z^2}{z} = \frac{1}{4}\cdot\frac{1 - x^2}{x}\cdot\frac{1 - y^2}{y}\cdot\frac{1 - z^2}{z}. \tag{10}$$

**Giải:** Đặt $x = \operatorname{tg}A$, $y = \operatorname{tg}B$, $z = \operatorname{tg}C$ thì $(9) \iff A + B + C = \dfrac{\pi}{4} + k\pi$ (Bài toán 4). Do vậy:

$$2A + 2B + 2C = \frac{\pi}{2} + 2k\pi.$$

Theo Bài toán 2 thì

$$\operatorname{cotg}2A + \operatorname{cotg}2B + \operatorname{cotg}2C = \operatorname{cotg}2A\operatorname{cotg}2B\operatorname{cotg}2C.$$

Khai triển công thức góc nhân đôi ta được $(10)$.

### Ví dụ 5

*Cho $x^2 + y^2 + z^2 + 2xyz = 1$; $x > 0, y > 0, z > 0$ $(11)$. Chứng minh rằng:*

$$1 + xyz = x\sqrt{(1 - y^2)(1 - z^2)} + y\sqrt{(1 - z^2)(1 - x^2)} + z\sqrt{(1 - x^2)(1 - y^2)}. \tag{12}$$

**Giải:** Từ $(11)$ suy ra $0 < x < 1$, $0 < y < 1$, $0 < z < 1$. Đặt $x = \cos A$, $y = \cos B$, $z = \cos C$ với $0 < A, B, C < \dfrac{\pi}{2}$ thì

$$(11) \iff \cos^2 A + \cos^2 B + \cos^2 C + 2\cos A\cos B\cos C = 1$$

$$\iff \cos\frac{A+B+C}{2}\cos\frac{A+B-C}{2}\cos\frac{A+C-B}{2}\cos\frac{B+C-A}{2} = 0 \quad (\text{xem Bài toán 3}).$$

Do $0 < A, B, C < \dfrac{\pi}{2}$ nên

$$\cos\frac{A+B-C}{2}\cdot\cos\frac{A+C-B}{2}\cdot\cos\frac{B+C-A}{2} \ne 0.$$

Vậy $\cos\dfrac{A+B+C}{2} = 0$ hay $\dfrac{A+B+C}{2} = \dfrac{\pi}{2} \implies \cos(A + B + C) = -1$

$$\iff \cos A\cos B\cos C - \cos A\sin B\sin C - \cos B\sin A\sin C - \cos C\sin A\sin B = -1.$$

Từ đó, ta nhận được $(12)$.

### Ví dụ 6

*Cho $xy + yz + zx = 1$ $(13)$. Chứng minh rằng*

$$x + y + z - 3xyz = x(y^2 + z^2) + y(z^2 + x^2) + z(x^2 + y^2). \tag{14}$$

**Giải:** Đặt $x = \operatorname{tg}A$, $y = \operatorname{tg}B$, $z = \operatorname{tg}C$ ta được

$$(13) \iff A + B + C = \frac{\pi}{2} + k\pi \iff 2A + 2B + 2C = \pi + 2k\pi.$$

Suy ra $\sin(2A + 2B + 2C) = 0$, hay

$$\sin 2A\sin 2B\sin 2C = \sin 2A\cos 2B\cos 2C + \sin 2B\cos 2A\cos 2C + \sin 2C\cos 2A\cos 2B.$$

Chia hai vế cho $\cos^2 A\cos^2 B\cos^2 C$ ta được:

$$4\operatorname{tg}A\operatorname{tg}B\operatorname{tg}C = \operatorname{tg}A(1 - \operatorname{tg}^2 B)(1 - \operatorname{tg}^2 C) + \operatorname{tg}B(1 - \operatorname{tg}^2 A)(1 - \operatorname{tg}^2 C) + \operatorname{tg}C(1 - \operatorname{tg}^2 A)(1 - \operatorname{tg}^2 B).$$

Từ đây ta dễ dàng đi đến $(14)$.

## Bài tập tự giải

Bây giờ mời các bạn hãy vận dụng phương pháp đã trình bày để tự giải một số bài toán sau đây:

1. Cho $x_1, x_2, x_3$ là các nghiệm của phương trình $x^3 + ax^2 + x + b = 0$. Chứng minh rằng

$$\left(x_1 - \frac{1}{x_1}\right)\left(x_2 - \frac{1}{x_2}\right) + \left(x_2 - \frac{1}{x_2}\right)\left(x_3 - \frac{1}{x_3}\right) + \left(x_3 - \frac{1}{x_3}\right)\left(x_1 - \frac{1}{x_1}\right) = 4.$$

2. Cho

$$\frac{1 + x}{1 - x} + \frac{1 + y}{1 - y} + \frac{1 + z}{1 - z} = \frac{1 + x}{1 - x}\cdot\frac{1 + y}{1 - y}\cdot\frac{1 + z}{1 - z}, \qquad x, y, z \ne 1.$$

Chứng minh rằng:

- a) $x + y + z - xyz = xy + yz + zx - 1$;
- b) $\dfrac{2(x + y)(1 - xy)}{(1 + x^2)(1 + y^2)} = \dfrac{1 - z^2}{1 + z^2}$;
- c) $\dfrac{(1 - xy)^2 - (x + y)^2}{(1 + x^2)(1 + y^2)} = \dfrac{2z}{1 + z^2}$.
