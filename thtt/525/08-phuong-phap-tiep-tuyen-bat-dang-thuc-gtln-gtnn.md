---
layout: thtt_article
title: "Bàn thêm về phương pháp tiếp tuyến trong chứng minh bất đẳng thức và tìm giá trị lớn nhất, giá trị nhỏ nhất"
slug: "08-phuong-phap-tiep-tuyen-bat-dang-thuc-gtln-gtnn"
section: "Phương pháp giải toán"
author: "Phan Quang Sơn (GV THPT Khoái Châu, Hưng Yên)"
issue: 525
month: 3
year: 2021
magazine_pages: "33–42"
pages: "33–42"
lang: vi
permalink: /thtt/525/08-phuong-phap-tiep-tuyen-bat-dang-thuc-gtln-gtnn/
---

<figure class="thtt-fig thtt-sec-banner">
  <img src="{{ '/public/thtt/525/photos/sec-ppgt.webp' | relative_url }}" alt="Phương pháp giải toán">
</figure>

Trong những số báo trước độc giả đã được giới thiệu về phương pháp tiếp tuyến để chứng minh bất đẳng thức. Trong bài viết này chúng tôi đưa ra một số dạng toán mở rộng có thể vận dụng phương pháp tiếp tuyến.

## I. Các biến "rời" nhau

Đây là mức độ đơn giản nhất của phương pháp tiếp tuyến: ta nhóm các biểu thức cùng biến lại với nhau (cô lập các biến) để tìm hàm đặc trưng.

**Thí dụ 1.** *Cho $a, b, c \in \mathbb{R},\ a + b + c = 3$, tìm giá trị nhỏ nhất của biểu thức*
$$P = a^4 + b^4 + c^4 - 3(a^3 + b^3 + c^3) + 5(a^2 + b^2 + c^2).$$

**Lời giải.** Ta có $P = f(a) + f(b) + f(c)$ với $f(x) = x^4 - 3x^3 + 5x^2$. Phương trình tiếp tuyến tại $x = 1$ là $y = 5x - 2$. Ta chứng minh $f(x) \ge 5x - 2\ (*),\ \forall x \in \mathbb{R}$:
$$(*) \Leftrightarrow x^4 - 3x^3 + 5x^2 - 5x + 2 \ge 0 \Leftrightarrow (x - 1)^2(x^2 - x + 2) \ge 0 \quad (\text{đúng } \forall x \in \mathbb{R}).$$
Áp dụng $(*)$ cho $a, b, c$ rồi cộng lại: $P \ge 5(a + b + c) - 6 = 9$. Vậy $\min P = 9$ đạt tại $a = b = c = 1$.

**Thí dụ 2.** *Cho $a, b, c \in \mathbb{R},\ a + b + c = 3$, tìm giá trị nhỏ nhất của biểu thức*
$$P = \sqrt[3]{2a^2 + 6} + \sqrt[3]{2b^2 + 6} + \sqrt[3]{2c^2 + 6}.$$

**Lời giải.** Xét $f(x) = \sqrt[3]{2x^2 + 6}$. Tiếp tuyến tại $x = 1$ là $y = \dfrac{x + 5}{3}$. Xét BĐT:
$$f(x) \ge \frac{x + 5}{3} \Leftrightarrow 27(2x^2 + 6) \ge x^3 + 15x^2 + 75x + 125 \Leftrightarrow (x - 37)(x - 1)^2 \le 0 \Leftrightarrow x \le 37.$$
- Nếu có ít nhất một số lớn hơn $37$, giả sử $a > 37$, thì $P > \sqrt[3]{2\cdot 37^2 + 6} + 2\sqrt[3]{6} = 14 + 2\sqrt[3]{6} > 6$.
- Nếu cả $a, b, c \le 37$, áp dụng BĐT trên cho $a, b, c$ ta được $P \ge \dfrac{a + b + c + 15}{3} = 6$.

So sánh hai trường hợp ta được $\min P = 6$ đạt khi $a = b = c = 1$.

**Thí dụ 3.** *Cho $a, b, c \in \mathbb{R}$ và $a + b + c = 3$. Tìm giá trị nhỏ nhất của biểu thức*
$$P = \frac{2a^2 + 1}{\sqrt{a^2 - a + 4}} + \frac{2b^2 + 1}{\sqrt{b^2 - b + 4}} + \frac{2c^2 + 1}{\sqrt{c^2 - c + 4}}.$$

