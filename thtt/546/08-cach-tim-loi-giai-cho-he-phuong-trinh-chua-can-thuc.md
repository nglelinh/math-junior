---
layout: thtt_article
title: "Cách tìm lời giải cho hệ phương trình chứa căn thức"
slug: "cach-tim-loi-giai-cho-he-phuong-trinh-chua-can-thuc"
section: "Phương pháp giải toán"
author: "Đào Văn Trung (GV THPT Huỳnh Thúc Kháng, Nghệ An)"
issue: 546
month: 12
year: 2022
magazine_pages: "38–42"
pages: "38–42"
lang: vi
permalink: /thtt/546/cach-tim-loi-giai-cho-he-phuong-trinh-chua-can-thuc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/546/photos/sec-phuong-phap-giai-toan.webp' | relative_url }}" alt="Phương pháp giải toán">
</figure>

Đề thi vào Đại học, Cao đẳng những năm gần đây thường có câu hệ phương trình vô tỷ và được đánh giá là câu để phân loại học sinh khá, giỏi. Thực tế cho thấy nhiều học sinh rất lúng túng và không biết được cách giải bài toán này như thế nào? Trong bài viết này tôi xin trình bày cách tìm lời giải cho hệ phương trình chứa căn thức.

## Các thí dụ minh họa

**Thí dụ 1.** Giải hệ phương trình
$$\begin{cases} \sqrt{x + 1} + \sqrt{y + 1} = 3 & (1) \\ x^4 + x + \sqrt{xy + x + y + 1} = 86 & (2) \end{cases}$$

**Phân tích.** Ta nhận thấy phương trình $(1)$ có thể rút được $\sqrt{y + 1}$ theo $x$. Mặt khác từ phương trình $(2)$ ta biến đổi $x^4 + x + \sqrt{(x + 1)(y + 1)} = 86$, thế $\sqrt{y + 1}$ vào sẽ được phương trình với ẩn $x$.

**Lời giải.** Điều kiện: $\begin{cases} x \ge -1 \\ y \ge -1 \end{cases}$.

Từ phương trình $(1)$ ta có $\sqrt{y + 1} = 3 - \sqrt{x + 1}$. Phương trình $(2)$ tương đương với
$$\begin{aligned}
&x^4 + x + \sqrt{(x + 1)(y + 1)} = 86 \\
\iff{} &x^4 + x + \sqrt{x + 1}\big(3 - \sqrt{x + 1}\big) = 86 \\
\iff{} &(x^4 - 81) + 3\big(\sqrt{x + 1} - 2\big) = 0 \\
\iff{} &(x - 3)(x + 3)(x^2 + 9) + \dfrac{3(x - 3)}{\sqrt{x + 1} + 2} = 0 \\
\iff{} &(x - 3)\left[(x + 3)(x^2 + 9) + \dfrac{3}{\sqrt{x + 1} + 2}\right] = 0 \iff x = 3 \implies y = 0.
\end{aligned}$$

Vậy nghiệm của hệ phương trình là $(x; y) = (3; 0)$.

---

**Thí dụ 2.** Giải hệ phương trình
$$\begin{cases} \sqrt{2x + y + 1} - \sqrt{x + y} = 3 & (1) \\ \sqrt{3(x + y)^2 + 1} + \sqrt{x - 5} = 5 & (2) \end{cases}$$

**Phân tích.** Từ phương trình $(1)$ ta có thể nghĩ ngay đến việc đặt ẩn phụ $a = \sqrt{2x + y + 1};\; b = \sqrt{x + y}$. Ta có $\begin{cases} a^2 = 2x + y + 1 \\ b^2 = x + y \end{cases} \implies x - 5 = a^2 - b^2 - 6$.

**Lời giải.** Hệ phương trình tương đương với
$$\begin{cases} \sqrt{2x + y + 1} - \sqrt{x + y} = 3 \\ \sqrt{3(x + y)^2 + 1} + \sqrt{(2x + y + 1) - (x + y) - 6} = 5 \end{cases}$$

Đặt $a = \sqrt{2x + y + 1};\; b = \sqrt{x + y}$ ($a, b \ge 0$). Khi đó ta có hệ phương trình mới:
$$\begin{cases} a - b = 3 \\ \sqrt{3b^4 + 1} + \sqrt{a^2 - b^2 - 6} = 5 \end{cases} \iff \begin{cases} a = b + 3 \\ \sqrt{3b^4 + 1} + \sqrt{6b + 3} = 5 \quad (*) \end{cases}$$

