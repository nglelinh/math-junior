---
layout: thtt_article
title: "Hệ phương trình có chứa tham số"
slug: "02-he-phuong-trinh-co-chua-tham-so"
section: "Dành cho Trung học cơ sở"
author: "Cao Quốc Cường (GV THCS Vĩnh Tường, Vĩnh Phúc)"
issue: 395
month: "05"
year: 2010
magazine_pages: "1–2, 15"
pages: "1–2, 15"
lang: vi
permalink: /thtt/395/02-he-phuong-trinh-co-chua-tham-so/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/395/photos/header-thcs.webp' | relative_url }}" alt="Dành cho Trung học cơ sở">
</figure>

Khi gặp những bài toán tìm điều kiện của tham số để hệ phương trình (HPT) có nghiệm duy nhất, vô nghiệm, vô số nghiệm, học sinh thường mắc nhiều sai sót. Trong bài viết này sẽ hệ thống lại một số cách làm cơ bản và những sai lầm thường gặp, giúp các em tránh sai lầm khi gặp các bài tập dạng này.

### Bài toán 1

*Cho hệ phương trình ($m$ là tham số):*
$$\begin{cases} mx + 4y = 20 & (1) \\ x + my = 10 & (2) \end{cases}$$
*Với giá trị nào của $m$ thì hệ phương trình đã cho:*
a) *Vô nghiệm;*
b) *Có nghiệm duy nhất;*
c) *Vô số nghiệm.*

**Lời giải.**

**Cách 1.** Từ PT(2) $\Rightarrow x = 10 - my$, thế vào PT(1) ta có
$$y(4 - m^2) = 20 - 10m \quad (3)$$
Dễ thấy số nghiệm của HPT đã cho chính là số nghiệm của PT(3).

a) HPT đã cho vô nghiệm $\Leftrightarrow$ PT(3) vô nghiệm
$$\Leftrightarrow \begin{cases} 4 - m^2 = 0 \\ 20 - 10m \ne 0 \end{cases} \Leftrightarrow m = -2.$$

b) HPT đã cho có nghiệm duy nhất $\Leftrightarrow$ PT(3) có nghiệm duy nhất $\Leftrightarrow 4 - m^2 \ne 0 \Leftrightarrow m \ne \pm 2$.

c) HPT có vô số nghiệm thì PT(3) có vô số nghiệm
$$\Leftrightarrow \begin{cases} 4 - m^2 = 0 \\ 20 - 10m = 0 \end{cases} \Leftrightarrow m = 2. \quad \blacksquare$$

*Sai lầm thường gặp.* Khi xét trường hợp PT(3) vô nghiệm nhiều bạn quên điều kiện $20 - 10m \ne 0$. Vì vậy dẫn tới kết luận sai: HPT vô nghiệm $\Leftrightarrow m = \pm 2$.

**Cách 2.**
- Nếu $m = 0$, HPT đã cho trở thành $\begin{cases} x = 10 \\ y = 5. \end{cases}$ Hệ PT có nghiệm duy nhất.
- Nếu $m \ne 0$, HPT đã cho tương đương với
$$\begin{cases} y = \dfrac{-m}{4}x + 5 & (a) \\ y = \dfrac{-1}{m}x + \dfrac{10}{m} & (b) \end{cases}$$

Dễ thấy số nghiệm của HPT đã cho chính là số giao điểm của hai đường thẳng $(a)$ và $(b)$.

a) HPT đã cho vô nghiệm $\Leftrightarrow (a) \parallel (b) \Leftrightarrow \begin{cases} \dfrac{-m}{4} = \dfrac{-1}{m} \\ 5 \ne \dfrac{10}{m} \end{cases} \Leftrightarrow m = -2.$

b) HPT đã cho có nghiệm duy nhất $\Leftrightarrow (a)$ cắt $(b) \Leftrightarrow \dfrac{-m}{4} \ne \dfrac{-1}{m} \Leftrightarrow m \ne \pm 2.$

c) HPT đã cho có vô số nghiệm $\Leftrightarrow (a) \equiv (b) \Leftrightarrow \begin{cases} \dfrac{-m}{4} = \dfrac{-1}{m} \\ 5 = \dfrac{10}{m} \end{cases} \Leftrightarrow m = 2. \quad \blacksquare$

