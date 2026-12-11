---
layout: thtt_article
title: "Một kỹ năng khi sử dụng phương pháp đặt ẩn phụ"
slug: "01-mot-ky-nang-khi-su-dung-phuong-phap-dat-an-phu"
section: "Dành cho Trung học cơ sở"
author: "Vũ Hồng Phong (GV THPT Tiên Du 1, Tiên Du, Bắc Ninh)"
issue: 557
month: 11
year: 2023
magazine_pages: "1–5"
lang: vi
permalink: /thtt/557/01-mot-ky-nang-khi-su-dung-phuong-phap-dat-an-phu/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/557/photos/sec-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho Trung học cơ sở">
</figure>

Một điều quan trọng giúp chúng ta giải được một phương trình (PT) hay hệ phương trình bằng cách đặt ẩn phụ đó là phát hiện được các mối liên hệ giữa các ẩn với nhau. Mối liên hệ này gồm có:

- Mối liên hệ giữa các ẩn mới.
- Mối liên hệ giữa các ẩn cũ.
- Mối liên hệ giữa các ẩn mới với các ẩn cũ.

Mối liên hệ giữa các ẩn được thể hiện dưới dạng các đẳng thức hoặc bất đẳng thức. Sau đây là một số thí dụ.

**Thí dụ 1.** *Giải phương trình:*
$$\sqrt{x - \sqrt{x^2 - 1}} = \frac{41\sqrt{(x - 1)^5} - \sqrt{(x + 1)^5}}{4\sqrt{2}}.$$

**Lời giải.** Điều kiện: $x \ge 1$. Ta có:
$$\begin{aligned}
\sqrt{2x - 2\sqrt{x^2 - 1}} &= \sqrt{x + 1 - 2\sqrt{(x + 1)(x - 1)} + x - 1} \\
&= \sqrt{(\sqrt{x + 1} - \sqrt{x - 1})^2} = |\sqrt{x + 1} - \sqrt{x - 1}| \\
&= \sqrt{x + 1} - \sqrt{x - 1}.
\end{aligned}$$

Do đó PT đã cho tương đương với
$$4(\sqrt{x + 1} - \sqrt{x - 1}) = 41\sqrt{(x - 1)^5} - \sqrt{(x + 1)^5} \quad (1).$$

Đặt $\sqrt{x + 1} = a > 0$, $\sqrt{x - 1} = b \ge 0$.

Từ cách đặt ta phát hiện ra mối liên hệ sau:
$$a^2 - b^2 = 2.$$
Suy ra: $(a^2 - b^2)^2 = 4 \quad (2)$. Khi đó PT(1) có dạng: $4(a - b) = 41b^5 - a^5 \quad (3)$.

