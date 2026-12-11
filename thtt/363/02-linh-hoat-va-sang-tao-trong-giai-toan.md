---
layout: thtt_article
title: "Linh hoạt và sáng tạo trong giải toán"
slug: "02-linh-hoat-va-sang-tao-trong-giai-toan"
section: "Dành cho Trung học cơ sở"
author: "Vũ Hữu Bình (Hà Nội)"
issue: 363
month: "09"
year: 2007
magazine_pages: "2–3"
pages: "2–3"
lang: vi
permalink: /thtt/363/02-linh-hoat-va-sang-tao-trong-giai-toan/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/363/photos/banner-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho Trung học cơ sở">
</figure>

Nhiều dạng toán đã có đường lối giải rõ ràng, nhưng với từng bài toán cụ thể vẫn có những cách giải riêng phù hợp với đặc điểm của từng bài.

Ta hãy xét những bài toán sau đây.

### Bài toán 1

*Giải phương trình*

$$|x + 1| + |x + 2| = 3x.$$

**Cách giải thông thường.** Theo định nghĩa về giá trị tuyệt đối ta có bảng sau:

| $x$ | $x < -2$ | $-2$ | $-2 < x < -1$ | $-1$ | $x > -1$ |
| --- | :---: | :---: | :---: | :---: | :---: |
| $\|x + 1\|$ | $-x - 1$ | | $-x - 1$ | $0$ | $x + 1$ |
| $\|x + 2\|$ | $-x - 2$ | $0$ | $x + 2$ | | $x + 2$ |

- Với $x < -2$ ta có $(-x - 1) + (-x - 2) = 3x \Leftrightarrow 5x = -3 \Leftrightarrow x = -\dfrac{3}{5}$ (không thỏa mãn $x < -2$).
- Với $-2 \le x \le -1$ ta có $(-x - 1) + (x + 2) = 3x \Leftrightarrow 3x = 1 \Leftrightarrow x = \dfrac{1}{3}$ (không thỏa mãn $-2 \le x \le -1$).
- Với $x > -1$ ta có $(x + 1) + (x + 2) = 3x \Leftrightarrow x = 3$ (thỏa mãn $x > -1$).

Vậy phương trình đã cho có nghiệm duy nhất $x = 3$. $\square$

**Cách giải sáng tạo.** Vế trái của phương trình đã cho không âm nên $3x \ge 0$, suy ra $x \ge 0$. Do đó $|x + 1| = x + 1$, $|x + 2| = x + 2$. Dẫn đến

$$(x + 1) + (x + 2) = 3x \Leftrightarrow x = 3 \quad (\text{thỏa mãn } x \ge 0).$$

Phương trình đã cho có nghiệm duy nhất $x = 3$. $\square$

### Bài toán 2

*Giải hệ phương trình*

$$\begin{cases} x^2 + 4y + 4 = 0 & (1) \\ y^2 + 4x + 4 = 0 & (2) \end{cases}$$

**Cách giải thông thường.** Ở hệ phương trình trên khi thay $x$ bởi $y$, thay $y$ bởi $x$ thì phương trình này trở thành phương trình kia. Với hệ phương trình như vậy, ta thường trừ theo vế hai phương trình:

