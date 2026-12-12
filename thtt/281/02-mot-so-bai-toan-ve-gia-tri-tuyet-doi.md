---
layout: thtt_article
title: "Một số bài toán về giá trị tuyệt đối"
slug: "02-mot-so-bai-toan-ve-gia-tri-tuyet-doi"
section: "Dành cho Trung học cơ sở"
author: "Vũ Đức Cảnh (Lớp D27C, Trường Đại học An Ninh, Hà Nội)"
issue: 281
month: "11"
year: 2000
magazine_pages: "2–3"
pages: "2–3"
lang: vi
permalink: /thtt/281/02-mot-so-bai-toan-ve-gia-tri-tuyet-doi/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/281/photos/banner-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho các bạn Trung học cơ sở">
</figure>

## I) Một số tính chất của giá trị tuyệt đối

Cho $a$ là số thực, ta có:

1. $|a| = \begin{cases} a & \text{nếu } a \ge 0 \\ -a & \text{nếu } a < 0 \end{cases}$
2. $|a| \ge 0$
3. $|a| = |-a|$
4. $\sqrt{a^2} = |a|$; $|a|^2 = a^2$
5. $|a| \ge a \ge -|a|$
6. $|a| + |b| \ge |a + b|$

*Chứng minh:* Do $2$ vế của bất đẳng thức không âm nên (6) tương đương với:
$$(|a| + |b|)^2 \ge (a + b)^2 \iff |ab| \ge ab.$$
Vậy (6) đúng. Đẳng thức xảy ra khi và chỉ khi $ab \ge 0$.

*Hệ quả:* $|a_1| + |a_2| + \dots + |a_n| \ge |a_1 + a_2 + \dots + a_n|$.

7. $|a + b| \ge \big||a| - |b|\big|$

*Chứng minh:* Do $2$ vế của bất đẳng thức không âm nên:
$$(a + b)^2 \ge (|a| - |b|)^2 \iff ab \ge -|ab|$$
đúng, nên (7) đúng. Đẳng thức xảy ra khi và chỉ khi $ab \le 0$.

8. $|a| \ge |b| \iff (a + b)(a - b) \ge 0$
9. $a \ge |b| \iff a \ge b \ge -a$.

## II. Phương trình, bất phương trình có dấu giá trị tuyệt đối

**Ví dụ 1.** Giải bất phương trình:
$$|4x^3 - 3x| \le 1.$$

