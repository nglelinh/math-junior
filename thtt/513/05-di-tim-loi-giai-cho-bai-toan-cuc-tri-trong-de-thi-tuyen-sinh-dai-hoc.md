---
layout: thtt_article
title: "Đi tìm lời giải cho bài toán cực trị trong đề thi tuyển sinh vào Đại học"
slug: 05-di-tim-loi-giai-cho-bai-toan-cuc-tri-trong-de-thi-tuyen-sinh-dai-hoc
section: "Chuẩn bị cho kì thi THPT Quốc gia"
author: "Lê Xuân Dương (GV THCS Lý Thường Kiệt, Yên Mỹ, Hưng Yên)"
issue: 513
month: "03"
year: 2020
magazine_pages: "10–16"
pages: [12, 13, 14, 15, 16, 17, 18]
lang: vi
permalink: /thtt/513/05-di-tim-loi-giai-cho-bai-toan-cuc-tri-trong-de-thi-tuyen-sinh-dai-hoc/
---

<figure class="thtt-fig">
<img src="{{ '/public/thtt/513/photos/header-chuan-bi-thpt-qg.webp' | relative_url }}" alt="Mục Chuẩn bị cho kì thi THPT Quốc gia">
</figure>

Tìm cực trị của biểu thức là dạng toán khó trong đề thi đại học, song nó có điểm chung là đều quy về việc tìm cực trị của biểu thức một biến. Vậy việc quy về biểu thức một biến được thực hiện như thế nào. Trong phạm vi bài viết này xin trao đổi cùng các bạn cách làm đó.

**Bài toán 1.** *Cho hai số thực $x, y$ thay đổi thỏa mãn hệ thức $x^2 + y^2 = 1$. Tìm giá trị lớn nhất, nhỏ nhất của biểu thức $P = \dfrac{2(x^2 + 6xy)}{1 + 2xy + 2y^2}$.* *(Thi tuyển sinh vào Đại học khối B năm 2008)*

**Phân tích.** Nếu thay $1 = x^2 + y^2$ vào $P$ thì tử và mẫu của $P$ là các đa thức cùng bậc $2$, hơn nữa theo giả thiết $x^2 + y^2 = 1$ suy ra ít nhất một trong hai biến có giá trị khác $0$. Giả sử $y \ne 0$ ta chia cả tử và mẫu của $P$ cho $y^2$ rồi đặt $t = \dfrac{x}{y}$. Khi đó $P$ là một biểu thức mà tử và mẫu là các đa thức bậc hai biến $t$. Do đó ta có thể sử dụng điều kiện có nghiệm của phương trình bậc hai hoặc dùng công cụ đạo hàm để tìm cực trị của $P$.

**Lời giải.** Ta có:

$$P = \frac{2(x^2 + 6xy)}{x^2 + y^2 + 2xy + 2y^2} = \frac{2(x^2 + 6xy)}{x^2 + 2xy + 3y^2}.$$

Vì $x^2 + y^2 = 1$ nên nếu $y = 0$ thì $x^2 = 1 \Rightarrow P = 2x^2 = 2$.

Xét $y \ne 0$, chia cả tử và mẫu của $P$ cho $y^2$ ta được

$$P = \frac{2\left[\left(\dfrac{x}{y}\right)^2 + 6\left(\dfrac{x}{y}\right)\right]}{\left(\dfrac{x}{y}\right)^2 + 2\left(\dfrac{x}{y}\right) + 3}.$$

Đặt $t = \dfrac{x}{y}$, ta có $P = \dfrac{2(t^2 + 6t)}{t^2 + 2t + 3} \Leftrightarrow (P - 2)t^2 + 2(P - 6)t + 3P = 0 \quad (1)$.

- Với $P = 2$, phương trình $(1)$ có nghiệm $t = \dfrac{3}{4}$.
- Với $P \ne 2$, phương trình $(1)$ có nghiệm khi và chỉ khi $\Delta' = -2P^2 - 6P + 36 \ge 0 \Leftrightarrow -6 \le P \le 3$.

$P = 3$ khi $x = \dfrac{3}{\sqrt{10}}, y = \dfrac{1}{\sqrt{10}}$ hoặc $x = -\dfrac{3}{\sqrt{10}}, y = -\dfrac{1}{\sqrt{10}}$.

$P = -6$ khi $x = \dfrac{3}{\sqrt{13}}, y = -\dfrac{2}{\sqrt{13}}$ hoặc $x = -\dfrac{3}{\sqrt{13}}, y = \dfrac{2}{\sqrt{13}}$ *(bản in ghi nhầm $-\frac{12}{\sqrt{13}}$ ở nghiệm đầu)*.

Vậy giá trị lớn nhất của $P$ bằng $3$, giá trị nhỏ nhất của $P$ bằng $-6$.

