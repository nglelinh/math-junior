---
layout: thtt_article
title: "Bất đẳng thức về tính chất các nghiệm của phương trình đại số"
slug: "01-bat-dang-thuc-ve-tinh-chat-cac-nghiem-cua-phuong-trinh-dai-so"
section: "Dành cho Trung học cơ sở"
author: "Trần Hà (GV THCS Tam Đa, Vĩnh Bảo, Hải Phòng)"
issue: 383
month: "05"
year: 2009
magazine_pages: "1–2"
pages: "1–2"
lang: vi
permalink: /thtt/383/01-bat-dang-thuc-ve-tinh-chat-cac-nghiem-cua-phuong-trinh-dai-so/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/383/photos/header-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho Trung học cơ sở">
</figure>

Như các bạn đã biết, các bài toán về bất đẳng thức (BĐT) rất đa dạng và khá phức tạp. Không ngoại lệ, các BĐT về tính chất các nghiệm của phương trình đại số cũng làm không ít các bạn học sinh lúng túng. Trong bài viết này, chúng ta sẽ sử dụng một công cụ khá đơn giản nhưng hiệu quả, đó là công thức nghiệm của phương trình.

### Bài toán 1

*Cho $x_1, x_2$ là các nghiệm của phương trình $ax^2 + bx + c = 0$ và $y_1, y_2$ là các nghiệm của phương trình $cy^2 + by + a = 0$ ($a \ne 0, c \ne 0$). Chứng minh rằng*

$$x_1^2 + x_2^2 + y_1^2 + y_2^2 \ge 4.$$

**Lời giải.** Theo giả thiết $ax_i^2 + bx_i + c = 0$ ($i = 1, 2$). Do $c \ne 0$ nên $x_i \ne 0$, suy ra

$$a + b\frac{1}{x_i} + c\frac{1}{x_i^2} = 0 \qquad (i = 1, 2).$$

Vậy $\dfrac{1}{x_i}$ là nghiệm của phương trình $cy^2 + by + a = 0$, do đó $y_i = \dfrac{1}{x_i}$. Sử dụng BĐT Cauchy cho hai số dương ta có

$$x_1^2 + x_2^2 + y_1^2 + y_2^2 = x_1^2 + x_2^2 + \frac{1}{x_1^2} + \frac{1}{x_2^2} \ge 4.$$

Đẳng thức xảy ra khi và chỉ khi $x_1 = y_1 = \pm 1$, $x_2 = y_2 = \pm 1$. $\square$

*Lời bình:*
- Quan sát hai PT đã cho ta thấy các hệ số của chúng có liên quan với nhau, vì vậy nghiệm của chúng rất có thể cũng liên quan với nhau.
- Trong lời giải trên ta đã sử dụng định nghĩa nghiệm của phương trình.
- Các bạn có thể sử dụng công thức nghiệm hoặc hệ thức Viète.

### Bài toán 2

*Cho phương trình*

$$x^2 - m(m + 1)x + m^3 = 0.$$

*Xác định các giá trị của tham số $m$ để nghiệm lớn nhất của phương trình trên không nhỏ hơn $\dfrac{1}{2}$.*

**Lời giải.** Ta có $\Delta = m^2(m - 1)^2 \ge 0, \forall m$, suy ra PT đã cho luôn có nghiệm với mọi $m$. Hơn nữa sử dụng công thức nghiệm ta tìm được hai nghiệm đó là $x_1 = m^2$, $x_2 = m$.

- Nếu $x_1 \ge x_2 \Leftrightarrow m^2 \ge m \Leftrightarrow m \ge 1$ hoặc $m \le 0$ thì $x_1 \ge \dfrac{1}{2} \Leftrightarrow m^2 \ge \dfrac{1}{2} \Leftrightarrow m \le -\dfrac{\sqrt{2}}{2}$ hoặc $m \ge \dfrac{\sqrt{2}}{2}$. Kết hợp với điều kiện ở trên suy ra $m \ge 1$ hoặc $m \le -\dfrac{\sqrt{2}}{2}$.
- Nếu $x_1 < x_2 \Leftrightarrow m^2 < m \Leftrightarrow 0 < m < 1$, khi đó ta có $x_2 \ge \dfrac{1}{2} \Leftrightarrow m \ge \dfrac{1}{2}$, do đó $\dfrac{1}{2} \le m < 1$.

Tóm lại, với $m \le -\dfrac{\sqrt{2}}{2}$ hoặc $m \ge \dfrac{1}{2}$ thì nghiệm lớn nhất của PT đã cho không nhỏ hơn $\dfrac{1}{2}$. $\square$

### Bài toán 3

*Giả sử $x_0$ là một nghiệm của phương trình $ax^2 + bx + c = 0$ ($a \ne 0$). Đặt $M = \max\left\{\left|\dfrac{b}{a}\right|; \left|\dfrac{c}{a}\right|\right\}$. Chứng minh rằng*

