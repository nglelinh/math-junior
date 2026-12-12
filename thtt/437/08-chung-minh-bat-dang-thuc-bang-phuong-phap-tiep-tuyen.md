---
layout: thtt_article
title: "Chứng minh bất đẳng thức bằng phương pháp tiếp tuyến"
slug: "08-chung-minh-bat-dang-thuc-bang-phuong-phap-tiep-tuyen"
section: "Phương pháp giải toán"
author: "Huỳnh Tấn Châu (GV THPT chuyên Lương Văn Chánh, Phú Yên)"
issue: 437
month: "11"
year: 2013
magazine_pages: "10–12"
pages: "10–12"
lang: vi
permalink: /thtt/437/08-chung-minh-bat-dang-thuc-bang-phuong-phap-tiep-tuyen/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/437/photos/header-phuong-phap-giai-toan.webp' | relative_url }}" alt="Phương pháp giải toán">
</figure>

Ý tưởng chính của phương pháp là sử dụng công thức phương trình (PT) tiếp tuyến của một đồ thị hàm số để tìm một biểu thức trung gian trong các đánh giá bất đẳng thức (BĐT). Đối với một số hàm số, tiếp tuyến tại một điểm nào đó của đồ thị hàm số luôn nằm trên hay nằm dưới đồ thị hàm số. Dựa vào tính chất này, ta thiết lập được một phương pháp thú vị để chứng minh BĐT, đó là phương pháp tiếp tuyến.

