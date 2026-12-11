---
layout: thtt_article
title: "Giải phương trình vô tỉ bằng cách đánh giá"
slug: "01-giai-phuong-trinh-vo-ti-bang-cach-danh-gia"
section: "Dành cho Trung học cơ sở"
author: "Nguyễn Tất Thu (GV THPT Lê Quý Đôn, Biên Hòa, Đồng Nai)"
issue: 345
month: "03"
year: 2006
magazine_pages: "1–2"
pages: "1–2"
lang: vi
permalink: /thtt/345/01-giai-phuong-trinh-vo-ti-bang-cach-danh-gia/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/345/photos/banner-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho Trung học cơ sở">
</figure>

Có nhiều cách giải phương trình vô tỉ, chẳng hạn phương pháp giải phương trình vô tỉ bằng cách dùng các biểu thức liên hợp (xem THTT số 333 tháng 3-2005). Trong bài viết này xin giới thiệu phương pháp giải phương trình vô tỉ bằng cách đánh giá và thường gặp hai cách đánh giá sau đây.

### Cách 1. Tìm một nghiệm và chứng minh đó là nghiệm duy nhất

**Thí dụ 1.** *Giải phương trình*

$$\sqrt{\frac{6}{3-x}} + \sqrt{\frac{8}{2-x}} = 6 \qquad (1)$$

**Lời giải.** Điều kiện $x < 2$.

Với phương trình vô tỉ dạng này ta thường dự đoán nghiệm là các giá trị của $x$ mà biểu thức dưới căn nhận giá trị là một số chính phương. Nhận thấy nghiệm của (1) phải lớn hơn $1$. Bằng cách thử ta thấy rằng (1) có một nghiệm là $x = \dfrac{3}{2}$. Ta chứng minh đó là nghiệm duy nhất của (1). Thật vậy:

- Với $x < \dfrac{3}{2}$ ta có $\sqrt{\dfrac{6}{3-x}} < 2$ và $\sqrt{\dfrac{8}{2-x}} < 4$. Do đó $\sqrt{\dfrac{6}{3-x}} + \sqrt{\dfrac{8}{2-x}} < 6$. Suy ra (1) không có nghiệm trong $\left(-\infty; \dfrac{3}{2}\right)$.
- Với $\dfrac{3}{2} < x < 2$, chứng minh tương tự ta có $\sqrt{\dfrac{6}{3-x}} + \sqrt{\dfrac{8}{2-x}} > 6$. Suy ra (1) không có nghiệm trong $\left(\dfrac{3}{2}; 2\right)$.

Vậy PT (1) có nghiệm duy nhất $x = \dfrac{3}{2}$.

Ta thấy giải phương trình bằng cách đánh giá này thì điều quan trọng là phải đoán được nghiệm của nó. Để đoán nghiệm ta nên chỉ ra khoảng chứa nghiệm và xét trường hợp đặc biệt để tìm ra nghiệm trong đó.

**Thí dụ 2.** *Giải phương trình*

$$3x\left(2 + \sqrt{9x^2 + 3}\right) + (4x + 2)\left(1 + \sqrt{1 + x + x^2}\right) = 0 \qquad (2)$$

**Lời giải.**

$$(2) \Leftrightarrow 3x\left(2 + \sqrt{(3x)^2 + 3}\right) + (2x+1)\left(2 + \sqrt{(2x+1)^2 + 3}\right) = 0$$

$$\Leftrightarrow 3x\left(2 + \sqrt{(3x)^2 + 3}\right) = -(2x+1)\left(2 + \sqrt{(2x+1)^2 + 3}\right).$$

Nhận thấy nếu $3x = -(2x+1) \Leftrightarrow x = -\dfrac{1}{5}$ thì các biểu thức trong căn ở hai vế bằng nhau. Vậy $x = -\dfrac{1}{5}$ là một nghiệm của (2). Hơn nữa, nghiệm của (2) nằm trong khoảng $\left(-\dfrac{1}{2}; 0\right)$. Ta chứng minh $x = -\dfrac{1}{5}$ là nghiệm duy nhất của (2).

- Với $-\dfrac{1}{2} < x < -\dfrac{1}{5}$ ta có $3x < -2x - 1 < 0 \Rightarrow (3x)^2 > (2x+1)^2 \Rightarrow 2 + \sqrt{(3x)^2 + 3} > 2 + \sqrt{(2x+1)^2 + 3}$.
  Từ đó suy ra:

$$3x\left(2 + \sqrt{(3x)^2 + 3}\right) < -(2x+1)\left(2 + \sqrt{(2x+1)^2 + 3}\right)$$

*(Lưu ý: với $3x < -(2x+1) < 0$ và hai nhân tử dương $2 + \sqrt{(3x)^2+3} > 2 + \sqrt{(2x+1)^2+3} > 0$, tích bên trái âm hơn tích bên phải nên phương trình vô nghiệm trong khoảng này; nguyên bản in dấu $>$ do đổi chiều).* Vậy (2) không có nghiệm trong $\left(-\dfrac{1}{2}; -\dfrac{1}{5}\right)$.
- Chứng minh tương tự ta cũng đi đến (2) không có nghiệm trong $\left(-\dfrac{1}{5}; 0\right)$.

Vậy PT (2) có nghiệm duy nhất $x = -\dfrac{1}{5}$.

### Cách 2. Đánh giá hai vế

Xét phương trình $f(x) = g(x)$ xác định trên $D$.

Nếu $\begin{cases} f(x) \ge m(x) \\ g(x) \le m(x) \end{cases} \forall x \in D$ thì