Nhân theo vế (2) và (3) ta được:
$$\begin{aligned}
(a^2 - b^2)^2(a - b) &= 41b^5 - a^5 \\
\Leftrightarrow 2a^5 - a^4b - 2a^3b^2 + 2a^2b^3 + ab^4 - 42b^5 &= 0 \\
\Leftrightarrow (a - 2b)(2a^4 + 3a^3b + 4a^2b^2 + 10ab^3 + 21b^4) &= 0 \\
\Leftrightarrow \left[\begin{array}{l} a = 2b \\ 2a^4 + 3a^3b + 4a^2b^2 + 10ab^3 + 21b^4 = 0 \quad (4). \end{array}\right.
\end{aligned}$$

Vì $a > 0, b \ge 0$ nên $\text{VT}(4) > 0$. Suy ra (4) vô nghiệm. Với $a = 2b \Rightarrow \sqrt{x + 1} = 2\sqrt{x - 1}$
$$\Leftrightarrow x + 1 = 4(x - 1) \Leftrightarrow x = \frac{5}{3}.$$
Thử lại ta thấy $x = \dfrac{5}{3}$ là nghiệm PT đã cho.

Vậy PT đã cho có một nghiệm $x = \dfrac{5}{3}$.

**Thí dụ 2.** *Giải phương trình:*
$$\sqrt{x^2 + 1} = 1 + (x - 1)\sqrt{x^4 + 2x} \quad (*).$$

**Lời giải.** Điều kiện:
$$x^4 + 2x \ge 0 \Leftrightarrow x(x^3 + 2) \ge 0 \Leftrightarrow \left[\begin{array}{l} x \le -\sqrt[3]{2} \\ x \ge 0. \end{array}\right.$$

- Với $x \le -\sqrt[3]{2}$ thì $x - 1 < 0 \Rightarrow \text{VT}(*) > 1 > \text{VP}(*)$.
- Dễ thấy $x = 0$ là một nghiệm của PT$(*)$.
- Xét $x > 0$. Đặt $a = \sqrt{x^2 + 1} \ge 1$; $b = \sqrt{x^4 + 2x} > 0$.

Ta có mối liên hệ sau:
$$a^2 + b^2 = x^4 + x^2 + 2x + 1 \quad (1).$$

Từ PT đã cho có: $a = 1 + (x - 1)b$. Thay vào (1) ta được: $[1 + (x - 1)b]^2 + b^2 = x^4 + x^2 + 2x + 1$
$$\begin{aligned}
&\Leftrightarrow (x^2 - 2x + 2)b^2 + (2x - 2)b - (x^4 + x^2 + 2x) = 0 \\
&\Leftrightarrow (x^2 - 2x + 2)b^2 + (2x - 2)b - (x + 1)(x^3 - x^2 + 2x) = 0 \\
&\Leftrightarrow (b - x - 1)[(x^2 - 2x + 2)b + x^3 - x^2 + 2x] = 0 \\
&\Leftrightarrow \left[\begin{array}{l} b = x + 1 \\ b = -\dfrac{x\left[\left(x - \dfrac{1}{2}\right)^2 + \dfrac{7}{4}\right]}{(x - 1)^2 + 1}. \end{array}\right.
\end{aligned}$$

Do $x > 0$ nên $b = -\dfrac{x\left[\left(x - \dfrac{1}{2}\right)^2 + \dfrac{7}{4}\right]}{(x - 1)^2 + 1} < 0$ (loại).

Với $b = x + 1$ thì $a = x^2$ khi đó có hệ:
$$\begin{cases} \sqrt{x^2 + 1} = x^2 \\ \sqrt{x^4 + 2x} = x + 1 \end{cases} \Leftrightarrow \begin{cases} x \ge -1 \\ x^2 + 1 = x^4 \\ x^4 + 2x = (x + 1)^2 \end{cases}$$
$$\Leftrightarrow \begin{cases} x \ge -1 \\ x^4 - x^2 - 1 = 0 \end{cases} \Leftrightarrow \begin{cases} x \ge -1 \\ x^2 = \dfrac{1 + \sqrt{5}}{2} \end{cases} \Leftrightarrow x = \sqrt{\frac{1 + \sqrt{5}}{2}}.$$

Vậy PT đã cho có 2 nghiệm $x = 0$; $x = \sqrt{\dfrac{1 + \sqrt{5}}{2}}$.

**Thí dụ 3.** *Giải phương trình:*
$$\sqrt{-x^4 - \frac{x}{2} + \frac{3}{2}} + \sqrt{2x^2 + \frac{x}{2} - \frac{3}{2}} = \sqrt[3]{-x^4 - \frac{x}{2} + \frac{3}{2}} + \sqrt[3]{2x^2 + \frac{x}{2} - \frac{3}{2}} \quad (1).$$

**Lời giải.** Đặt
$$-x^4 - \frac{x}{2} + \frac{3}{2} = a \ge 0; \quad 2x^2 + \frac{x}{2} - \frac{3}{2} = b \ge 0.$$

PT(1) trở thành $\sqrt{a} + \sqrt{b} = \sqrt[3]{a} + \sqrt[3]{b} \quad (2)$. Ta có mối liên hệ sau:
$$a + b = -x^4 + 2x^2 = 1 - (x^2 - 1)^2 \le 1.$$

Suy ra: $a \le 1 - b \le 1 - 0 = 1$ và $b \le 1 - a \le 1 - 0 = 1$.

Với $0 \le a \le 1$ ta thấy: $a^2(1 - a) \ge 0$
$$\Rightarrow a^3 \le a^2 \Rightarrow \sqrt[6]{a^3} \le \sqrt[6]{a^2} \Rightarrow \sqrt{a} \le \sqrt[3]{a} \quad (3).$$

Đẳng thức xảy ra $\Leftrightarrow a = 0$; $a = 1$. Tương tự $\sqrt{b} \le \sqrt[3]{b} \quad (4)$. Đẳng thức xảy ra $\Leftrightarrow b = 0$; $b = 1$.

Cộng vế với vế (3), (4) ta được:
$$\sqrt{a} + \sqrt{b} \le \sqrt[3]{a} + \sqrt[3]{b}.$$

Do vậy (2) xảy ra khi $b = 0$ hoặc $b = 1$.

- Khi $b = 0$ có: $2x^2 + \dfrac{x}{2} - \dfrac{3}{2} = 0 \Leftrightarrow \left[\begin{array}{l} x = -1 \\ x = \dfrac{3}{4}. \end{array}\right.$
- Khi $b = 1$ có: $2x^2 + \dfrac{x}{2} - \dfrac{3}{2} = 1 \Leftrightarrow 2x^2 + \dfrac{x}{2} - \dfrac{5}{2} = 0 \Leftrightarrow \left[\begin{array}{l} x = 1 \\ x = -\dfrac{5}{4}. \end{array}\right.$

Thử lại ta thấy phương trình đã cho có đúng hai nghiệm $x = \pm 1$.

**Thí dụ 4.** *Giải hệ phương trình:*
$$\begin{cases} \sqrt{2x^2 - y^2 - 6x + 12} + \sqrt{x^2 - 6x + 12} = x + y & (1) \\ \dfrac{\sqrt{(2x^2 - y^2 - 6x + 12)^3} - 3\sqrt{(x^2 - 6x + 12)^3}}{x^2y + 3xy^2} = \dfrac{1}{2} & (2). \end{cases}$$

**Lời giải.** Ta có $x^2 - 6x + 12 = (x - 3)^2 + 3 > 0$ nên $\text{VT}(1) > 0$, suy ra $x + y > 0$.

Đặt $\sqrt{2x^2 - y^2 - 6x + 12} = a \ge 0$; $\sqrt{x^2 - 6x + 12} = b > 0$.

Từ cách đặt ta có mối liên hệ sau:
$$a^2 - b^2 = x^2 - y^2.$$

Kết hợp với PT(1) ta có:
$$\begin{cases} a + b = x + y \\ a^2 - b^2 = x^2 - y^2 \end{cases} \Leftrightarrow \begin{cases} a + b = x + y \\ (a + b)(a - b) = (x + y)(x - y) \end{cases}$$
$$\Leftrightarrow \begin{cases} a + b = x + y \\ a - b = x - y \end{cases} \Leftrightarrow \begin{cases} a = x \ge 0 \\ b = y > 0 \end{cases} \quad (*).$$

Thay vào PT(2) được: $\dfrac{x^3 - 3y^3}{x^2y + 3xy^2} = \dfrac{1}{2}$
$$\Leftrightarrow 2x^3 - x^2y - 3xy^2 - 6y^3 = 0 \Leftrightarrow (x - 2y)(2x^2 + 3xy + 3y^2) = 0 \quad (3).$$

Do $x + y > 0$ nên $x, y$ không đồng thời bằng $0$.

Suy ra $2x^2 + 3xy + 3y^2 = \dfrac{\left(2x + \dfrac{3y}{2}\right)^2 + \dfrac{15y^2}{4}}{2} > 0$.

Vì vậy $(3) \Leftrightarrow x = 2y$. Thay $x = 2y$ vào $(*)$ ta có:
$$\begin{cases} \sqrt{7y^2 - 12y + 12} = 2y \\ \sqrt{4y^2 - 12y + 12} = y \end{cases} \Leftrightarrow \begin{cases} 7y^2 - 12y + 12 = 4y^2 \\ 4y^2 - 12y + 12 = y^2 \end{cases}$$
$$\Leftrightarrow 3y^2 - 12y + 12 = 0 \Leftrightarrow y = 2.$$

Với $y = 2$ suy ra $x = 4$. Vậy hệ PT đã cho có đúng một nghiệm $(x; y) = (4; 2)$.

**Thí dụ 5.** *Giải hệ phương trình:*
$$\begin{cases} \sqrt{3x^2 + 4xy + 18} - \sqrt{x^2 + 6} = x + y & (1) \\ \sqrt{3x^2 + 4xy + 18} - 2\sqrt{x^2 + 6} = (x^2 - y^2)^2 & (2). \end{cases}$$

**Lời giải.** Đặt $\sqrt{3x^2 + 4xy + 18} = a \ge 0$, $\sqrt{x^2 + 6} = b \ge \sqrt{6}$.

Suy ra $a^2 - 3b^2 = 4xy \quad (3)$. Ta có:
$$4xy = (x + y)^2 - (x - y)^2 \le (x + y)^2 \quad (4).$$

Từ (1) ta cũng có: $a - b = x + y \quad (5)$.

Từ (3), (4), (5) suy ra:
$$a^2 - 3b^2 \le (a - b)^2 \Leftrightarrow 2b(a - 2b) \le 0 \Leftrightarrow a - 2b \le 0 \quad (6) \quad (\text{do } b \ge \sqrt{6}).$$

Từ (2) có $a - 2b = (x^2 - y^2)^2 \ge 0 \quad (7)$.

Từ (6), (7) suy ra $a - 2b = 0$, thay vào (7) được: $0 = (x^2 - y^2)^2$.

Suy ra:
$$\begin{cases} \sqrt{3x^2 + 4xy + 18} = 2\sqrt{x^2 + 6} \\ (x^2 - y^2)^2 = 0 \end{cases} \Leftrightarrow \begin{cases} 3x^2 + 4xy + 18 = 4(x^2 + 6) \\ y = \pm x \end{cases}$$
$$\Leftrightarrow \begin{cases} x^2 = 2 \\ y = x \end{cases} \text{ hoặc } \begin{cases} 5x^2 + 6 = 0 \\ y = -x \end{cases} \Leftrightarrow x = y = \pm\sqrt{2}.$$

Thử lại ta thấy hệ PT đã cho chỉ có nghiệm $x = y = \sqrt{2}$.

*Nhận xét:* Việc tìm ra các mối liên hệ (3) và (4) đã giúp ta giải được hệ PT.

**Thí dụ 6.** *Giải hệ phương trình:*
$$\begin{cases} \left(\dfrac{x^2 - y^2}{x^2 + y^2}\right)^5 - \left(\dfrac{2xy}{x^2 + y^2}\right)^5 = \dfrac{x^4 + y^4}{2x^2y^2} & (1) \\ \dfrac{4x + \sqrt{2y - 2xy + 1}}{\sqrt{2x^2y^2 + 14y^2 - 2y + 7}} = 1 & (2). \end{cases}$$

**Lời giải.** Dễ thấy $14y^2 - 2y + 7 > 0$. Điều kiện: $x, y \ne 0$; $2y - 2xy + 1 \ge 0$.

Đặt $\dfrac{x^2 - y^2}{x^2 + y^2} = a$; $\dfrac{-2xy}{x^2 + y^2} = b$. Dễ thấy do $x, y \ne 0$ nên $a \ne \pm 1$ và $b \ne 0$. Ta có đẳng thức:
$$\left(\frac{x^2 - y^2}{x^2 + y^2}\right)^2 + \left(\frac{-2xy}{x^2 + y^2}\right)^2 = 1.$$

Suy ra: $a^2 + b^2 = 1 \Rightarrow a^2 = 1 - b^2 \ge 0 \Rightarrow -1 \le b \le 1 \Rightarrow -1 \le b^3 \le 1 \Rightarrow b^2(1 - b^3) \ge 0 \Rightarrow b^5 \le b^2 \quad (3)$.

Tương tự: $a^5 \le a^2 \quad (4)$.

Từ (3), (4) suy ra
$$\text{VT}(1) = a^5 + b^5 \le a^2 + b^2 = 1 \quad (5).$$

Đẳng thức xảy ra khi và chỉ khi
$$\begin{cases} a^2(1 - a^3) = 0 \\ b^2(1 - b^3) = 0 \end{cases} \Leftrightarrow \begin{cases} a = 0 \\ b = 1. \end{cases}$$

Với $a = 0, b = 1$ ta có:
$$\begin{cases} \dfrac{x^2 - y^2}{x^2 + y^2} = 0 \\ \dfrac{-2xy}{x^2 + y^2} = 1 \end{cases} \Leftrightarrow \begin{cases} x = \pm y \\ \dfrac{-2xy}{x^2 + y^2} = 1 \end{cases} \Leftrightarrow x = -y.$$

Mặt khác $\text{VP}(1) = \dfrac{x^4 + y^4}{2x^2y^2} = 1 + \dfrac{(x^2 - y^2)^2}{2x^2y^2} \ge 1 \quad (6)$, nên đẳng thức xảy ra khi và chỉ khi $x^2 - y^2 = 0 \Leftrightarrow x = \pm y$.

Từ (5), (6) suy ra có $\text{VT}(1) \le \text{VP}(1)$. Đẳng thức xảy ra khi và chỉ khi
$$\begin{cases} x = -y \\ x = \pm y \end{cases} \Leftrightarrow y = -x.$$

Như vậy $\text{PT}(1) \Leftrightarrow y = -x$. Thay $y = -x$ vào PT(2) ta được:
$$\frac{4x + \sqrt{2x^2 - 2x + 1}}{\sqrt{2x^4 + 14x^2 + 2x + 7}} = 1 \Leftrightarrow 4x + \sqrt{2x^2 - 2x + 1} = \sqrt{2x^4 + 14x^2 + 2x + 7} \quad (*).$$

Đặt $\sqrt{2x^4 + 14x^2 + 2x + 7} = c \ge 0$; $\sqrt{2x^2 - 2x + 1} = d \ge 0$.

Suy ra: $c^2 + d^2 = 2x^4 + 16x^2 + 8 \quad (7)$.

Từ PT$(*)$ ta có: $c = d + 4x \quad (**)$, thay vào (7) được: $(d + 4x)^2 + d^2 = 2x^4 + 16x^2 + 8$
$$\begin{aligned}
&\Leftrightarrow 2d^2 + 8xd - (2x^4 + 8) = 0 \\
&\Leftrightarrow d^2 + 4xd - (x^4 + 4x^2 + 4 - 4x^2) = 0 \\
&\Leftrightarrow d^2 + (x^2 + 2x + 2 - x^2 + 2x - 2)d - (x^2 + 2x + 2)(x^2 - 2x + 2) = 0 \\
&\Leftrightarrow (d - x^2 + 2x - 2)(d + x^2 + 2x + 2) = 0 \\
&\Leftrightarrow \left[\begin{array}{l} d = x^2 - 2x + 2 \\ d = -1 - (x + 1)^2 < 0. \end{array}\right.
\end{aligned}$$

Ta chỉ lấy $d = x^2 - 2x + 2$, thay vào $(**)$ được: $c = x^2 + 2x + 2$.

Với $c, d$ vừa tìm ta có:
$$\begin{cases} \sqrt{2x^4 + 14x^2 + 2x + 7} = x^2 + 2x + 2 \\ \sqrt{2x^2 - 2x + 1} = x^2 - 2x + 2 \end{cases} \Leftrightarrow \begin{cases} 2x^4 + 14x^2 + 2x + 7 = (x^2 + 2x + 2)^2 \\ 2x^2 - 2x + 1 = (x^2 - 2x + 2)^2 \end{cases}$$
$$\Leftrightarrow x^4 - 4x^3 + 6x^2 - 6x + 3 = 0 \Leftrightarrow (x - 1)((x - 1)^3 - 2) = 0 \Leftrightarrow \left[\begin{array}{l} x = 1 \\ x = 1 + \sqrt[3]{2}. \end{array}\right.$$

Với $x = 1$ thì $y = -1$. Với $x = 1 + \sqrt[3]{2}$ thì $y = -1 - \sqrt[3]{2}$.

Kiểm tra thấy các nghiệm thỏa mãn điều kiện. Vậy hệ PT đã cho có 2 nghiệm $(x; y)$ là:
$$(1; -1); \quad (1 + \sqrt[3]{2}; -1 - \sqrt[3]{2}).$$

**Thí dụ 7.** *Cho hệ phương trình:*
$$\begin{cases} \dfrac{x - y}{1 + xy} + \dfrac{y - z}{1 + yz} + \dfrac{z - x}{1 + zx} = -\dfrac{1}{3} \\ \left(\dfrac{x - y}{1 + xy}\right)^2 + \left(\dfrac{y - z}{1 + yz}\right)^2 + \left(\dfrac{z - x}{1 + zx}\right)^2 = \dfrac{41}{18} \end{cases}$$
*a) Giải hệ phương trình.*
*b) Tìm các nghiệm $(x; y; z)$ sao cho $x, y, z$ là các số nguyên.*

**Lời giải.** a) Đặt $\dfrac{x - y}{1 + xy} = a$; $\dfrac{y - z}{1 + yz} = b$; $\dfrac{z - x}{1 + zx} = c$.

Ta chứng minh mối liên hệ sau: $a + b + c = abc$.

Thật vậy:
$$\begin{aligned}
a + b + c &= \frac{x - y}{1 + xy} + \frac{y - z}{1 + yz} + \frac{z - x}{1 + zx} \\
&= \frac{(x - z)(y^2 + 1)}{(1 + xy)(1 + yz)} + \frac{z - x}{1 + zx} \\
&= \frac{(z - x)\big[(1 + xy)(1 + yz) - (1 + y^2)(1 + zx)\big]}{(1 + xy)(1 + yz)(1 + zx)} \\
&= \frac{(z - x)(xy + yz - y^2 - xz)}{(1 + xy)(1 + yz)(1 + zx)} \\
&= \frac{(x - y)(y - z)(z - x)}{(1 + xy)(1 + yz)(1 + zx)} = abc.
\end{aligned}$$

Ta có hệ PT:
$$\begin{cases} a + b + c = -\dfrac{1}{3} \\ a^2 + b^2 + c^2 = \dfrac{41}{18} \\ abc = -\dfrac{1}{3}. \end{cases}$$

Do $(a + b + c)^2 = a^2 + b^2 + c^2 + 2ab + 2bc + 2ca$ nên có $ab + bc + ca = -\dfrac{13}{12}$.

Ta có: $(t - a)(t - b)(t - c) = 0 \Leftrightarrow t^3 - (a + b + c)t^2 + (ab + bc + ca)t - abc = 0$
$$\Leftrightarrow t^3 + \frac{1}{3}t^2 - \frac{13}{12}t + \frac{1}{3} = 0 \quad (*).$$

Suy ra $a, b, c$ là các nghiệm của $(*)$. Ta có:
$$(*) \Leftrightarrow \left(t - \frac{1}{2}\right)^2\left(t + \frac{4}{3}\right) = 0 \Leftrightarrow t = \frac{1}{2} \text{ hoặc } t = -\frac{4}{3}.$$

Suy ra $(a; b; c)$ nhận
$$\left(\frac{1}{2}; \frac{1}{2}; -\frac{4}{3}\right), \quad \left(\frac{1}{2}; -\frac{4}{3}; \frac{1}{2}\right), \quad \left(-\frac{4}{3}; \frac{1}{2}; \frac{1}{2}\right).$$

Với $(a; b; c) = \left(\dfrac{1}{2}; \dfrac{1}{2}; -\dfrac{4}{3}\right)$ có:
$$\frac{x - y}{1 + xy} = \frac{1}{2}; \quad \frac{y - z}{1 + yz} = \frac{1}{2}; \quad \frac{z - x}{1 + zx} = -\frac{4}{3}.$$

Từ $\dfrac{x - y}{1 + xy} = \dfrac{1}{2} \Rightarrow y = \dfrac{2x - 1}{x + 2} \quad (1)$.

Từ $\dfrac{y - z}{1 + yz} = \dfrac{1}{2} \Rightarrow z = \dfrac{2y - 1}{y + 2} \quad (2)$.

Từ (1) và (2) suy ra:
$$z = \frac{\dfrac{4x - 2}{x + 2} - 1}{\dfrac{2x - 1}{x + 2} + 2} = \frac{3x - 4}{4x + 3}.$$

Thay vào PT $\dfrac{z - x}{1 + zx} = -\dfrac{4}{3}$ được:
$$\frac{\dfrac{3x - 4}{4x + 3} - x}{1 + x \cdot \dfrac{3x - 4}{4x + 3}} = -\frac{4}{3} \quad (\text{luôn đúng}).$$

Vì vậy trong trường hợp này nghiệm $(x; y; z)$ của hệ PT là:
$$\left(t_1; \frac{2t_1 - 1}{t_1 + 2}; \frac{3t_1 - 4}{4t_1 + 3}\right) \quad \text{với } t_1 \ne -2; \, t_1 \ne -\frac{3}{4}.$$

Giải tương tự các trường hợp còn lại. Từ đó ta có tất cả các nghiệm $(x; y; z)$ của hệ PT đã cho là:
$$\left(t_1; \frac{2t_1 - 1}{t_1 + 2}; \frac{3t_1 - 4}{4t_1 + 3}\right), \quad \left(t_2; \frac{2t_2 - 1}{t_2 + 2}; \frac{-2t_2 - 1}{t_2 - 2}\right), \quad \left(t_3; \frac{-3t_3 - 4}{4t_3 - 3}; \frac{-2t_3 - 1}{t_3 - 2}\right).$$

b) Xét $(x; y; z) = \left(t_1; \dfrac{2t_1 - 1}{t_1 + 2}; \dfrac{3t_1 - 4}{4t_1 + 3}\right)$.

Ta có $\dfrac{2t_1 - 1}{t_1 + 2} = 2 - \dfrac{5}{t_1 + 2}$. Do $x, y$ là số nguyên nên $\dfrac{5}{t_1 + 2} \in \mathbb{Z}$. Suy ra $t_1 + 2$ là ước của $5$. Từ đó ta được $t_1 \in \{-1; -3; 3; -7\}$. Thử lại ta được các nghiệm $(x; y; z)$ cần tìm là: $(-7; 3; 1)$, $(-1; -3; 7)$.

Giải tương tự các trường hợp còn lại. Ta có tất cả các nghiệm $(x; y; z)$ sao cho $x, y, z$ là số nguyên là:
$$(-7; 3; 1), (-1; -3; 7), (-3; 7; -1), (3; 1; -7), (1; -7; 3), (7; -1; -3).$$

### BÀI TẬP ĐỀ NGHỊ

**Bài tập 1.** *Giải các phương trình:*

a) $\sqrt[3]{x^2} + \sqrt[3]{(7 - x)^2} = 9 + \sqrt[3]{56x - 8x^2}$.

b) $\sqrt{2x - 2\sqrt{x^2 - 4}} = \dfrac{50\sqrt{(x - 2)^5} - \sqrt{(x + 2)^5}}{4(3x - 2)}$.

c) $\sqrt{x^2 + 5} - (x - 1)\sqrt{x^4 + 2x - 3} = 2$.

