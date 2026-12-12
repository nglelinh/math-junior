---
layout: thtt_article
title: "Phương pháp đưa về phương trình, bất phương trình thuần nhất"
slug: "05-phuong-phap-dua-ve-phuong-trinh-bat-phuong-trinh-thuan-nhat"
section: "Chuẩn bị thi vào đại học"
author: "Đào Văn Chánh (GV THPT Trần Quốc Tuấn, Phú Yên)"
issue: 452
month: "02"
year: 2015
magazine_pages: "7–8, 27"
pages: "7–8, 27"
lang: vi
permalink: /thtt/452/05-phuong-phap-dua-ve-phuong-trinh-bat-phuong-trinh-thuan-nhat/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/452/photos/header-daihoc.webp' | relative_url }}" alt="Chuẩn bị cho kì thi tốt nghiệp THPT và thi vào Đại học">
</figure>

Phương trình thuần nhất bậc hai đối với các ẩn $x, y$ là phương trình (PT) có dạng $ax^2 + bxy + cy^2 = 0$, trong đó $a, b, c \in \mathbb{R}$ là các hằng số.

*Cách giải:* Ta xét trường hợp $y = 0$ có phải là nghiệm hay không. Nếu $y \ne 0$, chia cả hai vế PT cho $y^2$ ta có PT (có bậc tối đa là $2$) đối với $t = \dfrac{x}{y}: at^2 + bt + c = 0$. Giải PT này, ta tính được thương số $\dfrac{x}{y}$. Cũng có thể làm tương tự với $x$.

Phương trình thuần nhất bậc ba đối với các ẩn $x, y$ là PT có dạng $ax^3 + bx^2y + cxy^2 + dy^3 = 0$, trong đó $a, b, c, d \in \mathbb{R}$ là các hằng số.

*Cách giải:* Ta xét trường hợp $y = 0$ có phải là nghiệm hay không. Nếu $y \ne 0$, chia cả hai vế PT cho $y^3$ ta có PT (có bậc tối đa là $3$) đối với $t = \dfrac{x}{y}: at^3 + bt^2 + ct + d = 0$. Bất phương trình (BPT) có định nghĩa và cách giải tương tự.

**Thí dụ 1 (Khối A–2011).** *Giải hệ phương trình:*

$$\begin{cases} 5x^2y - 4xy^2 + 3y^3 - 2(x + y) = 0 \quad (1) \\ xy(x^2 + y^2) + 2 = (x + y)^2 \quad (2). \end{cases}$$

*Lời giải.* Từ PT (2), đưa về $(xy - 1)(x^2 + y^2 - 2) = 0$ dễ dàng suy ra $xy = 1$ hoặc $x^2 + y^2 = 2$. Nếu $xy = 1 \Leftrightarrow y = \dfrac{1}{x}$, thay vào (1), ta dễ thấy $x^4 - 2x^2 + 1 = 0 \Leftrightarrow x = \pm 1$.

Với $x^2 + y^2 = 2$, thay số $2$ trong PT (1) bởi $x^2 + y^2$, ta được **phương trình thuần nhất bậc 3**:

$$(1) \Leftrightarrow 5x^2y - 4xy^2 + 3y^3 - (x^2 + y^2)(x + y) = 0 \Leftrightarrow x^3 - 4x^2y + 5xy^2 - 2y^3 = 0$$

$$\Leftrightarrow \left(\frac{x}{y}\right)^3 - 4\left(\frac{x}{y}\right)^2 + 5\frac{x}{y} - 2 = 0$$

(do $y = 0 \Rightarrow x = 0$, không thỏa mãn $x^2 + y^2 = 2$), hay $t^3 - 4t^2 + 5t - 2 = 0$ (với $t = \dfrac{x}{y}$) $\Leftrightarrow t = 1$ hoặc $t = 2$.
- Nếu $t = 1 \Leftrightarrow x = y$, thay vào (1) ta có $4y^3 - 4y = 0 \Leftrightarrow y = 0; y = \pm 1$.
- Nếu $t = 2 \Leftrightarrow x = 2y$, thay vào PT (1) ta có $15y^3 - 6y = 0 \Leftrightarrow y = 0; y = \pm\sqrt{\dfrac{2}{5}}$.

**Thí dụ 2 (Khối B–2012).** *Giải bất phương trình $x + 1 + \sqrt{x^2 - 4x + 1} \ge 3\sqrt{x}$.*

