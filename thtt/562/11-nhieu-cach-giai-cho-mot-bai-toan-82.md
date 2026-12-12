---
layout: thtt_article
title: "Nhiều cách giải cho một bài toán — Giải bài toán 82 & Đề bài toán 84"
slug: "11-nhieu-cach-giai-cho-mot-bai-toan-82"
section: "Nhiều cách giải cho một bài toán"
author: "Trần Văn Hạnh, Lê Mai & Bùi Anh Trang"
issue: 562
month: 4
year: 2024
magazine_pages: "45"
pages: "45"
lang: vi
permalink: /thtt/562/11-nhieu-cach-giai-cho-mot-bai-toan-82/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/562/photos/sec-nhieu-cach-giai.webp' | relative_url }}" alt="Chuyên mục Nhiều cách giải cho một bài toán">
</figure>

## Giải bài toán 82

*(Đề thi tuyển sinh lớp 10 THPT năm 2023–2024 Quảng Ngãi)*

**Đề bài.** Giải phương trình:
$$\frac{1}{3x^2} + \frac{1}{x^2 - 12x + 2024} = \frac{1}{x^2 - 3x + 506}. \quad (1)$$

**Lời giải.** Do $x^2 - 12x + 2024 = (x-6)^2 + 1988 > 0$ và $x^2 - 3x + 506 = \left(x - \dfrac{3}{2}\right)^2 + \dfrac{2015}{4} > 0$, nên điều kiện xác định của phương trình là $x \ne 0$.

### Cách 1. Phương pháp đặt ẩn phụ một biến

$$(1) \Leftrightarrow \frac{4x^2 - 12x + 2024}{3x^2(x^2 - 12x + 2024)} = \frac{4}{4x^2 - 12x + 2024} \Leftrightarrow (4x^2 - 12x + 2024)^2 = 12x^2(x^2 - 12x + 2024).$$

Chia hai vế cho $x^4$ ta được:
$$\left(4 - \frac{12x - 2024}{x^2}\right)^2 = 12\left(1 - \frac{12x - 2024}{x^2}\right).$$

Đặt $t = \dfrac{12x - 2024}{x^2}$. Phương trình trở thành:
$$(4 - t)^2 = 12(1 - t) \Leftrightarrow t^2 + 4t + 4 = 0 \Leftrightarrow t = -2.$$

Khi đó $\dfrac{12x - 2024}{x^2} = -2 \Leftrightarrow x^2 + 6x - 1012 = 0 \Leftrightarrow x = -3 \pm \sqrt{1021}$ (thỏa mãn ĐK).

### Cách 2. Phương pháp đặt ẩn phụ hai biến

Đặt $a = 3x^2 > 0$, $b = x^2 - 12x + 2024 > 0 \Rightarrow a + b = 4x^2 - 12x + 2024$. Phương trình $(1)$ trở thành:
$$\frac{1}{a} + \frac{1}{b} = \frac{4}{a+b} \Leftrightarrow \frac{a+b}{ab} = \frac{4}{a+b} \Leftrightarrow (a+b)^2 = 4ab \Leftrightarrow (a-b)^2 = 0 \Leftrightarrow a = b.$$

Do đó $3x^2 = x^2 - 12x + 2024 \Leftrightarrow x^2 + 6x - 1012 = 0 \Leftrightarrow x = -3 \pm \sqrt{1021}$ (thỏa mãn ĐK).

### Cách 3. Phương pháp dùng bất đẳng thức

Đặt $a = 3x^2 > 0$, $b = x^2 - 12x + 2024 > 0$, phương trình $(1)$ trở thành $\dfrac{1}{a} + \dfrac{1}{b} = \dfrac{4}{a+b}$ (2).

Áp dụng bất đẳng thức Cauchy: $a + b \ge 2\sqrt{ab}$ và $\dfrac{1}{a} + \dfrac{1}{b} \ge \dfrac{2}{\sqrt{ab}}$, nhân vế theo vế được $(a+b)\left(\dfrac{1}{a}+\dfrac{1}{b}\right) \ge 4 \Rightarrow \dfrac{1}{a}+\dfrac{1}{b} \ge \dfrac{4}{a+b}$.

Theo $(2)$, dấu bằng xảy ra khi và chỉ khi $a = b \Leftrightarrow 3x^2 = x^2 - 12x + 2024 \Leftrightarrow x = -3 \pm \sqrt{1021}$ (thỏa mãn ĐK).

### Cách 4. Phương pháp biến đổi tương đương

$$(1) \Leftrightarrow (4x^2 - 12x + 2024)^2 = 12x^2(x^2 - 12x + 2024)$$
$$\Leftrightarrow 4x^4 + 48x^3 + 144x^2 - 4\cdot 2024 x^2 - 24\cdot 2024 x + 2024^2 = 0$$
$$\Leftrightarrow (2x^2 + 12x - 2024)^2 = 0 \Leftrightarrow x^2 + 6x - 1012 = 0 \Leftrightarrow x = -3 \pm \sqrt{1021} \text{ (thỏa mãn ĐK).}$$

*TRẦN VĂN HẠNH (GV Trường Đại học Phạm Văn Đồng, Quảng Ngãi)*

*Nhận xét:* Bạn **Hà Phương Anh** (10CT, THPT chuyên Hùng Vương, Phú Thọ) đóng góp 3 cách giải (1 cách tương tự cách 2, 2 cách dùng bất đẳng thức Schwarz và Bunyakovsky). Xin hoan nghênh bạn. — *LÊ MAI (Hà Nội)*

## Đề bài toán 84

*Mời các bạn gửi lời giải bài toán 84 dưới đây về Tòa soạn Tạp chí TH&TT trước ngày 31/5/2024.*

**BÀI TOÁN 84.** Cho $\log_8 x + \log_4 y^2 = 5$ và $\log_8 y + \log_4 x^2 = 7$. Xác định giá trị của $x, y$.

*BÙI ANH TRANG (GV THCS Trần Văn Quang, Q. Tân Bình, TP. Hồ Chí Minh)*
