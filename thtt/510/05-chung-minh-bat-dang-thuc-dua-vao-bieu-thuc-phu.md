---
layout: thtt_article
title: "Chứng minh bất đẳng thức dựa vào biểu thức phụ"
slug: 05-chung-minh-bat-dang-thuc-dua-vao-bieu-thuc-phu
section: "Phương pháp giải toán"
author: "Ngô Văn Thái (Tổ 34, phường Hoàng Diệu, TP. Thái Bình)"
issue: 510
month: "12"
year: 2019
magazine_pages: "11–16"
pages: [13, 14, 15, 16, 17, 18]
lang: vi
permalink: /thtt/510/chung-minh-bat-dang-thuc-dua-vao-bieu-thuc-phu/
---

<figure class="thtt-fig">
<img src="{{ '/public/thtt/510/photos/header-phuong-phap-giai-toan.webp' | relative_url }}" alt="Mục Phương pháp giải toán">
</figure>

Với nhiều bất đẳng thức dạng tổng phân thức cồng kềnh, việc chọn thêm một hoặc nhiều biểu thức phụ $Q$ có cùng mẫu thức với biểu thức cần đánh giá $P$ sao cho $P + Q$ rút gọn thành đa thức đơn giản (hoặc biểu thức dễ đánh giá) giúp lời giải trở nên gọn gàng và tự nhiên. Quy trình gồm ba bước: (1) Xây dựng biểu thức phụ $Q$; (2) Đánh giá $P + Q$; (3) Đánh giá $Q$, từ đó suy ra đánh giá cho $P$.

## Các thí dụ minh họa

**Thí dụ 1.** *Với $a, b, c > 0$, chứng minh $\dfrac{a^2}{a + b} + \dfrac{b^2}{b + c} + \dfrac{c^2}{c + a} \ge \dfrac{a + b + c}{2} \ge \dfrac{ab}{a + b} + \dfrac{bc}{b + c} + \dfrac{ca}{c + a}$.*

*Lời giải.* Đặt $P = \sum \dfrac{a^2}{a + b}$ và $Q = \sum \dfrac{ab}{a + b}$. Ta có $P + Q = a + b + c$. Theo BĐT Cauchy, $Q \le \sum \dfrac{(a + b)^2}{4(a + b)} = \dfrac{a + b + c}{2}$. Suy ra $P \ge \dfrac{a + b + c}{2} \ge Q$. Đẳng thức khi $a = b = c$.

**Thí dụ 2.** *Với $a, b, c > 0$, chứng minh $\dfrac{a^3}{a^2 + b^2} + \dfrac{b^3}{b^2 + c^2} + \dfrac{c^3}{c^2 + a^2} \ge \dfrac{a + b + c}{2}$.*

*Lời giải.* Đặt $Q = \sum \dfrac{ab^2}{a^2 + b^2}$. Ta có $P + Q = a + b + c$ và theo Cauchy, $Q \le \sum \dfrac{ab^2}{2ab} = \dfrac{a + b + c}{2}$, suy ra $P \ge \dfrac{a + b + c}{2}$. Đẳng thức khi $a = b = c$.

**Thí dụ 3.** *Với $a, b, c > 0$, chứng minh $\dfrac{a^3}{a + b} + \dfrac{b^3}{b + c} + \dfrac{c^3}{c + a} \ge \dfrac{(a + b + c)^2}{6}$.*

*Lời giải.* Đặt $Q = \sum \dfrac{a^2 b}{a + b}$. Khi đó $P + Q = a^2 + b^2 + c^2$ và $Q \le \sum \dfrac{a(a + b)^2}{4(a + b)} = \dfrac{a^2 + b^2 + c^2 + ab + bc + ca}{4} \le \dfrac{a^2 + b^2 + c^2}{2}$. Suy ra $P \ge \dfrac{a^2 + b^2 + c^2}{2} \ge \dfrac{(a + b + c)^2}{6}$.

**Thí dụ 4.** *Với $a, b, c > 0$, chứng minh $\sum_{\text{cyc}} \dfrac{a^4}{(a^2 + b^2)(a + b)} \ge \dfrac{a + b + c}{4}$.*

*Lời giải.* Chọn $Q = \sum \dfrac{a^2 b^2}{(a^2 + b^2)(a + b)}$. Theo Thí dụ 1, $P + Q = \sum \dfrac{a^2}{a + b} \ge \dfrac{a + b + c}{2}$, còn $Q \le \sum \dfrac{ab}{2(a + b)} \le \dfrac{a + b + c}{4}$, suy ra $P \ge \dfrac{a + b + c}{4}$.