Cho hàm số $f(x)$ xác định, liên tục và có đạo hàm trên $K$. Khi đó tiếp tuyến tại một điểm $x_0 \in K$ có PT $y = f'(x_0)(x - x_0) + f(x_0)$ luôn nằm trên (hoặc luôn nằm dưới) đồ thị hàm số $f(x)$, nên $f(x) \le f'(x_0)(x - x_0) + f(x_0)$ (hoặc $f(x) \ge f'(x_0)(x - x_0) + f(x_0)$) với mọi $x \in K$. Từ tính chất này, ta thấy với mọi $x_1, x_2, \dots, x_n \in K$ thì

$$f(x_1) + f(x_2) + \dots + f(x_n) \le f'(x_0)(x_1 + x_2 + \dots + x_n - nx_0) + nf(x_0).$$

Như vậy, nếu một BĐT có dạng "tổng hàm" như ở vế trái của BĐT trên, và có giả thiết $x_1 + x_2 + \dots + x_n = nx_0$ với đẳng thức xảy ra khi tất cả các biến $x_i$ đều bằng nhau và bằng $x_0$, thì có thể hi vọng chứng minh nó bằng phương pháp tiếp tuyến.

**Thí dụ 1.** *Cho bốn số thực không âm $a, b, c, d$ thỏa mãn điều kiện $a + b + c + d = 4$. Chứng minh rằng*

$$\frac{a}{5 + 3a^2} + \frac{b}{5 + 3b^2} + \frac{c}{5 + 3c^2} + \frac{d}{5 + 3d^2} \le \frac{1}{2}.$$

**Lời giải.** Từ giả thiết suy ra $a, b, c, d \in [0; 4]$. PT tiếp tuyến của đồ thị hàm số $f(x) = \dfrac{x}{5 + 3x^2}$ tại $x = 1$ là $y = \dfrac{1}{32}(x + 3)$.

Ta sẽ chứng minh

$$f(x) = \frac{x}{5 + 3x^2} \le \frac{1}{32}(x + 3), \quad \forall x \in [0; 4],$$

bằng cách biến đổi tương đương BĐT này về dạng $(x - 1)^2(x + 5) \ge 0$ (luôn đúng). Từ đó

$$\frac{a}{5 + 3a^2} + \frac{b}{5 + 3b^2} + \frac{c}{5 + 3c^2} + \frac{d}{5 + 3d^2} \le \frac{1}{32}(a + b + c + d + 12) = \frac{1}{2}. \quad \blacksquare$$

**Thí dụ 2.** *(Olympic Pháp, năm 2007)* *Cho $a, b, c, d$ là các số thực dương sao cho $a + b + c + d = 1$. Chứng minh rằng*

$$6(a^3 + b^3 + c^3 + d^3) \ge (a^2 + b^2 + c^2 + d^2) + \frac{1}{8}.$$

**Lời giải.** Từ giả thiết suy ra $a, b, c, d \in (0; 1)$. Đặt $f(x) = 6x^3 - x^2$, với $x \in (0; 1)$. Khi đó BĐT cần chứng minh trở thành

$$f(a) + f(b) + f(c) + f(d) \ge \frac{1}{8}.$$

Ta dự đoán đẳng thức xảy ra khi $a = b = c = d = \dfrac{1}{4}$. PT tiếp tuyến của đồ thị hàm số $f(x)$ tại điểm $x = \dfrac{1}{4}$ là $y = \dfrac{5x - 1}{8}$.

Vẽ đồ thị hàm số thấy tiếp tuyến tại $M$ ở dưới đồ thị hàm số $y = f(x)$ nên ta sẽ chứng minh

$$f(x) \ge \frac{5x - 1}{8} \Leftrightarrow 48x^3 - 8x^2 - 5x + 1 \ge 0.$$

BĐT này đúng vì $48x^3 - 8x^2 - 5x + 1 \ge 0 \Leftrightarrow (4x - 1)^2(3x + 1) \ge 0,\; \forall x \in (0; 1)$.

Do đó

$$f(a) + f(b) + f(c) + f(d) \ge \frac{5a + 5b + 5c + 5d - 4}{8} = \frac{1}{8}.$$

Đẳng thức xảy ra khi $a = b = c = d = \dfrac{1}{4}$. $\blacksquare$

**Thí dụ 3.** *(Olympic Trung Quốc, năm 2006)* *Cho $a, b, c$ là các số thực dương và $a + b + c = 3$. Chứng minh rằng*

$$\frac{a^2 + 9}{2a^2 + (b + c)^2} + \frac{b^2 + 9}{2b^2 + (c + a)^2} + \frac{c^2 + 9}{2c^2 + (a + b)^2} \le 5.$$

**Lời giải.** Biến đổi BĐT cần chứng minh thành

$$\frac{a^2 + 9}{2a^2 + (3 - a)^2} + \frac{b^2 + 9}{2b^2 + (3 - b)^2} + \frac{c^2 + 9}{2c^2 + (3 - c)^2} \le 5.$$

PT tiếp tuyến của đồ thị hàm số $f(x) = \dfrac{x^2 + 9}{2x^2 + (3 - x)^2}$ tại $x = 1$ là $y = \dfrac{x + 4}{3}$.

Ta sẽ chứng minh

$$\frac{x^2 + 9}{2x^2 + (3 - x)^2} \le \frac{x + 4}{3}, \quad \forall x \in (0; 3). \tag{1}$$

Thật vậy, ta có

$$\frac{x^2 + 9}{2x^2 + (3 - x)^2} = \frac{1}{3} + \frac{2x + 6}{3(x - 1)^2 + 6} \le \frac{1}{3} + \frac{2x + 6}{6} = \frac{x + 4}{3}, \quad \forall x \in (0; 3).$$

Vậy BĐT (1) đúng. Sử dụng kết quả (1), ta có

$$\frac{a^2 + 9}{2a^2 + (3 - a)^2} + \frac{b^2 + 9}{2b^2 + (3 - b)^2} + \frac{c^2 + 9}{2c^2 + (3 - c)^2} \le \frac{a + 4}{3} + \frac{b + 4}{3} + \frac{c + 4}{3} = 5.$$

Đẳng thức xảy ra khi $a = b = c = 1$. $\blacksquare$

**Thí dụ 4.** *(Olympic Hoa Kì, năm 2003)* *Cho $a, b, c$ là các số thực dương. Chứng minh rằng*

$$\frac{(2a + b + c)^2}{2a^2 + (b + c)^2} + \frac{(2b + c + a)^2}{2b^2 + (c + a)^2} + \frac{(2c + a + b)^2}{2c^2 + (a + b)^2} \le 8.$$

**Lời giải.** Vế trái của BĐT là các biểu thức cùng bậc. Không mất tổng quát, giả sử rằng $a + b + c = 1$. Khi đó BĐT cần chứng minh trở thành

$$\frac{(a + 1)^2}{2a^2 + (1 - a)^2} + \frac{(b + 1)^2}{2b^2 + (1 - b)^2} + \frac{(c + 1)^2}{2c^2 + (1 - c)^2} \le 8.$$

Từ giả thiết suy ra $a, b, c \in (0; 1)$. Đặt $f(x) = \dfrac{(x + 1)^2}{2x^2 + (1 - x)^2} = \dfrac{x^2 + 2x + 1}{3x^2 - 2x + 1}$, với $x \in (0; 1)$. Khi đó BĐT cần chứng minh trở thành $f(a) + f(b) + f(c) \le 8$.

Ta dự đoán BĐT đã cho trở thành đẳng thức khi $a = b = c = \dfrac{1}{3}$. PT tiếp tuyến của đồ thị hàm số $f(x)$ tại $x = \dfrac{1}{3}$ là $y = \dfrac{12x + 4}{3}$.

Đồ thị hàm số $y = f(x)$ ở dưới tiếp tuyến nên ta sẽ chứng minh

$$\frac{x^2 + 2x + 1}{3x^2 - 2x + 1} \le \frac{12x + 4}{3}, \quad \forall x \in (0; 1)$$

$$\Leftrightarrow 36x^3 - 15x^2 - 2x + 1 \ge 0 \Leftrightarrow (3x - 1)^2(4x + 1) \ge 0, \quad \forall x \in (0; 1).$$

BĐT này luôn đúng. Vậy $f(a) + f(b) + f(c) \le \dfrac{12(a + b + c) + 12}{3} = 8$. $\blacksquare$

**Thí dụ 5.** *(Olympic Nhật Bản, năm 1997)* *Cho $a, b, c$ là các số thực dương. Chứng minh rằng*

$$\frac{(b + c - a)^2}{(b + c)^2 + a^2} + \frac{(c + a - b)^2}{(c + a)^2 + b^2} + \frac{(a + b - c)^2}{(a + b)^2 + c^2} \ge \frac{3}{5}.$$

**Lời giải.** Biến đổi BĐT cần chứng minh thành

$$\frac{(b + c - a)^2}{(b + c)^2 + a^2} - 1 + \frac{(c + a - b)^2}{(c + a)^2 + b^2} - 1 + \frac{(a + b - c)^2}{(a + b)^2 + c^2} - 1 \ge -\frac{12}{5}$$

$$\Leftrightarrow \frac{(b + c)a}{(b + c)^2 + a^2} + \frac{(c + a)b}{(c + a)^2 + b^2} + \frac{(a + b)c}{(a + b)^2 + c^2} \le \frac{6}{5}.$$

Các phân thức ở vế trái có tử số và mẫu số đồng bậc, không mất tổng quát, giả sử $a + b + c = 3$. BĐT viết lại dưới dạng

$$\frac{(3 - a)a}{a^2 + (3 - a)^2} + \frac{(3 - b)b}{b^2 + (3 - b)^2} + \frac{(3 - c)c}{c^2 + (3 - c)^2} \le \frac{6}{5}. \tag{1}$$

Do $\dfrac{2(3 - a)a}{a^2 + (3 - a)^2} = \dfrac{9}{2a^2 - 6a + 9} - 1$, nên BĐT (1) trở thành

$$\frac{1}{2a^2 - 6a + 9} + \frac{1}{2b^2 - 6b + 9} + \frac{1}{2c^2 - 6c + 9} \le \frac{3}{5}. \tag{2}$$

PT tiếp tuyến tại điểm $x = 1$ của đồ thị hàm số $f(x) = \dfrac{1}{2x^2 - 6x + 9}$ là $y = \dfrac{2x + 3}{25}$.

Ta đi chứng minh

$$\frac{1}{2x^2 - 6x + 9} \le \frac{2x + 3}{25}, \quad \forall x \in (0; 3) \tag{3}$$

$$\Leftrightarrow 2(x^3 + x^3 + 1 - 3x^2) \ge 0, \quad \forall x \in (0; 3).$$

Theo BĐT Cauchy thì bất đẳng thức trên đúng. Áp dụng BĐT (3) ta được

$$f(a) + f(b) + f(c) \le \frac{(2a + 3) + (2b + 3) + (2c + 3)}{25} = \frac{3}{5}.$$

Đẳng thức xảy ra khi $a = b = c$. $\blacksquare$

**Thí dụ 6.** *Cho $a, b, c$ là độ dài ba cạnh của một tam giác. Chứng minh rằng*

$$\frac{1}{a} + \frac{1}{b} + \frac{1}{c} + \frac{9}{a + b + c} \ge 4\left(\frac{1}{a + b} + \frac{1}{b + c} + \frac{1}{c + a}\right).$$

**Lời giải.** Vai trò $a, b, c$ như nhau, không mất tính tổng quát, giả sử $a + b + c = 1$. Vì $a, b, c$ là độ dài ba cạnh của một tam giác nên $a, b, c \in \left(0;\, \dfrac{1}{2}\right)$. BĐT cần chứng minh trở thành

$$\left(\frac{4}{1 - a} - \frac{1}{a}\right) + \left(\frac{4}{1 - b} - \frac{1}{b}\right) + \left(\frac{4}{1 - c} - \frac{1}{c}\right) \le 9 \Leftrightarrow f(a) + f(b) + f(c) \le 9,$$

với $f(x) = \dfrac{4}{1 - x} - \dfrac{1}{x} = \dfrac{5x - 1}{x - x^2},\; x \in \left(0;\, \dfrac{1}{2}\right)$.

Dự đoán được BĐT cần chứng minh trở thành đẳng thức khi $a = b = c = \dfrac{1}{3}$. PT tiếp tuyến của đồ thị hàm số $f(x)$ tại điểm $M\left(\dfrac{1}{3}; 3\right)$ là $y = 18x - 3$. Ta sẽ chứng minh

$$f(x) = \frac{5x - 1}{x - x^2} \le 18x - 3, \quad \forall x \in \left(0;\, \frac{1}{2}\right)$$

$$\Leftrightarrow (3x - 1)^2(2x - 1) \le 0, \quad \forall x \in \left(0;\, \frac{1}{2}\right)$$

luôn đúng. Do đó

$$f(a) + f(b) + f(c) \le 18(a + b + c) - 9 = 9.$$

Đẳng thức xảy ra khi $a = b = c$. $\blacksquare$

## BÀI TẬP

**1.** *(Olympic Bulgarian, năm 2004)* Cho $a > 0,\; b > 0,\; c > 0$ và $a + b + c = 1$. Chứng minh rằng

$$\frac{9}{10} \le \frac{a}{1 + bc} + \frac{b}{1 + ca} + \frac{c}{1 + ab} < 1.$$

**2.** *(Olympic Russia, năm 2002)* Cho $a > 0,\; b > 0,\; c > 0$ thỏa mãn $a + b + c = 3$. Chứng minh rằng

$$\sqrt{a} + \sqrt{b} + \sqrt{c} \ge ab + bc + ca.$$

**3.** Cho $a > 0,\; b > 0,\; c > 0$ và $a + b + c = 3$. Chứng minh rằng

$$\frac{1}{9 - ab} + \frac{1}{9 - bc} + \frac{1}{9 - ca} \le \frac{3}{8}.$$

**4.** *(Olympic Albania, năm 2002)* Cho $a > 0,\; b > 0,\; c > 0$. Chứng minh rằng

$$\frac{1 + \sqrt{3}}{3\sqrt{3}}(a^2 + b^2 + c^2)\left(\frac{1}{a} + \frac{1}{b} + \frac{1}{c}\right) \ge a + b + c + \sqrt{a^2 + b^2 + c^2}.$$

**5.** Cho $a, b, c$ là các số lớn hơn $-\dfrac{3}{4}$ và $a + b + c = 1$. Chứng minh rằng

$$\frac{a}{a^2 + 1} + \frac{b}{b^2 + 1} + \frac{c}{c^2 + 1} \le \frac{9}{10}.$$

**6.** Cho $a, b, c, d$ là các số dương và $a + b + c + d = 4$. Chứng minh rằng

$$\left(\frac{a}{a + 2}\right)^3 + \left(\frac{b}{b + 2}\right)^3 + \left(\frac{c}{c + 2}\right)^3 + \left(\frac{d}{d + 2}\right)^3 \ge \frac{4}{27}.$$

**7.** Cho $a, b, c$ là các số không âm thỏa mãn $a + b + c > 0$. Chứng minh rằng

a) $\dfrac{a^2}{5a^2 + (b + c)^2} + \dfrac{b^2}{5b^2 + (c + a)^2} + \dfrac{c^2}{5c^2 + (a + b)^2} \le \dfrac{1}{3}$;

b) $\dfrac{1}{2} \le \dfrac{a^2}{2a^2 + (b + c)^2} + \dfrac{b^2}{2b^2 + (c + a)^2} + \dfrac{c^2}{2c^2 + (a + b)^2} \le \dfrac{2}{3}$.
