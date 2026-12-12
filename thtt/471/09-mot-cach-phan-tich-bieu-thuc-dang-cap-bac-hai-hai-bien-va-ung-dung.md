---
layout: thtt_article
title: "Một cách phân tích biểu thức đẳng cấp bậc hai hai biến và ứng dụng"
slug: 09-mot-cach-phan-tich-bieu-thuc-dang-cap-bac-hai-hai-bien-va-ung-dung
section: "Diễn đàn dạy học Toán"
author: "Nguyễn Tiên Tiến (GV THPT Gia Viễn B, Ninh Bình)"
issue: 471
month: "09"
year: 2016
magazine_pages: "27–30"
pages: [29, 30, 31, 32]
lang: vi
permalink: /thtt/471/09-mot-cach-phan-tich-bieu-thuc-dang-cap-bac-hai-hai-bien-va-ung-dung/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/471/photos/header-ddht.webp' | relative_url }}" alt="Chuyên mục Diễn đàn dạy học Toán">
</figure>

Bài viết này xin giới thiệu về ứng dụng của một cách phân tích biểu thức đẳng cấp bậc hai hai biến $P(x, y) = ax^2 + bxy + cy^2$, với $a, b, c$ là các số thực sao cho $a + b + c > 0$. Biểu thức $P(x, y)$ hoàn toàn phân tích được thành tổng bình phương hoặc hiệu bình phương của hai biểu thức, cụ thể là

$$ax^2 + bxy + cy^2 = (mx + ny)^2 + p(x - y)^2$$

trong đó:

$$m = \frac{2a + b}{2\sqrt{a + b + c}}, \quad n = \frac{2c + b}{2\sqrt{a + b + c}}, \quad p = -\frac{b^2 - 4ac}{4(a + b + c)}.$$

Đặc biệt:

$$ax^2 + bxy + ay^2 = \frac{2a + b}{4}(x + y)^2 + \frac{2a - b}{4}(x - y)^2.$$

Khi đó:

- Nếu $b^2 - 4ac \le 0 \Rightarrow ax^2 + bxy + cy^2 \ge (mx + ny)^2$.
- Nếu $b^2 - 4ac \ge 0 \Rightarrow ax^2 + bxy + cy^2 \le (mx + ny)^2$.

Sau đây là một số thí dụ minh họa cho việc vận dụng cách phân tích này trong giải toán.

---

### Thí dụ 1
Tìm các cặp số $(x; y)$ thỏa mãn

$$\sqrt{22x^2 + 26xy + y^2} + 3\sqrt{6xy + 3y^2} = x^2 + y^2 + 32.$$

**Lời giải.** ĐK: $22x^2 + 26xy + y^2 \ge 0$ và $6xy + 3y^2 \ge 0$.

Ta có $22x^2 + 26xy + y^2 = (5x + 2y)^2 - 3(x - y)^2$, $6xy + 3y^2 = (x + 2y)^2 - (x - y)^2$.

Do đó

$$\sqrt{22x^2 + 26xy + y^2} + 3\sqrt{6xy + 3y^2} \le |5x + 2y| + 3|x + 2y| \le 8(|x| + |y|).$$

Dấu bằng xảy ra khi $x = y$. Từ phương trình đã cho ta suy ra

$$x^2 + y^2 + 32 \le 8(|x| + |y|) \Leftrightarrow (|x| - 4)^2 + (|y| - 4)^2 \le 0 \Leftrightarrow |x| = |y| = 4.$$

Vì vậy

$$\sqrt{22x^2 + 26xy + y^2} + 3\sqrt{6xy + 3y^2} = x^2 + y^2 + 32 \Leftrightarrow \begin{cases} x = 4 \\ y = 4 \end{cases} \text{ (thỏa mãn ĐK) hoặc } \begin{cases} x = -4 \\ y = -4 \end{cases} \text{ (thỏa mãn ĐK)}$$

(các giá trị $(x = 4, y = -4)$, $(x = -4, y = 4)$ không thỏa mãn ĐK). Vậy các cặp số cần tìm là $(x; y) = (4; 4)$ và $(x; y) = (-4; -4)$. $\square$

