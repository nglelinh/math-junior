---
layout: thtt_article
title: "Rèn luyện kĩ năng giải một số dạng toán thường gặp có vận dụng phương pháp hàm số"
slug: 04-ren-luyen-ki-nang-giai-mot-so-dang-toan-thuong-gap-co-van-dung-phuong-phap-ham-so
section: "Phương pháp giải toán"
author: "Phạm Trọng Thư (GV Trung tâm Gia sư toantuhoc.vn, Đồng Tháp)"
issue: 507
month: "09"
year: 2019
magazine_pages: "13–17"
pages: [17, 18, 19, 20, 21]
lang: vi
permalink: /thtt/507/04-ren-luyen-ki-nang-giai-mot-so-dang-toan-thuong-gap-co-van-dung-phuong-phap-ham-so/
---

<figure class="thtt-fig">
<img src="{{ '/public/thtt/507/photos/header-phuong-phap-giai-toan.webp' | relative_url }}" alt="Mục Phương pháp giải toán">
</figure>

Trong những năm gần đây, đề thi chọn học sinh giỏi toán THPT cũng như đề thi tuyển sinh ĐH, CĐ thường có câu khó nằm trong những dạng có liên quan đến kĩ năng giải toán có vận dụng phương pháp hàm số; chẳng hạn như: Giải phương trình (PT), bất phương trình (BPT), hệ phương trình (HPT), chứng minh bất đẳng thức (BĐT), tìm giá trị lớn nhất (GTLN) và giá trị nhỏ nhất (GTNN) của biểu thức $(*)$. Không ít bạn học sinh còn nhiều lúng túng khi giải các bài toán $(*)$ bằng phương pháp hàm số. Nhằm giúp các bạn học sinh làm tốt phần này, bài viết xin giới thiệu một số thí dụ minh họa các dạng toán trên.

## A. Kiến thức cần nhớ

Để giải quyết tốt một bài toán thì ngoài việc các bạn biết được phương pháp giải cho bài toán là cốt lõi, bên cạnh đó các bạn cũng cần kĩ năng giải toán thật tốt.

Trong phương pháp hàm số điều quan trọng là dựa vào tính đơn điệu của hàm số để thiết lập mối quan hệ giữa các ẩn. Mệnh đề và tính chất thường hay sử dụng nhất trong phương pháp này là:

- Cho hàm số $y = f(x)$ xác định trên tập $D$ (với $D$ là một khoảng hoặc một đoạn hoặc nửa khoảng). Hàm số đó được gọi là:
  - đồng biến (tăng) trên $D$ nếu với mọi $u, v \in D$, $u < v \Rightarrow f(u) < f(v)$.
  - nghịch biến (giảm) trên $D$ nếu với mọi $u, v \in D$, $u < v \Rightarrow f(u) > f(v)$.
  Hàm số đồng biến hay nghịch biến trên $D$ được gọi chung là đơn điệu trên $D$.
- Cho hàm số $y = f(x)$ đơn điệu trên tập $D \subset \mathbb{R}$. Khi đó $f(u) = f(v) \Leftrightarrow u = v$ (với bất kì $u, v \in D$).
- Cho hàm số $y = f(x)$ xác định trên tập $D \subset \mathbb{R}$ và đơn điệu trên tập $D$. Giả sử tồn tại $x_0 \in D$ sao cho $f(x_0) = m$ thì PT $f(x) = m$ có nghiệm duy nhất $x = x_0$.
- Cho $y = f(x)$ và $y = g(x)$ là hai hàm số xác định trên tập $D \subset \mathbb{R}$ và biến thiên ngược nhau trên đó. Giả sử tồn tại $x_0 \in D$ sao cho $f(x_0) = g(x_0)$ thì PT $f(x) = g(x)$ có nghiệm duy nhất $x = x_0$.

## B. Một số thí dụ minh họa

### Dạng 1. Giải phương trình, bất phương trình và hệ phương trình

