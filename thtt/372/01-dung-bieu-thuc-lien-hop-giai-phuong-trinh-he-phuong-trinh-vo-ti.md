---
layout: thtt_article
title: "Dùng biểu thức liên hợp vào giải phương trình và hệ phương trình vô tỉ"
slug: "01-dung-bieu-thuc-lien-hop-giai-phuong-trinh-he-phuong-trinh-vo-ti"
section: "Dành cho Trung học cơ sở"
author: "Lê Bá Hoàng (Phòng GD–ĐT Hồng Lĩnh, Hà Tĩnh)"
issue: 372
month: "06"
year: 2008
magazine_pages: "1–2, 30"
pages: "1–2, 30"
lang: vi
permalink: /thtt/372/01-dung-bieu-thuc-lien-hop-giai-phuong-trinh-he-phuong-trinh-vo-ti/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/372/photos/banner-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho Trung học cơ sở">
</figure>

Trong các đề thi học sinh giỏi THCS cũng như đề thi vào lớp 10 THPT, thường có bài về phương trình và hệ phương trình vô tỉ. Việc sử dụng biểu thức liên hợp cho các bài toán này nhiều khi cho ta kết quả nhanh chóng.

Trước hết ta nhắc lại một số công thức sau:

| TT | Biểu thức | Biểu thức liên hợp | Tích |
| :---: | :---: | :---: | :---: |
| 1 | $\sqrt{A} \pm \sqrt{B}$ | $\sqrt{A} \mp \sqrt{B}$ | $A - B$ |
| 2 | $\sqrt[3]{A} + \sqrt[3]{B}$ | $\sqrt[3]{A^2} - \sqrt[3]{AB} + \sqrt[3]{B^2}$ | $A + B$ |
| 3 | $\sqrt[3]{A} - \sqrt[3]{B}$ | $\sqrt[3]{A^2} + \sqrt[3]{AB} + \sqrt[3]{B^2}$ | $A - B$ |

Dưới đây là một số thí dụ minh họa.

### Thí dụ 1

*Giải phương trình* $\sqrt{2x - 3} - \sqrt{x} = 2x - 6$.

**Lời giải.** Điều kiện $x \ge \dfrac{3}{2}$. Khi đó PT đã cho tương đương với

$$\frac{(\sqrt{2x - 3} - \sqrt{x})(\sqrt{2x - 3} + \sqrt{x})}{\sqrt{2x - 3} + \sqrt{x}} = 2(x - 3) \Leftrightarrow \frac{x - 3}{\sqrt{2x - 3} + \sqrt{x}} = 2(x - 3)$$

$$\Leftrightarrow \text{hoặc } x = 3 \text{ (thỏa mãn) hoặc } 2 - \frac{1}{\sqrt{2x - 3} + \sqrt{x}} = 0 \quad (1).$$

Từ ĐK $x \ge \dfrac{3}{2} > 1$ suy ra $2 - \dfrac{1}{\sqrt{2x - 3} + \sqrt{x}} > 0$. Do đó PT (1) vô nghiệm.

Vậy PT đã cho có nghiệm duy nhất $x = 3$. $\square$

### Thí dụ 2

*Giải phương trình* $x^2 + 9x + 20 = 2\sqrt{3x + 10}$.

**Lời giải.** Điều kiện $x \ge -\dfrac{10}{3}$. Khi đó PT đã cho tương đương với

$$(x + 3)(x + 6) = \frac{2(\sqrt{3x + 10} - 1)(\sqrt{3x + 10} + 1)}{\sqrt{3x + 10} + 1} \Leftrightarrow (x + 3)(x + 6) = \frac{6(x + 3)}{\sqrt{3x + 10} + 1}$$

$$\Leftrightarrow \text{hoặc } x = -3 \text{ (thỏa mãn) hoặc } x + 6 - \frac{6}{\sqrt{3x + 10} + 1} = 0 \quad (1).$$

- Với $x > -3$ thì $\dfrac{6}{\sqrt{3x + 10} + 1} < 3$ và $x + 6 > 3$, nên PT (1) vô nghiệm.
- Với $-\dfrac{10}{3} \le x < -3$, tương tự có $\dfrac{6}{\sqrt{3x + 10} + 1} > 3$ và $x + 6 < 3$ nên PT (1) vô nghiệm.

Vậy PT đã cho có nghiệm duy nhất $x = -3$. $\square$

### Thí dụ 3

*Giải phương trình* $\sqrt{x^2 + 12} + 5 = 3x + \sqrt{x^2 + 5} \quad (*)$.

**Lời giải.** Ta có

$$(*) \Leftrightarrow \sqrt{x^2 + 12} - 4 = 3(x - 2) + (\sqrt{x^2 + 5} - 3)$$

$$\Leftrightarrow \frac{(\sqrt{x^2 + 12} - 4)(\sqrt{x^2 + 12} + 4)}{\sqrt{x^2 + 12} + 4} = 3(x - 2) + \frac{(\sqrt{x^2 + 5} - 3)(\sqrt{x^2 + 5} + 3)}{\sqrt{x^2 + 5} + 3}$$