**Lời giải.** Xét $f(x) = \dfrac{2x^2 + 1}{\sqrt{x^2 - x + 4}}$. Tiếp tuyến tại $x = 1$ là $y = \dfrac{29x - 5}{16}$. Xét $f(x) \ge \dfrac{29x - 5}{16}\ (*)$:
- Với $x \le \dfrac{5}{29}$: $(*)$ luôn đúng.
- Với $x > \dfrac{5}{29}$: $(*) \Leftrightarrow (x - 1)^2(183x^2 + 1497x + 156) \ge 0$, luôn đúng.

Áp dụng $(*)$ cho $a, b, c$ ta có $P \ge \dfrac{29(a + b + c) - 15}{16} = \dfrac{9}{2}$. Vậy $\min P = \dfrac{9}{2}$ đạt khi $a = b = c = 1$.

**Thí dụ 4 (HSG TP. Hồ Chí Minh 2010).** *Cho $a, b, c > 0,\ a + b + c = 1$. Tìm giá trị lớn nhất của*
$$P = \frac{(4a + b + c)^2}{5a^2 + (b + c)^2} + \frac{(4b + a + c)^2}{5b^2 + (a + c)^2} + \frac{(4c + b + a)^2}{5c^2 + (b + a)^2}.$$

**Lời giải.** Thay $b + c = 1 - a$, ta được $P = f(a) + f(b) + f(c)$ với $f(x) = \dfrac{9x^2 + 6x + 1}{6x^2 - 2x + 1}$. Tiếp tuyến tại $x = \dfrac{1}{3}$ là $y = 4x + \dfrac{8}{3}$. Xét $f(x) \le 4x + \dfrac{8}{3}\ (*)$:
$$(*) \Leftrightarrow 72x^3 - 3x^2 - 22x + 5 \ge 0 \Leftrightarrow (3x - 1)^2(8x + 5) \ge 0 \quad (\text{đúng } \forall x > 0).$$
Cộng lại cho $a, b, c$: $P \le 4(a + b + c) + 8 = 12$. Vậy $\max P = 12$ khi $a = b = c = \dfrac{1}{3}$.

**Thí dụ 5.** *Chứng minh rằng với mọi $\triangle ABC$ thì $\sin A + \sin B + \sin C \le \dfrac{3\sqrt{3}}{2}$.*

**Lời giải.** Xét $f(x) = \sin x$ trên $(0; \pi)$. Tiếp tuyến tại $x = \dfrac{\pi}{3}$ là $y = \dfrac{1}{2}x - \dfrac{\pi}{6} + \dfrac{\sqrt{3}}{2}$. Khảo sát hàm $g(x) = \sin x - \dfrac{1}{2}x + \dfrac{\pi}{6}$ trên $(0; \pi)$ có $g'(x) = \cos x - \dfrac{1}{2} = 0 \Leftrightarrow x = \dfrac{\pi}{3}$ nên $g(x) \le g\left(\dfrac{\pi}{3}\right) = \dfrac{\sqrt{3}}{2}$. Cộng ba BĐT cho $A, B, C$ ta được $\sin A + \sin B + \sin C \le \dfrac{1}{2}\pi - \dfrac{\pi}{2} + \dfrac{3\sqrt{3}}{2} = \dfrac{3\sqrt{3}}{2}$. Đẳng thức khi $A = B = C = \dfrac{\pi}{3}$.

**Thí dụ 6.** *Chứng minh rằng với mọi $\triangle ABC$ ta có:*
$$\cos\frac{A}{2} + \cos\frac{B}{2} + \cos\frac{C}{2} + \frac{1}{\cos\frac{A}{2}} + \frac{1}{\cos\frac{B}{2}} + \frac{1}{\cos\frac{C}{2}} \ge \frac{7\sqrt{3}}{2}.$$

**Lời giải.** Xét $f(x) = \cos x + \dfrac{1}{\cos x}$ trên $\left(0; \dfrac{\pi}{2}\right)$. Tiếp tuyến tại $x = \dfrac{\pi}{6}$ cho BĐT:
$$\cos x + \frac{1}{\cos x} \ge \frac{1}{6}\left(x - \frac{\pi}{6}\right) + \frac{\sqrt{3}}{2} + \frac{2}{\sqrt{3}}.$$
Áp dụng cho $x = \dfrac{A}{2}, \dfrac{B}{2}, \dfrac{C}{2}$ rồi cộng vế theo vế suy ra đpcm.

