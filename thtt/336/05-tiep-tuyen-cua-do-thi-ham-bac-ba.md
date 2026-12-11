---
layout: thtt_article
title: "Tiếp tuyến của đồ thị hàm bậc ba"
slug: "05-tiep-tuyen-cua-do-thi-ham-bac-ba"
section: "Chuẩn bị thi vào Đại học"
author: "Nguyễn Ngọc Khoa (GV THPT chuyên Lê Khiết, Quảng Ngãi)"
issue: 336
month: "06"
year: 2005
magazine_pages: "8–9, 25"
pages: "8–9, 25"
lang: vi
permalink: /thtt/336/05-tiep-tuyen-cua-do-thi-ham-bac-ba/
---

Trong bài viết *"Bài toán về đường thẳng cắt đồ thị hàm bậc ba"* (TH&TT số 299 tháng 5/2002) tác giả Trần Xuân Bang đã nêu ra một số tính chất (TC) về đường thẳng cắt đồ thị hàm bậc ba. Bài viết này nêu thêm một số tính chất liên quan đến tiếp tuyến của đồ thị hàm bậc ba nhằm cung cấp thêm một số kiến thức tham khảo giúp các bạn chuẩn bị thi vào các trường Đại học, Cao đẳng.

Giả sử hàm số
$$y = ax^3 + bx^2 + cx + d \quad (a \ne 0) \tag{1}$$
có đồ thị là $(C)$.

**TC1.** *Tiếp tuyến với $(C)$ tại điểm uốn của $(C)$ có phương trình:*
$$y = \left(c - \frac{b^2}{3a}\right)x - \frac{b^3}{27a^2} + d. \tag{2}$$

*Chứng minh.* Tính đạo hàm bậc nhất, bậc hai của hàm số (1) và tìm được tọa độ điểm uốn $I\left(-\dfrac{b}{3a}; \dfrac{2b^3}{27a^2} - \dfrac{bc}{3a} + d\right)$, từ đó suy ra (2).

Đặt $f(x) = ax^3 + bx^2 + cx + d$ ($a \ne 0$) và $h(x) = \left(c - \dfrac{b^2}{3a}\right)x - \dfrac{b^3}{27a^2} + d$.
Gọi tiếp tuyến tại điểm uốn của $(C)$ là $(D)$ và đường thẳng đi qua điểm uốn $I$ mà vuông góc với trục hoành là $(E)$. Các đồ thị $(C)$ và $(D)$ chia mặt phẳng thành 4 miền rời nhau, không kể $(C)$ và $(D)$, kí hiệu 4 miền đó là $\textcircled{1}, \textcircled{2}, \textcircled{3}, \textcircled{4}$ (xem hình 1, 2, 3).

**TC2.** *Không tồn tại đường thẳng tiếp xúc với $(C)$ tại hai điểm phân biệt thuộc $(C)$.*

*Chứng minh.* Giả sử $\Delta$ là đường thẳng có hệ số góc $k$ và tiếp xúc với $(C)$ tại 2 điểm phân biệt $M_1(x_1, f(x_1))$, $M_2(x_2, f(x_2))$ thuộc $(C)$, trong đó $x_1 \ne x_2$ thì ta có $f'(x_1) = f'(x_2) = \dfrac{f(x_1) - f(x_2)}{x_1 - x_2} = k$. Theo định lí La-grăng tồn tại $c \in (x_1, x_2)$ để $\dfrac{f(x_1) - f(x_2)}{x_1 - x_2} = f'(c)$. Từ đó phương trình (PT) bậc hai $f'(x) = k$ có ít nhất 3 nghiệm phân biệt $x_1, x_2, c$. Điều này không xảy ra.

TC2 cũng có thể phát biểu là: *Nếu một đường thẳng tiếp xúc với $(C)$ thì chỉ tiếp xúc tại một điểm.*

### Bài toán tổng quát về kẻ tiếp tuyến đến $(C)$

*Tìm tập hợp các điểm mà từ đó kẻ được đúng $n$ tiếp tuyến đến $(C)$ với $n$ lần lượt bằng $1, 2, 3$.*