**Thí dụ 5.** *Với $a, b, c > 0$, chứng minh*

$$\sum_{\text{cyc}} \frac{a^5}{a^4 + ab(a^2 + b^2) + b^4 + a^2 b^2} \ge \frac{1}{5}(a + b + c).$$

*Lời giải.* Đặt hai biểu thức phụ $Q_1 = \sum \dfrac{b^5}{a^4 + ab(a^2 + b^2) + b^4 + a^2 b^2}$ và $Q_2 = \sum \dfrac{a^2 b(a^2 + b^2) + ab^4 + a^3 b^2}{a^4 + ab(a^2 + b^2) + b^4 + a^2 b^2}$. Ta có $P = Q_1,\; P + Q_2 = a + b + c$. Xét $4P - Q_2 = 2(P + Q_1) - Q_2$, tử số mỗi phân thức đều phân tích được thành $(a - b)^2(a + b)(2a^2 + 2b^2 + ab) \ge 0$, nên $4P \ge Q_2 \Rightarrow 5P \ge P + Q_2 = a + b + c$.

**Thí dụ 6.** *Với $x, y, z > 0$ và $\alpha \ge 3$, chứng minh $\sum_{\text{cyc}} \dfrac{x^\alpha}{x^2 + xy + y^2} \ge \dfrac{x^{\alpha - 2} + y^{\alpha - 2} + z^{\alpha - 2}}{3}$.*

*Lời giải.* Chọn $Q = \sum \dfrac{x^{\alpha - 2} y^2}{x^2 + xy + y^2}$. Áp dụng Cauchy ở mẫu ta được $P + Q \ge \dfrac{2}{3}(x^{\alpha - 2} + y^{\alpha - 2} + z^{\alpha - 2})$ và $Q \le \dfrac{1}{3}(x^{\alpha - 3} y + y^{\alpha - 3} z + z^{\alpha - 3} x) \le \dfrac{1}{3}(x^{\alpha - 2} + y^{\alpha - 2} + z^{\alpha - 2})$ (theo BĐT hoán vị). Suy ra đpcm.

**Thí dụ 7 (Bất đẳng thức Shapiro).** *Với $a, b, c, d > 0$, chứng minh $\dfrac{a}{b + c} + \dfrac{b}{c + d} + \dfrac{c}{d + a} + \dfrac{d}{a + b} \ge 2$.*

*Lời giải.* Chọn $Q_1 = \sum \dfrac{b}{b + c}$ và $Q_2 = \sum \dfrac{c}{b + c}$. Ta có $Q_1 + Q_2 = 4$ và theo Cauchy, $P + Q_1 \ge 4 \Rightarrow P \ge Q_2$. Mặt khác theo Cauchy–Schwarz: $P + Q_2 = \sum \dfrac{(a + c)^2}{(a + c)(b + c)} \ge \dfrac{4(a + b + c + d)^2}{(a + b + c + d)^2} = 4$. Vậy $P \ge 2$.

**Thí dụ 8.** *Với $a_1, \dots, a_n > 0\; (n \ge 3)$, chứng minh $\sum_{i=1}^n \dfrac{(a_i + a_{i+1})a_i^3}{a_i^2 + a_i a_{i+1} + a_{i+1}^2} \ge \dfrac{2}{3}\sum_{i=1}^n a_i^2$ (với $a_{n+1} = a_1$).*

*Lời giải.* Chọn $Q = \sum \dfrac{a_i^2 a_{i+1}^2}{a_i^2 + a_i a_{i+1} + a_{i+1}^2}$. Ta có $P + Q = \sum a_i^2$ và $Q \le \dfrac{1}{3}\sum a_i a_{i+1} \le \dfrac{1}{3}\sum a_i^2$, suy ra $P \ge \dfrac{2}{3}\sum a_i^2$.

**Thí dụ 9 (APMO 1991).** *Cho $a_i, b_i > 0$ thỏa mãn $\sum_{i=1}^n a_i = \sum_{i=1}^n b_i$. Chứng minh $\sum_{i=1}^n \dfrac{a_i^2}{a_i + b_i} \ge \dfrac{1}{2}\sum_{i=1}^n a_i$.*