**Thí dụ 7 (ĐH khối A 2003).** *Cho $x, y, z > 0,\ x + y + z \le 1$. Chứng minh rằng*
$$\sqrt{x^2 + \frac{1}{x^2}} + \sqrt{y^2 + \frac{1}{y^2}} + \sqrt{z^2 + \frac{1}{z^2}} \ge \sqrt{82}.$$

**Lời giải.** Xét $f(t) = \sqrt{t^2 + \dfrac{1}{t^2}}$ trên $(0; 1)$. Tiếp tuyến tại $t = \dfrac{1}{3}$ là $y = -\dfrac{80}{\sqrt{82}}\left(t - \dfrac{1}{3}\right) + \dfrac{\sqrt{82}}{3}$. Khảo sát hàm $h(t) = \sqrt{t^2 + \dfrac{1}{t^2}} + \dfrac{80}{\sqrt{82}}\left(t - \dfrac{1}{3}\right)$ có $h'(t) = 0 \Leftrightarrow t = \dfrac{1}{3}$ và đạt cực tiểu bằng $\dfrac{\sqrt{82}}{3}$. Áp dụng cho $x, y, z$ và dùng $x + y + z \le 1$ suy ra đpcm. Đẳng thức tại $x = y = z = \dfrac{1}{3}$.

**Thí dụ 8.** *Cho $a, b, c \in \mathbb{R},\ a + b + c = 3$. Tìm GTNN của $P = a^4 + b^4 + c^4 + 2a^3 + 2b^3 + 2c^3$.*

**Lời giải.** Tiếp tuyến của $f(x) = x^4 + 2x^3$ tại $x = 1$ là $y = 10x - 7$. Ta có $x^4 + 2x^3 - 10x + 7 = (x - 1)^2(x^2 + 4x + 7) \ge 0,\ \forall x \in \mathbb{R}$. Cộng lại được $P \ge 10(a + b + c) - 21 = 9$. Vậy $\min P = 9$ khi $a = b = c = 1$.

**Thí dụ 9.** *Cho $a, b > 0,\ a + b = 1$. Tìm GTNN của $P = \dfrac{a}{\sqrt{1 - a}} + \dfrac{b}{\sqrt{1 - b}}$.*

**Lời giải.** Tiếp tuyến của $f(x) = \dfrac{x}{\sqrt{1 - x}}$ tại $x = \dfrac{1}{2}$ cho BĐT $\dfrac{x}{\sqrt{1 - x}} \ge \dfrac{6x - 1}{2\sqrt{2}},\ \forall x \in (0; 1)$. Cộng lại cho $a, b$: $P \ge \dfrac{6(a + b) - 2}{2\sqrt{2}} = \sqrt{2}$. Vậy $\min P = \sqrt{2}$ khi $a = b = \dfrac{1}{2}$.

**Thí dụ 10.** *Cho $a, b, c > 0$ thỏa mãn $a^2 + b^2 + c^2 = 3$. Chứng minh rằng*
$$\frac{1}{\sqrt{1 + 8a}} + \frac{1}{\sqrt{1 + 8b}} + \frac{1}{\sqrt{1 + 8c}} \ge 1.$$

**Lời giải.** Xét $f(x) = \dfrac{1}{\sqrt{1 + 8x}}$ trên $(0; \sqrt{3}]$. Ta có $f'(x) = \dfrac{-4}{\sqrt{(1 + 8x)^3}},\ f''(x) = \dfrac{48}{\sqrt{(1 + 8x)^5}} > 0$, nên $f(x) \ge f'(1)(x - 1) + f(1)$. Do $(a + b + c)^2 \le 3(a^2 + b^2 + c^2) = 9 \Rightarrow a + b + c - 3 \le 0$ và $f'(1) = -\dfrac{4}{27} < 0$, suy ra $f(a) + f(b) + f(c) \ge f'(1)(a + b + c - 3) + 3f(1) \ge 3f(1) = 1$.

## II. Chuẩn hóa để cô lập các biến

**Thí dụ 11.** *Cho $a, b, c > 0$. Tìm giá trị nhỏ nhất của*
$$P = \frac{(b + c - a)^2}{(b + c)^2 + a^2} + \frac{(c + a - b)^2}{(c + a)^2 + b^2} + \frac{(a + b - c)^2}{(a + b)^2 + c^2}.$$

