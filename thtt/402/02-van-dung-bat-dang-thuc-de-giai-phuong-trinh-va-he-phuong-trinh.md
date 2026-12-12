---
layout: thtt_article
title: "Vận dụng bất đẳng thức để giải phương trình và hệ phương trình"
slug: "02-van-dung-bat-dang-thuc-de-giai-phuong-trinh-va-he-phuong-trinh"
section: "Dành cho Trung học cơ sở"
author: "Lê Xuân Dương (GV THCS Lý Thường Kiệt, Yên Mỹ, Hưng Yên)"
issue: 402
month: "12"
year: 2010
magazine_pages: "1–3"
pages: "1–3"
lang: vi
permalink: /thtt/402/02-van-dung-bat-dang-thuc-de-giai-phuong-trinh-va-he-phuong-trinh/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/402/photos/header-thcs.webp' | relative_url }}" alt="Dành cho Trung học cơ sở">
</figure>

Bất đẳng thức (BĐT) là công cụ hữu hiệu để giải nhiều dạng toán, đặc biệt là giải phương trình (PT) và hệ phương trình (HPT). Bài viết giới thiệu sáu dạng toán tiêu biểu.

### DẠNG 1. Sử dụng BĐT để tạo ra tính đối nghịch của hai vế trong phương trình

**Phương pháp.** Đánh giá hai vế (VT và VP) của PT sao cho $\begin{cases} \text{VP} \ge A \\ \text{VT} \le A \end{cases}$ (hoặc một vế bằng hằng số $A$). Khi đó $\text{VP} = \text{VT} \Leftrightarrow \text{VP} = \text{VT} = A$.

**Thí dụ 1.** *Giải phương trình $\sqrt{x - 4} + \sqrt{6 - x} = x^2 - 10x + 27$.*

**Lời giải.** ĐK $4 \le x \le 6$. Ta có $\text{VT}^2 = 2 + 2\sqrt{(x - 4)(6 - x)} \le 2 + (x - 4) + (6 - x) = 4 \Rightarrow \text{VT} \le 2$ (1), dấu bằng khi $x = 5$. Mặt khác $\text{VP} = (x - 5)^2 + 2 \ge 2$ (2), dấu bằng khi $x = 5$. Vậy PT có nghiệm duy nhất $x = 5$. $\square$

**Thí dụ 2.** *Giải phương trình $4 + 4x - x^2 = |x - 1| + |x - 2| + |2x - 3| + |4x - 14|$.*

**Lời giải.** Ta có

$$\text{VP} = |x - 1| + |x - 2| + |2x - 3| + |14 - 4x| \ge |x - 1 + x - 2 + 2x - 3 + 14 - 4x| = 8, \quad (3)$$

dấu bằng xảy ra khi và chỉ khi $x = 2$. Mặt khác $\text{VT} = 8 - (x - 2)^2 \le 8$ (4), dấu bằng khi $x = 2$. Vậy PT có nghiệm duy nhất $x = 2$. $\square$

**Thí dụ 3.** *Giải phương trình $\sqrt[4]{1 - x^2} + \sqrt[4]{1 - x} + \sqrt[4]{1 + x} = 3$.*

**Lời giải.** ĐK $-1 \le x \le 1$. Áp dụng BĐT Cauchy:

$$\sqrt[4]{1 - x^2} \le \frac{\sqrt{1 - x} + \sqrt{1 + x}}{2}; \quad \sqrt[4]{1 - x} \le \frac{\sqrt{1 - x} + 1}{2}; \quad \sqrt[4]{1 + x} \le \frac{\sqrt{1 + x} + 1}{2}.$$

Cộng vế theo vế thu được $\text{VT} \le 1 + \sqrt{1 - x} + \sqrt{1 + x}$. Lại có $\sqrt{1 - x} \le \dfrac{(1 - x) + 1}{2} = \dfrac{2 - x}{2}$ và $\sqrt{1 + x} \le \dfrac{2 + x}{2}$, suy ra $\text{VT} \le 1 + \dfrac{2 - x}{2} + \dfrac{2 + x}{2} = 3$. Dấu bằng xảy ra khi và chỉ khi $x = 0$ *(bản in gốc ghi nhầm $x = 3$)*. Vậy nghiệm duy nhất của PT là $x = 0$. $\square$