**Bài toán 2.** *Cho $x, y$ là hai số thực dương thỏa mãn điều kiện $xy \le y - 1 \ (1)$. Tìm giá trị lớn nhất của biểu thức $P = \dfrac{x + y}{\sqrt{x^2 - xy + 3y^2}} - \dfrac{x - 2y}{6(x + y)}$.* *(Thi tuyển sinh vào Đại học khối D năm 2013)*

**Phân tích.** Ta thấy tử và mẫu của các biểu thức trong $P$ là các biểu thức đồng bậc nên ta chia cả tử và mẫu của mỗi biểu thức cho $x$ hoặc $y$ sau đó đặt $t = \dfrac{x}{y}$ ta được một biểu thức chỉ có một biến $t$. Sau đó ta đi tìm điều kiện xác định của $t$. Để xuất hiện $\dfrac{x}{y}$ ta chia cả hai vế của $(1)$ cho $y^2$ sau đó ta đi đánh giá vế phải của $(1)$.

**Lời giải.** Do $x > 0, y > 0, xy \le y - 1$ nên

$$0 < \frac{x}{y} \le \frac{y - 1}{y^2} = \frac{1}{y} - \frac{1}{y^2} = \frac{1}{4} - \left(\frac{1}{y} - \frac{1}{2}\right)^2 \le \frac{1}{4}.$$

Đặt $t = \dfrac{x}{y}$ suy ra $0 < t \le \dfrac{1}{4}$. Khi đó $P = \dfrac{t + 1}{\sqrt{t^2 - t + 3}} - \dfrac{t - 2}{6(t + 1)}$, với $0 < t \le \dfrac{1}{4}$. Xét hàm số $f(t) = \dfrac{t + 1}{\sqrt{t^2 - t + 3}} - \dfrac{t - 2}{6(t + 1)}$ với $0 < t \le \dfrac{1}{4}$. Ta có

$$f'(t) = \frac{7 - 3t}{2\sqrt{(t^2 - t + 3)^3}} - \frac{1}{2(t + 1)^2}.$$

Với $0 < t \le \dfrac{1}{4}$ ta có: $t^2 - t + 3 = t(t - 1) + 3 < 3$; $7 - 3t > 6$ và $t + 1 > 1$. Do đó

$$\frac{7 - 3t}{2\sqrt{(t^2 - t + 3)^3}} > \frac{7 - 3t}{6\sqrt{3}} > \frac{1}{\sqrt{3}} \quad \text{và} \quad -\frac{1}{2(t + 1)^2} > -\frac{1}{2}.$$

Suy ra $f'(t) > \dfrac{1}{\sqrt{3}} - \dfrac{1}{2} > 0$. Vậy $P = f(t) \le f\left(\dfrac{1}{4}\right) = \dfrac{\sqrt{5}}{3} + \dfrac{7}{30}$. Khi $x = \dfrac{1}{2}$ và $y = 2$, ta có $P = \dfrac{\sqrt{5}}{3} + \dfrac{7}{30}$. Vậy giá trị lớn nhất của $P$ là $\dfrac{\sqrt{5}}{3} + \dfrac{7}{30}$.

**Bài toán 3.** *Cho $a, b, c$ là các số thực dương. Tìm giá trị lớn nhất của biểu thức*

$$P = \frac{4}{\sqrt{a^2 + b^2 + c^2 + 4}} - \frac{9}{(a + b)\sqrt{(a + 2c)(b + 2c)}}.$$

*(Thi tuyển sinh vào Đại học khối B năm 2013)*

**Phân tích.** Ta thấy mẫu thứ hai là biểu thức bậc hai nên ta đặt $t = \sqrt{a^2 + b^2 + c^2 + 4}$. Khi đó ta đánh giá mẫu thứ hai nhỏ hơn hoặc bằng $k(a^2 + b^2 + c^2)$. Vì $a^2 + b^2 + c^2$ là đa thức đối xứng ba biến $a, b, c$ nên ta dự đoán dấu bằng xảy ra khi $a = b = c$. Do vậy ta sử dụng bất đẳng thức $\sqrt{xy} \le \dfrac{x + y}{2}$. Khi đó xuất hiện biểu thức $\dfrac{(a + b)(a + b + 4c)}{2}$, đánh giá: $\dfrac{(a + b)(a + b + 4c)}{2} = \dfrac{a^2 + b^2 + 2ab + 4ac + 4bc}{2} \le 2(a^2 + b^2 + c^2)$ sau đó đặt $t = \sqrt{a^2 + b^2 + c^2 + 4}$. Khi đó $P$ trở thành một biểu thức một biến $t$. Ta áp dụng công cụ đạo hàm để giải bài toán.