Giải phương trình $(*)$ ta có:
$$\begin{aligned}
&\big(\sqrt{3b^4 + 1} - 2\big) + \big(\sqrt{6b + 3} - 3\big) = 0 \\
\iff{} &\dfrac{3(b^4 - 1)}{\sqrt{3b^4 + 1} + 2} + \dfrac{6(b - 1)}{\sqrt{6b + 3} + 3} = 0 \\
\iff{} &3(b - 1)\left[\dfrac{(b + 1)(b^2 + 1)}{\sqrt{3b^4 + 1} + 2} + \dfrac{2}{\sqrt{6b + 3} + 3}\right] = 0 \iff b = 1
\end{aligned}$$
(vì $\dfrac{(b + 1)(b^2 + 1)}{\sqrt{3b^4 + 1} + 2} + \dfrac{2}{\sqrt{6b + 3} + 3} > 0,\; \forall b \ge 0$).

Với $b = 1 \implies a = 4$, khi đó $\begin{cases} 2x + y = 15 \\ x + y = 1 \end{cases} \iff \begin{cases} x = 14 \\ y = -13 \end{cases}$.

Vậy nghiệm của hệ phương trình là $(x; y) = (14; -13)$.

---

**Thí dụ 3.** Giải hệ phương trình
$$\begin{cases} \sqrt{x + y(x - 1)} + \sqrt{x} = y + \sqrt{y} & (1) \\ \big(\sqrt{x + 2} + \sqrt{2y - x + 6}\big)\big(\sqrt{2y - 1} - 3\big) = 4 & (2) \end{cases}$$

**Phân tích.** Phương trình $(1)$ luôn đúng khi $x = y$, ta cần phân tích để có nhân tử $x - y$.

**Lời giải.** Điều kiện: $\begin{cases} x \ge 0 \\ y \ge \dfrac{1}{2} \\ x + y(x - 1) \ge 0 \\ 2y - x + 6 \ge 0 \end{cases}$.

Từ phương trình $(1)$ ta có:
$$\sqrt{x + y(x - 1)} - y + \sqrt{x} - \sqrt{y} = 0 \iff \dfrac{x + xy - y - y^2}{\sqrt{x + y(x - 1)} + y} + \dfrac{x - y}{\sqrt{x} + \sqrt{y}} = 0$$
$$\iff (x - y)\left(\dfrac{1 + y}{\sqrt{x + y(x - 1)} + y} + \dfrac{1}{\sqrt{x} + \sqrt{y}}\right) = 0 \iff x = y$$
(do $\dfrac{1 + y}{\sqrt{x + y(x - 1)} + y} + \dfrac{1}{\sqrt{x} + \sqrt{y}} > 0,\; \forall x \ge 0,\; y \ge \dfrac{1}{2}$).

Thế $y = x$ vào phương trình $(2)$ ta có:
$$\big(\sqrt{x + 2} + \sqrt{x + 6}\big)\big(\sqrt{2x - 1} - 3\big) = 4 \quad (*).$$
Từ phương trình $(*)$ suy ra $\sqrt{2x - 1} - 3 > 0 \iff x > 5$.

Xét hàm số $f(x) = \sqrt{x + 2} + \sqrt{x + 6} > 0$, có $f'(x) = \dfrac{1}{2\sqrt{x + 2}} + \dfrac{1}{2\sqrt{x + 6}} > 0$ nên $f(x)$ đồng biến. Tương tự $g(x) = \sqrt{2x - 1} - 3 > 0$ có $g'(x) = \dfrac{1}{\sqrt{2x - 1}} > 0$ nên $g(x)$ đồng biến. Do đó $f(x)g(x)$ đồng biến trên $(5; +\infty)$.

Vậy phương trình $(*)$ có nghiệm duy nhất $x = 7$. Nghiệm của hệ phương trình là $(x; y) = (7; 7)$.

---

**Thí dụ 4.** Giải hệ phương trình
$$\begin{cases} x^2 + 2 + (y^2 - y - 1)\sqrt{x^2 + 2} - y^3 + y = 0 & (1) \\ \sqrt{y^2 + x - 1} + 1 = \sqrt{y^2 - 2} + \sqrt{x} & (2) \end{cases}$$

**Phân tích.** Để ý hai nhóm $(x^2 + 2;\; \sqrt{x^2 + 2})$ và $(y^2 - 1;\; y^3 - y)$ ở phương trình $(1)$ có nhân tử chung $\sqrt{x^2 + 2} - y$.

