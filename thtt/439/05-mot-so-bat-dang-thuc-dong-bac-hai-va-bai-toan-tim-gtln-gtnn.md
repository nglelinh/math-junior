---
layout: thtt_article
title: "Một số bất đẳng thức đồng bậc hai và bài toán tìm giá trị lớn nhất, giá trị nhỏ nhất"
slug: "05-mot-so-bat-dang-thuc-dong-bac-hai-va-bai-toan-tim-gtln-gtnn"
section: "Chuẩn bị thi vào đại học"
author: "Lê Xuân Khang (GV THPT An Nhơn 1, Bình Định)"
issue: 439
month: "01"
year: 2014
magazine_pages: "5–7"
pages: "5–7"
lang: vi
permalink: /thtt/439/05-mot-so-bat-dang-thuc-dong-bac-hai-va-bai-toan-tim-gtln-gtnn/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/439/photos/header-chuan-bi-dh.webp' | relative_url }}" alt="Chuẩn bị cho kì thi tốt nghiệp THPT và thi vào Đại học">
</figure>

Bài toán chứng minh bất đẳng thức (BĐT), tìm giá trị lớn nhất (GTLN) hay giá trị nhỏ nhất (GTNN) là một trong những bài toán rất quen thuộc cho những thí sinh chuẩn bị thi vào các trường Đại học, Cao đẳng. Bài viết này, chúng tôi chỉ khai thác trọng tâm một số BĐT đồng bậc hai, từ đó sáng tác một số bài toán tìm GTLN hay GTNN có sử dụng đạo hàm. Từ đây, phối hợp với việc sử dụng một số phép biến đổi đơn giản chúng ta có thể tạo ra thêm một số bài toán khác phức tạp hơn.

Trước hết, chúng ta cần lưu ý một số BĐT đồng bậc hai thường dùng sau đây:

Với $a, b, c$ là các số thực bất kì, ta có:

1. $a^2 + b^2 \stackrel{(1)}{\ge} \dfrac{(a + b)^2}{2}$. Đẳng thức xảy ra khi và chỉ khi $a = b$.

2. $a^2 + b^2 + c^2 \stackrel{(2)}{\ge} \dfrac{(a + b + c)^2}{3} \stackrel{(3)}{\ge} ab + bc + ca$. Đẳng thức ở (2) và (3) đồng xảy ra khi và chỉ khi $a = b = c$.

3. $a^2 + b^2 + c^2 \stackrel{(4)}{\ge} \dfrac{(a + b)^2}{2} + c^2 \stackrel{(5)}{\ge} \dfrac{\left(\dfrac{a + b}{\sqrt{2}} + c\right)^2}{2} \stackrel{(6)}{\ge} \dfrac{(\sqrt{2ab} + c)^2}{2}$.

Đẳng thức ở (4) xảy ra khi và chỉ khi $a = b$ ($c$ tùy ý); đẳng thức ở (5) xảy ra khi và chỉ khi $\dfrac{a + b}{\sqrt{2}} = c$; đẳng thức ở (6) xảy ra khi và chỉ khi $a = b = \dfrac{c}{\sqrt{2}}$, đây cũng là điều kiện để (4), (5) và (6) đồng thời xảy ra đẳng thức.

Việc chứng minh các BĐT trên khá đơn giản, xin dành cho bạn đọc. Sau đây là một số thí dụ minh hoạ.

**Thí dụ 1.** *Tìm giá trị nhỏ nhất của biểu thức*

$$M = \frac{4(a^4 + b^4)}{a^2 + b^2} - \frac{(a + b)^2}{2} + \frac{1}{a^2} + \frac{1}{b^2}$$

*trong đó $a, b$ là hai số thực dương.*

**Lời giải.** Ta có

$$M \ge \frac{4(a^2 + b^2)^2}{2} \cdot \frac{1}{a^2 + b^2} - (a^2 + b^2) + \frac{4}{a^2 + b^2} = a^2 + b^2 + \frac{4}{a^2 + b^2} = t + \frac{4}{t} = f(t),$$