*Sai lầm thường gặp.* Khi xét trường hợp $(a) \parallel (b)$ nhiều bạn chỉ xét điều kiện $\dfrac{-m}{4} = \dfrac{-1}{m}$ mà quên điều kiện $5 \ne \dfrac{10}{m}$ nên dẫn tới kết luận sai: HPT vô nghiệm $\Leftrightarrow m = \pm 2$.

### Bài toán 2

*Cho hệ phương trình*
$$\begin{cases} mx - y - n = 0 \\ (x + y - 2)(x - 2y + 1) = 0 \end{cases}$$
*($m, n$ là tham số). Tìm các giá trị của $m, n$ để hệ phương trình vô nghiệm.*

**Lời giải.** HPT đã cho tương đương với
$$\begin{cases} mx - y - n = 0 \\ x + y - 2 = 0 \end{cases} \quad \text{hoặc} \quad \begin{cases} mx - y - n = 0 \\ x - 2y + 1 = 0 \end{cases}$$
$$\Leftrightarrow \begin{cases} y = mx - n & (a) \\ y = -x + 2 & (b) \end{cases} \text{ (I)} \quad \text{hoặc} \quad \begin{cases} y = mx - n & (c) \\ y = \dfrac{1}{2}x + \dfrac{1}{2} & (d) \end{cases} \text{ (II)}$$

Ta có HPT đã cho vô nghiệm $\Leftrightarrow$ cả HPT (I) và HPT (II) vô nghiệm
$$\Leftrightarrow \begin{cases} a \parallel b \\ c \parallel d \end{cases} \Leftrightarrow \begin{cases} m = -1;\, n \ne -2 \\ m = \dfrac{1}{2};\, n \ne -\dfrac{1}{2}. \end{cases}$$

Vậy không tồn tại $m, n$ để HPT đã cho vô nghiệm. $\blacksquare$

### Bài toán 3

*Cho hệ phương trình*
$$\begin{cases} mx + y = -1 \\ x + y = -m. \end{cases}$$
*Tìm $m$ để hệ phương trình có nghiệm duy nhất $(x, y)$ thỏa mãn $y^2 = x$.*

**Lời giải.** Rút $y$ từ PT thứ nhất của hệ rồi thế vào PT thứ hai của hệ ta có
$$(1 - m)x = 1 - m \quad (1)$$
Ta có HPT đã cho có nghiệm duy nhất $\Leftrightarrow$ PT(1) có nghiệm duy nhất $\Leftrightarrow m \ne 1 \quad (*)$.

Khi đó HPT có nghiệm $\begin{cases} x = 1 \\ y = -m - 1. \end{cases}$

