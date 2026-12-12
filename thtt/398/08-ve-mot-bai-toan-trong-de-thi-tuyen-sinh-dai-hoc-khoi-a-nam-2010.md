---
layout: thtt_article
title: "Về một bài toán trong Đề thi tuyển sinh đại học khối A, năm 2010"
slug: "08-ve-mot-bai-toan-trong-de-thi-tuyen-sinh-dai-hoc-khoi-a-nam-2010"
section: "Nhiều cách giải cho một bài toán"
author: "Phạm Bắc Phú (GV THPT A Hải Hậu, Nam Định)"
issue: 398
month: "08"
year: 2010
magazine_pages: "14–15"
pages: "14–15"
lang: vi
permalink: /thtt/398/08-ve-mot-bai-toan-trong-de-thi-tuyen-sinh-dai-hoc-khoi-a-nam-2010/
---

Xét Câu II.2 trong đề thi tuyển sinh Đại học khối A năm 2010:

> *Giải bất phương trình*
> $$\frac{x - \sqrt{x}}{1 - \sqrt{2(x^2 - x + 1)}} \ge 1. \tag{1}$$

Dưới đây là 4 cách giải khác nhau kèm các bài luyện tập tương ứng.

### Cách 1. Biến đổi tương đương

Nhận xét $1 - \sqrt{2(x^2 - x + 1)} = 1 - \sqrt{2\left(x - \dfrac{1}{2}\right)^2 + \dfrac{3}{2}} \le 1 - \sqrt{\dfrac{3}{2}} < 0, \; \forall x \in \mathbb{R}$.

Kết hợp với (1) suy ra $x - \sqrt{x} < 0 \Leftrightarrow 0 < x < 1$ (2). Khi đó

$$(1) \Leftrightarrow x - \sqrt{x} \le 1 - \sqrt{2(x^2 - x + 1)} \Leftrightarrow \sqrt{2(x^2 - x + 1)} \le \sqrt{x} + 1 - x \tag{3}$$

$$\Leftrightarrow 2(x^2 - x + 1) \le (\sqrt{x} + 1 - x)^2 \Leftrightarrow x^2 + 2x\sqrt{x} - x - 2\sqrt{x} + 1 \le 0 \Leftrightarrow (x + \sqrt{x} - 1)^2 \le 0$$

$$\Leftrightarrow x + \sqrt{x} - 1 = 0 \Leftrightarrow \sqrt{x} = \frac{-1 + \sqrt{5}}{2} \Leftrightarrow x = \frac{3 - \sqrt{5}}{2}.$$

**Bài luyện tập:**
- 1.1. $\dfrac{3 - 2\sqrt{x^2 + 3x + 2}}{1 - 2\sqrt{x^2 - x + 1}} > 1$. *(ĐS: $x \in (-\infty; -2] \cup \left(\dfrac{\sqrt{13}-1}{6}; +\infty\right)$).*
- 1.2. $\dfrac{\sqrt{x}(x + \sqrt{1 - x^2})}{x\sqrt{x} + 1 - \sqrt{x^2 - x^3}} \ge 1$. *(ĐS: $x = \dfrac{\sqrt{5}-1}{2}$).*

### Cách 2. Đặt ẩn phụ

Từ BPT (3), chia hai vế cho $\sqrt{x} > 0$: $\sqrt{2\left(x - 1 + \dfrac{1}{x}\right)} \le 1 + \dfrac{1}{\sqrt{x}} - \sqrt{x}$.

Đặt $y = \dfrac{1}{\sqrt{x}} - \sqrt{x}$ *(lưu ý bản in ghi $y = \sqrt{x} - \frac{1}{\sqrt{x}}$ rồi chuyển sang $y+1$, dùng $y = \frac{1}{\sqrt{x}} - \sqrt{x}$ cho $y = 1$ khớp trực tiếp)* thì $x + \dfrac{1}{x} = y^2 + 2$, ta được

