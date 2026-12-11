---
layout: thtt_article
title: "Dùng ẩn phụ để rút gọn biểu thức và giải phương trình có chứa căn thức"
slug: "01-dung-an-phu-rut-gon-bieu-thuc-va-giai-phuong-trinh-can-thuc"
section: "Dành cho Trung học cơ sở"
author: "Bùi Văn Có (GV trường THCS Lý Vĩnh, Lý Sơn, Quảng Ngãi)"
issue: 364
month: "10"
year: 2007
magazine_pages: "1–2, 9"
pages: "1–2, 9"
lang: vi
permalink: /thtt/364/01-dung-an-phu-rut-gon-bieu-thuc-va-giai-phuong-trinh-can-thuc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/364/photos/banner-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho Trung học cơ sở">
</figure>

Đối với bài toán rút gọn biểu thức và giải phương trình có chứa dấu căn, ta thường dùng các hằng đẳng thức đáng nhớ để phân tích thành nhân tử. Bài viết này giới thiệu phương pháp dùng "ẩn phụ" để rút gọn biểu thức hoặc giải phương trình có chứa dấu căn.

### Bài toán 1

*Rút gọn biểu thức*

$$A = \frac{2}{\sqrt[4]{7}} - \sqrt[4]{7} - \frac{\sqrt{7} - \dfrac{1}{\sqrt{7}}}{\sqrt[4]{7} - \sqrt{\dfrac{1}{\sqrt{7}}}} + \frac{6}{\sqrt{7}\left(\sqrt[4]{7} + \sqrt{\dfrac{1}{\sqrt{7}}}\right)} + \frac{7}{\sqrt[4]{343}}.$$

**Lời giải.** Đặt $a = \sqrt[4]{7} \Rightarrow a^4 = 7$ và $a^2 = \sqrt{7}$, ta có:

$$A = \frac{2}{a} - a - \frac{a^2 - \dfrac{1}{a^2}}{a - \dfrac{1}{a}} + \frac{6}{a^2\left(a + \dfrac{1}{a}\right)} + \frac{7}{a^3} = \frac{1 - 2a^2}{a} + \frac{13a^2 + 7}{a^3(a^2 + 1)}$$

$$= \frac{a^4 + a^2 - 2a^6 - 2a^4 + 13a^2 + a^4}{a^3(a^2 + 1)} = \frac{2a^2(7 - a^4)}{a^3(a^2 + 1)} = 0. \quad \square$$

### Bài toán 2

*Rút gọn biểu thức*

$$B = \frac{2}{\sqrt{4 - 3\sqrt[4]{5} + 2\sqrt[4]{25} - \sqrt[4]{125}}}.$$

**Lời giải.** Đặt $b = \sqrt[4]{5} \Rightarrow b^2 = \sqrt[4]{25}$, $b^3 = \sqrt[4]{125}$, $b^4 = 5$, $b^5 = 5b$, $b^6 = 5b^2$. Ta có $B = \dfrac{2}{\sqrt{4 - 3b + 2b^2 - b^3}}$, mà:

$$\frac{1}{b^3 - 2b^2 + 3b - 4} = \frac{1}{(b^3 + 3b) - (2b^2 + 4)} = \frac{(b^3 + 3b) + (2b^2 + 4)}{(b^3 + 3b)^2 - (2b^2 + 4)^2} = \frac{b^3 + 3b + 2b^2 + 4}{-2b^2 - 6}$$

$$= -\frac{(b^3 + 2b^2 + 3b + 4)(b^2 - 3)}{2(b^4 - 9)} = \frac{b^5 + 2b^4 - 2b^2 - 9b - 12}{8} = \frac{-b^2 - 2b - 1}{4} = -\left(\frac{b + 1}{2}\right)^2.$$

Vậy $B = 2\sqrt{\left(\dfrac{2}{b + 1}\right)^2} = \dfrac{4}{b + 1} = \dfrac{4}{\sqrt[4]{5} + 1}$. $\square$

### Bài toán 3

*Chứng minh rằng, nếu $ax^3 = by^3 = cz^3$ và $\dfrac{1}{x} + \dfrac{1}{y} + \dfrac{1}{z} = 1$ ($x, y, z \ne 0$) thì $\sqrt[3]{ax^2 + by^2 + cz^2} = \sqrt[3]{a} + \sqrt[3]{b} + \sqrt[3]{c}$.*

**Lời giải.** Đặt $C = \sqrt[3]{ax^2 + by^2 + cz^2}$ thì

$$C = \sqrt[3]{\frac{ax^3}{x} + \frac{by^3}{y} + \frac{cz^3}{z}} = \sqrt[3]{ax^3\left(\frac{1}{x} + \frac{1}{y} + \frac{1}{z}\right)} = x\sqrt[3]{a}.$$