*Giải.* Ta có:
$$\begin{aligned}
|4x^3 - 3x| \le 1 &\iff (4x^3 - 3x)^2 \le 1^2 \\
&\iff (4x^3 - 3x)^2 - 1 \le 0 \\
&\iff [4x^3 - 3x + 1][4x^3 - 3x - 1] \le 0 \\
&\iff [(x + 1)(4x^2 - 4x + 1)][(x - 1)(4x^2 + 4x + 1)] \le 0 \\
&\iff (x^2 - 1)(2x - 1)^2(2x + 1)^2 \le 0 \\
&\iff (x^2 - 1)(4x^2 - 1)^2 \le 0 \\
&\iff \left[\begin{array}{l} 4x^2 - 1 = 0 \\ x^2 - 1 \le 0 \end{array}\right. \iff \left[\begin{array}{l} x^2 = 1/4 \\ x^2 \le 1 \end{array}\right. \iff x^2 \le 1 \iff |x| \le 1.
\end{aligned}$$

**Ví dụ 2.** Cho số thực $a \ge 1$. Giải bất phương trình:
$$|x^2 - 2ax + a| \ge |x^2 - a|.$$

*Giải.* Ta có:
$$\begin{aligned}
|x^2 - 2ax + a| \ge |x^2 - a| &\iff (x^2 - 2ax + a)^2 \ge (x^2 - a)^2 \\
&\iff (x^2 - 2ax + a)^2 - (x^2 - a)^2 \ge 0 \\
&\iff [(x^2 - 2ax + a) + (x^2 - a)][(x^2 - 2ax + a) - (x^2 - a)] \ge 0 \\
&\iff (2x^2 - 2ax)(2a - 2ax) \ge 0 \\
&\iff -4ax(x - 1)(x - a) \ge 0 \\
&\iff x(x - 1)(x - a) \le 0.
\end{aligned}$$
Suy ra nghiệm của bất phương trình là:
$$\left[\begin{array}{l} x \le 0 \\ 1 \le x \le a. \end{array}\right.$$

**Ví dụ 3.** Giải và biện luận hệ phương trình sau theo tham số $m$:
$$\begin{cases} |x - y| + |x + y| = m & (1) \\ x^3 + |y|^3 = m^3 & (2) \end{cases}$$

*Giải.* Giả sử hệ có nghiệm $(x; y)$. Để ý rằng nếu $xy \ge 0$ thì $|x + y| = |x| + |y|$, còn nếu $xy \le 0$ thì $|x - y| = |x| + |y|$ nên từ (1) ta có: $m \ge |x| + |y|$. Suy ra:
$$x^3 + |y|^3 = m^3 \ge (|x| + |y|)^3 = |x|^3 + |y|^3 + 3|xy|(|x| + |y|).$$
Mà $x^3 \le |x|^3$, nên ta có:
$$|xy|(|x| + |y|) \le 0 \iff \left[\begin{array}{l} x = 0 \\ y = 0. \end{array}\right.$$

- Nếu $x = 0$ thì thay vào (1) và (2), ta được $m = 0$ và $y = 0$.
- Nếu $y = 0$ thì thay vào (1) và (2), ta được $m = 0$ và $x = 0$.

Vậy nếu hệ có nghiệm thì $m = 0$ và từ đó chỉ có $1$ nghiệm $x = 0$, $y = 0$.

*Kết luận:* Nếu $m \ne 0$ thì hệ phương trình vô nghiệm. Nếu $m = 0$ thì nghiệm của hệ là $x = 0$; $y = 0$.

**Ví dụ 4.** Tìm $m$ để hệ phương trình sau có nghiệm duy nhất:
$$\begin{cases} |x + 1| + |y - 3| = m \\ |y + 1| + |x - 3| = m \end{cases}$$

*Giải.* Giả sử hệ có nghiệm $(x_0, y_0)$. Ta thấy:
$$|(2 - x_0) + 1| + |(2 - y_0) - 3| = |3 - x_0| + |-y_0 - 1| = |y_0 + 1| + |x_0 - 3| = m$$
và
$$|(2 - y_0) + 1| + |(2 - x_0) - 3| = |3 - y_0| + |-x_0 - 1| = |x_0 + 1| + |y_0 - 3| = m.$$

Từ đó nếu hệ có nghiệm $(x_0, y_0)$ thì hệ cũng có nghiệm $(2 - x_0; 2 - y_0)$.

Để hệ có nghiệm duy nhất thì hai nghiệm $(x_0; y_0)$ và $(2 - x_0; 2 - y_0)$ phải trùng nhau, tức là:
$$\begin{cases} x_0 = 2 - x_0 \\ y_0 = 2 - y_0 \end{cases} \iff \begin{cases} x_0 = 1 \\ y_0 = 1. \end{cases}$$

Với $x_0 = y_0 = 1$ ta suy ra $m = 4$.

Nếu $m = 4$ thì dễ thấy $x = y = 1$ và $x = y = 3$ là nghiệm của hệ.

*Kết luận:* Không tồn tại $m$ để hệ có nghiệm duy nhất.

## III. Bất đẳng thức có dấu giá trị tuyệt đối

**Ví dụ 1.** Chứng minh rằng nếu $t \ne 0$ thì $\left|t + \dfrac{1}{t}\right| \ge 2$.

*Giải.* Xét hiệu:
$$\left|t + \frac{1}{t}\right| - 2 = \left|\frac{t^2 + 1}{t}\right| - 2 = \frac{t^2 + 1}{|t|} - 2 = \frac{t^2 + 1 - 2|t|}{|t|} = \frac{(|t| - 1)^2}{|t|} \ge 0.$$
Suy ra $\left|t + \dfrac{1}{t}\right| \ge 2$.

**Ví dụ 2.** Tìm giá trị nhỏ nhất của hàm số:
$$F(x) = |x - 1| + |2x - 4| + |3x - 9| + |4x - 16| + |5x - 25|.$$

*Giải.* Ta có:
$$\begin{aligned}
F(x) &= (|x - 1| + |2x - 4| + |3x - 9| + |4 - x| + |25 - 5x|) + 3|x - 4| \\
&\ge |(x - 1) + (2x - 4) + (3x - 9) + (4 - x) + (25 - 5x)| + 3|x - 4| \\
&= 15 + 3|x - 4| \ge 15.
\end{aligned}$$
Mặt khác, ta có $F(4) = 15$. Suy ra $\min F(x) = 15$.

**Ví dụ 3.** Biết rằng đa thức $f(x) = ax^2 + bx + c$ có tính chất $|f(1)| \le 1$, $|f(-1)| \le 1$ và $|f(0)| \le 1$. Chứng minh rằng $|f(x)| \le \dfrac{5}{4}$ với mọi $x \in [-1; 1]$.

*Giải.* Ta có: $f(0) = c$; $f(1) = a + b + c$; $f(-1) = a - b + c$. Suy ra:
$$2a = f(1) + f(-1) - 2f(0); \qquad 2b = f(1) - f(-1).$$
Thay vào $f(x)$ ta được:
$$f(x) = f(1) \cdot \frac{x(1 + x)}{2} + f(0) \cdot (1 - x^2) - f(-1) \cdot \frac{x(1 - x)}{2}.$$
Suy ra, với mọi $x \in [-1; 1]$ ta có:
$$\begin{aligned}
|f(x)| &\le \left|f(1) \cdot \frac{x(1 + x)}{2}\right| + \left|f(0) \cdot (1 - x^2)\right| + \left|f(-1) \cdot \frac{x(1 - x)}{2}\right| \\
&= |f(1)| \cdot \left|\frac{x(1 + x)}{2}\right| + |f(0)| \cdot |1 - x^2| + |f(-1)| \cdot \left|\frac{x(1 - x)}{2}\right| \\
&\le \frac{|x(1 + x)|}{2} + |1 - x^2| + \frac{|x(1 - x)|}{2} \\
&= 1 - x^2 + \frac{|x|}{2}(|1 + x| + |1 - x|) \\
&= 1 - x^2 + \frac{|x|}{2}(1 + x + 1 - x) = 1 - x^2 + |x| \\
&= \frac{5}{4} - \left(|x| - \frac{1}{2}\right)^2 \le \frac{5}{4}.
\end{aligned}$$
Vậy $|f(x)| \le \dfrac{5}{4}\ \forall x \in [-1; 1]$.

**Ví dụ 4.** Biết đa thức $f(x) = ax^2 + bx + c$ có tính chất $|f(x)| \le 1$ với mọi $x \in [-1; 1]$. Chứng minh rằng:
$$|a| + |b| + |c| \le 3.$$

*Giải.* Quy ước rằng số $0$ có thể mang dấu $+$ hoặc dấu $-$. Xét các trường hợp có thể xảy ra:

- Nếu cả $3$ số $a, b, c$ cùng dấu thì $|a| + |b| + |c| = |a + b + c| = |f(1)| \le 1$.
- Nếu $a$ trái dấu với $b$ và $c$ thì:
$$|a| + |b| + |c| = |-a| + |b| + |c| = |-a + b + c| = |2f(0) - f(-1)| \le 2|f(0)| + |f(-1)| \le 3.$$
- Nếu $b$ trái dấu với $a$ và $c$ thì:
$$|a| + |b| + |c| = |a| + |-b| + |c| = |a - b + c| = |f(-1)| \le 1.$$
- Nếu $c$ trái dấu với $a$ và $b$ thì:
$$|a| + |b| + |c| = |a| + |b| + |-c| = |a + b - c| = |f(1) - 2f(0)| \le |f(1)| + 2|f(0)| \le 3.$$

Vậy ta luôn có $|a| + |b| + |c| \le 3$.

---

Sau khi đã xem xét các ví dụ trên, mời các bạn làm các bài tập sau đây:

**Bài tập 1.** Tìm giá trị lớn nhất, giá trị nhỏ nhất của hàm số $F(x) = |x + 1| + 2|x + 2| - 3|x + 3|$.

**Bài tập 2.** Cho đa thức $f(x) = ax^2 + bx + c$ có tính chất $|f(x)| \le 1$ với mọi $x \in [-1; 1]$. Đặt $g(x) = cx^2 + bx + a$. Chứng minh rằng $|g(x)| \le 2$ với mọi $x \in [-1; 1]$.

**Bài tập 3.** Tìm $a, b$ để hệ phương trình sau có nghiệm duy nhất:
$$\begin{cases} 2|x| + y = a \\ x^2 + y = b \end{cases}$$

**Bài tập 4.** Tìm $a, b$ sao cho $|2x^2 + ax + b| \le 1$ với mọi $x \in [-1; 1]$.