$$x^2 - y^2 + 4y - 4x = 0 \Leftrightarrow (x - y)(x + y - 4) = 0 \Leftrightarrow \left[\begin{array}{l} x - y = 0 \\ x + y - 4 = 0. \end{array}\right.$$

- Xét trường hợp $x - y = 0$, PT (1) trở thành $x^2 + 4x + 4 = 0$ hay $(x + 2)^2 = 0$. Ta được $x = -2$, suy ra $y = -2$.
- Xét trường hợp $x + y - 4 = 0$, PT (1) trở thành $x^2 + 4(4 - x) + 4 = 0 \Leftrightarrow x^2 - 4x + 20 = 0 \Leftrightarrow (x - 2)^2 + 16 = 0$, PT này vô nghiệm.

Vậy hệ đã cho có nghiệm duy nhất $(x; y) = (-2; -2)$. $\square$

**Cách giải sáng tạo.** Cộng theo vế hai phương trình, ta được $x^2 + 4y + 4 + y^2 + 4x + 4 = 0$ nên $(x + 2)^2 + (y + 2)^2 = 0$. Do đó $x = y = -2$, thỏa mãn hệ phương trình.

Vậy hệ đã cho có nghiệm duy nhất $(x; y) = (-2; -2)$. $\square$

### Bài toán 3

*Tìm $m$ để phương trình*

$$mx^2 + (3m + 1)x + (2m + 1) = 0 \qquad (3)$$

*có hai nghiệm âm.*

**Cách giải thông thường.** Kí hiệu $P$ và $S$ thứ tự là tích và tổng hai nghiệm của PT (3). Điều kiện để PT (3) có hai nghiệm âm là

$$\begin{cases} m \ne 0 \\ \Delta \ge 0 \\ P > 0 \\ S < 0 \end{cases}$$

Nhận thấy

$$\Delta = (3m + 1)^2 - 4m(2m + 1) = m^2 + 2m + 1 = (m + 1)^2 \ge 0 \quad \forall m.$$

$$P > 0 \Leftrightarrow \frac{2m + 1}{m} > 0 \Leftrightarrow \left[\begin{array}{l} m < -\dfrac{1}{2} \\ m > 0 \end{array}\right.$$

$$S < 0 \Leftrightarrow -\frac{3m + 1}{m} < 0 \Leftrightarrow \frac{3m + 1}{m} > 0 \Leftrightarrow \left[\begin{array}{l} m < -\dfrac{1}{3} \\ m > 0. \end{array}\right.$$

Vậy điều kiện để PT (3) có hai nghiệm âm là $m < -\dfrac{1}{2}$ hoặc $m > 0$. $\square$

**Cách giải sáng tạo.** Với $m = 0$, PT (3) trở thành $x + 1 = 0$, có một nghiệm $x = -1$.

Với $m \ne 0$, PT (3) là phương trình bậc hai. Ta thấy $m - (3m + 1) + (2m + 1) = 0$ nên PT (3) có hai nghiệm $x_1 = -1$ và $x_2 = -\dfrac{2m + 1}{m}$.

Hiển nhiên $x_1 < 0$. Còn $x_2 < 0 \Leftrightarrow \dfrac{2m + 1}{m} > 0 \Leftrightarrow \left[\begin{array}{l} m < -\dfrac{1}{2} \\ m > 0. \end{array}\right.$

Vậy điều kiện để PT (3) có hai nghiệm âm là $m < -\dfrac{1}{2}$ hoặc $m > 0$. $\square$

### Bài toán 4

*Tìm $m$ để phương trình*

$$x^2 + mx + 2 = 0 \qquad (4)$$

*có hai nghiệm nguyên dương phân biệt.*

**Cách giải thông thường.** Điều kiện để phương trình (4) có hai nghiệm dương phân biệt là

$$\begin{cases} \Delta > 0 \\ P > 0 \\ S > 0 \end{cases} \Leftrightarrow \begin{cases} m^2 - 8 > 0 \\ 2 > 0 \\ -m > 0 \end{cases} \Leftrightarrow \begin{cases} m^2 > 8 \\ m < 0 \end{cases} \Leftrightarrow m < -2\sqrt{2}.$$

Bây giờ ta tìm điều kiện để hai nghiệm dương phân biệt của (4) là số nguyên. Do $S$ là số nguyên nên $m$ là số nguyên. Điều kiện cần để (4) có nghiệm nguyên là $\Delta$ phải là số chính phương, tức là $m^2 - 8$ là số chính phương.

Đặt $m^2 - 8 = k^2$ với $k$ nguyên dương, ta có $m^2 - k^2 = 8 \Leftrightarrow (m + k)(m - k) = 8$.

Ta thấy $m + k$ và $m - k$ là ước số của $8$, trong đó $m + k > m - k$. Ngoài ra $(m + k) + (m - k) = 2m$, là số chẵn nên $m + k$ và $m - k$ cùng tính chẵn lẻ.

Do đó:

| $m + k$ | $4$ | $-2$ |
| --- | :---: | :---: |
| $m - k$ | $2$ | $-4$ |

suy ra:

| $m$ | $3$ | $-3$ |
| --- | :---: | :---: |
| $k$ | $1$ | $1$ |

Kết hợp với điều kiện $m < -2\sqrt{2}$ ta chọn $m = -3$. Khi đó PT (4) là $x^2 - 3x + 2 = 0$, có hai nghiệm nguyên dương phân biệt $1$ và $2$. $\square$

**Cách giải sáng tạo.** Giả sử phương trình $x^2 + mx + 2 = 0$ có hai nghiệm nguyên dương phân biệt là $x_1, x_2$ thì $x_1 x_2 = 2$.

Do $x_1, x_2$ nguyên dương và giả sử $x_1 < x_2$ thì $x_1 = 1$, $x_2 = 2$. Khi đó $m = -(x_1 + x_2) = -3$.

Phương trình (4) là $x^2 - 3x + 2 = 0$ có hai nghiệm nguyên dương phân biệt là $1$ và $2$. Vậy $m = -3$. $\square$

### Kết luận

Qua bốn bài toán trên, ta thấy trong giải toán cần vận dụng các phương pháp giải một cách linh hoạt và sáng tạo. Đừng vừa lòng với cách giải chung đã biết, hãy tìm ra cách giải quyết hợp lí cho từng trường hợp cụ thể.

*Linh hoạt và sáng tạo là các phẩm chất của con người năng động, cũng là những phẩm chất mà người học toán cần rèn luyện.*
