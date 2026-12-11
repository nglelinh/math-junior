---
layout: thtt_article
title: "Về một bài toán thi chọn học sinh giỏi quốc gia THCS"
slug: "01-ve-mot-bai-toan-thi-chon-hoc-sinh-gioi-quoc-gia-thcs"
section: "Dành cho các bạn Trung học cơ sở"
author: "Nguyễn Hữu Bằng (Nghệ An)"
issue: 254
month: "08"
year: 1998
magazine_pages: "1–2"
pages: "1–2"
lang: vi
permalink: /thtt/254/01-ve-mot-bai-toan-thi-chon-hoc-sinh-gioi-quoc-gia-thcs/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/254/photos/banner-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho các bạn Trung học cơ sở">
</figure>

*Trong bài viết này, chúng tôi xin nêu thêm một vài cách giải của một bài toán thi chọn học sinh giỏi quốc gia môn toán lớp 9, bảng A năm học 1996–1997, đó là bài số 2b.*

**Đề bài.** Giải hệ phương trình với các ẩn $x, y, z$:
$$\begin{cases} x + y + z = 6 & (1) \\ x^2 + y^2 + z^2 = 18 & (2) \\ \sqrt{x} + \sqrt{y} + \sqrt{z} = 4 & (3) \end{cases}$$

**Nhận xét.** Các biểu thức $x + y + z$, $x^2 + y^2 + z^2$, $\sqrt{x} + \sqrt{y} + \sqrt{z}$ là các biểu thức đối xứng đối với các biến số thực không âm $x, y, z$. Còn các biểu thức $x + y + z$, $xy + yz + zx$, $xyz$ chính là các đa thức đối xứng cơ bản của ba biến $x, y, z$. Do đó khi giải hệ phương trình đã cho:
$$\begin{cases} x + y + z = 6 & (1) \\ x^2 + y^2 + z^2 = 18 & (2) \\ \sqrt{x} + \sqrt{y} + \sqrt{z} = 4 & (3) \end{cases}$$
ta có thể và đã đưa về giải hệ phương trình:
$$\begin{cases} x + y + z = 6 & (7) \\ xy + yz + zx = 9 & (8) \\ xyz = 4 & (9) \end{cases}$$
như ở cách giải của đáp án. Chúng tôi thấy sau khi tìm được hệ phương trình mới này, ta có thể giải tiếp như các cách sau:

### Cách 1

Từ $(9)$ suy ra $x, y, z \ne 0$ và $yz = \dfrac{4}{x}$. Từ $(8)$ suy ra:
$$xy + yz + zx + x^2 = 9 + x^2 \implies x(x + y + z) + yz = 9 + x^2,$$
mà $x + y + z = 6$ và $yz = \dfrac{4}{x}$ nên có:
$$6x + \frac{4}{x} = 9 + x^2 \implies x^3 - 6x^2 + 9x - 4 = 0 \quad (*).$$

Đa thức $x^3 - 6x^2 + 9x - 4$ của biến $x$ có tổng các hệ số là $1 - 6 + 9 - 4 = 0$ nên $(*)$ có $x = 1$ là nghiệm.

Ta có:
$$(*) \iff (x - 1)(x^2 - 5x + 4) = 0 \iff (x - 1)^2(x - 4) = 0 \implies x = 1 \text{ hoặc } x = 4.$$

Từ đó tìm ra ba nghiệm của hệ phương trình đã cho.

### Cách 2

Sau khi tìm ra hệ phương trình $(7), (8), (9)$, dựa vào giá trị $6;\; 9$ và $4$ của các biểu thức $x + y + z;\; xy + yz + zx$ và $xyz$ tương ứng, ta xét phương trình ẩn $X$:
$$X^3 - 6X^2 + 9X - 4 = 0 \quad (**)$$
*(bản gốc in nhầm $X^2 - 6X + 9X - 4 = 0$)*.

Ta có:
$$(**) \iff (X - 1)^2(X - 4) = 0 \quad (10).$$

Mặt khác $(**)$ cũng chính là phương trình:
$$X^3 - (x + y + z)X^2 + (xy + yz + zx)X - xyz = 0$$
hay cũng là:
$$(X - x)(X - y)(X - z) = 0 \quad (11).$$