*Lời giải.* Chọn $Q = \sum \dfrac{a_i b_i}{a_i + b_i}$. Có $P + Q = \sum a_i$ và $Q \le \sum \dfrac{a_i + b_i}{4} = \dfrac{1}{2}\sum a_i$, suy ra đpcm.

**Thí dụ 10 (TH&TT, T3/237).** *Với $x_1, \dots, x_n > 0\; (n \ge 3)$, chứng minh*

$$\sum_{i=1}^n \frac{x_i}{x_{i-1} + x_{i+1}} \ge \frac{n}{2}\left[2\sqrt[n]{\frac{(x_1 + x_2)(x_2 + x_3)\cdots(x_n + x_1)}{(x_n + x_2)(x_1 + x_3)\cdots(x_{n-1} + x_1)}} - 1\right].$$

*Lời giải.* Chọn $Q_1 = \sum \dfrac{x_{i-1}}{x_{i-1} + x_{i+1}}$ và $Q_2 = \sum \dfrac{x_{i+1}}{x_{i-1} + x_{i+1}}$. Có $Q_1 + Q_2 = n$; áp dụng Cauchy cho $P + Q_1$ và $P + Q_2$ rồi cộng lại ta thu được bất đẳng thức cần chứng minh.

**Thí dụ 11.** *Với $a_1, \dots, a_n > 0\; (n \ge 3)$, chứng minh*

$$\sum_{i=1}^n \frac{a_i}{a_{i+1} + a_{i+2}} \ge \frac{n}{2}\sqrt[n]{\frac{\prod_{i=1}^n (a_i + a_{i+2})}{\prod_{i=1}^n (a_{i+1} + a_{i+2})}}.$$

*Lời giải.* Đặt $Q_1 = \sum \dfrac{a_{i+1}}{a_{i+1} + a_{i+2}},\; Q_2 = \sum \dfrac{a_{i+2}}{a_{i+1} + a_{i+2}}$. Theo Cauchy, $P + Q_1 \ge n = Q_1 + Q_2 \Rightarrow P \ge Q_2$, và $P + Q_2 \ge n\sqrt[n]{\dfrac{\prod (a_i + a_{i+2})}{\prod (a_{i+1} + a_{i+2})}}$, từ đó suy ra đpcm.

**Thí dụ 12 (Olympic Poland 2001).** *Cho $n \ge 3$ và $x_1, \dots, x_n > 0$. Chứng minh ít nhất một trong hai bất đẳng thức sau đúng:*

$$\sum_{i=1}^n \frac{x_i}{x_{i+1} + x_{i+2}} \ge \frac{n}{2};\qquad \sum_{i=1}^n \frac{x_i}{x_{i-1} + x_{i-2}} \ge \frac{n}{2}.$$

*Lời giải.* Đặt hai vế trái là $P_1, P_2$, và $Q_1 = \sum \dfrac{x_{i+1}}{x_{i+1} + x_{i+2}},\; Q_2 = \sum \dfrac{x_{i+2}}{x_{i+1} + x_{i+2}} = \sum \dfrac{x_{i-1}}{x_{i-1} + x_{i-2}}$. Khi đó $Q_1 + Q_2 = n$ và theo Cauchy, $(P_1 + Q_1) + (P_2 + Q_2) \ge 2n \Rightarrow P_1 + P_2 \ge n$, suy ra đpcm.

**Thí dụ 13 (TH&TT, số 12/1999).** *Với $x_1, \dots, x_n > 0\; (n \ge 3)$, chứng minh*

$$\sum_{i=1}^n \frac{x_i}{x_{i+1} + x_{i+2}} \ge \frac{3n}{4} - \frac{1}{4}\sum_{i=1}^n \frac{x_{i+1}}{x_i}.$$

*Lời giải.* Chọn $Q_1 = \sum \dfrac{x_{i+1}}{x_{i+1} + x_{i+2}},\; Q_2 = \sum \dfrac{x_{i+2}}{x_{i+1} + x_{i+2}}$ và $Q_3 = \sum \left(\dfrac{x_i + x_{i+1}}{2x_i} + \dfrac{2x_{i+1}}{x_i + x_{i+1}}\right) \ge 2n$. Ta có $P \ge Q_2$ và $Q_3 = \dfrac{n}{2} + \dfrac{1}{2}\sum \dfrac{x_{i+1}}{x_i} + 2Q_2 \ge 2n$, suy ra $P \ge Q_2 \ge \dfrac{3n}{4} - \dfrac{1}{4}\sum \dfrac{x_{i+1}}{x_i}$.