**Lời giải.** Do $P$ thuần nhất bậc $0$, chuẩn hóa $a + b + c = 3$. Khi đó $P = f(a) + f(b) + f(c)$ với $f(x) = \dfrac{4x^2 - 12x + 9}{2x^2 - 6x + 9}$. Tiếp tuyến tại $x = 1$ là $y = \dfrac{-18x + 23}{25}$. Ta có:
$$f(x) \ge \frac{-18x + 23}{25} \Leftrightarrow (x - 1)^2(36x + 18) \ge 0 \quad (\text{đúng } \forall x > 0).$$
Suy ra $P \ge \dfrac{-18(a + b + c) + 69}{25} = \dfrac{3}{5}$. Vậy $\min P = \dfrac{3}{5}$ khi $a = b = c > 0$.

**Thí dụ 12.** *Cho $a, b, c > 0$. Tìm giá trị nhỏ nhất của*
$$P = \frac{(a + b - 4c)^2}{(a + b)^2 + 3c^2} + \frac{(a + c - 4b)^2}{(a + c)^2 + 3b^2} + \frac{(b + c - 4a)^2}{(b + c)^2 + 3a^2}.$$

**Lời giải.** Chuẩn hóa $a + b + c = 1$, ta có $P = f(a) + f(b) + f(c)$ với $f(x) = \dfrac{25x^2 - 10x + 1}{4x^2 - 2x + 1}$. Tiếp tuyến tại $x = \dfrac{1}{3}$ là $y = \dfrac{396x - 104}{49}$. Ta có:
$$f(x) \ge \frac{396x - 104}{49} \Leftrightarrow (153 - 176x)(3x - 1)^2 \ge 0 \Leftrightarrow x \le \frac{153}{176}.$$
- Nếu có một biến $\ge \dfrac{153}{176}$, giả sử $a \ge \dfrac{153}{176}$, thì $P > f\left(\dfrac{153}{176}\right) = \dfrac{346921}{70756} \approx 4{,}9 > \dfrac{12}{7}$.
- Nếu cả $a, b, c \le \dfrac{153}{176}$: $P \ge \dfrac{396(a + b + c) - 312}{49} = \dfrac{12}{7}$.

Vậy $\min P = \dfrac{12}{7}$ đạt khi $a = b = c > 0$.

## III. Dùng tiếp tuyến của hàm hai biến

**Thí dụ 13.** *Cho $a, b, c > 0$ và $a + b + c = 3$. Chứng minh rằng*
$$P = \frac{a^2 - 2b^2}{b + 2a} + \frac{b^2 - 2c^2}{c + 2b} + \frac{c^2 - 2a^2}{a + 2c} \le -1.$$

**Lời giải.** Xét $f(a) = \dfrac{a^2 - 2b^2}{b + 2a}$, tiếp tuyến tại $a = b$ là $y = \dfrac{8}{9}a - \dfrac{11}{9}b$. Ta có:
$$\frac{a^2 - 2b^2}{b + 2a} \le \frac{8}{9}a - \frac{11}{9}b \Leftrightarrow 7(a - b)^2 \ge 0 \quad (\text{đúng } \forall a, b > 0).$$
Tương tự cho hai phân thức còn lại rồi cộng vế theo vế: $P \le -\dfrac{3}{9}(a + b + c) = -1$. Dấu "$=$" khi $a = b = c = 1$.

**Thí dụ 14.** *Cho $a, b, c > 0$. Chứng minh rằng*
$$\frac{a^4}{a^3 + ab^2 + b^3} + \frac{b^4}{b^3 + bc^2 + c^3} + \frac{c^4}{c^3 + ca^2 + a^3} \ge \frac{a + b + c}{3}.$$

**Lời giải.** Tiếp tuyến tại $a = b$ cho BĐT:
$$\frac{a^4}{a^3 + ab^2 + b^3} \ge \frac{8}{9}a - \frac{5}{9}b \Leftrightarrow (a - b)^2(a^2 + 7ab + 5b^2) \ge 0 \quad (\text{đúng } \forall a, b > 0).$$
Cộng ba BĐT tương tự ta có $VT \ge \dfrac{a + b + c}{3}$. Dấu "$=$" khi $a = b = c > 0$.

