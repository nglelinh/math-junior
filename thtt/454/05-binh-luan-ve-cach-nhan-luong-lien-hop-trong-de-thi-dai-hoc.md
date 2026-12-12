---
layout: thtt_article
title: "Bình luận về cách nhân lượng liên hợp trong đề thi đại học các năm gần đây"
slug: "05-binh-luan-ve-cach-nhan-luong-lien-hop-trong-de-thi-dai-hoc"
section: "Chuẩn bị cho kì thi tốt nghiệp THPT và thi vào Đại học"
author: "Nguyễn Ngọc Duyệt – Phạm Bình Nguyên (GV Trường THPT Kon Tum)"
issue: 454
month: "04"
year: 2015
magazine_pages: "5–8"
pages: "5–8"
lang: vi
permalink: /thtt/454/05-binh-luan-ve-cach-nhan-luong-lien-hop-trong-de-thi-dai-hoc/
---

*Chúng ta thấy rằng trong đề thi Đại học các năm gần đây, các bài phương trình (PT), bất phương trình (BPT), hệ phương trình (HPT) được giải bằng cách nhân lượng liên hợp, đặt nhân tử chung đưa về PT, BPT tích là rất phổ biến. Nhiều bạn đọc thường đặt câu hỏi: Cơ sở để có cách giải như vậy là gì? Để giúp các em học sinh có cơ sở để tìm được lời giải bài toán bằng cách nhân lượng liên hợp, cũng như đón đầu câu về PT, BPT, HPT trong đề thi THPT Quốc gia sắp tới bài viết này trình bày cơ sở để có lời giải cho các câu về PT, BPT, HPT trong đề thi Đại học các năm trước đây thông qua một số thí dụ sau.*

**Thí dụ 1.** *(ĐH khối A – 2014)* Giải hệ phương trình:

$$\begin{cases} x\sqrt{12 - y} + \sqrt{y(12 - x^2)} = 12 & (1) \\ x^3 - 8x - 1 = 2\sqrt{y - 2} & (2) \end{cases}$$

**Lời giải.**  
*Cách 1.* ĐK: $\begin{cases} -2\sqrt{3} \le x \le 2\sqrt{3} \\ 2 \le y \le 12. \end{cases}$ Ta có:

$$x\sqrt{12 - y} \le \frac{x^2 + 12 - y}{2} \quad \text{và} \quad \sqrt{y(12 - x^2)} \le \frac{y + 12 - x^2}{2}.$$

Do đó $x\sqrt{12 - y} + \sqrt{y(12 - x^2)} \le \dfrac{x^2 + 12 - y}{2} + \dfrac{y + 12 - x^2}{2} = 12$.

Vậy PT (1) $\Leftrightarrow \begin{cases} x \ge 0 \\ y = 12 - x^2. \end{cases}$ Thay $y = 12 - x^2$ vào PT (2) ta được:

$$x^3 - 8x - 1 = 2\sqrt{10 - x^2} \Leftrightarrow x^3 - 8x - 3 + 2\left(1 - \sqrt{10 - x^2}\right) = 0$$

$$\Leftrightarrow (x - 3)\left(x^2 + 3x + 1 + \frac{2(x + 3)}{1 + \sqrt{10 - x^2}}\right) = 0 \tag{3}$$

Do $x \ge 0$ suy ra $x^2 + 3x + 1 + \dfrac{2(x + 3)}{1 + \sqrt{10 - x^2}} > 0$. Nên PT (3) $\Leftrightarrow x = 3$. Với $x = 3$ ta được $y = 3$. Vậy hệ phương trình có một nghiệm là $(3; 3)$.

*Cách 2.* Ta có:

$$(1) \Leftrightarrow \sqrt{y(12 - x^2)} = 12 - x\sqrt{12 - y} \Rightarrow y(12 - x^2) = 144 - 24x\sqrt{12 - y} + x^2(12 - y)$$

$$\Leftrightarrow 12y - 144 + 24x\sqrt{12 - y} - 12x^2 = 0 \Leftrightarrow 12x^2 - 24x\sqrt{12 - y} + 12(12 - y) = 0$$

$$\Leftrightarrow 12(x - \sqrt{12 - y})^2 = 0 \Leftrightarrow x = \sqrt{12 - y} \Leftrightarrow \begin{cases} x \ge 0 \\ y = 12 - x^2. \end{cases}$$

