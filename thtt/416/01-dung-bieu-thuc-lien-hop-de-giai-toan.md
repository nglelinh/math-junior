---
layout: thtt_article
title: "Dùng biểu thức liên hợp để giải toán"
slug: "01-dung-bieu-thuc-lien-hop-de-giai-toan"
section: "Dành cho Trung học cơ sở"
author: "Nguyễn Việt Hùng (Cao học Toán, ĐHKHTN-ĐHQG Hà Nội)"
issue: 416
month: "02"
year: 2012
magazine_pages: "1–2, 11"
pages: "1–2, 11"
lang: vi
permalink: /thtt/416/01-dung-bieu-thuc-lien-hop-de-giai-toan/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/416/photos/header-thcs.webp' | relative_url }}" alt="Dành cho Trung học cơ sở">
</figure>

Trong một số dạng phương trình (PT), bất phương trình (BPT) chứa căn thức nếu biết sử dụng biểu thức liên hợp một cách khéo léo thì ta sẽ có lời giải rất ngắn gọn và ấn tượng. Bài viết này đề cập đến vấn đề đó thông qua một số thí dụ sau.

**Thí dụ 1.** *Giải phương trình*

$$\sqrt{2x^2 - 1} + \sqrt{x^2 - 3x - 2} = \sqrt{2x^2 + 2x + 3} + \sqrt{x^2 - x + 2}.$$

**Lời giải.** ĐK $\begin{cases} x^2 - 3x - 2 \ge 0 \\ 2x^2 - 1 \ge 0. \end{cases}$

PT đã cho tương đương với

$$\sqrt{2x^2 - 1} - \sqrt{2x^2 + 2x + 3} = \sqrt{x^2 - x + 2} - \sqrt{x^2 - 3x - 2}$$

$$\Leftrightarrow (2x + 4)\left(\frac{1}{\sqrt{x^2 - x + 2} + \sqrt{x^2 - 3x - 2}} + \frac{1}{\sqrt{2x^2 - 1} + \sqrt{2x^2 + 2x + 3}}\right) = 0.$$

Vì biểu thức trong ngoặc luôn luôn dương nên $x = -2$ (thỏa mãn ĐK). $\blacksquare$

**Thí dụ 2.** *Giải phương trình*

$$\sqrt{2x^2 + 16x + 18} + \sqrt{x^2 - 1} = 2x + 4.$$

**Lời giải.** ĐK $\begin{cases} 2x^2 + 16x + 18 \ge 0 \\ x^2 - 1 \ge 0. \end{cases}$

PT đã cho tương đương với

$$\sqrt{x^2 - 1} = 2x + 4 - \sqrt{2x^2 + 16x + 18} \tag{1}$$

$$\Leftrightarrow \sqrt{x^2 - 1}\left(\frac{2\sqrt{x^2 - 1}}{2x + 4 + \sqrt{2x^2 + 16x + 18}} - 1\right) = 0$$