---

### Thí dụ 2 *(Trích đề thi thử THPT Quốc gia năm 2015, Sở GD&amp;ĐT Bạc Liêu)*
Giải hệ phương trình

$$\begin{cases} \sqrt{10x^2 + 4xy + 2y^2} + \sqrt{2x^2 + 4xy + 10y^2} = 4(x + y) \\ (\sqrt{x + 1} - 2\sqrt{4 - y})\sqrt{2xy + 18} = 5(x - 3). \end{cases}$$

**Lời giải.** ĐK: $x \ge -1; y \le 4; xy \ge -9$.

Ta có $10x^2 + 4xy + 2y^2 = (3x + y)^2 + (x - y)^2$. Suy ra $\sqrt{10x^2 + 4xy + 2y^2} \ge \sqrt{(3x + y)^2} = |3x + y|$.

Tương tự, ta có $\sqrt{2x^2 + 4xy + 10y^2} \ge |x + 3y|$. Dấu bằng xảy ra khi $x = y$. Do đó

$$\sqrt{10x^2 + 4xy + 2y^2} + \sqrt{2x^2 + 4xy + 10y^2} \ge |3x + y| + |x + 3y| \ge 4|x + y| \ge 4(x + y).$$

Vì vậy $\sqrt{10x^2 + 4xy + 2y^2} + \sqrt{2x^2 + 4xy + 10y^2} = 4(x + y) \Leftrightarrow x = y \ge 0$.

Thay $y = x \ge 0$ vào phương trình còn lại của hệ ta được:

$$(\sqrt{x + 1} - 2\sqrt{4 - x})\sqrt{2x^2 + 18} = 5(x - 3)$$

$$\Leftrightarrow \frac{5(x - 3)}{\sqrt{x + 1} + 2\sqrt{4 - x}}\cdot \sqrt{2x^2 + 18} = 5(x - 3)$$

$$\Leftrightarrow x = 3 \text{ (thỏa mãn ĐK) hoặc } \sqrt{x + 1} + 2\sqrt{4 - x} = \sqrt{2x^2 + 18}.$$

Lại có

$$\sqrt{x + 1} + 2\sqrt{4 - x} = \sqrt{2x^2 + 18} \Leftrightarrow 4\sqrt{(x + 1)(4 - x)} = 2x^2 + 3x + 1$$

$$\Leftrightarrow 16(x + 1)(4 - x) = (x + 1)^2(2x + 1)^2 \Leftrightarrow 4x^3 + 8x^2 + 21x - 63 = 0 \quad (\text{do } 0 \le x \le 4)$$

$$\Leftrightarrow (2x - 3)(2x^2 + 7x + 21) = 0 \Leftrightarrow x = \frac{3}{2} \text{ (thỏa mãn ĐK)}.$$

Vậy hệ phương trình đã cho có nghiệm là $(x; y) = (3; 3)$ và $(x; y) = \left(\dfrac{3}{2}; \dfrac{3}{2}\right)$. $\square$

*Chú ý.* Từ phương trình thứ nhất trong hệ chúng ta cũng có thể chỉ ra $x = y \ge 0$ bằng cách áp dụng bất đẳng thức Bunyakovsky:

$$\sqrt{2\left[(2x)^2 + (x + y)^2\right]} + \sqrt{2\left[(x + y)^2 + (2y)^2\right]} \ge |3x + y| + |x + 3y| \ge 4|x + y| \ge 4(x + y).$$

---

### Thí dụ 3 *(Trích đề thi thử THPT Quốc gia năm 2015, mathlinks.vn)*
Giải hệ phương trình

$$\begin{cases} \sqrt{2x^2 + 3xy + 4y^2} + \sqrt{2y^2 + 3xy + 4x^2} = 3(x + y) \\ x^3 - x^2 + 9x + 1 = (y + 2)\sqrt{y + 3} + (y + 3)\sqrt{3 - 2y}. \end{cases}$$

**Lời giải.** ĐK: $-3 \le y \le \dfrac{3}{2}$. Ta có