---

### DẠNG 2. Sử dụng BĐT Cauchy để đưa về một bất phương trình có nghiệm duy nhất

**Thí dụ 4.** *Giải phương trình $2x^2 - 11x + 21 = 3\sqrt[3]{4x - 4}$ (10).*

**Lời giải.** Vì $2x^2 - 11x + 21 = \left(\sqrt{2}x - \dfrac{11}{2\sqrt{2}}\right)^2 + \dfrac{47}{8} > 0$ nên $4x - 4 > 0 \Leftrightarrow x > 1$. Theo BĐT Cauchy cho ba số dương:

$$3\sqrt[3]{4x - 4} = 3\sqrt[3]{2\cdot 2\cdot (x - 1)} \le 2 + 2 + (x - 1) = x + 3. \quad (11)$$

Từ (10) và (11) suy ra $2x^2 - 11x + 21 \le x + 3 \Leftrightarrow 2(x - 3)^2 \le 0 \Leftrightarrow x = 3$. Thử lại thỏa mãn. Vậy $x = 3$ là nghiệm duy nhất. $\square$

---

### DẠNG 3. Sử dụng điều kiện phương trình bậc hai có nghiệm để giải hệ phương trình

**Thí dụ 5 (HPT hai ẩn).** *Giải hệ phương trình $\begin{cases} x^2 - 2x + 2 + y^3 = 0 \quad (12) \\ x^2 y^3 - 2x + y = 0 \quad (13). \end{cases}$*

**Lời giải.** Nếu $y = 0$ thì từ (13) suy ra $x = 0$, thay vào (12) vô lí. Với $y \ne 0$, coi (12) là PT bậc hai ẩn $x$ có $\Delta' = -1 - y^3 \ge 0 \Leftrightarrow y \le -1$ (14). Coi (13) là PT bậc hai ẩn $x$ có $\Delta' = 1 - y^4 \ge 0 \Leftrightarrow -1 \le y \le 1$. Kết hợp với (14) suy ra $y = -1$, thay vào (12) được $x = 1$ (thỏa mãn (13)). Vậy hệ có nghiệm duy nhất $(x; y) = (1; -1)$. $\square$

**Thí dụ 6 (HPT ba ẩn).** *Giải hệ phương trình $\begin{cases} x + y + z = 2 \\ 4x + 4y - 2xy + z^2 = 4. \end{cases}$*

**Lời giải.** Coi $z$ là tham số, ta có $\begin{cases} x + y = 2 - z \\ xy = \dfrac{4 - 4z + z^2}{2} = \dfrac{(z - 2)^2}{2}. \end{cases}$ Khi đó $x, y$ là nghiệm của PT $X^2 - (2 - z)X + \dfrac{(z - 2)^2}{2} = 0$, có $\Delta = -(z - 2)^2 \ge 0 \Leftrightarrow z = 2$. Suy ra $x + y = 0$ và $xy = 0 \Rightarrow x = y = 0$. Hệ có nghiệm duy nhất $(0; 0; 2)$. $\square$

---

### DẠNG 4. Sử dụng BĐT để tạo ra sự sắp thứ tự vòng quanh

**Thí dụ 7.** *Giải hệ phương trình $\begin{cases} \dfrac{2x^2}{x^2 + 1} = y \\ \dfrac{3y^3}{y^4 + y^2 + 1} = z \\ \dfrac{4z^4}{z^6 + z^4 + z^2 + 1} = x. \end{cases}$*

