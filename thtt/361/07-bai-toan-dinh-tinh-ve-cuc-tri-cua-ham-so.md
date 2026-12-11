---
layout: thtt_article
title: "Bài toán định tính về cực trị của hàm số"
slug: "07-bai-toan-dinh-tinh-ve-cuc-tri-cua-ham-so"
section: "Phương pháp giải toán"
author: "Trần Tuyết Thanh (GV Học viện Phòng không – Không quân)"
issue: 361
month: "07"
year: 2007
magazine_pages: "11–12"
pages: "11–12"
lang: vi
permalink: /thtt/361/07-bai-toan-dinh-tinh-ve-cuc-tri-cua-ham-so/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/361/photos/banner-ppgt.webp' | relative_url }}" alt="Chuyên mục Phương pháp giải toán">
</figure>

Bài toán tìm giá trị lớn nhất (GTLN) và giá trị nhỏ nhất (GTNN) của hàm số khá đa dạng, phong phú và có thể nói là khó không những đối với các bạn học sinh phổ thông mà còn đối với các bạn sinh viên các trường đại học, đặc biệt là các hàm số có chứa tham số. Rất nhiều trường hợp, việc tìm GTLN, GTNN của hàm số gặp không ít khó khăn, thậm chí không tìm được. Tuy nhiên, chúng ta mong muốn biết được một số tính chất nào đó của GTLN, GTNN. Điều này hoàn toàn phù hợp với thực tế (chẳng hạn dự báo thời tiết ngày hôm nay vào khoảng bao nhiêu độ, độ ẩm là bao nhiêu?...).

Với mong muốn đóng góp một ý tưởng nhỏ cho việc khảo sát GTLN, GTNN của hàm số, bài viết trình bày một phương pháp đánh giá GTLN, GTNN của hàm số mang tính định tính thông qua các giá trị của hàm số tại một số điểm đặc biệt của hàm số, từ đó đạt được kết quả mong muốn.

Trước hết xin nhắc lại khái niệm GTLN, GTNN của hàm số.

Cho hàm số $f(x)$ xác định trên miền $D$ ($D \subset \mathbb{R}$). Giả sử $M, m$ lần lượt là GTLN, GTNN của hàm $f(x)$ trên miền $D$:

$$M = \max_{x \in D} f(x) \iff \begin{cases} f(x) \le M, \, \forall x \in D \\ \exists x_0 \in D \text{ sao cho } f(x_0) = M \end{cases}$$

$$m = \min_{x \in D} f(x) \iff \begin{cases} f(x) \ge m, \, \forall x \in D \\ \exists x_0 \in D \text{ sao cho } f(x_0) = m. \end{cases}$$

Sau đây là một số bài toán minh họa.

### Bài toán 1

*Cho hàm số*

$$f(x) = \left|4ax^3 + 2bx^2 + (1-3a)x - b\right|$$

*trong đó $a, b$ là các số thực tùy ý. Gọi $M = \max\limits_{x \in [-1; 1]} f(x)$. Chứng minh rằng $M \ge \dfrac{\sqrt{3}}{2}$.*

**Lời giải.** Trước hết ta có các kết quả sau:

$$\max\{\alpha, \beta\} \ge \frac{1}{2}(\alpha + \beta) \qquad (1)$$

$$\min\{\alpha, \beta\} \le \frac{1}{2}(\alpha + \beta) \qquad (2)$$

$$|\alpha| + |\beta| \ge \alpha - \beta \qquad (3)$$

Do $\dfrac{\sqrt{3}}{2}$ và $-\dfrac{\sqrt{3}}{2}$ thuộc đoạn $[-1; 1]$, nên ta có

$$M \ge f\left(\frac{\sqrt{3}}{2}\right) = \left|4a\left(\frac{\sqrt{3}}{2}\right)^3 + 2b\left(\frac{\sqrt{3}}{2}\right)^2 + (1-3a)\frac{\sqrt{3}}{2} - b\right| = \left|\frac{\sqrt{3}}{2} + \frac{b}{2}\right|.$$

$$M \ge f\left(-\frac{\sqrt{3}}{2}\right) = \left|4a\left(-\frac{\sqrt{3}}{2}\right)^3 + 2b\left(-\frac{\sqrt{3}}{2}\right)^2 + (1-3a)\left(-\frac{\sqrt{3}}{2}\right) - b\right| = \left|-\frac{\sqrt{3}}{2} + \frac{b}{2}\right|.$$

Từ đó suy ra

