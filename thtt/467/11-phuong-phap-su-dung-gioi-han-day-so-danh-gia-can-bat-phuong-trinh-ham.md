---
layout: thtt_article
title: "Phương pháp sử dụng giới hạn dãy số đánh giá cận trong giải các bài toán về bất phương trình hàm"
slug: 11-phuong-phap-su-dung-gioi-han-day-so-danh-gia-can-bat-phuong-trinh-ham
section: "Diễn đàn phương pháp giải toán"
author: "Lương Ngọc Huyên (GV THPT chuyên Tuyên Quang)"
issue: 467
month: "05"
year: 2016
magazine_pages: "32–35"
pages: [34, 35, 36, 37]
lang: vi
permalink: /thtt/467/11-phuong-phap-su-dung-gioi-han-day-so-danh-gia-can-bat-phuong-trinh-ham/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/467/photos/header-dien-dan-ppgt.webp' | relative_url }}" alt="Chuyên mục Diễn đàn phương pháp giải toán">
</figure>

*Các bài toán về bất phương trình hàm trong kì thi chọn học sinh giỏi luôn gây cho học sinh nhiều khó khăn khi tiếp cận. Việc đánh giá các bất đẳng thức hàm là một rào cản không dễ vượt qua đối với mỗi học sinh. Chính vì vậy, bài viết này sẽ cung cấp một phương pháp hiệu quả khi đánh giá các bất đẳng thức hàm đó là Phương pháp sử dụng giới hạn dãy số đánh giá cận.*

## 1. Phương pháp

Nội dung cơ bản của phương pháp này là để chứng minh $f(x_0) \le M$ ta sẽ *làm tăng* $f(x_0)$; để chứng minh $f(x_0) \ge m$ ta sẽ *làm giảm* $f(x_0)$ bằng hai cách cơ bản dưới đây:
- **Cách 1:** Để chứng minh $f(x_0) \le M$ ta tìm một đánh giá $f(x_0) \le M + u_n$, với $u_n \ge 0, \lim u_n = 0$; để chứng minh $f(x_0) \ge m$ ta tìm một đánh giá $f(x_0) \ge m - v_n$, với $v_n \ge 0, \lim v_n = 0$.
- **Cách 2:** Để chứng minh $f(x_0) \le M$ ta tìm một đánh giá $f(x_0) \le M \cdot u_n$, với $u_n \ge 1, \lim u_n = 1$; để chứng minh $f(x_0) \ge m$ ta tìm một đánh giá $f(x_0) \ge m \cdot v_n$, với $v_n \le 1, \lim v_n = 1$.

## 2. Các bài toán minh họa

**Bài toán 1.** Tìm tất cả các hàm số $f: \mathbb{R} \to \mathbb{R}$ thỏa mãn các điều kiện:
a) $f(x + y) \le f(x) + f(y), \ \forall x, y \in \mathbb{R}$;
b) $f(x) \le e^x - 1, \ \forall x \in \mathbb{R}$.

**Lời giải.** Giả sử $f$ là một hàm số thỏa mãn bài toán. Ta có $f(x + 0) \le f(x) + f(0) \Rightarrow f(0) \ge 0$. Hơn nữa $f(0) \le e^0 - 1 = 0$ cho nên $f(0) = 0$.

Nhận thấy $f(x) = x$ là một hàm số thỏa mãn. Do đó, ta sẽ so sánh $f(x)$ với $x$ bằng cách sử dụng giới hạn dãy số đánh giá cận. Từ giả thiết ta có

$$f(x) \le f\left(\frac{x}{2}\right) + f\left(\frac{x}{2}\right) \le 2\left(e^{\frac{x}{2}} - 1\right),$$

suy ra $f(x) \le 4\left(e^{\frac{x}{4}} - 1\right)$. Bằng quy nạp ta chứng minh được rằng

$$f(x) \le 2^n\left(e^{\frac{x}{2^n}} - 1\right), \quad \forall n \ge 1.$$

Cố định $x_0 \in \mathbb{R}$ thì $f(x_0) \le 2^n\left(e^{\frac{x_0}{2^n}} - 1\right)$ $(1)$. Xét dãy $(a_n)$ với $a_n = 2^n\left(e^{\frac{x_0}{2^n}} - 1\right)$, ta có

$$\lim a_n = \lim\left[\frac{e^{\frac{x_0}{2^n}} - 1}{\dfrac{x_0}{2^n}} \cdot x_0\right] = x_0.$$