$$\Leftrightarrow \left[\begin{aligned} &\sqrt{x^2 - 1} = 0 \\ &2\sqrt{x^2 - 1} = 2x + 4 + \sqrt{2x^2 + 16x + 18} \end{aligned}\right.$$

$$\Leftrightarrow \left[\begin{aligned} &x = \pm 1 \\ &2\sqrt{x^2 - 1} = 2x + 4 + \sqrt{2x^2 + 16x + 18} \quad (2) \end{aligned}\right.$$

Cộng (1) với (2) theo vế ta thu được

$$3\sqrt{x^2 - 1} = 4x + 8 \Leftrightarrow \begin{cases} 4x + 8 \ge 0 \\ 9(x^2 - 1) = (4x + 8)^2 \end{cases}$$

$$\Leftrightarrow \begin{cases} x \ge -2 \\ 7x^2 + 64x + 73 = 0 \end{cases} \Leftrightarrow x = \frac{3\sqrt{57} - 32}{7}$$

(thỏa mãn ĐK). Vậy tập nghiệm của phương trình là $S = \left\{\frac{3\sqrt{57} - 32}{7}; -1; 1\right\}$. $\blacksquare$

**Thí dụ 3.** *Giải phương trình*

$$\sqrt{3x + 1} - \sqrt{6 - x} + 3x^2 - 14x - 8 = 0.$$

**Lời giải.** ĐK $-\frac{1}{3} \le x \le 6$. Nhận thấy $x = 5$ là một nghiệm nên ta viết PT đã cho dưới dạng

$$(\sqrt{3x + 1} - 4) + (1 - \sqrt{6 - x}) + 3x^2 - 14x - 5 = 0$$

$$\Leftrightarrow \frac{3x - 15}{\sqrt{3x + 1} + 4} + \frac{x - 5}{1 + \sqrt{6 - x}} + (x - 5)(3x + 1) = 0$$

$$\Leftrightarrow (x - 5)\left(\frac{3}{\sqrt{3x + 1} + 4} + \frac{1}{1 + \sqrt{6 - x}} + 3x + 1\right) = 0$$

$$\Leftrightarrow x = 5 \text{ (thỏa mãn ĐK)}. \quad \blacksquare$$

**Thí dụ 4.** *Giải phương trình*

$$(\sqrt{3x + 1} - \sqrt{x + 2})(\sqrt{3x^2 + 7x + 2} + 4) = 4x - 2.$$

**Lời giải.** ĐK: $x \ge -\frac{1}{3}$, PT đã cho tương đương với

$$(2x - 1)(\sqrt{3x^2 + 7x + 2} + 4) = (4x - 2)(\sqrt{3x + 1} + \sqrt{x + 2})$$

$$\Leftrightarrow (2x - 1)\left(\sqrt{(3x + 1)(x + 2)} + 4 - 2(\sqrt{3x + 1} + \sqrt{x + 2})\right) = 0$$

$$\Leftrightarrow (2x - 1)(\sqrt{3x + 1} - 2)(\sqrt{x + 2} - 2) = 0$$

$$\Leftrightarrow \left[\begin{aligned} &2x - 1 = 0 \\ &\sqrt{3x + 1} = 2 \\ &\sqrt{x + 2} = 2 \end{aligned}\right. \text{ hay } \left[\begin{aligned} &x = \frac{1}{2} \\ &x = 1 \\ &x = 2 \end{aligned}\right. \text{ (thỏa mãn ĐK)}. \quad \blacksquare$$

**Thí dụ 5.** *Giải phương trình*

$$\frac{1}{\sqrt[4]{2x + 1}} - \frac{1}{\sqrt[4]{x + 2}} = \frac{x - 1}{\sqrt[4]{x}}.$$

**Lời giải.** ĐK $x > 0$. PT trên có thể viết lại thành

$$\frac{\sqrt[4]{x + 2} - \sqrt[4]{2x + 1}}{\sqrt[4]{(2x + 1)(x + 2)}} = \frac{x - 1}{\sqrt[4]{x}}$$

$$\Leftrightarrow \frac{\sqrt{x + 2} - \sqrt{2x + 1}}{(\sqrt[4]{x + 2} + \sqrt[4]{2x + 1})\sqrt[4]{(2x + 1)(x + 2)}} = \frac{x - 1}{\sqrt[4]{x}}$$

$$\Leftrightarrow \frac{1 - x}{(\sqrt[4]{x + 2} + \sqrt[4]{2x + 1})\sqrt[4]{(2x + 1)(x + 2)}} = \frac{(x - 1)(\sqrt{x + 2} + \sqrt{2x + 1})}{\sqrt[4]{x}}$$

$$\Leftrightarrow (x - 1)\left(\frac{\sqrt{x + 2} + \sqrt{2x + 1}}{\sqrt[4]{x}} + \frac{1}{(\sqrt[4]{x + 2} + \sqrt[4]{2x + 1})\sqrt[4]{(2x + 1)(x + 2)}}\right) = 0$$

$$\Leftrightarrow x = 1 \text{ (thỏa mãn ĐK)}. \quad \blacksquare$$

**Thí dụ 6.** *Giải phương trình*

$$\sqrt[3]{2x + 2} - \sqrt[3]{5x - 14} = (3x - 16)\sqrt{x - 2}.$$

**Lời giải.** ĐK $x \ge 2$. PT đã cho tương đương với

$$\frac{16 - 3x}{\sqrt[3]{(2x + 2)^2} + \sqrt[3]{(2x + 2)(5x - 14)} + \sqrt[3]{(5x - 14)^2}} = (3x - 16)\sqrt{x - 2}$$

$$\Leftrightarrow (3x - 16)\left(\sqrt{x - 2} + \frac{1}{\sqrt[3]{(2x + 2)^2} + \sqrt[3]{(2x + 2)(5x - 14)} + \sqrt[3]{(5x - 14)^2}}\right) = 0.$$

Chú ý rằng $a^2 + ab + b^2 \ge 0, \forall a, b \in \mathbb{R}$; đẳng thức xảy ra khi và chỉ khi $a = b = 0$. Do đó biểu thức trong dấu ngoặc ở trên luôn dương. Vậy PT có nghiệm duy nhất $x = \frac{16}{3}$. $\blacksquare$

**Thí dụ 7.** *Giải phương trình*

$$\frac{1}{x^2} + \sqrt{x + 2} = \frac{1}{x} + \sqrt{2x + 1}.$$

**Lời giải.** ĐK $x \ge -\frac{1}{2}$ và $x \ne 0$. PT đã cho tương đương với

$$\frac{1}{x^2} - \frac{1}{x} = \sqrt{2x + 1} - \sqrt{x + 2}$$

$$\Leftrightarrow \frac{1 - x}{x^2} = \frac{x - 1}{\sqrt{2x + 1} + \sqrt{x + 2}}$$

$$\Leftrightarrow (x - 1)\left(\frac{1}{\sqrt{2x + 1} + \sqrt{x + 2}} + \frac{1}{x^2}\right) = 0$$

$$\Leftrightarrow x = 1 \text{ (thỏa mãn ĐK)}. \quad \blacksquare$$

**Thí dụ 8.** *Giải bất phương trình*

$$\sqrt{x - 2} - \sqrt{3x - 5} \le 2x - 3.$$

**Lời giải.** ĐK $x \ge 2$. BPT đã cho tương đương với

$$\frac{3 - 2x}{\sqrt{x - 2} + \sqrt{3x - 5}} \le 2x - 3$$

$$\Leftrightarrow (2x - 3)\left(1 + \frac{1}{\sqrt{x - 2} + \sqrt{3x - 5}}\right) \ge 0 \Leftrightarrow x \ge \frac{3}{2}.$$

Kết hợp với điều kiện ban đầu ta được tập nghiệm của BPT đã cho là $S = [2; +\infty)$. $\blacksquare$

**Thí dụ 9.** *Giải bất phương trình*

$$\frac{2x^2}{(3 - \sqrt{9 + 2x})^2} < x + 21.$$

**Lời giải.** ĐK $x \ge \frac{-9}{2}$ và $x \ne 0$. Chú ý rằng

$$\frac{x}{3 - \sqrt{9 + 2x}} = \frac{3 + \sqrt{9 + 2x}}{-2}.$$

Do vậy BPT trên tương đương với

$$2\left(\frac{3 + \sqrt{9 + 2x}}{-2}\right)^2 < x + 21$$

$$\Leftrightarrow (3 + \sqrt{9 + 2x})^2 < 2(x + 21) \Leftrightarrow \sqrt{9 + 2x} < 4$$

$$\Leftrightarrow 0 \le 9 + 2x < 16 \Leftrightarrow -\frac{9}{2} \le x < \frac{7}{2}.$$

Kết hợp với điều kiện ta được tập nghiệm của bất phương trình là $S = \left[-\frac{9}{2}; 0\right) \cup \left(0; \frac{7}{2}\right)$. $\blacksquare$

**Thí dụ 10.** *Cho các số thực $x, y$ thỏa mãn $(x + \sqrt{x^2 + 2011})(y + \sqrt{y^2 + 2011}) = 2011$. Hãy tính giá trị của $x + y$.*

**Lời giải.** Từ đẳng thức đã cho ta có

$$x + \sqrt{x^2 + 2011} = \sqrt{y^2 + 2011} - y$$

và

$$y + \sqrt{y^2 + 2011} = \sqrt{x^2 + 2011} - x.$$

Cộng hai đẳng thức trên theo vế ta được $x + y = -(x + y)$ hay $x + y = 0$. $\blacksquare$

**Thí dụ 11.** *Không dùng máy tính, hãy so sánh hai số $A = \sqrt{2010} + \sqrt{2012}$ và $B = 2\sqrt{2011}$.*

**Lời giải.** Ta xét hiệu

$$A - B = (\sqrt{2012} - \sqrt{2011}) + (\sqrt{2010} - \sqrt{2011})$$

$$= \frac{1}{\sqrt{2012} + \sqrt{2011}} - \frac{1}{\sqrt{2010} + \sqrt{2011}} < 0.$$

Từ đó suy ra $A < B$. $\blacksquare$

Sau cùng là một số bài tập dành cho các bạn tự luyện.

### Bài tập đề nghị

**Bài 1.** *Giải các phương trình và bất phương trình sau*

1) $2\sqrt{x + 2} = \sqrt{2x + 1} + x\sqrt{x + 2}$.
2) $\sqrt{2x + 5} - \sqrt{3 - x} = x^2 - 5x + 8$.
3) $2 + \sqrt{3 - 8x} = 6x + \sqrt{4x - 1}$.
4) $\sqrt{10x + 1} + \sqrt{3x - 5} = \sqrt{9x + 4} + \sqrt{2x - 2}$.
5) $1 + \sqrt{x^2 + 4x} = \sqrt{x^2 - 3x + 3} + \sqrt{2x^2 + x + 2}$.
6) $\sqrt{x^2 + 15} = 3x - 2 + \sqrt{x^2 + 8}$.
7) $(\sqrt{x + 5} - \sqrt{x + 2})(1 + \sqrt{x^2 + 7x + 10}) = 3$.
8) $\sqrt{3x^2 - 7x + 3} - \sqrt{x^2 - 2} = \sqrt{3x^2 - 5x - 1} - \sqrt{x^2 - 3x + 4}$.
9) $\sqrt{2x^2 + x - 1} + \sqrt{3x^2 + x - 1} = \sqrt{x^2 + 4x - 3} + \sqrt{2x^2 + 4x - 3}$.
10) $\frac{x^2}{(1 + \sqrt{1 + x})^2} > x - 4$.
11) $\sqrt{1 + x} - \sqrt{1 - x} \ge x$.
12) $\frac{1 - \sqrt{1 - 4x^2}}{x} < 3$.

**Bài 2.** *Rút gọn các biểu thức sau*

1) $A = \frac{1}{1 + \sqrt{2}} + \frac{1}{\sqrt{2} + \sqrt{3}} + \dots + \frac{1}{\sqrt{n} + \sqrt{n + 1}}$.
2) $B = \frac{1}{2 + \sqrt{2}} + \frac{1}{3\sqrt{2} + 2\sqrt{3}} + \frac{1}{4\sqrt{3} + 3\sqrt{4}} + \dots + \frac{1}{(n + 1)\sqrt{n} + n\sqrt{n + 1}}$.

**Bài 3.** *Cho $a > b > c > 0$. Chứng minh rằng*

$$\frac{b}{\sqrt{a + b} - \sqrt{a - b}} < \frac{c}{\sqrt{a + c} - \sqrt{a - c}}.$$