với $t = a^2 + b^2$, $t \in (0; +\infty)$. Ta có

$$f'(t) = 1 - \frac{4}{t^2}; \quad f'(t) = 0 \Leftrightarrow t = \pm 2.$$

Lập bảng biến thiên hàm số $f(t)$ trên khoảng $(0; +\infty)$, tìm được $\min_{t \in (0; +\infty)} f(t) = 4$, đạt được khi $t = 2$. Từ đó tìm được GTNN của biểu thức $M$ bằng $4$, đạt được khi $a = b = 1$. $\blacksquare$

**Nhận xét.**

1) Đặt $a = x^2 + y^2$, $b = 2xy$, với $x, y$ là các số thực dương cho trước. Ta có:

**Bài toán 1.** *Tìm giá trị nhỏ nhất của biểu thức*

$$M_1 = \frac{4\big((x^2 + y^2)^4 + 16x^4 y^4\big)}{(x^2 + y^2)^2 + 4x^2 y^2} - \frac{(x + y)^4}{2} + \frac{1}{(x^2 + y^2)^2} + \frac{1}{4x^2 y^2},$$

*trong đó $x, y$ là các số thực dương.*

2) Đặt $a = x + y$, $b = 2z$, với $x, y, z$ là các số thực dương cho trước. Ta có:

**Bài toán 2.** *Chứng minh bất đẳng thức*

$$\frac{4\big((x + y)^4 + 16z^4\big)}{(x + y)^2 + 4z^2} + \frac{1}{(x + y)^2} + \frac{1}{4z^2} \ge 4 + \frac{(x + y + 2z)^2}{2},$$

*trong đó $x, y, z$ là các số thực dương.*

**Thí dụ 2.** *Tìm giá trị lớn nhất của biểu thức*

$$P = 2\ln(a + b) - \frac{1}{2}\ln 2(a^2 + b^2) - \frac{1}{4}\sqrt{2\left(\frac{1}{a^2} + \frac{1}{b^2}\right)}\,(a + b)^2,$$

*trong đó $a, b$ là các số thực dương thoả mãn $a^2 + b^2 \le \dfrac{2}{9}$.*

**Lời giải.** Ta có $a + b \le \sqrt{2(a^2 + b^2)}$ suy ra $\ln(a + b) \le \ln\sqrt{2(a^2 + b^2)}$

$$\Rightarrow -\ln(a + b) \ge -\ln\sqrt{2(a^2 + b^2)} = -\frac{1}{2}\ln 2(a^2 + b^2).$$

$$\frac{1}{a} + \frac{1}{b} \le \sqrt{2\left(\frac{1}{a^2} + \frac{1}{b^2}\right)} \Rightarrow 4(a + b) \le \left(\frac{1}{a} + \frac{1}{b}\right)(a + b)^2 \le \sqrt{2\left(\frac{1}{a^2} + \frac{1}{b^2}\right)}\,(a + b)^2.$$

Do đó $P \le \ln(a + b) - (a + b) = \ln t - t = f(t)$, với $0 < t = a + b \le \sqrt{2(a^2 + b^2)} \le \dfrac{2}{3}$.

Lập bảng biến thiên hàm số $f(t)$ trên $\left(0; \dfrac{2}{3}\right]$, tìm được $\max_{t \in (0; \frac{2}{3}]} f(t) = \ln\dfrac{2}{3} - \dfrac{2}{3}$ đạt được khi $t = \dfrac{2}{3}$. Từ đó tìm được GTLN của biểu thức $P$ bằng $\ln\dfrac{2}{3} - \dfrac{2}{3}$, đạt được khi $a = b = \dfrac{1}{3}$. $\blacksquare$

**Nhận xét.**

1) Đặt $a = \sqrt{x^2 + y^2}$, $b = \sqrt{2xy}$, với $x, y$ là các số thực dương cho trước. Ta có:

**Bài toán 3.** *Tìm giá trị lớn nhất của biểu thức*

