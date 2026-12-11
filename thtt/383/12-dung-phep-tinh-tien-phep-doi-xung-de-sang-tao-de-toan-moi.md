---
layout: thtt_article
title: "Dùng phép tịnh tiến, phép đối xứng để sáng tạo ra nhiều đề toán mới"
slug: "12-dung-phep-tinh-tien-phep-doi-xung-de-sang-tao-de-toan-moi"
section: "Diễn đàn dạy học toán"
author: "Nguyễn Phi Hùng (GV trường THPT Trần Quốc Tuấn, huyện Phú Hòa, tỉnh Phú Yên)"
issue: 383
month: "05"
year: 2009
magazine_pages: "28–31"
pages: "28–31"
lang: vi
permalink: /thtt/383/12-dung-phep-tinh-tien-phep-doi-xung-de-sang-tao-de-toan-moi/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/383/photos/header-dien-dan.webp' | relative_url }}" alt="Chuyên mục Diễn đàn dạy học toán">
</figure>

Góp phần chống tiêu cực, chống quay cóp cho học sinh trong giờ kiểm tra, người dạy Toán cần ra nhiều đề cùng lúc. Một trong những cách đó là dùng phép tịnh tiến, phép đối xứng để ra nhiều đề mà vẫn bảo đảm tính khách quan, tính công bằng cho mỗi đề. Ngoài ra với phương pháp này, từ một thí dụ hay một bài tập trong sách giáo khoa (SGK), giáo viên chủ động ra bài tập ở dạng tương đương ngay trên lớp (khi đã biết trước đáp số); tạo giờ dạy thanh thoát, đầy cảm hứng cho cả thầy và trò. Đặc biệt nó còn hữu hiệu khi ra nhiều câu hỏi trắc nghiệm tương đương, trên cùng một nội dung bài học.

### 1. Dùng phép tịnh tiến

Trong hệ trục $Oxy$ cho điểm $M(x; y)$ và vectơ $\vec{u}(a; b)$. Nếu điểm $M'(x'; y')$ là ảnh $M(x; y)$ qua phép tịnh tiến theo vectơ $\vec{u}(a; b)$ thì ta có

$$\begin{cases} x = x' - a \\ y = y' - b. \end{cases}$$

Đặc biệt:
- Nếu $\vec{u}(a; 0)$ thì $\begin{cases} x = x' - a \\ y = y'. \end{cases}$
- Nếu $\vec{u}(0; b)$ thì $\begin{cases} x = x' \\ y = y' - b. \end{cases}$

Trên cơ sở này, từ những thí dụ và những bài tập đã có trong SGK chúng ta có thể thay đổi giả thiết đề toán để tạo ra bài toán mới. Hơn nữa, chúng ta vẫn suy luận biết trước được đáp số của bài toán mới để làm cơ sở kiểm tra lời giải của học sinh.

**Thí dụ 1** *(Bài 67b, trang 151, Đại số 10 nâng cao).* Giải bất phương trình $\sqrt{2x - 1} \le 2x - 3$.

Thực hiện một số phép tịnh tiến ta được đề mới và đáp số tương ứng sau:

| Phép biến đổi | Bất phương trình | Nghiệm |
| --- | --- | --- |
| Đề gốc | $\sqrt{2x - 1} \le 2x - 3$ | $x \ge \dfrac{5}{2}$ |
| Tịnh tiến theo $\vec{u}(1; 0)$ | $\sqrt{2x - 3} \le 2x - 5$ | $x \ge \dfrac{7}{2}$ |
| Tịnh tiến theo $\vec{u}(-1; 0)$ | $\sqrt{2x + 1} \le 2x - 1$ | $x \ge \dfrac{3}{2}$ |

Trong thí dụ 1, từ đề gốc ta thay $x$ bởi $x - a$ (với $a$ thứ tự là $1$ và $-1$).

**Thí dụ 2** *(Bài toán 1, trang 93, Hình học 10 nâng cao).* Viết phương trình tiếp tuyến của đường tròn $(C): (x + 1)^2 + (y - 2)^2 = 5$, biết rằng tiếp tuyến đi qua điểm $M(\sqrt{5} - 1; 1)$.

