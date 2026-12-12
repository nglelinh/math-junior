---
layout: thtt_article
title: "Đề xuất lời giải mới cho bài toán tìm giá trị lớn nhất, giá trị nhỏ nhất trong kỳ thi chọn học sinh giỏi các tỉnh, thành phố năm học 2016 – 2017"
slug: 06-de-xuat-loi-giai-moi-cho-bai-toan-tim-gtln-gtnn-hsg-2016-2017
section: "Diễn đàn dạy học toán"
author: "Huỳnh Duy Thủy (GV THPT chuyên Chu Văn An, Hoài Nhơn, Bình Định)"
issue: 482
month: "08"
year: 2017
magazine_pages: "14–19, tiếp tr. 23"
pages: [16, 17, 18, 19, 20, 21, 25]
lang: vi
permalink: /thtt/482/06-de-xuat-loi-giai-moi-cho-bai-toan-tim-gtln-gtnn-hsg-2016-2017/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/482/photos/header-dd-day-hoc.webp' | relative_url }}" alt="Chuyên mục Diễn đàn dạy học toán">
</figure>

Bài viết trình bày hai cách giải độc lập (đáp án chính thức của kỳ thi và lời giải mới đề xuất) kèm phân tích tư duy cho 6 bài toán cực trị nhiều biến từ đề thi chọn HSG các tỉnh, thành phố năm học 2016–2017.

## Bài toán 1 *(HSG TP. Hà Nội 2016–2017)*

Cho $a, b, c > 0$ thỏa mãn $ab + bc + ca + 2abc = 1$. Tìm GTNN của $P = \dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c} - 2(a + b + c)$.

- **Cách 1 (Đổi biến hữu tỉ & BĐT Nesbitt).** Tồn tại $x, y, z > 0$ sao cho $a = \dfrac{x}{y + z}, b = \dfrac{y}{z + x}, c = \dfrac{z}{x + y}$. Cần chứng minh $\sum \dfrac{y + z}{x} \ge 2\sum \dfrac{x}{y + z} + 3$. Do $\sum \dfrac{y + z}{x} \ge 4\sum \dfrac{x}{y + z}$ và BĐT Nesbitt $\sum \dfrac{x}{y + z} \ge \dfrac{3}{2}$, suy ra $\min P = 3$ khi $a = b = c = \dfrac{1}{2}$.
- **Cách 2 (Lượng giác hóa).** Đặt $\sqrt{bc} = \cos A, \sqrt{ca} = \cos B, \sqrt{ab} = \cos C$ ($A, B, C$ là 3 góc tam giác nhọn). Khi đó với $x = \cos A \cos B \cos C \in \left(0; \dfrac{1}{8}\right]$, ta đánh giá được
$$P = \frac{1}{x} - 2\frac{\sum \cos^2 B \cos^2 C}{x} - 2 \ge \frac{1}{x} - \frac{2(1 - 2x)^2}{3x} - 2 = \frac{1}{3x} - \frac{8x}{3} + \frac{2}{3} \ge \frac{7}{3} + \frac{2}{3} = 3.$$

## Bài toán 2 *(HSG TP. Hồ Chí Minh 2016–2017)*

Cho $a, b, c \in \mathbb{R}$ thỏa $a + b + c = 0$. Tìm GTNN của $P = (a^2 + 1)^2 + (b^2 + 1)^2 + (c^2 + 1)^2 + 6\sqrt{6}\,abc$.

- **Cách 1 (Dồn biến).** Theo nguyên lí Dirichlet, giả sử $ab \ge 0$. Nếu $c \ge 0$ thì dễ thấy $P \ge 3$. Nếu $c < 0$, ta có $P(a, b, c) - P\left(\dfrac{a+b}{2}, \dfrac{a+b}{2}, c\right) = \dfrac{1}{8}(a - b)^2\left(7a^2 + 10ab + 7b^2 + 8 - \dfrac{3\sqrt{6}}{2}c\right) \ge 0$. Đặt $t = \dfrac{a+b}{2}$ ($c = -2t$): $P \ge 3 + 2t^2(3t + \sqrt{6})^2 \ge 3$.
- **Cách 2 (Đánh giá trực tiếp theo $x = a + b$).** Nếu có một số bằng $0$ thì $P \ge 3$. Nếu $a, b > 0, c = -(a + b) < 0$, dùng $a^2 + b^2 \ge \dfrac{x^2}{2}$ và $ab \le \dfrac{x^2}{4}$ thu được
$$P \ge \frac{9}{8}x^4 - \frac{3\sqrt{6}}{2}x^3 + 3x^2 + 3 = \frac{9}{8}x^2\left(x - \frac{2\sqrt{6}}{3}\right)^2 + 3 \ge 3.$$
Vậy $\min P = 3$ tại $a = b = c = 0$ hoặc $(a, b, c) = \left(\dfrac{\sqrt{6}}{3}, \dfrac{\sqrt{6}}{3}, -\dfrac{2\sqrt{6}}{3}\right)$ và các hoán vị.

## Bài toán 3 *(HSG tỉnh Bắc Ninh 2016–2017)*

Cho $a, b, c > 0$ thỏa $a + b + c = 9$. Tìm GTLN của
$$T = \frac{ab}{3a + 4b + 5c} + \frac{bc}{3b + 4c + 5a} + \frac{ca}{3c + 4a + 5b} - \frac{1}{\sqrt{ab(a + 2c)(b + 2c)}}.$$

