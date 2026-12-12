---
layout: thtt_article
title: "Nhiều cách giải cho một bài toán — Bài toán 43 & Đề bài toán 45"
slug: "11-nhieu-cach-giai-cho-mot-bai-toan-43"
section: "Nhiều cách giải cho một bài toán"
author: "Trần Văn Hạnh, Lê Mai & Ngô Văn Thái"
issue: 522
month: 12
year: 2020
magazine_pages: "44–45"
pages: "44–45"
lang: vi
permalink: /thtt/522/11-nhieu-cach-giai-cho-mot-bai-toan-43/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/522/photos/sec-ncg.webp' | relative_url }}" alt="Chuyên mục Nhiều cách giải cho một bài toán">
</figure>

### Giải bài toán 43

**BÀI TOÁN 43.** *Cho $x, y$ là các số thực thay đổi thỏa mãn điều kiện $x^2 - xy + y^2 = 3$. Tìm giá trị lớn nhất và giá trị nhỏ nhất của biểu thức $P = x^2 + y^2$.*  
*(Đề thi TS vào lớp 10 chuyên toán – TP. Hồ Chí Minh, năm học 2018 – 2019)*

**Lời giải.**

#### Cách 1: Sử dụng phương pháp đánh giá

$$x^2 - xy + y^2 = 3 \Leftrightarrow 2(x^2 - xy + y^2) = 6 \Leftrightarrow x^2 + y^2 + (x - y)^2 = 6 \Leftrightarrow x^2 + y^2 = 6 - (x - y)^2 \le 6.$$
Suy ra $\max P = 6 \Leftrightarrow x = y = \pm\sqrt{3}$.

$$P = x^2 + y^2 = \frac{2}{3} \cdot \frac{3(x^2 + y^2)}{2} \ge \frac{2}{3} \cdot \frac{3(x^2 + y^2) - (x + y)^2}{2} = \frac{2}{3}(x^2 - xy + y^2) = 2.$$
Vậy $\min P = 2 \Leftrightarrow x = 1, \ y = -1$ (hoặc $x = -1, \ y = 1$).

#### Cách 2: Sử dụng phương pháp bất đẳng thức

Ta có: $\dfrac{3}{P} = \dfrac{x^2 + y^2 - xy}{x^2 + y^2} = 1 - \dfrac{xy}{x^2 + y^2}$.

$$x^2 + y^2 \ge 2\lvert xy \rvert \Leftrightarrow \frac{\lvert xy \rvert}{x^2 + y^2} \le \frac{1}{2} \Leftrightarrow -\frac{1}{2} \le \frac{xy}{x^2 + y^2} \le \frac{1}{2}$$
$$\Leftrightarrow 1 - \frac{1}{2} \le 1 - \frac{xy}{x^2 + y^2} \le 1 + \frac{1}{2} \Leftrightarrow \frac{1}{2} \le \frac{3}{P} \le \frac{3}{2} \Leftrightarrow 2 \le P \le 6.$$
Vậy $\max P = 6 \Leftrightarrow x = y = \pm\sqrt{3}$; $\min P = 2 \Leftrightarrow x = 1, \ y = -1$ (hoặc $x = -1, \ y = 1$).

#### Cách 3: Sử dụng phương pháp miền giá trị

Ta có:
$$\frac{P}{3} = \frac{x^2 + y^2}{x^2 - xy + y^2} \Leftrightarrow \frac{P}{3} = \frac{\left(\dfrac{x}{y}\right)^2 + 1}{\left(\dfrac{x}{y}\right)^2 - \dfrac{x}{y} + 1} \quad (\text{với } y \ne 0; \text{ khi } y = 0 \text{ thì } P = 3).$$
Đặt $t = \dfrac{x}{y}$ và $M = \dfrac{t^2 + 1}{t^2 - t + 1}$. Với mỗi giá trị $M$ thuộc miền giá trị của hàm số thì phương trình $\dfrac{t^2 + 1}{t^2 - t + 1} = M$ có nghiệm $t$ khi và chỉ khi phương trình:
$$(M - 1)t^2 - Mt + M - 1 = 0 \quad (*)$$
có nghiệm $t$.

Nếu $M = 1$ thì phương trình $(*)$ có nghiệm $t = 0$.

Nếu $M \ne 1$ thì $(*)$ có nghiệm $\Leftrightarrow \Delta \ge 0 \Leftrightarrow M^2 - 4(M - 1)^2 \ge 0 \Leftrightarrow \dfrac{2}{3} \le M \le 2 \Rightarrow \dfrac{2}{3} \le \dfrac{P}{3} \le 2 \Leftrightarrow 2 \le P \le 6$.

Vậy $\max P = 6 \Leftrightarrow x = y = \pm\sqrt{3}$; $\min P = 2 \Leftrightarrow x = 1, \ y = -1$ (hoặc $x = -1, \ y = 1$).

