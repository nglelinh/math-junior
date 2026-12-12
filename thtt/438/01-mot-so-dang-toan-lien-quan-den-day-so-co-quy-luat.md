---
layout: thtt_article
title: "Một số dạng toán liên quan đến dãy số có quy luật"
slug: "01-mot-so-dang-toan-lien-quan-den-day-so-co-quy-luat"
section: "Dành cho Trung học cơ sở"
author: "Nguyễn Thị Minh Châu (GV Trường THCS Lê Quý Đôn, Cầu Giấy, Hà Nội)"
issue: 438
month: "12"
year: 2013
magazine_pages: "1–3"
pages: "1–3"
lang: vi
permalink: /thtt/438/01-mot-so-dang-toan-lien-quan-den-day-so-co-quy-luat/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/438/photos/header-thcs.webp' | relative_url }}" alt="Dành cho Trung học cơ sở">
</figure>

Với dạng bài tập về dãy các số, dãy các phân số có quy luật, ta thường dùng các phương pháp sau:

- **Phương pháp phân tích số hạng tổng quát rồi khử liên tiếp** để tính tổng các số hạng của dãy số, dãy phân số có quy luật, giải toán tìm $x$, và các bài toán có liên quan.

  Để tính tổng hữu hạn $S_n = a_1 + a_2 + a_3 + \dots + a_n$, ta biểu diễn $a_i$ ($i = \overline{1, n}$) qua hiệu hai số hạng liên tiếp của một dãy số khác. Chẳng hạn $a_1 = b_1 - b_2;\; a_2 = b_2 - b_3;\; \dots;\; a_n = b_{n-1} - b_n \Rightarrow S_n = a_1 + a_2 + a_3 + \dots + a_n = b_1 - b_n$.

  Để tính tích hữu hạn $P_n = a_1 \cdot a_2 \cdot a_3 \cdots a_n$, ta biến đổi $a_i$ ($i = \overline{1, n}$) về thương của hai số hạng liên tiếp nhau $a_1 = \dfrac{b_1}{b_2};\; a_2 = \dfrac{b_2}{b_3};\; \dots;\; a_n = \dfrac{b_{n-1}}{b_n} \Rightarrow P_n = \dfrac{b_1}{b_2} \cdot \dfrac{b_2}{b_3} \cdots \dfrac{b_{n-1}}{b_n} = \dfrac{b_1}{b_n}$.

- **Phương pháp làm trội** để chứng minh bất đẳng thức và các bài toán liên quan. Ta thường dùng tính chất của bất đẳng thức để đưa một vế của bất đẳng thức về dạng tính được tổng hữu hạn hoặc tích hữu hạn.

## Dạng 1. TÍNH TỔNG CỦA DÃY SỐ HỮU HẠN CÓ QUY LUẬT

**Thí dụ 1.** *Tính tổng $S = \dfrac{3}{(1 \cdot 2)^2} + \dfrac{5}{(2 \cdot 3)^2} + \dots + \dfrac{2n + 1}{(n(n + 1))^2}$ với $n \in \mathbb{N}^*$.*

**Lời giải.** Ta có $\dfrac{2i + 1}{(i(i + 1))^2} = \dfrac{1}{i^2} - \dfrac{1}{(i + 1)^2}$ với $i \in \mathbb{N}^*$.

Thay lần lượt $i = 1, 2, \dots, n$, ta có

$$S = \left(1 - \frac{1}{2^2}\right) + \left(\frac{1}{2^2} - \frac{1}{3^2}\right) + \dots + \left(\frac{1}{n^2} - \frac{1}{(n + 1)^2}\right) = 1 - \frac{1}{(n + 1)^2} = \frac{n(n + 2)}{(n + 1)^2}. \quad \blacksquare$$

**Thí dụ 2.** *Với $n \in \mathbb{N}^*$ và $a_n = (-1)^n \cdot \dfrac{n^2 + n + 1}{n!}$. Tính tổng $S = a_1 + a_2 + a_3 + \dots + a_{2013}$.*

**Lời giải.** Ta tính được $a_1 = -3$.

$$a_n = (-1)^n\left(\frac{n^2}{n!} + \frac{n + 1}{n!}\right) = (-1)^n\left(\frac{n}{(n - 1)!} + \frac{n + 1}{n!}\right), \quad \forall n \in \mathbb{N}^*.$$

Thay lần lượt $n = 2, 3, \dots, 2013$ ta có

$$S = a_1 + a_2 + a_3 + \dots + a_{2013} = -3 + \left(\frac{2}{1!} + \frac{3}{2!}\right) - \left(\frac{3}{2!} + \frac{4}{3!}\right) + \dots - \left(\frac{2013}{2012!} + \frac{2014}{2013!}\right)$$