d) $\sqrt{3x^2 + 7x - 1} - \sqrt{2x^4 + 3x^2 - 7x + 3} = 2x$.

e) $\sqrt{3 - x^2} + \sqrt[3]{5x^2 - 8x + 9} = 2x$.

f) $\sqrt{\dfrac{2}{3}x^2 - 2x + \dfrac{4}{3}} + x\sqrt[3]{\dfrac{x^2 + 2}{3}} = 1$.

g) $\sqrt{x^2 + 5x + 4} = x\sqrt[3]{3x^2 - x + 5} + 1$.

h) $\sqrt{3x^2 - 8x + 4} + x\sqrt[3]{x^2 + 4x + 5} = 1$.

**Bài tập 2.** *Giải hệ phương trình:*
$$\begin{cases} \dfrac{1}{x - y} + \dfrac{1}{y - z} + \dfrac{1}{z - x} = 1 \\ \dfrac{x + y}{x - y} + \dfrac{y + z}{y - z} + \dfrac{z + x}{z - x} = -6 \\ \dfrac{(x + y)(y + z)(z + x)}{(x - y)(y - z)(z - x)} = 30. \end{cases}$$

**Bài tập 3.** *Giải các hệ phương trình:*

a) $\begin{cases} 8xy^2 + 3x^2 - 5x + 1 = 0 \\ \sqrt{5 + 4x - y^2} - x\sqrt[3]{\dfrac{x^2 + y^2 + 2}{3}} = 2. \end{cases}$

