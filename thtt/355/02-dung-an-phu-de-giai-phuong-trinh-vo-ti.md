---
layout: thtt_article
title: "Dùng ẩn phụ để giải phương trình vô tỉ"
slug: "02-dung-an-phu-de-giai-phuong-trinh-vo-ti"
section: "Dành cho Trung học cơ sở"
author: "Vũ Văn Dũng (GV THCS Nam Sơn, Nam Trực, Nam Định)"
issue: 355
month: "01"
year: 2007
magazine_pages: "1–2"
pages: "1–2"
lang: vi
permalink: /thtt/355/02-dung-an-phu-de-giai-phuong-trinh-vo-ti/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/355/photos/banner-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho Trung học cơ sở">
</figure>

*Giải phương trình vô tỉ là dạng toán khó thường gặp trong các kì thi học sinh giỏi cấp THCS và thi tuyển sinh vào lớp 10 THPT. Với dạng toán này đòi hỏi người giải phải có khả năng tư duy cao và khả năng sử dụng linh hoạt các kiến thức đã học. Việc sử dụng ẩn phụ là công cụ hữu hiệu để giải phương trình vô tỉ. Bài viết này xin đưa ra 5 dạng cơ bản sử dụng ẩn phụ để giải phương trình vô tỉ.*

### Dạng 1. Sử dụng ẩn phụ đưa về phương trình bậc hai

**Thí dụ 1.** *Giải phương trình*

$$3x^2 + 21x + 18 + 2\sqrt{x^2 + 7x + 7} = 2 \qquad (1)$$

**Lời giải.** Đặt $\sqrt{x^2 + 7x + 7} = y$, điều kiện (ĐK): $y \ge 0$.

PT (1) có dạng $3y^2 + 2y - 5 = 0$. Từ đó tìm được $y = 1$ (thỏa mãn) và $y = -\dfrac{5}{3}$ (loại).

Suy ra $\sqrt{x^2 + 7x + 7} = 1 \Leftrightarrow x^2 + 7x + 6 = 0$.

PT này có hai nghiệm $x = -1$ và $x = -6$.

Vậy tập nghiệm của PT (1) là $\{-6; -1\}$. $\square$

### Dạng 2. Sử dụng ẩn phụ đưa về phương trình tích

#### a) Sử dụng một ẩn phụ

**Thí dụ 2.** *Giải phương trình*

$$x^2 + \sqrt{x + 1} = 1 \qquad (2)$$

**Lời giải.** Đặt $\sqrt{x + 1} = t$, ĐK: $t \ge 0$.

PT (2) có dạng $(t^2 - 1)^2 + t = 1 \Leftrightarrow t(t - 1)(t^2 + t - 1) = 0$. Từ đó tìm được

$$t = 0; \quad t = 1; \quad t = \frac{-1 + \sqrt{5}}{2} \quad \text{và} \quad t = \frac{-1 - \sqrt{5}}{2}.$$

Vì $t \ge 0$ nên loại giá trị $\dfrac{-1 - \sqrt{5}}{2}$.

- Với $t = 0$ thì $x = -1$.
- Với $t = 1$ thì $\sqrt{x + 1} = 1 \Leftrightarrow x = 0$.
- Với $t = \dfrac{-1 + \sqrt{5}}{2}$ thì $\sqrt{x + 1} = \dfrac{-1 + \sqrt{5}}{2} \Leftrightarrow x + 1 = \dfrac{(-1 + \sqrt{5})^2}{4} \Leftrightarrow x = \dfrac{1 - \sqrt{5}}{2}$.

Vậy tập nghiệm của PT (2) là $\left\{0; -1; \dfrac{1 - \sqrt{5}}{2}\right\}$. $\square$

#### b) Sử dụng hai ẩn phụ

**Thí dụ 3.** *Giải phương trình*

$$2(x^2 + 2) = 5\sqrt{x^3 + 1} \qquad (3)$$

**Lời giải.** Đặt $u = \sqrt{x + 1}$; $v = \sqrt{x^2 - x + 1}$, ĐK: $x \ge -1, u \ge 0, v > 0$.

Khi đó $u^2 = x + 1, v^2 = x^2 - x + 1, u^2v^2 = x^3 + 1, x^2 + 2 = u^2 + v^2$. PT (3) có dạng

$$2(u^2 + v^2) = 5u \cdot v \Leftrightarrow (2u - v)(u - 2v) = 0.$$

Suy ra $u = 2v$ hoặc $v = 2u$.

- Với $u = 2v$ thì $\sqrt{x + 1} = 2\sqrt{x^2 - x + 1} \Leftrightarrow 4x^2 - 5x + 3 = 0$. PT này vô nghiệm.
- Với $v = 2u$ thì $\sqrt{x^2 - x + 1} = 2\sqrt{x + 1} \Leftrightarrow x^2 - 5x - 3 = 0$. PT này có hai nghiệm $x = \dfrac{5 + \sqrt{37}}{2}$ và $x = \dfrac{5 - \sqrt{37}}{2}$ (thỏa mãn ĐK).

Vậy PT (3) có hai nghiệm $x = \dfrac{5 + \sqrt{37}}{2}$; $x = \dfrac{5 - \sqrt{37}}{2}$. $\square$

### Dạng 3. Sử dụng ẩn phụ đưa về phương trình đẳng cấp