$$2x^2 + 3xy + 4y^2 = \frac{1}{36}(7x + 11y)^2 + \frac{23}{36}(x - y)^2, \qquad 2y^2 + 3xy + 4x^2 = \frac{1}{36}(11x + 7y)^2 + \frac{23}{36}(x - y)^2.$$

Do đó

$$\sqrt{2x^2 + 3xy + 4y^2} + \sqrt{2y^2 + 3xy + 4x^2} \ge \frac{1}{6}(|7x + 11y| + |11x + 7y|) \ge 3|x + y|.$$

Suy ra $\sqrt{2x^2 + 3xy + 4y^2} + \sqrt{2y^2 + 3xy + 4x^2} = 3(x + y) \Leftrightarrow x = y \ge 0$.

Thế $y = x \ge 0$ vào phương trình còn lại của hệ ta được:

$$x^3 - x^2 + 9x + 1 = (x + 2)\sqrt{x + 3} + (x + 3)\sqrt{3 - 2x}$$

$$\Leftrightarrow (x + 2)(\sqrt{x + 3} - 2) + (x + 3)(\sqrt{3 - 2x} - 1) = x^3 - x^2 + 6x - 6$$

$$\Leftrightarrow \frac{(x + 2)(x - 1)}{\sqrt{x + 3} + 2} - \frac{2(x + 3)(x - 1)}{\sqrt{3 - 2x} + 1} = (x - 1)(x^2 + 6)$$

$$\Leftrightarrow x = 1 \text{ (thỏa mãn ĐK) hoặc } \frac{x + 2}{\sqrt{x + 3} + 2} - \frac{2(x + 3)}{\sqrt{3 - 2x} + 1} = x^2 + 6 \quad (*).$$

Với điều kiện $x \ge 0$ thì $\dfrac{x + 2}{\sqrt{x + 3} + 2} - \dfrac{2(x + 3)}{\sqrt{3 - 2x} + 1} < x + 2 < x^2 + 6$ nên $(*)$ vô nghiệm.

Vậy hệ đã cho có nghiệm duy nhất $(x; y) = (1; 1)$. $\square$

---

### Thí dụ 4 *(Trích đề thi HSG lớp 9 tỉnh Ninh Bình năm học 2014 – 2015)*
Cho ba số thực không âm $x, y, z$ thỏa mãn $x + y + z = 3$. Tìm giá trị nhỏ nhất của biểu thức:

$$A = \sqrt{2x^2 + 3xy + 2y^2} + \sqrt{2y^2 + 3yz + 2z^2} + \sqrt{2z^2 + 3zx + 2x^2}.$$

**Lời giải.** Ta có $2x^2 + 3xy + 2y^2 = \dfrac{7}{4}(x + y)^2 + \dfrac{1}{4}(x - y)^2 \ge \dfrac{7}{4}(x + y)^2$ nên $\sqrt{2x^2 + 3xy + 2y^2} \ge \dfrac{\sqrt{7}}{2}(x + y)$.

Tương tự: $\sqrt{2y^2 + 3yz + 2z^2} \ge \dfrac{\sqrt{7}}{2}(y + z)$, $\sqrt{2z^2 + 3zx + 2x^2} \ge \dfrac{\sqrt{7}}{2}(z + x)$.

Cộng vế theo vế các bất đẳng thức trên, ta được $A \ge \sqrt{7}(x + y + z) = 3\sqrt{7}$.

Dấu bằng xảy ra khi $x = y = z = 1$. Vậy $A$ đạt giá trị nhỏ nhất bằng $3\sqrt{7}$ khi $x = y = z = 1$. $\square$

---

### Thí dụ 5
Cho các số thực dương $a, b, c$ thỏa mãn điều kiện $ab + bc + ca = 3$. Tìm giá trị nhỏ nhất của biểu thức:

$$F = \frac{7a^2 + 6ab + 5b^2}{\sqrt{3a^2 + 10ab + 5b^2}} + \frac{7b^2 + 6bc + 5c^2}{\sqrt{3b^2 + 10bc + 5c^2}} + \frac{7c^2 + 6ca + 5a^2}{\sqrt{3c^2 + 10ca + 5a^2}}.$$