**Thí dụ 1.** *Giải phương trình $\dfrac{2\sqrt{2x + 1} - 3}{\sqrt[3]{3x + 1} - 2} = \dfrac{1}{x + 1}$.*

**Lời giải.** ĐK: $x \ge -\dfrac{1}{2}$ và $x \neq \dfrac{7}{3}$ $(*)$.

Ta biến đổi PT đã cho về dạng:

$$(x + 1)\left(2\sqrt{2x + 1} - 3\right) = \sqrt[3]{3x + 1} - 2 \Leftrightarrow (2x + 1)\sqrt{2x + 1} + \sqrt{2x + 1} = 3x + 1 + \sqrt[3]{3x + 1} \qquad (**).$$

Xét hàm số $f(t) = t^3 + t$ trên tập $\mathbb{R}$. Ta có $f'(t) = 3t^2 + 1 > 0$ với mọi $t \in \mathbb{R}$, nên hàm số $f(t)$ đồng biến trên $\mathbb{R}$. Khi đó $(**)$ được viết dưới dạng:

$$f(\sqrt{2x + 1}) = f(\sqrt[3]{3x + 1}) \Leftrightarrow \sqrt{2x + 1} = \sqrt[3]{3x + 1} \Leftrightarrow \begin{cases} x \ge -\dfrac{1}{3} \\ (2x + 1)^3 = (3x + 1)^2 \end{cases} \Leftrightarrow \begin{cases} x \ge -\dfrac{1}{3} \\ x^2(8x + 3) = 0 \end{cases} \Leftrightarrow x = 0.$$

Đối chiếu với ĐK $(*)$ ta được nghiệm của PT đã cho là $x = 0$.

**Thí dụ 2.** *Giải phương trình $\dfrac{1}{2}\log_2(x + 2) + 2(x + 1) = \log_2\dfrac{2x + 1}{x} + 3\sqrt{x + 2} + \dfrac{5x + 2}{x^2}$.*

**Lời giải.** Điều kiện để PT đã cho có nghĩa là