**Thí dụ 14.** *Với $a_1, \dots, a_n > 0\; (n \ge 3)$ và $\alpha \ge \dfrac{3}{2}$, chứng minh $\sum_{i=1}^n \dfrac{a_i^\alpha}{a_i + a_{i+1}} \ge \dfrac{1}{2}\sum_{i=1}^n a_i^{\alpha - 1}$.*

*Lời giải.* Chọn $Q = \sum \dfrac{a_i^{\alpha - 1} a_{i+1}}{a_i + a_{i+1}}$. Có $P + Q = \sum a_i^{\alpha - 1}$ và $Q \le \dfrac{1}{2}\sum a_i^{\alpha - 3/2} a_{i+1}^{1/2} \le \dfrac{1}{2}\sum a_i^{\alpha - 1}$ (theo BĐT hoán vị), suy ra đpcm.

## BÀI TẬP

1. Với $a, b, c > 0$, chứng minh $\sum_{\text{cyc}} \dfrac{(a + b)a^3}{a^2 + ab + b^2} \ge \dfrac{2(a + b + c)^2}{9}$.
2. Với $x, y, z > 0$, chứng minh $\sum_{\text{cyc}} \dfrac{x^3}{x^2 + xy + y^2} \ge \dfrac{x + y + z}{3}$.
3. Với $a, b, c > 0$ và $n \ge 2$, chứng minh $\sum_{\text{cyc}} \dfrac{a^n}{a + b} \ge \dfrac{(a + b + c)^{n - 1}}{2 \cdot 3^{n - 1}}$.
4. *(IMO Shortlist 1990)* Với $a, b, c, d > 0$ thỏa $ab + bc + cd + da = 1$, chứng minh $\sum_{\text{cyc}} \dfrac{a^3}{b + c + d} \ge \dfrac{1}{3}$.
5. *(Russia 1990)* Cho $a_i > 0$ và $\sum_{i=1}^n a_i = 1$. Chứng minh $\sum_{i=1}^n \dfrac{a_i^2}{a_i + a_{i+1}} \ge \dfrac{1}{2}$ (với $a_{n+1} = a_1$).
6. *(TH&TT, T6/246)* Cho $M = \sum_{i=1}^n \dfrac{x_i}{x_{i+1} + x_{i+2}}$ và $N = \sum_{i=1}^n \dfrac{x_i}{x_{i-1} + x_{i+1}}$ với $x_i > 0$. Chứng minh $\max(M, N) \ge \dfrac{n}{2}$.
7. *(Bất đẳng thức Nesbitt suy rộng)* Với $a_1 \le a_2 \le \dots \le a_n$ (hoặc ngược lại) dương, $n \ge 3$, chứng minh $\sum_{i=1}^n \dfrac{a_i}{a_{i+1} + a_{i+2}} \ge \dfrac{n}{2}$.
8. *(TH&TT, T3/278)* Với $x_1, \dots, x_n > 0\; (n \ge 3)$, chứng minh $\sum_{i=1}^n \dfrac{x_i^2 + x_{i+1} x_{i+2}}{x_i(x_{i+1} + x_{i+2})} \ge n$.
9. *(Saint Petersburg 2000)* Với $0 < x_1 \le \dots \le x_n\; (n \ge 3)$, chứng minh $\sum_{i=1}^n \dfrac{x_{i-1} x_i}{x_{i+1}} \ge \sum_{i=1}^n x_i$.
10. Với $0 < x_1 \le \dots \le x_n\; (n \ge 3)$ và $k \ge r \ge 0$, chứng minh $\sum_{i=1}^n \dfrac{x_{i-1}^k}{x_{i+1}^{k - r}} \ge \sum_{i=1}^n x_i^r$.
11. Với $x_1, \dots, x_n > 0\; (n \ge 3)$ và $\alpha \ge \dfrac{3}{2}$, chứng minh $\sum_{i=1}^n \dfrac{x_i^\alpha}{x_i + \sqrt{x_i x_{i+1}} + x_{i+1}} \ge \dfrac{1}{3}\sum_{i=1}^n x_i^{\alpha - 1}$.
12. Với $a_1, \dots, a_n > 0$ đơn điệu và $\alpha \ge \dfrac{3}{2}$, chứng minh $\sum_{i=1}^n \dfrac{a_i^\alpha}{a_{i+1} + a_{i+2}} \ge \dfrac{1}{2}\sum_{i=1}^n a_i^{\alpha - 1}$.
