---
layout: thtt_article
title: "Viết phương trình parabol bằng phương pháp chùm"
slug: "07-viet-phuong-trinh-parabol-bang-phuong-phap-chum"
section: "Dành cho các bạn thi vào đại học"
author: "Phạm Quốc Phong (GV trường THPT Hồng Lĩnh, Hà Tĩnh)"
issue: 276
month: "06"
year: 2000
magazine_pages: "7–8"
pages: "7–8"
lang: vi
permalink: /thtt/276/07-viet-phuong-trinh-parabol-bang-phuong-phap-chum/
---

Viết phương trình parabol là bài toán quen thuộc. Những lời giải *đơn giản* lại là vấn đề khác. Phương pháp đã trở thành «lối mòn» được áp dụng giải bài toán này là phương pháp hệ số bất định 3 tham số: gọi parabol cần tìm là $y = ax^2 + bx + c$ ($a \ne 0$), rồi thiết lập và giải hệ 3 phương trình 3 ẩn đối với $a, b, c$. Bài viết này trình bày cách viết parabol bằng **phương pháp chùm parabol một tham số**.

## 1. Chùm parabol

Chùm parabol đưa ra xét ở bài viết này là chùm parabol có trục đối xứng song song với trục tung, tức parabol có phương trình dạng: $y = ax^2 + bx + c$ ($a \ne 0$).

- **Định nghĩa.** Tập hợp các parabol cùng đi qua $2$ điểm $A, B$ cố định gọi là *chùm parabol*. Đường thẳng $AB$ gọi là *trục của chùm parabol*.
- **Phương trình của chùm:** Gọi $A(x_A; y_A)$ và $B(x_B; y_B)$ là $2$ điểm thuộc đường thẳng $(d): y = px + q$. Dễ dàng kiểm nghiệm phương trình của chùm parabol qua $A, B$ là:
$$y = m(x - x_A)(x - x_B) + px + q, \quad \text{với } m \ne 0.$$
- Trường hợp tổng quát khi $p \ne 0; y_A \ne y_B$ chùm parabol được gọi là *chùm parabol lệch tung* (Hình 1).
- Khi $p = 0$ ($\iff y_A = y_B$) chùm parabol được gọi là *chùm parabol đẳng tung* và phương trình có dạng: $y = m(x - x_A)(x - x_B) + y_A$ ($m \ne 0$) (Hình 2).
- Khi $p \ne 0, A \equiv B$ chùm parabol được gọi là *chùm parabol tiếp xúc* với tiếp điểm $A(x_A; y_A)$ và phương trình có dạng: $y = m(x - x_A)^2 + px + q$ ($m \ne 0$) (Hình 3).
- Khi $p = 0, A \equiv B$ chùm parabol được gọi là *chùm parabol chung đỉnh* với đỉnh chung $A(x_A; y_A)$ và phương trình có dạng: $y = m(x - x_A)^2 + y_A$ ($m \ne 0$) (Hình 4).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/276/figures/chum-parabol-h1.svg' | relative_url }}" alt="Hình 1 — Chùm parabol lệch tung">
  <figcaption>Hình 1 — Chùm parabol lệch tung</figcaption>
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/276/figures/chum-parabol-h2.svg' | relative_url }}" alt="Hình 2 — Chùm parabol đẳng tung">
  <figcaption>Hình 2 — Chùm parabol đẳng tung</figcaption>
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/276/figures/chum-parabol-h3.svg' | relative_url }}" alt="Hình 3 — Chùm parabol tiếp xúc">
  <figcaption>Hình 3 — Chùm parabol tiếp xúc</figcaption>
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/276/figures/chum-parabol-h4.svg' | relative_url }}" alt="Hình 4 — Chùm parabol chung đỉnh">
  <figcaption>Hình 4 — Chùm parabol chung đỉnh</figcaption>
</figure>

## 2. Các thí dụ minh họa

**Thí dụ 1.** *Viết phương trình parabol $(P)$ có đỉnh là $A(1; -2)$ và $(P)$ chắn trên đường thẳng $(d): y = x + 1$ một dây cung $MN = \sqrt{34}$.*

