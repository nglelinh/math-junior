---
layout: thtt_article
title: "Kỹ thuật sử dụng đồng nhất hệ số trong giải hệ phương trình"
slug: "01-ky-thuat-su-dung-dong-nhat-he-so-trong-giai-he-phuong-trinh"
section: "Dành cho Trung học Cơ sở"
author: "Phạm Việt Bắc (GV THPT Kỳ Anh, Hà Tĩnh)"
issue: 570
month: 12
year: 2024
magazine_pages: "1–4"
lang: vi
permalink: /thtt/570/01-ky-thuat-su-dung-dong-nhat-he-so-trong-giai-he-phuong-trinh/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/570/photos/sec-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho Trung học Cơ sở">
</figure>

**Mở đầu.** Trong đề thi tuyển sinh vào lớp 10 chuyên toán, cũng như các kì thi chọn học sinh giỏi toán lớp 9, lớp 10, các bài toán về hệ phương trình thường xuyên xuất hiện. Phương pháp cơ bản thường sử dụng để giải các hệ phương trình là sử dụng các phép biến đổi đại số, đặt ẩn phụ để đưa về các hệ phương trình cơ bản. Trong quá trình vận dụng các phương pháp trên nhận thấy thường bắt gặp một số khó khăn.

Xuất phát từ thực tiễn trên cũng như mong muốn hình thành cho các em học sinh thêm kĩ năng giải hệ phương trình nên chúng tôi xin giới thiệu với bạn đọc bài viết: *"Kĩ thuật sử dụng đồng nhất hệ số trong giải hệ phương trình"*.

Để bắt đầu tìm hiểu kĩ thuật đồng nhất hệ số ta xem một thí dụ sau:

**Thí dụ 1.** *Giải hệ phương trình*
$$\begin{cases}
\sqrt{7x+y} + \sqrt{2x+y} = 5 \\
x - y + \sqrt{2x+y} = 1.
\end{cases}$$

**Lời giải.** Điều kiện: $\begin{cases} 7x+y \ge 0 \\ 2x+y \ge 0. \end{cases}$

Ta có:
$$x - y + \sqrt{2x+y} = 1 \Leftrightarrow \sqrt{2x+y} + \frac{3}{5}(7x+y) - \frac{8}{5}(2x+y) = 1.$$

Đặt $\begin{cases} a = \sqrt{7x+y} \ge 0 \\ b = \sqrt{2x+y} \ge 0 \end{cases} \Rightarrow \begin{cases} a^2 = 7x+y \\ b^2 = 2x+y. \end{cases}$

Hệ đã cho trở thành:
$$\begin{cases}
a + b = 5 \\
b + \frac{3}{5}a^2 - \frac{8}{5}b^2 = 1
\end{cases} \Rightarrow \begin{cases}
a = 5 - b \\
b + \frac{3}{5}(5 - b)^2 - \frac{8}{5}b^2 = 1.
\end{cases}$$

Suy ra:
$$\begin{cases}
a = 5 - b \\
-b^2 - 5b + 14 = 0
\end{cases} \Rightarrow \begin{cases}
b = 2 \\
a = 3
\end{cases} \Rightarrow \begin{cases}
7x + y = 9 \\
2x + y = 4
\end{cases} \Rightarrow \begin{cases}
x = 1 \\
y = 2.
\end{cases}$$

Vậy hệ đã cho có nghiệm $\begin{cases} x = 1 \\ y = 2. \end{cases}$

**Nhận xét.** Phải chăng việc biến đổi để giải được hệ phương trình đã cho là ngẫu nhiên do may mắn hay có một sự suy luận hợp lí nào đó giúp ta có lời giải như trên.

Ta đi phân tích nhận xét và các cơ sở để có định hướng lời giải.

Ta phân tích:
$$x - y = m(7x+y) + n(2x+y) = (7m + 2n)x + (m + n)y.$$

Suy ra:
$$\begin{cases}
7m + 2n = 1 \\
m + n = -1
\end{cases} \Rightarrow \begin{cases}
m = \frac{3}{5} \\
n = -\frac{8}{5}.
\end{cases}$$

