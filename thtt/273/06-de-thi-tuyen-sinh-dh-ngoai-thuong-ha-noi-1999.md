---
layout: thtt_article
title: "Đề thi và hướng dẫn giải tuyển sinh môn Toán vào Trường Đại học Ngoại thương Hà Nội 1999"
slug: "06-de-thi-tuyen-sinh-dh-ngoai-thuong-ha-noi-1999"
section: "Các kì thi toán"
author: "Lê Thống Nhất"
issue: 273
month: "03"
year: 2000
magazine_pages: "7, 11"
pages: "7, 11"
lang: vi
permalink: /thtt/273/06-de-thi-tuyen-sinh-dh-ngoai-thuong-ha-noi-1999/
---

## Đề thi

### Phần A. Phần dành cho tất cả thí sinh

**Câu I.**
1. Khảo sát sự biến thiên và vẽ đồ thị hàm số:
   $$y = \frac{x^2 - x + 1}{x - 1}.$$
2. Tìm hai điểm $A, B$ thuộc hai nhánh khác nhau của đồ thị để khoảng cách giữa chúng là nhỏ nhất.

**Câu II.**
1. Giải phương trình lượng giác:
   $$\sin^3 x \cos 3x + \cos^3 x \sin 3x = \sin^3 4x.$$
2. Các góc của $\triangle ABC$ thỏa mãn:
   $$\operatorname{cotg} A + \operatorname{cotg} B + \operatorname{cotg} C = \operatorname{tg}\frac{A}{2} + \operatorname{tg}\frac{B}{2} + \operatorname{tg}\frac{C}{2}.$$
   Chứng minh rằng $\triangle ABC$ đều.

**Câu III.**
1. Giải phương trình:
   $$\sqrt{3 - x + x^2} - \sqrt{2 + x - x^2} = 1.$$
2. Giải hệ phương trình:
   $$\begin{cases}(x + y)\left(1 + \dfrac{1}{xy}\right) = 5 \\ (x^2 + y^2)\left(1 + \dfrac{1}{x^2 y^2}\right) = 49.\end{cases}$$
3. Cho các số $x, y$ thay đổi thỏa mãn điều kiện $x \ge 0, y \ge 0$ và $x + y = 1$. Hãy tìm giá trị lớn nhất và giá trị nhỏ nhất của biểu thức $P = 3^x + 9^y$.

**Câu IV.** Cho họ đường tròn:
$$x^2 + y^2 - 2mx - 2(m + 1)y + 2m - 1 = 0.$$
1. Chứng minh rằng khi $m$ thay đổi, họ đường tròn luôn luôn đi qua hai điểm cố định.
2. Chứng minh rằng với mọi $m$, họ đường tròn luôn luôn cắt trục tung tại hai điểm phân biệt.

### Phần B. Phần dành cho từng loại đối tượng thí sinh

**Câu Va** *(cho thí sinh thi theo chương trình phân ban)*: Tính tích phân:
$$\int_0^1 \frac{dx}{(x^2 + 3x + 2)^2}.$$

**Câu Vb** *(cho thí sinh thi theo chương trình ban khoa học tự nhiên và kĩ thuật – ban B)*: Tính tích phân:
$$\int_0^1 \frac{dx}{x^2 + 3x + 2}.$$

## Hướng dẫn giải

**Câu I.**
1. Bạn đọc tự giải.
2. Viết hàm số dưới dạng $y = x + \dfrac{1}{x - 1}$.

Điểm $A(x_1, y_1)$ thuộc nhánh bên phải đường tiệm cận đứng có tọa độ là:
$$x_1 = 1 + \alpha, \quad y_1 = 1 + \alpha + \frac{1}{\alpha} \quad (\alpha > 0).$$
Điểm $B(x_2, y_2)$ thuộc nhánh bên trái có tọa độ là:
$$x_2 = 1 - \beta, \quad y_2 = 1 - \beta - \frac{1}{\beta} \quad (\beta > 0).$$

Nếu $AB = d$ thì:
$$\begin{aligned}
d^2 &= (x_1 - x_2)^2 + (y_1 - y_2)^2 = (\alpha + \beta)^2 + \left(\alpha + \frac{1}{\alpha} + \beta + \frac{1}{\beta}\right)^2 \\
&= (\alpha + \beta)^2 + \left[(\alpha + \beta)\left(1 + \frac{1}{\alpha\beta}\right)\right]^2 = (\alpha + \beta)^2 \left[1 + \left(1 + \frac{1}{\alpha\beta}\right)^2\right] \\
&\ge 4\alpha\beta\left[2 + \frac{2}{\alpha\beta} + \frac{1}{(\alpha\beta)^2}\right] = 4\left(2\alpha\beta + \frac{1}{\alpha\beta} + 2\right) \ge 4(2\sqrt{2} + 2) = 8(\sqrt{2} + 1).
\end{aligned}$$

Đẳng thức xảy ra khi và chỉ khi
$$\begin{cases}\alpha = \beta \\ 2\alpha\beta = \dfrac{1}{\alpha\beta}\end{cases} \iff \alpha = \beta = \frac{1}{\sqrt[4]{2}}.$$

Vậy hai điểm $A$ và $B$ cần tìm có hoành độ là:
$$x_1 = 1 + \frac{1}{\sqrt[4]{2}}, \quad x_2 = 1 - \frac{1}{\sqrt[4]{2}}.$$