$$P_1 = 2\ln\left(\sqrt{x^2 + y^2} + \sqrt{2xy}\right) - \frac{1}{2}\ln 2(x + y)^2 - \frac{1}{4}\sqrt{2\left(\frac{1}{x^2 + y^2} + \frac{1}{2xy}\right)}\,(x + y)^4$$

*trong đó $x, y$ là các số thực dương thoả mãn $x + y \le \dfrac{\sqrt{2}}{3}$.*

3) Đặt $a = \sqrt{x + y}$, $b = \sqrt{2z}$, với $x, y, z$ là các số dương cho trước. Ta có:

**Bài toán 4.** *Cho $x, y, z$ là các số thực dương thoả mãn $x + y + 2z \le \dfrac{2}{9}$. Chứng minh rằng*

$$2\ln\left(\sqrt{x + y} + \sqrt{2z}\right) \le \frac{1}{2}\ln 2(x + y + 2z) + \frac{1}{4}\sqrt{2\left(\frac{1}{x + y} + \frac{1}{2z}\right)}\left(\sqrt{x + y} + \sqrt{2z}\right)^2 + \ln\frac{2}{3} - \frac{2}{3}.$$

*(Lưu ý: trong bản in của tạp chí có dấu in nhầm $\ge$ ở Bài toán 4 và chữ "giá trị nhỏ nhất" ở đầu đề Thí dụ 3.)*

**Thí dụ 3.** *Tìm giá trị lớn nhất của biểu thức*

$$N = -2(ab + bc + ca)^3 + 27a^2 b^2 c^2 - 3(a^2 + b^2 + c^2) + 6(ab + bc + ca)$$

*trong đó $a, b, c$ là các số thực không âm thoả mãn $a + b + c = \sqrt{3}$.*

**Lời giải.** Ta có:
- $ab + bc + ca \ge 3\sqrt[3]{ab \cdot bc \cdot ca} = 3\sqrt[3]{a^2 b^2 c^2}$, suy ra $27a^2 b^2 c^2 \le (ab + bc + ca)^3$;
- $a^2 + b^2 + c^2 \ge ab + bc + ca$, suy ra $-3(a^2 + b^2 + c^2) \le -3(ab + bc + ca)$.

Do đó

$$N \le -(ab + bc + ca)^3 + 3(ab + bc + ca) = -t^3 + 3t = f(t),$$

với $0 \le t = ab + bc + ca \le \dfrac{(a + b + c)^2}{3} = 1$.

Lập bảng biến thiên hàm số $f(t)$ trên đoạn $[0; 1]$, tìm được $\max_{t \in [0; 1]} f(t) = 2$, đạt được khi $t = 1$. Từ đó GTLN của biểu thức $N$ bằng $2$, đạt được khi $a = b = c = \dfrac{1}{\sqrt{3}}$. $\blacksquare$

**Nhận xét.** Ta có $a + b + c = \sqrt{3}$, suy ra $(a + b + c)^2 = 3$ và $ab + bc + ca = \dfrac{3 - (a^2 + b^2 + c^2)}{2}$. Từ đó chúng ta có hai bài toán sau:

**Bài toán 5.** *Tìm giá trị lớn nhất của biểu thức*

$$N_1 = -4\big(3 - (x^2 + y^2 + z^2)\big)^3 + 27x^2 y^2 z^2 - 6(x^2 + y^2 + z^2),$$

*trong đó $x, y, z$ là các số thực không âm thoả mãn $x + y + z = \sqrt{3}$.*

**Bài toán 6.** *Cho ba số thực không âm $x, y, z$ thoả mãn $x + y + z = \sqrt{3}$. Chứng minh rằng*

$$-6\sqrt{3}\left(\frac{xy + yz + zx}{x + y + z}\right)^3 + 81\left(\frac{xyz}{x + y + z}\right)^2 - 6(x^2 + y^2 + z^2) \le 11.$$

**Thí dụ 4.** *Tìm giá trị nhỏ nhất của biểu thức*

$$P = 5(a^2 + b^2 + c^2) - (a + b + \sqrt{2}c)^2 - \sqrt{\frac{(a + b)^2}{2} + c^2},$$