Thay $y = 12 - x^2$ vào PT (2) ta được $x^3 - 8x - 1 = 2\sqrt{10 - x^2} \Leftrightarrow (x - 3)\left[(x^2 + 3x + 1) + \dfrac{2(x + 3)}{\sqrt{10 - x^2} + 1}\right] = 0 \Leftrightarrow x = 3 \Rightarrow y = 3$. Thử lại ta được nghiệm của HPT là $(3; 3)$.

*Cách 3.* Đặt $\vec{a} = (x; \sqrt{12 - x^2}), \vec{b} = (\sqrt{12 - y}; \sqrt{y})$. Ta có $|\vec{a}| = |\vec{b}| = \sqrt{12}$.

PT (1) $\Leftrightarrow 2(x\sqrt{12 - y} + \sqrt{y(12 - x^2)}) = 2 \cdot 12 \Leftrightarrow 2\vec{a} \cdot \vec{b} = \vec{a}^2 + \vec{b}^2 \Leftrightarrow (\vec{a} - \vec{b})^2 = 0 \Leftrightarrow \vec{a} = \vec{b} \Rightarrow x = \sqrt{12 - y} \Leftrightarrow \begin{cases} x \ge 0 \\ y = 12 - x^2. \end{cases}$

Giải tiếp tương tự ta được nghiệm của HPT là $(3; 3)$.

*Bình luận:* Qua ba cách giải trên ta thấy rằng, phương trình (1) có thể được xử lý bằng nhiều cách khác nhau, nhưng sau khi thay $y = 12 - x^2$ vào phương trình (2) ta được PT $x^3 - 8x - 1 = 2\sqrt{10 - x^2}$ (3). Thì PT (3) được giải bằng cách nhân lượng liên hợp, đặt nhân tử chung đưa về tích là đơn giản nhất. Tuy nhiên căn cứ nào để ta biến đổi PT (3) thành PT $x^3 - 8x - 3 = 2(\sqrt{10 - x^2} - 1)$?
- Đầu tiên ta dùng Máy tính bỏ túi (MTBT) để thử nghiệm, ta thấy PT (3) có hai nghiệm là $x = -1$ và $x = 3$. Tuy nhiên ta chỉ quan tâm tới nghiệm $x = 3$ mà không quan tâm tới nghiệm $x = -1$ vì điều kiện có nghiệm là $x \ge 0$. Như vậy ta phải làm xuất hiện đại lượng $x - 3$ để đặt nhân tử chung, nghĩa là ta phải đưa PT (3) về dạng $(x - 3)f(x) = 0$. Muốn vậy ta phải tìm số $\alpha$ sao cho biểu thức $2\sqrt{10 - x^2} - \alpha$ sau khi nhân lượng liên hợp xuất hiện đại lượng $x - 3$.
- Do PT (3) chỉ có một nghiệm $x = 3$ nên cách đơn giản nhất để tìm $\alpha$ là ta thay $x = 3$ vào PT $2\sqrt{10 - x^2} - \alpha = 0$ ta tìm được $\alpha = 2$.
- Do đó ta có PT $x^3 - 8x - 1 = 2\sqrt{10 - x^2} \Leftrightarrow x^3 - 8x - 3 = 2\sqrt{10 - x^2} - 2$.

**Thí dụ 2.** *(ĐH khối B – 2014)* Giải hệ phương trình

$$\begin{cases} (1 - y)\sqrt{x - y} + x = 2 + (x - y - 1)\sqrt{y} & (1) \\ 2y^2 - 3x + 6y + 1 = 2\sqrt{x - 2y} - \sqrt{4x - 5y - 3} & (2) \end{cases}$$

**Lời giải.** ĐK: $\begin{cases} y \ge 0 \\ x - 2y \ge 0 \\ 4x - 5y - 3 \ge 0 \end{cases}$ $(*)$. Ta có:

$$\text{PT (1)} \Leftrightarrow (1 - y)(\sqrt{x - y} - 1) + (x - y - 1)(1 - \sqrt{y}) = 0 \tag{3}$$