**Lời giải.**

*Cách 1.* Với các số thực dương $x, y$ ta có $(x - y)^2 \ge 0$ nên suy ra $\dfrac{x^2}{y} \ge 2x - y$. Do đó

$$\frac{(7a^2 + 6ab + 5b^2)^2}{3a^2 + 10ab + 5b^2} \ge 2(7a^2 + 6ab + 5b^2) - (3a^2 + 10ab + 5b^2) = 11a^2 + 2ab + 5b^2.$$

Suy ra

$$\frac{7a^2 + 6ab + 5b^2}{\sqrt{3a^2 + 10ab + 5b^2}} = \sqrt{\frac{(7a^2 + 6ab + 5b^2)^2}{3a^2 + 10ab + 5b^2}} \ge \sqrt{11a^2 + 2ab + 5b^2}.$$

Ta lại có $11a^2 + 2ab + 5b^2 = 2(2a + b)^2 + 3(a - b)^2 \ge 2(2a + b)^2$. Suy ra $\sqrt{11a^2 + 2ab + 5b^2} \ge \sqrt{2}(2a + b)$.

Do đó $\dfrac{7a^2 + 6ab + 5b^2}{\sqrt{3a^2 + 10ab + 5b^2}} \ge \sqrt{2}(2a + b)$. Chứng minh tương tự, ta có:

$$\frac{7b^2 + 6bc + 5c^2}{\sqrt{3b^2 + 10bc + 5c^2}} \ge \sqrt{2}(2b + c), \qquad \frac{7c^2 + 6ca + 5a^2}{\sqrt{3c^2 + 10ca + 5a^2}} \ge \sqrt{2}(2c + a).$$

Vì vậy $F \ge 3\sqrt{2}(a + b + c)$. Mặt khác $(a + b + c)^2 \ge 3(ab + bc + ca)$ nên từ giả thiết, ta có $a + b + c \ge 3$. Suy ra $F \ge 9\sqrt{2}$. Dấu bằng xảy ra khi $a = b = c = 1$. Vậy $\min F = 9\sqrt{2}$ khi $a = b = c = 1$.

*Cách 2.* Ta có:

$$7a^2 + 6ab + 5b^2 = \frac{2}{9}(5a + 4b)^2 + \frac{13}{9}(a - b)^2 \ge \frac{2}{9}(5a + 4b)^2,$$

$$3a^2 + 10ab + 5b^2 = \frac{2}{9}(4a + 5b)^2 - \frac{5}{9}(a - b)^2 \le \frac{2}{9}(4a + 5b)^2 \Rightarrow \sqrt{3a^2 + 10ab + 5b^2} \le \frac{\sqrt{2}}{3}(4a + 5b).$$

Do đó $\dfrac{7a^2 + 6ab + 5b^2}{\sqrt{3a^2 + 10ab + 5b^2}} \ge \dfrac{\sqrt{2}}{3}\cdot \dfrac{(5a + 4b)^2}{4a + 5b}$. Tương tự, suy ra

$$F \ge \frac{\sqrt{2}}{3}\left(\frac{(5a + 4b)^2}{4a + 5b} + \frac{(5b + 4c)^2}{4b + 5c} + \frac{(5c + 4a)^2}{4c + 5a}\right).$$

Theo bất đẳng thức Cauchy, ta có $\dfrac{(5a + 4b)^2}{4a + 5b} + (4a + 5b) \ge 2(5a + 4b)$, suy ra $\dfrac{(5a + 4b)^2}{4a + 5b} \ge 6a + 3b$. Tương tự ta có được:

$$F \ge \frac{\sqrt{2}}{3}(9a + 9b + 9c) = 3\sqrt{2}(a + b + c) \ge 9\sqrt{2}.$$

Dấu bằng xảy ra khi $a = b = c = 1$. Vậy $\min F = 9\sqrt{2}$ khi $a = b = c = 1$. $\square$

---

*Trên đây là một số ví dụ minh họa cho việc sử dụng cách phân tích biểu thức đẳng cấp bậc hai hai biến thành dạng tổng bình phương hoặc hiệu bình phương. Hy vọng rằng bài viết sẽ giúp các em học sinh có thêm tư liệu để ôn thi. Cuối cùng là một số bài tập tự luyện.*

