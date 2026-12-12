---
layout: thtt_article
title: "Nhiều cách giải cho một bài toán (Bài toán 81 & Bài toán 83)"
slug: "11-nhieu-cach-giai-cho-mot-bai-toan-81"
section: "Nhiều cách giải cho một bài toán"
author: "Trần Đức Phương – Lê Mai – Mai Văn Năm"
issue: 561
month: 3
year: 2024
magazine_pages: "44–45"
pages: "44–45"
lang: vi
permalink: /thtt/561/11-nhieu-cach-giai-cho-mot-bai-toan-81/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/561/photos/sec-nhieu-cach-giai.webp' | relative_url }}" alt="Chuyên mục Nhiều cách giải cho một bài toán">
</figure>

## Giải Bài toán 81

*Tìm giá trị lớn nhất, giá trị nhỏ nhất của hàm số $y = x^2\sqrt{2 - \lvert x \rvert}$.*

**Cách 1 (Sử dụng bất đẳng thức).** Ta có $y = x^2\sqrt{2 - \lvert x \rvert} \ge 0$, dấu bằng xảy ra khi $x = 0$ hoặc $x = \pm 2$, vậy $\min_{[-2; 2]} y = 0$.

Mặt khác, theo bất đẳng thức Cauchy cho $5$ số không âm:
$$y = \sqrt{x^4(2 - \lvert x \rvert)} = \frac{1}{2}\sqrt{\lvert x \rvert \cdot \lvert x \rvert \cdot \lvert x \rvert \cdot \lvert x \rvert \cdot (8 - 4\lvert x \rvert)} \le \frac{1}{2}\sqrt{\left[\frac{4\lvert x \rvert + (8 - 4\lvert x \rvert)}{5}\right]^5} = \frac{64\sqrt{10} }{125}.$$
Dấu bằng xảy ra $\Leftrightarrow \lvert x \rvert = 8 - 4\lvert x \rvert \Leftrightarrow x = \pm\dfrac{8}{5}$. Vậy $\max_{[-2; 2]} y = \dfrac{64\sqrt{10} }{125}$.

**Cách 2 (Sử dụng tính chất hàm số chẵn).** TXĐ: $D = [-2; 2]$. Do hàm số chẵn nên chỉ cần xét trên $[0; 2]$, khi đó $y = x^2\sqrt{2 - x} \Rightarrow y' = \dfrac{8x - 5x^2}{2\sqrt{2 - x} }$ trên $(0; 2)$. Giải $y' = 0 \Leftrightarrow x = \dfrac{8}{5}$. So sánh $y(0) = y(2) = 0$ và $y\left(\dfrac{8}{5}\right) = \dfrac{64\sqrt{10} }{125}$ thu được kết quả.

**Cách 3 (Dùng đạo hàm $(\lvert u \rvert)' = \dfrac{u'u}{\lvert u \rvert}$).** Ta có $y' = \dfrac{8x - 5x\lvert x \rvert}{2\sqrt{2 - \lvert x \rvert} }$ xác định trên $(-2; 2) \setminus \{0\}$; $y' = 0 \Leftrightarrow x = \pm\dfrac{8}{5}$. Tính các giá trị tại $x \in \left\{-2, 0, 2, \pm\dfrac{8}{5}\right\}$ suy ra kết quả.

**Cách 4 (Phá dấu giá trị tuyệt đối từng nhánh).** Viết hàm số theo hai nhánh $x \in [0; 2]$ và $x \in [-2; 0)$, tính đạo hàm trên từng khoảng suy ra $y' = 0 \Leftrightarrow x = \pm\dfrac{8}{5}$, từ đó kết luận.

**Cách 5 (Đặt $t = \lvert x \rvert \in [0; 2]$).** Xét $f(t) = t^2\sqrt{2 - t} \Rightarrow f'(t) = \dfrac{8t - 5t^2}{2\sqrt{2 - t} } = 0 \Leftrightarrow t = \dfrac{8}{5}$. So sánh tại $t \in \left\{0, \dfrac{8}{5}, 2\right\}$ thu được $\max = \dfrac{64\sqrt{10} }{125}, \min = 0$.

**Cách 6 (Đặt $t = \sqrt{2 - \lvert x \rvert} \in [0; \sqrt{2}]$).** Khi đó $x^2 = (2 - t^2)^2$, xét $f(t) = (2 - t^2)^2 t = t^5 - 4t^3 + 4t \Rightarrow f'(t) = 5t^4 - 12t^2 + 4 = 0 \Leftrightarrow t = \dfrac{\sqrt{10} }{5}$ trên $(0; \sqrt{2})$, suy ra $f\left(\dfrac{\sqrt{10} }{5}\right) = \dfrac{64\sqrt{10} }{125}$.

**Cách 7 (Lượng giác hóa).** Đặt $\lvert x \rvert = 2\cos t$ với $t \in \left[0; \dfrac{\pi}{2}\right]$. Khi đó $f(t) = 8\cos^2 t \sin\dfrac{t}{2} \Rightarrow f'(t) = 4\cos t \cos\dfrac{t}{2}(5\cos t - 4) = 0 \Leftrightarrow t = \arccos\dfrac{4}{5}$, suy ra $\max = \dfrac{64\sqrt{10} }{125}, \min = 0$.

**Cách 8 (Bình phương hai vế).** Ta có $y^2 = x^4(2 - \lvert x \rvert)$. Đặt $t = \lvert x \rvert \in [0; 2]$, xét $f(t) = -t^5 + 2t^4 \Rightarrow f'(t) = -5t^4 + 8t^3 = 0 \Leftrightarrow t = \dfrac{8}{5}$, từ đó $f\left(\dfrac{8}{5}\right) = \dfrac{8192}{3125} \Rightarrow \max y = \sqrt{\dfrac{8192}{3125} } = \dfrac{64\sqrt{10} }{125}$.

— *Trần Đức Phương (GV THPT Giao Thủy, Nam Định)*

*Nhận xét:* Hai bạn Nguyễn Hùng Cường (Bình Định) và Huỳnh Bá Anh Tuấn (Đà Nẵng) cũng đóng góp một số cách giải tương tự. — *Lê Mai (Hà Nội)*

## Đề Bài toán 83

*Cho các số dương $a, b, c$. Chứng minh rằng:*
$$\frac{a^3}{bc} + \frac{b^3}{ca} + \frac{c^3}{ab} \ge a + b + c.$$

— *Mai Văn Năm (GV THCS Khánh Hồng, Yên Khánh, Ninh Bình)*