$$|x_0| < 1 + M.$$

**Lời giải.** Vì $x_0$ là nghiệm của PT đã cho nên $ax_0^2 + bx_0 + c = 0$. Do $a \ne 0$ suy ra $x_0^2 = -\left(\dfrac{b}{a}x_0 + \dfrac{c}{a}\right)$. Ta có

$$|x_0|^2 = \left|-\left(\frac{b}{a}x_0 + \frac{c}{a}\right)\right| \le \left|\frac{b}{a}\right||x_0| + \left|\frac{c}{a}\right| \le M(|x_0| + 1).$$

Suy ra $|x_0|^2 - 1 < M(|x_0| + 1) \Rightarrow |x_0| < M + 1$. $\square$

*Lời bình.* Ở trên ta đã sử dụng định nghĩa nghiệm của phương trình và tính chất của giá trị tuyệt đối.

### Bài toán 4

*Giả sử $x_0$ là một nghiệm của phương trình $x^2 + bx + c = 0$. Chứng minh rằng $|x_0| \le \sqrt{1 + b^2 + c^2}$.*

**Lời giải.** Vì $x_0$ là nghiệm của PT đã cho nên $x_0^2 + bx_0 + c = 0$, dẫn đến $-x_0^2 = bx_0 + c$. Bình phương hai vế và sử dụng BĐT Bunyakovski ta được

$$x_0^4 = (bx_0 + c)^2 \le (b^2 + c^2)(x_0^2 + 1)$$

$$\Rightarrow x_0^4 - 1 < (b^2 + c^2)(x_0^2 + 1) \Rightarrow x_0^2 - 1 < b^2 + c^2 \Rightarrow x_0^2 < 1 + b^2 + c^2.$$

Vậy $|x_0| \le \sqrt{1 + b^2 + c^2}$. $\square$

### Bài toán 5

*Chứng minh rằng nếu phương trình $x^4 + ax^3 + bx^2 + ax + 1 = 0$ có nghiệm thì $a^2 + (b - 2)^2 > 3$.*

**Lời giải.** Giả sử $x = x_0$ là một nghiệm của PT đã cho, ta có

$$x_0^4 + ax_0^3 + bx_0^2 + ax_0 + 1 = 0 \qquad (1)$$

Dễ thấy $x_0 \ne 0$, chia cả hai vế của đẳng thức $(1)$ cho $x_0^2$ ta được

$$x_0^2 + ax_0 + b + \frac{a}{x_0} + \frac{1}{x_0^2} = 0 \Leftrightarrow \left(x_0 + \frac{1}{x_0}\right)^2 + a\left(x_0 + \frac{1}{x_0}\right) + b - 2 = 0 \qquad (2)$$

Đặt $y_0 = x_0 + \dfrac{1}{x_0}$, sử dụng BĐT Cauchy suy ra

$$y_0^2 \ge 4 \qquad (3)$$

Hơn nữa, từ $(2)$ và sử dụng BĐT Bunyakovski ta có

$$-y_0^2 = ay_0 + (b - 2) \Rightarrow y_0^4 = (ay_0 + b - 2)^2 \le \left(a^2 + (b - 2)^2\right)(y_0^2 + 1)$$

$$\Rightarrow y_0^4 - 1 < \left(a^2 + (b - 2)^2\right)(y_0^2 + 1) \Rightarrow y_0^2 - 1 < a^2 + (b - 2)^2.$$

Từ đây, kết hợp với $(3)$ suy ra

$$a^2 + (b - 2)^2 > 3. \quad \square$$

### Bài tập tự giải

Sau đây là một số bài toán dành cho các bạn tự giải. Chúc các bạn thành công.

1. Chứng minh rằng nếu $\dfrac{2b}{a} \ge \dfrac{c}{a} + 4$ thì phương trình $ax^2 + bx + c = 0$ luôn có nghiệm.
2. Xác định giá trị của tham số $m$ để phương trình $3x^2 - 4x + 2m - 2 = 0$ có hai nghiệm phân biệt đều nhỏ hơn $2$.
3. Chứng minh rằng nếu $x_0$ là nghiệm của phương trình $x^3 + ax^2 + bx + c = 0$ thì $|x_0| < \sqrt{1 + a^2 + b^2 + c^2}$.
4. Chứng minh rằng nếu phương trình $(x + y)^2 + (x + a)^2 + (y + b)^2 = c^2$ (ẩn $x$ và $y$) có nghiệm thì $|a + b| \le |c|\sqrt{3}$.
5. Chứng minh rằng nếu phương trình $x^4 + ax^3 + bx^2 + ax + 1 = 0$ có nghiệm thì:
   a) $a^2 + b^2 \ge \dfrac{4}{5}$;
   b) $2a^2 + b^2 \ge 4$.