## Bài tập

1. Tìm các cặp số thực $(x; y)$ thỏa mãn điều kiện:

$$\sqrt{19x^2 + 2xy + 4y^2} + \sqrt{4x^2 + 2xy + 19y^2} + 32 = 2\sqrt{xy} + 16(\sqrt{x} + \sqrt{y}).$$

2. *(Bài đăng trên TH&amp;TT tháng 9 năm 2012)* Giải hệ phương trình

$$\begin{cases} \sqrt{5x^2 + 2xy + 2y^2} + \sqrt{2x^2 + 2xy + 5y^2} = 3(x + y) \\ \sqrt{2x + y + 1} + 2\sqrt[3]{7x + 12y + 8} = 2xy + y + 5. \end{cases}$$

3. *(Trích đề thi thử ĐH năm 2014, nguoithay.vn)* Giải hệ phương trình

$$\begin{cases} \sqrt{7x^2 + 6xy + 3y^2} + \sqrt{3x^2 + 6xy + 7y^2} = 4(x + y) \\ \sqrt{x + 2y + 3} + \sqrt[3]{x - 4y + 5} = 2. \end{cases}$$

4. Giải hệ phương trình

$$\begin{cases} \sqrt{11x^2 + 8xy + 6y^2} + \sqrt{7x^2 + 10xy + 19y^2} = \sqrt{21x^2 + 68xy + 32y^2} \\ x\sqrt{x + 3y - 3} + (2x + y + 3)\sqrt{5x + y - 2} = x^2 + y^2 + 6x + 8y - 3. \end{cases}$$

5. Cho $x, y, z$ là các số thực không âm. Chứng minh rằng:

$$\sqrt{x^2 + xy + y^2} + \sqrt{y^2 + yz + z^2} + \sqrt{z^2 + zx + x^2} \ge 3\sqrt{xy + yz + zx}.$$

6. Cho $a, b, c$ là các số thực dương thỏa mãn $a^3 + b^3 + c^3 = 3$. Tìm giá trị lớn nhất của biểu thức:

$$M = \sqrt{2a^2 + 12ab + 2b^2} + \sqrt{4b^2 + 10bc + 4c^2} + \sqrt{3c^2 + 12ca + 3a^2}.$$

7. *(Trích đề thi tuyển sinh vào 10 chuyên Toán – Hải Phòng, năm học 2015 – 2016)* Cho $x, y, z$ là ba số thực dương. Chứng minh rằng:

$$\frac{x^2}{\sqrt{8x^2 + 3y^2 + 14xy}} + \frac{y^2}{\sqrt{8y^2 + 3z^2 + 14yz}} + \frac{z^2}{\sqrt{8z^2 + 3x^2 + 14zx}} \ge \frac{x + y + z}{5}.$$

8. *(Bài đăng trên TH&amp;TT tháng 10 năm 2012)* Cho ba số thực dương $a, b, c$ thỏa mãn điều kiện $15\left(\dfrac{1}{a^2} + \dfrac{1}{b^2} + \dfrac{1}{c^2}\right) = 10\left(\dfrac{1}{ab} + \dfrac{1}{bc} + \dfrac{1}{ca}\right) + 2012$. Tìm giá trị lớn nhất của biểu thức:

$$P = \frac{1}{\sqrt{5a^2 + 2ab + 2b^2}} + \frac{1}{\sqrt{5b^2 + 2bc + 2c^2}} + \frac{1}{\sqrt{5c^2 + 2ca + 2a^2}}.$$

9. Cho $a, b, c$ là độ dài ba cạnh của một tam giác có chu vi bằng $6$. Tìm giá trị nhỏ nhất của biểu thức:

$$S = \frac{a^3}{\sqrt{2b^2 + 7bc + 3c^2}} + \frac{b^3}{\sqrt{2c^2 + 7ca + 3a^2}} + \frac{c^3}{\sqrt{2a^2 + 7ab + 3b^2}}.$$