$$\Leftrightarrow (1 - y)(x - y - 1)\left(\frac{1}{\sqrt{x - y} + 1} + \frac{1}{1 + \sqrt{y}}\right) = 0 \Leftrightarrow \left[\begin{aligned} y &= 1 \\ y &= x - 1. \end{aligned}\right.$$

- Với $y = 1$, thay vào PT (2) ta được: $9 - 3x = 0 \Leftrightarrow x = 3$.
- Với $y = x - 1$, ĐK $(*) \Leftrightarrow 1 \le x \le 2$. PT (2) trở thành: $2x^2 - x - 3 = \sqrt{2 - x}$

$$\Leftrightarrow 2(x^2 - x - 1) + (x - 1 - \sqrt{2 - x}) = 0 \Leftrightarrow (x^2 - x - 1)\left(2 + \frac{1}{x - 1 + \sqrt{2 - x}}\right) = 0$$

$$\Leftrightarrow x^2 - x - 1 = 0 \Leftrightarrow x = \frac{1 \pm \sqrt{5}}{2}.$$

Từ đó ta tìm được nghiệm của hệ phương trình là: $(3; 1), \left(\dfrac{1 + \sqrt{5}}{2}; \dfrac{-1 + \sqrt{5}}{2}\right)$.

*Bình luận:*
- Để tìm cơ sở biến đổi PT (1) thành PT (3): Thay $x = 3$ vào PT (1) dùng MTBT tìm được $y = 1$ và $y = 2$. Thay $x = 4$ vào PT (1) tìm được $y = 1$ và $y = 3$. Suy ra dự đoán PT (1) đưa được về dạng $(y - 1)(x - y - 1)h(x; y) = 0$.
- Đối với PT $2x^2 - x - 3 = \sqrt{2 - x}$ (4): Dùng MTBT thấy nghiệm gần đúng $x \approx 1,618033989\dots = \dfrac{1 + \sqrt{5}}{2}$, là nghiệm của $x^2 - x - 1 = 0$ hay $-x^2 + x + 1 = 0$. Để tìm đại lượng $\alpha = ax + b$ sao cho $\sqrt{2 - x} - (ax + b) = \dfrac{2 - x - (ax + b)^2}{\sqrt{2 - x} + (ax + b)}$ xuất hiện $-x^2 + x + 1$, ta cho $2 - x - (ax + b)^2 = -x^2 + x + 1 \Leftrightarrow (ax + b)^2 = x^2 - 2x + 1 \Rightarrow ax + b = x - 1$ *(bản in ghi nhầm $x + 1$ ở dòng suy ra)*.

**Thí dụ 3.** *(ĐH khối D – 2014)* Giải bất phương trình: $(x + 1)\sqrt{x + 2} + (x + 6)\sqrt{x + 7} \ge x^2 + 7x + 12$ (1).

**Lời giải.** ĐK: $x \ge -2$. Với điều kiện trên, BPT (1) tương đương với

$$(x + 1)(\sqrt{x + 2} - 2) + (x + 6)(\sqrt{x + 7} - 3) - (x^2 + 2x - 8) \ge 0$$

$$\Leftrightarrow (x + 1)\frac{x - 2}{\sqrt{x + 2} + 2} + (x + 6)\frac{x - 2}{\sqrt{x + 7} + 3} - (x - 2)(x + 4) \ge 0$$

$$\Leftrightarrow (x - 2)\left[\frac{x + 1}{\sqrt{x + 2} + 2} + \frac{x + 6}{\sqrt{x + 7} + 3} - (x + 4)\right] \ge 0 \tag{2}$$

Do $x \ge -2$ nên $\begin{cases} x + 2 \ge 0 \\ x + 6 > 0. \end{cases}$ Suy ra

$$\frac{x + 1}{\sqrt{x + 2} + 2} + \frac{x + 6}{\sqrt{x + 7} + 3} - (x + 4) = \frac{x + 2}{\sqrt{x + 2} + 2} - \frac{x + 2}{2} + \frac{x + 6}{\sqrt{x + 7} + 3} - \frac{x + 6}{2} - \frac{1}{\sqrt{x + 2} + 2} < 0.$$

Do đó BPT (2) $\Leftrightarrow x - 2 \le 0 \Leftrightarrow x \le 2$. So sánh với điều kiện ta được nghiệm của BPT là $-2 \le x \le 2$.

*Bình luận:* Thay dấu "$\ge$" bởi dấu "$=$", dùng MTBT thấy PT có nghiệm duy nhất $x = 2$. Khi đó giải hệ $\begin{cases} \sqrt{x + 2} - \alpha = 0 \\ \sqrt{x + 7} - \beta = 0 \end{cases}$ tại $x = 2$ ta tìm được $\alpha = 2, \beta = 3$.

**Thí dụ 4.** *(ĐH khối B – 2013)* Giải hệ phương trình

$$\begin{cases} 2x^2 + y^2 - 3xy + 3x - 2y + 1 = 0 & (1) \\ 4x^2 - y^2 + x + 4 = \sqrt{2x + y} + \sqrt{x + 4y} & (2) \end{cases}$$

**Lời giải.** ĐK: $\begin{cases} 2x + y \ge 0 \\ x + 4y \ge 0. \end{cases}$ Ta có PT (1) tương đương với

$$(x + 1 - y)(2x + 1 - y) = 0 \Leftrightarrow \left[\begin{aligned} y &= 2x + 1 \\ y &= x + 1. \end{aligned}\right.$$

- Với $y = 2x + 1$, thay vào PT (2) ta được: $\sqrt{4x + 1} + \sqrt{9x + 4} = 3 - 3x$ (3). Ta có $f(x) = \sqrt{4x + 1} + \sqrt{9x + 4}$ đồng biến, $g(x) = 3 - 3x$ nghịch biến. Nên PT (3) nếu có nghiệm thì là nghiệm duy nhất. Mà $f(0) = g(0) = 3$ nên PT (3) có nghiệm duy nhất $x = 0 \Rightarrow y = 1$.
- Với $y = x + 1$, thay vào PT (2) ta được PT $\sqrt{3x + 1} + \sqrt{5x + 4} = 3x^2 - x + 3$ (4)

$$\Leftrightarrow [\sqrt{3x + 1} - (x + 1)] + [\sqrt{5x + 4} - (x + 2)] = 3(x - 1)x \tag{5}$$

$$\Leftrightarrow \frac{-x^2 + x}{\sqrt{3x + 1} + (x + 1)} + \frac{-x^2 + x}{\sqrt{5x + 4} + (x + 2)} = 3(x^2 - x)$$

$$\Leftrightarrow (x^2 - x)\left(\frac{1}{\sqrt{3x + 1} + (x + 1)} + \frac{1}{\sqrt{5x + 4} + (x + 2)} + 3\right) = 0 \Leftrightarrow x^2 - x = 0 \Leftrightarrow \left[\begin{aligned} x &= 0 \\ x &= 1. \end{aligned}\right.$$

Từ đó ta tìm được nghiệm của hệ phương trình là $(0; 1), (1; 2)$.

*Bình luận:* Dùng MTBT tìm được PT (4) có hai nghiệm $x = 0$ và $x = 1$ (nghiệm của $x^2 - x = 0$ hoặc $-x^2 + x = 0$). Ta có hai cách tìm lượng liên hợp:
- *Cách 1:* Tìm $\alpha, \beta$ để $\sqrt{3x + 1} - (\alpha x + \beta) = 0$ có nghiệm $x = 0, x = 1 \Rightarrow \alpha = 1, \beta = 1$; tương tự với $\sqrt{5x + 4} - (ax + b) = 0 \Rightarrow a = 1, b = 2$.
- *Cách 2:* Cho $3x + 1 - (\alpha x + \beta)^2 = -x^2 + x \Rightarrow (\alpha x + \beta)^2 = x^2 + 2x + 1 \Rightarrow \alpha x + \beta = x + 1$; tương tự $5x + 4 - (ax + b)^2 = -x^2 + x \Rightarrow (ax + b)^2 = x^2 + 4x + 4 \Rightarrow ax + b = x + 2$.

## Bài tập

Giải các PT, BPT, HPT sau:

1. $3\sqrt[3]{x^2} + \sqrt{x^2 + 8} - 2 = \sqrt{x^2 + 15}$.
2. $\sqrt{x + 2} + \sqrt{5x + 6} + 2\sqrt{8x + 9} = 4x^2$.
3. $\sqrt[3]{7x - 8} + \sqrt{\dfrac{7 - 2x^2}{6}} = x$.
4. $6x^3 - 5x^2 - 12x - 10 + \sqrt{3x - 2} + \sqrt{7x + 2} < 0$.
5. $2\sqrt{\dfrac{x^2 + x + 1}{x + 4}} + x^2 - 4 \le \dfrac{2}{\sqrt{x^2 + 1}}$.
6. $\sqrt{2x + 4} - 2\sqrt{2 - x} > \dfrac{12x - 8}{\sqrt{9x^2 + 16}}$.
7. $\begin{cases} \sqrt{x + y + 1} + 1 = 4(x + y)^2 + \sqrt{3}\sqrt{x + y} \\ \sqrt{2x + 4} + \sqrt{2y + 5} = \sqrt{2}x^3 + \sqrt{2}x^2 + 4\sqrt{2}y - 3\sqrt{2}. \end{cases}$
8. $\begin{cases} \sqrt{5x^2 + 2xy + 2y^2} + \sqrt{2x^2 + 2xy + 5y^2} = 3(x + y) \\ \sqrt{2x + y + 1} + 2\sqrt[3]{7x + 12y + 8} = 2xy + y + 5. \end{cases}$
