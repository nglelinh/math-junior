---
layout: thtt_article
title: "Vận dụng hằng đẳng thức vào giải phương trình chứa căn thức"
slug: "01-van-dung-hang-dang-thuc-vao-giai-phuong-trinh-chua-can-thuc"
section: "Dành cho Trung học cơ sở"
author: "Lưu Văn Biền (GV THPT Hiệp Hòa 3, Bắc Giang)"
issue: 436
month: "10"
year: 2013
magazine_pages: "1–2, tiếp tr. 8"
pages: "1–2, 8"
lang: vi
permalink: /thtt/436/01-van-dung-hang-dang-thuc-vao-giai-phuong-trinh-chua-can-thuc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/436/photos/header-thcs.webp' | relative_url }}" alt="Dành cho Trung học cơ sở">
</figure>

Bài viết giới thiệu với bạn đọc một số kĩ năng vận dụng hằng đẳng thức để giải một số phương trình (PT) chứa căn bậc hai thông qua các thí dụ cụ thể.

Trước hết ta nhắc lại hai hằng đẳng thức quen thuộc:

$$a^2 + 2ab + b^2 = (a + b)^2 \tag{1}$$

$$a^2 - 2ab + b^2 = (a - b)^2 \tag{2}$$

**Chú ý.** Trong phương trình, các số hạng chứa căn bậc hai thường đóng vai trò như số hạng $\pm 2ab$ trong hai hằng đẳng thức $(1)$ và $(2)$. Chúng ta sẽ biến đổi PT đã cho về một trong hai dạng sau:

- **Dạng 1:** $A^2 = B^2 \Leftrightarrow A = B$ hoặc $A = -B$.
- **Dạng 2:** $A_1^2 + A_2^2 + \dots + A_n^2 = 0 \Leftrightarrow A_1 = A_2 = \dots = A_n = 0$.

**Thí dụ 1.** *Giải phương trình $2\sqrt{x + 3} = 9x^2 - x - 4$.*

*Phân tích.* Số hạng $2\sqrt{x + 3} = 2\sqrt{x + 3} \cdot 1$ gợi cho ta đến số hạng $2ab$ trong hằng đẳng thức $(1)$. Do đó để làm xuất hiện hằng đẳng thức $(1)$ vấn đề còn lại là làm xuất hiện $a^2$ và $b^2$.

**Lời giải.** PT đã cho tương đương với

$$(x + 3) + 2\sqrt{x + 3} + 1 = 9x^2 \Leftrightarrow (\sqrt{x + 3} + 1)^2 = (3x)^2 \Leftrightarrow \sqrt{x + 3} + 1 = 3x \text{ hoặc } \sqrt{x + 3} + 1 = -3x.$$

Giải các PT này cho ta các nghiệm $x = 1; \; x = \dfrac{-5 - \sqrt{97}}{18}$. $\blacksquare$

**Thí dụ 2.** *Giải phương trình $x^2 + 9x + 20 = 2\sqrt{3x + 10}$.*

*Phân tích.* Số hạng $2\sqrt{3x + 10} = 2 \cdot \sqrt{3x + 10} \cdot 1$ cũng gợi cho ta nghĩ đến số hạng $2ab$ trong hằng đẳng thức $(1)$. Tuy nhiên, nếu biến đổi xuất hiện hằng đẳng thức $(1)$ thì kết quả đạt được không như mong muốn. Nếu biến đổi xuất hiện hằng đẳng thức $(2)$ thì ta sẽ đạt được mục đích.

**Lời giải.** PT đã cho tương đương với

$$\bigl((3x + 10) - 2\sqrt{3x + 10} + 1\bigr) + x^2 + 6x + 9 = 0 \Leftrightarrow (\sqrt{3x + 10} - 1)^2 + (x + 3)^2 = 0$$

$$\Leftrightarrow \begin{cases} \sqrt{3x + 10} - 1 = 0 \\ x + 3 = 0 \end{cases} \Leftrightarrow x = -3. \quad \blacksquare$$

*Lưu ý.* Tùy từng PT mà ta lựa chọn hằng đẳng thức $(1)$ hay hằng đẳng thức $(2)$.

**Thí dụ 3.** *Giải phương trình $\sqrt{2x - 1} = x^2 - 3x + 1$.*