Từ đó ta có:
$$x - y + \sqrt{2x+y} = 1 \Leftrightarrow \sqrt{2x+y} + \frac{3}{5}(7x+y) - \frac{8}{5}(2x+y) = 1.$$

---

**Thí dụ 2.** *Giải hệ phương trình*
$$\begin{cases}
\sqrt{5x+y} + \sqrt{2x+y} = 3 & (1) \\
\sqrt{2x+y} + x - y = 1 & (2)
\end{cases}$$
*(Đề thi học sinh giỏi tỉnh Nghệ An, năm 2014).*

**Phân tích.** Ở đây ta chỉ cần biểu thị $x - y$ theo $5x + y$ và $2x + y$. Giả sử:
$$x - y = m(5x+y) + n(2x+y) = (5m + 2n)x + (m + n)y$$
$$\Rightarrow \begin{cases} 5m + 2n = 1 \\ m + n = -1 \end{cases} \Rightarrow \begin{cases} m = 1 \\ n = -2. \end{cases}$$

Từ đó ta có lời giải.

**Lời giải.** Điều kiện: $\begin{cases} 5x+y \ge 0 \\ 2x+y \ge 0. \end{cases}$

Ta có:
$$\begin{cases}
\sqrt{5x+y} + \sqrt{2x+y} = 3 \\
\sqrt{2x+y} + x - y = 1
\end{cases} \Leftrightarrow \begin{cases}
\sqrt{5x+y} + \sqrt{2x+y} = 3 \\
\sqrt{2x+y} + 5x + y - 2(2x + y) = 1.
\end{cases}$$

Đặt $\begin{cases} a = \sqrt{5x+y} \ge 0 \\ b = \sqrt{2x+y} \ge 0 \end{cases} \Rightarrow \begin{cases} a^2 = 5x+y \\ b^2 = 2x+y. \end{cases}$

Ta có hệ phương trình:
$$\begin{cases}
a + b = 3 \\
b + a^2 - 2b^2 = 1
\end{cases} \Leftrightarrow \begin{cases}
b = 3 - a \\
a^2 - 11a + 16 = 0
\end{cases} \Leftrightarrow \begin{cases}
a = \frac{11 - \sqrt{57}}{2} > 0 \\
b = \frac{\sqrt{57} - 5}{2} > 0
\end{cases}$$
(chú ý rằng với $a = \frac{11 + \sqrt{57}}{2}$ thì $b = 3 - a = 3 - \frac{11 + \sqrt{57}}{2} = \frac{-5 - \sqrt{57}}{2} < 0$: loại).

Suy ra:
$$\begin{cases}
\sqrt{5x+y} = \frac{11 - \sqrt{57}}{2} \\
\sqrt{2x+y} = \frac{\sqrt{57} - 5}{2}
\end{cases} \Leftrightarrow \begin{cases}
5x + y = \frac{89 - 11\sqrt{57}}{2} \\
2x + y = \frac{41 - 5\sqrt{57}}{2}
\end{cases} \Leftrightarrow \begin{cases}
x = 8 - \sqrt{57} \\
y = \frac{9 - \sqrt{57}}{2}
\end{cases} \quad (\text{thoả mãn điều kiện}).$$

Vậy hệ phương trình có nghiệm là:
$$(x; y) = \left(8 - \sqrt{57};\; \frac{9 - \sqrt{57}}{2}\right).$$

---

Bây giờ ta xét dạng hệ phương trình không chứa căn.

**Thí dụ 3.** *Giải hệ phương trình:*
$$\begin{cases}
x^3 + y^3 = 91 & (1) \\
4x^2 + 3y^2 = 16x + 9y & (2)
\end{cases}$$

**Lời giải.** Nhân hai vế của phương trình $(2)$ với $-3$ rồi cộng vế theo vế với phương trình $(1)$ ta có:
$$x^3 + y^3 - 12x^2 - 9y^2 = 91 - 48x - 27y \Leftrightarrow (x - 4)^3 = (3 - y)^3 \Leftrightarrow x = 7 - y.$$