**Lời giải.** Ta có: $\sqrt{(a + 2c)(b + 2c)} \le \dfrac{a + b + 4c}{2}$

$$\Rightarrow (a + b)\sqrt{(a + 2c)(b + 2c)} \le \frac{(a + b)(a + b + 4c)}{2} = \frac{a^2 + b^2 + 2ab + 4ac + 4bc}{2} \le 2(a^2 + b^2 + c^2).$$

Từ đó $P \le \dfrac{4}{\sqrt{a^2 + b^2 + c^2 + 4}} - \dfrac{9}{2(a^2 + b^2 + c^2)}$.

Đặt $t = \sqrt{a^2 + b^2 + c^2 + 4}$, với $t > 2$. Suy ra $P \le \dfrac{4}{t} - \dfrac{9}{2(t^2 - 4)}$. Xét hàm số $f(t) = \dfrac{4}{t} - \dfrac{9}{2(t^2 - 4)}$, với $t > 2$. Ta có:

$$f'(t) = -\frac{4}{t^2} + \frac{9t}{(t^2 - 4)^2} = \frac{-(t - 4)(4t^3 + 7t^2 - 4t - 16)}{t^2(t^2 - 4)^2}.$$

Với $t > 2$ ta có: $4t^3 + 7t^2 - 4t - 16 = 4(t^3 - 4) + t(7t - 4) > 0$. Do đó $f'(t) = 0 \Leftrightarrow t = 4$.

<figure class="thtt-fig">
<img src="{{ '/public/thtt/513/figures/fig-05-bbt.svg' | relative_url }}" alt="Bảng biến thiên của hàm số f(t) trên (2; +∞)">
<figcaption>Bảng biến thiên của hàm số $f(t)$.</figcaption>
</figure>

Từ bảng biến thiên ta được $P \le \dfrac{5}{8}$, khi $a = b = c = 2$ ta có $P = \dfrac{5}{8}$. Vậy giá trị lớn nhất của $P$ là $\dfrac{5}{8}$.

**Bài toán 4.** *Cho $a$ và $b$ là các số thực dương thỏa mãn $2(a^2 + b^2) + ab = (a + b)(ab + 2) \ (1)$. Tìm giá trị nhỏ nhất của biểu thức*

$$P = 4\left(\frac{a^3}{b^3} + \frac{b^3}{a^3}\right) - 9\left(\frac{a^2}{b^2} + \frac{b^2}{a^2}\right).$$

*(Thi tuyển sinh vào Đại học khối B năm 2011)*

**Phân tích.** Ta dễ dàng đưa $P$ về một biểu thức mà trong nó chỉ có lũy thừa của $\dfrac{a}{b} + \dfrac{b}{a}$. Nếu đặt $t = \dfrac{a}{b} + \dfrac{b}{a}$, ta sẽ chuyển được $P$ về đa thức biến $t$. Vấn đề đặt ra là phải tìm được miền xác định của $t$. Muốn vậy ta phải chia cả hai vế của $(1)$ cho $ab$ để vế trái của $(1)$ xuất hiện $\dfrac{a}{b} + \dfrac{b}{a}$. Khi đó vế phải bằng $a + \dfrac{2}{a} + b + \dfrac{2}{b}$. Ta áp dụng bất đẳng thức $x + y \ge 2\sqrt{xy}$ để vế phải xuất hiện $\sqrt{\dfrac{a}{b}} + \sqrt{\dfrac{b}{a}}$ vì $\dfrac{\sqrt{a}}{\sqrt{b}} + \dfrac{\sqrt{b}}{\sqrt{a}} = \sqrt{\left(\dfrac{\sqrt{a}}{\sqrt{b}} + \dfrac{\sqrt{b}}{\sqrt{a}}\right)^2} = \sqrt{\dfrac{a}{b} + \dfrac{b}{a} + 2}$.

**Lời giải.** Theo giả thiết ta có $2(a^2 + b^2) + ab = (a + b)(ab + 2)$. Từ đây suy ra:

$$2\left(\frac{a}{b} + \frac{b}{a}\right) + 1 = \left(\frac{1}{a} + \frac{1}{b}\right)(ab + 2) \Leftrightarrow 2\left(\frac{a}{b} + \frac{b}{a}\right) + 1 = a + \frac{2}{b} + b + \frac{2}{a}.$$

Áp dụng bất đẳng thức Cauchy ta có:

$$\left(a + \frac{2}{b}\right) + \left(b + \frac{2}{a}\right) \ge 2\sqrt{2}\left(\sqrt{\frac{a}{b}} + \sqrt{\frac{b}{a}}\right).$$

Đặt $t = \dfrac{a}{b} + \dfrac{b}{a}$ ta suy ra: $2t + 1 \ge 2\sqrt{2}\sqrt{t + 2} \Rightarrow 4t^2 - 4t - 15 \ge 0 \Rightarrow t \ge \dfrac{5}{2}$. Suy ra

