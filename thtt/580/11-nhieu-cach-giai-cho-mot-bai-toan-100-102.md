---
layout: thtt_article
title: "Nhiều cách giải cho một bài toán (Bài toán 100 – Đề bài toán 102)"
slug: "nhieu-cach-giai-cho-mot-bai-toan-100-102"
section: "Nhiều cách giải cho một bài toán"
author: "Trần Văn Hạnh, Như Hoàng & Ngô Văn Thái"
issue: 580
month: 10
year: 2025
magazine_pages: "44–45"
pages: "44–45"
lang: vi
permalink: /thtt/580/nhieu-cach-giai-cho-mot-bai-toan-100-102/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/580/photos/sec-nhieu-cach-giai.webp' | relative_url }}" alt="Chuyên mục Nhiều cách giải cho một bài toán">
</figure>

## Giải Bài toán 100

**Đề bài.** Giải phương trình:

$$\sqrt{x^2 + 2x + 6} = 2x^2 + 4x - 3. \qquad (1)$$

*(Đề thi tuyển sinh lớp 10 THPT chuyên Lê Khiết, năm học 2025–2026)*

Vì $$x^2 + 2x + 6 = (x + 1)^2 + 5 \ge 5 > 0$$ nên tập xác định của phương trình là $$\mathbb{R}$$. Dưới đây là 6 cách giải của tác giả Trần Văn Hạnh (GV Đại học Phạm Văn Đồng, Quảng Ngãi):

### Cách 1. Đặt ẩn phụ một biến
Đặt $$t = \sqrt{x^2 + 2x + 6}$$ ($$t \ge \sqrt{5}$$), suy ra $$x^2 + 2x = t^2 - 6$$. Phương trình $$(1)$$ trở thành:

$$t = 2(t^2 - 6) - 3 \iff 2t^2 - t - 15 = 0 \iff t = 3 \text{ hoặc } t = -\frac{5}{2} \text{ (loại)}.$$

Với $$t = 3$$: $$x^2 + 2x + 6 = 9 \iff x^2 + 2x - 3 = 0 \iff x = 1$$ hoặc $$x = -3$$.

### Cách 2. Đặt ẩn phụ đưa về phương trình căn thức cơ bản
Viết lại $$(1)$$ thành $$\sqrt{(x + 1)^2 + 5} = 2(x + 1)^2 - 5$$. Đặt $$u = (x + 1)^2 \ge 0$$, ta được:

$$\sqrt{u + 5} = 2u - 5. \qquad (3)$$

Bình phương hai vế: $$u + 5 = 4u^2 - 20u + 25 \iff 4u^2 - 21u + 20 = 0 \iff u = 4$$ hoặc $$u = \frac{5}{4}$$. Thử lại vào $$(3)$$ chỉ có $$u = 4$$ thỏa mãn, suy ra $$(x + 1)^2 = 4 \iff x = 1$$ hoặc $$x = -3$$.

### Cách 3. Đưa về phương trình tích
Từ $$(3)$$ viết thành $$\sqrt{u + 5} = 2(u + 5) - 15$$, hay:

$$2\left[(u + 5) - 2\sqrt{u + 5}\cdot\frac{1}{4} + \frac{1}{16}\right] = 15 + \frac{1}{8} \iff \left(\sqrt{u + 5} - \frac{1}{4}\right)^2 = \left(\frac{11}{4}\right)^2$$

$$\iff (\sqrt{u + 5} - 3)\left(\sqrt{u + 5} + \frac{5}{2}\right) = 0 \iff \sqrt{u + 5} = 3 \iff u = 4 \iff x \in \{1; -3\}.$$

### Cách 4. Hữu tỉ hóa
Bình phương hai vế của $$(1)$$:

$$x^2 + 2x + 6 = (2x^2 + 4x - 3)^2 \iff 4x^4 + 16x^3 + 3x^2 - 26x + 3 = 0$$

$$\iff (x - 1)(x + 3)(4x^2 + 8x - 1) = 0 \iff x \in \left\{1;\; -3;\; \frac{-2 \pm \sqrt{5}}{2}\right\}.$$

Thử lại vào $$(1)$$ chỉ có $$x = 1$$ và $$x = -3$$ thỏa mãn.

### Cách 5. Dùng biểu thức liên hợp
Viết lại $$(1)$$ thành $$\sqrt{x^2 + 2x + 6} - 3 = 2x^2 + 4x - 6$$:

$$\frac{x^2 + 2x - 3}{\sqrt{x^2 + 2x + 6} + 3} = 2(x^2 + 2x - 3) \iff (x^2 + 2x - 3)\left(2 - \frac{1}{\sqrt{x^2 + 2x + 6} + 3}\right) = 0.$$

Vì $$\sqrt{x^2 + 2x + 6} + 3 > 1$$ nên $$2 - \frac{1}{\sqrt{x^2 + 2x + 6} + 3} > 0$$. Do đó $$x^2 + 2x - 3 = 0 \iff x = 1$$ hoặc $$x = -3$$.

### Cách 6. Đưa về hệ phương trình
Đặt $$a = x + 1$$ và $$b = \sqrt{a^2 + 5}$$ ($$b \ge \sqrt{5}$$). Ta có hệ:

$$\begin{cases} b + 5 = 2a^2, \\ b^2 - 5 = a^2. \end{cases}$$

Thế $$a^2 = b^2 - 5$$ vào phương trình đầu được $$2b^2 - b - 15 = 0 \iff b = 3$$ (vì $$b \ge \sqrt{5}$$). Suy ra $$a^2 = 4 \iff a = \pm 2 \iff x \in \{1; -3\}$$.

*(Phụ trách mục: Như Hoàng, Hà Nội.)*

## Đề Bài toán 102

**Bài toán 102.** Cho ba số thực dương $$a, b, c$$ và $$\alpha, \beta \in \mathbb{R}$$, $$\alpha, \beta \ge 0$$. Chứng minh rằng:

$$\frac{a^\alpha}{b^\beta + c^\beta} + \frac{b^\alpha}{c^\beta + a^\beta} + \frac{c^\alpha}{a^\beta + b^\beta} \ge \frac{3(a^\alpha + b^\alpha + c^\alpha)}{2(a^\beta + b^\beta + c^\beta)}.$$

*(Ngô Văn Thái, Hưng Yên — Hạn gửi lời giải: trước ngày 30/11/2025.)*