Thực hiện một số phép tịnh tiến ta được đề mới và đáp số tương ứng sau đây:

| Phép biến đổi | Phương trình đường tròn $(C)$ và tọa độ điểm $M$ | Phương trình tiếp tuyến của $(C)$ đi qua $M$ |
| --- | --- | --- |
| Đề gốc | $(C): (x + 1)^2 + (y - 2)^2 = 5$, $M(\sqrt{5} - 1; 1)$ | $\Delta_1: x - \sqrt{5} + 1 = 0$; $\Delta_2: 2x - \sqrt{5}y + 2 - \sqrt{5} = 0$ |
| Tịnh tiến theo $\vec{u}(2; 0)$ | $(C): (x - 1)^2 + (y - 2)^2 = 5$, $M(\sqrt{5} + 1; 1)$ | $\Delta_1: x - \sqrt{5} - 1 = 0$; $\Delta_2: 2x - \sqrt{5}y - 2 - \sqrt{5} = 0$ |
| Tịnh tiến theo $\vec{u}(0; -1)$ | $(C): (x + 1)^2 + (y - 1)^2 = 5$, $M(\sqrt{5} - 1; 0)$ | $\Delta_1: x - \sqrt{5} + 1 = 0$; $\Delta_2: 2x - \sqrt{5}y + 2 - 2\sqrt{5} = 0$ |
| Tịnh tiến theo $\vec{u}(2; 1)$ | $(C): (x - 1)^2 + (y - 3)^2 = 5$, $M(\sqrt{5} + 1; 2)$ | $\Delta_1: x - \sqrt{5} - 1 = 0$; $\Delta_2: 2x - \sqrt{5}y - 2 = 0$ |

Trong thí dụ 2, từ đề gốc ta thay $x$ bởi $x - a$, $y$ bởi $y - b$ (với $(a; b)$ thứ tự là $(2; 0)$, $(0; -1)$, $(2; 1)$).

### 2. Dùng phép đối xứng

Ta biết trong hệ trục $Oxy$, hai điểm:
a) $M(x; y)$ và $N(-x; y)$ đối xứng nhau qua trục tung;
b) $M(x; y)$ và $P(x; -y)$ đối xứng nhau qua trục hoành;
c) $M(x; y)$ và $Q(-x; -y)$ đối xứng nhau qua gốc tọa độ;
d) $M(x; y)$ và $R(y; x)$ đối xứng nhau qua đường thẳng $y = x$;
e) $M(x; y)$ và $S(-y; -x)$ đối xứng nhau qua đường thẳng $y = -x$.

Trên cơ sở này, xin nêu một số thí dụ sau đây.

**Thí dụ 3** *(Bài 31, trang 59, Đại số 10 nâng cao).* Hàm số $y = -2x^2 - 4x + 6$ có đồ thị là parabol $(P)$. Tìm tọa độ đỉnh và phương trình trục đối xứng của $(P)$.

*Đáp số:* $(P)$ có tọa độ đỉnh $I(-1; 8)$ và phương trình trục đối xứng $x = -1$.

- Thực hiện phép đối xứng qua trục tung: Thay $x$ bởi $-x$ ta được hàm số $y = -2x^2 + 4x + 6$ có đồ thị là parabol $(P_1)$ với tọa độ đỉnh $I_1(1; 8)$ và trục đối xứng $x = 1$.
- Thực hiện phép đối xứng qua trục hoành: Thay $y$ bởi $-y$ ta được hàm số $y = 2x^2 + 4x - 6$ có đồ thị là parabol $(P_2)$ với tọa độ đỉnh $I_2(-1; -8)$ và trục đối xứng $x = -1$.
- Thực hiện phép đối xứng qua gốc tọa độ: Thay $x$ bởi $-x$, $y$ bởi $-y$ ta được hàm số $y = 2x^2 - 4x - 6$ có đồ thị là parabol $(P_3)$ với tọa độ đỉnh $I_3(1; -8)$ và trục đối xứng $x = 1$.

**Thí dụ 4** *(Bài 31, trang 93, Đại số 10 nâng cao).* Giải hệ phương trình

