---
layout: thtt_article
title: "Phương pháp tham số hóa trong chứng minh bất đẳng thức"
slug: 05-phuong-phap-tham-so-hoa-trong-chung-minh-bat-dang-thuc
section: "Diễn đàn dạy – học toán"
author: "Mai Văn Năm (GV THCS Khánh Hồng, Yên Khánh, Ninh Bình)"
issue: 492
month: "06"
year: 2018
magazine_pages: "11–13, tiếp tr. 16"
pages: [13, 14, 15, 18]
lang: vi
permalink: /thtt/492/05-phuong-phap-tham-so-hoa-trong-chung-minh-bat-dang-thuc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/492/photos/header-dd-day-hoc.webp' | relative_url }}" alt="Chuyên mục Diễn đàn dạy – học toán">
</figure>

Khi giải toán về bất đẳng thức (BĐT) và cực trị với các biến bình đẳng thì ta thường dự đoán điểm rơi khi các biến bằng nhau. Nhưng với những bài toán mà các biến không bình đẳng thì việc xác định điểm rơi và tách số để triệt tiêu biến là không hề dễ. Bài viết giới thiệu phương pháp *tham số hóa* kết hợp phân tích, suy luận hợp lí để giải các bài toán cực trị hai biến.

### Thí dụ 1 *(Đề TS lớp 10 THPT chuyên ĐHSP Hà Nội, 2012–2013)*
Cho $a, b > 0$ thỏa mãn $\sqrt{ab}(a - b) = a + b$. Tìm giá trị nhỏ nhất của $P = a + b$.

**Lời giải.**
- *Cách 1 (Đáp án đề thi):* $(a + b)^2 = ab(a - b)^2 = \dfrac{1}{4}\cdot 4ab\big[(a + b)^2 - 4ab\big] \le \dfrac{1}{16}(a + b)^4 \Leftrightarrow a + b \ge 4$, đạt khi $a = 2 + \sqrt{2}, b = 2 - \sqrt{2}$.
- *Cách 2 (Tham số hóa):* Vì $a > b > 0$, đặt $a = tb$ ($t > 1$). Từ giả thiết rút ra $b = \dfrac{t + 1}{\sqrt{t}(t - 1)}$, suy ra:
  $$P = b(t + 1) = \frac{(t - 1)^2 + 4t}{\sqrt{t}(t - 1)} = \frac{t - 1}{\sqrt{t}} + \frac{4\sqrt{t}}{t - 1} \ge 2\sqrt{4} = 4.$$
  Dấu bằng khi $t = 3 + 2\sqrt{2}$, tức $a = 2 + \sqrt{2}, b = 2 - \sqrt{2}$.

### Thí dụ 2 *(Đề TS lớp 10 THPT chuyên ĐHSP Hà Nội, 2015–2016)*
Với $a, b > 0$ thỏa mãn $4a + b + \sqrt{ab} = 1$. Tìm giá trị nhỏ nhất của $P = \dfrac{1}{ab}$.

**Lời giải.**
- *Cách 1 (Cauchy):* $1 = 4a + b + \sqrt{ab} \ge 5\sqrt{ab} \Rightarrow P = \dfrac{1}{ab} \ge 25$, đạt khi $a = \dfrac{1}{10}, b = \dfrac{2}{5}$.
- *Cách 2 (Tham số hóa):* Đặt $a = bt$ ($t > 0$) $\Rightarrow b = \dfrac{1}{4t + \sqrt{t} + 1}$, nên $P = \left(4\sqrt{t} + \dfrac{1}{\sqrt{t}} + 1\right)^2 \ge (4 + 1)^2 = 25$, đạt khi $t = \dfrac{1}{4}$.

### Thí dụ 3 *(Đề TS lớp 10 THPT Bắc Giang, 2008–2009)*
Cho $a, b > 0$ thỏa mãn $a + b = \dfrac{5}{4}$. Tìm giá trị nhỏ nhất của $P = \dfrac{4}{a} + \dfrac{1}{4b}$.

