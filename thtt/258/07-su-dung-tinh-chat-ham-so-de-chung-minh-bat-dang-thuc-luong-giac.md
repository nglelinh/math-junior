---
layout: thtt_article
title: "Sử dụng tính chất hàm số để chứng minh bất đẳng thức lượng giác"
slug: "07-su-dung-tinh-chat-ham-so-de-chung-minh-bat-dang-thuc-luong-giac"
section: "Dành cho các bạn chuẩn bị thi đại học"
author: "Đoàn Thế Phiệt (Trường PTTH Lê Hồng Phong, Nam Định)"
issue: 258
month: "12"
year: 1998
magazine_pages: "15–16, 18"
pages: "15–16, 18"
lang: vi
permalink: /thtt/258/07-su-dung-tinh-chat-ham-so-de-chung-minh-bat-dang-thuc-luong-giac/
---

Việc tìm tòi và chứng minh các bất đẳng thức lượng giác rất phong phú. Bài này sẽ góp thêm một số hướng khai thác qua việc sử dụng các tính chất của hàm số.

## I) Xuất phát từ một hàm số lượng giác

Trước hết, ta xét cách chứng minh một bất đẳng thức quen thuộc:
$$\cos A + \cos B + \cos C \le \frac{3}{2} \quad (1)$$
với mọi tam giác $ABC$.

Ta có:
$$\cos A + \cos B + \cos C = 2\cos\frac{A + B}{2}\cos\frac{A - B}{2} + \cos C.$$
Vì $\cos\frac{A - B}{2} \le 1$ và $\sin\frac{C}{2} > 0 \Rightarrow$
$$\cos A + \cos B + \cos C \le 2\sin\frac{C}{2} + \cos C. \quad (2)$$

Xét hàm số $f(x) = 2\sin\frac{x}{2} + \cos x$ với $x \in (0, \pi)$, có $f'(x) = \cos\frac{x}{2} - \sin x$; $f'(x) = 0, x \in (0, \pi) \Leftrightarrow x = \frac{\pi}{3}$.

Lập bảng xét dấu $f'(x)$ với $x \in (0, \pi)$ ta có $\max f(x) = f\left(\frac{\pi}{3}\right) = \frac{3}{2}$. Vậy:
$$2\sin\frac{C}{2} + \cos C \le \frac{3}{2}. \quad (3)$$
Từ $(2)$ và $(3)$ suy ra $(1)$ được chứng minh, dấu "$=$" xảy ra $\Leftrightarrow A = B, C = \frac{\pi}{3}$ ($\triangle ABC$ đều).

Qua phép chứng minh trên, ta nghĩ tới lớp các bất đẳng thức tam giác mà dấu đẳng thức xảy ra khi tam giác đều, chúng liên quan tới lớp các hàm số $f(x)$ có đạo hàm phụ thuộc vào $2\cos x - 1$ hoặc $\cos x - \sin\frac{x}{2}$ hoặc $2\sin x - \sqrt{3}$, v.v… (đạo hàm triệt tiêu khi $x = \frac{\pi}{3}$).

Chẳng hạn, xuất phát từ $f'(x) = \dfrac{2\cos x - 1}{\sin^2 x}$, bằng phương pháp tìm nguyên hàm, ta xét được hàm số $f(x) = \cot x - \dfrac{2}{\sin x}$ với $x \in (0, \pi)$, ta có kết quả biến thiên:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/258/figures/fig-07-bbt-1.svg' | relative_url }}" alt="Bảng biến thiên của hàm số f(x) = cot x - 2/sin x trên (0, pi) đạt cực đại tại x = pi/3">
  <figcaption>Bảng biến thiên của hàm số $f(x) = \cot x - \dfrac{2}{\sin x}$ trên $(0, \pi)$.</figcaption>
</figure>

$$\max f(x) = f\left(\frac{\pi}{3}\right) = -\sqrt{3}.$$
Suy ra:
$$\cot A - \frac{2}{\sin A} \le -\sqrt{3}, \qquad \cot B - \frac{2}{\sin B} \le -\sqrt{3}, \qquad \cot C - \frac{2}{\sin C} \le -\sqrt{3}.$$
Cộng các vế ba bất đẳng thức trên, ta được:
$$\cot A + \cot B + \cot C + 3\sqrt{3} \le 2\left(\frac{1}{\sin A} + \frac{1}{\sin B} + \frac{1}{\sin C}\right). \quad (4)$$

Bằng con đường trên, bạn đọc sẽ có thể tìm ra nhiều bất đẳng thức lượng giác khác.

## II) Phương pháp đặt ẩn phụ

Ta có thể đặt một biểu thức chứa các hàm số lượng giác của các góc là ẩn phụ $t$. Tìm miền giá trị $D$ của $t$. Xét hàm số $f(t)$ mới, với $t \in D$ để tìm ra $\min f(t), \max f(t)$.

### Ví dụ 1