**Thí dụ 15.** *Cho $a, b, c > 0$ và $a + b + c = 3$. Tìm GTNN của*
$$P = \frac{a^2 - ab + 2b^2}{a + 2b} + \frac{3a^2 + 4ac + 2c^2}{3(2a + c)}.$$

**Lời giải.** Dùng tiếp tuyến tại $a = b$ và $c = a$ ta chứng minh được:
$$\frac{a^2 - ab + 2b^2}{a + 2b} \ge \frac{5b + a}{9} \Leftrightarrow (a - b)^2 \ge 0; \qquad \frac{3a^2 + 4ac + 2c^2}{3(2a + c)} \ge \frac{5c + 4a}{9} \Leftrightarrow (a - c)^2 \ge 0.$$
Cộng lại: $P \ge \dfrac{5(a + b + c)}{9} = \dfrac{5}{3}$. Vậy $\min P = \dfrac{5}{3}$ khi $a = b = c = 1$.

**Thí dụ 16.** *Cho $x, y, z > 0$ và $3x(x + y + z) = 2y^2 + 5yz + 2z^2$. Tìm giá trị lớn nhất của biểu thức*
$$P = \frac{-(x + y)^2 + 5(x + y)(y + z)}{(y + z)(7x + 12y + 5z)} - \frac{(x + y)^2 - 4(x + y)(x + z) + (x + z)^2}{4(y + z)(3x + 2y + z)}.$$

**Lời giải.** Đặt $a = \dfrac{x + y}{y + z},\ b = \dfrac{x + z}{y + z}\ (a, b > 0)$. Giả thiết cho $3 = (a + b)^2 - ab \ge \dfrac{3}{4}(a + b)^2 \Rightarrow a + b \le 2$. Khi đó:
$$P = \frac{-a^2 + 5a}{7a + 5} - \frac{a^2 - 4ab + b^2}{8a + 4b}.$$
Dùng tiếp tuyến tại $a = 1$ và $b = a$ ta chứng minh:
$$\frac{-a^2 + 5a}{7a + 5} \le \frac{5 + a}{18} \Leftrightarrow 25(a - 1)^2 \ge 0; \qquad -\frac{a^2 - 4ab + b^2}{8a + 4b} \le \frac{2b + a}{18} \Leftrightarrow 13(b - a)^2 \ge 0.$$
Cộng lại: $P \le \dfrac{2a + 2b + 5}{18} \le \dfrac{1}{2}$. Đạt được khi $a = b = 1 \Leftrightarrow x = y = z > 0$.

**Thí dụ 17.** *Cho $x, y, z > 0$ và $xz + y^2 = 2yz$. Tìm giá trị nhỏ nhất của*
$$P = \frac{2x^2 + y^2}{\sqrt{x^2 y^2 - xy^3 + 4y^4}} + \frac{2y^2 + z^2}{\sqrt{y^2 z^2 - yz^3 + 4z^4}}.$$

**Lời giải.** Từ giả thiết có $\dfrac{x}{y} + \dfrac{y}{z} = 2$ và $P = f\left(\dfrac{x}{y}\right) + f\left(\dfrac{y}{z}\right)$ với $f(t) = \dfrac{2t^2 + 1}{\sqrt{t^2 - t + 4}}$. Theo kết quả Thí dụ 3, $f(t) \ge \dfrac{29t - 5}{16},\ \forall t \in \mathbb{R}$. Do đó $P \ge \dfrac{29\left(\frac{x}{y} + \frac{y}{z}\right) - 10}{16} = 3$. Vậy $\min P = 3$ khi $x = y = z > 0$.

**Thí dụ 18.** *Cho $a, b, c > 0$. Chứng minh rằng:*
$$\frac{a^3 + 4b^3}{a^2 + ab + 2b^2} + \frac{b^3 + 4c^3}{b^2 + bc + 2c^2} + \frac{c^3 + 4a^3}{c^2 + ca + 2a^2} \ge \frac{5}{4}(a + b + c).$$

**Lời giải.** Tiếp tuyến của $f(a) = \dfrac{a^3 + 4b^3}{a^2 + ab + 2b^2}$ tại $a = b$ là $y = -\dfrac{3}{16}a + \dfrac{23}{16}b$. Ta có:
$$\frac{a^3 + 4b^3}{a^2 + ab + 2b^2} \ge -\frac{3}{16}a + \frac{23}{16}b \Leftrightarrow (19a + 18b)(a - b)^2 \ge 0 \quad (\text{đúng } \forall a, b > 0).$$
Cộng ba BĐT tương tự thu được $VT \ge \dfrac{20}{16}(a + b + c) = \dfrac{5}{4}(a + b + c)$. Dấu "$=$" khi $a = b = c > 0$.

