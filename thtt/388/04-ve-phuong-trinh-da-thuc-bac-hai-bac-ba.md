---
layout: thtt_article
title: "Về phương trình đa thức bậc hai, bậc ba"
slug: "04-ve-phuong-trinh-da-thuc-bac-hai-bac-ba"
section: "Chuẩn bị thi vào đại học"
author: "Đặng Thanh Hải – Trần Tuyết Thanh (GV Học viện PKKQ, Sơn Tây, Hà Nội)"
issue: 388
month: "10"
year: 2009
magazine_pages: "6–8, 15"
pages: "6–8, 15"
lang: vi
permalink: /thtt/388/04-ve-phuong-trinh-da-thuc-bac-hai-bac-ba/
---

## I. Phương trình bậc hai

Đây là dạng phương trình (PT) có thể nói là đơn giản và cách giải của chúng được trình bày kĩ trong các sách giáo khoa. Chính vì vậy, chúng tôi không có bình luận gì về phương pháp giải mà chỉ đưa ra một số thí dụ tương đối điển hình nhằm làm cơ sở để giải các dạng phương trình bậc cao, giúp các bạn học sinh ôn thi tốt nghiệp THPT và thi tuyển sinh vào các trường Đại học, Cao đẳng.

### ★ Thí dụ 1

*Các số thực $a, b, c$ thỏa mãn điều kiện $5a + 2b + 3c = 0$. Chứng minh rằng phương trình $ax^2 + bx + c = 0$ luôn có nghiệm.*

**Lời giải.** Nếu $a = 0$ thì $2b + 3c = 0 \Rightarrow b = -\dfrac{3}{2}c$, phương trình $bx + c = 0$ có nghiệm $x = \dfrac{2}{3}$ (nếu $b \neq 0$) hoặc nghiệm đúng $\forall x$ (nếu $b = c = 0$). Xét $a \neq 0$. Từ giả thiết có $b = -\dfrac{5a + 3c}{2}$. Khi đó

$$\Delta = b^2 - 4ac = \left(-\frac{5a + 3c}{2}\right)^2 - 4ac = \frac{1}{4}(25a^2 + 9c^2 + 30ac) - 4ac$$

$$= \frac{1}{4}(25a^2 + 9c^2 + 14ac) = \frac{1}{4}\left(\left(\frac{7}{2}a + 2c\right)^2 + 5c^2 + \frac{51}{4}a^2\right) \ge 0.$$

Từ đó suy ra PT $ax^2 + bx + c = 0$ luôn có nghiệm. $\square$

### ★ Thí dụ 2

*Tìm $m$ để phương trình $x^2 - 5x + m = 0$ có hai nghiệm phân biệt mà nghiệm này gấp đôi nghiệm kia.*

**Lời giải.** Để PT đã cho có hai nghiệm phân biệt, trước hết phải có

$$\Delta = 25 - 4m > 0 \Rightarrow m < \frac{25}{4}. \qquad (1)$$

Khi đó, không mất tính tổng quát giả sử $x_1; x_2 = 2x_1$ là các nghiệm của PT. Áp dụng định lí Viète ta có

$$\begin{cases} x_1 x_2 = m \\ x_1 + x_2 = 5. \end{cases} \qquad (2)$$

Thay $x_2 = 2x_1$ vào $(2)$ ta được $\begin{cases} x_1^2 = \dfrac{m}{2} \\ 3x_1 = 5 \end{cases} \Rightarrow m = \dfrac{50}{9}$ (thỏa mãn $(1)$). Ngược lại, với $m = \dfrac{50}{9}$, ta có $x^2 - 5x + \dfrac{50}{9} = 0 \iff x_1 = \dfrac{5}{3}$ hoặc $x_2 = \dfrac{10}{3} = 2x_1$ (thỏa mãn). Vậy $m = \dfrac{50}{9}$ là giá trị cần tìm. $\square$

## II. Phương trình bậc ba

Phương trình bậc ba là phương trình có dạng

$$ax^3 + bx^2 + cx + d = 0 \quad (a \neq 0). \qquad (1)$$

Khi giải PT $(1)$ thường áp dụng các cách sau:
- **Cách 1.** Đưa về PT tích.
- **Cách 2.** Áp dụng tính chất cực trị của hàm bậc ba (tổng quát hơn là phương pháp hàm số).
- **Cách 3.** Đổi vai trò giữa tham số và biến số.

### 1. Cách 1. Đưa về PT tích