$$\begin{aligned} M &\ge \max\left\{f\left(\frac{\sqrt{3}}{2}\right), f\left(-\frac{\sqrt{3}}{2}\right)\right\} = \max\left\{\left|\frac{\sqrt{3}}{2} + \frac{b}{2}\right|, \left|-\frac{\sqrt{3}}{2} + \frac{b}{2}\right|\right\} \\ &\ge \frac{1}{2}\left(\left|\frac{\sqrt{3}}{2} + \frac{b}{2}\right| + \left|-\frac{\sqrt{3}}{2} + \frac{b}{2}\right|\right) \quad (\text{theo kết quả (1)}) \\ &\ge \frac{1}{2}\left[\left(\frac{\sqrt{3}}{2} + \frac{b}{2}\right) - \left(-\frac{\sqrt{3}}{2} + \frac{b}{2}\right)\right] = \frac{\sqrt{3}}{2} \quad (\text{theo kết quả (3)}). \end{aligned}$$

Vậy $M \ge \dfrac{\sqrt{3}}{2}$. $\square$

### Bài toán 2

*Cho hàm số*

$$f(x) = 2x^2 - 1 + ax - 2007\sqrt{1-x^2},$$

*trong đó $a$ là tham số thực tùy ý. Gọi $M = \max\limits_{x \in [-1; 1]} f(x)$; $m = \min\limits_{x \in [-1; 1]} f(x)$. Chứng minh rằng*

$$\begin{cases} M \ge 1 \\ m \le -\dfrac{2007}{\sqrt{2}}. \end{cases}$$

**Lời giải.** Ta có

$$\begin{cases} M \ge f(1) = 1 + a \\ M \ge f(-1) = 1 - a. \end{cases}$$

Suy ra $M \ge \dfrac{1}{2}(f(1) + f(-1)) = 1$ (đpcm).

Tương tự ta có

$$\begin{cases} m \le f\left(\dfrac{1}{\sqrt{2}}\right) = \dfrac{a}{\sqrt{2}} - \dfrac{2007}{\sqrt{2}} \\[6pt] m \le f\left(-\dfrac{1}{\sqrt{2}}\right) = -\dfrac{a}{\sqrt{2}} - \dfrac{2007}{\sqrt{2}} \end{cases}$$

$$\implies m \le \frac{1}{2}\left[f\left(\frac{1}{\sqrt{2}}\right) + f\left(-\frac{1}{\sqrt{2}}\right)\right] = -\frac{2007}{\sqrt{2}} \quad (\text{theo kết quả (2)}).$$

Vậy $m \le -\dfrac{2007}{\sqrt{2}}$. $\square$

### Bài toán 3

*Giả sử $M$ là giá trị lớn nhất của $|b|$ sao cho $4bx^3 + (a-3b)x \le 1$, với mọi giá trị của $x \in [-1; 1]$ và với mọi số thực $a$. Chứng minh rằng $M \le 1$.*

**Lời giải.** Đặt $f(x) = 4bx^3 + (a-3b)x$. Từ giả thiết ta có

$$\begin{cases} f(1) = 4b + a - 3b = a + b \le 1 \\ f(-1) = -4b - (a-3b) = -a - b \le 1 \end{cases}$$

Suy ra

$$-1 \le a + b \le 1 \qquad (4)$$

Hoàn toàn tương tự ta có

$$\begin{cases} f\left(\dfrac{1}{2}\right) = \dfrac{b}{2} + (a-3b) \cdot \dfrac{1}{2} = \dfrac{a}{2} - b \le 1 \\[6pt] f\left(-\dfrac{1}{2}\right) = -\dfrac{b}{2} - (a-3b) \cdot \dfrac{1}{2} = -\dfrac{a}{2} + b \le 1 \end{cases}$$

Vậy

$$-1 \le -\frac{a}{2} + b \le 1 \qquad (5)$$

Từ (4) và (5), ta nhận được

$$\begin{cases} -1 \le a + b \le 1 \\ -2 \le -a + 2b \le 2 \end{cases} \implies -3 \le 3b \le 3 \implies |b| \le 1.$$

Suy ra $\max |b| \le 1$. Vậy $M \le 1$. $\square$

Để củng cố phương pháp, mời các bạn giải các bài toán sau:

### Bài toán 4

*Cho hàm số $f(x) = ax^2 + bx + c$, trong đó $a, b, c$ là các tham số thực thỏa mãn các điều kiện*

$$\begin{cases} a + b + c \le 1 \\ a - b + c \ge 0 \\ c \le 1 \end{cases}$$

*Gọi $M = \max\limits_{x \in [0; 1]} f(x)$. Chứng minh rằng $M \le \dfrac{9}{8}$.*

### Bài toán 5

*Cho hàm số $f(x) = \cos 2x + a\cos(x + \alpha)$, trong đó $a, \alpha$ là các tham số thực tùy ý. Giả sử $M = \max f(x)$; $m = \min f(x)$. Chứng minh rằng $M^2 + m^2 \ge 2$.*