**Thí dụ 4.** *Giải phương trình*

$$2x^2 - 3x + 2 = x\sqrt{3x - 2} \qquad (4)$$

**Lời giải.** ĐK: $x \ge \dfrac{2}{3}$.

PT (4) $\Leftrightarrow 2x^2 - (3x - 2) = x\sqrt{3x - 2}$.

Đặt $y = \sqrt{3x - 2}$, ĐK: $y \ge 0$. Ta có

$$2x^2 - y^2 = xy \qquad (5)$$

PT (5) là phương trình đẳng cấp đối với $x$ và $y$. Đặt $y = tx$ thì

$$(5) \Leftrightarrow 2x^2 - t^2x^2 = tx^2 \Leftrightarrow x^2(2 - t^2 - t) = 0 \Leftrightarrow 2 - t^2 - t = 0 \quad \left(\text{do } x \ge \frac{2}{3}\right).$$

Tìm được $t = 1$ và $t = -2$ *(tạp chí gốc in nhầm là $t = 2$, dòng dưới ghi $y = -2x$)*.

- Với $t = 1$ thì $y = x$, do đó $\sqrt{3x - 2} = x \Leftrightarrow 3x - 2 = x^2 \Leftrightarrow x^2 - 3x + 2 = 0$. PT này có hai nghiệm $x = 1$ và $x = 2$ (thỏa mãn ĐK).
- Với $t = -2$ thì $y = -2x$. Do $x \ge \dfrac{2}{3}$ nên $y < 0$ (loại).

Vậy tập nghiệm của PT (4) là $\{1; 2\}$. $\square$

### Dạng 4. Sử dụng ẩn phụ đưa về phương trình của ẩn phụ đó, còn ẩn ban đầu coi là tham số

**Thí dụ 5.** *Giải phương trình*

$$6x^2 - 10x + 5 - (4x - 1)\sqrt{6x^2 - 6x + 5} = 0 \qquad (6)$$

**Lời giải.** Đặt $\sqrt{6x^2 - 6x + 5} = t$, ĐK: $t \ge 0$. PT (6) có dạng $t^2 - (4x - 1)t - 4x = 0$. Coi đây là PT bậc hai ẩn $t$ ($x$ là tham số):

$$\Delta = (4x - 1)^2 + 16x = (4x + 1)^2.$$

Tìm được $t = -1$ (loại vì $t \ge 0$) và $t = 4x$.

Với $t = 4x$ thì $\sqrt{6x^2 - 6x + 5} = 4x \Leftrightarrow \begin{cases} 6x^2 - 6x + 5 = 16x^2 \\ x \ge 0. \end{cases}$

Tìm được $x = \dfrac{-3 + \sqrt{59}}{6}$ *(lưu ý: $10x^2 + 6x - 5 = 0 \Rightarrow x = \dfrac{-3 + \sqrt{59}}{10}$, bản in gốc ghi mẫu số là $6$)*.

Vậy PT (6) có nghiệm $x = \dfrac{-3 + \sqrt{59}}{10}$ *(bản in gốc: $\dfrac{-3 + \sqrt{59}}{6}$)*. $\square$

### Dạng 5. Sử dụng ẩn phụ đưa về hệ phương trình

**Thí dụ 6.** *Giải phương trình*

$$\sqrt[4]{97 - x} + \sqrt[4]{x} = 5 \qquad (7)$$

**Lời giải.** Đặt $\sqrt[4]{97 - x} = a$, $\sqrt[4]{x} = b$, ĐK: $a \ge 0, b \ge 0$.

PT (7) có dạng $a + b = 5$. Lại có $a^4 + b^4 = \left(\sqrt[4]{97 - x}\right)^4 + \left(\sqrt[4]{x}\right)^4 = 97$.

Ta có hệ phương trình

$$\begin{cases} a + b = 5 \\ a^4 + b^4 = 97. \end{cases}$$

Giải hệ tìm được $a = 3, b = 2$ và $a = 2, b = 3$ (thỏa mãn ĐK).

Từ đó suy ra $x = 81$ và $x = 16$. $\square$

**Nhận xét.** *Qua 6 thí dụ trên chắc hẳn các bạn đã thấy sự linh hoạt, đa dạng và hữu hiệu của việc sử dụng ẩn phụ vào giải phương trình vô tỉ. Tuy với mỗi bài toán khác nhau có các hướng giải khác nhau, song nếu khéo léo sử dụng ẩn phụ đưa về các dạng cơ bản trên thì việc giải phương trình vô tỉ sẽ ngắn gọn và đơn giản hơn.*

### Bài tập tự luyện

*Mời các bạn hãy sử dụng ẩn phụ để giải một số phương trình vô tỉ sau đây:*

a) $\sqrt{x} + \sqrt{8 - x} = 4$;

b) $\sqrt{x - \sqrt{x^2 - 1}} + \sqrt{x + \sqrt{x^2 - 1}} = 2$;

c) $x + \sqrt{x + \dfrac{1}{2} + \sqrt{x + \dfrac{1}{4}}} = 2$;

d) $\sqrt{x - \dfrac{1}{x}} + \sqrt{1 - \dfrac{1}{x}} = x$;

e) $(x - 1)(x + 3) + 2(x - 1)\sqrt{\dfrac{x + 3}{x - 1}} = 8$.