Chứng minh rằng với mọi tam giác $ABC$, ta đều có:
$$1 + \cos A\cos B + \cos B\cos C + \cos C\cos A \le \frac{13}{12}(\cos A + \cos B + \cos C) + \cos A\cos B\cos C. \quad (5)$$
*(Bản in gốc ghi nhầm hệ số $\frac{13}{12}$ thành $\frac{13}{2}$.)*

**Lời giải.**
$$\begin{aligned}
(5) &\Leftrightarrow 1 - 2\cos A\cos B\cos C + 2(\cos A\cos B + \cos B\cos C + \cos C\cos A) + 1 \\
&\quad \le \frac{13}{6}(\cos A + \cos B + \cos C) \\
&\Leftrightarrow \cos^2 A + \cos^2 B + \cos^2 C + 2(\cos A\cos B + \cos B\cos C + \cos C\cos A) + 1 \\
&\quad \le \frac{13}{6}(\cos A + \cos B + \cos C) \\
&\Leftrightarrow (\cos A + \cos B + \cos C)^2 + 1 \le \frac{13}{6}(\cos A + \cos B + \cos C).
\end{aligned}$$

Vì $\cos A + \cos B + \cos C \le \frac{3}{2}$ và $\cos A + \cos B + \cos C = 1 + 4\sin\frac{A}{2}\sin\frac{B}{2}\sin\frac{C}{2} > 1$ nên:
$$(5) \Leftrightarrow \cos A + \cos B + \cos C + \frac{1}{\cos A + \cos B + \cos C} \le \frac{13}{6}. \quad (6)$$

Đặt $t = \cos A + \cos B + \cos C \Rightarrow 1 < t \le \frac{3}{2}$.

Xét hàm số $f(t) = t + \dfrac{1}{t}$ với $t \in \left(1, \frac{3}{2}\right] \Rightarrow f'(t) = \dfrac{t^2 - 1}{t^2} > 0$ với $t \in \left(1, \frac{3}{2}\right]$.

Vậy với $t \in \left(1, \frac{3}{2}\right] \Rightarrow \max f(t) = f\left(\frac{3}{2}\right) = \frac{13}{6}$.

Ta suy ra $(6)$ được chứng minh. Do đó $(5)$ được chứng minh. Dấu "$=$" ở $(5)$ xảy ra khi và chỉ khi $\cos A + \cos B + \cos C = \frac{3}{2} \Leftrightarrow \triangle ABC$ đều.

Cũng với kết quả biến thiên của hàm số $f(t) = t + \dfrac{1}{t}$; $t \in (0, +\infty)$, tùy theo giá trị mà $t$ nhận, bạn đọc dễ dàng chứng minh được, trong $\triangle ABC$ có:

a) $\sin\dfrac{A}{2}\sin\dfrac{B}{2}\sin\dfrac{C}{2} + \dfrac{1}{\sin\dfrac{A}{2}\sin\dfrac{B}{2}\sin\dfrac{C}{2}} \ge \dfrac{65}{8}$;

b) Nếu $\triangle ABC$ nhọn thì:
$$\tan A + \tan B + \tan C + \frac{1}{\cot\dfrac{A}{2}\cot\dfrac{B}{2}\cot\dfrac{C}{2}} \ge 3\sqrt{3} + \frac{1}{3\sqrt{3}}.$$

### Ví dụ 2

Cho $\triangle ABC$ không tù, thỏa mãn hệ thức:
$$\frac{1}{3}(\cos 3A + \cos 3B) - \frac{1}{2}(\cos 2A + \cos 2B) + \cos A + \cos B = \frac{5}{6}. \quad (7)$$
Chứng minh $\triangle ABC$ đều.

**Lời giải.**
$$(7) \Leftrightarrow \left(\frac{4}{3}\cos^3 A - \cos^2 A\right) + \left(\frac{4}{3}\cos^3 B - \cos^2 B\right) = -\frac{1}{6}.$$

Xét hàm số $f(t) = \dfrac{4}{3}t^3 - t^2$ với $t \in [0, 1)$ có $f'(t) = 4t^2 - 2t$; $f'(t) = 0 \Leftrightarrow \left[\begin{array}{l} t = 0, \\ t = \dfrac{1}{2}. \end{array}\right.$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/258/figures/fig-07-bbt-2.svg' | relative_url }}" alt="Bảng biến thiên của hàm số f(t) = (4/3)t^3 - t^2 trên [0, 1) đạt cực tiểu bằng -1/12 tại t = 1/2">
  <figcaption>Bảng biến thiên của hàm số $f(t) = \dfrac{4}{3}t^3 - t^2$ trên $[0, 1)$.</figcaption>
</figure>

Suy ra $\min\limits_{t \in [0, 1)} f(t) = f\left(\frac{1}{2}\right) = -\frac{1}{12}$.

Vậy $\dfrac{4}{3}\cos^3 A - \cos^2 A \ge -\dfrac{1}{12}$, $\dfrac{4}{3}\cos^3 B - \cos^2 B \ge -\dfrac{1}{12}$.

Vậy $(7)$ xảy ra khi và chỉ khi
$$\begin{cases} \cos A = \dfrac{1}{2}, \\ \cos B = \dfrac{1}{2} \end{cases} \Leftrightarrow \triangle ABC \text{ đều.}$$

## III) Sử dụng tính chất đơn điệu và tính liên tục của hàm số

### Ví dụ 1

Chứng minh rằng với mọi tam giác $ABC$ mà $A \le B \le C$ ta đều có:

a) $\tan\dfrac{A}{2} + \tan\dfrac{B}{2} + \tan\dfrac{C}{2} \ge \sqrt{3}$; \quad $(8)$