- Phương trình chùm parabol đỉnh $A(1; -2)$ là $(P): y = m(x - 1)^2 - 2$ ($m \ne 0$) $(1)$.
- Phương trình hoành độ giao điểm của $(P)$ và $(d)$ là:
$$m(x - 1)^2 - 2 = x + 1 \iff mx^2 - (2m + 1)x + m - 3 = 0. \qquad (2)$$
Với $0 \ne m > -\dfrac{1}{16}$, phương trình $(2)$ có $2$ nghiệm phân biệt $x_1, x_2$ — đó là hoành độ giao điểm $M, N$ của $(P)$ và $(d)$.
- Từ $(2)$ suy ra $(x_1 - x_2)^2 = \dfrac{\Delta}{m^2}$.
- $M, N \in (d) \implies y_1 - y_2 = x_1 - x_2 \implies MN^2 = 2\dfrac{\Delta}{m^2}$; $MN = \sqrt{34} \implies \dfrac{2\Delta}{m^2} = 34 \implies 17m^2 - 16m - 1 = 0$ có $2$ nghiệm $m = 1$ và $m = -\dfrac{1}{17}$ thỏa mãn $0 \ne m > -\dfrac{1}{16}$.
Thay các giá trị của $m$ vừa tìm được vào $(1)$, ta có $2$ phương trình parabol cần tìm là:
$$(P_1): y = x^2 - 2x - 1; \qquad (P_2): y = -\frac{1}{17}(x^2 - 2x - 35).$$

**Thí dụ 2** *(Đại học An ninh, khối A, 1999).* *Viết phương trình parabol $(P)$ qua điểm cực đại, cực tiểu của đồ thị hàm số $y = \dfrac{x^2 - x + 9}{x - 1}$ $(\mathscr{C})$ và $(P)$ tiếp xúc với đường thẳng $(d): 2x - y - 10 = 0$.*

