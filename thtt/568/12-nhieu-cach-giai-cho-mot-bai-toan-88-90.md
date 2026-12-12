---
layout: thtt_article
title: "Nhiều cách giải cho một bài toán (Giải bài toán 88 – Đề bài toán 90)"
slug: "nhieu-cach-giai-cho-mot-bai-toan-88-90"
section: "Nhiều cách giải cho một bài toán"
author: "Trần Văn Hạnh – Lê Mai – Đoàn Như Triệu"
issue: 568
month: 10
year: 2024
magazine_pages: "44–45"
pages: "44–45"
lang: vi
permalink: /thtt/568/nhieu-cach-giai-cho-mot-bai-toan-88-90/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/568/photos/sec-nhieu-cach-giai.webp' | relative_url }}" alt="Chuyên mục Nhiều cách giải cho một bài toán">
</figure>

## Giải bài toán 88

**BÀI TOÁN 88.** *Giải phương trình*
$$x^3 - 2\sqrt{x + 2} - 4 = 0 \quad (1).$$

### Cách 1. Phương pháp hữu tỉ hóa
$$\text{PT } (1) \Leftrightarrow 2\sqrt{x + 2} = x^3 - 4 \Leftrightarrow \begin{cases} x^3 - 4 \ge 0 \\ 4(x + 2) = (x^3 - 4)^2 \end{cases} \Leftrightarrow \begin{cases} x \ge \sqrt[3]{4} \\ x^6 - 8x^3 - 4x + 8 = 0 \quad (2). \end{cases}$$
Phương trình $(2) \Leftrightarrow (x - 2)(x^5 + 2x^4 + 4x^3 - 4) = 0$.

Vì $x^5 + 2x^4 + 4x^3 - 4 = x^5 + 2x^4 + 4(x^3 - 1) > 0$ với mọi $x \ge \sqrt[3]{4}$, nên $x - 2 = 0 \Leftrightarrow x = 2$. Vậy phương trình $(1)$ có nghiệm duy nhất $x = 2$.

### Cách 2. Phương pháp dùng biểu thức liên hợp
Điều kiện: $x + 2 \ge 0 \Leftrightarrow x \ge -2$. Khi đó:
$$\text{PT } (1) \Leftrightarrow x^3 - 8 - 2\left(\sqrt{x + 2} - 2\right) = 0 \Leftrightarrow (x - 2)(x^2 + 2x + 4) - \frac{2(x - 2)}{\sqrt{x + 2} + 2} = 0$$
$$\Leftrightarrow (x - 2)\left(x^2 + 2x + 4 - \frac{2}{\sqrt{x + 2} + 2}\right) = 0.$$
Ta có $x^2 + 2x + 4 - \dfrac{2}{\sqrt{x + 2} + 2} = (x + 1)^2 + 3 - \dfrac{2}{\sqrt{x + 2} + 2} > 0$ (vì $\dfrac{2}{\sqrt{x + 2} + 2} \le 1$). Do đó $x - 2 = 0 \Leftrightarrow x = 2$.

### Cách 3. Phương pháp đặt ẩn phụ
Đặt $t = \sqrt{x + 2}$ ($t \ge 0$) $\Rightarrow x = t^2 - 2$. Phương trình $(1)$ trở thành:
$$(t^2 - 2)^3 - 2t - 4 = 0 \Leftrightarrow t^6 - 6t^4 + 12t^2 - 2t - 12 = 0 \Leftrightarrow (t - 2)(t^5 + 2t^4 - 2t^3 - 4t^2 + 4t + 6) = 0.$$
Ta có $t^5 + 2t^4 - 2t^3 - 4t^2 + 4t + 6 = t(t^4 - 2t^2 + 1) + 2(t^4 - 2t^2 + 1) + 3t + 4 = (t + 2)(t^2 - 1)^2 + 3t + 4 > 0$, $\forall t \ge 0$. Do đó $t = 2 \Rightarrow \sqrt{x + 2} = 2 \Leftrightarrow x = 2$.

### Cách 4. Phương pháp đạo hàm
Từ $(1)$ suy ra $x^3 - 4 = 2\sqrt{x + 2} \ge 0 \Rightarrow x \ge \sqrt[3]{4}$. Xét $f(x) = x^3 - 2\sqrt{x + 2} - 4$ trên $[\sqrt[3]{4}; +\infty)$ có:
$$f'(x) = 3x^2 - \frac{1}{\sqrt{x + 2} } > 0, \quad \forall x \ge \sqrt[3]{4}.$$
Do đó $f(x)$ đồng biến trên $[\sqrt[3]{4}; +\infty)$ và $f(2) = 0$, nên $f(x) = f(2) \Leftrightarrow x = 2$.

— **Trần Văn Hạnh** *(GV Đại học Phạm Văn Đồng, Quảng Ngãi)*

*Nhận xét.* Nhiều bạn đọc tại Hải Phòng, Thái Bình, Nghệ An, Hà Tĩnh, Bình Định và TP. Hồ Chí Minh cũng đóng góp các lời giải tương tự. — **Lê Mai** *(Hà Nội)*

## Đề bài toán 90

*(Mời các bạn gửi lời giải về Tòa soạn Tạp chí TH&TT trước ngày 30/11/2024.)*

**BÀI TOÁN 90.** *Rút gọn biểu thức*
$$A = \sin 3x \cdot \cos^3 x + \cos 3x \cdot \sin^3 x.$$
— **Đoàn Như Triệu** *(Số 11/2A6, Chương Dương, TP. Hải Dương)*