Gọi $(\Delta)$ là đường thẳng qua $M(x_0; y_0)$ và có hệ số góc $k$ thì $(\Delta)$ có PT $y = k(x - x_0) + y_0$. $(\Delta)$ tiếp xúc với $(C) \Leftrightarrow$ hệ phương trình (I) sau có nghiệm:
$$\begin{cases} ax^3 + bx^2 + cx + d = k(x - x_0) + y_0 & (3) \\ 3ax^2 + 2bx + c = k & (4) \end{cases}$$
Thay thế $k$ từ (4) vào (3) và thu gọn ta được PT:
$$2ax^3 + (b - 3ax_0)x^2 - 2bx_0 x - cx_0 - d + y_0 = 0. \tag{5}$$
Mỗi nghiệm $x$ của PT (5) tương ứng với một số $k$ xác định bởi (4) và cho một tiếp tuyến $(\Delta)$ kẻ từ $M(x_0; y_0)$ đến $(C)$. Gọi $g(x)$ là vế trái của PT (5), ta có:
$$g'(x) = 6ax^2 + 2(b - 3ax_0)x - 2bx_0, \qquad \Delta'_{g'} = (b - 3ax_0)^2 + 12abx_0 = (b + 3ax_0)^2.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/336/figures/tiep-tuyen-hinh-1.svg' | relative_url }}" alt="Hình 1 — Các miền kẻ tiếp tuyến với đồ thị hàm bậc ba">
  <figcaption>Hình 1</figcaption>
</figure>

**Trường hợp 1.** Với $x_0 = -\dfrac{b}{3a}$ thì $\Delta'_{g'} = 0 \Rightarrow g(x)$ đơn điệu trên $\mathbb{R} \Rightarrow$ PT (5) có đúng 1 nghiệm thực $x$, ta có:

**TC3.** *Từ mỗi điểm trên đường thẳng $(E)$ đi qua điểm uốn $I$ của $(C)$ có PT $x = -\dfrac{b}{3a}$, kẻ được đúng 1 tiếp tuyến đến $(C)$ (h. 1).*

**Trường hợp 2.** Với $x_0 \ne -\dfrac{b}{3a}$ thì $g'(x)$ có 2 nghiệm $x = x_0$ và $x = -\dfrac{b}{3a}$. Gọi $g_{\text{CĐ}}$ và $g_{\text{CT}}$ là giá trị cực đại và cực tiểu của $g(x)$:
$$g_{\text{CĐ}} \cdot g_{\text{CT}} = (y_0 - f(x_0))(y_0 - h(x_0)).$$

Từ hệ thức này có 3 khả năng xảy ra:

- **Khả năng 1.** PT (5) có đúng 1 nghiệm $\Leftrightarrow g_{\text{CĐ}} \cdot g_{\text{CT}} > 0 \Leftrightarrow \begin{bmatrix} y_0 > f(x_0) \text{ và } y_0 > h(x_0) \\ y_0 < f(x_0) \text{ và } y_0 < h(x_0) \end{bmatrix} \quad (\text{II})$. Kết hợp TC3 ta có:

**TC4.** *Tập hợp những điểm mà từ đó kẻ được đúng 1 tiếp tuyến đến $(C)$ là những điểm có tọa độ $(x_0, y_0)$ thỏa mãn (II), tức là những điểm thuộc miền $\textcircled{1}$ và $\textcircled{2}$ trên các hình 1, 2, 3 (và trên đường thẳng $(E)$).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/336/figures/tiep-tuyen-hinh-2.svg' | relative_url }}" alt="Hình 2 — Trường hợp hàm bậc ba không có cực trị">
  <figcaption>Hình 2</figcaption>
</figure>

- **Khả năng 2.** PT (5) có đúng 2 nghiệm thực $\Leftrightarrow g_{\text{CĐ}} \cdot g_{\text{CT}} = 0 \Leftrightarrow \begin{bmatrix} y_0 = f(x_0) \\ y_0 = h(x_0). \end{bmatrix}$

**TC5.** *Tập hợp những điểm mà từ đó kẻ được đúng 2 tiếp tuyến đến $(C)$ là tập hợp các điểm thuộc $(C)$ và $(D)$ không kể điểm uốn $I$.*

- **Khả năng 3.** PT (5) có đúng 3 nghiệm $\Leftrightarrow g_{\text{CĐ}} \cdot g_{\text{CT}} < 0 \Leftrightarrow \begin{bmatrix} y_0 > f(x_0) \text{ và } y_0 < h(x_0) \\ y_0 < f(x_0) \text{ và } y_0 > h(x_0) \end{bmatrix} \quad (\text{III})$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/336/figures/tiep-tuyen-hinh-3.svg' | relative_url }}" alt="Hình 3 — Trường hợp hàm bậc ba có hệ số a dương và có hai cực trị">
  <figcaption>Hình 3</figcaption>
</figure>