#### Cách 4: Sử dụng điều kiện hệ đối xứng có nghiệm

(ycbt) $\Leftrightarrow$ hệ sau có nghiệm:
$$\begin{cases} x^2 - xy + y^2 = 3 \\ x^2 + y^2 = P \end{cases} \Leftrightarrow \begin{cases} xy = P - 3 \\ (x + y)^2 = P + 2xy \end{cases} \Leftrightarrow \begin{cases} xy = P - 3 \\ (x + y)^2 = P + 2(P - 3) \end{cases} \Leftrightarrow \begin{cases} xy = P - 3 \\ (x + y)^2 = 3P - 6 \ge 0. \end{cases}$$
Hệ có nghiệm $\Leftrightarrow 3P - 6 - 4(P - 3) \ge 0 \Leftrightarrow P \le 6$ và $3P - 6 \ge 0 \Leftrightarrow P \ge 2$. Suy ra $2 \le P \le 6$.

Vậy $\max P = 6 \Leftrightarrow x = y = \pm\sqrt{3}$; $\min P = 2 \Leftrightarrow x = 1, \ y = -1$ (hoặc $x = -1, \ y = 1$).

#### Cách 5: Sử dụng phương pháp hàm số

Đặt $t = xy$. Từ $x^2 - xy + y^2 = 3 \Leftrightarrow 3xy = -3 + (x + y)^2 \ge -3 \Rightarrow xy \ge -1$ và $x^2 - xy + y^2 = 3 \Leftrightarrow xy = 3 - (x - y)^2 \le 3 \Rightarrow xy \le 3$.

Suy ra $-1 \le xy \le 3$ hay $-1 \le t \le 3$. Ta có: $P = x^2 + y^2 = 3 + xy = 3 + t$.

Xét $f(t) = t + 3, \ t \in [-1; 3]$, $f(t)$ là hàm số đồng biến. Do đó: $-1 \le t \le 3 \Leftrightarrow f(-1) \le f(t) \le f(3) \Leftrightarrow 2 \le f(t) \le 6$.

Vậy $\max P = 6 \Leftrightarrow x = y = \pm\sqrt{3}$; $\min P = 2 \Leftrightarrow x = 1, \ y = -1$ (hoặc $x = -1, \ y = 1$).

#### Cách 6: Sử dụng phương pháp đạo hàm

Ta có:
$$\frac{P}{3} = \frac{x^2 + y^2}{x^2 - xy + y^2} \Leftrightarrow \frac{P}{3} = \frac{\left(\dfrac{x}{y}\right)^2 + 1}{\left(\dfrac{x}{y}\right)^2 - \dfrac{x}{y} + 1}.$$
Đặt $t = \dfrac{x}{y}$ và xét hàm số $f(t) = \dfrac{t^2 + 1}{t^2 - t + 1}, \ t \in \mathbb{R}$.

Ta có: $f'(t) = \dfrac{-t^2 + 1}{(t^2 - t + 1)^2}$.

**Bảng biến thiên:**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/522/figures/fig-11-bbt.svg' | relative_url }}" alt="Bảng biến thiên của hàm số f(t) = (t^2 + 1)/(t^2 - t + 1)">
</figure>

Suy ra: $\dfrac{2}{3} \le f(t) \le 2$ hay $\dfrac{2}{3} \le \dfrac{P}{3} \le 2 \Leftrightarrow 2 \le P \le 6$.

Vậy $\max P = 6 \Leftrightarrow x = y = \pm\sqrt{3}$; $\min P = 2 \Leftrightarrow x = 1, \ y = -1$ (hoặc $x = -1, \ y = 1$).

**TRẦN VĂN HẠNH** *(GV ĐH Phạm Văn Đồng, Quảng Ngãi)*

*Nhận xét.* Ngoài 6 cách giải của bạn Trần Văn Hạnh, người giới thiệu bài toán 43, Tòa soạn cũng nhận được một số cách giải tốt từ các bạn ở Hưng Yên, Thừa Thiên Huế, Bình Định. Xin hoan nghênh các bạn.  
**LÊ MAI (Hà Nội)**

---

### Bài toán đề nghị

Mời các bạn gửi lời giải **BÀI TOÁN 45** dưới đây về Tòa soạn Tạp chí TH&TT trước ngày 30.1.2021.

**BÀI TOÁN 45.** *Cho $n$ số thực dương $x_1, x_2, \dots, x_n$, $n \in \mathbb{N}, n \ge 1$. Chứng minh bất đẳng thức:*
$$(x_1 + x_2 + \dots + x_n)\left(\frac{1}{x_1} + \frac{1}{x_2} + \dots + \frac{1}{x_n}\right) \ge n^2.$$

**NGÔ VĂN THÁI (Thái Bình)**