$$\Leftrightarrow \frac{x^2 - 4}{\sqrt{x^2 + 12} + 4} = 3(x - 2) + \frac{x^2 - 4}{\sqrt{x^2 + 5} + 3}$$

$$\Leftrightarrow \text{hoặc } x = 2 \text{ (thỏa mãn) hoặc } \frac{x + 2}{\sqrt{x^2 + 12} + 4} - 3 - \frac{x + 2}{\sqrt{x^2 + 5} + 3} = 0 \quad (1).$$

Do $\sqrt{x^2 + 12} > \sqrt{x^2 + 5}$, từ $(*)$ suy ra $3x > 5$, dẫn đến $x + 2 > 0$, từ đó suy ra

$$\frac{x + 2}{\sqrt{x^2 + 12} + 4} - 3 - \frac{x + 2}{\sqrt{x^2 + 5} + 3} < 0$$

nên PT (1) vô nghiệm. Vậy $x = 2$ là nghiệm duy nhất của phương trình $(*)$. $\square$

### Thí dụ 4

*Giải phương trình* $2x^2 - 11x + 21 = 3\sqrt[3]{4x - 4}$.

**Lời giải.** PT đã cho tương đương với

$$(x - 3)(2x - 5) = \frac{3(\sqrt[3]{4x - 4} - 2)\left(\sqrt[3]{(4x - 4)^2} + 2\sqrt[3]{4x - 4} + 4\right)}{\sqrt[3]{(4x - 4)^2} + 2\sqrt[3]{4x - 4} + 4}$$

$$\Leftrightarrow (x - 3)(2x - 5) = \frac{12(x - 3)}{\sqrt[3]{(4x - 4)^2} + 2\sqrt[3]{4x - 4} + 4}$$

$$\Leftrightarrow \text{hoặc } x = 3 \text{ hoặc } 2x - 5 - \frac{12}{t^2 + 2t + 4} = 0 \quad (1) \quad \text{với } t = \sqrt[3]{4x - 4}.$$

- Với $x > 3$ thì $2x - 5 > 1$ và $\dfrac{12}{t^2 + 2t + 4} < 1$, suy ra PT (1) vô nghiệm.
- Với $x < 3$ thì $2x - 5 < 1$ và $\dfrac{12}{t^2 + 2t + 4} > 1$, suy ra PT (1) vô nghiệm.

Vậy PT đã cho có nghiệm duy nhất $x = 3$. $\square$

### Thí dụ 5

*Giải phương trình* $\sqrt{2x + 4} - 2\sqrt{2 - x} = \dfrac{6x - 4}{\sqrt{x^2 + 4}}$.

**Lời giải.** Điều kiện $-2 \le x \le 2$. Khi đó PT đã cho tương đương với

$$\frac{(\sqrt{2x + 4} - 2\sqrt{2 - x})(\sqrt{2x + 4} + 2\sqrt{2 - x})}{\sqrt{2x + 4} + 2\sqrt{2 - x}} = \frac{2(3x - 2)}{\sqrt{x^2 + 4}}$$

$$\Leftrightarrow \frac{2(3x - 2)}{\sqrt{2x + 4} + 2\sqrt{2 - x}} = \frac{2(3x - 2)}{\sqrt{x^2 + 4}} \Leftrightarrow \text{hoặc } x = \frac{2}{3}, \text{ hoặc } \sqrt{2x + 4} + 2\sqrt{2 - x} = \sqrt{x^2 + 4} \quad (1).$$

Bình phương hai vế của (1) ta được

$$4\sqrt{2(2 + x)(2 - x)} + (2 - x)(x + 4) = 0 \Leftrightarrow \sqrt{2 - x}\left(4\sqrt{2(2 + x)} + (x + 4)\sqrt{2 - x}\right) = 0 \quad (2).$$

Dễ thấy $4\sqrt{2(2 + x)} + (x + 4)\sqrt{2 - x} > 0$ với $-2 \le x \le 2$, do đó từ (2) suy ra $x = 2$ (thỏa mãn).

Vậy PT đã cho có hai nghiệm $x = \dfrac{2}{3}$ hoặc $x = 2$. $\square$

### Thí dụ 6

*Giải hệ phương trình*

$$\begin{cases} \sqrt{x + 1} + \sqrt{y - 2} = 3 & (1) \\ \sqrt{y + 1} + \sqrt{x - 2} = 3 & (2) \end{cases}$$

**Lời giải.** Điều kiện $x \ge 2$ và $y \ge 2$. Từ HPT đã cho ta suy ra

$$\sqrt{x + 1} - \sqrt{x - 2} = \sqrt{y + 1} - \sqrt{y - 2}$$

$$\Leftrightarrow \frac{(\sqrt{x + 1} - \sqrt{x - 2})(\sqrt{x + 1} + \sqrt{x - 2})}{\sqrt{x + 1} + \sqrt{x - 2}} = \frac{(\sqrt{y + 1} - \sqrt{y - 2})(\sqrt{y + 1} + \sqrt{y - 2})}{\sqrt{y + 1} + \sqrt{y - 2}}.$$