## IV. Cố định một biến rồi dùng tiếp tuyến

Với biểu thức thuần nhất bậc $1$ hai biến như Thí dụ 18, ta có thể cố định $b = 1$, xét hàm một biến $f(x) = \dfrac{x^3 + 4}{x^2 + x + 2}$, tìm tiếp tuyến tại $x = 1$ là $y = -\dfrac{3}{16}x + \dfrac{23}{16}$ rồi thay $x = \dfrac{a}{b}, \dfrac{b}{c}, \dfrac{c}{a}$.

**Thí dụ 19.** *Cho $a, b, c > 0$. Chứng minh rằng:*
$$\frac{a^5 + 2ab^4 + b^5}{ab^3 + b^4} + \frac{b^5 + 2bc^4 + c^5}{bc^3 + c^4} + \frac{c^5 + 2ca^4 + a^5}{ca^3 + a^4} \ge 2(a + b + c).$$

**Lời giải.** Cố định $b = 1$, xét $f(x) = \dfrac{x^5 + 2x + 1}{x + 1}$. Tiếp tuyến tại $x = 1$ là $y = \dfrac{5}{2}x - \dfrac{1}{2}$. Ta có:
$$f(x) \ge \frac{5}{2}x - \frac{1}{2} \Leftrightarrow (x - 1)^2(2x^3 + 4x^2 + 6x + 3) \ge 0 \quad (\text{đúng } \forall x > 0).$$
Thay $x = \dfrac{a}{b}, \dfrac{b}{c}, \dfrac{c}{a}$ rồi nhân lần lượt với $b, c, a$ và cộng vế theo vế ta được $VT \ge 2(a + b + c)$.

## V. Lôgarit để cô lập các biến

**Thí dụ 20.** *Cho $a, b, c > 0$ và $a + b + c = 3$. Tìm GTLN của*
$$P = \left(\sqrt{a^2 + 1} + a\right)^b \left(\sqrt{b^2 + 1} + b\right)^c \left(\sqrt{c^2 + 1} + c\right)^a.$$

**Lời giải.** Lấy lôgarit tự nhiên: $\ln P = b\ln(\sqrt{a^2 + 1} + a) + c\ln(\sqrt{b^2 + 1} + b) + a\ln(\sqrt{c^2 + 1} + c)$.
Bằng tiếp tuyến tại $x = 1$ ta chứng minh được $\ln(\sqrt{x^2 + 1} + x) \le \dfrac{1}{\sqrt{2}}(x - 1) + \ln(\sqrt{2} + 1),\ \forall x \in (0; 3)$.
Áp dụng cho $a, b, c$ và dùng $ab + bc + ca \le \dfrac{(a + b + c)^2}{3} = 3$:
$$\ln P \le \frac{1}{\sqrt{2}}(ab + bc + ca) + 3\ln(\sqrt{2} + 1) - \frac{3}{\sqrt{2}} \le 3\ln(\sqrt{2} + 1) \Rightarrow P \le (\sqrt{2} + 1)^3.$$
Vậy $\max P = (\sqrt{2} + 1)^3$ khi $a = b = c = 1$.

**Thí dụ 21.** *Cho $a, b, c \ge 1$ thỏa mãn $a + b + c = 6$. Chứng minh rằng $(a^2 + 2)(b^2 + 2)(c^2 + 2) \le 216$.*

**Lời giải.** Từ giả thiết suy ra $a, b, c \in [1; 4]$. Xét $f(x) = \ln(x^2 + 2) - \dfrac{2}{3}x$ trên $[1; 4]$. Ta có $f'(x) = \dfrac{-2x^2 + 6x - 4}{3(x^2 + 2)} = 0 \Leftrightarrow x = 1$ hoặc $x = 2$. Lập bảng biến thiên suy ra $f(x) \le f(2) = \ln 6 - \dfrac{4}{3},\ \forall x \in [1; 4]$.
Áp dụng cho $a, b, c$ rồi cộng lại: $\ln[(a^2 + 2)(b^2 + 2)(c^2 + 2)] \le 3\ln 6 = \ln 216 \Leftrightarrow (a^2 + 2)(b^2 + 2)(c^2 + 2) \le 216$. Dấu "$=$" khi $a = b = c = 2$.

