---
layout: thtt_article
title: "Suy nghĩ về một bài toán của Jack Garfulkel"
slug: "09-suy-nghi-ve-mot-bai-toan-cua-jack-garfulkel"
section: "Bạn đọc tìm tòi"
author: "Phạm Gia Vĩnh Anh (Lớp 11A1, Khối PTC Toán–Tin, ĐHSP Hà Nội)"
issue: 287
month: "05"
year: 2001
magazine_pages: "10–11"
pages: "10–11"
lang: vi
permalink: /thtt/287/09-suy-nghi-ve-mot-bai-toan-cua-jack-garfulkel/
---

Trong báo THTT số 206 (8/1999) có bài *"Lời giải một bài toán mở của Jack Garfulkel"* của TS. Nguyễn Minh Hà. Ở phần cuối của bài báo, tác giả đã giới thiệu một loạt các bất đẳng thức hình học do Jack Garfulkel nêu ra, trong đó có bất đẳng thức sau:

**Bài toán 1.** Cho tam giác $ABC$, chứng minh rằng
$$m_a + l_b + h_c \le \frac{\sqrt{3}}{2}(a + b + c). \qquad (1)$$

Ta sử dụng các kí hiệu quen thuộc đối với tam giác $ABC$: $a, b, c$ là độ dài các cạnh đối diện với các đỉnh $A, B, C$; $m_a, m_b, m_c$ là độ dài các trung tuyến xuất phát từ các đỉnh $A, B, C$; $l_a, l_b, l_c$ là độ dài các phân giác xuất phát từ các đỉnh $A, B, C$; $h_a, h_b, h_c$ là độ dài các đường cao xuất phát từ các đỉnh $A, B, C$.

Bất đẳng thức $(1)$ đã được chứng minh bởi nhà toán học Mỹ C. S. Gardner. Tuy nhiên, phép chứng minh của C. S. Gardner quá dài và phức tạp (có thể tìm thấy phép chứng minh này ở các trang 321–323 trong cuốn *"1000 bài toán sơ cấp – bất đẳng thức hình học"* của TS. Phan Huy Khải, NXB Hà Nội – 1998). Hơn nữa phép chứng minh này còn dùng những kiến thức về giải tích mà không phải học sinh phổ thông nào cũng biết.

Bài viết này sẽ giới thiệu với bạn đọc một bất đẳng thức mới, mạnh hơn $(1)$, cùng với một phép chứng minh ngắn gọn và sơ cấp hơn phép chứng minh của C. S. Gardner.

**Bài toán 2.** Cho tam giác $ABC$. Chứng minh rằng:
$$m_a + l_b + l_c \le \frac{\sqrt{3}}{2}(a + b + c). \qquad (2)$$

Hiển nhiên $h_c \le l_c$ nên $(2)$ mạnh hơn $(1)$. Ta chứng minh $(2)$ như sau:

Đặt $x = \dfrac{b + c - a}{2}$; $y = \dfrac{c + a - b}{2}$; $z = \dfrac{a + b - c}{2}$.

Dễ thấy $x, y, z > 0$ và $x + y = c$, $x + z = b$, $y + z = a$. Ta có:
$$\begin{aligned}
m_a &= \frac{1}{2}\sqrt{2b^2 + 2c^2 - a^2} \\
&= \frac{1}{2}\sqrt{2(x + z)^2 + 2(x + y)^2 - (y + z)^2} \\
&= \frac{1}{2}\sqrt{4x^2 + 4x(y + z) + y^2 - 2yz + z^2} \\
&= \sqrt{\left(x + \frac{y + z}{2}\right)^2 - yz} \\
&= \frac{1}{\sqrt{3}}\sqrt{3\left(x + \frac{y + z}{2} - \sqrt{yz}\right)\left(x + \frac{y + z}{2} + \sqrt{yz}\right)} \\
&\le \frac{1}{\sqrt{3}}\cdot\frac{3\left(x + \dfrac{y + z}{2} - \sqrt{yz}\right) + \left(x + \dfrac{y + z}{2} + \sqrt{yz}\right)}{2} \\
&= \frac{2x + y + z - \sqrt{yz}}{\sqrt{3}}.
\end{aligned}$$

Ta đã biết
$$l_b = \frac{2\sqrt{ac}}{a + c}\sqrt{p(p - b)} \le \sqrt{p(p - b)} = \sqrt{(x + y + z)y}.$$
Tương tự: $l_c \le \sqrt{(x + y + z)z}$.

Vậy:
$$\begin{aligned}
m_a + l_b + l_c &\le \frac{2x + y + z - \sqrt{yz}}{\sqrt{3}} + \sqrt{x + y + z}\,(\sqrt{y} + \sqrt{z}) \\
&= \frac{2x + y + z - \sqrt{yz}}{\sqrt{3}} + \frac{2}{\sqrt{3}}\left(\sqrt{x + y + z}\right)\frac{\sqrt{3}(\sqrt{y} + \sqrt{z})}{2} \\
&\le \frac{1}{\sqrt{3}}\left(2x + y + z - \sqrt{yz} + x + y + z + \frac{3}{4}(\sqrt{y} + \sqrt{z})^2\right) \\
&= \frac{1}{\sqrt{3}}\left(3(x + y + z) - \left(\frac{\sqrt{y} - \sqrt{z}}{2}\right)^2\right) \\
&\le \sqrt{3}(x + y + z) = \frac{\sqrt{3}}{2}(a + b + c).
\end{aligned}$$

Vậy $(2)$ đã được chứng minh. Đẳng thức xảy ra khi và chỉ khi tam giác $ABC$ đều.

