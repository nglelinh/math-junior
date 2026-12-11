---
layout: thtt_article
title: "Lời giải các bài toán thi Học sinh giỏi Quốc gia THPT năm học 2006–2007"
slug: "05-loi-giai-cac-bai-toan-thi-hsg-quoc-gia-thpt-2006-2007"
section: "Olympic Quốc gia"
author: "Vũ Đình Hòa (GV Trường ĐHSP Hà Nội)"
issue: 364
month: "10"
year: 2007
magazine_pages: "10–11"
pages: "10–11"
lang: vi
permalink: /thtt/364/05-loi-giai-cac-bai-toan-thi-hsg-quoc-gia-thpt-2006-2007/
---

*LTS. Kì thi chọn học sinh giỏi Quốc gia môn Toán THPT năm học 2006–2007 tiến hành vào ngày 8/2/2007 với hình thức mới: mỗi thí sinh giải 7 bài toán trong 180 phút, điểm tối đa là 20 điểm. Dưới đây là lời giải Câu 1 đến Câu 4 (kì sau đăng tiếp).*

### Câu 1 (2 điểm)

*Giải hệ phương trình*

$$\begin{cases} \left(1 - \dfrac{12}{y + 3x}\right)\sqrt{x} = 2 \\ \left(1 + \dfrac{12}{y + 3x}\right)\sqrt{y} = 6. \end{cases}$$

**Lời giải.** Điều kiện $x > 0, y > 0; y + 3x \ne 0$. Hệ tương đương với:

$$\begin{cases} 1 - \dfrac{12}{y + 3x} = \dfrac{2}{\sqrt{x}} \\ 1 + \dfrac{12}{y + 3x} = \dfrac{6}{\sqrt{y}} \end{cases} \Leftrightarrow \begin{cases} \dfrac{1}{\sqrt{x}} + \dfrac{3}{\sqrt{y}} = 1 & (1) \\ -\dfrac{1}{\sqrt{x}} + \dfrac{3}{\sqrt{y}} = \dfrac{12}{y + 3x} & (2) \end{cases}$$

Nhân (1) và (2) theo vế: $\dfrac{9}{y} - \dfrac{1}{x} = \dfrac{12}{y + 3x} \Leftrightarrow y^2 + 6xy - 27x^2 = 0 \Leftrightarrow y = 3x$ hoặc $y = -9x$. Do $x, y > 0$ nên $y = 3x$. Thay vào (1) được $\dfrac{1}{\sqrt{x}} + \dfrac{3}{\sqrt{3x}} = 1 \Rightarrow x = 4 + 2\sqrt{3}$, $y = 12 + 6\sqrt{3}$. $\square$

### Câu 2 (3 điểm)

*Cho $x, y$ là các số nguyên, $x \ne -1, y \ne -1$ sao cho $\dfrac{x^4 - 1}{y + 1} + \dfrac{y^4 - 1}{x + 1}$ là số nguyên. Chứng minh rằng $x^4 y^{44} - 1$ chia hết cho $x + 1$.*

**Lời giải.** Đặt $\dfrac{x^4 - 1}{y + 1} = \dfrac{a}{b}$, $\dfrac{y^4 - 1}{x + 1} = \dfrac{c}{d}$ với $a, b, c, d \in \mathbb{Z}$, $(a, b) = (c, d) = 1$, $b, d > 0$.

Từ giả thiết $\dfrac{ad + bc}{bd} \in \mathbb{Z}$ suy ra $d \mid b$ và $b \mid d \Rightarrow b = d$. Mặt khác, tích $\dfrac{a}{b} \cdot \dfrac{c}{d} = \dfrac{x^4 - 1}{x + 1} \cdot \dfrac{y^4 - 1}{y + 1} \in \mathbb{Z}$ mà $(a, b) = (c, d) = 1$ nên $b = d = 1$. Vậy $y^4 - 1 \;\vdots\; (x + 1)$.

Từ đó $x^4 y^{44} - 1 = x^4(y^{44} - 1) + (x^4 - 1) \;\vdots\; (x + 1)$ (vì $y^{44} - 1 \;\vdots\; (y^4 - 1) \;\vdots\; (x + 1)$ và $x^4 - 1 \;\vdots\; (x + 1)$). $\square$

### Câu 3 (3 điểm)