$$\sqrt{2(y^2 + 1)} \le y + 1 \Leftrightarrow \begin{cases} y + 1 \ge 0 \\ 2(y^2 + 1) \le y^2 + 2y + 1 \end{cases} \Leftrightarrow \begin{cases} y \ge -1 \\ (y - 1)^2 \le 0 \end{cases} \Leftrightarrow y = 1 \implies x = \frac{3 - \sqrt{5}}{2}.$$

**Bài luyện tập:**
- 2.1. $x^2 + \sqrt[3]{x^4 - x^2} = 2x + 1$. *(ĐS: $x = \dfrac{1 \pm \sqrt{5}}{2}$).*
- 2.2. $x^2 + 2x\sqrt{x - \dfrac{1}{x}} = 3x + 1$. *(ĐS: $x = \dfrac{1 \pm \sqrt{5}}{2}$).*
- 2.3. $\sqrt{1 - 4x^2} + 2\sqrt{x^2 + 1} = 8x$. *(ĐS: $x = \dfrac{1}{2\sqrt{2}}$).*

### Cách 3. Sử dụng bất đẳng thức

Từ BPT (3), áp dụng BĐT Bunyakovsky ta có

$$\left(1\cdot\sqrt{x} + 1\cdot(1 - x)\right)^2 \le (1^2 + 1^2)\left((\sqrt{x})^2 + (1 - x)^2\right) \implies \sqrt{x} + 1 - x \le \sqrt{2(x^2 - x + 1)}.$$

Kết hợp với (3) suy ra dấu bằng phải xảy ra: $\dfrac{\sqrt{x}}{1} = \dfrac{1 - x}{1} \Leftrightarrow x + \sqrt{x} - 1 = 0 \Leftrightarrow x = \dfrac{3 - \sqrt{5}}{2}$.

**Bài luyện tập:**
- 3.1. $x + \sqrt{x - 1} \ge 3 + \sqrt{2(x^2 - 5x + 8)}$. *(ĐS: $x = 5$).*
- 3.2. $x + \dfrac{1}{x} + \sqrt{2 - x^2} + \sqrt{2 - \dfrac{1}{x^2}} = 4$. *(ĐS: $x = 1$).*
- 3.3. $\sqrt{x^2 + 2x} + \sqrt{2x - 1} \ge \sqrt{3x^2 + 4x + 1}$. *(ĐS: $x = \dfrac{\sqrt{5}+1}{2}$).*

### Cách 4. Sử dụng biểu thức liên hợp

Với $x \in (0; 1)$, viết BPT (1) thành $(x + \sqrt{x} - 1) + \left(\sqrt{2(x^2 - x + 1)} - 2\sqrt{x}\right) \le 0$. Nhân liên hợp hai lần sử dụng $x^2 - 3x + 1 = (x + \sqrt{x} - 1)(x - \sqrt{x} - 1)$, đưa được vế trái về

$$(x + \sqrt{x} - 1)^2 \cdot \frac{2(\sqrt{x} + 1 - x)}{\left(\sqrt{2(x^2 - x + 1)} + 2\sqrt{x}\right)\left(\sqrt{2(x^2 - x + 1)} + (2 - 2x)\right)} \le 0.$$

Vì phân thức luôn dương với mọi $x \in (0; 1)$ nên BPT tương đương $(x + \sqrt{x} - 1)^2 \le 0 \Leftrightarrow x = \dfrac{3 - \sqrt{5}}{2}$.

**Bài luyện tập:**
- 4.1. $\sqrt{5x - 1} + \sqrt[3]{9 - x} = 2x^2 + 3x - 1$. *(ĐS: $x = 1$).*
- 4.2. $2\left(\sqrt{1 - 5x} - \sqrt{x} - \sqrt{x - x^2}\right) = x - 1$. *(ĐS: $x = 3 - 2\sqrt{2}$).*