b)
$$3\tan\frac{A}{2} \le \tan\frac{A}{2} + \tan\frac{B}{2} + \tan\frac{C}{2} - \sqrt{\left(\tan\frac{A}{2} + \tan\frac{B}{2} + \tan\frac{C}{2}\right)^2 - 3} \le 3\tan\frac{B}{2},$$
$$3\tan\frac{B}{2} \le \tan\frac{A}{2} + \tan\frac{B}{2} + \tan\frac{C}{2} + \sqrt{\left(\tan\frac{A}{2} + \tan\frac{B}{2} + \tan\frac{C}{2}\right)^2 - 3} \le 3\tan\frac{C}{2}. \quad (9)$$

**Lời giải.**
- Nếu $A = B = C$ thì các dấu đẳng thức xảy ra ở $(8)$ và $(9)$.
- Nếu $A < B < C \Rightarrow 0 < \frac{A}{2} < \frac{B}{2} < \frac{C}{2} < \frac{\pi}{2} \Rightarrow 0 < \tan\frac{A}{2} < \tan\frac{B}{2} < \tan\frac{C}{2}$.

Xét hàm số
$$f(x) = \left(x - \tan\frac{A}{2}\right)\left(x - \tan\frac{B}{2}\right)\left(x - \tan\frac{C}{2}\right).$$
Với lưu ý $\tan\frac{A}{2}\tan\frac{B}{2} + \tan\frac{B}{2}\tan\frac{C}{2} + \tan\frac{C}{2}\tan\frac{A}{2} = 1$, suy ra:
$$f(x) = x^3 - \left(\tan\frac{A}{2} + \tan\frac{B}{2} + \tan\frac{C}{2}\right)x^2 + x - \tan\frac{A}{2}\tan\frac{B}{2}\tan\frac{C}{2}$$
liên tục và có đạo hàm $\forall x \in \mathbb{R}$.

Ta có:
$$f'(x) = 3x^2 - 2\left(\tan\frac{A}{2} + \tan\frac{B}{2} + \tan\frac{C}{2}\right)x + 1.$$
Mặt khác $f\left(\tan\frac{A}{2}\right) = f\left(\tan\frac{B}{2}\right) = f\left(\tan\frac{C}{2}\right) = 0$, tức là phương trình $f(x) = 0$ có $3$ nghiệm phân biệt nên phương trình $f'(x) = 0$ phải có $2$ nghiệm phân biệt $\Rightarrow$ biệt thức
$$\Delta' = \left(\tan\frac{A}{2} + \tan\frac{B}{2} + \tan\frac{C}{2}\right)^2 - 3 > 0$$
$$\Rightarrow \tan\frac{A}{2} + \tan\frac{B}{2} + \tan\frac{C}{2} > \sqrt{3}.$$
Vậy $(8)$ được chứng minh.

Áp dụng định lí Rôn cho hàm số $f(x)$ trên các đoạn $\left[\tan\frac{A}{2}, \tan\frac{B}{2}\right]$ và $\left[\tan\frac{B}{2}, \tan\frac{C}{2}\right]$ suy ra phương trình $f'(x) = 0$ có $2$ nghiệm $x_1 \in \left(\tan\frac{A}{2}, \tan\frac{B}{2}\right)$ và $x_2 \in \left(\tan\frac{B}{2}, \tan\frac{C}{2}\right)$, hay:
$$\tan\frac{A}{2} < x_1 < \tan\frac{B}{2} < x_2 < \tan\frac{C}{2}. \quad (*)$$

Mặt khác giải phương trình $f'(x) = 0$ ta được:
$$x_{1,2} = \frac{\tan\dfrac{A}{2} + \tan\dfrac{B}{2} + \tan\dfrac{C}{2} \pm \sqrt{\Delta'}}{3}.$$
Thay $x_1$ và $x_2$ vào $(*)$ ta có $(9)$ được chứng minh.

## Bài tập vận dụng

Để kết thúc, xin chúc các bạn tìm tòi và sáng tạo được nhiều các bất đẳng thức lượng giác. Sau đây là vài bài tập vận dụng:

1. Chứng minh rằng mọi tam giác $ABC$ có
   $$\sin 2B + \sin 2C + \frac{2}{\sin A} \le 4.$$
2. $\triangle ABC$ nhọn thì
   $$2\left(\frac{1}{\cos A} + \frac{1}{\cos B}\right) \ge \sqrt{3}(\tan A + \tan B) + 2.$$