- **Cách 1.** Dùng BĐT cộng–điều hòa tách $\sum \dfrac{ab}{3a + 4b + 5c} \le \dfrac{1}{18}\left(5\sum \dfrac{ab}{a + b + 2c} + \sum \dfrac{ab}{a + 3b}\right) \le \dfrac{3}{4}$, và $\dfrac{1}{\sqrt{ab(a + 2c)(b + 2c)}} \ge \dfrac{3}{(a + b + c)^2} = \dfrac{1}{27}$, suy ra $T \le \dfrac{3}{4} - \dfrac{1}{27} = \dfrac{77}{108}$.
- **Cách 2 (BĐT Schwarz & Cauchy 4 số).** Từ $\dfrac{25}{5(a+c)} + \dfrac{25}{5(b+c)} + \dfrac{4}{a+3b} \ge \dfrac{144}{6a+8b+10c}$ và $\dfrac{4ab}{a+3b} \le \dfrac{3a+b}{4}$ cộng vòng suy ra tổng đầu $\le \dfrac{a+b+c}{12} = \dfrac{3}{4}$. Kết hợp $4(a+b+c) = 3a + 3b + (a+2c) + (b+2c) \ge 4\sqrt[4]{9ab(a+2c)(b+2c)} \Rightarrow \sqrt{ab(a+2c)(b+2c)} \le 27$. Đạt $\max T = \dfrac{77}{108}$ tại $a = b = c = 3$.

## Bài toán 4 *(HSG tỉnh Lạng Sơn 2016–2017)*

Cho $x, y, z > 0$ thỏa $xyz = 1$. Tìm GTLN của $P = \dfrac{1}{x^2 + 2y^2 + 3} + \dfrac{1}{y^2 + 2z^2 + 3} + \dfrac{1}{z^2 + 2x^2 + 3}$.

- **Cách 1.** Tách $P \le \dfrac{1}{4}\sum \left(\dfrac{1}{x^2 + y^2 + 1} + \dfrac{1}{y^2 + 2}\right)$, chứng minh $\sum \dfrac{1}{x^2 + y^2 + 1} \le 1$ và $\sum \dfrac{1}{y^2 + 2} \le 1$, suy ra $P \le \dfrac{1}{2}$.
- **Cách 2 (Cauchy & đồng nhất thức $xyz = 1$).** Vì $x^2 + 2y^2 + 3 = (x^2 + y^2) + (y^2 + 1) + 2 \ge 2(xy + y + 1)$, cộng vòng và dùng $\dfrac{1}{xy + y + 1} + \dfrac{1}{yz + z + 1} + \dfrac{1}{zx + x + 1} = 1$ (với $xyz = 1$) suy ra $P \le \dfrac{1}{2}$. Đạt tại $x = y = z = 1$.

## Bài toán 5 *(HSG tỉnh Hà Tĩnh 2016–2017)*

Cho $a, b, c > 0$ thỏa $a^5 + b^5 + c^5 = 3$. Tìm GTLN của $P = a^6 b^6 + b^6 c^6 + c^6 a^6$.

- **Cách 1 (Đổi biến $x = a^5, y = b^5, z = c^5$ & BĐT Schur).** Với $x + y + z = 3$, theo Cauchy 5 số $xy\sqrt[5]{xy} \le \dfrac{xy(x + y + 3)}{5}$, cộng lại được $P \le \dfrac{6(xy + yz + zx) - 3xyz}{5}$. Theo Schur $9 + 3xyz \ge 4(xy + yz + zx)$, suy ra $P \le \dfrac{2(xy + yz + zx) + 9}{5} \le 3$.
- **Cách 2 (Giả sử $x = \min(x, y, z) \le 1$).** Từ $a^6 b^6 \le \dfrac{(6 - z)xy}{5}$ suy ra $P \le \dfrac{6x(y+z) + 3yz(2 - x)}{5} \le 3 - \dfrac{3}{20}(x - 1)^2(x + 2) \le 3$. Đạt $\max P = 3$ khi $a = b = c = 1$.

## Bài toán 6 *(Chọn đội tuyển HSG QG tỉnh Hà Nam 2016–2017)*

Cho $a, b, c \ge 0$ (không đồng thời bằng $0$, $a + b + c > 0$). Tìm GTNN của $P = \sqrt{\dfrac{a}{b + c}} + \sqrt{\dfrac{b}{c + a}} + \sqrt{\dfrac{c}{a + b}}$.

- **Cách 1 (Chuẩn hóa $a + b + c = 3$).** Dùng $\sqrt{\dfrac{a}{3 - a}} \ge \dfrac{2}{3}a \Leftrightarrow a(2a - 3)^2 \ge 0$, cộng ba BĐT suy ra $P \ge 2$.
- **Cách 2 (Không chuẩn hóa).** Nếu một số bằng $0$ (ví dụ $a = 0$), theo Cauchy $P = \sqrt{\dfrac{b}{c}} + \sqrt{\dfrac{c}{b}} \ge 2$. Nếu $a, b, c > 0$, theo Cauchy $\sqrt{\dfrac{b+c}{a}\cdot 1} \le \dfrac{a + b + c}{2a} \Rightarrow \sqrt{\dfrac{a}{b+c}} \ge \dfrac{2a}{a+b+c}$; cộng lại được $P \ge 2$.

Vậy $\min P = 2$, đạt khi có một số bằng $0$ và hai số còn lại bằng nhau.