Mặt khác, $y^2 = x \Leftrightarrow (-m - 1)^2 = 1 \Leftrightarrow \left[\begin{array}{l} m = 0 \\ m = -2 \end{array}\right.$ (thỏa mãn ĐK $(*)$).

Vậy có hai giá trị của $m$ là $m = 0$ hoặc $m = -2$. $\blacksquare$

### Bài toán 4

*Cho hệ phương trình*
$$\begin{cases} x + my = 3m & (1) \\ mx - y = m^2 - 2 & (2) \end{cases}$$
*Tìm $m$ để hệ phương trình trên có nghiệm duy nhất thỏa mãn $x^2 - 2x - y > 0$.*

**Lời giải.** Từ PT(1) ta có $x = 3m - my \quad (*)$, thế vào PT(2) ta có
$$m(3m - my) - y = m^2 - 2 \Leftrightarrow y(m^2 + 1) = 2m^2 + 2 \Leftrightarrow y = 2,$$
thay vào PT$(*)$ ta có $x = m$.

Vậy HPT luôn có nghiệm duy nhất $\begin{cases} x = m \\ y = 2. \end{cases}$

Để $x^2 - 2x - y > 0 \Leftrightarrow m^2 - 2m - 2 > 0 \Leftrightarrow (m - 1)^2 - 3 > 0 \Leftrightarrow \left[\begin{array}{l} m > 1 + \sqrt{3} \\ m < 1 - \sqrt{3}. \end{array}\right. \quad \blacksquare$

### Bài toán 5

*Cho hệ phương trình*
$$\begin{cases} (m - 1)x + y = 3m - 4 & (1) \\ x + (m - 1)y = m & (2) \end{cases}$$
*Tìm $m$ để hệ phương trình có nghiệm duy nhất thỏa mãn $x + y = 2$.*

**Lời giải.** Từ PT(2) $\Rightarrow x = m - (m - 1)y$, thế vào PT(1) ta có
$$y(m^2 - 2m) = m^2 - 4m + 4 \quad (3)$$
Vậy, HPT đã cho có nghiệm duy nhất $\Leftrightarrow$ PT(3) có nghiệm duy nhất $\Leftrightarrow m^2 - 2m \ne 0 \Leftrightarrow m \ne 0$ và $m \ne 2 \quad (*)$.

Khi đó nghiệm của HPT đã cho là $\begin{cases} x = \dfrac{3m - 2}{m} \\ y = \dfrac{m - 2}{m}. \end{cases}$

Để $x + y = 2$ ta có $\dfrac{3m - 2}{m} + \dfrac{m - 2}{m} = 2 \Leftrightarrow m = 2$ (không thỏa mãn ĐK $(*)$). Vậy không tìm được giá trị của $m$ để HPT đã cho có nghiệm duy nhất thỏa mãn $x + y = 2$. $\blacksquare$

### Bài toán 6

*Cho hệ phương trình*
$$\begin{cases} ax + y = b & (1) \\ x^2 - 4y^2 = 1 & (2) \end{cases} \quad (a, b \text{ là tham số})$$
*Tìm các giá trị của $a$ để hệ phương trình trên có nghiệm với mọi $b$.*

**Lời giải.** Từ PT(1) $\Rightarrow y = b - ax$, thế vào PT(2) ta có $x^2 - 4(b - ax)^2 = 1$
$$\Leftrightarrow (1 - 4a^2)x^2 + 8abx - 4b^2 - 1 = 0 \quad (3)$$

- Nếu $1 - 4a^2 = 0 \Leftrightarrow |a| = \dfrac{1}{2}$ thì
$$\text{PT}(3) \Leftrightarrow \left[\begin{array}{l} 4bx = 4b^2 + 1 \\ -4bx = 4b^2 + 1. \end{array}\right.$$
chúng đều vô nghiệm khi $b = 0$, nên HPT đã cho vô nghiệm khi $b = 0$.

- Nếu $1 - 4a^2 \ne 0 \Leftrightarrow |a| \ne \dfrac{1}{2}$ thì HPT đã cho có nghiệm với mọi $b \Leftrightarrow$ PT(3) có nghiệm với mọi $b \Leftrightarrow \Delta' = 4b^2 + 1 - 4a^2 \ge 0,\; \forall b \Leftrightarrow 1 - 4a^2 \ge 0 \Leftrightarrow |a| < \dfrac{1}{2}$ (do $|a| \ne \dfrac{1}{2}$). $\blacksquare$

*(Lưu ý: Trên bản in gốc trang 15 ghi $1 - a^2 \ge 0$ do lỗi in, chính xác là $1 - 4a^2 \ge 0 \Leftrightarrow |a| < \dfrac{1}{2}$.)*

### Những sai lầm thường gặp

- Ở bài toán 2 nhiều bạn thường nhầm các kí hiệu "hoặc" và "đồng thời". Các bạn cần chú ý để HPT đã cho vô nghiệm thì đồng thời HPT (I) và HPT (II) vô nghiệm.
- Ở bài toán 5, sau khi tìm được giá trị của $m$ nhiều bạn không kiểm tra điều kiện của $m$ nên vẫn kết luận $m = 2$.
- Ở bài toán 6 nhiều bạn không xét trường hợp $1 - 4a^2 = 0$. Vì vậy có kết luận sai là $|a| \le \dfrac{1}{2}$.

### Bài tập áp dụng

1. Tìm $m$ để hệ phương trình $\begin{cases} mx - y = 2 \\ 3x + my = 5 \end{cases}$ có nghiệm duy nhất thỏa mãn $x + y < 1$.
2. Tìm các giá trị của $m$ để hệ phương trình $\begin{cases} 2x + my = m + 2 \\ (m + 1)x + 2my = 2m + 4 \end{cases}$ có vô số nghiệm.
3. Tìm $a$ để hệ phương trình $\begin{cases} (a + 1)x - y = a + 1 \\ x + (a - 1)y = 2 \end{cases}$ có nghiệm duy nhất thỏa mãn $x - y = 0$.
4. Tìm các giá trị của $a$ để hệ phương trình $\begin{cases} (a + 1)x + 8y = 4a \\ ax + (a + 3)y = 3a - 1 \end{cases}$ có vô số nghiệm.