$$P = 4(t^3 - 3t) - 9(t^2 - 2) = 4t^3 - 9t^2 - 12t + 18 = f(t).$$

$f'(t) = 12t^2 - 18t - 12$, $f'(t) = 0 \Leftrightarrow t = -\dfrac{1}{2}$ hoặc $t = 2 \Rightarrow \min f(t) = -\dfrac{23}{4}$ khi $t = \dfrac{5}{2}$. Vậy $\min P = -\dfrac{23}{4}$ khi $a = 1$ và $b = 2$ hoặc $a = 2$ và $b = 1$.

**Bài toán 5.** *Cho $x, y, z$ là ba số thực thuộc đoạn $[1; 4]$ và $x \ge y; x \ge z$. Tìm giá trị nhỏ nhất của biểu thức $P = \dfrac{x}{2x + 3y} + \dfrac{y}{y + z} + \dfrac{z}{z + x}$.* *(Thi tuyển sinh vào Đại học khối A năm 2011)*

**Phân tích.** Ta thấy tử và mẫu các phân thức của $P$ là các đa thức đồng bậc nên ta chia cả tử và mẫu của mỗi phân thức cho biến trên tử của phân thức đó ta được: $P = \dfrac{\dfrac{x}{y}}{2\dfrac{x}{y} + 3} + \dfrac{1}{1 + \dfrac{z}{y}} + \dfrac{1}{1 + \dfrac{x}{z}}$. Nếu đặt $t = \sqrt{\dfrac{x}{y}}; a = \dfrac{z}{y}; b = \dfrac{x}{z}$, thì $P = \dfrac{t^2}{2t^2 + 3} + \dfrac{1}{1 + a} + \dfrac{1}{1 + b}$. Ta phải đánh giá $\dfrac{1}{1 + a} + \dfrac{1}{1 + b}$ lớn hơn hoặc bằng một biểu thức của biến $t$. Mặt khác ta thấy $ab = t^2$. Vì $ab = \dfrac{x}{y} \ge 1$ nên ta nhớ tới bất đẳng thức $\dfrac{1}{1 + a} + \dfrac{1}{1 + b} \ge \dfrac{2}{1 + \sqrt{ab}} = \dfrac{2}{1 + t}$. Đến đây bài toán đã có lời giải.

**Lời giải.** Trước hết ta chứng minh: $\dfrac{1}{1 + a} + \dfrac{1}{1 + b} \ge \dfrac{2}{1 + \sqrt{ab}} \ (1)$, với $a, b$ là các số dương và $ab \ge 1$. Thật vậy:

$$(1) \Leftrightarrow (a + b + 2)(1 + \sqrt{ab}) \ge 2(1 + a)(1 + b) \Leftrightarrow (a + b)\sqrt{ab} + 2\sqrt{ab} \ge a + b + 2ab \Leftrightarrow (\sqrt{ab} - 1)(\sqrt{a} - \sqrt{b})^2 \ge 0.$$

BĐT này luôn đúng với $a, b$ là các số dương và $ab \ge 1$. Dấu bằng xảy ra khi $a = b$ hoặc $ab = 1$.

Áp dụng $(1)$ với $x$ và $y$ thuộc đoạn $[1; 4]$ và $x \ge y$ ta có:

$$P = \frac{x}{2x + 3y} + \frac{1}{1 + \dfrac{z}{y}} + \frac{1}{1 + \dfrac{x}{z}} \ge \frac{\dfrac{x}{y}}{2\dfrac{x}{y} + 3} + \frac{2}{1 + \sqrt{\dfrac{x}{y}}}.$$

Dấu bằng xảy ra $\Leftrightarrow \dfrac{z}{y} = \dfrac{x}{z}$ hoặc $\dfrac{x}{y} = 1$.

Đặt $\sqrt{\dfrac{x}{y}} = t$, $t \in [1; 2]$, khi đó $P \ge \dfrac{t^2}{2t^2 + 3} + \dfrac{2}{1 + t}$.

Xét hàm số $f(t) = \dfrac{t^2}{2t^2 + 3} + \dfrac{2}{1 + t}$, $t \in [1; 2]$; có

$$f'(t) = \frac{-2[t^3(4t - 3) + 3t(2t - 1) + 9]}{(2t^2 + 3)^2(1 + t)^2} < 0 \Rightarrow f(t) \ge f(2) = \frac{34}{33}.$$

Dấu bằng xảy ra khi và chỉ khi $t = 2 \Leftrightarrow \dfrac{x}{y} = 4 \Rightarrow \begin{cases} x = 4y \\ z = \sqrt{xy} \end{cases}$, chẳng hạn: $x = 4, y = 1$ và $z = 2$. Vậy giá trị nhỏ nhất của $P$ bằng $\dfrac{34}{33}$ khi $x = 4, y = 1, z = 2$.

