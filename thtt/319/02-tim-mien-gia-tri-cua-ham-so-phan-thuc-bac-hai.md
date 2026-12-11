---
layout: thtt_article
title: "Tìm miền giá trị của hàm số y = (ax² + bx + c) / (a'x² + b'x + c')"
slug: "02-tim-mien-gia-tri-cua-ham-so-phan-thuc-bac-hai"
section: "Dành cho Trung học cơ sở"
author: "Doãn Xuân Huy (GV THPT Ân Thi, Hưng Yên)"
issue: 319
month: "01"
year: 2004
magazine_pages: "1–2"
pages: "1–2"
lang: vi
permalink: /thtt/319/02-tim-mien-gia-tri-cua-ham-so-phan-thuc-bac-hai/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/319/photos/banner-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho Trung học cơ sở">
</figure>

Ta xét hàm số
$$y = \frac{ax^2 + bx + c}{a'x^2 + b'x + c'} \qquad (1)$$
với các điều kiện sau: $a' \ne 0$, $a^2 + b^2 + c^2 \ne 0$ và $\Delta = b'^2 - 4a'c' < 0$, nghĩa là mẫu thức trong $(1)$ là tam thức bậc hai không có nghiệm (luôn dương hoặc luôn âm). Nếu tìm được miền giá trị $G$ của hàm số $(1)$ thì cũng biết được giá trị lớn nhất (GTLN) và giá trị nhỏ nhất (GTNN) nếu có của hàm số đó. Để tìm miền giá trị của hàm số $(1)$ có thể sử dụng các phương pháp đã nêu trong bài báo *Tìm cực trị một biểu thức bằng nhiều cách* của tác giả Nguyễn Ngọc Khoa đăng trong THTT số 303 (9/2002) và bài *Sử dụng phương pháp tham biến để tìm cực trị một biểu thức* của tác giả Phạm Thị Việt Thái đăng trong THTT số 313 (7/2003). Ở đây sử dụng *phương pháp tìm điều kiện để phương trình bậc hai có nghiệm*.

Với mỗi giá trị $x_0$ của $(1)$ ta có giá trị
$$y_0 = \frac{ax_0^2 + bx_0 + c}{a'x_0^2 + b'x_0 + c'} \iff (y_0 a' - a)x_0^2 + (y_0 b' - b)x_0 + y_0 c' - c = 0,$$
hay $x_0$ là nghiệm của phương trình (PT) ẩn $x$ với tham số $y$ sau:
$$(ya' - a)x^2 + (yb' - b)x + yc' - c = 0 \qquad (2)$$

Ta cần tìm điều kiện của tham số $y$ để PT $(2)$ có nghiệm, từ đó xác định được miền giá trị $G$ của hàm số $(1)$.

Xét $3$ trường hợp dưới đây tương ứng với dạng của tử thức trong $(1)$.

### Trường hợp 1. Với $a = b = 0, c \ne 0$

Ta có hàm số
$$y = \frac{c}{a'x^2 + b'x + c'} \qquad (3)$$
Dễ thấy $y \ne 0$ với mọi $x$ ở $(3)$. Lúc đó PT $(2)$ có dạng:
$$ya'x^2 + yb'x + yc' - c = 0 \qquad (4)$$
PT $(4)$ có nghiệm $\iff \Delta_1 = y^2 b'^2 - 4ya'(yc' - c) = y\bigl(y(b'^2 - 4a'c') + 4a'c\bigr) \ge 0 \iff y(y\Delta + 4a'c) \ge 0$.

Từ đó:
- Nếu $a'c > 0$ thì $0 < y \le \dfrac{-4a'c}{\Delta}$ hay $G = \left(0, \dfrac{-4a'c}{\Delta}\right]$ nên GTLN của $y$ là $\dfrac{-4a'c}{\Delta}$ (không có GTNN).
- Nếu $a'c < 0$ thì $\dfrac{-4a'c}{\Delta} \le y < 0$ hay $G = \left[\dfrac{-4a'c}{\Delta}, 0\right)$ nên GTNN của $y$ là $\dfrac{-4a'c}{\Delta}$ (không có GTLN).

### Trường hợp 2. Với $a = 0, b \ne 0$

Ta có hàm số
$$y = \frac{bx + c}{a'x^2 + b'x + c'} \qquad (5)$$
Lúc đó PT $(2)$ có dạng:
$$ya'x^2 + (yb' - b)x + yc' - c = 0 \qquad (6)$$
- Có $y = 0 \iff x = \dfrac{-c}{b}$ theo $(5)$.
- Với $y \ne 0$ thì PT $(6)$ có nghiệm $\iff \Delta_2 = (yb' - b)^2 - 4ya'(yc' - c) \ge 0$
$$\iff (b'^2 - 4a'c')y^2 + 2(2a'c - bb')y + b^2 \ge 0$$
$$\iff f(y) = \Delta y^2 - 2D_1 y + b^2 \ge 0 \quad \text{với } D_1 = bb' - 2a'c.$$

Theo giả thiết $\Delta = b'^2 - 4a'c' < 0$ nên $\Delta_3 = D_1^2 - b^2\Delta > 0 \Rightarrow$ PT $f(y) = 0$ có $2$ nghiệm:
$$y_1 = \frac{D_1 + \sqrt{D_1^2 - b^2\Delta}}{\Delta} \quad \text{và} \quad y_2 = \frac{D_1 - \sqrt{D_1^2 - b^2\Delta}}{\Delta}.$$
Điều kiện $f(y) \ge 0 \iff y_1 \le y \le y_2$. Do $f(0) = b^2 > 0 \Rightarrow \Delta \cdot f(0) < 0 \Rightarrow y_1 < 0 < y_2$.

Vậy tập giá trị của hàm số $(5)$ là $G = [y_1, y_2]$, nên GTNN của $y$ là $y_1 = \dfrac{D_1 + \sqrt{D_1^2 - b^2\Delta}}{\Delta}$ và GTLN của $y$ là $y_2 = \dfrac{D_1 - \sqrt{D_1^2 - b^2\Delta}}{\Delta}$.

### Trường hợp 3. Với $a \ne 0$

Ta có hàm số $(1)$. Biến đổi $(1)$ về dạng:
$$y = \frac{a}{a'} + \frac{(a'b - ab')x + (a'c - ac')}{a'(a'x^2 + b'x + c')} \qquad (7)$$

a) Nếu $\dfrac{a}{a'} = \dfrac{b}{b'} = \dfrac{c}{c'}$ thì $y = \dfrac{a}{a'}$ (hằng số).

b) Nếu $\dfrac{a}{a'} = \dfrac{b}{b'} \ne \dfrac{c}{c'}$ thì $y = \dfrac{a}{a'} + \dfrac{a'c - ac'}{a'(a'x^2 + b'x + c')}$. Theo trường hợp 1 ta kết luận được:
- Nếu $a'c > ac'$ thì $G = \left(\dfrac{a}{a'},\, \dfrac{a}{a'} - \dfrac{4(a'c - ac')}{\Delta}\right]$, nên GTLN của $y$ là $y_3 = \dfrac{a}{a'} - \dfrac{4(a'c - ac')}{\Delta}$ (không có GTNN).
- Nếu $a'c < ac'$ thì $G = \left[\dfrac{a}{a'} - \dfrac{4(a'c - ac')}{\Delta},\, \dfrac{a}{a'}\right)$, nên GTNN của $y$ là $y_4 = \dfrac{a}{a'} - \dfrac{4(a'c - ac')}{\Delta}$ (không có GTLN).

c) Nếu $\dfrac{a}{a'} \ne \dfrac{b}{b'}$, theo trường hợp 2, trong dạng $(7)$ đặt $B = \dfrac{a'b - ab'}{a'}$, $C = \dfrac{a'c - ac'}{a'}$ và $D_2 = Bb' - 2a'C = \dfrac{b'(a'b - ab')}{a'} - 2(a'c - ac')$.

PT đối với $Y = y - \dfrac{a}{a'}$ có dạng $Ya'x^2 + (Yb' - B)x + Yc' - C = 0$. Với $Y \ne 0$, PT này có nghiệm $\iff g(Y) = \Delta Y^2 - 2D_2 Y + B^2 \ge 0$.

Vì $\Delta < 0$ nên $\Delta_4 = D_2^2 - B^2\Delta > 0$, do đó PT $g(Y) = 0$ có $2$ nghiệm:
$$Y_5 = \frac{D_2 + \sqrt{D_2^2 - B^2\Delta}}{\Delta} \quad \text{và} \quad Y_6 = \frac{D_2 - \sqrt{D_2^2 - B^2\Delta}}{\Delta}.$$
Cũng có $\Delta \cdot g(0) < 0 \Rightarrow Y_5 < 0 < Y_6$.

Vậy tập giá trị của hàm số $(7)$ là $G = \left[\dfrac{a}{a'} + Y_5,\, \dfrac{a}{a'} + Y_6\right]$, nên GTNN của $y$ là
$$y_5 = \frac{a}{a'} + \frac{D_2 + \sqrt{D_2^2 - B^2\Delta}}{\Delta}$$
và GTLN của $y$ là
$$y_6 = \frac{a}{a'} + \frac{D_2 - \sqrt{D_2^2 - B^2\Delta}}{\Delta}.$$

Khi cho $a, b, c, a', b', c'$ những giá trị cụ thể (hoặc $5$ giá trị cụ thể còn một là tham số) sẽ có các bài toán trong trường hợp riêng. Các kết quả trên cũng cho biết với điều kiện nào của các hệ số $a, b, c, a', b', c'$ thì hàm số $(1)$ có GTNN hoặc có GTLN.