$$= -3 + \frac{2}{1!} - \frac{2014}{2013!} = -1 - \frac{2014}{2013!}. \quad \blacksquare$$

*Chú ý.* Có thể biểu diễn $a_n = (-1)^n\left(\dfrac{n}{(n - 1)!} + \dfrac{1}{(n - 1)!} + \dfrac{1}{n!}\right)$ để tính tổng $S$ nói trên theo cách khác.

**Thí dụ 3.** *Tính tổng $S_n = \displaystyle\sum_{i=1}^n i(3i - 1)$.*

**Lời giải.** Ta có $S_n = \displaystyle\sum_{i=1}^n i(3i - 1) = \sum_{i=1}^n (3i^2 - i) = 3\sum_{i=1}^n i^2 - \sum_{i=1}^n i$.

Do $3\displaystyle\sum_{i=1}^n i^2 = \dfrac{3n(n + 1)(2n + 1)}{6} = \dfrac{n(n + 1)(2n + 1)}{2}$; $\displaystyle\sum_{i=1}^n i = \dfrac{n(n + 1)}{2}$ nên

$$S_n = \frac{n(n + 1)(2n + 1)}{2} - \frac{n(n + 1)}{2} = n^2(n + 1).$$

Suy ra $S_n = n^2(n + 1)$. $\blacksquare$

**Thí dụ 4.** *Tìm tỉ số của $A$ và $B$, biết $A$ là tích có $(n - 1)$ thừa số (với $n \ge 2$):*

$$A = \left(1 - \frac{1}{1 + 2}\right)\left(1 - \frac{1}{1 + 2 + 3}\right)\left(1 - \frac{1}{1 + 2 + 3 + 4}\right) \cdots \left(1 - \frac{1}{1 + 2 + \dots + n}\right) \quad \text{và} \quad B = \frac{n + 2}{n}.$$

**Lời giải.** Nhận thấy, với $i \in \mathbb{N}^*$ thì

$$1 - \frac{1}{1 + 2 + \dots + i} = 1 - \frac{2}{i(i + 1)} = \frac{(i - 1)(i + 2)}{i(i + 1)}.$$

Thay lần lượt $i = 2, 3, \dots, n$ ta được

$$A = \frac{1 \cdot 4}{2 \cdot 3} \cdot \frac{2 \cdot 5}{3 \cdot 4} \cdot \frac{3 \cdot 6}{4 \cdot 5} \cdots \frac{(n - 1)(n + 2)}{n(n + 1)} = \frac{1 \cdot 2 \cdot 3 \cdots (n - 1) \cdot 4 \cdot 5 \cdot 6 \cdots (n + 2)}{2 \cdot 3 \cdots (n - 1) \cdot n \cdot 3 \cdot 4 \cdot 5 \cdot 6 \cdots (n + 1)} = \frac{n + 2}{3n}.$$

Do đó $\dfrac{A}{B} = \dfrac{n + 2}{3n} : \dfrac{n + 2}{n} = \dfrac{1}{3}$. $\blacksquare$

## Dạng 2. CÁC BÀI TOÁN LIÊN QUAN ĐẾN BẤT ĐẲNG THỨC

**Thí dụ 5.** *Chứng minh rằng $A = \dfrac{1}{3} + \dfrac{2}{3^2} + \dfrac{3}{3^3} + \dots + \dfrac{101}{3^{101}} < \dfrac{3}{4}$.*

**Lời giải.** Ta có

$$2A = 3A - A = \left(1 + \frac{2}{3} + \frac{3}{3^2} + \frac{4}{3^3} + \dots + \frac{100}{3^{99}} + \frac{101}{3^{100}}\right) - \left(\frac{1}{3} + \frac{2}{3^2} + \frac{3}{3^3} + \dots + \frac{101}{3^{101}}\right)$$

$$< 1 + \frac{1}{3} + \frac{1}{3^2} + \frac{1}{3^3} + \dots + \frac{1}{3^{100}} = 1 + \frac{1}{2}\left(1 - \frac{1}{3^{100}}\right) < 1 + \frac{1}{2} = \frac{3}{2}.$$

Do đó $A < \dfrac{3}{4}$. $\blacksquare$

*Tổng quát:* Với mọi số tự nhiên $n \ge 1$ và $a > 1$ ta có $\dfrac{1}{a} + \dfrac{2}{a^2} + \dfrac{3}{a^3} + \dots + \dfrac{n}{a^n} < \dfrac{a}{(a - 1)^2}$.

**Thí dụ 6.** *Cho tổng $S_n = 1 + \dfrac{1}{1 + 2} + \dfrac{1}{1 + 2 + 3} + \dots + \dfrac{1}{1 + 2 + 3 + \dots + n}$. Tìm số hữu tỉ $a$ nhỏ nhất để $S_n < a$ với $\forall n \in \mathbb{N}^*$.*

