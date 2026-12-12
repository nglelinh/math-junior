---
layout: thtt_article
title: "Một số lưu ý khi giải hệ phương trình có chứa tham số"
slug: "04-mot-so-luu-y-khi-giai-he-phuong-trinh-co-chua-tham-so"
section: "Chuẩn bị thi vào đại học"
author: "Võ Hữu Hà (GV THPT Cẩm Xuyên, Hà Tĩnh)"
issue: 424
month: "10"
year: 2012
magazine_pages: "6–8, tiếp tr. 13"
pages: "6–8, 13"
lang: vi
permalink: /thtt/424/04-mot-so-luu-y-khi-giai-he-phuong-trinh-co-chua-tham-so/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/424/photos/header-dh.webp' | relative_url }}" alt="Chuẩn bị cho kì thi tốt nghiệp THPT và thi vào Đại học">
</figure>

Giải hệ phương trình (HPT) là dạng toán thường gặp trong các đề thi tuyển sinh vào Đại học, Cao đẳng. Việc giải HPT đặc biệt là HPT chứa tham số thường gây nhiều khó khăn cho học sinh, bởi điều kiện của ẩn trong các bài toán này là rất chặt và việc tìm điều kiện của các ẩn là bước quan trọng nhất của bài toán. Trong bài viết này chúng tôi xin nêu một số vấn đề về tìm điều kiện có nghiệm của HPT chứa tham số.

## I. Kiến thức và kĩ năng cơ bản

1) Cho hai số thực $x, y \in D$ có tổng bằng $S$ và tích bằng $P$. Khi đó $S^2 \ge 4P$ và $x, y$ là các nghiệm thuộc $D$ của phương trình $X^2 - SX + P = 0$.

2) Cho đường cong $(C): y = f(x)$ và đường thẳng $d: y = m$. Khi đó số giao điểm của đường thẳng $d$ và đường cong $(C)$ là số nghiệm của phương trình $f(x) = m$.

3) Kĩ năng khảo sát, lập bảng biến thiên của các hàm số.

## II. Các thí dụ áp dụng

**Thí dụ 1.** *Tìm $m$ để hệ phương trình sau có nghiệm:*

$$\begin{cases} x + 2y = 2 \\ x^2 + y^2 = m. \end{cases} \tag{1}$$

**Lời giải.** HPT trên tương đương với

$$\begin{cases} x = 2 - 2y & (1.1) \\ 5y^2 - 8y + 4 - m = 0. & (1.2) \end{cases}$$

HPT (1) có nghiệm khi và chỉ khi PT (1.2) có nghiệm $\Leftrightarrow \Delta' = 5m - 4 \ge 0 \Leftrightarrow m \ge \dfrac{4}{5}$. $\blacksquare$

*Lưu ý.* PT (1.1) biểu thị mỗi $x \in \mathbb{R}$ tương ứng với một giá trị của $y$ nên chỉ cần tìm điều kiện để PT (1.2) có nghiệm $x \in \mathbb{R}$.

**Thí dụ 2.** *Tìm $m$ để hệ phương trình sau có nghiệm:*

$$\begin{cases} \sqrt{x-2} + 2\sqrt{y+3} = 2 \\ x + y = m. \end{cases} \tag{2}$$

**Lời giải.** Điều kiện $x \ge 2, y \ge -3$.

Đặt $u = \sqrt{x-2}, v = \sqrt{y+3}$ ($u \ge 0, v \ge 0$), suy ra $u + 2v = 2$, $u \le 2, v \le 1$.

HPT (2) trở thành

$$\begin{cases} u + 2v = 2 \\ u^2 + v^2 - 1 = m \end{cases} \Leftrightarrow \begin{cases} u = 2 - 2v & (2.1) \\ 5v^2 - 8v + 3 = m. & (2.2) \end{cases}$$

HPT (2) có nghiệm khi và chỉ khi PT (2.2) có nghiệm $v \in [0; 1]$.