*Lời giải.* ĐK: $x \ge 0, x^2 - 4x + 1 \ge 0$. Đặt $a = x + 1, b = \sqrt{x^2 - 4x + 1} \Rightarrow a^2 - b^2 = 6x \Rightarrow 3\sqrt{x} = \sqrt{\dfrac{9}{6}(a^2 - b^2)}$, ($a \ge b \ge 0$). Lúc đó BPT trở thành:

$$a + b \ge \sqrt{\frac{9}{6}(a^2 - b^2)} \Leftrightarrow a^2 - 4ab - 5b^2 \le 0. \tag{*}$$

Nếu $b = 0 \Rightarrow a = 0 \Rightarrow x = -1$ (không thỏa mãn). Nếu $b \ne 0$ thì BPT $(*)$ trở thành $t^2 - 4t - 5 \le 0$ (với $t = \dfrac{a}{b} = \dfrac{x + 1}{\sqrt{x^2 - 4x + 1}} > 0$) $\Leftrightarrow 0 < t \le 5 \Rightarrow \sqrt{x^2 - 4x + 1} \ge \dfrac{1}{5}(x + 1) \Leftrightarrow x \in \left(-\infty; \dfrac{1}{4}\right] \cup [4; +\infty)$. Kết hợp với ĐK ta có đáp số $S = \left[0; \dfrac{1}{4}\right] \cup [4; +\infty)$. $\square$

**Thí dụ 3 (Khối A–2010).** *Giải bất phương trình $\dfrac{x - \sqrt{x}}{1 - \sqrt{2(x^2 - x + 1)}} \ge 1$.*

*Lời giải.* ĐK: $x \ge 0$. Nhận xét $2(x^2 - x + 1) - 1 = 2x^2 - 2x + 1 > 0 \Rightarrow \sqrt{2(x^2 - x + 1)} > 1, \forall x \in \mathbb{R}$ nên mẫu số âm. Vậy BPT tương đương với $x - \sqrt{x} \le 1 - \sqrt{2(x^2 - x + 1)} \Leftrightarrow \sqrt{2(x^2 - x + 1)} \le 1 - x + \sqrt{x}$. Đặt $a = 1 - x, b = \sqrt{x} \Rightarrow a^2 + b^2 = x^2 - x + 1$. BPT trở thành $\sqrt{2(a^2 + b^2)} \le a + b \Leftrightarrow (a - b)^2 \le 0 \Leftrightarrow a = b \Rightarrow \sqrt{x} = 1 - x \Leftrightarrow x = \dfrac{3 - \sqrt{5}}{2}$.

**Thí dụ 4 (Khối D–2013).** *Giải phương trình $2\log_2 x + \log_{\frac{1}{2}}(1 - \sqrt{x}) = \dfrac{1}{2}\log_{\sqrt{2}}(x - 2\sqrt{x} + 2)$.*

*Lời giải.* ĐK: $x \in (0; 1)$. PT tương đương với $x^2 = (x - 2\sqrt{x} + 2)(1 - \sqrt{x}) \Leftrightarrow x^2 = x(1 - \sqrt{x}) + 2(1 - \sqrt{x})^2$. Đặt $a = 1 - \sqrt{x} > 0$ ta có PT thuần nhất $x^2 = ax + 2a^2 \Leftrightarrow (x - 2a)(x + a) = 0 \Leftrightarrow x = 2a \Leftrightarrow x = 2(1 - \sqrt{x}) \Leftrightarrow x = 4 - 2\sqrt{3}$.

**Thí dụ 5 (Cao đẳng 2011).** *Giải bất phương trình $4^x - 3 \cdot 2^{x + \sqrt{x^2 - 2x - 3}} - 4^{1 + \sqrt{x^2 - 2x - 3}} < 0$.*

*Hướng dẫn.* ĐK: $x^2 - 2x - 3 \ge 0$. BPT tương đương với $4^x - 3 \cdot 2^x \cdot 2^{\sqrt{x^2 - 2x - 3}} - 4 \cdot 4^{\sqrt{x^2 - 2x - 3}} < 0$. Đặt $a = 2^x, b = 2^{\sqrt{x^2 - 2x - 3}}$ ($a, b > 0$), ta có $a^2 - 3ab - 4b^2 < 0 \Leftrightarrow \left(\dfrac{a}{b}\right)^2 - 3\left(\dfrac{a}{b}\right) - 4 < 0 \Leftrightarrow \dfrac{a}{b} < 4 \Leftrightarrow x < 2 + \sqrt{x^2 - 2x - 3}$.

