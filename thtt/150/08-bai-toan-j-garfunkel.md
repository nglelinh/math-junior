---
layout: thtt_article
title: "Bài toán J. Garfunkel"
slug: "08-bai-toan-j-garfunkel"
section: "Tìm hiểu sâu thêm toán học phổ thông"
author: "Hoàng Đức Tân"
issue: 150
month: "7–8"
year: 1986
magazine_pages: "14–15"
lang: vi
permalink: /thtt/150/08-bai-toan-j-garfunkel/
---

Vào năm 1966, nhà toán học Mỹ J. Garfunkel đã thực hiện một thí nghiệm thú vị: ông chọn ngẫu nhiên 500 tam giác và dùng máy tính điện tử kiểm tra xem giữa các yếu tố của tam giác (cạnh, trung tuyến, phân giác, đường cao...) có tồn tại quy luật chung nào không. Kết quả là ông phát hiện ra một bất đẳng thức đẹp sau đây.

**Bài toán (J. Garfunkel).** Giả sử $a, b, c$ là độ dài ba cạnh của $\triangle ABC$, còn $h_a, m_b, t_c$ lần lượt là đường cao hạ xuống cạnh $a$, trung tuyến ứng với cạnh $b$ và phân giác trong của góc $C$. Khi đó luôn có:
$$h_a + m_b + t_c \le \frac{\sqrt{3}}{2}(a + b + c). \tag{I}$$

Gần chục năm sau, vào năm 1975, C. S. Gardner (Mỹ) đã chứng minh được giả thuyết của Garfunkel là đúng. Đồng thời với Gardner, Lo và Ting cũng thu được các kết quả tương tự cho tam giác bất kỳ:
$$\frac{1}{2} \le \frac{t_a + m_b + t_c}{a + b + c} \le \frac{\sqrt{3}}{2}, \tag{II}$$
$$\frac{1}{4} \le \frac{h_a + m_b + t_c}{a + b + c} \le \frac{\sqrt{3}}{2}, \tag{III}$$
$$\frac{3}{8} \le \frac{h_a + m_b + m_c}{a + b + c} \le 1, \tag{IV}$$
trong đó các hằng số $\frac{1}{2}, \frac{\sqrt{3}}{2}, \frac{1}{4}, \frac{3}{8}, 1$ đều là tốt nhất.

Dưới đây là phép chứng minh bất đẳng thức (I) theo C. S. Gardner.

### Bổ đề

Giả sử $a + b \le 2c$. Khi đó:
$$m_a + m_b + t_c \le \frac{\sqrt{3}}{2}(a + b + c),$$
và đẳng thức xảy ra khi và chỉ khi $a = b = c$.

**Chứng minh.** Đặt $a = u + x$, $b = u - x$, $c = 2v$, trong đó $|x| < v$ và $v < u \le 2v$. Khi đó:
1. Ta có:
$$t_c^2 = ab\left(1 - \frac{c^2}{(a + b)^2}\right) = (u^2 - x^2)\left(1 - \frac{v^2}{u^2}\right) \le u^2 - v^2,$$
đẳng thức xảy ra khi và chỉ khi $x = 0$ (tức $a = b$).

2. Ta có $2m_a = \sqrt{2(b^2 + c^2) - a^2} = \sqrt{(3u - x)^2 + 8v^2 - 8u^2} =: f(x)$ và $2m_b = f(-x)$. Vì $f''(x) < 0$ nên $f$ là hàm lõm, suy ra theo bất đẳng thức Jensen:
$$m_a + m_b = \frac{1}{2}\big[f(x) + f(-x)\big] \le f(0) = \sqrt{u^2 + 8v^2}. \tag{2}$$

Do đó để chứng minh bổ đề, ta chỉ cần chứng minh:
$$\sqrt{u^2 + 8v^2} + \sqrt{u^2 - v^2} \le \sqrt{3}(u + v), \tag{3}$$
với đẳng thức khi và chỉ khi $u = 2v$. Đặt $y = u/v$ ($1 < y \le 2$) và bình phương hai vế của (3), ta thu được bất đẳng thức tương đương:
$$2\sqrt{(y^2 + 8)(y^2 - 1)} \le 6y + y^2 - 4 \iff 4(y^2 + 8)(y^2 - 1) \le (y^2 + 6y - 4)^2 \iff (2 - y)^3(2 + y) \ge 0.$$
Điều này hiển nhiên đúng vì $1 < y \le 2$. Bổ đề được chứng minh.