Xét hàm số $f(v) = 5v^2 - 8v + 3$, $v \in [0; 1]$ có $f'(v) = 10v - 8$. Ta có bảng biến thiên:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/424/figures/fig-04-bbt-td2.svg' | relative_url }}" alt="Bảng biến thiên hàm số f(v) = 5v^2 - 8v + 3 trên [0; 1]">
  <figcaption>Bảng biến thiên của $f(v)$ trên $[0; 1]$</figcaption>
</figure>

Từ bảng biến thiên ta có $f(v) \in \left[-\dfrac{1}{5}; 3\right]$ với $v \in [0; 1]$. Vậy $-\dfrac{1}{5} \le m \le 3$. $\blacksquare$

*Lưu ý.*
- PT (2.1) biểu thị mỗi $v \in [0; 1]$ tương ứng với một giá trị của $u$ nên cần tìm điều kiện để PT (2.2) có nghiệm $v \in [0; 1]$.
- Đa số học sinh thường quên đi điều kiện của ẩn nên vẫn giải theo thí dụ 1.
- Học sinh dễ nhầm chỉ cần điều kiện là $v \ge 0$, nên dẫn đến kết quả sai.

**Thí dụ 3.** *Tìm $m$ để hệ phương trình sau có nghiệm:*

$$\begin{cases} 3(x^2 + y^2) - 2xy - 2(x + y) = 15 \\ x^2 + y^2 = m. \end{cases} \tag{3}$$

**Lời giải.** Đặt $S = x + y, P = xy$, với $S^2 \ge 4P$, ta có hệ

$$\begin{cases} 3S^2 - 2S - 8P - 15 = 0 & (3.1) \\ 4S^2 - 8P = 4m. & (3.2) \end{cases}$$

PT (3.1) $\Leftrightarrow 3S^2 - 2S = 8P + 15 \le 2S^2 + 15$ nên $S^2 - 2S - 15 \le 0 \Leftrightarrow -3 \le S \le 5$.

Từ (3.1) và (3.2) suy ra $S^2 + 2S + 15 = 4m$.

HPT (3) có nghiệm khi và chỉ khi PT $S^2 + 2S + 15 = 4m$ có nghiệm thỏa mãn $-3 \le S \le 5$.

Xét hàm số $f(S) = S^2 + 2S + 15$ với $S \in [-3; 5]$. Lập bảng biến thiên của hàm $f(S)$ trên $[-3; 5]$ tìm được $f(S) \in [14; 50]$ suy ra $m \in \left[\dfrac{7}{2}; \dfrac{25}{2}\right]$. $\blacksquare$

*Lưu ý.* Khi tìm điều kiện của $S$, ta phải khai thác triệt để điều kiện $S^2 \ge 4P$.

**Thí dụ 4.** *Tìm $m$ để hệ phương trình*

$$\begin{cases} xy(x+y) = 3(x+y) + xy \\ x^2 + y^2 + 3xy - (m - 5)(x + y) - xy(x + y) + m + 33 = 0 \end{cases} \tag{4}$$

*có nghiệm dương.*

**Lời giải.** Đặt $S = x + y, P = xy$, với $S, P$ dương và $S^2 \ge 4P$, ta có hệ

$$\begin{cases} SP = 3S + P \\ S^2 + P - (m - 5)S - SP + m + 33 = 0. \end{cases}$$

Nhận thấy $S \neq 1$. Ta có

$$\frac{3S}{S - 1} = P \le \frac{S^2}{4} \Leftrightarrow \frac{S^3 - S^2 - 12S}{4(S - 1)} \ge 0 \Leftrightarrow S \in (0; 1) \cup [4; +\infty), \quad \text{vì } S > 0 \text{ và } S \neq 1.$$

Lại có $\dfrac{3S}{S - 1} = P > 0 \Leftrightarrow S \in (-\infty; 0) \cup (1; +\infty)$.

Do đó HPT (4) có nghiệm khi và chỉ khi PT $m = \dfrac{S^2 + 2S + 33}{S - 1}$ có nghiệm $S \in [4; +\infty)$.