**Bài toán 6.** *Cho hai số thực $x, y$ thỏa mãn điều kiện $1 \le x \le 2; 1 \le y \le 2$. Tìm giá trị nhỏ nhất của biểu thức*

$$P = \frac{x + 2y}{x^2 + 3y + 5} + \frac{y + 2x}{y^2 + 3x + 5} + \frac{1}{4(x + y - 1)}.$$

*(Thi tuyển sinh vào Đại học khối D năm 2014)*

**Phân tích.** Đặt $t = x + y$. Ta đánh giá mẫu thứ nhất và mẫu thứ hai nhỏ hơn hoặc bằng các biểu thức của $x + y$. Muốn vậy ta sử dụng điều kiện ban đầu của $x$ và $y$ thuộc đoạn $[1; 2]$. Do $1 \le x \le 2$ nên $(x - 1)(x - 2) \le 0 \Rightarrow x^2 + 2 \le 3x$. Tương tự có $y^2 + 2 \le 3y$. Suy ra

$$P \ge \frac{x + 2y}{3x + 3y + 3} + \frac{y + 2x}{3x + 3y + 3} + \frac{1}{4(x + y - 1)} = \frac{x + y}{x + y + 1} + \frac{1}{4(x + y - 1)}.$$

**Lời giải.** Do $1 \le x \le 2$, nên $(x - 1)(x - 2) \le 0 \Rightarrow x^2 + 2 \le 3x$. Tương tự có $y^2 + 2 \le 3y$. Suy ra

$$P \ge \frac{x + 2y}{3x + 3y + 3} + \frac{y + 2x}{3x + 3y + 3} + \frac{1}{4(x + y - 1)} = \frac{x + y}{x + y + 1} + \frac{1}{4(x + y - 1)}.$$

Đặt $t = x + y \Rightarrow 2 \le t \le 4$. Xét hàm số $f(t) = \dfrac{t}{t + 1} + \dfrac{1}{4(t - 1)}$ với $2 \le t \le 4$.

Ta có $f'(t) = \dfrac{1}{(t + 1)^2} - \dfrac{1}{4(t - 1)^2}$, suy ra $f'(t) = 0 \Leftrightarrow t = 3$.

Mà $f(2) = \dfrac{11}{12}$; $f(3) = \dfrac{7}{8}$; $f(4) = \dfrac{53}{60}$ nên $f(t) \ge f(3) = \dfrac{7}{8}$. Do đó $P \ge \dfrac{7}{8}$. Khi $x = 1, y = 2$, thì $P = \dfrac{7}{8}$. Vậy giá trị nhỏ nhất của $P$ là $\dfrac{7}{8}$.

**Bài toán 7.** *Cho $x, y, z$ là ba số thực thỏa mãn $x + y + z = 0$ và $x^2 + y^2 + z^2 = 1$. Tìm giá trị lớn nhất của $P = x^5 + y^5 + z^5$.* *(Thi tuyển sinh vào Đại học khối B năm 2012)*

**Phân tích.** Ta phải dồn về một biến $x$. Vì $y^5 + z^5$ là đa thức đối xứng với hai biến $y, z$ nên $y^5 + z^5$ viết được dưới dạng $y + z; yz$ do đó ta phải tính được $y + z, yz$ theo $x$. Từ điều kiện $x + y + z = 0 \Rightarrow y + z = -x$. Vì $0 = (x + y + z)^2 = x^2 + y^2 + z^2 + 2x(y + z) + 2yz$, nên $yz = x^2 - \dfrac{1}{2}$. Sau đó thay $y + z = -x$; $yz = x^2 - \dfrac{1}{2}$ vào $P$ thì $P$ là đa thức của một biến $x$. Bây giờ để tìm điều kiện xác định của $x$, ta dựa vào bất đẳng thức: $x^2 - \dfrac{1}{2} = yz \le \dfrac{y^2 + z^2}{2} = \dfrac{1 - x^2}{2}$.

**Lời giải.** Vì $x + y + z = 0 \Rightarrow y + z = -x$; $x^2 + y^2 + z^2 = 1$; $0 = (x + y + z)^2 = x^2 + y^2 + z^2 + 2x(y + z) + 2yz$; nên $yz = x^2 - \dfrac{1}{2}$. Mặt khác $yz \le \dfrac{y^2 + z^2}{2} = \dfrac{1 - x^2}{2}$. Suy ra: $x^2 - \dfrac{1}{2} \le \dfrac{1 - x^2}{2}$ do đó: $-\dfrac{\sqrt{6}}{3} \le x \le \dfrac{\sqrt{6}}{3}$. Khi đó