*trong đó $a, b, c$ là ba số thực dương thoả mãn $(a + b)^2 + 2c^2 \ge 2$.*

**Lời giải.** Ta có $(a + b + \sqrt{2}c)^2 \le 4(a^2 + b^2 + c^2)$, suy ra

$$-(a + b + \sqrt{2}c)^2 \ge -4(a^2 + b^2 + c^2). \tag{1}$$

$$\frac{(a + b)^2}{2} + c^2 \le a^2 + b^2 + c^2 \Rightarrow -\sqrt{\frac{(a + b)^2}{2} + c^2} \ge -\sqrt{a^2 + b^2 + c^2}. \tag{2}$$

Từ (1), (2) suy ra

$$P \ge a^2 + b^2 + c^2 - \sqrt{a^2 + b^2 + c^2} = t - \sqrt{t} = f(t),$$

với $t = a^2 + b^2 + c^2 \ge \dfrac{(a + b)^2}{2} + c^2 \ge 1$ (gt).

Lập bảng biến thiên hàm số $f(t)$ trên $[1; +\infty)$, tìm được $\min_{t \in [1; +\infty)} f(t) = 0$ đạt được khi $t = 1$. Từ đó GTNN của biểu thức $P$ bằng $0$, đạt được khi $a = b = \dfrac{1}{2}$, $c = \dfrac{\sqrt{2}}{2}$. $\blacksquare$

**Nhận xét.** Với dãy bất đẳng thức

$$a^2 + b^2 + c^2 \stackrel{(4)}{\ge} \frac{(a + b)^2}{2} + c^2 \stackrel{(5)}{\ge} \frac{\left(\dfrac{a + b}{\sqrt{2}} + c\right)^2}{2} \stackrel{(6)}{\ge} \frac{(\sqrt{2ab} + c)^2}{2},$$

ta có:

**Bài toán 7.** *Tìm giá trị nhỏ nhất của biểu thức*

$$P_1 = 5(x^2 + y^2 + z^2) - \frac{1}{2}(x + y + \sqrt{2}z)^2 - (\sqrt{2xy} + z)^2 - \sqrt{\frac{(x + y)^2}{2} + z^2}$$

*trong đó $x, y, z$ là các số không âm thoả mãn $\sqrt{2xy} + z \ge \sqrt{2}$.*

**Bài toán 8.** *Cho ba số thực không âm $x, y, z$ thoả mãn $x + y + \sqrt{2}z \ge \sqrt{2}$. Chứng minh rằng*

$$(x + y + \sqrt{2}z)^2 + \frac{1}{4}\left(\frac{(x + y)^2}{2} + z^2\right) + \frac{1}{4}(\sqrt{2xy} + z)^2 + \sqrt{\frac{(x + y)^2}{2} + z^2} \le 5(x^2 + y^2 + z^2).$$

Hi vọng rằng với bốn thí dụ và tám bài toán phát triển thêm sẽ giúp cho các thí sinh thật sự quen thuộc và tự tin hơn khi gặp bài toán dạng này. Để kết thúc bài viết, xin mời các bạn thử sức với hai bài toán sau:

1. Tìm giá trị nhỏ nhất của biểu thức

$$Q = 3(x^2 + y^2 + z^2) - (\sqrt{2xy} + z)^2 - \frac{1}{3}\sqrt{\frac{\dfrac{1}{2}(x + y)^2 + z^2}{\dfrac{1}{2}z^2 + xy + z\sqrt{2xy}}}$$

trong đó $x, y, z$ là các số không âm thoả mãn $\sqrt{2xy} + z \ge \dfrac{\sqrt{2}}{3}$.

2. Cho ba số thực không âm $x, y, z$ thoả mãn $x + y + \sqrt{2}z \ge \dfrac{2}{3}$. Chứng minh rằng

$$\frac{1}{2}(x + y + \sqrt{2}z)^2 + \frac{1}{2}(\sqrt{2xy} + z)^2 + 3\left(\frac{(x + y)^2}{2} + z^2\right) \le \frac{1}{4} + 7(x^2 + y^2 + z^2).$$
