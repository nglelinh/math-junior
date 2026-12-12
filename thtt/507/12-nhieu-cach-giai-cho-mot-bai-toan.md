---
layout: thtt_article
title: "Nhiều cách giải cho một bài toán (Bài toán 28 & Bài toán 30)"
slug: 12-nhieu-cach-giai-cho-mot-bai-toan
section: "Nhiều cách giải cho một bài toán"
author: "Đoàn Cát Nhơn, Lê Mai & Nguyễn Anh Vũ"
issue: 507
month: "09"
year: 2019
magazine_pages: "44–45"
pages: [48, 49]
lang: vi
permalink: /thtt/507/12-nhieu-cach-giai-cho-mot-bai-toan/
---

<figure class="thtt-fig">
<img src="{{ '/public/thtt/507/photos/header-nhieu-cach-giai.webp' | relative_url }}" alt="Mục Nhiều cách giải cho một bài toán">
</figure>

## Bài toán 28 *(Trích đề tuyển sinh vào lớp 10 THPT Bắc Giang, năm học 2008 – 2009)*

*Cho $a, b$ là các số dương thỏa mãn $a + b = \dfrac{5}{4}$. Tìm giá trị nhỏ nhất của biểu thức $P = \dfrac{4}{a} + \dfrac{1}{4b}$.*

### Lời giải

**Cách 1. Thêm bớt cùng một hạng tử rồi sử dụng bất đẳng thức Cauchy.**

Do $a + b = \dfrac{5}{4}$ nên:

$$P = \frac{4}{a} + \frac{1}{4b} = \frac{4}{a} + \frac{1}{4b} + 4(a + b) - 5 = \left(\frac{4}{a} + 4a\right) + \left(\frac{1}{4b} + 4b\right) - 5.$$

Áp dụng bất đẳng thức Cauchy cho hai số dương ta được:

$$\frac{4}{a} + 4a \ge 2\sqrt{\frac{4}{a} \cdot 4a} = 8; \qquad \frac{1}{4b} + 4b \ge 2\sqrt{\frac{1}{4b} \cdot 4b} = 2 \Rightarrow P \ge 8 + 2 - 5 = 5.$$

Đẳng thức xảy ra khi và chỉ khi $\begin{cases} \dfrac{4}{a} = 4a \\ \dfrac{1}{4b} = 4b \\ a + b = \dfrac{5}{4} \end{cases} \Leftrightarrow \begin{cases} a = 1 \\ b = \dfrac{1}{4}. \end{cases}$

Vậy $\min P = 5 \Leftrightarrow a = 1,\; b = \dfrac{1}{4}$.

**Cách 2. Nhân hai vế cùng một số khác $0$ rồi sử dụng bất đẳng thức Cauchy.**

Do $a + b = \dfrac{5}{4}$ nên nhân hai vế cho $\dfrac{5}{4}$ ta được:

$$\frac{5}{4}P = \left(\frac{4}{a} + \frac{1}{4b}\right)(a + b) = 4 + \frac{1}{4} + \left(\frac{a}{4b} + \frac{4b}{a}\right).$$

Áp dụng bất đẳng thức Cauchy cho hai số dương ta được $\dfrac{a}{4b} + \dfrac{4b}{a} \ge 2\sqrt{\dfrac{a}{4b} \cdot \dfrac{4b}{a}} = 2$.

Suy ra $\dfrac{5}{4}P \ge \dfrac{17}{4} + 2 = \dfrac{25}{4} \Rightarrow P \ge 5$.

Đẳng thức xảy ra khi và chỉ khi $\begin{cases} \dfrac{a}{4b} = \dfrac{4b}{a} \\ a + b = \dfrac{5}{4} \end{cases} \Leftrightarrow \begin{cases} a = 1 \\ b = \dfrac{1}{4}. \end{cases}$

Vậy $\min P = 5 \Leftrightarrow a = 1,\; b = \dfrac{1}{4}$.

**Cách 3. Sử dụng bất đẳng thức Bunyakovsky.**

Áp dụng bất đẳng thức Bunyakovsky cho hai bộ số $(\sqrt{a}; \sqrt{b})$ và $\left(\dfrac{2}{\sqrt{a}}; \dfrac{1}{2\sqrt{b}}\right)$ ta có:

$$\left(\sqrt{a} \cdot \frac{2}{\sqrt{a}} + \sqrt{b} \cdot \frac{1}{2\sqrt{b}}\right)^2 \le (a + b)\left(\frac{4}{a} + \frac{1}{4b}\right) \Leftrightarrow \left(2 + \frac{1}{2}\right)^2 \le \frac{5}{4}P \Leftrightarrow P \ge 5.$$

Đẳng thức xảy ra khi và chỉ khi $\begin{cases} \dfrac{a}{2} = 2b \\ a + b = \dfrac{5}{4} \end{cases} \Leftrightarrow \begin{cases} a = 1 \\ b = \dfrac{1}{4}. \end{cases}$