Như vậy các phương trình tích $(10)$ và $(11)$ tương đương với nhau, suy ra $(x; y; z)$ là một hoán vị của các số $1;\; 1;\; 4$. Suy ra hệ phương trình đã cho có ba nghiệm.

### Cách 3

Vì $x + y + z = 6$ nên trong ba số $x, y, z$ phải có một số lớn hơn hoặc bằng $2$. Không giảm tính tổng quát, giả sử $x \ge 2 \implies y + z \le 4$.

Đặt $x = a + 4,\; y = b + 1,\; z = c + 1 \implies b + c \le 2$. Thay vào $(7), (8), (9)$ ta suy ra:
$$\begin{cases} a + b + c = 0 \\ (a + 4)(b + 1) + (b + 1)(c + 1) + (c + 1)(a + 4) = 9 \\ (a + 4)(b + 1)(c + 1) = 4 \end{cases}$$
$$\implies \begin{cases} a = -(b + c) \\ (a + 4)(b + c + 2) + (bc + b + c + 1) = 9 & (8') \\ (a + 4)(bc + b + c + 1) = 4 & (9'). \end{cases}$$

Lại đặt $b + c = S,\; bc = P$ ta có $S \le 2,\; a = -S$ ($0 \le b^2 + c^2 = S^2 - 2P$).

Từ $(8')$ và $(9')$ có:
$$\begin{cases} (-S + 4)(S + 2) + (P + S + 1) = 9 \\ (-S + 4)(P + S + 1) = 4 \end{cases} \implies \begin{cases} -S^2 + 3S + P = 0 & (*) \\ -S^2 + 3S + 4P - PS = 0 \end{cases}$$
$$\implies -3P + PS = 0 \implies P(S - 3) = 0 \implies P = 0 \quad (\text{do } S - 3 \le 2 - 3 < 0).$$

Thay $P = 0$ vào $(*)$ có:
$$-S^2 + 3S = 0 \implies -S(S - 3) = 0 \implies S = 0 \quad (\text{do } S - 3 < 0).$$

Vậy $S = 0,\; P = 0$ hay $b + c = 0$ và $bc = 0 \implies b = 0,\; c = 0 \implies a = 0 \implies x = 4,\; y = 1,\; z = 1$.

Do vai trò của $x, y, z$ trong hệ phương trình đã cho như nhau nên hệ phương trình đã cho còn có hai nghiệm nữa là:
$$x = 1,\; y = 4,\; z = 1 \quad \text{và} \quad x = 1,\; y = 1,\; z = 4.$$

Vậy hệ phương trình đã cho có ba nghiệm như trên.

### Cách 4

Vẫn giả sử $x \ge 2$. Từ $(9)$ suy ra $yz = \dfrac{4}{x}$.

Từ $(8)$ suy ra $x(x + y + z) + yz = 9 + x^2 \implies 6x + yz = 9 + x^2 \implies (x - 3)^2 = yz$. Ta có:

- Nếu $x > 4$ thì $x - 3 > 1 \implies (x - 3)^2 > 1 \implies yz > 1 \implies \dfrac{4}{x} > 1$ ($x > 0$) $\implies 4 > x$, mâu thuẫn với $x > 4$.
- Nếu $x < 4$ thì do $x \ge 2$ ta có $-1 \le x - 3 < 1 \implies (x - 3)^2 \le 1 \implies yz \le 1 \implies \dfrac{4}{x} \le 1$ ($x > 0$) $\implies 4 \le x$, mâu thuẫn với $x < 4$.

Vậy phải có $x = 4$, từ đó có:
$$\begin{cases} y + z = 2 \\ yz = 1 \end{cases} \iff \begin{cases} y = 1 \\ z = 1. \end{cases}$$

Như vậy với giả sử $x \ge 2$ thì hệ phương trình đã cho có nghiệm là $x = 4,\; y = 1,\; z = 1$.

Do vai trò của $x, y, z$ trong hệ phương trình đã cho như nhau nên hệ phương trình đã cho có ba nghiệm $(1, 1, 4),\; (1, 4, 1),\; (4, 1, 1)$.
