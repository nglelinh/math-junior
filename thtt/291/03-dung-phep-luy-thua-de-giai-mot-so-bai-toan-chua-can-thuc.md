---
layout: thtt_article
title: "Dùng phép lũy thừa để giải một số bài toán chứa căn thức"
slug: "03-dung-phep-luy-thua-de-giai-mot-so-bai-toan-chua-can-thuc"
section: "Dành cho Trung học cơ sở"
author: "Lê Quang Trung (GV CĐSP Bạc Liêu)"
issue: 291
month: "09"
year: 2001
magazine_pages: "3"
pages: "3"
lang: vi
permalink: /thtt/291/03-dung-phep-luy-thua-de-giai-mot-so-bai-toan-chua-can-thuc/
---

Khi gặp bài tập liên quan đến tính toán, rút gọn hoặc so sánh các biểu thức có "hai tầng" căn thức (chẳng hạn $\sqrt{a + b\sqrt{c}}$), nhiều bạn lúng túng không biết cách khử bỏ dấu căn. Bài này gợi ý cách dùng phép lũy thừa để giải bài tập có hai biểu thức liên hợp.

### 1. Biểu thức liên hợp

**Định nghĩa.** Hai biểu thức chứa dấu căn dạng $M = \sqrt[n]{a + b\sqrt{c}}$ và $M' = \sqrt[n]{a - b\sqrt{c}}$, trong đó $a, b, c$ là các biểu thức, gọi là hai biểu thức liên hợp bậc $n$.

**Tính chất của biểu thức liên hợp bậc 2.**
$$\begin{aligned}
\left(\sqrt{a + b\sqrt{c}} \pm \sqrt{a - b\sqrt{c}}\right)^2 &= (M \pm M')^2 \\
&= M^2 + M'^2 \pm 2MM' \\
&= a + b\sqrt{c} + a - b\sqrt{c} \pm 2\sqrt{(a + b\sqrt{c})(a - b\sqrt{c})} \\
&= 2a \pm 2\sqrt{a^2 - b^2c} \qquad (1)
\end{aligned}$$

**Tính chất của biểu thức liên hợp bậc 3.**
Áp dụng $(M + M')^3 = M^3 + M'^3 + 3MM'(M + M')$ suy ra $M + M' = \sqrt[3]{a + b\sqrt{c}} + \sqrt[3]{a - b\sqrt{c}}$ là nghiệm của phương trình:
$$X^3 - 3\sqrt[3]{a^2 - b^2c}\, X - 2a = 0 \qquad (2)$$

### 2. Vận dụng tính chất biểu thức liên hợp

Khi gặp bài tập tính toán, rút gọn, ... có dạng tổng hay hiệu của hai biểu thức (chứa 2 tầng căn) liên hợp thì có thể dùng phép lũy thừa để biến đổi tương tự như $(1)$, $(2)$ để khử bớt dấu căn.

**Ví dụ 1.** Rút gọn
$$A = \sqrt{a + b + c + 2\sqrt{ac + bc}} + \sqrt{a + b + c - 2\sqrt{ac + bc}}$$
trong đó $a, b, c$ là các số không âm.

*Giải.* Biến đổi tương tự $(1)$ ta có:
$$\begin{aligned}
A^2 &= 2(a + b + c) + 2\sqrt{(a + b + c)^2 - 4(ac + bc)} \\
&= 2(a + b + c) + 2\sqrt{(a + b - c)^2} \\
&= 2(a + b + c) + 2|a + b - c|.
\end{aligned}$$
- Nếu $a + b \ge c$ thì $A = 2\sqrt{a + b}$ vì $A \ge 0$.
- Nếu $a + b \le c$ thì $A = 2\sqrt{c}$ vì $A \ge 0$.

**Ví dụ 2.** Tính
$$A = \sqrt[3]{1620 + 12\sqrt{17457}} + \sqrt[3]{1620 - 12\sqrt{17457}}.$$

*Giải.* Biến đổi tương tự $(2)$ ta có:
$$A^3 - 144A - 3240 = 0 \iff (A - 18)(A^2 + 18A + 180) = 0.$$
Vì $A^2 + 18A + 180 > 0$ nên $A = 18$.

**Ví dụ 3.** Tính giá trị của $f(x) = x^3 + 15x$ với $x_0 = \sqrt[3]{5(\sqrt{6} + 1)} - \sqrt[3]{5(\sqrt{6} - 1)}$.

*Giải.* Biến đổi tương tự $(2)$ có:
$$x_0^3 + 15x_0 - 10 = 0.$$
Vậy $f(x_0) = x_0^3 + 15x_0 = 10$.

**Ví dụ 4.** Chứng minh rằng nếu $|x| > 2$ thì
$$\sqrt[3]{\frac{x^3 - 3x + (x^2 - 1)\sqrt{x^2 - 4}}{2}} + \sqrt[3]{\frac{x^3 - 3x - (x^2 - 1)\sqrt{x^2 - 4}}{2}} = x.$$

*Giải.* Coi vế trái là $A$, biến đổi như ở $(2)$ ta có:
$$A^3 - 3A + 3x - x^3 = 0 \iff (A - x)(A^2 + Ax + x^2 - 3) = 0.$$
Vì $|x| > 2$ nên
$$A^2 + Ax + x^2 - 3 = \left(A + \frac{x}{2}\right)^2 + \frac{3}{4}(x^2 - 4) > 0.$$
Vậy $A = x$.

### 3. So sánh các biểu thức chứa căn

**Ví dụ 5.** So sánh $A = \sqrt{n} + \sqrt{n + m}$ và $B = \sqrt{n + 1} + \sqrt{n + m - 1}$ (với $m, n \in \mathbb{Z}^+$).

*Giải.* Ta có:
$$A^2 = 2n + m + 2\sqrt{n^2 + mn},$$
$$B^2 = 2n + m + 2\sqrt{n^2 + mn + (m - 1)}.$$
Vì $m, n \in \mathbb{Z}^+$, $A > 0$, $B > 0$,
$$\sqrt{n^2 + mn} \le \sqrt{n^2 + mn + (m - 1)}$$
nên $A \le B$. Dấu đẳng thức xảy ra khi $m = 1$.