Vậy $\min P = 5 \Leftrightarrow a = 1,\; b = \dfrac{1}{4}$.

**Cách 4. Sử dụng bất đẳng thức Schwarz.**

Với $a, b, x, y$ là các số dương ta luôn có $\dfrac{a^2}{x} + \dfrac{b^2}{y} \ge \dfrac{(a + b)^2}{x + y}$. Đẳng thức xảy ra khi và chỉ khi $\dfrac{a}{x} = \dfrac{b}{y}$.

Thay $b = \dfrac{5}{4} - a$ vào biểu thức $P$ ta được:

$$P = \frac{4}{a} + \frac{1}{4\left(\dfrac{5}{4} - a\right)} = \frac{4^2}{4a} + \frac{1^2}{5 - 4a} \ge \frac{(4 + 1)^2}{4a + 5 - 4a} = 5.$$

Đẳng thức xảy ra khi $\begin{cases} \dfrac{4}{4a} = \dfrac{1}{5 - 4a} \\ a + b = \dfrac{5}{4} \end{cases} \Leftrightarrow \begin{cases} a = 1 \\ b = \dfrac{1}{4}. \end{cases}$

**Cách 5. Tham số hóa.**

Do $a > 0,\; b > 0$ nên đặt $a = bt$ với $t > 0$. Từ giả thiết $a + b = \dfrac{5}{4}$ suy ra $b = \dfrac{5}{4(t + 1)} \Rightarrow a = \dfrac{5t}{4(t + 1)}$.

Thay vào biểu thức $P$ ta được:

$$P = \frac{16(t + 1)}{5t} + \frac{t + 1}{5} = \frac{1}{5}\left(\frac{16}{t} + t + 17\right).$$

Áp dụng bất đẳng thức Cauchy cho hai số dương ta được $\dfrac{16}{t} + t \ge 2\sqrt{\dfrac{16}{t} \cdot t} = 8 \Rightarrow P \ge \dfrac{1}{5}(8 + 17) = 5$.

Đẳng thức xảy ra khi và chỉ khi $t = 4 \Leftrightarrow a = 1,\; b = \dfrac{1}{4}$. Vậy $\min P = 5 \Leftrightarrow a = 1,\; b = \dfrac{1}{4}$.

**Cách 6. Sử dụng điều kiện có nghiệm của tam thức bậc hai.**

Do $a > 0,\; b > 0$ nên quy đồng rồi khử mẫu số ta được: $P = \dfrac{4}{a} + \dfrac{1}{4b} \Rightarrow 4abP = 16b + a$.

Thay $b = \dfrac{5}{4} - a$ ta được $4a\left(\dfrac{5}{4} - a\right)P = 16\left(\dfrac{5}{4} - a\right) + a \Leftrightarrow 4Pa^2 - 5(3 + P)a + 20 = 0 \quad (*)$.

Xem $(*)$ là phương trình bậc hai với ẩn là $a$, khi đó ta có: $\Delta = 5(5P^2 - 34P + 45)$.

Để phương trình $(*)$ có nghiệm thì $\Delta \ge 0 \Leftrightarrow 5P^2 - 34P + 45 \ge 0 \Leftrightarrow (5P - 9)(P - 5) \ge 0$ (1).

Mặt khác, vì $b > 0$ nên $a = \dfrac{5}{4} - b < \dfrac{5}{4} \Rightarrow P = \dfrac{4}{a} + \dfrac{1}{4b} > \dfrac{4}{a} > \dfrac{16}{5}$ (2).

Từ (1) và (2) suy ra $P - 5 \ge 0 \Rightarrow P \ge 5$. $P = 5$ khi phương trình $(*)$ có nghiệm kép: $a = \dfrac{5(3 + P)}{8P} = 1 \Rightarrow b = \dfrac{1}{4}$. Vậy $\min P = 5 \Leftrightarrow a = 1,\; b = \dfrac{1}{4}$.

*Đoàn Cát Nhơn (GV THCS P. Bình Định, TX. An Nhơn, Bình Định)*

*Nhận xét.* Ngoài 6 cách giải của Đoàn Cát Nhơn, Tòa soạn còn nhận được một số cách giải từ các bạn ở Hà Nội, Quảng Trị, Hà Tĩnh, Thừa Thiên Huế, Quảng Ngãi, Bình Định. — *Lê Mai (Hà Nội)*

## Bài toán 30 *(Mời bạn đọc gửi lời giải trước ngày 31.10.2019)*

*Giải hệ phương trình*

$$\begin{cases} \sqrt{x^2 + y^2} - \sqrt{x^2 - y^2} = 3 \\ \sqrt{x + y} + \sqrt{x - y} = \sqrt{6}. \end{cases}$$

*Nguyễn Anh Vũ (GV THPT Nguyễn Bỉnh Khiêm, Hoài Ân, Bình Định)*