$$f(x) = g(x) \text{ với } x \in D \iff \begin{cases} f(x) = m(x) \\ g(x) = m(x). \end{cases}$$

Trong cách đánh giá này ta thường dùng các bất đẳng thức quen thuộc để đánh giá hai vế. Sau đây là một số thí dụ minh họa.

**Thí dụ 3.** *Giải phương trình*

$$\sqrt{1 + \sqrt{2x - x^2}} + \sqrt{1 - \sqrt{2x - x^2}} = 2(x - 1)^4(2x^2 - 4x + 1) \qquad (3)$$

**Lời giải.** Điều kiện $0 \le x \le 2$.

Đặt $t = (x - 1)^2$, ta có $0 \le t \le 1$. PT (3) trở thành:

$$\sqrt{1 + \sqrt{1 - t}} + \sqrt{1 - \sqrt{1 - t}} = 2t^2(2t - 1).$$

Nhận thấy $2t - 1 \ge 0 \Leftrightarrow t \ge \dfrac{1}{2}$. Bình phương hai vế và rút gọn ta được:

$$1 + \sqrt{t} = 2t^4(2t - 1)^2 \Leftrightarrow \frac{1}{t^4} + \frac{1}{t^3\sqrt{t}} = 2(2t - 1)^2.$$

Vì $t \le 1$ nên $\dfrac{1}{t^4} + \dfrac{1}{t^3\sqrt{t}} \ge 2 \ge 2(2t - 1)^2$.

Từ đó suy ra $t = 1 \Leftrightarrow x = 2$ (hoặc kiểm tra $x = 0$ cũng cho $t = 1$). Vậy nghiệm của PT (3) là $x = 2$ (và $x = 0$).

**Thí dụ 4.** *Giải phương trình*

$$\sqrt{3x^2 - 1} + \sqrt{x^2 - x} - x\sqrt{x^2 + 1} = \frac{1}{2\sqrt{2}}(7x^2 - x + 4) \qquad (4)$$

**Lời giải.** Điều kiện $x \ge 1$ hoặc $x \le -\dfrac{1}{\sqrt{3}}$.

Gọi vế trái và vế phải của (4) thứ tự là $A$ và $B$. Áp dụng BĐT Bunhiacovski cho hai bộ số $(1, 1, -x)$ và $\left(\sqrt{3x^2 - 1}, \sqrt{x^2 - x}, \sqrt{x^2 + 1}\right)$ ta có:

$$A \le \sqrt{(x^2 + 2)(5x^2 - x)}.$$

Dấu "=" xảy ra khi và chỉ khi $x = -1$.

Do $x \ge 1$ hoặc $x \le -\dfrac{1}{\sqrt{3}}$ nên $5x^2 - x > 0$. Áp dụng BĐT Cauchy ta có:

$$B = \frac{1}{2\sqrt{2}}\left[5x^2 - x + 2(x^2 + 2)\right] \ge \frac{1}{2\sqrt{2}} \cdot 2\sqrt{(5x^2 - x)2(x^2 + 2)} = \sqrt{(5x^2 - x)(x^2 + 2)}.$$

Dấu "=" xảy ra khi và chỉ khi $x = -1$ hoặc $x = \dfrac{4}{3}$.

Vậy nghiệm của PT (4) là $x = -1$.

**Thí dụ 5.** *Giải phương trình*

$$\sqrt{13x^2 - 6x + 10} + \sqrt{5x^2 - 13x + \frac{17}{2}} + \sqrt{17x^2 - 48x + 36} = \frac{1}{2}(36x - 8x^2 - 21) \qquad (5)$$

**Lời giải.** Gọi vế trái và vế phải của (5) theo thứ tự là $C$ và $D$. Ta có:

$$C = \sqrt{(3x + 1)^2 + (2x - 3)^2} + \sqrt{\left(2x - \frac{5}{2}\right)^2 + \left(x - \frac{3}{2}\right)^2} + \sqrt{x^2 + (4x - 6)^2}$$

$$\ge |3x + 1| + \left|2x - \frac{5}{2}\right| + |x| \ge \left|3x + 1 + 2x - \frac{5}{2} + x\right| = \left|6x - \frac{3}{2}\right| \ge 6x - \frac{3}{2}.$$

Dấu "=" xảy ra khi và chỉ khi $x = \dfrac{3}{2}$.

Mặt khác:

$$D = \frac{1}{2}\left[12x - 3 - 2(4x^2 - 12x + 9)\right] = \frac{1}{2}\left[12x - 3 - 2(2x - 3)^2\right] \le \frac{1}{2}(12x - 3) = 6x - \frac{3}{2}.$$

Dấu "=" xảy ra khi và chỉ khi $x = \dfrac{3}{2}$.

Vậy nghiệm của PT (5) là $x = \dfrac{3}{2}$.

### Bài tập luyện tập

Cuối cùng, chúng tôi xin đưa ra một số bài để các bạn luyện tập.

*Giải các phương trình sau:*

1. $\sqrt{4x - 1} + \sqrt{4x^2 - 1} = 1$;
2. $4\sqrt{x + 1} = x^2 - 5x + 4$;
3. $\sqrt{x^2 + 2x} + \sqrt{2x - 1} = \sqrt{3x^2 + 4x + 1}$;
4. $(x + 2)\sqrt{x + 1} = 2x + 1$;
5. $\sqrt{(x + 2)(2x - 1)} - 3\sqrt{x + 6} = 4 - \sqrt{(x + 6)(2x - 1)} + 3\sqrt{x + 2}$;
6. $32x^2 - 4x + 1 = \sqrt{4x(8x + 1)}$.