Do đó từ $(1)$ suy ra $f(x_0) \le x_0$ hay $f(x) \le x, \ \forall x \in \mathbb{R}$. Vậy

$$f(x) + f(-x) \le x + (-x) = 0 \quad (2).$$

Mặt khác, từ a) suy ra

$$f(x) + f(-x) \ge f(0) = 0 \quad (3).$$

Kết hợp $(2)$ và $(3)$ ta được $f(x) + f(-x) = 0$. Suy ra $f(x) = x, \ \forall x \in \mathbb{R}$. Thử lại thấy đúng.

*Bình luận.* Đây là một bài toán hay trong kì thi Olympic Trại hè Hùng Vương lần thứ IX. Có rất ít học sinh làm được bài toán này vì hai lí do: kĩ năng giải bất phương trình hàm chưa tốt, và phương pháp kết hợp giới hạn dãy số đánh giá cận còn khá mới mẻ.

---

**Bài toán 2.** Tìm tất cả các hàm số $f: [1; +\infty) \to [1; +\infty)$ thỏa mãn các điều kiện:
a) $f(x) \le 2(1 + x), \ \forall x \in [1; +\infty)$;
b) $x \cdot f(1 + x) = f^2(x) - 1, \ \forall x \in [1; +\infty)$.

**Lời giải.** Giả sử $f$ là một hàm số thỏa mãn bài toán. Cố định $x \in [1; +\infty)$, ta có

$$\frac{f^2(x) - 1}{x} = f(x + 1) \ge 1 \Rightarrow f^2(x) \ge x + 1 \Rightarrow f(x) \ge \sqrt{x + 1} > x^{\frac{1}{2}};$$

$$f^2(x) = 1 + x \cdot f(x + 1) \ge 1 + x\sqrt{x + 1} > x^{\frac{3}{2}} \Rightarrow f(x) > x^{\frac{3}{4}} = x^{1 - \frac{1}{2^2}}.$$

Bằng quy nạp ta chứng minh được

$$f(x) > x^{1 - \frac{1}{2^n}}, \quad \forall n \ge 1 \quad (*).$$

Lấy giới hạn hai vế $(*)$ khi cho $n \to +\infty$ ta được $f(x) \ge x$ $(1)$. Mặt khác

$$f^2(x) = 1 + x \cdot f(x + 1) \stackrel{(1)}{\ge} 1 + x(x + 1) > \left(x + \frac{1}{2}\right)^2 \Rightarrow f(x) > x + \frac{1}{2};$$

$$f^2(x) = 1 + x \cdot f(x + 1) > 1 + x\left(x + \frac{3}{2}\right) > \left(x + \frac{3}{4}\right)^2 \Rightarrow f(x) > x + \frac{3}{4} = x + 1 - \frac{1}{2^2}.$$

Bằng quy nạp ta chứng minh được

$$f(x) > x + 1 - \frac{1}{2^k}, \quad \forall k \ge 1 \quad (**).$$

Lấy giới hạn hai vế $(**)$ khi cho $k \to +\infty$ ta được $f(x) \ge x + 1$ $(2)$. Ta lại có

$$f^2(x) = 1 + x \cdot f(x + 1) \stackrel{\text{a)}}{\le} 1 + x(2(x + 2)) < 2(x + 1)^2 \Rightarrow f(x) < \sqrt{2}(x + 1).$$

Bằng quy nạp ta chứng minh được

$$f(x) < 2^{\frac{1}{2^m}}(x + 1), \quad \forall m \ge 1 \quad (***).$$

Lấy giới hạn hai vế $(***)$ khi cho $m \to +\infty$ ta được $f(x) \le x + 1$ $(3)$. Từ $(2)$ và $(3)$ suy ra $f(x) = x + 1, \ \forall x \in [1; +\infty)$. Thử lại thấy đúng.

---

**Bài toán 3 (VMO 2003).** Đặt $F = \left\{f: \mathbb{R}^+ \to \mathbb{R}^+ \mid f(3x) \ge f(f(2x)) + x, \ \forall x \in \mathbb{R}^+\right\}$. Tìm giá trị lớn nhất của $\alpha$ sao cho với mọi $f \in F$ ta luôn có $f(x) \ge \alpha x$.

**Lời giải.** Giả sử $\alpha_0$ là giá trị lớn nhất của $\alpha$. Ta thấy $f(x) = \dfrac{x}{2} \in F \Rightarrow \alpha_0 \le \dfrac{1}{2}$ $(1)$.