Vì $l_a \le m_a$ nên từ $(2)$ ta có ngay bất đẳng thức sau:
$$l_a + l_b + l_c \le \frac{\sqrt{3}}{2}(a + b + c). \qquad (3)$$

Cũng nên chú ý rằng $(3)$ có thể được chứng minh khá dễ dàng mà không cần thông qua $(2)$.

Một cách rất tự nhiên, người ta hi vọng rằng bất đẳng thức sau đúng:
$$m_a + m_b + m_c \le \frac{\sqrt{3}}{2}(a + b + c). \qquad (4)$$
Thật đáng tiếc, $(4)$ không đúng, kiểm tra điều này không mấy khó khăn. Xin dành cho bạn đọc.

Trong cuốn sách mà tôi đã giới thiệu ở phần đầu bài báo này, TS. Phan Huy Khải đã giới thiệu với bạn đọc một chi tiết khá thú vị. Jack Garfulkel đã chọn ngẫu nhiên $500$ tam giác để kiểm tra tính đúng đắn của $(1)$ bằng máy tính điện tử. Chắc rằng trước đó Jack Garfulkel đã chiêm nghiệm rất nhiều, đã thử so sánh các vế của $(3)$ và $(4)$ rất kĩ thì mới có thể đi đến phỏng đoán: phải chăng $(1)$ đúng và $(4)$ không đúng. Tuy nhiên nhờ có $(2)$ ta thu được một bất đẳng thức rất "gần" với $(4)$.

**Bài toán 3.** Cho tam giác $ABC$. Chứng minh rằng
$$m_a + m_b + m_c \le \frac{\sqrt{3}}{2}(a + b + c) + \frac{|b - c| + |c - a| + |a - b|}{4}. \qquad (5)$$

*Chứng minh.* Không mất tính tổng quát giả sử $a \ge b \ge c$. Gọi $AM, AD$ lần lượt là các đường trung tuyến và phân giác xuất phát từ $A$. Gọi $CN, CE$ lần lượt là các đường trung tuyến và phân giác xuất phát từ $C$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/287/figures/p11-tam-giac-trung-tuyen-phan-giac.svg' | relative_url }}" alt="Tam giác ABC với trung tuyến AM, CN và phân giác AD, CE">
</figure>

Dễ thấy:
$$MD = MB - BD = \frac{a}{2} - \frac{ac}{b + c} = \frac{a(b - c)}{2(b + c)} \le \frac{b - c}{2}.$$
Tương tự $NE = \dfrac{c(a - b)}{2(a + b)} \le \dfrac{a - b}{2}$.

$$\Rightarrow \begin{cases} m_a = AM \le AD + MD \le l_a + \dfrac{b - c}{2} & (6) \\[6pt] m_c = CN \le CE + NE \le l_c + \dfrac{a - b}{2} & (7) \end{cases}$$

Theo $(2)$, ta có: $l_a + m_b + l_c \le \dfrac{\sqrt{3}}{2}(a + b + c)$.

Từ đó và $(6), (7)$ suy ra
$$m_a + m_b + m_c \le \frac{\sqrt{3}}{2}(a + b + c) + \frac{(b - c) + (a - c) + (a - b)}{4}.$$

Với $\triangle ABC$ bất kì ta có
$$m_a + m_b + m_c \le \frac{\sqrt{3}}{2}(a + b + c) + \frac{|b - c| + |c - a| + |a - b|}{4}.$$

Đẳng thức xảy ra khi và chỉ khi tam giác $ABC$ đều.

Để kết thúc, xin giới thiệu với bạn đọc ba bất đẳng thức khác của Jack Garfulkel đã có lời giải nhưng tôi vẫn chưa hề biết lời giải của chúng. Rất mong bạn đọc quan tâm tới việc giải các bài toán này.

**Bài toán 4.** Cho tam giác $ABC$. Chứng minh rằng:
$$\cos\frac{B - C}{2} + \cos\frac{C - A}{2} + \cos\frac{A - B}{2} \ge \frac{2}{\sqrt{3}}(\sin A + \sin B + \sin C).$$

**Bài toán 5.** Cho tam giác $ABC$ nhọn, hãy khẳng định hoặc phủ định các bất đẳng thức sau:
a) $\sin\dfrac{A}{2} + \sin\dfrac{B}{2} + \sin\dfrac{C}{2} \ge \dfrac{4}{3}\left(1 + \sin\dfrac{A}{2}\sin\dfrac{B}{2}\sin\dfrac{C}{2}\right)$;
b) $\cos\dfrac{A}{2} + \cos\dfrac{B}{2} + \cos\dfrac{C}{2} \ge \dfrac{4}{\sqrt{3}}\left(1 + \sin\dfrac{A}{2}\sin\dfrac{B}{2}\sin\dfrac{C}{2}\right)$.

> **Đón đọc THTT Số 288 (6–2001):**
> - *Dành cho các bạn THPT và chuẩn bị thi ĐH:* Hai bài thi toán quốc tế trong một bài toán; Một dạng bất đẳng thức về tổng các lũy thừa.
> - *Dành cho các bạn THCS:* Tìm hiểu thêm về các đường tròn nội tiếp, ngoại tiếp; Đề thi tuyển sinh lớp 10 PT chuyên toán ĐHSP Vinh 2000.
> - *Mở rộng kiến thức:* Giả thuyết về dãy số Collatz; Thuật toán chia đa thức nhiều biến; Dùng máy tính để chứng minh định lí hình học?
> - Mùa hè sắp tới... các bạn hãy thư giãn với các câu đố trong mục **VUI HÈ 2001** và các chuyên mục thú vị: Câu lạc bộ, Đoán người qua ảnh, Sai lầm ở đâu, Giải trí toán học... — *THTT*