**Câu II.**
1. Đưa phương trình về:
$$\sin 12x = 0 \iff 12x = k\pi \iff x = \frac{k\pi}{12} \quad (k \in \mathbb{Z}).$$
2. Ta có:
$$\operatorname{cotg} A + \operatorname{cotg} B = \frac{\sin(A + B)}{\sin A \sin B} = \frac{2\sin C}{\cos(A - B) - \cos(A + B)} \ge \frac{2\sin C}{1 + \cos C} = 2\operatorname{tg}\frac{C}{2} \quad (1)$$
(đẳng thức xảy ra khi và chỉ khi $A = B$).

Tương tự ta có:
$$\operatorname{cotg} B + \operatorname{cotg} C \ge 2\operatorname{tg}\frac{A}{2}, \quad (2)$$
$$\operatorname{cotg} C + \operatorname{cotg} A \ge 2\operatorname{tg}\frac{B}{2}. \quad (3)$$

Cộng từng vế dẫn tới:
$$\operatorname{cotg} A + \operatorname{cotg} B + \operatorname{cotg} C \ge \operatorname{tg}\frac{A}{2} + \operatorname{tg}\frac{B}{2} + \operatorname{tg}\frac{C}{2}. \quad (4)$$

$(4)$ trở thành đẳng thức $\iff (1), (2), (3)$ đồng thời trở thành đẳng thức $\iff A = B = C \iff \triangle ABC$ là tam giác đều.

**Câu III.**
1. Giải $\sqrt{3 - x + x^2} - \sqrt{2 + x - x^2} = 1$.

Đặt $x^2 - x = t$, ta được:
$$\sqrt{3 + t} = \sqrt{2 - t} + 1 \quad (-3 \le t \le 2).$$
Thấy ngay $t = 1$ là một nghiệm mà hai vế ngược chiều biến thiên nên nghiệm ấy là duy nhất. Do đó:
$$t = 1 \iff x^2 - x = 1 \iff x = \frac{1 \pm \sqrt{5}}{2}.$$

2. Đặt $x + \dfrac{1}{x} = u$, $y + \dfrac{1}{y} = v$ với $|u| \ge 2, |v| \ge 2$, ta được hệ:
$$\begin{cases}u + v = 5 \\ u^2 + v^2 = 53\end{cases} \iff \begin{cases}u = 7 \\ v = -2\end{cases} \quad \text{hoặc} \quad \begin{cases}u = -2 \\ v = 7.\end{cases}$$

Từ đó ta được $4$ nghiệm là:
$$\begin{cases}x = -1 \\ y = \dfrac{7 \pm 3\sqrt{5}}{2}\end{cases}, \qquad \begin{cases}x = \dfrac{7 \pm 3\sqrt{5}}{2} \\ y = -1.\end{cases}$$

3. Đặt $3^x = t$, do $x \in [0, 1]$ nên $t \in [1, 3]$. Ta có:
$$P = 3^x + 3^{2 - 2x} = t + \frac{9}{t^2},$$
rồi dùng đạo hàm lập bảng biến thiên dẫn tới $\min P = 3\sqrt[3]{\dfrac{9}{4}}$ và $\max P = 10$. Có thể dùng bất đẳng thức để giải.

**Câu IV.**
1. Giả sử họ đường tròn đi qua điểm cố định $M(x, y)$ với mọi $m$. Khi đó:
$$2(1 - x - y)m + (x^2 + y^2 - 2y - 1) = 0, \quad \forall m$$
$$\iff \begin{cases}1 - x - y = 0 \\ x^2 + y^2 - 2y - 1 = 0\end{cases} \iff \begin{cases}x = -1 \\ y = 2\end{cases} \quad \text{hoặc} \quad \begin{cases}x = 1 \\ y = 0.\end{cases}$$
Vậy hai điểm cố định là $M_1(-1, 2)$ và $M_2(1, 0)$.

2. Để tìm giao điểm với trục tung, cho $x = 0$ ta được:
$$y^2 - 2(m + 1)y + 2m - 1 = 0 \quad (*)$$
$$\Delta' = (m + 1)^2 - (2m - 1) = m^2 + 2 > 0 \quad \text{với mọi } m.$$
Vậy $(*)$ luôn có $2$ nghiệm $\iff$ họ đường tròn luôn cắt trục tung tại hai điểm phân biệt.

**Câu Va.**
$$\begin{aligned}
\int_0^1 \frac{dx}{[(x + 1)(x + 2)]^2} &= \int_0^1 \left(\frac{1}{x + 1} - \frac{1}{x + 2}\right)^2 dx \\
&= \int_0^1 \frac{dx}{(x + 1)^2} + \int_0^1 \frac{dx}{(x + 2)^2} - 2\int_0^1 \left(\frac{1}{x + 1} - \frac{1}{x + 2}\right) dx \\
&= \frac{2}{3} + 2\ln 3 - 4\ln 2.
\end{aligned}$$

**Câu Vb.**
$$\int_0^1 \frac{dx}{x^2 + 3x + 2} = \int_0^1 \frac{dx}{(x + 1)(x + 2)} = \int_0^1 \left(\frac{1}{x + 1} - \frac{1}{x + 2}\right) dx = 2\ln 2 - \ln 3.$$

*Hướng dẫn giải: LÊ THỐNG NHẤT*