## VI. Ứng dụng giải hệ phương trình

**Thí dụ 22.** *Giải hệ phương trình:*
$$\begin{cases} \dfrac{x^2}{\sqrt{2x^2 + xy + y^2}} + \dfrac{y^2}{\sqrt{2y^2 + xy + x^2}} = \dfrac{x + y}{2} \quad (1) \\ xy^2 + 3xy + 3\sqrt{xy} - 1 = 3\sqrt[3]{x + 2y + 5} \quad (2) \end{cases}.$$

**Lời giải.** ĐK: $2x^2 + xy + y^2 > 0,\ 2y^2 + xy + x^2 > 0,\ xy \ge 0$. Từ $(1)$ có $x + y \ge 0$ và $x = y = 0$ không thỏa mãn nên $x, y > 0$.
Xét $f(t) = \dfrac{t^2}{\sqrt{2t^2 + t + 1}}$, tiếp tuyến tại $t = 1$ là $y = \dfrac{11t - 3}{16}$. Ta chứng minh $f(t) \ge \dfrac{11t - 3}{16},\ \forall t \in \mathbb{R}$ (với $t \ge \dfrac{3}{11}$ tương đương $(t - 1)^2(14t^2 + 39t - 9) \ge 0$, đúng).
Áp dụng với $t = \dfrac{x}{y}$ và $t = \dfrac{y}{x}$ rồi cộng lại ta được:
$$\frac{x^2}{\sqrt{2x^2 + xy + y^2}} + \frac{y^2}{\sqrt{2y^2 + xy + x^2}} \ge \frac{x + y}{2}.$$
Do đó $(1) \Leftrightarrow x = y > 0$. Thay vào $(2)$:
$$x^3 + 3x^2 + 3x - 1 = 3\sqrt[3]{3x + 5} \Leftrightarrow (x + 1)^3 + 3(x + 1) = (3x + 5) + 3\sqrt[3]{3x + 5}.$$
Xét hàm $g(t) = t^3 + 3t$ đồng biến trên $\mathbb{R}$, suy ra $x + 1 = \sqrt[3]{3x + 5} \Leftrightarrow x^3 + 3x^2 - 4 = 0 \Leftrightarrow x = 1$ (do $x > 0$) $\Rightarrow y = 1$.
Vậy hệ có nghiệm duy nhất $(x; y) = (1; 1)$.

## Bài tập

1. Cho $a, b, c > 0$ và $a + b + c = 3$. Chứng minh rằng $\dfrac{1}{\sqrt{2a^2 + 1}} + \dfrac{1}{\sqrt{2b^2 + 1}} + \dfrac{1}{\sqrt{2c^2 + 1}} \ge \sqrt{3}$.
2. Cho $a, b, c > 0$ và $17a + 14b + 23c = 54$. Chứng minh rằng
$$\sqrt{4a^2 + 2ab + 3b^2} + 2\sqrt{4b^2 + 2bc + 3c^2} + 3\sqrt{4c^2 + 2ca + 3a^2} \ge 18.$$
3. Cho $a, b, c > 0$. Tìm giá trị lớn nhất của
$$P = \frac{a(b + c)}{a^2 + (b + c)^2} + \frac{b(c + a)}{b^2 + (c + a)^2} + \frac{c(a + b)}{c^2 + (a + b)^2}.$$
4. Cho $a, b, c > 0$. Chứng minh rằng $\dfrac{a^4}{a^3 + ab^2 + b^3} + \dfrac{b^4}{b^3 + bc^2 + c^3} + \dfrac{c^4}{c^3 + ca^2 + a^3} \ge \dfrac{a + b + c}{3}$.
5. Cho $a, b, c > 0$. Chứng minh rằng $\dfrac{a^2}{\sqrt{2a^2 + ab + b^2}} + \dfrac{b^2}{\sqrt{2b^2 + bc + c^2}} + \dfrac{c^2}{\sqrt{2c^2 + ca + a^2}} \ge \dfrac{a + b + c}{2}$.
6. Cho $a, b, c > 0$ và $a + b + c = 3$. Tìm giá trị lớn nhất của $P = (a^2 + a + 1)(b^2 + b + 1)(c^2 + c + 1)$.