Thường áp dụng các kết quả sau:
- Nếu PT $(1)$ với các hệ số $a, b, c, d$ là các số nguyên, có nghiệm nguyên $x_0$ thì $x_0$ là ước của số hạng tự do $d$.
- Nếu PT $(1)$ với các hệ số nguyên có nghiệm hữu tỉ $x_0 = \dfrac{p}{q}$ ($(p, q) = 1$) thì $p$ là ước của $d$, còn $q$ là ước của $a$.
- Trong trường hợp PT có tham số, nếu đồ thị hàm $y = f(x, m)$ có điểm cố định $A(x_0; 0)$ thì PT $f(x, m) = 0$ có nghiệm $x_0$ với mọi $m$. Khi đó PT $(1) \iff (x - x_0)g(x) = 0$ (trong đó $g(x)$ là tam thức bậc hai).

### ★ Thí dụ 3

*Giải phương trình $x^3 - 6x^2 + 7x + 2 = 0$.* $(1)$

**Lời giải.** Ta có $d = 2$ có bốn ước là $\pm 1; \pm 2$. Thử thấy $x = 2$ là một nghiệm của PT $(1)$. Do đó

$$(1) \iff (x - 2)(x^2 - 4x - 1) = 0 \iff \left[\begin{array}{l} x = 2 \\ x = 2 + \sqrt{5} \\ x = 2 - \sqrt{5}. \end{array}\right.$$

Vậy tập nghiệm của PT $(1)$ là $\{2; 2 - \sqrt{5}; 2 + \sqrt{5}\}$. $\square$

### 2. Cách 2. Sử dụng tính chất cực trị của hàm bậc ba (phương pháp hàm số)

Xét hàm số $y = ax^3 + bx^2 + cx + d$ với $a \neq 0$, có đồ thị là $(C)$; $y' = 3ax^2 + 2bx + c$.

a) PT $y' = 0$ vô nghiệm hoặc có nghiệm kép thì hàm số $y$ luôn đồng biến hoặc nghịch biến. PT $y = 0$ có đúng một nghiệm.
b) PT $y' = 0$ có hai nghiệm phân biệt $x_1, x_2$ khi và chỉ khi $y$ đạt cực đại, cực tiểu tại các điểm $x_1, x_2$. Nếu các giá trị cực trị là $y_1, y_2$ thì $y_1 = r(x_1); y_2 = r(x_2)$, trong đó $r(x)$ là số dư của phép chia $y(x)$ cho $y'(x)$.
   - $y_1 \cdot y_2 < 0 \iff (C)$ cắt trục hoành tại ba điểm phân biệt $\iff$ PT $y = 0$ có ba nghiệm phân biệt.
   - $y_1 \cdot y_2 = 0 \iff (C)$ tiếp xúc với $Ox \iff$ PT $y = 0$ có đúng hai nghiệm (một nghiệm đơn và một nghiệm kép).
   - $y_1 \cdot y_2 > 0$ (hoặc $y' = 0$ không có hai nghiệm phân biệt) $\iff (C)$ cắt trục hoành tại một điểm $\iff$ PT $y = 0$ có đúng một nghiệm.

### ★ Thí dụ 4

*Chứng minh rằng phương trình $(x + a)^3 + (x + b)^3 - x^3 = 0$ $(1)$ luôn có nghiệm duy nhất.*

**Lời giải.** Xét hàm số $y = (x + a)^3 + (x + b)^3 - x^3 = x^3 + 3(a + b)x^2 + 3(a^2 + b^2)x + a^3 + b^3$ $(C)$. Ta có $y' = 3x^2 + 6(a + b)x + 3(a^2 + b^2)$. Xét $y'$, có $\Delta' = 9(a + b)^2 - 9(a^2 + b^2) = 18ab$.

- **Trường hợp 1.** Nếu $\Delta' = 18ab \le 0 \iff ab \le 0$ thì $y' \ge 0$ với mọi $x$, suy ra hàm số $y$ đồng biến trên $\mathbb{R}$. Từ đó $(C)$ và $Ox$ có duy nhất một giao điểm. Vậy PT $y = 0$ có nghiệm duy nhất.
- **Trường hợp 2.** Nếu $\Delta' > 0 \iff ab > 0$, thì khi đó $y' = 0$ có hai nghiệm phân biệt $x_1, x_2$. Gọi $y_1, y_2$ là các giá trị cực trị của hàm số $y$. Lấy $y(x)$ chia cho $y'(x)$ được thương là $p(x)$ và dư là $r(x) = -ab(4x + a + b)$. Ta có $y_1 = r(x_1)$, $y_2 = r(x_2)$. Từ đó

$$y_1 \cdot y_2 = r(x_1) \cdot r(x_2) = a^2 b^2 (4x_1 + a + b)(4x_2 + a + b)$$

$$= a^2 b^2 \big(16x_1 x_2 + 4(a + b)(x_1 + x_2) + (a + b)^2\big)$$

$$= a^2 b^2 \big(16(a^2 + b^2) - 7(a + b)^2\big) = a^2 b^2 (9a^2 + 9b^2 - 14ab)$$

$$= a^2 b^2 \big((3a - 3b)^2 + 4ab\big) > 0, \quad \text{vì } ab > 0.$$

Do $y_1 \cdot y_2 > 0$ nên $(C)$ và $Ox$ có duy nhất một giao điểm. Suy ra PT $y = 0$ có nghiệm duy nhất. Từ hai trường hợp trên suy ra PT $y = 0$ luôn có nghiệm duy nhất. $\square$

### 3. Cách 3. Phương pháp đổi vai trò tham số và biến số

Xét phương trình $f(x, m) = 0$ $(1)$ với $x$ là biến số, $m$ là tham số. Nếu ta quan niệm $m$ là biến số, còn $x$ là tham số, thì việc rút được $m$ theo $x$ đôi khi thuận tiện hơn nhiều.

### ★ Thí dụ 5

*Cho phương trình $x^3 - mx^2 - (m + 1)x + m^2 + m = 0$. $(1)$ Xác định $m$ để phương trình $(1)$ có đúng ba nghiệm phân biệt.*

**Lời giải.** Viết PT $(1)$ lại dưới dạng $g(m) = m^2 - (x^2 + x - 1)m + x^3 - x = 0$. $(2)$ Xem $(2)$ là PT bậc hai (đối với $m$). Ta có $\Delta_g = (x^2 + x - 1)^2 - 4(x^3 - x) = (x^2 - x - 1)^2 \ge 0, \forall x$. Vậy

$$(2) \iff \left[\begin{array}{l} m = x^2 - 1 \\ m = x \end{array}\right. \iff \left[\begin{array}{l} x = m \\ x^2 - m - 1 = 0. \qquad (3) \end{array}\right.$$

Đặt $f(x) = x^2 - m - 1$. Ta thấy PT $(1)$ có đúng ba nghiệm phân biệt $\iff$ PT $(3)$ có đúng hai nghiệm phân biệt khác $m$. Tức là

$$\begin{cases} m + 1 > 0 \\ f(m) = m^2 - m - 1 \neq 0 \end{cases} \iff \begin{cases} m > -1 \\ m \neq \dfrac{1 \pm \sqrt{5}}{2}. \end{cases}$$

Vậy với $m > -1$ và $m \neq \dfrac{1 \pm \sqrt{5}}{2}$ thì PT $(1)$ có đúng ba nghiệm phân biệt. $\square$

## III. Bài tập tự luyện

1. Tìm $a, b$ để đồ thị hàm số $y = x^3 + ax + b$ cắt trục hoành tại ba điểm phân biệt cách đều nhau.
2. Xác định $m$ để phương trình $x^3 - 3mx^2 + 3(m^2 - 1)x + 1 - m^2 = 0$ có đúng ba nghiệm dương phân biệt.
3. Xác định các giá trị của $a, b$ để phương trình $x^3 - ax^2 + (b - 2a)x + 2a^2 - ab = 0$ có ba nghiệm phân biệt.
4. Cho hàm số $y = x^3 - (m + 1)x^2 - (2m^2 - 3m + 2)x + 2m(2m - 1)$. Gọi họ đồ thị của hàm số là $(C_m)$.
   a) Tìm các điểm cố định của họ đồ thị $(C_m)$.
   b) Tìm các giá trị của tham số $m$ để $(C_m)$ cắt trục $Ox$ tại ba điểm phân biệt.
5. Tìm $m$ để phương trình $mx^3 - 7x^2 + 7x - 2 = 0$ có ba nghiệm lập thành một cấp số nhân.
6. Gọi $x_1, x_2$ là hai nghiệm của phương trình $2x^2 + 2(m + 1)x + m^2 + 4m + 3 = 0$. Với giá trị nào của $m$ thì biểu thức $A = |x_1 x_2 - 2(x_1 + x_2)|$ đạt giá trị lớn nhất?