Từ đó có $\sqrt{x + 1} + \sqrt{x - 2} = \sqrt{y + 1} + \sqrt{y - 2}$.

- Nếu $x > y \ge 2$ thì $\sqrt{x + 1} + \sqrt{x - 2} > \sqrt{y + 1} + \sqrt{y - 2}$;
- Nếu $2 \le x < y$ thì $\sqrt{x + 1} + \sqrt{x - 2} < \sqrt{y + 1} + \sqrt{y - 2}$.

Do đó $x = y$. Thay vào PT (1) ta được $\sqrt{x + 1} + \sqrt{x - 2} = 3 \Leftrightarrow \sqrt{(x + 1)(x - 2)} = 5 - x \quad (3)$.

Bình phương hai vế của (3), giải ra được $x = 3$ (thỏa mãn).

Vậy hệ đã cho có nghiệm $(x; y) = (3; 3)$. $\square$

### Thí dụ 7

*Giải hệ phương trình*

$$\begin{cases} \dfrac{1}{\sqrt{x}} + \sqrt{2 + \dfrac{1}{y}} = 2 & (1) \\ \dfrac{1}{\sqrt{y}} + \sqrt{2 + \dfrac{1}{x}} = 2 & (2) \end{cases}$$

**Lời giải.** Điều kiện $x > 0, y > 0$. Từ hệ đã cho suy ra

$$\sqrt{2 + \frac{1}{x}} - \frac{1}{\sqrt{x}} = \sqrt{2 + \frac{1}{y}} - \frac{1}{\sqrt{y}}$$

$$\Leftrightarrow \frac{\left(\sqrt{2 + \dfrac{1}{x}} - \dfrac{1}{\sqrt{x}}\right)\left(\sqrt{2 + \dfrac{1}{x}} + \dfrac{1}{\sqrt{x}}\right)}{\sqrt{2 + \dfrac{1}{x}} + \dfrac{1}{\sqrt{x}}} = \frac{\left(\sqrt{2 + \dfrac{1}{y}} - \dfrac{1}{\sqrt{y}}\right)\left(\sqrt{2 + \dfrac{1}{y}} + \dfrac{1}{\sqrt{y}}\right)}{\sqrt{2 + \dfrac{1}{y}} + \dfrac{1}{\sqrt{y}}}.$$

Từ đó có

$$\sqrt{2 + \frac{1}{x}} + \frac{1}{\sqrt{x}} = \sqrt{2 + \frac{1}{y}} + \frac{1}{\sqrt{y}} \quad (3).$$

- Nếu $x > y > 0$ thì $\sqrt{2 + \dfrac{1}{x}} + \dfrac{1}{\sqrt{x}} < \sqrt{2 + \dfrac{1}{y}} + \dfrac{1}{\sqrt{y}}$;
- Nếu $0 < x < y$ thì $\sqrt{2 + \dfrac{1}{x}} + \dfrac{1}{\sqrt{x}} > \sqrt{2 + \dfrac{1}{y}} + \dfrac{1}{\sqrt{y}}$.

Vậy từ (3) suy ra $x = y$. Thay vào PT (1) ta có $\sqrt{2 + \dfrac{1}{x}} = 2 - \dfrac{1}{\sqrt{x}}$. Bình phương hai vế được

$$2 + \frac{1}{x} = 4 + \frac{1}{x} - \frac{4}{\sqrt{x}} \Leftrightarrow x = 4 \text{ (thỏa mãn)}.$$

Vậy hệ đã cho có nghiệm $(x; y) = (4; 4)$. $\square$

### Bài tập tự luyện

Để kết thúc bài viết xin mời các bạn giải các PT và HPT sau:

1. a) $\sqrt{3x^2 - 7x + 3} - \sqrt{x^2 - 2} = \sqrt{3x^2 - 5x - 1} - \sqrt{x^2 - 3x + 4}$;
   b) $\dfrac{1}{\sqrt{x + 3} + \sqrt{x + 2}} + \dfrac{1}{\sqrt{x + 2} + \sqrt{x + 1}} + \dfrac{1}{\sqrt{x + 1} + \sqrt{x}} = 1$.
2. a) $x^3 - 3x^2 - 8x + 40 = 8\sqrt[4]{4x + 4}$;
   b) $\sqrt{x^3 + x^2 - 1} + \sqrt{x^3 + x^2 + 2} = 3$.
3. a) $\dfrac{6x - 3}{\sqrt{x} - \sqrt{1 - x}} = 3 + \sqrt{x - x^2}$;
   b) $\sqrt{2x^2 - 1} + \sqrt{x^2 - 3x - 2} = \sqrt{2x^2 + 2x + 3} + \sqrt{x^2 - x + 2}$.
4. Giải các hệ phương trình sau:
   a) $\begin{cases} \sqrt{x + 10} + \sqrt{y - 2} = 6 \\ \sqrt{y + 10} + \sqrt{x - 2} = 6; \end{cases}$
   b) $\begin{cases} \left(x + \sqrt{2007 + x^2}\right)\left(y + \sqrt{2007 + y^2}\right) = 2007 \\ 2x^2 + y^2 = 3x - 2y + 2. \end{cases}$