Như vậy ta có:
$$\begin{cases}
x^3 + y^3 = 91 \\
4x^2 + 3y^2 = 16x + 9y
\end{cases} \Leftrightarrow \begin{cases}
x^3 + y^3 = 91 \\
x = 7 - y
\end{cases} \Leftrightarrow \begin{cases}
y^2 - 7y + 12 = 0 \\
x = 7 - y
\end{cases} \Leftrightarrow \left[\begin{aligned}
y &= 4,\; x = 3 \\
y &= 3,\; x = 4.
\end{aligned}\right.$$

Vậy nghiệm của hệ phương trình là:
$$\begin{cases} x = 3 \\ y = 4 \end{cases},\quad \begin{cases} x = 4 \\ y = 3. \end{cases}$$

**Nhận xét.** Khó có thể dùng phép thế hoặc đặt ẩn phụ để giải hệ phương trình trên nhưng ta thấy trong hệ phương trình trên các biến $x, y$ trong từng phương trình đứng độc lập và bậc của $x, y$ đều có bậc $3$, từ đó ta nghĩ đến việc kết hợp hai phương trình để được phương trình dạng $(x + a)^3 = (b - y)^3$.

Nhân phương trình $(2)$ với $m$ rồi cộng vế theo vế với $(1)$ ta có:
$$x^3 + y^3 - 91 + m(4x^2 + 3y^2 - 16x - 9y) = 0$$
$$\Leftrightarrow x^3 + 4mx^2 - 16mx + y^3 + 3my^2 - 9my - 91 = 0 \quad (3).$$

Mặt khác:
$$(x + a)^3 = (b - y)^3 \Leftrightarrow x^3 + 3ax^2 + 3a^2x + y^3 - 3by^2 + 3b^2y + a^3 - b^3 = 0 \quad (4).$$

Đồng nhất các hệ số của phương trình $(3)$ và $(4)$ ta có:
$$\begin{cases}
a^3 - b^3 = -91 \\
3a = 4m,\; -3b = 3m \\
3a^2 = -16m,\; 3b^2 = -9m.
\end{cases} \quad \text{(I)}$$

Giải hệ (I) ta được: $a = -4,\; b = 3,\; m = -3$.

Từ quá trình phân tích và tìm các hệ số $a, b, m$ như trên ta có lời giải như đã trình bày.

Để có một cách nhìn rộng hơn về phương pháp hệ số bất định ta xét tiếp bài toán sau:

---

**Thí dụ 4.** *Giải hệ phương trình:*
$$\begin{cases}
x^4 - y^4 = 240 & (1) \\
x^3 - 2y^3 = 3(x^2 - 4y^2) - 4(x - 8y) & (2)
\end{cases}$$
*(Đề thi VMO năm 2010).*

**Phân tích.** Tương tự như bài trên ta có ý tưởng kết hợp hai phương trình trên thành phương trình dạng $(x + a)^4 = (y + b)^4$.

Nhân phương trình $(2)$ với $c$ rồi cộng theo vế với phương trình $(1)$ ta có:
$$x^4 - y^4 - 240 + c\left[x^3 - 2y^3 - 3(x^2 - 4y^2) + 4(x - 8y)\right] = 0$$
$$\Leftrightarrow x^4 + cx^3 - 3cx^2 + 4xc = y^4 + 2cy^3 - 12cy^2 + 32cy + 240 \quad (3).$$

Mặt khác:
$$(x + a)^4 = (y + b)^4 \Leftrightarrow x^4 + 4x^3a + 6x^2a^2 + 4xa^3 + a^4 = y^4 + 4y^3b + 6y^2b^2 + 4yb^3 + b^4 \quad (4).$$

Đồng nhất theo vế hai phương trình $(3)$ và $(4)$ ta có:
$$\begin{cases}
b^4 - a^4 = 240 \\
4a = c,\; 2a^2 = -c,\; a^3 = c \\
c = 2b,\; -2c = b^2,\; 8c = b^3.
\end{cases}$$

Suy ra: $c = -8,\; a = -2,\; b = -4$.

**Lời giải.** Nhân hai vế của phương trình $(2)$ với $-8$ rồi cộng theo vế với $(1)$ ta có:
$$(x - 2)^4 = (y - 4)^4 \Leftrightarrow \left[\begin{aligned}
x &= y - 2 \\
x &= 6 - y.
\end{aligned}\right.$$

- Với $x = y - 2$ thay vào $(1)$ ta có:
  $$8y^3 - 24y^2 + 32y + 224 = 0 \Leftrightarrow (y + 2)(8y^2 - 40y + 112) = 0 \Leftrightarrow y = -2 \Rightarrow x = -4.$$
- Với $x = 6 - y$ thay vào $(1)$ ta có:
  $$y^3 - 9y^2 + 36y - 44 = 0 \Leftrightarrow (y - 2)(y^2 - 7y + 22) = 0 \Leftrightarrow y = 2 \Rightarrow x = 4.$$

Vậy hệ phương trình có nghiệm:
$$\begin{cases} x = -4 \\ y = -2 \end{cases},\quad \begin{cases} x = 4 \\ y = 2. \end{cases}$$

---

Bây giờ ta xét hệ phương trình chứa hạng tử có dạng $x^m y^n$ đều có thể giải bằng phương pháp trên không.

**Thí dụ 5.** *Giải hệ phương trình:*
$$\begin{cases}
x^2 + 2xy + 2y^2 + 3x = 0 & (1) \\
xy + y^2 + 3y + 1 = 0 & (2)
\end{cases}$$

**Phân tích.** Cả hai phương trình đều có bậc hai và phương trình $(2)$ xuất hiện hạng tử chứa $xy$, nên sử dụng cách làm như thí dụ trên sẽ gặp khó khăn. Một cách giải thường dùng với loại này là đưa về dạng phương trình bậc hai của $(ax + by)$.

Nhân phương trình $(1)$ với $m$, phương trình $(2)$ với $n$ rồi cộng theo vế hai phương trình ta có:
$$m(x^2 + 2xy + 2y^2 + 3x) + n(xy + y^2 + 3y + 1) = 0$$
$$\Leftrightarrow mx^2 + (2m + n)xy + (2m + n)y^2 + 3(mx + ny) + n = 0.$$

Ta tìm các hệ số $m, n, k$ sao cho:
$$mx^2 + (2m + n)xy + (2m + n)y^2 = k(mx + ny)^2 \quad (3).$$

Đồng nhất hệ số hai vế của phương trình $(3)$ ta có:
$$\begin{cases}
m = km^2 \\
2m + n = kn^2 \\
2m + n = 2kmn
\end{cases} \Leftrightarrow \begin{cases}
n = 2m \\
km = 1 \\
kn = 2.
\end{cases}$$

Đến đây ta có thể chọn $m = 1 \Rightarrow n = 2$. Hệ phương trình được giải như sau.

**Lời giải.** Ta có:
$$\begin{cases}
x^2 + 2xy + 2y^2 + 3x = 0 \\
xy + y^2 + 3y + 1 = 0
\end{cases} \Leftrightarrow \begin{cases}
x^2 + 2xy + 2y^2 + 3x = 0 \\
2xy + 2y^2 + 6y + 2 = 0.
\end{cases}$$

Cộng theo vế của hai phương trình trên ta có:
$$x^2 + 4xy + 4y^2 + 3x + 6y + 2 = 0 \Leftrightarrow (x + 2y)^2 + 3(x + 2y) + 2 = 0 \Leftrightarrow \left[\begin{aligned}
x + 2y &= -1 \\
x + 2y &= -2
\end{aligned}\right. \Leftrightarrow \left[\begin{aligned}
x &= -2y - 1 \\
x &= -2y - 2.
\end{aligned}\right.$$

- Với $x = -2y - 1$ ta có hệ:
  $$\begin{cases}
  x = -2y - 1 \\
  xy + y^2 + 3y + 1 = 0
  \end{cases} \Leftrightarrow \begin{cases}
  x = -2y - 1 \\
  y^2 - 2y - 1 = 0
  \end{cases} \Leftrightarrow \left[\begin{aligned}
  y &= 1 + \sqrt{2},\; x = -3 - 2\sqrt{2} \\
  y &= 1 - \sqrt{2},\; x = -3 + 2\sqrt{2}.
  \end{aligned}\right.$$
- Với $x = -2y - 2$ ta có hệ:
  $$\begin{cases}
  x = -2y - 2 \\
  xy + y^2 + 3y + 1 = 0
  \end{cases} \Leftrightarrow \begin{cases}
  x = -2y - 2 \\
  y^2 - y - 1 = 0
  \end{cases} \Leftrightarrow \left[\begin{aligned}
  y &= \frac{1 + \sqrt{5}}{2},\; x = -3 - \sqrt{5} \\
  y &= \frac{1 - \sqrt{5}}{2},\; x = -3 + \sqrt{5}.
  \end{aligned}\right.$$

Vậy hệ phương trình đã cho có $4$ nghiệm $(x; y)$ là:
$$(-3 - 2\sqrt{2};\; 1 + \sqrt{2}),\; (-3 + 2\sqrt{2};\; 1 - \sqrt{2}),\; \left(-3 + \sqrt{5};\; \frac{1 - \sqrt{5}}{2}\right),\; \left(-3 - \sqrt{5};\; \frac{1 + \sqrt{5}}{2}\right).$$

---

**Thí dụ 6.** *Giải hệ phương trình:*
$$\begin{cases}
x^4 - 4x^2 + y^2 - 6y + 9 = 0 \\
x^2y + x^2 + 2y - 22 = 0.
\end{cases} \quad \text{(I)}$$

**Phân tích.** Do bậc của $x$ là bậc $4$, để làm bài toán đơn giản hơn và thuận tiện cho quá trình tìm các hệ số ta đặt $x^2 = t$ ($t \ge 0$), hệ phương trình (I) trở thành:
$$\begin{cases}
t^2 - 4t + y^2 - 6y + 9 = 0 \\
ty + t + 2y - 22 = 0.
\end{cases} \quad \text{(II)}$$

Đến đây ta thấy hệ phương trình này tương tự như thí dụ 5. Bằng cách làm tương tự như trên ta có cách giải vắn tắt như sau:

**HDG.** Ta có:
$$\begin{cases}
t^2 - 4t + y^2 - 6y + 9 = 0 \\
ty + t + 2y - 22 = 0
\end{cases} \Leftrightarrow \begin{cases}
t^2 - 4t + y^2 - 6y + 9 = 0 & (1) \\
2ty + 2t + 4y - 44 = 0 & (2).
\end{cases}$$

Cộng theo vế của $(1)$ và $(2)$ ta có:
$$t^2 + 2ty + y^2 - 2(t + y) - 35 = 0 \Leftrightarrow (t + y)^2 - 2(t + y) - 35 = 0 \Leftrightarrow \left[\begin{aligned}
t + y &= -5 \\
t + y &= 7.
\end{aligned}\right.$$

Kết hợp với phương trình $(1)$ hoặc $(2)$ ta có nghiệm của hệ (II) là:
$$\begin{cases} t = 4 \\ y = 3 \end{cases},\quad \begin{cases} t = 2 \\ y = 5. \end{cases}$$

Suy ra nghiệm $(x; y)$ của hệ phương trình trên là:
$$(2; 3),\; (-2; 3),\; (-\sqrt{2}; 5),\; (\sqrt{2}; 5).$$

---

Để kết thúc bài viết, mời bạn đọc luyện tập thêm một số bài tập tương tự.

### Bài tập tương tự

Giải các hệ phương trình sau:

1. $\begin{cases} x^2 + 2xy + 2y^2 + 3x = 0 \\ xy + y^2 + 3y + 1 = 0. \end{cases}$
2. $\begin{cases} 2x^2 + 4xy + 2y^2 + 3x + 3y - 2 = 0 \\ x^2 + y^2 + 4xy + 2y = 0. \end{cases}$
3. $\begin{cases} y^2 = (4x + 4)(4 - x) \\ y^2 - 5x^2 - 4xy + 16x - 8y + 16 = 0. \end{cases}$
4. $\begin{cases} x^4 - y^4 = 1215 \\ 2x^3 - 4y^3 = 9(x^2 - 4y^2) - 18(x - 8y). \end{cases}$
5. $\begin{cases} \sqrt{4x + y} + \sqrt{2x + y} = 2 \\ \sqrt{2x + y} + x + y = 1. \end{cases}$ *(Đề thi học sinh giỏi tỉnh Nam Định năm 2012).*