**Lời giải.** Với $k \in \mathbb{N}^*$ thì $\dfrac{1}{1 + 2 + 3 + \dots + k} = \dfrac{2}{k(k + 1)} = 2\left(\dfrac{1}{k} - \dfrac{1}{k + 1}\right)$.

Thay lần lượt $k = 1; 2; 3; \dots; n$, ta được

$$S_n = 2\left(1 - \frac{1}{2} + \frac{1}{2} - \frac{1}{3} + \frac{1}{3} - \frac{1}{4} + \dots + \frac{1}{n} - \frac{1}{n + 1}\right) = 2\left(1 - \frac{1}{n + 1}\right) = 2 - \frac{2}{n + 1} < 2.$$

Vậy $S_n < 2$ với $\forall n \in \mathbb{N}^*$. Ta chứng minh $a = 2$ là số hữu tỉ nhỏ nhất để $S_n < 2$ với $\forall n \in \mathbb{N}^*$. Thật vậy, giả sử tồn tại số hữu tỉ $b < 2$ sao cho $S_n < b$ với $\forall n \in \mathbb{N}^*$. Khi đó

$$S_n = 2 - \frac{2}{n + 1} < b \Leftrightarrow 2 - b < \frac{2}{n + 1} \Leftrightarrow n < \frac{b}{2 - b} \quad (\text{do } b < 2)$$

với $\forall n \in \mathbb{N}^*$. Điều này không xảy ra khi ta chọn $n$ là số nguyên sao cho $n > \dfrac{b}{2 - b}$. Vậy số hữu tỉ cần tìm là $a = 2$. $\blacksquare$

## Dạng 3. TOÁN VỀ CHIA HẾT

**Thí dụ 7.** *Viết tổng $\dfrac{2}{1} + \dfrac{2^2}{2} + \dfrac{2^3}{3} + \dots + \dfrac{2^n}{n}$ với $\forall n \in \mathbb{N}^*,\; n > 4$ dưới dạng phân số tối giản $\dfrac{P}{S}$. Chứng minh rằng $P$ chia hết cho $8$.*

**Lời giải.** *Nhận xét.* Nếu phân số tối giản $\dfrac{a}{b}$ là tổng của những phân số tối giản mà tử số của mỗi phân số đó chia hết cho $2^k$ thì $a$ cũng chia hết cho $2^k$ $(1)$. Thật vậy, do $2^k$ và mẫu số của các phân số tối giản nguyên tố cùng nhau nên $2^k$ và mẫu số chung $b$ của chúng cũng nguyên tố cùng nhau. Lấy $2^k$ làm thừa số chung, suy ra $a$ chia hết cho $2^k$.

- Với $n = 4$ ta có $\dfrac{P}{S} = \dfrac{2}{1} + \dfrac{2^2}{2} + \dfrac{2^3}{3} + \dfrac{2^4}{4} = \dfrac{32}{3}$ nên $P = 32 \;\vdots\; 8$.
- Với $n = 5$ ta có $\dfrac{P}{S} = \dfrac{32}{3} + \dfrac{2^5}{5} = \dfrac{256}{15}$ nên $P = 256 \;\vdots\; 8$.
- Với $n \ge 6$ ta có $\dfrac{P}{S} = \dfrac{256}{15} + \dfrac{2^6}{6} + \dfrac{2^7}{7} + \dots + \dfrac{2^n}{n}$. Đặt $\dfrac{2^6}{6} + \dfrac{2^7}{7} + \dots + \dfrac{2^n}{n} = \dfrac{x}{y}$ với $x, y \in \mathbb{N}^*$ và $(x; y) = 1$.

Các phân số của tổng trên đều có dạng $\dfrac{2^k}{k} = \dfrac{2^3 \cdot 2^{k-3}}{k}$. Với $k \ge 6$ ta luôn có $2^{k-3} > k$. Do đó phân số $\dfrac{2^k}{k}$ sau khi rút gọn thành phân số tối giản thì tử số của nó chia hết cho $2^3$. Theo nhận xét trên suy ra $x \;\vdots\; 2^3$, đặt $x = 2^3 \cdot k$.

Ta có $\dfrac{P}{S} = \dfrac{256}{15} + \dfrac{x}{y} = \dfrac{256}{15} + \dfrac{2^3k}{y} = 2^3\left(\dfrac{32}{15} + \dfrac{k}{y}\right)$. Do đó $P \;\vdots\; 2^3$ hay $P \;\vdots\; 8$ với $\forall n > 3$. $\blacksquare$

## Dạng 4. TOÁN TÌM $x$