Mặt khác, với mọi $f \in F$, ta có $f(3x) \ge f(f(2x)) + x > x \Rightarrow f(x) > \dfrac{1}{3}x$. Đặt $\alpha_1 = \dfrac{1}{3} \Rightarrow f(x) > \alpha_1 x$. Khi đó

$$f(3x) \ge f(f(2x)) + x > 2\alpha_1^2 x + x \Rightarrow f(x) > \frac{2\alpha_1^2 + 1}{3}x.$$

Đặt $\alpha_2 = \dfrac{2\alpha_1^2 + 1}{3} \Rightarrow f(x) > \alpha_2 x$. Bằng quy nạp ta chứng minh được $f(x) > \alpha_n x, \ \forall n \ge 1$ với $(\alpha_n)$ xác định bởi

$$\begin{cases} \alpha_1 = \dfrac{1}{3} \\ \alpha_{n+1} = \dfrac{2\alpha_n^2 + 1}{3}, \ \forall n \ge 1. \end{cases}$$

Dễ thấy $\dfrac{1}{3} \le \alpha_n < \dfrac{1}{2}$ và $\alpha_{n+1} \ge \alpha_n, \ \forall n \ge 1$. Suy ra dãy $(\alpha_n)$ có giới hạn hữu hạn $\lim \alpha_n = \dfrac{1}{2}$. Do đó từ $f(x) > \alpha_n x, \ \forall n \ge 1$ ta thu được $f(x) \ge \dfrac{1}{2}x, \ \forall x \in \mathbb{R}^+ \Rightarrow \alpha_0 \ge \dfrac{1}{2}$ $(2)$.

Từ $(1)$ và $(2)$ suy ra $\alpha_0 = \dfrac{1}{2}$.

---

**Bài toán 4 (Belarus 1997).** Cho hàm số $f: \mathbb{R}^+ \to \mathbb{R}^+$ thỏa mãn $f(2x) \ge x + f(f(x)), \ \forall x \in \mathbb{R}^+$. Chứng minh rằng $f(x) \ge x, \ \forall x \in \mathbb{R}^+$.

**Lời giải.** Từ giả thiết ta có $f(x) > \dfrac{1}{2}x, \ \forall x \in \mathbb{R}^+$. Cố định $x \in \mathbb{R}^+$ và đặt $a_1 = \dfrac{1}{2}$ thì $f(x) > a_1 x$. Khi đó

$$f(x) \ge \frac{x}{2} + f\left(f\left(\frac{x}{2}\right)\right) > \frac{x}{2} + a_1 f\left(\frac{x}{2}\right) > \frac{1 + a_1^2}{2}x = a_2 x$$

với $a_2 = \dfrac{1 + a_1^2}{2}$. Bằng quy nạp ta chứng minh được $f(x) > a_n x, \ \forall n \ge 1$ với $(a_n)$ xác định bởi $a_1 = \dfrac{1}{2}$, $a_{n+1} = \dfrac{1 + a_n^2}{2}, \ n \ge 1$.

Dễ thấy $\lim a_n = 1$ nên từ $f(x) > a_n x, \ \forall n \ge 1$ suy ra $f(x) \ge x$. Vậy $f(x) \ge x, \ \forall x \in \mathbb{R}^+$.

---

**Bài toán 5 (China 1998).** Cho hàm số $f: \mathbb{R} \to \mathbb{R}$ thỏa mãn các điều kiện:
a) $f^2(x) \le 2x^2 f\left(\dfrac{x}{2}\right), \ \forall x \in \mathbb{R}$;
b) $f(x) \le 1, \ \forall x \in (-1; 1)$.

Chứng minh rằng $f(x) \le \dfrac{x^2}{2}, \ \forall x \in \mathbb{R}$.

**Lời giải.** Nhận thấy $f(0) = 0$, do đó ta chỉ cần chứng minh bất đẳng thức trên với $x \ne 0$. Với $x \ne 0$ ta có

$$f^2(x) \le 2x^2 f\left(\frac{x}{2}\right) \Rightarrow \left(\frac{f(x)}{x^2}\right)^2 \le \frac{2f\left(\frac{x}{2}\right)}{x^2} \Rightarrow \left(\frac{2f(x)}{x^2}\right)^2 \le \frac{2f\left(\frac{x}{2}\right)}{\left(\frac{x}{2}\right)^2}.$$

Đặt $g(x) = \dfrac{2f(x)}{x^2}, \ x \ne 0$. Khi đó $g^2(x) \le g\left(\dfrac{x}{2}\right)$ $(1)$.

Từ $(1)$ bằng quy nạp ta chứng minh được