### Chứng minh bất đẳng thức (I)

Vì $h_a \le t_a \le m_a$, từ bổ đề ta suy ra ngay:
$$h_a + m_b + t_c \le \frac{\sqrt{3}}{2}(a + b + c) \quad \text{nếu } a + b \le 2c \text{ hoặc } b + c \le 2a. \tag{4}$$

Do đó ta chỉ cần xét trường hợp còn lại: $a + b \ge 2c$ và $b + c \ge 2a$. Cộng hai bất đẳng thức này lại cho $a + c \le 2b$, từ đó suy ra:
$$4a + 2c \le 2(b + c) + (a + b) = a + 3b + 2c \implies a \le b,$$
$$2a + 4c \le (b + c) + 2(a + b) = 2a + 3b + c \implies c \le b,$$
và hơn nữa $b \le 2a + 2c - b \le 3a$, tương tự $b \le 3c$.

Bây giờ ta chứng minh:
$$h_a - h_b \le m_a - m_b. \tag{5}$$
Thật vậy, nếu (5) đúng thì kết hợp với $a + c \le 2b$ và bổ đề ta có ngay:
$$h_a + m_b + t_c \le m_a + h_b + t_c \le m_a + t_b + m_c \le \frac{\sqrt{3}}{2}(a + b + c).$$

Không giảm tổng quát, chuẩn hóa $b = 1$. Khi đó $\frac{1}{3} \le a \le 1$, $\frac{1}{3} \le c \le 1$, $2a \le 1 + c$, $2c \le 1 + a$, $a + c > 1$. Gọi $S$ là diện tích tam giác:
$$16S^2 = (1 + a + c)(1 + a - c)(c + 1 - a)(c - 1 + a) = 2(1 + a^2)c^2 - c^4 - (1 - a^2)^2.$$
Vế phải là hàm tăng ngặt theo $c$ trên đoạn $\frac{1}{3} \le c \le 1$. Thay $c$ bởi $\frac{1 + a}{2}$ (vì $2c \le 1 + a$) ta thu được:
$$16S^2 \le \frac{3}{16}(3 - a)(3a - 1)(1 + a)^2,$$
suy ra:
$$h_a - h_b = \frac{2S(1 - a)}{a} \le \frac{\sqrt{3}}{8}\cdot \frac{1 - a^2}{a}\sqrt{(3 - a)(3a - 1)}. \tag{6}$$

Mặt khác, từ $2m_a = (2 + 2c^2 - a^2)^{1/2}$, $2m_b = (2a^2 + 2c^2 - 1)^{1/2}$ và bất đẳng thức $\sqrt{s} - \sqrt{t} \ge \frac{s - t}{\sqrt{2(s + t)}}$ ($\forall s, t > 0$), ta có:
$$m_a - m_b \ge \frac{3}{2}\cdot\frac{1 - a^2}{\sqrt{2(a^2 + 4c^2 + 1)}}.$$
Thay $c$ bởi $\frac{1 + a}{2}$ ở mẫu số (do $2c \le 1 + a$) cho:
$$m_a - m_b \ge \frac{3}{4}\cdot\frac{1 - a^2}{\sqrt{1 + a + a^2}}. \tag{7}$$

Cuối cùng, nhận xét rằng với mọi $a$:
$$(1 - a)^2(3a^2 - a + 3) \ge 0 \iff 2\sqrt{3}\,a \ge \sqrt{(1 + a + a^2)(3 - a)(3a - 1)}. \tag{8}$$

Từ (6), (7) và (8) suy ra ngay bất đẳng thức (5), hoàn tất phép chứng minh bất đẳng thức (I) của J. Garfunkel (đẳng thức xảy ra khi và chỉ khi $a = b = c$).