$$\begin{cases} x + 2 > 0,\; x \neq 0 \\ \dfrac{2x + 1}{x} > 0 \end{cases} \Leftrightarrow \left[\begin{array}{l} -2 < x < -\dfrac{1}{2} \\ x > 0 \end{array}\right. \qquad (*).$$

Ta biến đổi PT đã cho về dạng:

$$\log_2\sqrt{x + 2} + 2(x + 1) = \log_2\left(2 + \frac{1}{x}\right) + 3\sqrt{x + 2} + \frac{5}{x} + \frac{2}{x^2}$$

$$\Leftrightarrow \log_2\sqrt{x + 2} + 2(x + 2) - 3\sqrt{x + 2} = \log_2\left(2 + \frac{1}{x}\right) + 2\left(2 + \frac{1}{x}\right)^2 - 3\left(2 + \frac{1}{x}\right) \qquad (**).$$

Xét hàm số $f(t) = \log_2 t + 2t^2 - 3t$ trên $(0; +\infty)$. Ta có:

$$f'(t) = \frac{1}{t\ln 2} + 4t - 3 \ge 2\sqrt{\frac{1}{t\ln 2} \cdot 4t} - 3 = \frac{4}{\sqrt{\ln 2}} - 3 > 0, \quad \forall t > 0,$$

nên hàm số $f(t)$ đồng biến trên $(0; +\infty)$. Khi đó $(**)$ được viết dưới dạng:

$$f(\sqrt{x + 2}) = f\left(2 + \frac{1}{x}\right) \Leftrightarrow \sqrt{x + 2} = 2 + \frac{1}{x} \Leftrightarrow x + 2 = \left(\frac{2x + 1}{x}\right)^2$$

$$\Leftrightarrow x^3 - 2x^2 - 4x - 1 = 0 \Leftrightarrow (x + 1)(x^2 - 3x - 1) = 0 \Leftrightarrow x = -1 \text{ hoặc } x = \frac{3 \pm \sqrt{13}}{2}.$$

Đối chiếu với ĐK $(*)$ ta được nghiệm của PT đã cho là $x = -1$, $x = \dfrac{3 + \sqrt{13}}{2}$.

**Thí dụ 3.** *Giải bất phương trình $x^3 - 6x^2 + 12x - 7 > \sqrt[3]{-x^3 + 9x^2 - 19x + 11}$.*

**Lời giải.** BPT đã cho tương đương với

$$\frac{(x - 1)^3}{2} + (x - 1) > \frac{-x^3 + 9x^2 - 19x + 11}{2} + \sqrt[3]{-x^3 + 9x^2 - 19x + 11} \qquad (*).$$

Xét hàm số $f(t) = \dfrac{t^3}{2} + t$ trên tập $\mathbb{R}$. Ta có $f'(t) = \dfrac{3t^2}{2} + 1 > 0$ với mọi $t \in \mathbb{R}$, nên hàm số $f(t)$ đồng biến trên $\mathbb{R}$. Khi đó $(*)$ được viết dưới dạng:

$$f(x - 1) > f\left(\sqrt[3]{-x^3 + 9x^2 - 19x + 11}\right) \Leftrightarrow x - 1 > \sqrt[3]{-x^3 + 9x^2 - 19x + 11}$$

$$\Leftrightarrow (x - 1)^3 > -x^3 + 9x^2 - 19x + 11 \Leftrightarrow (x - 1)(x - 2)(x - 3) > 0 \Leftrightarrow \left[\begin{array}{l} x > 3 \\ 1 < x < 2. \end{array}\right.$$

**Thí dụ 4.** *Giải hệ phương trình*

$$\begin{cases} \left(3x + \sqrt{9x^2 + 1}\right)\left(y + \sqrt{y^2 + 1}\right) = 1 \\ \sqrt{11x + 2y - 1} + \sqrt[3]{9 - x} = 2x^2 - y - 1. \end{cases}$$

**Lời giải.** ĐK: $11x + 2y - 1 \ge 0$.

PT thứ nhất của hệ tương đương với:

$$3x + \sqrt{1 + (3x)^2} = (-y) + \sqrt{1 + (-y)^2} \qquad (1).$$

Xét hàm số $f(t) = t + \sqrt{1 + t^2}$ trên tập $\mathbb{R}$. Ta có:

$$f'(t) = \frac{\sqrt{1 + t^2} + t}{\sqrt{1 + t^2}} > \frac{|t| + t}{\sqrt{1 + t^2}} \ge 0 \quad \text{với mọi } t \in \mathbb{R},$$

nên hàm số $f(t)$ đồng biến trên $\mathbb{R}$. Từ (1) có $f(3x) = f(-y)$, suy ra $3x = -y$.

Thay $-y = 3x$ vào PT thứ hai của hệ ta được:

$$\sqrt{5x - 1} + \sqrt[3]{9 - x} = 2x^2 + 3x - 1 \qquad (2).$$

Giải (2), ĐK: $x \ge \dfrac{1}{5}$.

$$(2) \Leftrightarrow (\sqrt{5x - 1} - 2) + (\sqrt[3]{9 - x} - 2) = 2x^2 + 3x - 5$$

$$\Leftrightarrow \frac{5(x - 1)}{\sqrt{5x - 1} + 2} + \frac{1 - x}{\sqrt[3]{(9 - x)^2} + 2\sqrt[3]{9 - x} + 4} = (x - 1)(2x + 5)$$

$$\Leftrightarrow \left[\begin{array}{l} x = 1 \\ \dfrac{5}{\sqrt{5x - 1} + 2} = \dfrac{1}{\sqrt[3]{(9 - x)^2} + 2\sqrt[3]{9 - x} + 4} + 2x + 5 \quad (3). \end{array}\right.$$

PT(3) vô nghiệm vì $\text{VT}(3) \le \dfrac{5}{2}$, $\text{VP}(3) > 5$. Do đó PT(2) có nghiệm $x = 1$, suy ra $y = -3$. Thử lại ta thấy nghiệm của HPT đã cho là: $(x; y) = (1; -3)$.

**Thí dụ 5.** *Giải hệ phương trình*

$$\begin{cases} e^{y^2 - x^2} = \dfrac{x^2 + 1}{y^2 + 1} \\ 2\sqrt{2x + 4} + 4\sqrt{2 - x} = \sqrt{9y^2 + 16}. \end{cases}$$

**Lời giải.** PT thứ nhất của hệ tương đương với:

$$e^{x^2}(x^2 + 1) = e^{y^2}(y^2 + 1) \qquad (1).$$

Xét hàm số $f(t) = e^t(t + 1)$ trên $[0; +\infty)$. Ta có $f'(t) = e^t(t + 2) > 0$ với mọi $t \ge 0$, nên hàm số $f(t)$ đồng biến trên $[0; +\infty)$. Từ (1) có:

$$f(x^2) = f(y^2) \Leftrightarrow x^2 = y^2.$$

Thay $y^2 = x^2$ vào PT thứ hai của hệ ta được:

$$2\sqrt{2x + 4} + 4\sqrt{2 - x} = \sqrt{9x^2 + 16} \qquad (2).$$

Giải (2), ĐK: $-2 \le x \le 2$ $(*)$. Bình phương hai vế của PT(2), sau đó khai triển và rút gọn lại ta được:

$$4(8 - 2x^2) + 16\sqrt{8 - 2x^2} - x^2 - 8x = 0.$$

Đặt $t = \sqrt{8 - 2x^2}\; (t \ge 0)$ thì PT trên trở thành:

$$4t^2 + 16t - x^2 - 8x = 0 \Leftrightarrow t = \frac{x}{2} \text{ hoặc } t = -\frac{x}{2} - 4 < 0 \text{ (loại do } (*)).$$

Với $t = \dfrac{x}{2}$ thì: $\sqrt{8 - 2x^2} = \dfrac{x}{2} \Leftrightarrow \begin{cases} x \ge 0 \\ 4(8 - 2x^2) = x^2 \end{cases} \Leftrightarrow x = \dfrac{4\sqrt{2}}{3}$, suy ra $y = \pm \dfrac{4\sqrt{2}}{3}$.

Thử lại ta thấy tập nghiệm của HPT đã cho là: $(x; y) \in \left\{\left(\dfrac{4\sqrt{2}}{3}; \dfrac{4\sqrt{2}}{3}\right);\; \left(\dfrac{4\sqrt{2}}{3}; -\dfrac{4\sqrt{2}}{3}\right)\right\}$.

**Nhận xét.**
- Điểm mấu chốt cách giải trong thí dụ 1 và thí dụ 2 là biến đổi PT đã cho về dạng $f(u) = f(v)$ với hàm số $y = f(x)$ đơn điệu trên tập $D \subset \mathbb{R}$. Từ đó suy ra $u = v$.
- Cách giải trong thí dụ 3 sẽ trở nên phức tạp khi ta lập phương hai vế của BPT đã cho. Nên điểm mấu chốt cách giải trong thí dụ 3 là biến đổi BPT đã cho về dạng $f(u) > f(v)$, rồi vận dụng tính đơn điệu của hàm số $f$ trên $D$ nào đó. Từ đó suy ra tập nghiệm của BPT đã cho.
- Điểm mấu chốt cách giải trong thí dụ 4 và thí dụ 5 là biến đổi một PT của hệ về dạng $f(u) = f(v)$ với hàm số $y = f(x)$ đơn điệu trên tập $D \subset \mathbb{R}$. Từ đó suy ra $u = v$, sau đó vận dụng một phương pháp hoặc nhiều phương pháp phối hợp như phương pháp thế, đặt ẩn phụ,... để tìm nghiệm của HPT.

### Dạng 2. Chứng minh bất đẳng thức

**Thí dụ 6.** *Cho các số thực không âm $x, y, z$ thỏa mãn $x^2 + y^2 + z^2 = 3$. Chứng minh:*

$$\frac{16}{\sqrt{x^2y^2 + y^2z^2 + z^2x^2 + 1}} - \frac{3(xy + yz + zx + 1)}{x + y + z} \ge 4.$$

**Lời giải.** Gọi $P$ là vế trái của BĐT cần chứng minh. Sử dụng $x^2 + y^2 + z^2 = 3$, ta biến đổi $P$ về dạng

$$P = \frac{32}{\sqrt{2\left[9 - (x^4 + y^4 + z^4)\right] + 4}} + \frac{3\left[1 - (x + y + z)^2\right]}{2(x + y + z)}.$$

Áp dụng BĐT Cauchy ta có: $x^4 + x + x \ge 3x^2,\; y^4 + y + y \ge 3y^2,\; z^4 + z + z \ge 3z^2$. Suy ra: $x^4 + y^4 + z^4 \ge 9 - 2(x + y + z)$.

Do đó:

$$P \ge \frac{32}{\sqrt{4(x + y + z) + 4}} + \frac{3\left(1 - (x + y + z)^2\right)}{2(x + y + z)}.$$

Đặt $t = x + y + z$, $t \in \left[\sqrt{3}; 3\right]$ (do $x^2 + y^2 + z^2 \le (x + y + z)^2 \le 3(x^2 + y^2 + z^2)$). Khi đó $P \ge \dfrac{16}{\sqrt{t + 1}} + \dfrac{3(1 - t^2)}{2t}$.

Xét hàm số: $f(t) = \dfrac{16}{\sqrt{t + 1}} + \dfrac{3(1 - t^2)}{2t}$ với $t \in \left[\sqrt{3}; 3\right]$. Ta có:

$$f'(t) = -\frac{8}{\sqrt{(t + 1)^3}} + \frac{3}{2}\left(-\frac{1}{t^2} - 1\right) \le -\frac{8}{\sqrt{4^3}} + \frac{3}{2}\left(-\frac{10}{9}\right) < 0$$

với mọi $t \in \left[\sqrt{3}; 3\right]$, nên hàm số $f(t)$ nghịch biến trên $\left[\sqrt{3}; 3\right]$. Suy ra $f(t) \ge f(3) = 4$.

Từ đó suy ra BĐT được chứng minh. Dấu đẳng thức xảy ra khi và chỉ khi $x = y = z = 1$.

**Nhận xét.** Mấu chốt cách giải trong thí dụ 6 là tương ứng với mỗi BĐT cần chứng minh, ta cần xây dựng một hàm số, rồi nghiên cứu tính đơn điệu của nó trên các đoạn thích hợp.

### Dạng 3. Tìm giá trị lớn nhất, giá trị nhỏ nhất của biểu thức

**Thí dụ 7.** *Cho $a, b, c$ là các số dương và thỏa mãn $abc = \dfrac{1}{6}$. Tìm giá trị nhỏ nhất của biểu thức*

$$P = \frac{a^2}{(1 + a)^2} + \frac{4b^2}{(1 + 2b)^2} + \frac{36c^3}{(1 + 3c)^3}.$$

**Lời giải.** Đặt $x = \dfrac{1}{a},\; y = \dfrac{1}{2b},\; z = \dfrac{1}{3c}$ với $x, y, z > 0$ thì $xyz = 1$. Biểu thức $P$ trở thành:

$$P = \frac{1}{(1 + x)^2} + \frac{1}{(1 + y)^2} + \frac{4}{3(1 + z)^3}.$$

Ta chứng minh: $\dfrac{1}{(1 + x)^2} + \dfrac{1}{(1 + y)^2} \ge \dfrac{1}{1 + xy}$ (1). Thật vậy, BĐT(1) $\Leftrightarrow xy(x - y)^2 + (1 - xy)^2 \ge 0$ luôn đúng. Đẳng thức trong (1) xảy ra khi và chỉ khi $x = y = 1$.

Áp dụng (1) và sử dụng $xyz = 1$ ta có:

$$P \ge \frac{1}{1 + xy} + \frac{4}{3(1 + z)^3} = \frac{z}{1 + z} + \frac{4}{3(1 + z)^3}.$$

Xét hàm số $f(z) = \dfrac{z}{1 + z} + \dfrac{4}{3(1 + z)^3}$ trên $(0; +\infty)$, ta có:

$$f'(z) = \frac{1}{(1 + z)^2} - \frac{4}{(1 + z)^4} = \frac{z^2 + 2z - 3}{(1 + z)^4}.$$

Ta có $f'(z) = 0 \Leftrightarrow z = 1$. Bảng biến thiên của hàm số $f(z)$ trên $(0; +\infty)$:

<figure class="thtt-fig">
<img src="{{ '/public/thtt/507/figures/hinh-04-ham-so-bbt.svg' | relative_url }}" alt="Bảng biến thiên của hàm số f(z) trên (0; +∞)">
<figcaption>Bảng biến thiên của hàm số $f(z)$ trên $(0; +\infty)$.</figcaption>
</figure>

Từ đó suy ra $f(z) \ge \dfrac{2}{3},\; \forall z > 0$, do đó $P \ge \dfrac{2}{3}$.

Vậy $\min P = \dfrac{2}{3}$, đạt được khi $x = y = z = 1$ hay $a = 1,\; b = \dfrac{1}{2},\; c = \dfrac{1}{3}$.

**Thí dụ 8.** *Cho $a, b, c$ là các số dương và thỏa mãn $15a^2 + 2b^2 + 2015c^2 \ge 1 - 2\sqrt{30}ab$. Tìm giá trị nhỏ nhất của biểu thức:*

$$P = 5(30a^2 + 4b^2 + 2015c^2) - (\sqrt{30}a + 2b + \sqrt{4030}c)^2 - \sqrt{\frac{(\sqrt{30}a + 2b)^2 + 4030c^2}{2}}.$$

**Lời giải.** Đặt $x = \sqrt{30}a,\; y = 2b,\; z = \sqrt{2015}c$ với $x, y, z > 0$ thì $x^2 + y^2 + 2z^2 \ge 2(1 - xy)$ $(*)$.

Biểu thức $P$ trở thành:

$$P = 5(x^2 + y^2 + z^2) - (x + y + \sqrt{2}z)^2 - \sqrt{\frac{(x + y)^2 + 2z^2}{2}}.$$

Áp dụng BĐT Bunyakovsky ta có: $(x + y + \sqrt{2}z)^2 \le 4(x^2 + y^2 + z^2)$ (1).

Mặt khác $\sqrt{\dfrac{(x + y)^2 + 2z^2}{2}} \le \sqrt{\dfrac{2(x^2 + y^2) + 2z^2}{2}} = \sqrt{x^2 + y^2 + z^2}$ (2).

Từ (1) và (2) suy ra: $P \ge x^2 + y^2 + z^2 - \sqrt{x^2 + y^2 + z^2}$.

Lại đặt $t = x^2 + y^2 + z^2$ thì $t = x^2 + y^2 + z^2 \ge \dfrac{(x + y)^2 + 2z^2}{2} \ge 1$ (do $(*)$). Ta được: $P \ge t - \sqrt{t}$.

Xét hàm số $f(t) = t - \sqrt{t}$ với $t \ge 1$. Ta có: $f'(t) = 1 - \dfrac{1}{2\sqrt{t}} > 0$ với mọi $t \ge 1$, nên hàm số $f(t)$ đồng biến trên $[1; +\infty)$. Suy ra $\min\limits_{t \in [1; +\infty)} f(t) = f(1) = 0$.

Do đó $\min P = 0$, đạt được khi

$$\begin{cases} x^2 + y^2 + z^2 = 1 \\ x = y = \dfrac{z}{\sqrt{2}} > 0 \end{cases} \Leftrightarrow \begin{cases} x = y = \dfrac{1}{2} \\ z = \dfrac{\sqrt{2}}{2} \end{cases} \text{ hay } a = \frac{1}{2\sqrt{30}},\; b = \frac{1}{4},\; c = \frac{1}{\sqrt{4030}}.$$

**Nhận xét.** Trong thí dụ 7 và thí dụ 8 do không thể xây dựng trực tiếp hàm số $f(t)$, $t \in D$ thỏa mãn $P = f(t)$, nên ta đi tìm hàm số $f(t)$ thỏa mãn $P \ge f(t)$ (đối với bài toán tìm GTNN) hoặc $P \le f(t)$ (đối với bài toán tìm GTLN).

## Bài tập tự luyện

**1.** Giải phương trình $2x\left(2 + \sqrt{16x^2 + 11}\right) + (2x + 11)\left(1 + \sqrt{x^2 + 11x + 33}\right) = 0$.

**2.** Giải phương trình $(x - 1)^2 + \log_2\dfrac{x^2 - 2x}{\sqrt{2x - 1}} = 2(\sqrt{2x - 1} + 1)$.

**3.** Giải phương trình $\sqrt{2}\sin\left(x + \dfrac{\pi}{4}\right) + \sin x\cos x = (\sin x + \cos x)^2 + \log\dfrac{6 + 2\sqrt{2}\cos\left(\dfrac{\pi}{4} - x\right)}{8 + \sin 2x}$.

**4.** Giải phương trình $4^{x^2 - x} + 25^{5 - 3x} + x^2 + 10 = 16^{3x - 5} + 5^{x - x^2} + 7x$.

**5.** Giải bất phương trình $\sqrt{x^2 - 4x + 2015} - \sqrt{x^2 - 8x + 2027} > \sqrt{4 - x} - \sqrt{x - 2}$.

**6.** Giải hệ phương trình $\begin{cases} 3x + \sqrt{x^2 - 2x + 6} = 2y + \sqrt{y^2 + 5} \\ x^2 - y^2 - 5x + 2y + 1 = 0. \end{cases}$

**7.** Giải hệ phương trình $\begin{cases} x^3 - 3x^2 - 24x + 52 = y^3 + 3y^2 - 24y \\ 2x^2 + 2y^2 - 2x + 2y - 1 = 0. \end{cases}$

**8.** Cho $a, b, c$ là ba cạnh của một tam giác có chu vi bằng $3$. Chứng minh: $3(a^2 + b^2 + c^2) + 4abc \ge 13$.

**9.** Cho ba số thực $a, b, c$ thỏa mãn $a + b + c = 0$ và $a^2 + b^2 + c^2 = 1$. Chứng minh $a^2b^2c^2 \le \dfrac{1}{54}$. *(Đề thi Olympic Toán của Ailen năm 2009)*

**10.** Cho $a, b, c$ là các số thực dương thỏa mãn $ab + a + b = 3$. Chứng minh rằng: $\dfrac{3a}{b + 1} + \dfrac{3b}{a + 1} + \dfrac{ab}{a + b} \le a^2b^2 - 8ab + \dfrac{21}{2}$.

**11.** Cho $a, b, c$ là các số thực không âm thỏa mãn $a^2 + b^2 + c^2 = 5$. Tìm giá trị nhỏ nhất của biểu thức $P = \dfrac{1}{2}(a^2b^2 + b^2c^2 + c^2a^2) + \dfrac{96}{\sqrt{5 + 2(ab + bc + ca)} + 1}$.

**12.** Cho $x, y, z$ là các số thực không âm thỏa mãn $2x + y \le 2,\; xyz = 6$. Tìm giá trị lớn nhất của biểu thức $P = \dfrac{1}{1 + 4x^2} + \dfrac{1}{1 + y^2} - \dfrac{\sqrt{3z + 9}}{3}$.