$$\begin{aligned}
P &= x^5 + (y^3 + z^3)(y^2 + z^2) - y^2z^2(y + z) \\
  &= x^5 + (1 - x^2)[(y^2 + z^2)(y + z) - yz(y + z)] + \left(x^2 - \frac{1}{2}\right)^2 x \\
  &= x^5 + (1 - x^2)\left[-x(1 - x^2) + x\left(x^2 - \frac{1}{2}\right)\right] + \left(x^2 - \frac{1}{2}\right)^2 x = \frac{5}{4}(2x^3 - x).
\end{aligned}$$

Xét hàm số $f(x) = 2x^3 - x$ trên $\left[-\dfrac{\sqrt{6}}{3}; \dfrac{\sqrt{6}}{3}\right]$ $\Rightarrow f'(x) = 6x^2 - 1$; $f'(x) = 0 \Leftrightarrow x = \pm \dfrac{\sqrt{6}}{6}$. Ta có

$$f\left(-\frac{\sqrt{6}}{3}\right) = f\left(\frac{\sqrt{6}}{6}\right) = -\frac{\sqrt{6}}{9}, \quad f\left(\frac{\sqrt{6}}{3}\right) = f\left(-\frac{\sqrt{6}}{6}\right) = \frac{\sqrt{6}}{9}.$$

Do đó $f(x) \le \dfrac{\sqrt{6}}{9} \Rightarrow P \le \dfrac{5\sqrt{6}}{36}$, $\forall x \in \left[-\dfrac{\sqrt{6}}{3}; \dfrac{\sqrt{6}}{3}\right]$. Khi $x = \dfrac{\sqrt{6}}{3}, y = z = -\dfrac{\sqrt{6}}{6}$ thì dấu bằng xảy ra. Vậy giá trị lớn nhất của $P$ là $\dfrac{5\sqrt{6}}{36}$.

**Bài toán 8.** *Cho $x, y, z$ là các số thực không âm thỏa mãn điều kiện $x^2 + y^2 + z^2 = 2$. Tìm giá trị lớn nhất của biểu thức*

$$P = \frac{x^2}{x^2 + yz + x + 1} + \frac{y + z}{x + y + z + 1} - \frac{1 + yz}{9}.$$

*(Thi tuyển sinh vào Đại học khối A năm 2014)*

**Phân tích.** Đặt $t = x + y + z$. Nếu thay $1 = \dfrac{x^2 + y^2 + z^2}{2}$ thì tử phân thức thứ ba là đa thức bậc hai nên ta đánh giá nó lớn hơn hoặc bằng một biểu thức của $(x + y + z)^2$. Ta đi chứng minh

$$\begin{aligned}
&\frac{x^2}{x^2 + yz + x + 1} + \frac{y + z}{x + y + z + 1} \le \frac{x + y + z}{x + y + z + 1} \\
\Leftrightarrow{} &\frac{x^2}{x^2 + yz + x + 1} \le \frac{x}{x + y + z + 1} \\
\Leftrightarrow{} &x^2 + yz + x + 1 \ge x(x + y + z + 1) \\
\Leftrightarrow{} &yz + 1 \ge x(y + z) \Leftrightarrow 2yz + 2 \ge 2x(y + z) \\
\Leftrightarrow{} &x^2 + (y + z)^2 \ge 2x(y + z) \quad (\text{luôn đúng}).
\end{aligned}$$

Dấu bằng xảy ra khi và chỉ khi $x = y + z$.

**Lời giải.** Ta có: $2 + 2yz = x^2 + y^2 + z^2 + 2yz = x^2 + (y + z)^2 \ge 2x(y + z) \Rightarrow 1 + yz \ge x(y + z)$. Dấu bằng xảy ra khi và chỉ khi $x = y + z$ $\Rightarrow x^2 + yz + x + 1 \ge x(x + y + z + 1)$.

Mặt khác $2(1 + yz) = x^2 + (y + z)^2 \ge \dfrac{(x + y + z)^2}{2} \Rightarrow \dfrac{1 + yz}{9} \ge \dfrac{(x + y + z)^2}{36}$.

Dấu bằng xảy ra khi và chỉ khi $x = y + z$. Do đó

$$P \le \frac{x^2}{x(x + y + z + 1)} + \frac{y + z}{x + y + z + 1} - \frac{(x + y + z)^2}{36} = \frac{x + y + z}{x + y + z + 1} - \frac{(x + y + z)^2}{36}.$$

Đặt $t = x + y + z \Rightarrow t \ge 0$, $t^2 = (x + y + z)^2 \le 3(x^2 + y^2 + z^2) = 6 \Rightarrow 0 \le t \le \sqrt{6}$. Xét hàm số $f(t) = \dfrac{t}{t + 1} - \dfrac{t^2}{36}$ với $0 \le t \le \sqrt{6}$. Ta có