*Phân tích.* Để xuất hiện số hạng $2ab$ trong hằng đẳng thức, ta nhân cả hai vế của PT với $2$. Biến đổi ta được phương trình $(\sqrt{2x - 1} + 1)^2 = 2(x - 1)^2$, với PT này việc tính toán vẫn còn phức tạp. Nếu nhân cả hai vế của PT với $4$ ta sẽ được PT dễ giải hơn.

**Lời giải.** PT đã cho tương đương với

$$4\sqrt{2x - 1} = 4x^2 - 12x + 4 \Leftrightarrow 4(2x - 1) + 4\sqrt{2x - 1} + 1 = 4x^2 - 4x + 1$$

$$\Leftrightarrow (2\sqrt{2x - 1} + 1)^2 = (2x - 1)^2 \Leftrightarrow \left[\begin{aligned} 2\sqrt{2x - 1} + 1 &= 2x - 1 \\ 2\sqrt{2x - 1} + 1 &= 1 - 2x. \end{aligned}\right.$$

Giải các PT ta được nghiệm $x = 2 + \sqrt{2}$. $\blacksquare$

*Nhận xét.* Cần linh hoạt khi làm xuất hiện số hạng $\pm 2ab$ trong hằng đẳng thức $(1)$ và $(2)$. Nếu cần thiết có thể nhân cả hai vế của phương trình với $2, 4, 6, 8, \dots$ Để hiểu rõ hơn ta xét tiếp các thí dụ sau.

**Thí dụ 4.** *Giải phương trình $x^2 - x - 1000\sqrt{1 + 8000x} = 1000$.*

Để đơn giản ta đặt $a = 1000$. Khi đó PT trở thành $x^2 - x - a\sqrt{1 + 8ax} = a$.

*Phân tích.*
- Nhân cả hai vế của PT với $2$ và biến đổi xuất hiện hằng đẳng thức $(2)$ hoặc $(1)$, PT đều không giải được.
- Nhân cả hai vế của PT với $4$ và biến đổi xuất hiện hằng đẳng thức $(2)$, PT không giải được; với hằng đẳng thức $(1)$, PT giải được.

**Lời giải.** Phương trình $x^2 - x - a\sqrt{1 + 8ax} = a$

$$\Leftrightarrow 4x^2 - 4x - 4a\sqrt{1 + 8ax} = 4a \Leftrightarrow 4x^2 + 4(2a - 1)x + (2a - 1)^2 = (1 + 8ax) + 4a\sqrt{1 + 8ax} + 4a^2$$

$$\Leftrightarrow (2x + 2a - 1)^2 = (\sqrt{1 + 8ax} + 2a)^2 \Leftrightarrow \sqrt{1 + 8ax} = 2x - 1 \text{ hoặc } \sqrt{1 + 8ax} = -2x - 4a - 1.$$

Giải các PT này ta được nghiệm $x = 2a + 1 = 2001$. $\blacksquare$

**Thí dụ 5.** *Giải phương trình $7x^2 + 7x = \sqrt{\dfrac{4x + 9}{28}}$.*

**Lời giải.** Nhân cả hai vế của PT với $28$ ta được $196x^2 + 196x = \sqrt{28}\sqrt{4x + 9}$

$$\Leftrightarrow 196x^2 + 196x = 2\sqrt{28x + 63} \Leftrightarrow 196x^2 + 224x + 64 = (28x + 63) + 2\sqrt{28x + 63} + 1$$

$$\Leftrightarrow (14x + 8)^2 = (\sqrt{28x + 63} + 1)^2 \Leftrightarrow \left[\begin{aligned} 14x + 8 &= \sqrt{28x + 63} + 1 \\ 14x + 8 &= -\sqrt{28x + 63} - 1. \end{aligned}\right.$$

Việc giải các PT này xin dành cho bạn đọc.

**Thí dụ 6.** *Giải phương trình $\sqrt{4 - 3\sqrt{10 - 3x}} = x - 2$.*

**Lời giải.** PT đã cho tương đương với

$$\begin{cases} x - 2 \ge 0 \\ 4 - 3\sqrt{10 - 3x} = (x - 2)^2 \end{cases} \Leftrightarrow \begin{cases} x \ge 2 \\ -3\sqrt{10 - 3x} = x^2 - 4x \end{cases} \Leftrightarrow \begin{cases} x \ge 2 \\ -12\sqrt{10 - 3x} = 4x^2 - 16x \end{cases}$$

$$\Leftrightarrow \begin{cases} x \ge 2 \\ 4(10 - 3x) - 12\sqrt{10 - 3x} + 9 = 4x^2 - 28x + 49 \end{cases} \Leftrightarrow \begin{cases} x \ge 2 \\ (2\sqrt{10 - 3x} - 3)^2 = (2x - 7)^2. \end{cases}$$

Từ đây ta tìm được nghiệm $x = 3$. $\blacksquare$

**Thí dụ 7.** *Giải phương trình $(4x - 1)\sqrt{x^2 + 1} = 2x^2 + 2x + 1$.*

**Lời giải.** Nhân cả hai vế của PT với $8$ ta được

$$8(4x - 1)\sqrt{x^2 + 1} = 16x^2 + 16x + 8 \Leftrightarrow (4x - 1)^2 - 8(4x - 1)\sqrt{x^2 + 1} + 16(x^2 + 1) = 16x^2 - 24x + 9$$

$$\Leftrightarrow \bigl((4x - 1) - 4\sqrt{x^2 + 1}\bigr)^2 = (4x - 3)^2 \Leftrightarrow 2\sqrt{x^2 + 1} = 1 \text{ hoặc } \sqrt{x^2 + 1} = 2x - 1.$$

Giải các PT này ta được nghiệm $x = \dfrac{4}{3}$. $\blacksquare$

**Thí dụ 8.** *Giải phương trình $x\sqrt{x^2 - x + 1} + 2\sqrt{3x + 1} = x^2 + x + 3$.*

**Lời giải.** Nhân cả hai vế của PT với $2$ ta được $2x\sqrt{x^2 - x + 1} + 4\sqrt{3x + 1} = 2x^2 + 2x + 6$

$$\Leftrightarrow \bigl(x^2 - 2x\sqrt{x^2 - x + 1} + (x^2 - x + 1)\bigr) + \bigl((3x + 1) - 4\sqrt{3x + 1} + 4\bigr) = 0$$

$$\Leftrightarrow \left(\sqrt{x^2 - x + 1} - x\right)^2 + \left(\sqrt{3x + 1} - 2\right)^2 = 0 \Leftrightarrow \begin{cases} \sqrt{x^2 - x + 1} - x = 0 \\ \sqrt{3x + 1} - 2 = 0 \end{cases} \Leftrightarrow x = 1. \quad \blacksquare$$

### Bài tập

Để kết thúc bài viết mời các bạn thử vận dụng hai hằng đẳng thức $(1)$ và $(2)$ để giải các phương trình chứa căn bậc hai sau:

1. $2\sqrt{2x - 1} = x^2 - 2x$;
2. $\sqrt{x + 1} = x^2 + 4x + 5$;
3. $x^2 - 2 = \sqrt{x + 2}$;
4. $x^2 + x + 12\sqrt{x + 1} = 36$;
5. $2x^2 + 2x + 1 = \sqrt{4x + 1}$;
6. $\sqrt{3x - 2} = -4x^2 + 21x - 22$;
7. $x^4 + \sqrt{x^2 + 3} = 3$;
8. $1 + \sqrt{1 + x} = x^2$;
9. $x^2 - 5x + 4 = 2\sqrt{x - 1}$;
10. $2x^2 + 4x = \sqrt{\dfrac{x + 3}{2}}$;
11. $x^2 - 1 = 2x\sqrt{x^2 - 2x}$;
12. $(x + 3)\sqrt{(4 - x)(12 + x)} = 28 - x$;
13. $x^2 + 3x + 1 = (x + 3)\sqrt{x^2 + 1}$;
14. $(x + 1)\sqrt{x^2 - 3x + 3} = x^2 - 2x + 3$;
15. $(x + 2)\sqrt{x^2 - 2x + 2} = x^2 + x - 1$;
16. $(x + 1)\sqrt{x^2 - 2x + 3} = x^2 + 1$;
17. $2(1 - x)\sqrt{x^2 + 2x - 1} = x^2 - 2x - 1$;
18. $x + 4\sqrt{x + 3} + 2\sqrt{3 - 2x} = 11$;
19. $\sqrt{2x^2 + x + 9} + \sqrt{2x^2 - x + 1} = x + 4$;
20. $2\sqrt{2x + 4} + 4\sqrt{2 - x} = \sqrt{9x^2 + 16}$;
21. $4x^2 + 3x + 3 = 4x\sqrt{x + 3} + 2\sqrt{2x - 1}$;
22. $1 + x - 2x^2 = \sqrt{4x^2 - 1} - \sqrt{2x + 1}$.