b) $\begin{cases} x^4 + y^4 = 162 \\ \sqrt{\dfrac{xy}{3} + \dfrac{x}{2} - \dfrac{y}{6}} + \sqrt{2xy - x + \dfrac{y}{3}} = x + y. \end{cases}$

c) $\begin{cases} \sqrt[4]{3x^2 - 4y^2 - 1} + \sqrt[4]{8xy - 3} = x + 2y \\ \sqrt{3x^2 - 4y^2 - 1} + \sqrt{8xy - 3} = 4xy. \end{cases}$

d) $\begin{cases} x^2 + 2xy - 2y^2 + 12 = 0 \\ \sqrt{x^2 + 2y^2 - 20} + \sqrt{3x^2 - y^2 + 20} = 2x + y. \end{cases}$

e) $\begin{cases} \left(\dfrac{2xy}{x^2 + y^2}\right)^5 + \left(\dfrac{x^2 - y^2}{x^2 + y^2}\right)^5 = \dfrac{3x^4 + 3y^4}{2x^4 + 2x^2y^2 + 2y^4} \\ \dfrac{1 + \sqrt{4x^2 + 8x + 1}}{1 + xy} + \dfrac{1 + \sqrt{2y^2 + 2y + 1}}{2 + xy} = 3. \end{cases}$