**Thí dụ 6.** *Giải hệ phương trình:*

$$\begin{cases} x^3 - 3x^2 - 9x + 22 = y^3 + 3y^2 - 9y \\ x^2 + 5y^2 - 2x + 10y = 0. \end{cases}$$

*Hướng dẫn.* Hệ tương đương với $\begin{cases} (x - 1)^3 - 12(x - 1) = (y + 1)^3 - 12(y + 1) \\ (x - 1)^2 + 5(y + 1)^2 = 6. \end{cases}$ Đặt $a = x - 1, b = y + 1$ ta có $a^3 - b^3 - 12(a - b) = 0 \Rightarrow a^3 - b^3 - 2(a^2 + 5b^2)(a - b) = 0$ (PT thuần nhất bậc 3) $\Rightarrow a^3 - 2a^2b + 10ab^2 - 9b^3 = 0 \Leftrightarrow t^3 - 2t^2 + 10t - 9 = 0 \Leftrightarrow t = 1$ (với $t = \dfrac{a}{b}$). Suy ra $a = b$.

**Thí dụ 7.** *Giải phương trình $\sqrt{x - 5}(\sqrt{x} - \sqrt{x - 5})^3 = 2$.*

*Lời giải.* ĐK: $x \ge 5$. Đặt $a = \sqrt{x}, b = \sqrt{x - 5}$ ($a > b \ge 0$). Ta có $\begin{cases} b(a - b)^3 = 2 \\ a^2 - b^2 = 5 \end{cases} \Leftrightarrow \begin{cases} b(a - b)^3 = 2 \\ (a - b)^2(a + b)^2 = 25 \end{cases} \Rightarrow \dfrac{b(a - b)}{(a + b)^2} = \dfrac{2}{25} \Leftrightarrow \dfrac{a}{b} = 9$ hoặc $\dfrac{a}{b} = \dfrac{3}{2}$. Từ đó tìm được các nghiệm là $x = 9, x = \dfrac{81}{16}$. $\square$

## Bài tập

Giải các phương trình, hệ phương trình, bất phương trình sau:

1. $\sqrt{x}(\sqrt{x} - \sqrt{x - 1})^5 = 1$.
2. $\sqrt{x^2 - x + 1} + \sqrt{x^2 + x + 2} = \sqrt{3(2x + 1)}$.
3. $\sqrt[3]{x^2 - x + 1} + \sqrt[3]{x^2 + x + 6} = \sqrt[3]{3(2x^2 + 7)}$.
4. $\begin{cases} x^3 - 2x^2y + 3xy^2 - 4y^3 = -2 \\ 2x^3 - 7y^3 = -5. \end{cases}$
5. $\begin{cases} x^3 - 2y^3 + 2x - y = 0 \\ x^2 + 2y^2 = 3. \end{cases}$
6. $\begin{cases} x^3 + 3x^2 + 5x + 6 = 2y^3 - 6y^2 + 7y \\ x^2 + 2x = 4y - 2y^2. \end{cases}$
7. $2(x^2 + 2) = 5\sqrt{x^3 + 1}$. *(HD: Phân tích $\sqrt{x^3 + 1} = \sqrt{(x + 1)(x^2 - x + 1)}$, đặt $a = \sqrt{x + 1}, b = \sqrt{x^2 - x + 1}$, ta có PT $2(a^2 + b^2) = 5ab$.)*
8. $x^2 + 3x + 1 = -\dfrac{\sqrt{3}}{3}\sqrt{x^4 + x^2 + 1}$. *(HD: Đặt $a = \sqrt{x^2 + x + 1}, b = \sqrt{x^2 - x + 1} \Rightarrow 2a^2 - b^2 = x^2 + 3x + 1$, ta có PT $2a^2 - b^2 = -\dfrac{\sqrt{3}}{3}ab$.)*
9. $2(x^2 - 3x + 2) = 3\sqrt{x^3 + 8}$. *(HD: Đặt $a = \sqrt{x + 2}, b = \sqrt{x^2 - 2x + 4} \Rightarrow b^2 - a^2 = x^2 - 3x + 2$.)*
10. $\dfrac{\sqrt{1 + x^3}}{x^2 + 2} = \dfrac{2}{5}$. *(HD: Đặt $a = \sqrt{x + 1}, b = \sqrt{x^2 - x + 1} \Rightarrow b^2 + a^2 = x^2 + 2$, ta có PT $ab = \dfrac{2}{5}(a^2 + b^2)$.)*