**Thí dụ 8.** *Tìm $x$, biết rằng*

a) $\left(\dfrac{1}{11 \cdot 13} + \dfrac{1}{13 \cdot 15} + \dots + \dfrac{1}{19 \cdot 21}\right) : \dfrac{0{,}75x + 4}{x} = \dfrac{4}{231}$;

b) $\dfrac{1}{5 \cdot 8} + \dfrac{1}{8 \cdot 11} + \dots + \dfrac{1}{x(x + 3)} = \dfrac{101}{1540}$.

**Lời giải.**

a) Ta có $\dfrac{1}{11 \cdot 13} + \dfrac{1}{13 \cdot 15} + \dots + \dfrac{1}{19 \cdot 21} = \dfrac{1}{2}\left(\dfrac{1}{11} - \dfrac{1}{13} + \dfrac{1}{13} - \dfrac{1}{15} + \dots + \dfrac{1}{19} - \dfrac{1}{21}\right) = \dfrac{1}{2}\left(\dfrac{1}{11} - \dfrac{1}{21}\right)$.

Do đó

$$\left(\frac{1}{11} - \frac{1}{21}\right) : \frac{0{,}75x + 4}{x} = \frac{8}{231} \Leftrightarrow \frac{0{,}75x + 4}{x} = \frac{5}{4} \Leftrightarrow 0{,}75x + 4 = 1{,}25x \Leftrightarrow 0{,}5x = 4 \Rightarrow x = 8.$$

b) Ta có $\dfrac{1}{a(a + 3)} = \dfrac{1}{3}\left(\dfrac{1}{a} - \dfrac{1}{a + 3}\right)$, suy ra

$$\frac{1}{5 \cdot 8} + \frac{1}{8 \cdot 11} + \dots + \frac{1}{x(x + 3)} = \frac{1}{3}\left(\frac{1}{5} - \frac{1}{x + 3}\right).$$

Dẫn đến $\dfrac{1}{3}\left(\dfrac{1}{5} - \dfrac{1}{x + 3}\right) = \dfrac{101}{1540}$. Tìm được $x = 305$.

## BÀI TẬP

**1.** Tính tổng $S = a_1 + a_2 + a_3 + \dots + a_{2013}$. Biết rằng $a_k = \dfrac{3k^2 + 3k + 1}{(k + k^2)^3}$ với mọi $k = \overline{1; 2013}$.

**2.** Tính tổng

$$S = \sqrt{\frac{1}{1^2} + \frac{1}{2^2} + \frac{1}{3^2}} + \sqrt{\frac{1}{1^2} + \frac{1}{3^2} + \frac{1}{4^2}} + \dots + \sqrt{\frac{1}{1^2} + \frac{1}{2012^2} + \frac{1}{2013^2}} + \sqrt{\frac{1}{1^2} + \frac{1}{2013^2} + \frac{1}{2014^2}}.$$

**3.** Chứng minh rằng $S = \dfrac{1}{3^2} + \dfrac{2}{3^3} + \dfrac{3}{3^4} + \dots + \dfrac{2013}{3^{2014}} < \dfrac{1}{4}$.

**4.** Cho tổng $1 + \dfrac{1}{2} + \dfrac{1}{3} + \dots + \dfrac{1}{18} = \dfrac{a}{b}$ với $(a; b) = 1$. Chứng minh rằng $b$ chia hết cho $2431$.

**5.** Tìm $x$, biết rằng:

a) $\left(\dfrac{17}{13} - \left(\dfrac{1}{2} + \dfrac{1}{52}\right)\right)\left(x - \dfrac{66}{44}\right) = \dfrac{1}{1 \cdot 4} + \dfrac{1}{4 \cdot 7} + \dfrac{1}{7 \cdot 10} + \dfrac{1}{10 \cdot 13}$;

b) $1 + \dfrac{1}{3} + \dfrac{1}{6} + \dfrac{1}{10} + \dots + \dfrac{1}{x(x + 1):2} = 1\dfrac{1991}{1993}$.

**6.** Tính $\dfrac{A}{B}$, biết rằng

$$A = \frac{1}{2 \cdot 32} + \frac{1}{3 \cdot 33} + \dots + \frac{1}{n(n + 30)} + \dots + \frac{1}{1973 \cdot 2003};$$

$$B = \frac{1}{2 \cdot 1974} + \frac{1}{3 \cdot 1975} + \dots + \frac{1}{n(n + 1972)} + \dots + \frac{1}{31 \cdot 2003}.$$

Mong rằng có thật nhiều bạn đọc yêu thích môn toán và tiếp tục tìm tòi phát hiện thêm nhiều các bài tập hay cùng chuyên đề này giới thiệu cho chúng ta cùng thưởng thức.