**Lời giải.** Do $y = \dfrac{2x^2}{x^2 + 1} \ge 0$:
1) Nếu $y = 0 \Rightarrow x = z = 0$, ta được nghiệm $(0; 0; 0)$.
2) Nếu $y > 0 \Rightarrow x, z > 0$. Vì $x^2 + 1 \ge 2x \Rightarrow y \le x$. Theo BĐT Cauchy: $y^4 + y^2 + 1 \ge 3y^2 \Rightarrow z \le y$. Tương tự từ PT thứ ba có $z^6 + z^4 + z^2 + 1 \ge 4z^3 \Rightarrow x \le z$. Do đó $x \le z \le y \le x \Rightarrow x = y = z$. Thay vào PT đầu được $x = y = z = 1$.

Vậy hệ có hai nghiệm $(1; 1; 1)$ và $(0; 0; 0)$. $\square$

---

### DẠNG 5. Sử dụng BĐT Bunyakovsky

**Thí dụ 8.** *Giải hệ phương trình $\begin{cases} \sqrt{x + 1} + \sqrt{y + 1} + \sqrt{z + 1} = 6 \\ x + y + z = 9. \end{cases}$*

**Lời giải.** ĐK $x, y, z \ge -1$. Áp dụng BĐT Bunyakovsky:

$$\big(1\cdot\sqrt{x + 1} + 1\cdot\sqrt{y + 1} + 1\cdot\sqrt{z + 1}\big)^2 \le (1 + 1 + 1)(x + 1 + y + 1 + z + 1) = 36 \Rightarrow \text{VT} \le 6.$$

Dấu bằng xảy ra khi và chỉ khi $x = y = z = 3$. Vậy hệ có nghiệm duy nhất $(3; 3; 3)$. $\square$

---

### DẠNG 6. Dự đoán nghiệm và chứng minh đó là nghiệm duy nhất

**Thí dụ 9.** *Giải phương trình $\sqrt{\dfrac{6}{2 - x}} + \sqrt{\dfrac{10}{3 - x}} = 4$.*

**Lời giải.** ĐK $x < 2$. Nhận thấy $x = \dfrac{1}{2}$ là một nghiệm.
- Nếu $\dfrac{1}{2} < x < 2$ thì $\sqrt{\dfrac{6}{2 - x}} > 2$ và $\sqrt{\dfrac{10}{3 - x}} > 2 \Rightarrow \text{VT} > 4$.
- Nếu $x < \dfrac{1}{2}$ thì $\sqrt{\dfrac{6}{2 - x}} < 2$ và $\sqrt{\dfrac{10}{3 - x}} < 2 \Rightarrow \text{VT} < 4$.

Vậy $x = \dfrac{1}{2}$ là nghiệm duy nhất. $\square$

### Bài tập áp dụng

Giải các phương trình và hệ phương trình sau:
1. $\sqrt{x - 2} + \sqrt{10 - x} = x^2 - 12x + 40$ *(ĐS. $x = 6$)*.
2. $x^2 + 2x + 4 = 3\sqrt{x^3 + 4x}$ *(ĐS. $x = 2$)*.
3. $\sqrt{4x - 1} + \sqrt{8x^3 - 1} = 1$ *(ĐS. $x = 0{,}5$)*.
4. $\begin{cases} (x - 1)\sqrt{y} + (y - 1)\sqrt{x} = \sqrt{2xy} \\ x\sqrt{y - 1} + y\sqrt{x - 1} = xy \end{cases}$ *(ĐS. $(x; y) = (2; 2)$)*.
5. $\begin{cases} x^2 y^2 - 2x + y^2 = 0 \\ 2x^2 - 4x + 3 + y^3 = 0 \end{cases}$ *(ĐS. $(x; y) = (1; -1)$)*.
6. $\begin{cases} \dfrac{2x^2}{x^2 + 1} = y \\ \dfrac{2y^2}{y^2 + 1} = z \\ \dfrac{2z^2}{z^2 + 1} = x \end{cases}$ *(ĐS. $(x; y; z) \in \{(1; 1; 1); (0; 0; 0)\}$)*.
7. $\begin{cases} \sqrt{4x + 1} + \sqrt{4y + 1} + \sqrt{4z + 1} = 9 \\ x + y + z = 6 \end{cases}$ *(ĐS. $(x; y; z) = (2; 2; 2)$)*.