$$g^{2^n}(x) \le g\left(\frac{x}{2^n}\right) \Rightarrow g(x) \le \sqrt[2^n]{g\left(\frac{x}{2^n}\right)}, \quad \forall n \in \mathbb{N}^* \quad (2).$$

Chú ý rằng $f(x) \le 1, \ \forall x \in (-1; 1)$ nên $g(x) \le \dfrac{2}{x^2}$ nếu $x \in (-1; 1)$. Do đó, từ $(2)$ suy ra

$$g(x) \le \sqrt[2^n]{g\left(\frac{x}{2^n}\right)} \le \sqrt[2^n]{\frac{2^{2n + 1}}{x^2}} = \frac{2^{\frac{2n + 1}{2^n}}}{x^{\frac{1}{2^{n - 1}}}} \quad (3)$$

nếu $\dfrac{x}{2^n} \in (-1; 1)$. Cố định $x$ và lấy giới hạn hai vế $(3)$ khi cho $n \to +\infty$ ta được

$$g(x) \le \lim \frac{2^{\frac{2n + 1}{2^n}}}{x^{\frac{1}{2^{n - 1}}}} = \frac{2^0}{x^0} = 1, \quad \forall x \ne 0 \quad (4).$$

Từ $(4)$ suy ra $f(x) \le \dfrac{x^2}{2}, \ \forall x \in \mathbb{R}^*$ và do đó $f(x) \le \dfrac{x^2}{2}, \ \forall x \in \mathbb{R}$.

---

**Bài toán 6 (Bulgaria 1998).** Chứng minh rằng không tồn tại hàm số $f: \mathbb{R}^+ \to \mathbb{R}^+$ thỏa mãn

$$f^2(x) \ge f(x + y)(f(x) + y), \quad \forall x, y \in \mathbb{R}^+ \quad (1).$$

**Lời giải.** Giả sử tồn tại hàm số $f$ thỏa mãn điều kiện đã cho. Từ $(1)$ ta có

$$\frac{f^2(x)}{f(x) + y} - f(x) \ge f(x + y) - f(x) \Rightarrow f(x) - f(x + y) \ge \frac{y \cdot f(x)}{f(x) + y} > 0, \quad \forall x, y \in \mathbb{R}^+.$$

Suy ra $f$ là hàm số giảm trên $\mathbb{R}^+$. Cố định $x \in \mathbb{R}^+$, khi đó với mọi $n \in \mathbb{N}^*$ ta có

$$f(x) - f\left(x + \frac{1}{n}\right) \ge \frac{\dfrac{1}{n} \cdot f(x)}{\dfrac{1}{n} + f(x)}; \qquad f\left(x + \frac{1}{n}\right) - f\left(x + \frac{2}{n}\right) \ge \frac{\dfrac{1}{n} \cdot f\left(x + \frac{1}{n}\right)}{\dfrac{1}{n} + f\left(x + \frac{1}{n}\right)};$$

$$\dots, \qquad f\left(x + \frac{n - 1}{n}\right) - f(x + 1) \ge \frac{\dfrac{1}{n} \cdot f\left(x + \frac{n - 1}{n}\right)}{\dfrac{1}{n} + f\left(x + \frac{n - 1}{n}\right)}.$$

Vì hàm số $g(t) = \dfrac{\frac{1}{n} \cdot t}{\frac{1}{n} + t}$ tăng và hàm số $f$ giảm trên $\mathbb{R}^+$ nên

$$\frac{\dfrac{1}{n} \cdot f(x)}{\dfrac{1}{n} + f(x)} > \frac{\dfrac{1}{n} \cdot f\left(x + \frac{1}{n}\right)}{\dfrac{1}{n} + f\left(x + \frac{1}{n}\right)} > \dots > \frac{\dfrac{1}{n} \cdot f(x + 1)}{\dfrac{1}{n} + f(x + 1)}.$$

Do đó, nếu chọn $n$ sao cho $f(x + 1) > \dfrac{1}{n}$ thì ta được

$$f(x) - f\left(x + \frac{1}{n}\right) \ge \frac{\dfrac{1}{n} \cdot \dfrac{1}{n}}{\dfrac{1}{n} + \dfrac{1}{n}} = \frac{1}{2n}; \qquad f\left(x + \frac{1}{n}\right) - f\left(x + \frac{2}{n}\right) \ge \frac{1}{2n}; \quad \dots; \quad f\left(x + \frac{n - 1}{n}\right) - f(x + 1) \ge \frac{1}{2n}.$$

