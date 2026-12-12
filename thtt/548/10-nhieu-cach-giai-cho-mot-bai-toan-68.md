---
layout: thtt_article
title: "Nhiều cách giải cho một bài toán (Bài toán 68 & Bài toán 70)"
slug: "10-nhieu-cach-giai-cho-mot-bai-toan-68"
section: "Nhiều cách giải cho một bài toán"
author: "Trần Đức Phương – Lê Mai – Mai Văn Năm"
issue: 548
month: 2
year: 2023
magazine_pages: "43–44"
pages: "43–44"
lang: vi
permalink: /thtt/548/10-nhieu-cach-giai-cho-mot-bai-toan-68/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/548/photos/sec-nhieu-cach-giai.webp' | relative_url }}" alt="Chuyên mục Nhiều cách giải cho một bài toán">
</figure>

## Bài toán 68

*Giải phương trình:* $x + \dfrac{x}{\sqrt{x^2 - 1} } = 2\sqrt{2}$.

**Lời giải.** ĐK: $x^2 - 1 > 0 \Leftrightarrow x < -1$ hoặc $x > 1$. Với $x < -1$ ta có $x + \dfrac{x}{\sqrt{x^2 - 1} } < 0 < 2\sqrt{2}$. Vậy ĐK trở thành $x > 1$.

**Cách 1.** Bình phương hai vế ta có:

$$x^2 + 2\frac{x^2}{\sqrt{x^2 - 1} } + \frac{x^2}{x^2 - 1} = 8 \Leftrightarrow \frac{x^4}{x^2 - 1} + 2\frac{x^2}{\sqrt{x^2 - 1} } - 8 = 0$$

$$\Leftrightarrow \frac{x^2}{\sqrt{x^2 - 1} } = 2 \Leftrightarrow x^4 - 4x^2 + 4 = 0 \Leftrightarrow x^2 = 2 \Leftrightarrow x = \sqrt{2}.$$

**Cách 2.** $x = 0$ không là nghiệm PT nên nhân hai vế với $x\sqrt{x^2 - 1}$:

$$x^2\sqrt{x^2 - 1} + x^2 = 2\sqrt{2}x\sqrt{x^2 - 1} \Leftrightarrow \left(x - \sqrt{2}\sqrt{x^2 - 1}\right)^2 + \sqrt{x^2 - 1}\left(x^2 - 2\sqrt{x^2 - 1}\right) = 0$$

$$\Leftrightarrow \left(x - \sqrt{2}\sqrt{x^2 - 1}\right)^2 + \sqrt{x^2 - 1}\left(\sqrt{x^2 - 1} - 1\right)^2 = 0 \Leftrightarrow \begin{cases} x - \sqrt{2}\sqrt{x^2 - 1} = 0 \\ \sqrt{x^2 - 1} - 1 = 0 \end{cases} \Leftrightarrow x = \sqrt{2}.$$

**Cách 3.** PT tương đương với $x\sqrt{x^2 - 1} + x = 2\sqrt{2}\sqrt{x^2 - 1} \Leftrightarrow (x\sqrt{x^2 - 1} - x) + (2x - 2\sqrt{2}\sqrt{x^2 - 1}) = 0$:

$$\Leftrightarrow \frac{x(x^2 - 2)}{\sqrt{x^2 - 1} + 1} - \frac{2(x^2 - 2)}{x + \sqrt{2}\sqrt{x^2 - 1} } = 0 \Leftrightarrow (x^2 - 2)\left(x^2 + \sqrt{2}x\sqrt{x^2 - 1} - 2\sqrt{x^2 - 1} - 2\right) = 0$$

$$\Leftrightarrow (x^2 - 2)(x - \sqrt{2})\left(x + \sqrt{2} + \sqrt{2}\sqrt{x^2 - 1}\right) = 0 \Leftrightarrow x = \sqrt{2}.$$

**Cách 4.** PT trở thành $\sqrt{x^2 - 1}(x - \sqrt{2}) + (\sqrt{2} - \sqrt{2}\sqrt{x^2 - 1}) + (x - \sqrt{2}) = 0$:

$$\Leftrightarrow \left[\begin{array}{l} x = \sqrt{2} \\ \sqrt{x^2 - 1} + 1 - \dfrac{\sqrt{2}(x + \sqrt{2})}{\sqrt{x^2 - 1} + 1} = 0\ (1). \end{array}\right.$$

PT $(1) \Leftrightarrow x^2 + 2\sqrt{x^2 - 1} - \sqrt{2}x - 2 = 0 \Leftrightarrow (x^2 - 2)\!\left(1 + \dfrac{\sqrt{2} }{\sqrt{2}\sqrt{x^2 - 1} + x}\right) = 0 \Leftrightarrow x = \sqrt{2}$.

**Cách 5.** PT tương đương với $\sqrt{x^2 - 1}(x - \sqrt{2}) + (x - \sqrt{2}\sqrt{x^2 - 1}) = 0$:

$$\Leftrightarrow \left[\begin{array}{l} x = \sqrt{2} \\ \sqrt{x^2 - 1} - \dfrac{x + \sqrt{2} }{\sqrt{2}\sqrt{x^2 - 1} + x} = 0\ (2). \end{array}\right.$$

PT $(2) \Leftrightarrow \sqrt{2}(x^2 - 1) + x\sqrt{x^2 - 1} - x - \sqrt{2} = 0 \Leftrightarrow (x^2 - 2)\!\left(\dfrac{x}{\sqrt{x^2 - 1} + 1} + \sqrt{2}\right) = 0 \Leftrightarrow x = \sqrt{2}$.

**Cách 6.** Đặt $t = \sqrt{x^2 - 1} > 0 \Rightarrow x = \sqrt{t^2 + 1}$. PT trở thành $(t + 1)\sqrt{t^2 + 1} = 2\sqrt{2}t$:

$$\Leftrightarrow (t + 1)(\sqrt{t^2 + 1} - \sqrt{2}) - \sqrt{2}t + \sqrt{2} = 0 \Leftrightarrow \left[\begin{array}{l} t = 1 \\ \dfrac{(t + 1)^2}{\sqrt{t^2 + 1} + \sqrt{2} } - \sqrt{2} = 0\ (3). \end{array}\right.$$

PT $(3) \Leftrightarrow t^2 + 2t - 1 = \sqrt{2}\sqrt{t^2 + 1} \Leftrightarrow \begin{cases} t \ge -1 + \sqrt{2} \\ (t^2 - 1)(t^2 + 4t + 1) = 0 \end{cases} \Leftrightarrow t = 1 \Leftrightarrow x = \sqrt{2}$.

**Cách 7.** Đặt $a = \dfrac{1}{x}, b = \dfrac{\sqrt{x^2 - 1} }{x}$ ($0 < a, b < 1$). Ta có hệ $\begin{cases} a^2 + b^2 = 1 \\ \frac{1}{a} + \frac{1}{b} = 2\sqrt{2} \end{cases} \Leftrightarrow \begin{cases} (a + b)^2 - 2ab = 1 \\ a + b = 2\sqrt{2}ab \end{cases}$:

$$\Leftrightarrow \begin{cases} 8a^2b^2 - 2ab - 1 = 0 \\ a + b = 2\sqrt{2}ab \end{cases} \Leftrightarrow \begin{cases} ab = \frac{1}{2} \\ a + b = \sqrt{2} \end{cases} \Leftrightarrow a = b = \frac{1}{\sqrt{2} } \Leftrightarrow x = \sqrt{2}.$$

**Cách 8 (Sử dụng lượng giác).** Đặt $x = \dfrac{1}{\cos\alpha}$ với $\alpha \in \left(0; \dfrac{\pi}{2}\right)$. PT trở thành:

$$\frac{1}{\cos\alpha} + \frac{1}{\sin\alpha} = 2\sqrt{2} \Leftrightarrow \sin\alpha + \cos\alpha = 2\sqrt{2}\sin\alpha\cos\alpha \Leftrightarrow \sin\!\left(\alpha + \frac{\pi}{4}\right) = \sin 2\alpha$$

$$\Leftrightarrow \left[\begin{array}{l} \alpha = \dfrac{\pi}{4} + k2\pi \\ \alpha = \dfrac{\pi}{4} + \dfrac{k2\pi}{3} \end{array}\right. \Leftrightarrow \alpha = \frac{\pi}{4} + \frac{k2\pi}{3}.$$

Do $\alpha \in \left(0; \dfrac{\pi}{2}\right) \Rightarrow \alpha = \dfrac{\pi}{4} \Rightarrow x = \dfrac{1}{\cos\frac{\pi}{4} } = \sqrt{2}$.

**Cách 9.** Xét hàm số $f(x) = x + \dfrac{x}{\sqrt{x^2 - 1} }$ với $x > 1$:

$$f'(x) = 1 - \frac{1}{(x^2 - 1)\sqrt{x^2 - 1} } = \frac{\left(\sqrt{x^2 - 1}\right)^3 - 1}{(x^2 - 1)\sqrt{x^2 - 1} }.$$

$f'(x) = 0 \Leftrightarrow x = \sqrt{2}$. Lập bảng biến thiên ta được $\min_{(1; +\infty)} f(x) = 2\sqrt{2}$ tại $x = \sqrt{2}$. Vậy nghiệm của phương trình là $x = \sqrt{2}$.

*— Trần Đức Phương (GV THPT Giao Thủy, Nam Định)*

*Nhận xét.* Biểu dương các bạn Nguyễn Trung Dũng (Phú Thọ); Đinh Nhật Ý Anh (Thanh Hóa); Nguyễn Hùng Cường (Bình Định); Lê Phạm Minh Toàn, Lê Viết Thịnh, Nguyễn Hà Anh (TP. Hồ Chí Minh) đã đóng góp nhiều cách giải hay. *— Lê Mai (Hà Nội)*

## Bài toán 70 (Mời bạn đọc giải)

*Mời các bạn gửi lời giải Bài toán 70 về Tòa soạn Tạp chí TH&TT trước ngày 31/3/2023.*

**Bài toán 70.** Cho các số thực dương $a, b, c$ thỏa mãn $ab + bc + ca = 2022$. Chứng minh rằng:

$$\frac{\sqrt{a^2 + 2022} + \sqrt{b^2 + 2022} + \sqrt{c^2 + 2022} }{\sqrt{ab} + \sqrt{bc} + \sqrt{ca} } \ge 2.$$

*— Mai Văn Năm (GV THCS Khánh Hồng, Yên Khánh, Ninh Bình)*