*Cho $\triangle ABC$ có hai đỉnh $B, C$ cố định và đỉnh $A$ thay đổi. Gọi $H, G$ lần lượt là trực tâm và trọng tâm của $\triangle ABC$. Tìm quỹ tích điểm $A$, biết trung điểm $K$ của $HG$ thuộc đường thẳng $BC$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/364/figures/hsgqg-cau3.svg' | relative_url }}" alt="Hình vẽ lời giải Câu 3 — Thi HSG Quốc gia 2006–2007">
</figure>

**Lời giải.** Chọn hệ trục $Oxy$ với $O$ là trung điểm $BC$ và $Ox$ là đường thẳng $BC$. Đặt $BC = 2a > 0$, suy ra $B(-a; 0), C(a; 0)$ và $A(x_0; y_0)$ ($y_0 \ne 0$). Tọa độ trực tâm $H$ thỏa mãn $x = x_0$ và $(x + a)(a - x_0) - y_0 y = 0$, nên $H\left(x_0; \dfrac{a^2 - x_0^2}{y_0}\right)$.

Trọng tâm $G\left(\dfrac{x_0}{3}; \dfrac{y_0}{3}\right)$, do đó trung điểm $K$ của $HG$ có tọa độ $K\left(\dfrac{2x_0}{3}; \dfrac{3a^2 - 3x_0^2 + y_0^2}{6y_0}\right)$.

$K \in BC \Leftrightarrow 3a^2 - 3x_0^2 + y_0^2 = 0 \Leftrightarrow \dfrac{x_0^2}{a^2} - \dfrac{y_0^2}{3a^2} = 1$ ($y_0 \ne 0$).

Vậy quỹ tích điểm $A$ là đường hypebol $\dfrac{x^2}{a^2} - \dfrac{y^2}{3a^2} = 1$, trừ hai điểm $B, C$. $\square$

### Câu 4 (3 điểm)

*Cho đa giác đều 2007 đỉnh. Tìm số nguyên dương $k$ nhỏ nhất thỏa mãn: trong mỗi cách chọn $k$ đỉnh của đa giác luôn tồn tại 4 đỉnh tạo thành một tứ giác lồi mà 3 trong 4 cạnh của nó là 3 cạnh của đa giác đã cho.*

**Lời giải.** Gọi các đỉnh là $A_1, A_2, \ldots, A_{2007}$. Bốn đỉnh tạo thành tứ giác có 3 cạnh là cạnh đa giác khi và chỉ khi đó là 4 đỉnh liên tiếp.

- Xét tập $A$ thu được bằng cách bỏ đi các đỉnh $A_{4i}$ ($i = 1, \ldots, 501$) và $A_{2007}$: $|A| = 1505$ và $A$ không chứa 4 đỉnh liên tiếp nào, suy ra $k \ge 1506$.
- Chứng minh $k = 1506$ thỏa mãn: Giả sử $T$ gồm 1506 đỉnh và không chứa 4 đỉnh liên tiếp. Phân hoạch 2007 đỉnh thành $B_1 = \{A_1, A_2, A_3, A_4\}, \ldots, B_{501} = \{A_{2001}, \ldots, A_{2004}\}, B_{502} = \{A_{2005}, A_{2006}, A_{2007}\}$. Mỗi $B_i$ ($i = 1, \ldots, 501$) có tối đa 3 đỉnh thuộc $T$ nên $|T| \le 3 \times 502 = 1506$. Dấu bằng buộc $B_{502} \subset T$ và mỗi $B_i$ chứa đúng 3 đỉnh thuộc $T$. Từ $A_{2005}, A_{2006}, A_{2007} \in T \Rightarrow A_1 \notin T \Rightarrow A_2, A_3, A_4 \in T \Rightarrow A_5 \notin T \Rightarrow \cdots \Rightarrow A_{2002}, A_{2003}, A_{2004} \in T$, kéo theo 4 đỉnh liên tiếp $A_{2002}, A_{2003}, A_{2004}, A_{2005} \in T$, mâu thuẫn.

Vậy $k = 1506$. $\square$ *(Lưu ý: 501 đỉnh không được chọn chia đường tròn thành tối đa 501 cung, nên có một cung chứa nhiều hơn $\dfrac{1506}{501} > 3$, tức ít nhất 4 đỉnh liên tiếp.)*