Cộng các bất đẳng thức trên suy ra $f(x) - f(x + 1) > \dfrac{1}{2} \Rightarrow f(1) - f(n) > \dfrac{n - 1}{2}$. Chọn $n \in \mathbb{N}^*$ thỏa mãn đồng thời $\dfrac{n - 1}{2} > f(1)$ và $f(x + 1) > \dfrac{1}{n}$ thì $f(n) < 0$. Điều này là vô lí. Vậy không tồn tại hàm số $f$.

---

*Bài toán dưới đây sử dụng giới hạn của hàm số để đánh giá cận. Đó là sự mở rộng tất yếu từ giới hạn dãy số sang giới hạn hàm số.*

**Bài toán 7.** Chứng minh rằng không tồn tại hàm số $f: \mathbb{R} \to \mathbb{R}$ thỏa mãn các điều kiện:
a) $f(0) > 0$;
b) $f(x + y) \ge f(x) + y \cdot f(f(x)), \ \forall x, y \in \mathbb{R}$.

**Lời giải.** Giả sử tồn tại hàm số $f$ thỏa mãn điều kiện đã cho. Nếu $f(f(x)) \le 0, \ \forall x \in \mathbb{R}$ thì $f(x + y) \ge f(x) + y \cdot f(f(x)) \ge f(x), \ \forall y \le 0$, do đó $f$ là hàm giảm không ngặt. Từ bất đẳng thức $f(0) > 0 \ge f(f(x))$ và tính giảm không ngặt của hàm $f$ suy ra $f(x) \ge 0 \Rightarrow f(f(x)) \ge 0$, bởi vậy $f(f(x)) = 0, \ \forall x \in \mathbb{R}$. Kết hợp với b) ta có $f(x + y) \ge f(x) \Rightarrow f(y) \ge f(0) > 0, \ \forall y \in \mathbb{R}$. Điều này là vô lí vì $f(f(x)) = 0$.

Do đó tồn tại $z$ sao cho $f(f(z)) > 0$. Mặt khác, từ b) ta có $f(x + z) \ge f(z) + x \cdot f(f(z))$. Suy ra

$$\lim_{x \to +\infty} f(x) = +\infty \quad \text{và} \quad \lim_{x \to +\infty} f(f(x)) = +\infty \quad (*).$$

Từ $(*)$ suy ra: tồn tại $x, y > 0$ sao cho

$$f(x) > 1, \quad f(f(x)) > 1, \quad y \ge \frac{x + 1}{f(f(x)) - 1}, \quad f(f(x + y + 1)) \ge 0 \quad (\text{c}).$$

Khi đó $f(x + y) \ge f(x) + y \cdot f(f(x)) \ge x + y + 1$ (d). Vậy

$$f(f(x + y)) = f\big((x + y + 1) + (f(x + y) - (x + y + 1))\big)$$

$$\stackrel{\text{b)}}{\ge} f(x + y + 1) + \big(f(x + y) - (x + y + 1)\big) \cdot f(f(x + y + 1))$$

$$\stackrel{\text{(d)}}{\ge} f(x + y + 1) \stackrel{\text{b)}}{\ge} f(x + y) + f(f(x + y))$$

$$\stackrel{\text{b)}}{\ge} f(x) + y \cdot f(f(x)) + f(f(x + y)) \stackrel{\text{(c)}}{>} 1 + y + f(f(x + y)) > f(f(x + y)).$$

Điều này là vô lí. Do đó không tồn tại hàm $f$.

## Bài tập

1. Chứng minh rằng không tồn tại hàm số $f: \mathbb{R} \to \mathbb{R}$ thỏa mãn $(f(x))^2 \ge (f(x) + y)f(x + y); \ \forall x, y \in \mathbb{R}$.
2. Tìm tất cả các hàm số $f: \mathbb{R} \to \mathbb{R}$ thỏa mãn $f(x) \ge x + 1$ và $f(x + y) \ge f(x)f(y); \ \forall x, y \in \mathbb{R}$.
3. Cho hàm số $f: \mathbb{R} \to \mathbb{R}$ thỏa mãn $f^2(x + y) \ge f^2(x) + 2f(xy) + f^2(y); \ \forall x, y \in \mathbb{R}$. Chứng minh rằng $-2 \le f(x) \le 0, \ \forall x \in \mathbb{R}$.
4. Tìm tất cả các hàm số $f: [0; +\infty) \to \mathbb{R}^+$ thỏa mãn $\begin{cases} 2^x > f(x) > 0 \\ f(x + 1) = 2^x - 3f(x) \end{cases}, \ \forall x \ge 0$.