$$f'(t) = \frac{1}{(t + 1)^2} - \frac{t}{18} = -\frac{(t - 2)(t^2 + 4t + 9)}{18(t + 1)^2},$$

$f'(t) = 0 \Leftrightarrow t = 2$. Ta có $f(0) = 0$; $f(2) = \dfrac{5}{9}$ và $f(\sqrt{6}) = \dfrac{31}{30} - \dfrac{\sqrt{6}}{5}$, nên $f(t) \le \dfrac{5}{9}$, với $0 \le t \le \sqrt{6}$. Do đó $P \le \dfrac{5}{9}$. Vậy giá trị lớn nhất của $P = \dfrac{5}{9}$ khi $x = y = 1, z = 0$.

**Bài toán 9.** *Cho các số thực dương $a, b, c$ thỏa mãn điều kiện $(a + c)(b + c) = 4c^2 \ (1)$. Tìm giá trị nhỏ nhất của biểu thức*

$$P = \frac{32a^3}{(b + 3c)^3} + \frac{32b^3}{(a + 3c)^3} - \frac{\sqrt{a^2 + b^2}}{c}.$$

*(Thi tuyển sinh vào Đại học khối A năm 2013)*

**Phân tích.** Vì cả ba mẫu của $P$ đều có biến $c$, hơn nữa tử và mẫu của các biểu thức của $P$ là các biểu thức cùng bậc, nên ta chia cả tử và mẫu của phân thức thứ nhất và phân thức thứ hai cho $c^3$ và chia cả tử và mẫu của biểu thức thứ ba cho $c$. Nếu đặt $x = \dfrac{a}{c}, y = \dfrac{b}{c}$, thì $P = \dfrac{32x^3}{(y + 3)^3} + \dfrac{32y^3}{(x + 3)^3} - \sqrt{x^2 + y^2}$. $P$ là biểu thức đối xứng với hai biến $x, y$ nên ta dồn $P$ thành biểu thức một biến. Do đó biến đổi $P$ làm xuất hiện $x + y$ và $xy$. Vì $\dfrac{x^3}{(y + 3)^3} + \dfrac{y^3}{(x + 3)^3} \ (2)$ có dạng $A^3 + B^3$ nên ta biến đổi $(2)$ dựa vào hằng đẳng thức $A^3 + B^3 = (A + B)^3 - 3AB(A + B)$ hoặc đánh giá $A^3 + B^3 \ge \dfrac{(A + B)^3}{4}$. Khi đó nếu đặt $t = x + y$ thì phải tính được $xy$ theo $x + y$. Muốn vậy chia cả hai vế của $(1)$ cho $c^2$ rồi đặt $x = \dfrac{a}{c}, y = \dfrac{b}{c}$ thì được $(1 + x)(1 + y) = 4 \Rightarrow xy + x + y = 3 \Rightarrow xy = 3 - x - y$.

**Lời giải.** Đặt $x = \dfrac{a}{c}; y = \dfrac{b}{c}$. Khi đó $P = \dfrac{32x^3}{(y + 3)^3} + \dfrac{32y^3}{(x + 3)^3} - \sqrt{x^2 + y^2}$.

Với mọi $u > 0; v > 0$ ta có: $u^3 + v^3 = (u + v)^3 - 3uv(u + v) \ge (u + v)^3 - \dfrac{3}{4}(u + v)^3 = \dfrac{(u + v)^3}{4}$, do đó:

$$\frac{32x^3}{(y + 3)^3} + \frac{32y^3}{(x + 3)^3} \ge 8\left(\frac{x}{y + 3} + \frac{y}{x + 3}\right)^3 = 8\left(\frac{(x + y)^2 - 2xy + 3x + 3y}{xy + 3x + 3y + 9}\right)^3.$$

Từ $(1)$ ta có: $xy = 3 - x - y$, thay vào biểu thức trên ta được:

$$\frac{32x^3}{(y + 3)^3} + \frac{32y^3}{(x + 3)^3} \ge 8\left(\frac{(x + y - 1)(x + y + 6)}{2(x + y + 6)}\right)^3 = (x + y - 1)^3.$$

$$P \ge (x + y - 1)^3 - \sqrt{x^2 + y^2} = (x + y - 1)^3 - \sqrt{(x + y)^2 - 2xy} = (x + y - 1)^3 - \sqrt{(x + y)^2 + 2(x + y) - 6}.$$

Đặt $t = x + y$ suy ra $t > 0$ và $P \ge (t - 1)^3 - \sqrt{t^2 + 2t - 6}$. Ta có:

$$3 = x + y + xy \le (x + y) + \frac{(x + y)^2}{4} = t + \frac{t^2}{4}$$