Tương tự $C = y\sqrt[3]{b}$, $C = z\sqrt[3]{c}$, do đó $\dfrac{C}{x} = \sqrt[3]{a}$, $\dfrac{C}{y} = \sqrt[3]{b}$, $\dfrac{C}{z} = \sqrt[3]{c}$, suy ra

$$C\left(\frac{1}{x} + \frac{1}{y} + \frac{1}{z}\right) = \sqrt[3]{a} + \sqrt[3]{b} + \sqrt[3]{c} \Rightarrow C = \sqrt[3]{a} + \sqrt[3]{b} + \sqrt[3]{c}. \quad \square$$

### Bài toán 4

*Giải phương trình*

$$\sqrt[3]{\frac{1}{2} + x} + \sqrt{\frac{1}{2} - x} = 1.$$

**Lời giải.** Đặt $u = \sqrt[3]{\dfrac{1}{2} + x}$, $v = \sqrt{\dfrac{1}{2} - x}$ ($v \ge 0$), thì $u^3 + v^2 = 1$. Ta có hệ

$$\begin{cases} u + v = 1 \\ u^3 + v^2 = 1 \end{cases} (v \ge 0) \Rightarrow (1 - v)^3 = 1 - v^2 \Leftrightarrow v(v - 1)(v - 3) = 0.$$

Tìm được $v = 0$, $v = 1$, $v = 3$ (đều thỏa mãn $v \ge 0$):
- Với $v = 0$ thì $x = \dfrac{1}{2} - v^2 = \dfrac{1}{2}$.
- Với $v = 1$ thì $x = -\dfrac{1}{2}$.
- Với $v = 3$ thì $x = -\dfrac{17}{2}$.

Vậy tập nghiệm của phương trình là $\left\{-\dfrac{17}{2}; -\dfrac{1}{2}; \dfrac{1}{2}\right\}$. $\square$

### Bài toán 5

*Giải hệ phương trình*

$$\begin{cases} \sqrt{\dfrac{x}{y}} + \sqrt{\dfrac{y}{x}} = \dfrac{5}{2} & (1) \\ x + y - 5 = 0 & (2) \end{cases}$$

**Lời giải.** Đặt $t = \sqrt{\dfrac{x}{y}} > 0$ thì $\sqrt{\dfrac{y}{x}} = \dfrac{1}{t}$. PT (1) trở thành $t + \dfrac{1}{t} = \dfrac{5}{2} \Leftrightarrow 2t^2 - 5t + 2 = 0 \Leftrightarrow t = 2$ hoặc $t = \dfrac{1}{2}$.

- Với $t = 2$: $\sqrt{\dfrac{x}{y}} = 2 \Rightarrow \begin{cases} x = 4y \\ x + y = 5 \end{cases} \Leftrightarrow \begin{cases} x = 4 \\ y = 1. \end{cases}$
- Với $t = \dfrac{1}{2}$: $\sqrt{\dfrac{x}{y}} = \dfrac{1}{2} \Rightarrow \begin{cases} 4x = y \\ x + y = 5 \end{cases} \Leftrightarrow \begin{cases} x = 1 \\ y = 4. \end{cases}$

Vậy hệ có hai nghiệm $(x; y)$ là $(4; 1)$ và $(1; 4)$. $\square$

### Bài tập tự luyện

- **Bài 1.** Rút gọn biểu thức:
  a) $\dfrac{\sqrt[3]{8 - 3\sqrt{5}}\,\sqrt[3]{64 - 12\sqrt{20}}}{\sqrt[3]{57}} \cdot \sqrt{8 + 3\sqrt{5}} \cdot \left(\dfrac{\sqrt[3]{9} - \sqrt{2}}{\sqrt[3]{3} + \sqrt[4]{2}} + \dfrac{\sqrt{2} - 9\sqrt[3]{9}}{\sqrt[4]{2} - \sqrt[3]{81}}\right)$;
  b) $\dfrac{\sqrt{2}}{2}\sqrt{7 + 5\sqrt[4]{5} + 3\sqrt[4]{25} + \sqrt[4]{125}}$.
- **Bài 2.** Giải phương trình:
  a) $\sqrt[4]{x - \sqrt{x^2 - 1}} + \sqrt{x + \sqrt{x^2 - 1}} = 2$;
  b) $\sqrt[3]{(x + 1)^2} + 4\sqrt[3]{(x - 1)^2} = 6\sqrt[3]{x^2 - 1}$.
- **Bài 3.** Giải hệ phương trình: $\begin{cases} x + y - \sqrt{xy} = 3 \\ \sqrt{x + 1} + \sqrt{y + 1} = 4. \end{cases}$