*Lời giải.* Tọa độ các điểm cực trị là nghiệm của hệ:
$$\begin{cases} y = \dfrac{x^2 - x + 9}{x - 1} \\ y' = 0 \end{cases} \iff \begin{cases} y = \dfrac{x^2 - x + 9 + (x^2 - 2x - 8)}{x - 1} \\ x^2 - 2x - 8 = 0 \end{cases} \iff \begin{cases} y = 2x - 1 \\ x^2 - 2x - 8 = 0. \end{cases} \qquad (1)$$
$\implies$ Tọa độ điểm cực trị thỏa mãn phương trình:
$$y = 2x - 1 + m(x^2 - 2x - 8). \qquad (2)$$
Thấy rằng $x^2 - 2x - 8 = 0$ luôn có $2$ nghiệm phân biệt, bởi thế $(2)$ với $m \ne 0$ là phương trình chùm parabol đi qua các điểm cực trị của $(\mathscr{C})$.
$(P)$ tiếp xúc với $(d) \iff$ phương trình sau có nghiệm kép:
$$2x - 1 + m(x^2 - 2x - 8) = 2x - 10 \iff mx^2 - 2mx - 8m + 9 = 0 \iff \{m \ne 0, \Delta' = 0\} \iff m = 1.$$
Thay $m = 1$ vào $(2)$ ta có phương trình của parabol cần tìm là $(P): y = x^2 - 9$.

*Lời bình:* Bài toán không yêu cầu tìm điểm cực đại, cực tiểu; lời giải trên đã tránh không tính cụ thể các yếu tố đó. Phép biến đổi tìm trục của chùm parabol cũng là kĩ thuật viết phương trình đường thẳng đi qua điểm cực đại, cực tiểu của đồ thị hàm hữu tỉ và chứng minh tính thẳng hàng của 3 điểm uốn của đồ thị một số hàm phân thức.

**Thí dụ 3** *(Đại học Thái Nguyên, khối A+B, câu I, 1999–2000).* *Viết phương trình parabol qua điểm cực đại, cực tiểu của đồ thị hàm số $y = \dfrac{x^3}{3} - x + \dfrac{2}{3}$ và $(P)$ tiếp xúc với đường thẳng $(d): y = \dfrac{4}{3}$.*

*Lời giải.* Tọa độ điểm cực trị là nghiệm của hệ:
$$\begin{cases} y = \dfrac{x^3}{3} - x + \dfrac{2}{3} \\ y' = 0 \end{cases} \iff \begin{cases} y = \dfrac{x}{3}x^2 - x + \dfrac{2}{3} \\ x^2 = 1 \end{cases} \iff \begin{cases} y = -\dfrac{2}{3}x + \dfrac{2}{3} \\ x^2 - 1 = 0. \end{cases}$$
$\implies$ Tọa độ điểm cực trị thỏa mãn phương trình:
$$y = -\frac{2}{3}x + \frac{2}{3} + m(x^2 - 1), \quad m \ne 0. \qquad (1)$$
$(P)$ tiếp xúc với $(d) \iff$ phương trình $-\dfrac{2}{3}x + \dfrac{2}{3} + m(x^2 - 1) = \dfrac{4}{3}$ có nghiệm kép $\iff m = -\dfrac{1}{3}$.
Thay $m = -\dfrac{1}{3}$ vào $(1)$ ta có phương trình parabol phải tìm là $y = -\dfrac{x^2}{3} - \dfrac{2}{3}x + 1$.

**Thí dụ 4.** *Cho hàm số $y = x^4 - 6x^2 + 4x + 6$.*
1. *Chứng minh hàm số có $3$ điểm cực trị.*
2. *Viết phương trình parabol $(P)$ đi qua $3$ điểm cực trị ấy.*

*Lời giải.*
- $y' = 4(x^3 - 3x + 1)$, gọi $h(x) = x^3 - 3x + 1$. Để ý rằng $h(-2) = -1 < 0$; $h(-1) = 1 > 0$; $h(1) = -1 < 0$; $h(2) = 3 > 0$ suy ra $y' = 0$ có $3$ nghiệm $x_1, x_2, x_3$ thỏa mãn $-2 < x_1 < -1 < x_2 < 1 < x_3 < 2 \implies$ Hàm số có $3$ điểm cực trị.
- Tọa độ điểm cực trị là nghiệm của hệ:
$$\begin{cases} y = x^4 - 6x^2 + 4x + 6 \\ y' = 0 \end{cases} \iff \begin{cases} y = x(3x - 1) - 6x^2 + 4x + 6 \\ x^3 = 3x - 1 \end{cases} \iff \begin{cases} y = -3x^2 + 3x + 6 \\ x^3 = 3x - 1. \end{cases}$$
Tọa độ các điểm cực trị là nghiệm phương trình $y = -3x^2 + 3x + 6$, đây là phương trình parabol $(P)$ đi qua $3$ điểm cực trị hàm số đã cho.

## 3. Các bài tập tương tự

**Bài tập 1.** Viết phương trình parabol $(P)$, biết rằng $(P)$ cắt hyperbol $(H): y = \dfrac{1}{x - 4}$ tại các điểm có hoành độ nghiệm đúng phương trình $x^3 - 4x^2 - 5x = 0$.

**Bài tập 2** *(Đại học An ninh, khối A, 1998).* Viết phương trình parabol đi qua điểm cực đại, cực tiểu của hàm số $y = \dfrac{x^2}{x - 1}$ và tiếp xúc với đường thẳng $y = -\dfrac{1}{2}$.

**Bài tập 3** *(Học viện KTQS, 1998).* Viết phương trình của parabol đi qua các điểm $A(-\sqrt{3}, 0)$; $B(\sqrt{3}, 0)$ và tiếp xúc với đồ thị $(C): y = x^3 - 3x$.

**Bài tập 4** *(Đại học Y khoa Hà Nội, 1999).* Chứng minh đồ thị $y = \dfrac{x + 1}{x^2 + 1}$ có $3$ điểm uốn thẳng hàng.