$$\begin{cases} \sqrt{3}x + \sqrt{2}y = -1 \\ 2\sqrt{2}x + \sqrt{3}y = 0. \end{cases}$$

*Đáp số:* Nghiệm $(x; y) = (\sqrt{3}; -2\sqrt{2})$.

Với mỗi phép đối xứng qua trục tung, qua trục hoành, qua gốc tọa độ, qua đường $y = x$, qua đường $y = -x$ ta được đề mới và đáp số tương ứng sau:

| Hệ phương trình | Nghiệm |
| --- | --- |
| $\begin{cases} \sqrt{3}x - \sqrt{2}y = 1 \\ 2\sqrt{2}x - \sqrt{3}y = 0 \end{cases}$ | $x = -\sqrt{3};\; y = -2\sqrt{2}$ |
| $\begin{cases} \sqrt{3}x - \sqrt{2}y = -1 \\ 2\sqrt{2}x - \sqrt{3}y = 0 \end{cases}$ | $x = \sqrt{3};\; y = 2\sqrt{2}$ |
| $\begin{cases} \sqrt{3}x + \sqrt{2}y = 1 \\ 2\sqrt{2}x + \sqrt{3}y = 0 \end{cases}$ | $x = -\sqrt{3};\; y = 2\sqrt{2}$ |
| $\begin{cases} \sqrt{2}x + \sqrt{3}y = -1 \\ \sqrt{3}x + 2\sqrt{2}y = 0 \end{cases}$ | $x = -2\sqrt{2};\; y = \sqrt{3}$ |
| $\begin{cases} \sqrt{2}x + \sqrt{3}y = 1 \\ \sqrt{3}x + 2\sqrt{2}y = 0 \end{cases}$ | $x = 2\sqrt{2};\; y = -\sqrt{3}$ |

**Thí dụ 5** *(Bài 13, trang 85, Hình học 10 nâng cao).* Trên đường thẳng $d: x - y + 2 = 0$, tìm điểm $M$ cách đều hai điểm $E(0; 4)$ và $F(4; -9)$.

*Đáp số:* Điểm $M\left(-\dfrac{133}{18}; -\dfrac{97}{18}\right)$.

Thực hiện một số phép đối xứng như thí dụ 4 ta được đề mới và đáp số tương ứng sau đây:

| Đường thẳng $d$, hai điểm $E$ và $F$ | Tọa độ điểm $M$ cách đều $E, F$ |
| --- | --- |
| $d: x + y - 2 = 0$, $E(0; 4), F(-4; -9)$ | $M\left(\dfrac{133}{18}; -\dfrac{97}{18}\right)$ |
| $d: x + y + 2 = 0$, $E(0; -4), F(4; 9)$ | $M\left(-\dfrac{133}{18}; \dfrac{97}{18}\right)$ |
| $d: x - y - 2 = 0$, $E(0; -4), F(-4; 9)$ | $M\left(\dfrac{133}{18}; \dfrac{97}{18}\right)$ |
| $d: -x + y + 2 = 0$, $E(4; 0), F(-9; 4)$ | $M\left(-\dfrac{97}{18}; -\dfrac{133}{18}\right)$ |
| $d: x - y + 2 = 0$, $E(-4; 0), F(9; -4)$ | $M\left(\dfrac{97}{18}; \dfrac{133}{18}\right)$ |

Trong thí dụ 5 từ đề gốc ta lần lượt thay $x$ bởi $-x$; $y$ bởi $-y$; $x$ bởi $-x$ và $y$ bởi $-y$; $x$ bởi $y$ và $y$ bởi $x$; $x$ bởi $-y$ và $y$ bởi $-x$.

Với hệ trục $Oxyz$, phép tịnh tiến theo vectơ $\vec{u}(a; b; c)$, phép đối xứng qua trục tọa độ, qua mặt phẳng tọa độ, qua mặt phẳng phân giác phong phú hơn, nên từ một bài toán hình trong không gian hay từ một hệ phương trình bậc nhất ba ẩn ... ta càng sáng tạo ra nhiều đề toán tương tự hơn.