**Lời giải.** Điều kiện: $\begin{cases} x \ge 0 \\ y^2 - 2 \ge 0 \\ y^2 + x - 1 \ge 0 \end{cases} (*)$.

Từ phương trình $(1)$ ta có:
$$x^2 + 2 - y\sqrt{x^2 + 2} + (y^2 - 1)\sqrt{x^2 + 2} - y(y^2 - 1) = 0$$
$$\iff \big(\sqrt{x^2 + 2} - y\big)\big(\sqrt{x^2 + 2} + y^2 - 1\big) = 0 \iff \left[\begin{array}{l} \sqrt{x^2 + 2} - y = 0 \\ \sqrt{x^2 + 2} + y^2 - 1 = 0 \quad (3) \end{array}\right.$$

Ta có $\sqrt{x^2 + 2} + y^2 \ge \sqrt{2} > 1$, suy ra $(3)$ vô nghiệm. Khi đó:
$$\sqrt{x^2 + 2} = y \iff \begin{cases} y \ge 0 \\ x^2 + 2 = y^2 \end{cases} (**).$$

Thế vào phương trình $(2)$ ta được $\sqrt{x^2 + x + 1} + 1 = x + \sqrt{x} \; (4)$.
- Với $x = 0$ không phải nghiệm của hệ.
- Với $x > 0$, chia cả hai vế của $(4)$ cho $\sqrt{x}$ ta được $\sqrt{x + \dfrac{1}{x} + 1} = \sqrt{x} - \dfrac{1}{\sqrt{x}} + 1$.

Đặt $t = \sqrt{x} - \dfrac{1}{\sqrt{x}} \implies x + \dfrac{1}{x} = t^2 + 2$. Phương trình trở thành:
$$\sqrt{t^2 + 3} = t + 1 \iff \begin{cases} t \ge -1 \\ t = 1 \end{cases} \iff t = 1 \implies \sqrt{x} - \dfrac{1}{\sqrt{x}} = 1 \iff x - \sqrt{x} - 1 = 0$$
$$\iff \sqrt{x} = \dfrac{1 + \sqrt{5}}{2} \quad (\text{vì } \sqrt{x} > 0) \iff x = \dfrac{3 + \sqrt{5}}{2}.$$

Thế vào $(**)$ ta có $y^2 = \dfrac{11 + 3\sqrt{5}}{2} \implies y = \sqrt{\dfrac{11 + 3\sqrt{5}}{2}}$ (thỏa mãn $(*)$).

Vậy nghiệm của hệ phương trình là $(x; y) = \left(\dfrac{3 + \sqrt{5}}{2};\; \sqrt{\dfrac{11 + 3\sqrt{5}}{2}}\right)$.

---

**Thí dụ 5.** Giải hệ phương trình
$$\begin{cases} \sqrt{x^2 - xy^2 + 1} + 3\sqrt{x - 1} = xy^2 & (1) \\ xy\sqrt{y^2 + 4} - 4\sqrt{x + 1} = 0 & (2) \end{cases}$$

**Phân tích.** Phương trình $(2)$ dễ khử căn bằng cách bình phương: $y^2(y^2 + 4)x^2 = 16x + 16$, là phương trình bậc hai theo $x$ có $\Delta'_x$ là số chính phương.

**Lời giải.** Từ phương trình $(1)$ ta có $x \ge 1$ nên:
$$xy\sqrt{y^2 + 4} = 4\sqrt{x + 1} \iff \begin{cases} y > 0 \\ y^2(y^2 + 4)x^2 - 16x - 16 = 0 \quad (*) \end{cases}$$

Xét phương trình $(*)$ có $\Delta'_x = 64 + 16y^2(y^2 + 4) = 16(y^2 + 2)^2$. Phương trình có nghiệm $x = \dfrac{-4}{y^2 + 4}$ (loại) hoặc $x = \dfrac{4}{y^2}$ (thỏa mãn).

Thế $xy^2 = 4$ vào phương trình $(1)$ ta có:
$$\sqrt{x^2 - 3} + 3\sqrt{x - 1} = 4 \iff \big(\sqrt{x^2 - 3} - 1\big) + 3\big(\sqrt{x - 1} - 1\big) = 0$$
$$\iff (x - 2)\left(\dfrac{x + 2}{\sqrt{x^2 - 3} + 1} + \dfrac{3}{\sqrt{x - 1} + 1}\right) = 0 \iff x = 2.$$
Với $x = 2 \implies y^2 = 2 \implies y = \sqrt{2}$ (do $y > 0$). Vậy nghiệm của hệ là $(x; y) = (2; \sqrt{2})$.

---

**Thí dụ 6.** Giải hệ phương trình
$$\begin{cases} \big(\sqrt{y^2 + 1} + 1\big)\big(x - y + \sqrt{x^2 + 2x + 2}\big) = y^2 & (1) \\ (8y - 11)\sqrt{2x^2 + 1} - 3 = (3x + 1)(y - 1) & (2) \end{cases}$$

**Lời giải.** Xét $y = 0$ không phải là nghiệm của hệ. Với $y \ne 0$, từ $(1)$ nhân liên hợp ta có:
$$x - y + \sqrt{x^2 + 2x + 2} = \sqrt{y^2 + 1} - 1 \iff (x + 1) + \sqrt{(x + 1)^2 + 1} = y + \sqrt{y^2 + 1}.$$

Xét hàm số $f(t) = t + \sqrt{t^2 + 1}$ có $f'(t) = 1 + \dfrac{t}{\sqrt{t^2 + 1}} > 0,\; \forall t$ (do $\sqrt{t^2 + 1} > \lvert t\rvert$). Hàm số luôn đồng biến, do đó $f(x + 1) = f(y) \iff y = x + 1$.

Thế vào phương trình $(2)$ ta có $(3x + 1)x - (8x - 3)\sqrt{2x^2 + 1} + 3 = 0$. Đặt $t = \sqrt{2x^2 + 1}$ ($t \ge 1$), ta được phương trình:
$$3t^2 - (8x - 3)t - 3x^2 + x = 0.$$
Ta có $\Delta_t = (10x - 3)^2$, suy ra $t = 3x - 1$ hoặc $t = -\dfrac{x}{3}$.
- Với $\sqrt{2x^2 + 1} = 3x - 1 \iff \begin{cases} x \ge \dfrac{1}{3} \\ x = 0 \text{ hoặc } x = \dfrac{6}{7} \end{cases} \implies x = \dfrac{6}{7} \implies y = \dfrac{13}{7}$.
- Với $\sqrt{2x^2 + 1} = -\dfrac{x}{3} \iff \begin{cases} x \le 0 \\ \dfrac{17x^2}{9} + 1 = 0 \end{cases}$ (vô nghiệm).

Vậy nghiệm của hệ phương trình là $(x; y) = \left(\dfrac{6}{7};\; \dfrac{13}{7}\right)$.

---

**Thí dụ 7.** Giải hệ phương trình
$$\begin{cases} x + \sqrt{x^2 - 2x + 5} = 3y + \sqrt{y^2 + 4} & (1) \\ x^2 - y^2 - 3x + 3y + 1 = 0 & (2) \end{cases}$$

**Lời giải.** Từ phương trình $(2)$ ta có $3y = -x^2 + y^2 + 3x - 1$. Thế vào phương trình $(1)$ ta có:
$$x + \sqrt{x^2 - 2x + 5} = -x^2 + y^2 + 3x - 1 + \sqrt{y^2 + 4} \iff (x - 1)^2 + \sqrt{(x - 1)^2 + 4} = y^2 + \sqrt{y^2 + 4}.$$

Xét hàm số $f(t) = t + \sqrt{t + 4}$ ($t \ge 0$), có $f'(t) = 1 + \dfrac{1}{2\sqrt{t + 4}} > 0$ nên đồng biến với mọi $t \ge 0$. Do đó:
$$f\big((x - 1)^2\big) = f(y^2) \iff (x - 1)^2 = y^2 \iff \left[\begin{array}{l} x = y + 1 \\ x = 1 - y \end{array}\right.$$
- **TH1:** $x = y + 1$, thế vào $(2)$ được $(y + 1)^2 - y^2 - 3(y + 1) + 3y + 1 = 0 \iff y = \dfrac{1}{2} \implies x = \dfrac{3}{2}$.
- **TH2:** $x = 1 - y$, thế vào $(2)$ được $(1 - y)^2 - y^2 - 3(1 - y) + 3y + 1 = 0 \iff y = \dfrac{1}{4} \implies x = \dfrac{3}{4}$.

Vậy nghiệm của hệ phương trình là $(x; y) \in \left\{\left(\dfrac{3}{2}; \dfrac{1}{2}\right),\; \left(\dfrac{3}{4}; \dfrac{1}{4}\right)\right\}$.

## Bài tập

Giải các hệ phương trình sau:

1. $\begin{cases} \sqrt{(x^2 + 1)(y^2 + 1)} + 2xy = 0 \\ x\sqrt{y^2 + 1} + y\sqrt{x^2 + 1} = 1 + xy \end{cases}$
2. $\begin{cases} \sqrt{y(x^2 + 3) + 4} - x\sqrt{y + 1} = 1 \\ x^3 + x - 4 = 3\sqrt{y + 1} \end{cases}$
3. $\begin{cases} \sqrt{x + y} + \sqrt{x - y} = 2\sqrt{y} \\ \sqrt[4]{2 + 5y} - 2\sqrt[4]{2 - 4x} + 10(2x + 6y - 3) = 0 \end{cases}$
4. $\begin{cases} \sqrt{x + 1} + \sqrt{y} + \sqrt[4]{x + 1} + \sqrt[4]{y} = 4 \\ (x + 1)^2 + (y + 1)^2 = 5 - 2xy \end{cases}$
5. $\begin{cases} \sqrt{x + y} - \sqrt{x - y} = 2 \\ \sqrt{x^2 + y^2 + 1} - \sqrt{x^2 - y^2} = 3 \end{cases}$
6. $\begin{cases} \sqrt{x + 2y - 1} + \sqrt{x + y} = 4 \\ \sqrt{2x + 3y} + \sqrt{x + 2y - 1} = 5 \end{cases}$
7. $\begin{cases} x^4 + y^2 + x^2 y^2 = y^3 + x^2 y - x^2 \\ (x - 1)^2 + y + \sqrt{y - x} = 3 \end{cases}$
8. $\begin{cases} (x + y)(x^2 + y^2) + 2xy = x + y \\ (x^2 + y^2)\sqrt{x + y} + xy = 3 \end{cases}$
9. $\begin{cases} \big(x + \sqrt{x^2 + 1}\big)\big(\sqrt{y + 1} + \sqrt{y + 2}\big) = 1 \\ \sqrt{x^2 + 1} + \sqrt{y + 1} = 2 \end{cases}$
10. $\begin{cases} 2x + \sqrt{x + 2} = (y + 1)^2 + \sqrt{2y + 2} \\ (x - y - 1)(x + y + 1) = 2y^2 - 2 \end{cases}$
11. $\begin{cases} x^4 + (y - 1)x^2 + y^2 = 0 \\ x^3 + 3y\sqrt{y + 1} = x \end{cases}$
12. $\begin{cases} (x^3 - 8)\big(\sqrt{x - 1} + \sqrt{y + 4}\big) = y - x + 5 \\ (x^2 - 2x)^2 + 2x^2 = 4x + y + 3 \end{cases}$
13. $\begin{cases} \sqrt{x + y - 1} + \sqrt{x - y} = x - \sqrt{x + y} \\ (x - y)(x^2 - y^2) + 4xy = x + y \end{cases}$
14. $\begin{cases} x\big(1 + \sqrt{x^2 + 2}\big) = \sqrt{3y - 2}\big(1 + \sqrt{3y}\big) \\ x^2 + y^2 + x + y = 4 \end{cases}$
15. $\begin{cases} x + \sqrt{x^2 + 1} = y + \sqrt{y^2 - 1} \\ 3\sqrt{y - 1} + \sqrt{x} = 2\sqrt{y + 1} \end{cases}$
16. $\begin{cases} \big(3 + 2\sqrt{y^2 + 4}\big)(6x + 5) = 16 \\ y^3 - 3x(y^2 - 2y + 6) - 18x^2 + 6y = 0 \end{cases}$
17. $\begin{cases} x^3 + \sqrt{1 + x^2} = x^2 y + \sqrt{1 + 2y^2} \\ \big(x + \sqrt{1 + x^2}\big)\big(\sqrt{1 + 2y^2} - y\big) = 1 \end{cases}$
18. $\begin{cases} \sqrt{1 - x}\big(\sqrt{x} + \sqrt{1 - x}\big) = x(y + \sqrt{y}) \\ (1 - 2x^2 y)(3x^2 + 2xy - 1) = 6x^4 \end{cases}$
19. $\begin{cases} xy\sqrt{y^2 + 1} - \sqrt{3xy^2 + 4x + 4} = 0 \\ \sqrt{x - 3} + (xy^2 + 1)\sqrt[3]{x - 3} = 6 \end{cases}$
20. $\begin{cases} x\sqrt{x^2 + y} + y = \sqrt{x^4 + x^3} + x \\ x + \sqrt{y} + \sqrt{x - 1} + \sqrt{y(x - 1)} = \dfrac{9}{2} \end{cases}$