**Lời giải.**
- *Cách 1 (Tách số Cauchy):* $P = \left(\dfrac{4}{a} + 4a\right) + \left(\dfrac{1}{4b} + 4b\right) - 5 \ge 8 + 2 - 5 = 5$, đạt khi $a = 1, b = \dfrac{1}{4}$.
- *Cách 2 (Tham số hóa):* Đặt $a = bt$ ($t > 0$) $\Rightarrow b = \dfrac{5}{4(t + 1)}$, nên $P = \dfrac{1}{5}\left(17 + \dfrac{16}{t} + t\right) \ge \dfrac{1}{5}(17 + 8) = 5$, đạt khi $t = 4$.
- *Cách 3 (Bunyakovsky):* $\left(2 + \dfrac{1}{2}\right)^2 \le (a + b)\left(\dfrac{4}{a} + \dfrac{1}{4b}\right) = \dfrac{5}{4}P \Rightarrow P \ge 5$.

### Thí dụ 4 *(Đề TS lớp 10 THPT chuyên Bình Định, 2017–2018)*
Cho $a, b > 0$ thỏa mãn $\dfrac{2017}{a} + \dfrac{2018}{b} = 1$. Tìm giá trị nhỏ nhất của $P = a + b$.

**Lời giải.**
- *Cách 1 (Tham số hóa):* Đặt $a = bt$ ($t > 0$) $\Rightarrow b = \dfrac{2017 + 2018t}{t}, a = 2017 + 2018t$, nên $P = 2017 + 2018 + 2018t + \dfrac{2017}{t} \ge (\sqrt{2017} + \sqrt{2018})^2$, đạt khi $t = \sqrt{\dfrac{2017}{2018}}$, tức $a = \sqrt{2017}(\sqrt{2017} + \sqrt{2018}), b = \sqrt{2018}(\sqrt{2017} + \sqrt{2018})$.
- *Cách 2 (Bunyakovsky):* $(\sqrt{2017} + \sqrt{2018})^2 \le (a + b)\left(\dfrac{2017}{a} + \dfrac{2018}{b}\right) = P$.
- *Cách 3 (Cauchy ghép tỉ số):* Tách $P = \dfrac{a}{K} + \dfrac{2017}{a} + \dfrac{b}{K} + \dfrac{2018}{b} + \left(1 - \dfrac{1}{K}\right)P - 1$ với $K = (\sqrt{2017} + \sqrt{2018})^2$.

### Thí dụ 5
Với $a, b > 0$ thỏa mãn $a + b \ge 6$. Tìm giá trị nhỏ nhất của $P = 3a + 2b + \dfrac{6}{a} + \dfrac{8}{b}$.

**Lời giải.** Xét dấu bằng $a + b = 6$, đặt $a = bt$ ($t > 0$) $\Rightarrow b = \dfrac{6}{t + 1}$:

$$P = 13 + \frac{6t}{t + 1} + \frac{1}{t} + \frac{4(t + 1)}{3} \ge 13 + 3\sqrt[3]{\frac{6t}{t + 1} \cdot \frac{1}{t} \cdot \frac{4(t + 1)}{3}} = 19,$$

đạt khi $t = \dfrac{1}{2}$, tức $a = 2, b = 4$. Từ điểm rơi đó trình bày nhanh bằng Cauchy:

$$P = \frac{3}{2}(a + b) + \left(\frac{3}{2}a + \frac{6}{a}\right) + \left(\frac{b}{2} + \frac{8}{b}\right) \ge 9 + 6 + 4 = 19.$$

### Bài tập tự luyện
1. Với $a, b > 0$ thỏa $a + 2b \ge 5$, tìm GTNN của $P = 2a + 3b + \dfrac{1}{a} + \dfrac{4}{b}$.
2. *(Chuyên Phan Bội Châu – Nghệ An, 2007–2008)* Với $a, b > 0$ thỏa $a + \dfrac{1}{b} \le 1$, tìm GTNN của $P = \dfrac{a}{b} + \dfrac{b}{a}$.
3. Với $a, b > 0$ thỏa $a + b = 1$, tìm GTNN của $P = \dfrac{1}{a} + \dfrac{4}{b}$.
4. *(THPT Hà Nội, 2012–2013)* Với $a, b > 0$ thỏa $a \ge 2b$, tìm GTNN của $P = \dfrac{a^2 + b^2}{ab}$.
5. Với $a, b > 0$ thỏa $a + b \ge 3$, tìm GTNN của $P = a + b + \dfrac{1}{2a} + \dfrac{2}{b}$.
6. *(THPT Bắc Giang, 2017–2018)* Với $a, b > 0$ thỏa $2a + 3b \le 4$, tìm GTNN của $P = \dfrac{2002}{a} + \dfrac{2017}{b} + 2996a - 5501b$.