Xét hàm số $f(t) = \dfrac{S^2 + 2S + 33}{S - 1}$, $S \in [4; +\infty)$. Lập bảng biến thiên hàm $f(S)$ trên $[4; +\infty)$ suy ra $m \in [16; +\infty)$. $\blacksquare$

*Lưu ý.*
- Khi giải hệ (4), học sinh chỉ quan tâm điều kiện $S^2 \ge 4P$ và $S, P$ dương nên kết quả dẫn đến $S \in (0; 1) \cup [4; +\infty)$, nhưng đúng phải là $S \in [4; +\infty)$.
- Sử dụng các kết quả của lời giải bài toán này chúng ta có thể trả lời các câu hỏi như: Tìm $m$ để HPT có nghiệm duy nhất; tìm $m$ để HPT có 4 nghiệm phân biệt,...

**Thí dụ 5.** *Biện luận theo $m$ số nghiệm của hệ phương trình*

$$\begin{cases} xy + x + y = m \\ x^2 + y^2 = m. \end{cases} \tag{5}$$

**Lời giải.** Đặt $S = x + y, P = xy$, với $S^2 \ge 4P$, ta có hệ

$$\begin{cases} S + P = m \\ S^2 - 2P = m \end{cases} \Leftrightarrow \begin{cases} S^2 - S - 3P = 0 & (5.1) \\ S^2 + 2S = 3m. & (5.2) \end{cases}$$

Ta có (5.1) $\Leftrightarrow 4S^2 - 4S = 12P \le 3S^2 \Leftrightarrow S^2 - 4S \le 0 \Leftrightarrow 0 \le S \le 4$.

*Nhận xét.*
- $S^2 = 4P \Leftrightarrow S = 0$ hoặc $S = 4$, khi đó mỗi cặp $(S; P)$ có một nghiệm $(x_0; y_0)$ duy nhất (vì $x_0 = y_0$).
- $S^2 > 4P \Leftrightarrow 0 < S < 4$, khi đó mỗi cặp $(S; P)$ có hai nghiệm $(x_0; y_0)$ và $(y_0; x_0)$.

Từ hệ (5) suy ra phương trình $S^2 + 2S = 3m$, với $0 \le S \le 4$.

Xét hàm số $f(t) = t^2 + 2t$, $t \in [0; 4]$. Lập bảng biến thiên suy ra mỗi $m \in [0; 8]$ có duy nhất một nghiệm $S$. Do đó:
- Với $m = 0$ hoặc $m = 8$, hệ (5) có nghiệm duy nhất.
- Với $m < 0$ hoặc $m > 8$, hệ (5) vô nghiệm.
- Với $0 < m < 8$, hệ (5) có hai nghiệm phân biệt.

*Lưu ý.* Khi giải hệ (5), học sinh cần biến đổi làm xuất hiện một phương trình không chứa tham số để tìm điều kiện của $S$ và một phương trình chứa một ẩn ($S$ hoặc $P$) để tìm giá trị của tham số $m$.

**Thí dụ 6.** *Tìm $m$ để hệ phương trình*

$$\begin{cases} x + y = 4xy \\ x^2 + y^2 - 7xy = m \end{cases} \tag{6}$$

*có nghiệm thỏa mãn $0 < x \le 1,\; 0 < y \le 1$.*

**Lời giải.** Đặt $S = x + y, P = xy$, $S^2 \ge 4P$, khi đó HPT trở thành

$$\begin{cases} S = 4P \\ S^2 - 9P = m \end{cases} \Leftrightarrow \begin{cases} S = 4P \\ 16P^2 - 9P = m. \end{cases}$$

Theo định lí Viète đảo, $x, y$ là các nghiệm thuộc $(0; 1]$ của PT $t^2 - 4Pt + P = 0$.

Cần tìm $P$ để PT $t^2 - 4Pt + P = 0$ có hai nghiệm trong $(0; 1] \Leftrightarrow P = \dfrac{t^2}{4t - 1}$ có hai nghiệm trong $(0; 1]$ (vì $t = \dfrac{1}{4}$ không phải là nghiệm).