**TC6.** *Tập hợp những điểm mà từ đó kẻ được 3 tiếp tuyến đến $(C)$ là những điểm $(x_0; y_0)$ thỏa mãn (III), tức là những điểm thuộc miền $\textcircled{3}$ và $\textcircled{4}$ trên các hình 1, 2, 3.*

Từ 6 tính chất trên ta có:

**TC7.** *Chỉ có duy nhất một điểm trên $(C)$ mà từ đó kẻ được đúng 1 tiếp tuyến đến $(C)$ là điểm uốn $I$ của $(C)$.*

### Thí dụ và luyện tập

**Thí dụ 1.** *Từ những điểm trên đường thẳng $x = 2$ kẻ được bao nhiêu tiếp tuyến đến đồ thị $(C)$ của hàm số $y = x^3 - 6x^2 + 9x - 1$?*
*Hướng dẫn giải:* $(C)$ có điểm uốn $I$ với hoành độ bằng $2$. Theo TC3 có đúng 1 tiếp tuyến.

**Thí dụ 2.** *Tìm những điểm thuộc đường thẳng $(\Delta)$ có PT $y = 2x - 6$ mà từ đó kẻ được đúng 2 tiếp tuyến đến đồ thị $(C)$ của hàm số $y = x^3 - 5x^2$.*
*Hướng dẫn giải:* $(C)$ có điểm uốn $I$ không thuộc $(\Delta)$. Tiếp tuyến $(D)$ với $(C)$ tại điểm uốn có PT là $y = -\dfrac{25}{3}x + \dfrac{125}{27}$. Theo TC5 những điểm cần tìm là giao điểm của $(\Delta)$ và $(C)$, của $(\Delta)$ và $(D)$:
$$x^3 - 5x^2 = 2x - 6 \Leftrightarrow (x - 1)(x^2 - 4x - 6) = 0 \Leftrightarrow x = 1,\; x = 2 \pm \sqrt{10}.$$
$$-\frac{25}{3}x + \frac{125}{27} = 2x - 6 \Leftrightarrow x = \frac{287}{279}.$$
Vậy các điểm cần tìm là $(1, -4)$, $(2 + \sqrt{10}; 2\sqrt{10} - 2)$, $(2 - \sqrt{10}; -2\sqrt{10} - 2)$, $\left(\dfrac{287}{279}; -\dfrac{1100}{279}\right)$.

*(Tiếp trang 25)*

**Thí dụ 3.** *Tìm những điểm trên đường thẳng $y = x + 6$ mà từ đó kẻ được 3 tiếp tuyến đến đồ thị $(C)$ của hàm số $y = x^3 - 6x^2 + 12x$.*
*Hướng dẫn giải:* Dựa vào TC6, những điểm cần tìm thuộc đường thẳng $y = x + 6$ với mọi $x \in (-\infty, 1) \cup (3; +\infty)$.

**Thí dụ 4.** *Cho hàm số $y = x^3 - 3x^2$. Tìm những điểm không thuộc đồ thị $(C)$ của hàm số trên mà từ đó kẻ được đúng hai tiếp tuyến vuông góc với nhau.*
*Hướng dẫn giải:* Theo TC5, những điểm $M$ cần tìm là giao điểm của $(D)$ và $(\Delta)$, trong đó $(D)$ là tiếp tuyến với $(C)$ tại điểm uốn $I$ của $(C)$, còn $(\Delta)$ là đường thẳng vuông góc với $(D)$ và tiếp xúc với $(C)$.

**Luyện tập.** Cho hàm số $y = x^3 + 3x^2$ có đồ thị $(C)$.
1. Tìm những điểm $M$ thuộc đường thẳng có PT $y = x + 3$ mà từ đó: a) Kẻ được đúng 1 tiếp tuyến đến đồ thị $(C)$; b) Kẻ được đúng 2 tiếp tuyến đến đồ thị $(C)$; c) Kẻ được đúng 3 tiếp tuyến đến đồ thị $(C)$.
2. Tìm tập hợp những điểm mà từ đó kẻ được đúng hai tiếp tuyến đến đồ thị $(C)$ và hai tiếp tuyến đó vuông góc với nhau.

Để kết thúc bài viết, xin lưu ý bạn đọc: các tính chất ở bài viết này mang tính định hướng phương pháp giải, khi gặp các hàm số cụ thể hoặc điểm $M(x_0, y_0)$ cho trước thì sẽ phải tính toán chi tiết hơn để có kết luận xác đáng. Chúc các bạn thành công trong kì thi sắp tới.
