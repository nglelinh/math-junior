---
layout: thtt_article
title: "Một hướng chứng minh bất đẳng thức có điều kiện"
slug: "01-mot-huong-chung-minh-bat-dang-thuc-co-dieu-kien"
section: "Dành cho Trung học cơ sở"
author: "Hoàng Hải Dương (GV THCS Chu Mạnh Trinh, Văn Giang, Hưng Yên)"
issue: 370
month: "04"
year: 2008
magazine_pages: "1–2"
pages: "1–2"
lang: vi
permalink: /thtt/370/01-mot-huong-chung-minh-bat-dang-thuc-co-dieu-kien/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/370/photos/banner-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho Trung học cơ sở">
</figure>

Trong các đề thi chọn học sinh giỏi và các đề thi vào lớp 10 THPT chuyên, ta thường thấy xuất hiện các bài toán chứng minh bất đẳng thức có điều kiện. Đây là một dạng toán khó bởi lẽ nó còn rất "mới mẻ" với học sinh THCS và thường không có phương pháp chung để giải các bài toán dạng này.

Tuy nhiên, trong nhiều bài toán chứng minh bất đẳng thức có điều kiện, chúng ta có thể dựa vào điều kiện của biến để đặt ẩn phụ, đưa bài toán về dạng đơn giản hơn có thể đánh giá được trực tiếp mà không cần sử dụng các kiến thức cao. Dưới đây là một số thí dụ.

### Thí dụ 1

*Cho $x + y = 2$. Chứng minh rằng*

$$x^5 + y^5 \ge 2.$$

*Nhận xét.* Dự đoán đẳng thức xảy ra khi $x = y = 1$, dẫn đến cách đặt $x = 1 + a$, $y = 1 - a$, $a \in \mathbb{R}$ giúp cho lời giải bài toán đơn giản hơn.

**Lời giải.** Đặt $x = 1 + a$ với $a \in \mathbb{R}$. Từ giả thiết suy ra $y = 1 - a$.

Ta có:

$$x^5 + y^5 = (1 + a)^5 + (1 - a)^5 = 2 + 20a^2 + 10a^4 \ge 2.$$

Đẳng thức xảy ra khi và chỉ khi $a = 0$, hay $x = y = 1$. $\square$

### Thí dụ 2

*Cho $x + y + z = 3$. Chứng minh bất đẳng thức sau*

$$x^2 + y^2 + z^2 + xy + yz + zx \ge 6.$$

**Lời giải.** Dự đoán đẳng thức xảy ra khi $x = y = z = 1$.

Đặt $x = 1 + a$; $y = 1 + b$ ($a, b \in \mathbb{R}$). Từ giả thiết suy ra $z = 1 - a - b$.

Ta có:

$$x^2 + y^2 + z^2 + xy + yz + zx = (1 + a)^2 + (1 + b)^2 + (1 - a - b)^2 + (1 + a)(1 + b) + (1 + b)(1 - a - b) + (1 - a - b)(1 + a)$$

$$= \left(a + \frac{b}{2}\right)^2 + \frac{3b^2}{4} + 6 \ge 6.$$

Đẳng thức xảy ra khi và chỉ khi

$$\begin{cases} b = 0 \\ a + \dfrac{b}{2} = 0 \end{cases} \Leftrightarrow \begin{cases} a = 0 \\ b = 0 \end{cases} \Leftrightarrow x = y = z = 1. \quad \square$$

### Thí dụ 3

*Cho $a + b = c + d$. Chứng minh bất đẳng thức $c^2 + d^2 + cd \ge 3ab$.*

**Lời giải.** Dự đoán đẳng thức xảy ra khi $a = b = c = d$.

Đặt $c = a + x$, với $x \in \mathbb{R}$. Từ giả thiết suy ra $d = b - x$. Ta có:

$$c^2 + d^2 + cd = (a + x)^2 + (b - x)^2 + (a + x)(b - x) = \left(a - b + \frac{x}{2}\right)^2 + \frac{3x^2}{4} + 3ab \ge 3ab.$$

Đẳng thức xảy ra khi và chỉ khi

$$\begin{cases} x = 0 \\ a - b + \dfrac{x}{2} = 0 \end{cases} \Leftrightarrow \begin{cases} a = b \\ x = 0 \end{cases} \Leftrightarrow a = b = c = d. \quad \square$$

### Thí dụ 4

*Cho $x \le 4$. Tìm giá trị nhỏ nhất của biểu thức $A = x^2(2 - x)$.*

**Lời giải.** Dự đoán giá trị nhỏ nhất đạt được khi $x = 4$.

Đặt $x = 4 - t$, từ giả thiết suy ra $t \ge 0$. Ta có:

$$A = (4 - t)^2(2 - 4 + t) = t^3 - 10t^2 + 32t - 32 = t(t - 5)^2 + 7t - 32 \ge -32.$$

Đẳng thức xảy ra khi và chỉ khi $t = 0$ hay $x = 4$. Vậy $A$ đạt giá trị nhỏ nhất bằng $-32$ khi $x = 4$. $\square$

### Thí dụ 5

*Cho $x + y = 3$, $x \le 1$. Chứng minh rằng $y^3 - x^3 - 6y^2 - x^2 + 9y \ge 0$.*

**Lời giải.** Đặt $x = 1 - a$, $a \ge 0$. Từ giả thiết suy ra $y = 2 + a$. Lúc này bất đẳng thức cần chứng minh tương đương với:

$$(2 + a)^3 - (1 - a)^3 - 6(2 + a)^2 - (1 - a)^2 + 9(2 + a) \ge 0 \Leftrightarrow a^3 - 2a^2 + a \ge 0 \Leftrightarrow a(a - 1)^2 \ge 0 \quad (\text{đúng vì } a \ge 0).$$

Đẳng thức xảy ra khi và chỉ khi $a = 0$ hoặc $a = 1$, tức là khi $x = 1, y = 2$ hoặc $x = 0, y = 3$. $\square$

### Thí dụ 6

*Cho $x \le 1$; $x + y \ge 3$. Tìm giá trị nhỏ nhất của biểu thức $B = 3x^2 + y^2 + 3xy$.*

**Lời giải.** Đặt $x = 1 - a$ và $x + y = 3 + b$, từ giả thiết suy ra $a, b \ge 0$. Ta có $y = 2 + a + b$. Từ đó:

$$B = 3x^2 + y^2 + 3xy = 3(1 - a)^2 + (2 + a + b)^2 + 3(1 - a)(2 + a + b)$$

$$= a^2 + b^2 - 5a + 7b - ab + 13 = \left(a - \frac{b}{2} - \frac{5}{2}\right)^2 + \frac{3}{4}b^2 + \frac{9}{2}b + \frac{27}{4} \ge \frac{27}{4}.$$

Đẳng thức xảy ra khi và chỉ khi $\begin{cases} a = \dfrac{5}{2} \\ b = 0 \end{cases}$, tức là $x = -\dfrac{3}{2}$ và $y = \dfrac{9}{2}$.

Vậy $B$ đạt giá trị nhỏ nhất bằng $\dfrac{27}{4}$ khi $x = -\dfrac{3}{2}$ và $y = \dfrac{9}{2}$. $\square$ *(Bản in gốc ghi nhầm $\frac{27}{2}$ ở dòng kết luận.)*

### Thí dụ 7

*Cho $a + b \ge 2$. Chứng minh bất đẳng thức sau*

$$a^3 + b^3 \le a^4 + b^4.$$

**Lời giải.** Dự đoán đẳng thức xảy ra khi $a = b = 1$.

Đặt $a = 1 + x$; $b = 1 + y$, từ giả thiết suy ra $x + y \ge 0$. Ta có bất đẳng thức cần chứng minh tương đương với:

$$(1 + x)^3 + (1 + y)^3 \le (1 + x)^4 + (1 + y)^4 \Leftrightarrow 0 \le x(1 + x)^3 + y(1 + y)^3$$

$$\Leftrightarrow x + y + 3(x + y)(x^2 - xy + y^2) + 3(x^2 + y^2) + (x^4 + y^4) \ge 0 \quad (\text{đúng vì } x + y \ge 0).$$

Đẳng thức xảy ra khi và chỉ khi $x = y = 0$ hay $a = b = 1$. $\square$

### Thí dụ 8

*Cho $ab \ge 1$. Chứng minh rằng*

$$a^2 + b^2 \ge a + b.$$

**Lời giải.** Dự đoán đẳng thức xảy ra khi $a = b = 1$.

Đặt $a = 1 + x$, $b = 1 + y$. Ta có:

$$ab \ge 1 \Leftrightarrow (1 + x)(1 + y) \ge 1 \Leftrightarrow x + y + xy \ge 0.$$

Ta có:

$$a^2 + b^2 \ge a + b \Leftrightarrow (1 + x)^2 + (1 + y)^2 \ge 2 + x + y \Leftrightarrow x^2 + y^2 + x + y \ge 0.$$

Lại có $x^2 + y^2 \ge 2xy$ với mọi $x, y$ nên:

$$x^2 + y^2 + x + y \ge \frac{1}{2}(x^2 + y^2) + xy + x + y \ge 0 \quad (\text{đúng vì } x + y + xy \ge 0).$$

Đẳng thức xảy ra khi và chỉ khi $x = y = 0$ hay $a = b = 1$. $\square$

### Bài tập

1. Cho $a + b + c \ge 3$. Chứng minh rằng $a^4 + b^4 + c^4 \ge a^3 + b^3 + c^3$.
2. Cho $x, y > 0$ thoả mãn $x + y = 1$. Chứng minh rằng $\dfrac{2}{xy} + \dfrac{3}{x^2 + y^2} \ge 14$.
3. Cho $a + b + c + d = 1$. Chứng minh rằng $(a + c)(b + d) + 2ac + 2bd \le \dfrac{1}{2}$.
4. Cho $a + b > 8$ và $b \ge 3$. Chứng minh rằng $27a^2 + 10b^3 > 945$.

## Nhắn tin

Tạp chí THTT vừa ra mắt cuốn *Tuyển chọn theo chuyên đề Toán học và Tuổi trẻ – Quyển 3*, trong đó thông tin về một số tác giả đã cũ: Nguyễn Phú Chiến (Hà Nội), Nguyễn Minh Thông (Vĩnh Phúc), Phan Nam Hùng (Quảng Ngãi), Nguyễn Ngọc Hương (Tiền Giang), Huỳnh Văn Trọng (Bình Định), Trần Văn Minh, Nguyễn Ngọc Bình Phương (TP. Hồ Chí Minh). Các tác giả hãy gửi địa chỉ mới để Tòa soạn gửi sách biếu. Xin cảm ơn. *(THTT)*