Xét hàm số $g(t) = \dfrac{t^2}{4t - 1}$, $t \in (0; 1]$ suy ra PT $P = \dfrac{t^2}{4t - 1}$ có hai nghiệm trong $(0; 1] \Leftrightarrow P \in \left[\dfrac{1}{4}; \dfrac{1}{3}\right]$.

HPT (6) có nghiệm $\Leftrightarrow 16P^2 - 9P = m$ có nghiệm $P \in \left[\dfrac{1}{4}; \dfrac{1}{3}\right]$.

Xét hàm số $g(P) = 16P^2 - 9P$, $P \in \left[\dfrac{1}{4}; \dfrac{1}{3}\right]$. Lập bảng biến thiên hàm $g(P)$ trên $\left[\dfrac{1}{4}; \dfrac{1}{3}\right]$ suy ra $m \in \left[-\dfrac{81}{64}; -\dfrac{11}{9}\right]$. $\blacksquare$

*Lưu ý.* Nếu theo lối mòn để giải bài toán trên thì không thể tìm được điều kiện của $P$, vì với bài toán này điều kiện của $P$ rất chặt.

**Thí dụ 7.** *Tìm $m$ để hệ phương trình sau có nghiệm duy nhất:*

$$\begin{cases} y^2 = x^3 - 4x^2 + mx \\ x^2 = y^3 - 4y^2 + my. \end{cases} \tag{7}$$

**Lời giải.** Từ HPT (7) suy ra

$$(x - y)\left(x^2 + y^2 + xy - 3(x + y) + m\right) = 0.$$

Với $x = y$ thay vào (7) ta có $x(x^2 - 5x + m) = 0$.

Dễ thấy hệ có nghiệm $x = y = 0$, nên hệ (7) có nghiệm duy nhất khi các PT $x^2 - 5x + m = 0$ và $x^2 + y^2 + xy - 3(x + y) + m = 0$ có nghiệm duy nhất $x = y = 0$ hoặc vô nghiệm.

- *Trường hợp 1.* Nếu $x = y = 0$, từ phương trình $x^2 - 5x + m = 0$ suy ra $m = 0$ khi đó $x = 0$ và $x = 5$, do đó hệ không có nghiệm duy nhất (không thỏa mãn).
- *Trường hợp 2.* Nếu PT $x^2 - 5x + m = 0$ vô nghiệm thì $\Delta_1 = 25 - 4m < 0 \Leftrightarrow m > \dfrac{25}{4}$, khi đó PT $x^2 + y^2 + xy - 3(x + y) + m = 0$ vô nghiệm. Thật vậy, xét $x^2 + (y - 3)x + y^2 - 3y + m = 0$ (xem PT ẩn $x$, tham số $y$), ta có $\Delta_2 = -3(y - 1)^2 + 12 - 4m < 0$ (thỏa mãn).

Vậy $m > \dfrac{25}{4}$. $\blacksquare$

*Lưu ý.* Hệ phương trình (7) đã được một số sách giải theo cách truyền thống là sử dụng điều kiện cần và điều kiện đủ, tuy nhiên cách giải trong bài viết này tỏ ra ngắn gọn mà vẫn đảm bảo tính lôgic và chặt chẽ của bài toán.

## Bài tập

1. Tìm $m$ để hệ phương trình có nghiệm:

$$\begin{cases} x^2 + y^2 + xy = 3 \\ x^4 + y^4 + 4xy - x^3y^3 = m. \end{cases}$$

2. Tìm $m$ để hệ phương trình có nghiệm:

$$\begin{cases} x^2 + y^2 - xy = 1 \\ m(x^2 + y^2 + 1) = x^4 + y^4 + 1. \end{cases}$$

3. Chứng minh rằng hệ phương trình

$$\begin{cases} 7x + y = \dfrac{m}{x^2} \\ 7y + x = \dfrac{m}{y^2} \end{cases}$$

có nghiệm duy nhất khi $m > 0$. Hỏi điều đó có đúng không khi $m \le 0$?