nên $(t - 2)(t + 6) \ge 0$. Do đó $t \ge 2$. Xét hàm số $f(t) = (t - 1)^3 - \sqrt{t^2 + 2t - 6}$, với $t \ge 2$. Ta có $f'(t) = 3(t - 1)^2 - \dfrac{t + 1}{\sqrt{t^2 + 2t - 6}}$. Với mọi $t \ge 2$, ta có: $3(t - 1)^2 \ge 3$ và

$$\frac{t + 1}{\sqrt{t^2 + 2t - 6}} = \sqrt{1 + \frac{7}{(t + 1)^2 - 7}} \le \sqrt{1 + \frac{7}{2}} = \frac{3\sqrt{2}}{2}$$

nên $f'(t) \ge 3 - \dfrac{3\sqrt{2}}{2} > 0$.

Suy ra $f(t) \ge f(2) = 1 - \sqrt{2}$. Do đó $P \ge 1 - \sqrt{2}$. Khi $a = b = c$, thì $P = 1 - \sqrt{2}$. Do đó giá trị nhỏ nhất của $P$ bằng $1 - \sqrt{2}$.

**Bài toán 10.** *Cho các số thực $x, y, z$ thỏa mãn điều kiện $x + y + z = 0$. Tìm giá trị nhỏ nhất của biểu thức*

$$P = 3^{\lvert x - y \rvert} + 3^{\lvert y - z \rvert} + 3^{\lvert z - x \rvert} - \sqrt{6x^2 + 6y^2 + 6z^2}.$$

*(Thi tuyển sinh vào Đại học khối A năm 2013)*

**Phân tích.** Ta dự đoán $\min P = 3$ khi $x = y = z = 0$. Nếu đặt $t = x^2 + y^2 + z^2$, đánh giá $3^{\lvert x - y \rvert} + 3^{\lvert y - z \rvert} + 3^{\lvert z - x \rvert}$ lớn hơn hoặc bằng một biểu thức của $x^2 + y^2 + z^2$ thì ta khó có thể chứng minh được $P \ge 3$ (điều này dành cho bạn đọc). Do đó ta đặt $a = \lvert x - y \rvert, b = \lvert y - z \rvert, c = \lvert z - x \rvert$. Sau đó đánh giá $P \ge A$ với $A$ là tổng của ba biểu thức biến $a, b, c$. Muốn vậy ta đánh giá $\sqrt{6x^2 + 6y^2 + 6z^2}$ nhỏ hơn hoặc bằng biểu thức của $a + b + c$ $\Leftrightarrow a + b + c \ge k\sqrt{a^2 + b^2 + c^2} \Leftrightarrow (a + b + c)^2 \ge k^2(a^2 + b^2 + c^2) \Leftrightarrow ab + bc + ca \ge m(a^2 + b^2 + c^2) \Leftrightarrow ab + ac \ge na^2 \Leftrightarrow b + c \ge na$. Điều này luôn đúng với $n = 1$.

**Lời giải.** Từ $x + y + z = 0 \Rightarrow (x + y + z)^2 = 0 \Rightarrow x^2 + y^2 + z^2 = -2(xy + yz + zx)$. Do đó

$$6(x^2 + y^2 + z^2) = 2\left(\lvert x - y \rvert^2 + \lvert y - z \rvert^2 + \lvert z - x \rvert^2\right).$$

Vậy nếu đặt $a = \lvert x - y \rvert, b = \lvert y - z \rvert, c = \lvert z - x \rvert$, thì $a, b, c \ge 0$ và $a + b \ge c; b + c \ge a; c + a \ge b$. Ta có:

$$P = 3^a + 3^b + 3^c - \sqrt{2(a^2 + b^2 + c^2)}.$$

Vì $b + c \ge a$ nên $a(b + c) \ge a^2$. Tương tự có $b(c + a) \ge b^2$, $c(a + b) \ge c^2$. Cộng ba bất đẳng thức trên ta được: $2(ab + bc + ca) \ge a^2 + b^2 + c^2 \Rightarrow (a + b + c)^2 \ge 2(a^2 + b^2 + c^2)$.

Suy ra $a + b + c \ge \sqrt{2(a^2 + b^2 + c^2)}$, do đó:

$$P \ge 3^a + 3^b + 3^c - (a + b + c) = (3^a - a) + (3^b - b) + (3^c - c).$$

Xét hàm số $f(x) = 3^x - x$ với $x \ge 0$. Ta có: $f'(x) = 3^x \ln 3 - 1 > 0$ nên hàm số $f(x)$ đồng biến trên $[0; +\infty) \Rightarrow f(x) \ge f(0) = 1$.

Suy ra $P \ge 3$, đẳng thức xảy ra khi và chỉ khi $x = y = z = 0$. Vậy $\min P = 3$.
